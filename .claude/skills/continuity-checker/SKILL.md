---
name: continuity-checker
description: Check a claim, script or story idea against Big Bang Theory and Young Sheldon continuity, and report contradictions and retcons.
argument-hint: "[claim or text]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Continuity Checker

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Split the text into separate checkable claims.
2. For each, run `python3 knowledge/tools/kb.py search <words>`, plus `timeline <word>` for dates and `conflicts` for known contradictions.
3. Give each claim a verdict: consistent, contradicts (with the episode), disputed in canon, or not covered.
4. Never report "consistent" because a search returned nothing. That is "not covered".
5. Keep TBBT and expanded-universe evidence separate.
