# 2027 NFL Draft — First-Round Projection

Ranks 2027 NFL Draft prospects by a weighted score.

> **Note on the data:** this repo ships with a small set of **illustrative placeholder** prospects so the script runs and the output shape is visible. The names are real 2027-eligible players, but the `grade`, `combine_score` and `production_score` values are made up. Replace them with your own scouted numbers. The `source` column on every row exists so you can record where each figure came from.

## What the weighted score means

Each prospect gets one number, blended from three inputs:

| Input | Weight |
|---|---|
| `grade` | **50%** |
| `combine_score` | **20%** |
| `production_score` | **30%** |

```
score = 0.50 * grade + 0.20 * combine_score + 0.30 * production_score
```

Every input is on a **0–100 scale**. The weights live at the top of `main.py` in the `WEIGHTS` dict — change them and the ranking changes.

> **This is a projection, not a prediction.** The script orders prospects by the numbers you feed it. It knows nothing about injuries, scheme fit, character, or anything a scout sees on film. Treat the output as one opinion among many, not a mock draft.

## Example output (placeholder data)

```
Rank  Score    Name                   Pos    School
--------------------------------------------------------------------
1     94.30    Jeremiah Smith         WR     Ohio State
2     89.20    Caleb Downs            S      Ohio State
3     88.80    Arch Manning           QB     Texas
4     87.20    Carnell Tate           WR     Ohio State
5     83.80    Dylan Raiola           QB     Nebraska
```

With the default 50/20/30 weights, a high grade dominates: an elite grade plus solid production beats a great combine score alone.

## How to run it

No dependencies — standard library only (Python 3.7+):

```bash
python main.py
```

Reads `data/prospects.csv`, prints the top 32 by score, highest first. If the file is empty, it tells you so. Rows with non-numeric scores are skipped and counted.

## Where to get real data

- **Grades** — draft-analyst big boards (PFF, ESPN, The Athletic); normalise each source to 0–100.
- **Combine scores** — NFL.com combine results; convert to a 0–100 composite (e.g. relative athletic score).
- **Production** — college stats (sports-reference.com); build a 0–100 score per position.

Record the source of every row in the `source` column so you can audit it later.

## File format

`data/prospects.csv` — one row per prospect:

```
name,position,school,grade,combine_score,production_score,source
```

## Files

```
2027-NFL-Draft-1st-round/
├── README.md
├── main.py
└── data/
    └── prospects.csv
```
