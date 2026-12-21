# Assessment Report

[Back to index](../MASTER_INDEX.md)

## Round 1: 2026-12-21

A fresh agent answered 91 questions using only `kb.py` and the files it pointed to. It was told not to use memory, the web or the answer file, and to answer NOT FOUND when the base had no support. The answers were then graded by hand against the key.

| Set | Asked | Correct | Not found | Wrong |
|---|---|---|---|---|
| Independent, written by an outside trivia site | 36 | 32 (89%) | 4 | 0 |
| Own questions, 5 from each of 11 categories | 55 | 54 (98%) | 0 | 1 |

### What was missed

| Question | Cause | Action |
|---|---|---|
| Laundry-room sign wording | Not in the sources used | Logged as a gap |
| Real food on set | Production detail not covered | Logged as a gap |
| Franchise Jim Parsons had not watched | Not covered, and the quiz claim is unverified | Logged as a gap |
| Season it became CBS's top show | Not covered; Wikipedia only partly supports the quiz answer | Added what Wikipedia says, logged as a gap |
| Nut that harms Howard | Ambiguous question: peanuts in S01E16, pistachios in S09E21 | Question reworded |

## Round 2: 2026-12-21

Forty questions from three independent JetPunk quizzes, which publish how many players answered each one correctly. A different fresh agent answered under the same rules.

| Set | Asked | Correct | Partial | Not found | Human average |
|---|---|---|---|---|---|
| JetPunk, three quizzes | 40 | 39 (98%) | 1 | 0 | about 54% |

- **Partial:** the number of celebrities with restraining orders against Sheldon. No record gives a total, so the agent counted the names.
- All ten questions that fewer than 40% of players got right were answered correctly.

## How far to trust these scores

- The 98% shows that records can be found again. It does **not** show they are right, because the questions came from the same records.
- The independent scores are the better signal: 71 of 76 across both rounds. The questions come from fan and trivia sites of modest reliability, and were reworded for this base.
- The rule against using memory was an instruction, not something enforced. Some easy independent answers could reflect the model's own knowledge.
- Quiz questions favour memorable facts. They do not test nuance, tone or long-range continuity.
- The comparison with human players is loose: they answered from memory against a clock, while the agent could search.
- Interpretive questions (psychology, predictions) were graded for agreement with the base, not against an outside expert.

This is evidence of good coverage and retrieval. It is not evidence of mastery.

## Other checks

- **Structure:** `kb.py validate` checks ids, sources, episode references, claim classes, season lengths and links.
- **Originality:** of about 21,000 episode strings, 43 shared nine or more consecutive words with a source, mostly names and lists.
- **Accuracy sample:** four episodes chosen at random (S01E08, S04E17, S08E15, S11E09) were compared with their source text by hand. No errors were found in the main storylines or the facts checked. The later claim-by-claim review did find small faults in S08E15, so that quick check was too light.
- **Third source:** all 279 episodes were compared with an independent fan-site guide. Every air date matched. Two director credits disagree and are logged as conflicts, one incomplete writing credit was completed, and several misspelled names were fixed.

## Measured error rate

Three reviewers who had not written the records checked 40 key episodes claim by claim against the source text.

| Seasons | Episodes | Claims checked | Wrong | Unsupported | Imprecise |
|---|---|---|---|---|---|
| 1 to 4 | 13 | 793 | 5 | 6 | 20 |
| 5 to 8 | 13 | 642 | 4 | 9 | 15 |
| 9 to 12 | 14 | 865 | 3 | 4 | 16 |
| **Total** | **40** | **2,300** | **12 (0.5%)** | **19 (0.8%)** | **51 (2.2%)** |

All were corrected, and these 40 episodes are now `full`. The other 239 have not had this review. If they are similar, expect roughly one wrong or unsupported claim per episode or slightly fewer.

- The reviewers were AI agents, and counts depend on how they split sentences into claims.
- "Correct" means faithful to the sources. An error shared by the sources would not be caught.
- The weakest spots were continuity notes (wrong episode cited), "contradictions" that were not contradictions, and one-off moments labelled as habits or running jokes.

## Repeat the test

```
python3 knowledge/tools/quiz.py draw 40 /tmp/set.json independent
python3 knowledge/tools/quiz.py key /tmp/set.json
```

Give the drawn file to a fresh agent with the rules above, grade it, then append to `data/assessment-results.json` and run `kb.py build`.
