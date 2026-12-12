#!/usr/bin/env python3
"""Place a person on the four-level ladder from observed evidence.

Usage:
    python3 placement.py answers.json      score a filled-in answers file
    python3 placement.py --interview       answer six questions in the terminal
    python3 placement.py answers.json --json

The answers file format is in assets/placement-template.json. The "observed"
number is what an artifact shows. The "stated" number is the person's own
rating. Only "observed" counts. When fewer than four dimensions rest on checked
evidence, the working level is one below the computed level.

Stdlib only. Reads one file. Writes nothing.
"""
import argparse
import json
import sys

import accel_core as core


def interview(canon):
    """Ask the six questions. Everything gathered this way is STATED, so confidence will be Low."""
    print("Six questions. Pick the line that describes what you do today, not what you plan to do.\n")
    dims = {}
    for dim in canon["maturity"]["dimensions"]:
        print(f"{dim['label']}: {dim['question']}")
        for k in sorted(dim["levels"]):
            print(f"  {k}  {dim['levels'][k]}")
        while True:
            raw = input("Your answer (0 to 4): ").strip()
            if raw in dim["levels"]:
                break
            print("Please type a number from 0 to 4.")
        artifact = input(f"Name one thing that shows it ({dim['artifact']}) or press Enter: ").strip()
        dims[dim["id"]] = {"observed": int(raw), "stated": int(raw), "evidence": "STATED", "artifact": artifact}
        print()
    return {"dimensions": dims}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Compute the maturity index and level.")
    ap.add_argument("answers", nargs="?", help="answers JSON file")
    ap.add_argument("--interview", action="store_true", help="ask the questions in the terminal")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--canon", help="path to a canon.json (defaults to the skill copy)")
    args = ap.parse_args(argv)
    canon = core.load_canon(args.canon)
    try:
        if args.interview:
            answers = interview(canon)
        elif args.answers:
            with open(args.answers, encoding="utf-8") as fh:
                answers = json.load(fh)
        else:
            ap.error("give an answers file or use --interview")
        result = core.place(canon, answers)
    except (ValueError, OSError, json.JSONDecodeError) as err:
        print(f"Could not place: {err}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        sys.stdout.write(core.render_placement(canon, result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
