#!/usr/bin/env python3
"""Shared logic for the BHIL Personal Accelerator analysis tools.

Everything here is deterministic and reads its rules from canon.json, so the
skill, the command line tools and the documentation can never disagree about
a weight or a band. Stdlib only. No network. No writes unless a caller asks.
"""
import csv
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CANON_PATH = os.path.join(HERE, "..", "assets", "canon.json")
EVIDENCE = ["VERIFIED", "CORROBORATED", "STATED", "UNCORROBORATED", "INFERENCE"]
ORDER = ["KEEP_HUMAN", "ASSIST", "BUILD", "AUTOMATE"]
SCORED = ["structure", "context", "checkability", "safety", "value"]
TASK_COLUMNS = ["task", "per_month", "minutes"] + SCORED + [
    "regulated", "frontier", "core_skill", "evidence", "notes"]
YES = {"y", "yes", "true", "1", "x"}


def load_canon(path=None):
    """Load the locked rules. The copy inside the skill is generated from data/canon.json."""
    with open(path or CANON_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def version_line(canon):
    m = canon["meta"]
    return f"{m['name']} canon {m['ref']} v{m['version']} ({m['status']})"


def half_up(x):
    """Round half up. Python's round() rounds half to even, which would disagree with the browser tool."""
    return int(math.floor(x + 0.5))


def is_yes(value):
    return str(value or "").strip().lower() in YES


def derive(canon, dim_id, raw):
    """Turn a measured number (times a month, minutes) into rubric points 1 to 5."""
    rule = canon["suitability"]["derive"][dim_id]
    value = float(raw)
    if value < 0:
        raise ValueError(f"{rule['field']} cannot be negative")
    for bound, points in rule["below"]:
        if value < bound:
            return points
    return rule["otherwise"]


def band(canon, score):
    for d in canon["suitability"]["dispositions"]:
        if d["min"] <= score <= d["max"]:
            return d["id"]
    raise ValueError(f"score {score} is outside every band")


def disposition(canon, disp_id):
    return next(d for d in canon["suitability"]["dispositions"] if d["id"] == disp_id)


def cap(current, ceiling):
    """Return the lower of two dispositions. Gates only ever lower a disposition."""
    return ORDER[min(ORDER.index(current), ORDER.index(ceiling))]


def missing_fields(row):
    need = ["task", "per_month", "minutes"] + SCORED
    return [k for k in need if str(row.get(k) or "").strip() == ""]


def score_task(canon, row):
    """Score one task. Returns every number needed to show the arithmetic."""
    name = str(row.get("task") or "").strip()
    gaps = missing_fields(row)
    if gaps:
        raise ValueError(f"task '{name or '?'}' is missing: {', '.join(gaps)}")
    per_month = float(row["per_month"])
    minutes = float(row["minutes"])
    points = {"frequency": derive(canon, "frequency", per_month),
              "time_cost": derive(canon, "time_cost", minutes)}
    for key in SCORED:
        try:
            p = int(float(row[key]))
        except ValueError:
            raise ValueError(f"task '{name}': {key} must be a whole number from 1 to 5")
        if not 1 <= p <= 5:
            raise ValueError(f"task '{name}': {key} must be from 1 to 5, got {row[key]}")
        points[key] = p
    parts = {}
    for dim in canon["suitability"]["dimensions"]:
        parts[dim["id"]] = dim["weight"] * (points[dim["id"]] - 1) / 4
    score = max(1, half_up(sum(parts.values())))
    banded = band(canon, score)
    final = banded
    tripped = []
    checks = {
        "G1": is_yes(row.get("regulated")),
        "G2": is_yes(row.get("frontier")),
        "G3": is_yes(row.get("core_skill")),
        "G4": points["checkability"] <= 2,
        "G5": points["safety"] == 1,
    }
    for gate in canon["suitability"]["gates"]:
        if checks[gate["id"]]:
            lowered = cap(final, gate["effect"])
            if lowered != final or gate["id"] == "G1":
                tripped.append(gate["id"])
            final = lowered
    evidence = str(row.get("evidence") or "STATED").strip().upper()
    if evidence not in EVIDENCE:
        raise ValueError(f"task '{name}': evidence must be one of {', '.join(EVIDENCE)}")
    hours_year = per_month * 12 * minutes / 60
    kept = disposition(canon, final)["time_kept"]
    return {
        "task": name, "per_month": per_month, "minutes": minutes,
        "points": points, "parts": parts, "score": score,
        "band": banded, "final": final, "gates": tripped,
        "evidence": evidence, "notes": str(row.get("notes") or "").strip(),
        "hours_year": hours_year, "hours_back": hours_year * (1 - kept),
        "multiple": (1 / kept) if kept else 0.0,
        "ten_x": final == "AUTOMATE",
    }


def read_tasks(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def score_file(canon, path):
    """Score a task inventory. Rows that are not fully filled in are returned separately, never guessed."""
    scored, unscored = [], []
    for row in read_tasks(path):
        if not str(row.get("task") or "").strip():
            continue
        gaps = missing_fields(row)
        if gaps:
            unscored.append({"task": row["task"].strip(), "missing": gaps})
        else:
            scored.append(score_task(canon, row))
    scored.sort(key=lambda r: (-ORDER.index(r["final"]), -r["score"], -r["hours_back"], r["task"]))
    return scored, unscored


def arithmetic(canon, result):
    """One line that lets a reader check the score by hand."""
    bits = []
    for dim in canon["suitability"]["dimensions"]:
        p = result["points"][dim["id"]]
        bits.append(f"{dim['label']} {p} x{dim['weight']} = {result['parts'][dim['id']]:g}")
    return "; ".join(bits) + f"; total {sum(result['parts'].values()):g} -> {result['score']}"


def render_opportunities(canon, scored, unscored, limit=None):
    """Markdown report: ranked table, the arithmetic, gates, and an honest summary."""
    label = {d["id"]: d["label"] for d in canon["suitability"]["dispositions"]}
    gate_name = {g["id"]: g["name"] for g in canon["suitability"]["gates"]}
    rows = scored[:limit] if limit else scored
    out = ["# Ranked opportunity list", "", f"Rules: {version_line(canon)}", ""]
    if not scored:
        out += ["No task is fully scored yet. Result: INCONCLUSIVE.", ""]
    else:
        out += ["| # | Task | Score | Disposition | Gates | Hours a year now | Hours back (INFERENCE) | Evidence |",
                "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for i, r in enumerate(rows, 1):
            gates = ", ".join(r["gates"]) or "none"
            star = " (10X candidate)" if r["ten_x"] else ""
            out.append(f"| {i} | {r['task']} | {r['score']} | {label[r['final']]}{star} | {gates} | "
                       f"{r['hours_year']:.0f} | {r['hours_back']:.0f} | {r['evidence']} |")
        total = sum(r["hours_year"] for r in scored)
        back = sum(r["hours_back"] for r in scored)
        stated = sum(1 for r in scored if r["evidence"] in ("STATED", "UNCORROBORATED", "INFERENCE"))
        tenx = [r["task"] for r in scored if r["ten_x"]]
        out += ["", "## Summary", "",
                f"- Tasks scored: {len(scored)}",
                f"- Hours a year in these tasks today: {total:.0f}",
                f"- Hours a year you could get back if every recommendation works: {back:.0f} (INFERENCE, see the note below)",
                f"- 10X candidates: {', '.join(tenx) if tenx else 'none yet'}",
                f"- Rows that rest on unchecked evidence: {stated} of {len(scored)}",
                "", "Hours back multiplies today's hours by an assumed share of time saved for each "
                "disposition. It is a planning number. Measure the real figure for 30 days before you rely on it.",
                "", "## The arithmetic", ""]
        for r in rows:
            out.append(f"- **{r['task']}**: {arithmetic(canon, r)}. Band: {label[r['band']]}. "
                       f"Final: {label[r['final']]}.")
        hit = sorted({g for r in rows for g in r["gates"]})
        if hit:
            out += ["", "## Gates that changed a result", ""]
            plain = {g["id"]: g["plain"] for g in canon["suitability"]["gates"]}
            for g in hit:
                names = ", ".join(r["task"] for r in rows if g in r["gates"])
                out.append(f"- **{g} {gate_name[g]}** ({names}): {plain[g]}")
    if unscored:
        out += ["", "## Not scored yet", ""]
        for u in unscored:
            out.append(f"- {u['task']}: fill in {', '.join(u['missing'])}")
    return "\n".join(out) + "\n"


def tier_for(canon, index):
    for t in canon["tiers"]:
        if t["min"] <= index <= t["max"]:
            return t
    raise ValueError(f"index {index} is outside every tier")


def place(canon, answers):
    """Compute the maturity index and level from observed scores. Self-report never raises the index."""
    dims = canon["maturity"]["dimensions"]
    given = answers.get("dimensions", {})
    total, rows, verified = 0.0, [], 0
    ok = set(canon["maturity"]["confidence"]["counts_as_verified"])
    for dim in dims:
        entry = given.get(dim["id"])
        if entry is None:
            raise ValueError(f"missing dimension: {dim['id']}")
        observed = int(entry.get("observed", 0))
        if not 0 <= observed <= 4:
            raise ValueError(f"{dim['id']}: observed must be from 0 to 4")
        evidence = str(entry.get("evidence") or "STATED").upper()
        if evidence not in EVIDENCE:
            raise ValueError(f"{dim['id']}: evidence must be one of {', '.join(EVIDENCE)}")
        if evidence in ok:
            verified += 1
        part = dim["weight"] * observed / 4
        total += part
        rows.append({"id": dim["id"], "label": dim["label"], "weight": dim["weight"],
                     "observed": observed, "stated": entry.get("stated"), "evidence": evidence,
                     "part": part, "gap": dim["weight"] * (4 - observed) / 4,
                     "artifact": str(entry.get("artifact") or "").strip()})
    index = max(1, half_up(total))
    computed = tier_for(canon, index)
    high = verified >= canon["maturity"]["confidence"]["verified_needed"]
    ids = [t["id"] for t in canon["tiers"]]
    working_id = computed["id"] if high else ids[max(0, ids.index(computed["id"]) - 1)]
    working = next(t for t in canon["tiers"] if t["id"] == working_id)
    by = {r["id"]: r["observed"] for r in rows}
    flags = []
    if by["automation"] >= 3 and by["discernment"] <= 1:
        flags.append("SELF_AUTOMATION")
    biggest = max(rows, key=lambda r: (r["gap"], -dims.index(next(d for d in dims if d["id"] == r["id"]))))
    return {"index": index, "computed": computed["label"], "working": working["label"],
            "working_id": working_id, "confidence": "High" if high else "Low",
            "verified": verified, "rows": rows, "flags": flags, "biggest_gap": biggest["label"]}


def render_placement(canon, result):
    out = ["# Level placement", "", f"Rules: {version_line(canon)}", "",
           f"- Maturity index: **{result['index']}** of 100",
           f"- Computed level: **{result['computed']}**",
           f"- Confidence: **{result['confidence']}** ({result['verified']} of 6 dimensions rest on checked evidence)",
           f"- Working level for this package: **{result['working']}**",
           f"- Biggest gap: **{result['biggest_gap']}**", "",
           "| Dimension | Observed (0 to 4) | Self-rating (STATED) | Evidence | Points |",
           "| --- | --- | --- | --- | --- |"]
    for r in result["rows"]:
        stated = "" if r["stated"] is None else r["stated"]
        out.append(f"| {r['label']} | {r['observed']} | {stated} | {r['evidence']} | {r['part']:g} of {r['weight']} |")
    if result["confidence"] == "Low":
        out += ["", canon["maturity"]["confidence"]["rule"]]
    for f in result["flags"]:
        plain = next(x["plain"] for x in canon["maturity"]["flags"] if x["id"] == f)
        out += ["", f"**Flag {f}:** {plain}"]
    return "\n".join(out) + "\n"
