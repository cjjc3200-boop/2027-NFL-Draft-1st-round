# 2027 NFL Draft — First-Round Projection

A small Python script that ranks 2027 NFL Draft prospects by a weighted score and prints the top 32.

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

Every input is expected on a **0–100 scale**. The weights live at the top of `main.py` in the `WEIGHTS` dict — change them and the ranking changes.

> **This is a projection, not a prediction.** The script orders prospects by the numbers you feed it. It does not know about injuries, scheme fit, character, or anything a scout sees on film. Treat the output as one opinion among many, not a mock draft.

## How to run it

No dependencies — it uses only the Python standard library (Python 3.7+).

```bash
python main.py
```

It reads `data/prospects.csv` and prints the top 32 by score, highest first. If the file is empty, it tells you so.

## Where to get data

Fill `data/prospects.csv` yourself. Good starting points:

- **Grades** — draft-analyst big boards (PFF, ESPN, The Athletic); normalise each source to 0–100.
- **Combine scores** — NFL.com combine results; convert to a 0–100 composite of your choosing (e.g. relative athletic score).
- **Production** — college stats (sports-reference.com); build a 0–100 score per position.

Record where each row came from in the `source` column so you can audit it later.

## File format

`data/prospects.csv` — one row per prospect, with this header:

```
name,position,school,grade,combine_score,production_score,source
```

Example row:

```
Jane Doe,QB,State U,88.5,91.0,84.2,PFF big board + NFL.com combine
```

## Files

```
2027-NFL-Draft-1st-round/
├── README.md
├── main.py
└── data/
    └── prospects.csv
```
