# 2027 NFL Draft — First-Round Projection

Ranks 2027 NFL Draft prospects by a weighted score.

> **Note on the data:** `data/prospects.csv` holds **32 real 2027 draft prospects**, ordered by a consensus of public big boards as of November 2026 (Pro Football Network, NFL Draft Countdown, DraftTek and ESPN's Mel Kiper). Each player's `grade` is that consensus rank converted to a 0–100 scale. The NFL Combine isn't until February 2027, so `combine_score` and `production_score` are set equal to `grade` for now, which means the ranking currently matches the consensus order. Swap in real combine and production numbers as they come out and the weighted score takes over. The `source` column records all of this on every row.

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

## Example output

```
Rank  Score    Name                   Pos    School
--------------------------------------------------------------------
1     97.00    Jeremiah Smith         WR     Ohio State
2     96.20    Colin Simmons          EDGE   Texas
3     95.40    Dylan Stewart          EDGE   South Carolina
4     94.60    Leonard Moore          CB     Notre Dame
5     93.80    Drew Mestemaker        QB     Oklahoma State
...
32    72.20    Ty Benefield           S      LSU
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
