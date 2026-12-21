---
name: episode-research
description: Look up, identify or research a Big Bang Theory episode by number, title or plot, and extend its record from cited sources.
argument-hint: "[S01E01 | title | plot detail]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Episode Research

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Look up: `python3 knowledge/tools/kb.py episode <ID>`, or `kb.py search <title or plot words>` to identify it.
2. If the status is `full`, answer from the record.
3. To extend a record, find at least two independent sources, register each in `knowledge/data/sources.json`, and edit `knowledge/data/episodes/season-NN.json` in original words.
4. Raise `status` only when the work is done, then run `kb.py build` and confirm 0 errors.
