# The Big Bang Theory Knowledge Base

Consult this knowledge base before answering anything about The Big Bang Theory, Young Sheldon, or Georgie & Mandy's First Marriage. Do not answer from memory when a record exists, and say so when one does not.

## Retrieve (cheapest first)

Run from the repository root:

```
python3 knowledge/tools/kb.py search WORDS
python3 knowledge/tools/kb.py episode S01E01
python3 knowledge/tools/kb.py character sheldon [WORD]
python3 knowledge/tools/kb.py relationship sheldon penny
python3 knowledge/tools/kb.py preference sheldon [WORD]
python3 knowledge/tools/kb.py timeline [WORD]
python3 knowledge/tools/kb.py conflicts [WORD]
python3 knowledge/tools/kb.py stats
```

Open a Markdown file only after a search points to it. [MASTER_INDEX.md](MASTER_INDEX.md) lists them. Never load the whole base.

## Evidence rules

- Claim classes: CONFIRMED, STRONGLY SUPPORTED, INFERRED, DISPUTED, UNKNOWN, FAN THEORY, PRODUCTION ONLY.
- CONFIRMED means a cited source states it. Nobody working on this base has watched the episodes; all of it is secondary research.
- Canon tags: `tbbt`, `expanded`, `creator`, `production`, `interpretation`, `fan-theory`, `uncertain`.
- Keep retcons as conflicts in `data/conflicts.json`. Do not resolve them silently.
- Label psychology as interpretation and never present a diagnosis as fact.
- State the season when describing behaviour: characters change.
- Keep performers separate from characters.
- Write summaries in original words. No transcripts or long quotations.
- Unknown facts go to `data/gaps.json`, never into a dossier as a guess.

## Edit

1. JSON in `data/` is the source of truth. Files marked "Generated" are overwritten by `build`.
2. Hand-written analysis lives in the topic directories and is indexed automatically.
3. Every record cites IDs from `data/sources.json`.
4. Raise an episode's `status` only when the work is done: `metadata`, `summary`, `full`.
5. Run `python3 knowledge/tools/kb.py build` after every edit. It must report 0 errors.
6. Continue from [NEXT_SESSION.md](NEXT_SESSION.md), and update it before stopping.
