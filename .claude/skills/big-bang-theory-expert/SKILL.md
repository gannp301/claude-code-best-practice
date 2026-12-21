---
name: big-bang-theory-expert
description: Answer any question about The Big Bang Theory, its characters, episodes, trivia, running jokes or production from the researched knowledge base. Use for general TBBT questions that no narrower TBBT skill covers.
argument-hint: "[question]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Big Bang Theory Expert

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Run `python3 knowledge/tools/kb.py search <key words>`, then open the specific records it returns with `episode`, `character`, `relationship`, `preference` or `timeline`.
2. If the question is about a well-known inconsistency, also run `kb.py conflicts`.
3. Answer with episode IDs, and state the claim class whenever it is not CONFIRMED.
4. If nothing matches, say the base does not cover it. You may then research it with `/universe-research`, or offer an answer from general knowledge labelled as unverified.
