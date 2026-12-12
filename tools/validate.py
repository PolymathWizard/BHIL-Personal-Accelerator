#!/usr/bin/env python3
"""Design invariants for the canon, the skill and the repository.

    python3 tools/validate.py

Fails when the canon breaks a rule (weights that do not sum to 100, bands with
gaps), when the skill breaks the Agent Skills limits (name, description length,
body length, missing reference files), or when a markdown link points nowhere.
A pass means these checks found nothing. Stdlib only.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_NAME = "personal-accelerator"
SKILL = os.path.join(ROOT, "skills", SKILL_NAME)
SKIP_DIRS = {".git", "site", "__pycache__", "node_modules", "dist"}
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)\)|!\[[^\]]*\]\(([^)\s]+)\)")
ORDER = ["KEEP_HUMAN", "ASSIST", "BUILD", "AUTOMATE"]


def load_canon():
    with open(os.path.join(ROOT, "data", "canon.json"), encoding="utf-8") as fh:
        return json.load(fh)


def contiguous(bands, lo, hi):
    spans = sorted((b["min"], b["max"]) for b in bands)
    if spans[0][0] != lo or spans[-1][1] != hi:
        return False
    return all(a[1] + 1 == b[0] for a, b in zip(spans, spans[1:]))


def check_canon(c):
    v = []
    s, m = c["suitability"], c["maturity"]
    if sum(d["weight"] for d in s["dimensions"]) != 100:
        v.append("suitability weights must sum to 100")
    if sum(d["weight"] for d in m["dimensions"]) != 100:
        v.append("maturity weights must sum to 100")
    for d in s["dimensions"]:
        if sorted(d["anchors"]) != ["1", "2", "3", "4", "5"]:
            v.append(f"suitability dimension {d['id']} needs anchors 1 to 5")
    for d in m["dimensions"]:
        if sorted(d["levels"]) != ["0", "1", "2", "3", "4"]:
            v.append(f"maturity dimension {d['id']} needs levels 0 to 4")
    if not contiguous(s["dispositions"], 1, 100):
        v.append("disposition bands must cover 1 to 100 with no gap or overlap")
    if not contiguous(c["tiers"], 1, 100):
        v.append("level bands must cover 1 to 100 with no gap or overlap")
    if sorted(d["id"] for d in s["dispositions"]) != sorted(ORDER):
        v.append("dispositions must be exactly AUTOMATE, BUILD, ASSIST, KEEP_HUMAN")
    kept = {d["id"]: d["time_kept"] for d in s["dispositions"]}
    if any(not 0 < kept.get(k, 0) <= 1 for k in ORDER):
        v.append("time_kept must be above 0 and at most 1")
    elif [kept[k] for k in ORDER] != sorted((kept[k] for k in ORDER), reverse=True):
        v.append("a stronger disposition may not keep more time than a weaker one")
    for g in s["gates"]:
        if g["effect"] not in ORDER or g["effect"] == "AUTOMATE":
            v.append(f"gate {g['id']} must lower a result, never raise it")
    for key in ("frequency", "time_cost"):
        steps = s["derive"][key]["below"]
        if [b for b, _ in steps] != sorted(b for b, _ in steps) or [p for _, p in steps] != [1, 2, 3, 4]:
            v.append(f"derive rule for {key} must rise through points 1 to 4")
    if [p["id"] for p in c["prompts"]] != [f"P{n:02d}" for n in range(1, 12)]:
        v.append("the prompt set must be P01 to P11 in order")
    phase_names = {p["name"] for p in c["phases"]}
    if len(c["phases"]) != 7 or "".join(p["letter"] for p in c["phases"]) != "COMPASS":
        v.append("the seven phases must spell COMPASS")
    for p in c["prompts"]:
        if p["phase"] not in phase_names:
            v.append(f"{p['id']} names an unknown phase")
    if len(c["package_sections"]) != 10:
        v.append("the package must have ten sections")
    if [e["tag"] for e in c["evidence_tiers"]] != ["VERIFIED", "CORROBORATED", "STATED", "UNCORROBORATED", "INFERENCE"]:
        v.append("the five evidence tiers must appear in the house order")
    caps = [t["opportunity_cap"] for t in c["tiers"]]
    if caps != sorted(caps):
        v.append("opportunity caps must not shrink as levels rise")
    return v


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if re.match(r"^[A-Za-z_-]+:", line):
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return meta, m.group(2)


def check_skill(c):
    v = []
    path = os.path.join(SKILL, "SKILL.md")
    if not os.path.exists(path):
        return ["skills/personal-accelerator/SKILL.md is missing"]
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    meta, body = frontmatter(text)
    if meta is None:
        return ["SKILL.md has no frontmatter"]
    name, desc = meta.get("name", ""), meta.get("description", "")
    if name != SKILL_NAME:
        v.append("skill name must match its folder")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name) or "claude" in name or "anthropic" in name:
        v.append("skill name breaks the naming rule")
    if not 1 <= len(desc) <= 1024:
        v.append(f"skill description must be 1 to 1024 characters, got {len(desc)}")
    if "<" in desc or ">" in desc:
        v.append("skill description may not contain angle brackets")
    if len(body.splitlines()) > 500:
        v.append("SKILL.md body is over 500 lines")
    for ref in sorted(set(re.findall(r"(?:references|assets|scripts)/[A-Za-z0-9_.-]*[A-Za-z0-9]", text))):
        if not os.path.exists(os.path.join(SKILL, ref)):
            v.append(f"SKILL.md mentions {ref}, which does not exist")
    refs = os.path.join(SKILL, "references")
    for fname in sorted(os.listdir(refs)) if os.path.isdir(refs) else []:
        with open(os.path.join(refs, fname), encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        if len(lines) > 100 and not any(ln.strip().lower() == "## contents" for ln in lines):
            v.append(f"references/{fname} is over 100 lines and has no Contents section")
        if f"references/{fname}" not in text:
            v.append(f"references/{fname} is never mentioned in SKILL.md")
    for t in c["tiers"]:
        if not os.path.exists(os.path.join(refs, f"tier-{t['id']}.md")):
            v.append(f"missing level playbook: references/tier-{t['id']}.md")
    if c["meta"]["version"] not in text:
        v.append("SKILL.md does not carry the canon version")
    return v


def check_prompts(c):
    v = []
    folder = os.path.join(ROOT, "prompts")
    names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
    for p in c["prompts"]:
        hits = [n for n in names if n.startswith(p["id"] + "-")]
        if len(hits) != 1:
            v.append(f"expected exactly one prompt file for {p['id']}")
            continue
        with open(os.path.join(folder, hits[0]), encoding="utf-8") as fh:
            head = fh.readline()
        if p["name"].lower() not in head.lower():
            v.append(f"{hits[0]} title does not match the canon name '{p['name']}'")
    # Chat-only prompts restate the rules in plain text, so check they still match the canon.
    for fname in ("P01-canon-lock.md", "quick-start.md"):
        path = os.path.join(folder, fname)
        if not os.path.exists(path):
            v.append(f"prompts/{fname} is missing")
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        dims = list(c["suitability"]["dimensions"])
        if fname.startswith("P01"):
            dims += c["maturity"]["dimensions"]
            if c["meta"]["version"] not in text:
                v.append(f"prompts/{fname} does not carry the canon version")
        for d in dims:
            if f"{d['label']} ({d['weight']})" not in text:
                v.append(f"prompts/{fname} does not state '{d['label']} ({d['weight']})'")
    return v


def check_links():
    v = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(base, name)
            with open(path, encoding="utf-8") as fh:
                text = re.sub(r"```.*?```", "", fh.read(), flags=re.S)
            for m in LINK.finditer(text):
                target = (m.group(1) or m.group(2)).split("#")[0]
                if not target or re.match(r"^[a-z]+:", target):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                    v.append(f"{os.path.relpath(path, ROOT)}: broken link to {target}")
    return v


def check_figures():
    """Every support graphic exists as PNG and SVG, is catalogued, and is used somewhere."""
    v = []
    base = os.path.join(ROOT, "docs", "assets", "figures")
    pngs = sorted(f[:-4] for f in os.listdir(os.path.join(base, "png")) if f.endswith(".png"))
    svgs = sorted(f[:-4] for f in os.listdir(os.path.join(base, "svg")) if f.endswith(".svg"))
    if pngs != svgs:
        v.append("figure PNG and SVG sets differ")
    ids = [s.split("_")[0] for s in pngs]
    if ids != [f"SG{n:02d}" for n in range(1, len(ids) + 1)]:
        v.append("figures must be numbered SG01 upward with no gaps")
    with open(os.path.join(ROOT, "docs", "figures.md"), encoding="utf-8") as fh:
        catalogue = fh.read()
    used = ""
    for rel in ("README.md", "SUPPORT.md", "examples/README.md"):
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            used += fh.read()
    for folder, _dirs, files in os.walk(os.path.join(ROOT, "docs")):
        for name in files:
            if name.endswith(".md") and name != "figures.md":
                with open(os.path.join(folder, name), encoding="utf-8") as fh:
                    used += fh.read()
    for stem in pngs:
        if f"`{stem}`" not in catalogue:
            v.append(f"{stem} is not listed in docs/figures.md")
        if f"{stem}.png" not in used:
            v.append(f"{stem} is not used on any page")
    return v


def check_resources():
    """The resource library parses, its scores reproduce, and every supplement entry is well formed."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import resources_lib as rl
    v = []
    quadra, directory, findings = rl.load_quadra()
    v += [f"QUADRA arithmetic: {f}" for f in findings]
    if len(quadra) != 17:
        v.append("the QUADRA roster must have 17 scored resources")
    if sorted(r["rank"] for r in quadra) != list(range(1, 18)):
        v.append("QUADRA ranks must run 1 to 17")
    supp = rl.load_supplement()
    seen = set()
    for r in supp["resources"]:
        rid = r.get("id", "?")
        if rid in seen:
            v.append(f"duplicate resource id {rid}")
        seen.add(rid)
        if r.get("level") not in rl.LEVELS:
            v.append(f"{rid}: level must be one of the four levels")
        dims = r.get("dimensions", [])
        if not 1 <= len(dims) <= 2 or any(d not in rl.DIMENSIONS for d in dims):
            v.append(f"{rid}: needs one or two valid dimensions")
        if not str(r.get("url", "")).startswith("https://"):
            v.append(f"{rid}: address must start with https://")
        if r.get("url_status") not in ("opened", "seen", "not_opened"):
            v.append(f"{rid}: url_status must be opened, seen or not_opened")
        if any(ch not in supp["meta"]["topic_flags"] for ch in r.get("topics", "")):
            v.append(f"{rid}: unknown topic letter")
        for field in ("name", "provider", "price", "evidence", "description", "strength", "caution", "currency"):
            if not str(r.get(field, "")).strip():
                v.append(f"{rid}: {field} is empty")
    for r in quadra + supp["resources"]:
        if r["level"] not in rl.LEVELS or any(d not in rl.DIMENSIONS for d in r["dimensions"]):
            v.append(f"{r['id']}: bad level or dimension mapping")
    with open(os.path.join(ROOT, rl.REPORT), encoding="utf-8") as fh:
        report = fh.read()
    for banned in ("Price anchor", "Target coordinates", "For BHIL as a new entrant"):
        if banned in report:
            v.append(f"the public QUADRA copy contains internal strategy text: '{banned}'")
    return v


def main():
    c = load_canon()
    groups = [("canon", check_canon(c)), ("skill", check_skill(c)),
              ("prompts", check_prompts(c)), ("links", check_links()), ("figures", check_figures()), ("resources", check_resources())]
    count = 0
    for label, violations in groups:
        for item in violations:
            print(f"VIOLATION [{label}]: {item}")
            count += 1
    print(f"VALIDATE: {'FAIL' if count else 'PASS'} ({count} violations in {len(groups)} check groups)")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
