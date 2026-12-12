#!/usr/bin/env python3
"""Check an implementation package before it is handed over.

Usage:
    python3 check_package.py my-package.md
    python3 check_package.py my-package.md --level beginner

Checks, in order:
  1. All ten sections are present, in the canon order.
  2. The profile, workflow map and opportunity sections each carry evidence tags.
  3. The opportunity list does not exceed the cap for the level.
  4. A re-audit date is written as YYYY-MM-DD.
  5. No promise words (guaranteed, will 10x, risk-free).
  6. No em dash or en dash.

A pass means these checks found nothing. It does not mean the package is right.
Stdlib only. Reads one file. Writes nothing.
"""
import argparse
import re
import sys

import accel_core as core

PROMISES = re.compile(r"\b(guaranteed?|risk[- ]free|will 10x|will ten ?x|always works)\b", re.I)
DASHES = (chr(0x2014), chr(0x2013))


def sections(text):
    """Split on level-two headings. Returns a list of (title, body)."""
    found, title, body = [], None, []
    for line in text.splitlines():
        m = re.match(r"^##\s+(?:\d+\.\s*)?(.+?)\s*$", line)
        if m:
            if title is not None:
                found.append((title, "\n".join(body)))
            title, body = m.group(1), []
        elif title is not None:
            body.append(line)
    if title is not None:
        found.append((title, "\n".join(body)))
    return found


def check(text, canon, level=None):
    findings = []
    found = sections(text)
    titles = [t.lower() for t, _ in found]
    wanted = [s.lower() for s in canon["package_sections"]]
    positions = []
    for want in wanted:
        if want in titles:
            positions.append(titles.index(want))
        else:
            findings.append(f"missing section: {want}")
    if positions != sorted(positions):
        findings.append("sections are out of the canon order")
    bodies = {t.lower(): b for t, b in found}
    for want in wanted[:3]:
        body = bodies.get(want, "")
        if body and not any(tag in body for tag in core.EVIDENCE):
            findings.append(f"no evidence tag in section: {want}")
    if level:
        tier = next((t for t in canon["tiers"] if t["id"] == level), None)
        if tier is None:
            findings.append(f"unknown level: {level}")
        else:
            body = bodies.get(wanted[2], "")
            rows = [ln for ln in body.splitlines() if re.match(r"^\|\s*\d+\s*\|", ln)]
            if len(rows) > tier["opportunity_cap"]:
                findings.append(f"{len(rows)} opportunities listed, the {tier['label']} cap is {tier['opportunity_cap']}")
    if not re.search(r"re-audit[^\n]*\b\d{4}-\d{2}-\d{2}\b", text, re.I):
        findings.append("no re-audit date (write it as YYYY-MM-DD on a line that says re-audit)")
    for m in PROMISES.finditer(text):
        findings.append(f"promise wording: '{m.group(0)}'")
    if any(d in text for d in DASHES):
        findings.append("contains an em dash or an en dash")
    return findings


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check an implementation package.")
    ap.add_argument("package", help="package markdown file")
    ap.add_argument("--level", choices=["beginner", "intermediate", "advanced", "expert"])
    ap.add_argument("--canon", help="path to a canon.json (defaults to the skill copy)")
    args = ap.parse_args(argv)
    canon = core.load_canon(args.canon)
    try:
        with open(args.package, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as err:
        print(f"Could not read: {err}", file=sys.stderr)
        return 2
    findings = check(text, canon, args.level)
    for f in findings:
        print(f"FINDING: {f}")
    print(f"PACKAGE CHECK: {'FAIL' if findings else 'PASS'} ({len(findings)} findings in 6 checks)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
