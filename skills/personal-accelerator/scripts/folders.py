#!/usr/bin/env python3
"""Find the documents you keep remaking, using file names and dates only.

Point this at a work folder. It never opens a file. It reads names, extensions
and modified dates, then groups files whose names differ only by a date, a
number or a version marker. A family of similar files is a recurring output,
and a recurring output is usually the best place to start with AI.

Usage:
    python3 folders.py ~/Documents/Work
    python3 folders.py ~/Documents/Work --min 4 --out families.md

Stdlib only. Reads directory listings. Writes only with --out.
"""
import argparse
import os
import re
import sys
from datetime import datetime

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".obsidian", ".Trash", "Library"}
NOISE = re.compile(r"\b(v|ver|version|rev|draft|final|copy|new|old|edit|edited)\b")
MONTHS = re.compile(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\b")
QUARTER = re.compile(r"\bq[1-4]\b")


def family_key(filename):
    """Reduce 'Status Report 2026-11-14 v2 FINAL.docx' to 'status report|.docx'."""
    stem, ext = os.path.splitext(filename.lower())
    stem = re.sub(r"[_\-.()\[\]]+", " ", stem)
    stem = re.sub(r"\d+", " ", stem)
    stem = QUARTER.sub(" ", MONTHS.sub(" ", NOISE.sub(" ", stem)))
    words = [w for w in stem.split() if len(w) > 1]
    return (" ".join(words), ext)


def scan(root):
    families = {}
    total = 0
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for name in files:
            if name.startswith("."):
                continue
            key = family_key(name)
            if not key[0]:
                continue
            try:
                mtime = os.path.getmtime(os.path.join(base, name))
            except OSError:
                continue
            total += 1
            fam = families.setdefault(key, {"count": 0, "first": mtime, "last": mtime, "sample": name})
            fam["count"] += 1
            fam["first"] = min(fam["first"], mtime)
            fam["last"] = max(fam["last"], mtime)
    return families, total


def cadence(count, first, last):
    days = max(1.0, (last - first) / 86400)
    return count * 30.4 / days if count > 1 and days >= 7 else None


def render(root, families, total, minimum):
    rows = []
    for (stem, ext), fam in families.items():
        if fam["count"] >= minimum:
            rows.append((fam["count"], stem, ext, fam, cadence(fam["count"], fam["first"], fam["last"])))
    rows.sort(key=lambda r: (-r[0], r[1]))
    out = ["# Recurring document families", "",
           f"Folder: `{root}`. Files looked at: {total}. Names and dates only, no file was opened.", ""]
    if not rows:
        out += [f"No family of {minimum} or more similar files was found. Result: INCONCLUSIVE.",
                "That does not mean you have no recurring work. Try a time log (timelog.py) instead.", ""]
        return "\n".join(out)
    out += ["| Family | Type | Files | About how often | Latest | Example | Evidence |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    for count, stem, ext, fam, per_month in rows:
        often = f"{per_month:.1f} a month" if per_month else "unclear"
        latest = datetime.fromtimestamp(fam["last"]).strftime("%Y-%m-%d")
        out.append(f"| {stem} | {ext or 'none'} | {count} | {often} | {latest} | {fam['sample']} | VERIFIED |")
    out += ["", "Each family is a candidate row for your task inventory. The file count is VERIFIED. "
            "How long each one takes is not in the file system, so ask yourself or keep a time log.", ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Find recurring documents from file names and dates.")
    ap.add_argument("folder", help="folder to scan")
    ap.add_argument("--min", type=int, default=3, help="smallest family to report (default 3)")
    ap.add_argument("--out", help="write the markdown report here")
    args = ap.parse_args(argv)
    root = os.path.abspath(os.path.expanduser(args.folder))
    if not os.path.isdir(root):
        print(f"Not a folder: {root}", file=sys.stderr)
        return 2
    families, total = scan(root)
    text = render(root, families, total, args.min)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {args.out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
