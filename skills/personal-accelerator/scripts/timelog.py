#!/usr/bin/env python3
"""Turn a simple time log into a draft task inventory.

Keep a log for one or two weeks with three columns: date, task, minutes.
This tool groups the entries, works out how often each task happens and how
long it takes, and writes a task inventory with those two numbers filled in.
You then judge the five 1 to 5 columns and run score.py.

Usage:
    python3 timelog.py week-log.csv                     print the draft inventory
    python3 timelog.py week-log.csv --out my-tasks.csv  write it to a file

Because the numbers come from a log, each row is tagged VERIFIED when the task
appears three or more times and UNCORROBORATED when it appears once or twice.
Stdlib only. Reads one file. Writes only with --out.
"""
import argparse
import csv
import io
import re
import sys
from datetime import date

import accel_core as core


def normalise(name):
    """Group 'Weekly status report 14 Nov' with 'weekly status report' by dropping dates and numbers."""
    text = re.sub(r"\d+", " ", name.lower())
    text = re.sub(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\b", " ", text)
    text = re.sub(r"[^a-z ]+", " ", text)
    return " ".join(text.split())


def clean_label(name):
    """Readable task name with dates removed: 'Status report 09 Oct' becomes 'Status report'."""
    text = re.sub(r"\d[\d/.-]*", " ", name)
    text = re.sub(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\b", " ", text, flags=re.I)
    return " ".join(text.split()) or name


def parse_day(raw):
    return date.fromisoformat(raw.strip()[:10])


def summarise(rows):
    groups = {}
    days = []
    for row in rows:
        name = str(row.get("task") or "").strip()
        if not name:
            continue
        key = normalise(name) or name.lower()
        minutes = float(row.get("minutes") or 0)
        day = parse_day(row["date"])
        days.append(day)
        g = groups.setdefault(key, {"label": name, "count": 0, "minutes": 0.0})
        g["count"] += 1
        g["minutes"] += minutes
    if not days:
        return [], 0
    # Round the window up to whole weeks, so four Fridays count as four weeks and not twenty-two days.
    span = max(7, -(-((max(days) - min(days)).days + 1) // 7) * 7)
    out = []
    for g in groups.values():
        per_month = g["count"] * 30.4 / span
        out.append({"task": clean_label(g["label"]),
                    "per_month": round(per_month, 1),
                    "minutes": round(g["minutes"] / g["count"]),
                    "count": g["count"],
                    "evidence": "VERIFIED" if g["count"] >= 3 else "UNCORROBORATED",
                    "notes": f"{g['count']} {'entry' if g['count'] == 1 else 'entries'} in a {span // 7}-week log"})
    out.sort(key=lambda r: -(r["per_month"] * r["minutes"]))
    return out, span


def to_csv(items):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=core.TASK_COLUMNS, extrasaction="ignore", lineterminator="\n")
    writer.writeheader()
    for item in items:
        writer.writerow(item)
    return buf.getvalue()


def main(argv=None):
    ap = argparse.ArgumentParser(description="Draft a task inventory from a time log.")
    ap.add_argument("log", help="CSV with date, task, minutes columns")
    ap.add_argument("--out", help="write the draft inventory CSV here")
    args = ap.parse_args(argv)
    try:
        items, span = summarise(core.read_tasks(args.log))
    except (ValueError, KeyError, OSError) as err:
        print(f"Could not read the log: {err}. Expected columns: date (YYYY-MM-DD), task, minutes.", file=sys.stderr)
        return 2
    text = to_csv(items)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        print(f"Wrote {len(items)} tasks from {span} days of log to {args.out}.")
        print("Next: fill in structure, context, checkability, safety and value (1 to 5), then run score.py.")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
