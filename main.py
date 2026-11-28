#!/usr/bin/env python3
"""Rank 2027 NFL Draft prospects by a weighted score.

    score = 0.50 * grade + 0.20 * combine_score + 0.30 * production_score

Each input is expected on a 0-100 scale. Prints the top 32 prospects.

This is a projection, not a prediction.

Usage:
    python main.py

Reads: data/prospects.csv
Columns: name, position, school, grade, combine_score, production_score, source

Standard library only.
"""

import csv
import os
import sys

# --- Tunable knobs ----------------------------------------------------------
WEIGHTS = {
    "grade": 0.50,
    "combine_score": 0.20,
    "production_score": 0.30,
}
TOP_N = 32
DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "prospects.csv"
)
REQUIRED_COLUMNS = [
    "name",
    "position",
    "school",
    "grade",
    "combine_score",
    "production_score",
    "source",
]
# ---------------------------------------------------------------------------


def load_prospects(path):
    """Read the CSV into a list of dict rows. Returns [] if missing/empty."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("Add rows to it and run again. See README.md for the format.")
        return []

    rows = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns = reader.fieldnames or []
        missing = [c for c in REQUIRED_COLUMNS if c not in columns]
        if missing:
            print("CSV is missing required column(s): %s" % ", ".join(missing))
            return []
        for row in reader:
            rows.append(row)
    return rows


def weighted_score(row):
    """Weighted score for one prospect, or None if the numbers are unusable."""
    try:
        grade = float(row["grade"])
        combine = float(row["combine_score"])
        production = float(row["production_score"])
    except (TypeError, ValueError):
        return None
    return (
        grade * WEIGHTS["grade"]
        + combine * WEIGHTS["combine_score"]
        + production * WEIGHTS["production_score"]
    )


def main():
    print("2027 NFL Draft -- First-Round Projection")
    print(
        "Weighted score: grade %.0f%%, combine %.0f%%, production %.0f%%"
        % (
            WEIGHTS["grade"] * 100,
            WEIGHTS["combine_score"] * 100,
            WEIGHTS["production_score"] * 100,
        )
    )
    print("A projection based on the numbers -- not a prediction.\n")

    prospects = load_prospects(DATA_FILE)
    if not prospects:
        print("No prospects to rank. The data file is empty or unreadable.")
        return 0

    scored = []
    skipped = 0
    for row in prospects:
        score = weighted_score(row)
        if score is None:
            skipped += 1
            continue
        scored.append((score, row))

    if not scored:
        print("No rows had usable numeric scores. Check the data file.")
        return 0

    scored.sort(key=lambda item: item[0], reverse=True)

    print("%-5s %-8s %-22s %-6s %s" % ("Rank", "Score", "Name", "Pos", "School"))
    print("-" * 68)
    for rank, (score, row) in enumerate(scored[:TOP_N], start=1):
        print(
            "%-5d %-8.2f %-22s %-6s %s"
            % (
                rank,
                score,
                row["name"][:22],
                row["position"][:6],
                row["school"],
            )
        )

    print("\n%d prospect(s) ranked." % len(scored))
    if skipped:
        print("%d row(s) skipped for unusable scores." % skipped)
    if len(scored) < TOP_N:
        print("Note: fewer than %d prospects in the file." % TOP_N)
    return 0


if __name__ == "__main__":
    sys.exit(main())
