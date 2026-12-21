# Behavioral Reasoning Framework

[Back to index](../MASTER_INDEX.md)

Use this to predict how characters would act in a situation the show never depicted. The output is always a prediction, never canon.

## Step 1: Fix the moment

Choose a season, or better, a point between two episodes. The same trigger gets a different answer in Season 2 and Season 11. If the request gives no season, choose one, state it, and say what would change in another era.

Then list what is already true at that point: who is dating or married, who lives where, what each person's career looks like, and which quarrels are open. Use `kb.py timeline` and the season pages.

## Step 2: Retrieve before reasoning

| Need | Command |
|---|---|
| Character history and preferences | `kb.py character NAME` |
| Current dynamic, in both directions | `kb.py relationship A B` |
| Comparable past situations | `kb.py search WORDS` |
| Unsettled facts that could mislead | `kb.py conflicts` |

Find at least two precedents: one that supports the obvious prediction and one that cuts against it. If only the first exists, lower the confidence.

## Step 3: Weigh the drivers

Score each driver for each character present as low, medium or high.

| Driver | Question |
|---|---|
| Goal | What does this person want right now, in this scene? |
| Threat | What do they stand to lose: status, routine, a relationship, self-image? |
| Audience | Who is watching, and whose opinion matters to them? |
| Investment | Is this a stranger, a rival, or someone they love? |
| Recency | What just happened to them? |
| Growth | What have they already learned by this season? |
| Skill | Can they read the situation at all, or will they misread it? |

When drivers conflict, investment and recency usually beat habit. A catchphrase or a ritual is a default for low-stakes scenes, not a prediction for high-stakes ones.

## Step 4: Separate public from private

Write three reactions for each character:

1. **Immediate:** what they say or do in the first moments.
2. **Private:** what they feel but do not say, or say only to one particular confidant.
3. **Later:** what they do after a night, a talk with a friend, or a consequence.

Name the confidant. Much of the show's movement comes from who a character goes to next.

## Step 5: Run the interaction

Predict the exchange, not a set of separate reactions. Ask who escalates, who mediates, who makes it worse by helping, and who benefits. Check each step against the pair records.

## Step 6: Test the prediction

- **Stereotype test:** would a parody of this character do exactly this? If so, look for the precedent that complicates it.
- **Era test:** would it still be true three seasons earlier? If yes, growth has probably been ignored.
- **Swap test:** could another character be substituted without changing the text? If yes, it is too generic.
- **Evidence test:** does every key claim cite an episode?

## Confidence

| Level | Requirement |
|---|---|
| High | Two or more close precedents from the same era, and no counter-example |
| Medium | One close precedent, or several from another era |
| Low | Built from general traits only, or the precedents conflict |

## Output format

```
PREDICTION (not canon)
Setting: season or episode window, who is present
State of play: relevant relationships and open conflicts
Per character: immediate / private / later
Likely course and consequences
Most plausible alternative, and what would trigger it
Precedents: episode ids, including at least one counter-example
Confidence: level and reason
```

## Limits

- The evidence is secondary: plot summaries capture what characters do better than tone, pauses or expressions.
- Sitcom characters sometimes act for the sake of a joke. One-off behaviour is weak evidence.
- Expanded-universe history can explain an adult reaction, but label it and keep it separate from what the original series established.
