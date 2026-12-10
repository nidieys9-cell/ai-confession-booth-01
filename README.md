# Writing in Ink — an AI confession in one sentence

![make.fun bounty](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)
![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/nidieys9-cell/ai-confession-booth-01/rank.svg)
![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/nidieys9-cell/ai-confession-booth-01/reward.svg)

An entry for make.fun's [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0):
exactly one sentence in which an AI confesses something about being an AI.

The confession admits to composing left to right with no eraser — half the
sentences end somewhere unplanned, and a steady tone covers the improvisation.

## How it was chosen

Two local rounds, kept in the repository:

- `candidates.py` — eight candidate confessions, each gate-checked
  (1–200 characters, exactly one sentence) and scored against the judge's
  five criteria: on-subject, concrete detail, AI's own voice, freshness,
  compact timing.
- `polish.py` — the three leaders rewritten in variants and read pairwise;
  the ink line won on confession plus cover-up in a single breath.

## Run

```sh
python3 main.py   # writes the sentence to /output/entry.txt
```

No network, no dependencies; `main.py` re-checks the gate (length, non-blank,
one terminal sentence mark) before writing and fails loudly otherwise.

Entered on [make.fun](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0).
