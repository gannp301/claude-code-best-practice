---
name: character-analysis
description: Analyze a Big Bang Theory character's personality, psychology, preferences, humor or development by season, using the researched knowledge base.
argument-hint: "[character] [aspect]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Character Analysis

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Run `python3 knowledge/tools/kb.py character <name>`. Read the file in its `dossier` field if there is one.
2. Open the key episodes that bear on the question with `kb.py episode <ID>`.
3. Say which seasons each trait applies to. Do not merge twelve seasons into one profile.
4. Separate canon from interpretation, and tie each interpretation to an episode. Do not diagnose.
