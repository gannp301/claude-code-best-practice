#!/usr/bin/env python3
"""Big Bang Theory knowledge base CLI (Python stdlib only).

JSON under knowledge/data is the source of truth. `build` validates it, then
regenerates the Markdown views and the SQLite search database (git-ignored).

  kb.py search WORDS...            full-text search over everything
  kb.py episode S01E01             one episode record
  kb.py character sheldon [WORD]   card, key episodes, facts (first 25, or all matching WORD)
  kb.py relationship sheldon penny one pairing (either order)
  kb.py relationships sheldon      every pairing for a character
  kb.py preference sheldon [WORD]  preference facts
  kb.py timeline [WORD]            dated events
  kb.py conflicts [WORD]           contradictions: topics, or full detail for WORD
  kb.py stats | validate | build
"""
import json, re, sqlite3, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DB = DATA / "kb.sqlite"
CLASSES = {"CONFIRMED", "STRONGLY SUPPORTED", "INFERRED", "DISPUTED",
           "UNKNOWN", "FAN THEORY", "PRODUCTION ONLY"}
CANON = {"tbbt", "expanded", "creator", "production", "interpretation",
         "fan-theory", "uncertain"}
TIERS = {"main", "recurring", "minor", "family", "guest-stars"}
# metadata = title/date only; summary = plot researched; full = every field reviewed
EP_STATUS = ["not_started", "metadata", "summary", "full"]
SEASON_LENGTHS = {1: 17, 2: 23, 3: 23, 4: 24, 5: 24, 6: 24, 7: 24,
                  8: 24, 9: 24, 10: 24, 11: 24, 12: 24}
EP_RE = re.compile(r"^S(0[1-9]|1[0-2])E\d\d$")
EP_LISTS = [("secondary", "Secondary storylines"),
            ("interactions", "Character interactions"),
            ("relationships", "Relationship developments"),
            ("emotional", "Emotional developments"),
            ("decisions", "Important decisions"),
            ("science", "Scientific concepts"),
            ("pop_culture", "Pop culture references"),
            ("running_jokes", "Running jokes"),
            ("character_info", "Character facts established"),
            ("objects_locations", "Objects and locations"),
            ("continuity", "Continuity and callbacks"),
            ("consequences", "Long-term consequences"),
            ("contradictions", "Contradictions")]


def load(name, default):
    p = DATA / name
    return json.loads(p.read_text()) if p.exists() else default


class KB:
    def __init__(self):
        self.episodes = []
        for p in sorted((DATA / "episodes").glob("season-*.json")):
            self.episodes += json.loads(p.read_text())
        self.characters = load("characters.json", [])
        self.relationships = load("relationships.json", [])
        self.facts = load("facts.json", [])
        self.timeline = load("timeline.json", [])
        self.conflicts = load("conflicts.json", [])
        self.sources = load("sources.json", [])
        self.gaps = load("gaps.json", [])
        self.questions = load("questions.json", [])
        self.results = load("assessment-results.json", [])
        self.ep = {e["id"]: e for e in self.episodes}
        self.ch = {c["id"]: c for c in self.characters}

    def resolve(self, text):
        t = text.lower()
        if t in self.ch:
            return t
        hits = [c["id"] for c in self.characters
                if t in [a.lower() for a in [c["name"], *c.get("aliases", [])]]]
        hits = hits or [c["id"] for c in self.characters if t in c["name"].lower()]
        if len(hits) == 1:
            return hits[0]
        sys.exit(f"'{text}' matches: {', '.join(hits) or 'nothing (try search)'}")


def validate(kb):
    errs = []
    src = {s["id"] for s in kb.sources}

    def refs(where, rec, need_source=True):
        ids = rec.get("sources", [])
        if need_source and not ids:
            errs.append(f"{where}: no sources")
        errs.extend(f"{where}: unknown source {s}" for s in ids if s not in src)

    def ep(where, e):
        if e and (not EP_RE.match(e) or (kb.ep and e not in kb.ep)):
            errs.append(f"{where}: unknown episode {e}")

    def who(where, c):
        if c not in kb.ch:
            errs.append(f"{where}: unknown character {c}")

    for label, rows in [("episode", kb.episodes), ("character", kb.characters),
                        ("relationship", kb.relationships), ("fact", kb.facts),
                        ("timeline", kb.timeline), ("conflict", kb.conflicts),
                        ("source", kb.sources), ("question", kb.questions)]:
        errs += [f"duplicate {label} id {i}" for i, n in
                 Counter(r["id"] for r in rows).items() if n > 1]
    counts = Counter(e["season"] for e in kb.episodes)
    for s, n in counts.items():
        if n != SEASON_LENGTHS.get(s):
            errs.append(f"season {s}: {n} episodes, expected {SEASON_LENGTHS.get(s)}")
    for e in kb.episodes:
        w = e["id"]
        if w != f"S{e['season']:02d}E{e['episode']:02d}":
            errs.append(f"{w}: id does not match season/episode")
        if e["status"] not in EP_STATUS:
            errs.append(f"{w}: bad status")
        if e["status"] in ("summary", "full") and not e.get("main_story"):
            errs.append(f"{w}: status {e['status']} without main_story")
        if e["status"] != "not_started":
            refs(w, e)
        for c in e.get("characters", []):
            who(w, c)
        for k in e.get("key_for", []):
            who(w, k["character"])
    for c in kb.characters:
        if c["tier"] not in TIERS:
            errs.append(f"character {c['id']}: bad tier")
        ep(c["id"], c.get("first_episode"))
        if c.get("dossier") and not (ROOT / c["dossier"]).exists():
            errs.append(f"character {c['id']}: missing dossier {c['dossier']}")
        refs(f"character {c['id']}", c)
    for r in kb.relationships:
        who(r["id"], r["a"]), who(r["id"], r["b"])
        refs(r["id"], r)
        for t in r.get("turning_points", []):
            ep(r["id"], t.get("episode"))
    for f in kb.facts:
        who(f["id"], f["character"])
        ep(f["id"], f.get("episode"))
        refs(f["id"], f)
    for rec in [*kb.facts, *kb.timeline]:
        if rec.get("class") not in CLASSES:
            errs.append(f"{rec['id']}: bad class {rec.get('class')}")
        if rec.get("canon") not in CANON:
            errs.append(f"{rec['id']}: bad canon {rec.get('canon')}")
    for t in kb.timeline:
        ep(t["id"], t.get("episode"))
        refs(t["id"], t)
    qids = {q["id"] for q in kb.questions}
    for q in kb.questions:
        if q.get("origin") not in ("kb", "independent"):
            errs.append(f"{q['id']}: origin must be kb or independent")
        ep(q["id"], q.get("episode"))
    for r in kb.results:
        errs += [f"result: unknown question {i}" for i in r["wrong"] if i not in qids]
    # Relative links in hand-written and generated Markdown
    for p in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", p.read_text()):
            if "://" not in link and not (p.parent / link).exists():
                errs.append(f"{p.relative_to(ROOT)}: broken link {link}")
    return errs


def text_of(x):
    if isinstance(x, dict):
        return " ".join(text_of(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(map(text_of, x))
    return str(x)


def build_db(kb):
    DB.unlink(missing_ok=True)
    con = sqlite3.connect(DB)
    con.execute("CREATE VIRTUAL TABLE docs USING fts5(kind, id, title, body, tokenize='porter')")
    rows = []
    rows += [("episode", e["id"], e["title"], text_of(e)) for e in kb.episodes]
    rows += [("character", c["id"], c["name"], text_of(c)) for c in kb.characters]
    rows += [("relationship", r["id"], r["id"], text_of(r)) for r in kb.relationships]
    rows += [("fact", f["id"], f"{f['character']} / {f['category']}", text_of(f)) for f in kb.facts]
    rows += [("timeline", t["id"], t["date"], text_of(t)) for t in kb.timeline]
    rows += [("conflict", c["id"], c["topic"], text_of(c)) for c in kb.conflicts]
    for p in ROOT.rglob("*.md"):
        rel = str(p.relative_to(ROOT))
        if rel.startswith("episodes/") or p.parent == ROOT:
            continue  # generated views would only duplicate records
        body = p.read_text()
        if body.startswith(GEN):
            continue
        for i, part in enumerate(re.split(r"(?m)^(?=## )", body)):
            if part.strip():
                rows.append(("doc", f"{rel}#{i}", part.strip().splitlines()[0], part))
    con.executemany("INSERT INTO docs VALUES (?,?,?,?)", rows)
    con.commit()
    con.close()


def stats(kb):
    st = Counter(e["status"] for e in kb.episodes)
    return {
        "episodes_total": 279,
        "episodes_metadata_only": st["metadata"],
        "episodes_summarised": st["summary"],
        "episodes_full": st["full"],
        "characters_cataloged": len(kb.characters),
        "characters_with_dossier": sum(bool(c.get("dossier")) for c in kb.characters),
        "relationships": len(kb.relationships),
        "facts": len(kb.facts),
        "timeline_events": len(kb.timeline),
        "conflicts": len(kb.conflicts),
        "sources": len(kb.sources),
        "questions": len(kb.questions),
        "independent_questions": sum(q["origin"] == "independent" for q in kb.questions),
        "open_gaps": sum(g.get("status") == "open" for g in kb.gaps),
    }


GEN = "<!-- Generated by tools/kb.py build. Edit the JSON in data/ instead. -->\n"


def cell(x):
    return str(x if x not in (None, "") else "—").replace("|", "\\|").replace("\n", " ")


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join(out + ["| " + " | ".join(map(cell, r)) + " |" for r in rows]) + "\n"


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(GEN + text.rstrip() + "\n")


def ep_link(e, base=""):
    return f"[{e}]({base}episodes/season-{e[1:3]}/README.md#{e.lower()})" if e else "—"


def render_item(x):
    if isinstance(x, str):
        return x
    who, text = x.get("character"), x.get("text") or x.get("fact")
    return (f"**{who}:** " if who else "") + text + (f" ({x['class']})" if x.get("class") else "")


def render(kb):
    for s in SEASON_LENGTHS:
        eps = [e for e in kb.episodes if e["season"] == s]
        if not eps:
            continue
        out = [f"# Season {s}\n\n[Back to index](../../MASTER_INDEX.md)\n",
               table(["ID", "Title", "Air date", "Status"],
                     [(f"[{e['id']}](#{e['id'].lower()})", e["title"], e.get("air_date"), e["status"]) for e in eps])]
        for e in eps:
            out.append(f"\n<a id=\"{e['id'].lower()}\"></a>\n\n## {e['id']} — {e['title']}\n")
            out.append(f"Series no. {e['number']} · aired {e.get('air_date') or 'unknown'} · status `{e['status']}`"
                       f" · confidence {e.get('confidence', '—')} · sources: {', '.join(e.get('sources', [])) or '—'}\n")
            if e.get("main_story"):
                out.append(f"**Main storyline:** {e['main_story']}\n")
            if e.get("characters"):
                out.append("**Characters:** " + ", ".join(kb.ch[c]["name"] for c in e["characters"] if c in kb.ch) + "\n")
            if e.get("guest_cast"):
                out.append("**Guest cast:** " + "; ".join(e["guest_cast"]) + "\n")
            for key, label in EP_LISTS:
                if e.get(key):
                    out.append(f"**{label}:**\n\n" + "\n".join("- " + render_item(x) for x in e[key]) + "\n")
            if e.get("key_for"):
                out.append("**Key episode for:**\n\n" + "\n".join(
                    f"- {kb.ch.get(k['character'], {}).get('name', k['character'])}: {k['why']}" for k in e["key_for"]) + "\n")
        write(f"episodes/season-{s:02d}/README.md", "\n".join(out))

    chars = "# Character Directory\n\n[Back to index](MASTER_INDEX.md)\n"
    for t in ["main", "family", "recurring", "guest-stars", "minor"]:
        rows = [(f"[{c['name']}]({c['dossier']})" if c.get("dossier") else c["name"], f"`{c['id']}`",
                 c.get("actor"), ep_link(c.get("first_episode")), c.get("summary"))
                for c in kb.characters if c["tier"] == t]
        if rows:
            chars += f"\n## {t.title()}\n\n" + table(["Name", "ID", "Performer", "First episode", "Who"], rows)
    write("CHARACTER_DIRECTORY.md", chars)

    rel = "# Relationship Database\n\n[Back to index](../MASTER_INDEX.md)\n\n" + table(
        ["Pair", "Type", "At series end"], [(f"[{r['id']}](#{r['id']})", r["type"], r.get("end_status")) for r in kb.relationships])
    for r in kb.relationships:
        a, b = (kb.ch[r[k]]["name"] if r[k] in kb.ch else r[k] for k in "ab")
        rel += f"\n<a id=\"{r['id']}\"></a>\n\n## {a} and {b}\n\n"
        for k, lab in [("first_meeting", "First meeting"), ("a_to_b", f"How {a} sees {b}"), ("b_to_a", f"How {b} sees {a}"),
                       ("shared", "Shared ground"), ("tension", "Tension"), ("influence", "Mutual influence"), ("end_status", "At series end")]:
            if r.get(k):
                rel += f"**{lab}:** {r[k]}\n\n"
        for t in r.get("turning_points", []):
            rel += f"- {ep_link(t.get('episode'), '../')} {t['text']}\n"
        rel += f"\nSources: {', '.join(r['sources'])}\n"
    write("relationships/README.md", rel)

    write("timeline/README.md", "# Timeline\n\n[Back to index](../MASTER_INDEX.md)\n\n" + table(
        ["Date", "Event", "Episode", "Class", "Canon"],
        [(t["date"], t["event"], ep_link(t.get("episode"), "../"), t["class"], t["canon"])
         for t in sorted(kb.timeline, key=lambda t: t.get("sort", t["date"]))]))
    prefs = "# Preferences\n\n[Back to index](../MASTER_INDEX.md)\n"
    for c in kb.characters:
        rows = [(f["topic"], f["value"], ep_link(f.get("episode"), "../"), f["class"], ", ".join(f["sources"]))
                for f in kb.facts if f["character"] == c["id"] and f["category"] == "preference"]
        if rows:
            prefs += f"\n## {c['name']}\n\n" + table(["Topic", "Preference", "Episode", "Class", "Sources"], rows)
    write("characters/PREFERENCES.md", prefs)
    write("SOURCE_REGISTRY.md", "# Source Registry\n\n[Back to index](MASTER_INDEX.md)\n\n" + table(
        ["ID", "Source", "Type", "Accessed", "Reliability", "Notes"],
        [(f"`{s['id']}`", f"[{s['title']}]({s['url']})" if s.get("url") else s["title"], s["type"], s["accessed"], s["reliability"], s.get("notes"))
         for s in kb.sources]))
    write("CONTINUITY_CONFLICTS.md", "# Continuity Conflicts\n\n[Back to index](MASTER_INDEX.md)\n\n"
          "Contradictions are recorded, not resolved.\n\n" + "\n".join(
              f"## {c['id']} — {c['topic']}\n\n" + "\n".join(f"- {x}" for x in c["versions"]) +
              f"\n\n**Status:** {c['status']} · **Sources:** {', '.join(c.get('sources', []))}\n" for c in kb.conflicts))
    write("KNOWLEDGE_GAPS.md", "# Knowledge Gaps\n\n[Back to index](MASTER_INDEX.md)\n\n" + table(
        ["ID", "Gap", "Priority", "Status"], [(g["id"], g["gap"], g["priority"], g["status"]) for g in kb.gaps]))

    st = stats(kb)
    prog = "# Research Progress\n\n[Back to index](MASTER_INDEX.md)\n\nCounted from the data files, not estimated.\n\n" + table(
        ["Measure", "Count"], [(k.replace("_", " "), v) for k, v in st.items()]) + "\n## Episodes by season\n\n" + table(
        ["Season", *EP_STATUS], [(s, *[sum(e["season"] == s and e["status"] == x for e in kb.episodes) for x in EP_STATUS]) for s in SEASON_LENGTHS])
    prog += ("\nStatus meanings: `metadata` is title and date only; `summary` is plot researched from cited sources; "
             "`full` is every template field reviewed against sources.\n\n## Assessments\n\n" + (table(
                 ["Date", "Set", "Asked", "Correct", "Method"],
                 [(r["date"], r["set"], r["asked"], r["correct"], r["method"]) for r in kb.results]) if kb.results else "None run yet.\n"))
    write("RESEARCH_PROGRESS.md", prog)

    docs = sorted(p for p in ROOT.rglob("*.md") if p.parent != ROOT and "episodes" not in p.parts)
    title = lambda p: next((l[2:] for l in p.read_text().splitlines() if l.startswith("# ")), p.stem)
    idx = ("# Master Index — The Big Bang Theory Knowledge Base\n\nStart with [CLAUDE.md](CLAUDE.md) for retrieval rules. "
           "Look things up with `python3 knowledge/tools/kb.py`.\n\n## Control files\n\n" + "\n".join(
               f"- [{n}]({n})" for n in ["CHARACTER_DIRECTORY.md", "RESEARCH_PROGRESS.md", "KNOWLEDGE_GAPS.md", "SOURCE_REGISTRY.md",
                                         "CONTINUITY_CONFLICTS.md", "NEXT_SESSION.md"] if (ROOT / n).exists()) + "\n\n## Episodes\n\n" + "\n".join(
               f"- [Season {s}](episodes/season-{s:02d}/README.md)" for s in SEASON_LENGTHS if any(e["season"] == s for e in kb.episodes)))
    group = None
    for p in docs:
        rel = p.relative_to(ROOT)
        if str(rel.parent) != group:
            group = str(rel.parent)
            idx += f"\n\n## {group}\n"
        idx += f"\n- [{title(p)}]({rel})"
    write("MASTER_INDEX.md", idx)


def show(x):
    print(json.dumps(x, indent=1, ensure_ascii=False))


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        return print(__doc__)
    cmd, args, kb = argv[0], argv[1:], KB()
    if cmd == "build":
        render(kb)
        build_db(kb)
        cmd = "validate"
    if cmd == "validate":
        errs = validate(kb)
        print("\n".join(errs[:200]) or "OK: no errors")
        print(f"{len(errs)} error(s)")
        sys.exit(bool(errs))
    elif cmd == "stats":
        show(stats(kb))
    elif cmd == "search":
        # Rebuild when any input is newer than the database
        inputs = [p for p in ROOT.rglob("*") if p.suffix in (".json", ".md")]
        if not DB.exists() or max(p.stat().st_mtime for p in inputs) > DB.stat().st_mtime:
            build_db(kb)
        words = re.findall(r"\w+", " ".join(args))
        con = sqlite3.connect(DB)
        sql = ("SELECT kind, id, title, snippet(docs,3,'','','…',30) FROM docs "
               "WHERE docs MATCH ? ORDER BY bm25(docs,0,2,5,1) LIMIT 15")
        rows = []
        for joiner in (" AND ", " OR "):
            rows = con.execute(sql, (joiner.join(f'"{w}"' for w in words),)).fetchall() if words else []
            if rows:
                break
        for k, i, t, s in rows:
            print(f"[{k}] {i} — {t}\n    {' '.join(s.split())}")
        if not rows:
            print("No matches. Treat as UNKNOWN, not false.")
    elif cmd == "episode":
        show(kb.ep.get(args[0].upper()) or sys.exit("unknown episode"))
    elif cmd == "character":
        # "character sheldon food" filters; "character wil wheaton" is a full name
        try:
            c, word_filter = kb.resolve(" ".join(args)), False
        except SystemExit:
            c, word_filter = kb.resolve(args[0]), True
        show({k: v for k, v in kb.ch[c].items() if v})
        keys = [(e, k["why"]) for e in kb.episodes for k in e.get("key_for", []) if k["character"] == c]
        facts = [f for f in kb.facts if f["character"] == c]
        word = " ".join(args[1:]).lower() if word_filter else ""
        limit = None if word_filter else 25
        for label, rows in [
                ("Key episodes", [f"{e['id']} {e['title']}: {why}" for e, why in keys]),
                ("Facts", [f"{f['topic']}: {f['value']} [{f.get('episode', '-')}] {f['class']}" for f in facts])]:
            rows = [r for r in rows if word in r.lower()]
            print(f"\n{label} ({len(rows)}):")
            print("\n".join(rows[:limit]))
            if limit and len(rows) > limit:
                print(f"... {len(rows) - limit} more: kb.py character {c} WORD")
        print("\nRelationships:", ", ".join(r["id"] for r in kb.relationships if c in (r["a"], r["b"])))
    elif cmd == "relationship":
        pair = {kb.resolve(args[0]), kb.resolve(args[1])}
        show([r for r in kb.relationships if {r["a"], r["b"]} == pair])
    elif cmd == "relationships":
        c = kb.resolve(" ".join(args))
        for r in kb.relationships:
            if c in (r["a"], r["b"]):
                print(f"{r['id']}: {r['type']} — {r.get('end_status')}")
    elif cmd == "preference":
        c, word = kb.resolve(args[0]), " ".join(args[1:]).lower()
        show([f for f in kb.facts if f["character"] == c and f["category"] == "preference" and word in text_of(f).lower()])
    elif cmd == "timeline":
        word = " ".join(args).lower()
        for t in sorted(kb.timeline, key=lambda t: t.get("sort", t["date"])):
            if word in text_of(t).lower():
                print(f"{t['date']}: {t['event']} [{t.get('episode') or '-'}] {t['class']}/{t['canon']}")
    elif cmd == "conflicts":
        word = " ".join(args).lower()
        for c in kb.conflicts:
            if word in text_of(c).lower():
                print(f"{c['id']} {c['topic']} ({c['status']})")
                if word:
                    print("".join(f"    - {v}\n" for v in c["versions"]), end="")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except BrokenPipeError:  # output was piped into head
        sys.stderr.close()
