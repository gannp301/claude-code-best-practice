---
name: universe-research
description: Research new Big Bang Theory universe facts from the web, including Young Sheldon, Georgie & Mandy and production history, and add them to the knowledge base.
argument-hint: "[topic]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Universe Research

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Read `knowledge/NEXT_SESSION.md`, and run `python3 knowledge/tools/kb.py search <topic>` so finished work is not repeated.
2. Research with at least two independent sources. Fan discussion is only a lead.
3. Register sources in `knowledge/data/sources.json`, then add facts, timeline events or conflicts with a claim class and canon tag.
4. Put anything unverifiable in `knowledge/data/gaps.json`.
5. Run `kb.py build`, confirm 0 errors, and update `NEXT_SESSION.md`.
