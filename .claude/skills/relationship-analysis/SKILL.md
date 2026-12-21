---
name: relationship-analysis
description: Analyze how two Big Bang Theory characters relate, in each direction and over time, using the researched knowledge base.
argument-hint: "[character A] [character B]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Relationship Analysis

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Run `python3 knowledge/tools/kb.py relationship <a> <b>`. For a group question, use `kb.py relationships <name>`.
2. Open the turning-point episodes that matter.
3. Cover both directions separately: how A sees B, then how B sees A.
4. If the pair has no record, build the answer from `kb.py search <a> <b>`, mark it INFERRED, and offer to add a record.
