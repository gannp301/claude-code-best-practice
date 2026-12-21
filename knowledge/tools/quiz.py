#!/usr/bin/env python3
"""Closed-book test helper for the knowledge base.

  quiz.py draw N OUT.json [independent|kb]   write N questions without answers
  quiz.py key OUT.json                       print the answers for a drawn set
"""
import json, random, sys
from pathlib import Path

QUESTIONS = Path(__file__).resolve().parent.parent / "data" / "questions.json"


def main(argv):
    if len(argv) < 2 or argv[0] not in ("draw", "key"):
        sys.exit(__doc__)
    qs = json.loads(QUESTIONS.read_text())
    if argv[0] == "key":
        ids = {q["id"] for q in json.loads(Path(argv[1]).read_text())}
        for q in qs:
            if q["id"] in ids:
                print(f"{q['id']}\tQ: {q['q']}\tA: {q['a']}\t[{q.get('episode', '-')}]")
        return
    origin = argv[3] if len(argv) > 3 else None
    pool = [q for q in qs if origin in (None, q["origin"])]
    drawn = random.sample(pool, min(int(argv[1]), len(pool)))
    Path(argv[2]).write_text(json.dumps(
        [{"id": q["id"], "category": q["category"], "q": q["q"]} for q in drawn], indent=1, ensure_ascii=False))
    print(f"{len(drawn)} questions written to {argv[2]}")


if __name__ == "__main__":
    main(sys.argv[1:])
