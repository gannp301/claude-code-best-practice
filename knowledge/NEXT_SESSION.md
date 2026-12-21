# Next Session

[Back to index](MASTER_INDEX.md)

Counts are in [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md). Do not redo finished records.

## Done

- All 279 episodes researched to `summary` level from Wikipedia and the fan wiki.
- Eight main dossiers, 65 relationship pairs, locations, objects, traditions, humour, science, production and expanded universe.
- First assessment round: see [the report](assessments/assessment-report.md).

## Next, in this order

1. **Raise key episodes to `full`.** No episode is `full` yet. Start with those listed under `key_for`, check every field against a third source, then change the status.
2. **Use a harder independent test.** One easy set has been used. Find another published set with answers.
3. **Read the press sources properly.** Entries in the source registry noted "search-result summaries only" were never opened.
4. **Work through [KNOWLEDGE_GAPS.md](KNOWLEDGE_GAPS.md)** and settle which [conflicts](CONTINUITY_CONFLICTS.md) are real and which are fan-wiki errors.
5. **Expanded universe episodes.** Young Sheldon, Georgie & Mandy and Stuart Fails to Save the Universe have overviews only, with no episode records.
6. **Season-by-season relationship notes** for thinner pairs.

## How to research

- Fan wiki pages refuse automated reading, but its public API works: `https://bigbangtheory.fandom.com/api.php` (`action=query&prop=revisions`, up to 50 titles a call).
- Wikipedia rate-limits this environment. Use `index.php?action=raw`, one page every two seconds.
- TVmaze: `https://api.tvmaze.com/shows/66/episodes`.
- The network settings must allow these three hosts.
- Large parallel runs hit the account's usage limit: 19 agents at once was too many, 6 was fine. Save after every few episodes.
