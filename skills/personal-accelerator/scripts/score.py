#!/usr/bin/env python3
"""Score a task inventory on the locked rubric and rank the opportunities.

Usage:
    python3 score.py tasks.csv                  print the ranked report
    python3 score.py tasks.csv --out report.md  write the report to a file
    python3 score.py tasks.csv --json           machine-readable results
    python3 score.py tasks.csv --top 3          only the top three (Beginner packages)

The CSV columns are listed in assets/task-inventory-template.csv. Frequency and
time are worked out from per_month and minutes, so you only judge five things
per task on a 1 to 5 scale. Stdlib only. Reads one file. Writes only with --out.
"""
import argparse
import json
import sys

import accel_core as core


def main(argv=None):
    ap = argparse.ArgumentParser(description="Rank tasks by how well they suit AI help.")
    ap.add_argument("csv", help="task inventory CSV")
    ap.add_argument("--out", help="write the markdown report here")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--top", type=int, help="show only the top N tasks")
    ap.add_argument("--canon", help="path to a canon.json (defaults to the skill copy)")
    args = ap.parse_args(argv)
    canon = core.load_canon(args.canon)
    try:
        scored, unscored = core.score_file(canon, args.csv)
    except (ValueError, OSError) as err:
        print(f"Could not score: {err}", file=sys.stderr)
        return 2
    if args.json:
        text = json.dumps({"canon": core.version_line(canon), "scored": scored,
                           "unscored": unscored}, indent=2) + "\n"
    else:
        text = core.render_opportunities(canon, scored, unscored, args.top)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {args.out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
