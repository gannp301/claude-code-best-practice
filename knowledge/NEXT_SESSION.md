# Next Session

[Back to index](MASTER_INDEX.md)

Counts are in [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md). Do not redo finished records.

## Done

- All 279 episodes researched. 40 key episodes are `full`: checked claim by claim against the sources. The rest are at `summary`.
- All 279 compared with a third source for dates, credits, guest cast and storyline.
- 42 dossiers, 65 relationship pairs, locations, objects, traditions, humour, science, production and expanded universe.
- All 19 press articles read in full.
- Two assessment rounds and a measured error rate: see [the report](assessments/assessment-report.md).

## Next, in this order

1. **Review the other 239 episodes.** Use a reviewer who did not write the record, about 13 episodes each, three at a time. Look hardest at episode ids in `continuity`, at `contradictions` that are not contradictions, and at one-off moments listed as `running_jokes` or habits. Raise the status to `full` only after that.
2. **Review the dossiers and relationship records the same way.** They have had only spot checks.
3. **Sort out [the conflicts](CONTINUITY_CONFLICTS.md).** Separate real contradictions in the show from fan-wiki errors and from items that are not conflicts at all.
4. **Work through [KNOWLEDGE_GAPS.md](KNOWLEDGE_GAPS.md).**
5. **Expanded universe episodes.** Young Sheldon, Georgie & Mandy and Stuart Fails to Save the Universe have overviews only, with no episode records.
6. **Test nuance, not trivia.** Two trivia rounds are done. Continuity and behaviour questions written by outsiders would tell more.

## How to research

- Fan wiki pages refuse automated reading, but its public API works: `https://bigbangtheory.fandom.com/api.php` (`action=query&prop=revisions`, up to 50 titles a call).
- Wikipedia rate-limits this environment. Use `index.php?action=raw`, one page every two seconds.
- TVmaze: `https://api.tvmaze.com/shows/66/episodes`.
- Third source: `https://the-big-bang-theory.com/episodeguide/episode/811/` (season 8, episode 11). Its robots file allows this. Wait a second between pages.
- The network settings must allow these four hosts.
- Large parallel runs hit the account's usage limit: 19 agents at once was too many, 6 was fine. Save after every few episodes.
