---
name: behavioral-prediction
description: Predict how Big Bang Theory characters would react in a hypothetical situation, grounded in episode evidence.
argument-hint: "[situation, season if known]"
allowed-tools: Read, Grep, Glob, Bash(python3 knowledge/tools/kb.py *)
---

# Behavioral Prediction

Evidence rules are in `knowledge/CLAUDE.md`. Follow them.

1. Read `knowledge/psychology/behavioral-reasoning-framework.md`.
2. Fix the season. If none is given, choose one and say so.
3. Retrieve each character (`python3 knowledge/tools/kb.py character <name>`), the pairings present (`relationship <a> <b>`), and comparable past situations (`search <words>`).
4. Follow the framework's output format. Label the result a prediction, cite the precedents, and give an alternative reaction and a confidence level.
