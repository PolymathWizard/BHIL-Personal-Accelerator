#!/usr/bin/env python3
"""Find a learning resource for a level and a gap.

Usage:
    python3 resources.py --level beginner --free
    python3 resources.py --dimension discernment --confirmed
    python3 resources.py --level intermediate --neutral --top 5

Filters the resource library that ships with the skill (assets/resources.json).
Each entry was scored in the BHIL QUADRA report of December 2026 or verified
in the supplement that followed. Prices and addresses change: check the page.
Stdlib only. Reads one file. Writes nothing. No network.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "assets", "resources.json")
LEVELS = ["beginner", "intermediate", "advanced", "expert"]
DIMS = {"delegation": "Delegation", "description": "Description", "discernment": "Discernment", "diligence": "Diligence",
        "systems": "Systems", "automation": "Automation and building"}
NEUTRAL = ("tool-agnostic", "multi-tool", "multi-vendor", "mostly tool-agnostic")


def load(path=DATA):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def pick(items, level=None, dimension=None, free=False, confirmed=False, neutral=False):
    out = []
    for r in items:
        if level and r["level"].lower() != level:
            continue
        if dimension and DIMS[dimension] not in r["dimensions"]:
            continue
        if free and not r["free"]:
            continue
        if confirmed and r["url_status"] == "not_opened":
            continue
        if neutral and not r["tied_to"].lower().startswith(NEUTRAL):
            continue
        out.append(r)
    lead = DIMS.get(dimension)
    out.sort(key=lambda r: (r.get("reference_only", False), r["dimensions"].index(lead) if lead else 0, LEVELS.index(r["level"].lower()), not r["free"],
                            -(r["composite"] or 0), r["name"]))
    return out


def render(data, rows, top=None):
    shown = rows[:top] if top else rows
    out = ["# Learning resources", "", f"Library observed {data['observed']}. {len(rows)} match, {len(shown)} shown.", ""]
    if not rows:
        out += ["Nothing in the library matches those filters. Result: INCONCLUSIVE.",
                "That is a gap in the library, not proof that no such resource exists. Loosen a filter and try again.", ""]
        return "\n".join(out)
    out += ["| Resource | Level | Develops | Price | Address checked | Caution |", "| --- | --- | --- | --- | --- | --- |"]
    status = {"opened": "yes", "seen": "yes", "listed": "as listed", "not_opened": "no"}
    for r in shown:
        out.append(f"| [{r['name']}]({r['url']}) | {r['level']} | {', '.join(r['dimensions'])} | {r['price']} | "
                   f"{status[r['url_status']]} | {r['caution']} |")
    out += ["", "Level and area are BHIL's mapping (INFERENCE). Check the price and the date on the page before you start.", ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Find a course or guide for your level and your biggest gap.")
    ap.add_argument("--level", choices=LEVELS)
    ap.add_argument("--dimension", choices=sorted(DIMS), help="the area you most want to build")
    ap.add_argument("--free", action="store_true", help="only entries with a free route")
    ap.add_argument("--confirmed", action="store_true", help="leave out entries whose address was not opened")
    ap.add_argument("--neutral", action="store_true", help="only entries not tied to one vendor's tool (supplement entries only)")
    ap.add_argument("--top", type=int, help="show only the first N")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        data = load()
    except (OSError, json.JSONDecodeError) as err:
        print(f"Could not read the library: {err}", file=sys.stderr)
        return 2
    rows = pick(data["resources"], args.level, args.dimension, args.free, args.confirmed, args.neutral)
    if args.json:
        print(json.dumps(rows[:args.top] if args.top else rows, indent=1))
    else:
        sys.stdout.write(render(data, rows, args.top))
    return 0


if __name__ == "__main__":
    sys.exit(main())
