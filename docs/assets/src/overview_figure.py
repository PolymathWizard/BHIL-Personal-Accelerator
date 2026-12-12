#!/usr/bin/env python3
"""Generate docs/assets/compass-overview.svg from data/canon.json.

    python3 docs/assets/src/overview_figure.py

Seven phases across the top, four levels as rising steps below. BHIL palette:
paper, ink and a single blue. Square corners, hairlines. Stdlib only.
"""
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(ROOT, "docs", "assets", "compass-overview.svg")
INK, NAVY, BLUE, LINE, PAPER, SOFT = "#0A0A0A", "#0D1B2E", "#2E80B0", "#D9D9D4", "#FAFAF7", "#F1F1EC"
SANS = "'IBM Plex Sans', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'IBM Plex Mono', Menlo, Consolas, monospace"
W, H = 1200, 600


def text(x, y, s, size=14, fill=INK, family=SANS, weight=400, anchor="start", spacing=0):
    extra = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def main():
    with open(os.path.join(ROOT, "data", "canon.json"), encoding="utf-8") as fh:
        canon = json.load(fh)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-labelledby="t d"><title id="t">COMPASS overview</title>'
         f'<desc id="d">Seven phases from Calibrate to Sustain run left to right. Below them, four levels rise from '
         f'Beginner to Expert, each with the tools it assumes.</desc>',
         f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
         text(40, 46, "THE METHOD", 12, BLUE, MONO, 500, spacing=2),
         text(40, 76, "Seven phases, eleven prompts, rules locked first", 22, INK, weight=500)]
    by_phase = {}
    for p in canon["prompts"]:
        by_phase.setdefault(p["phase"], []).append(p["id"])
    gap, bw, bh, x0, y0 = 12, 149, 118, 40, 104
    for i, ph in enumerate(canon["phases"]):
        x = x0 + i * (bw + gap)
        fill = NAVY if i == 0 else PAPER
        fg = "#FFFFFF" if i == 0 else INK
        sub = "#C9D6E2" if i == 0 else "#555555"
        o.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        o.append(text(x + 14, y0 + 44, ph["letter"], 34, BLUE if i else "#FFFFFF", MONO, 500))
        o.append(text(x + 14, y0 + 74, ph["name"], 17, fg, weight=500))
        o.append(text(x + 14, y0 + 98, " ".join(by_phase.get(ph["name"], [])), 12, sub, MONO))
        if i < len(canon["phases"]) - 1:
            ax = x + bw + 1
            o.append(f'<path d="M{ax} {y0 + bh / 2} h{gap - 3}" stroke="{INK}" stroke-width="1"/>')
            o.append(f'<path d="M{ax + gap - 6} {y0 + bh / 2 - 4} l5 4 l-5 4" fill="none" stroke="{INK}" stroke-width="1"/>')
    stops = [p["id"] for p in canon["prompts"] if p["checkpoint"]]
    o.append(text(40, y0 + bh + 28, "A person approves after " + ", ".join(stops) + ". Gates can lower a result and never raise one.",
                  14, "#333333"))
    o.append(f'<line x1="40" y1="{y0 + bh + 48}" x2="{W - 40}" y2="{y0 + bh + 48}" stroke="{INK}" stroke-width="1"/>')
    ly = y0 + bh + 78
    o.append(text(40, ly, "THE LEVELS", 12, BLUE, MONO, 500, spacing=2))
    o.append(text(40, ly + 30, "Placed from samples of your work, not from self-rating", 22, INK, weight=500))
    base, sw, sgap = H - 40, 268, 16
    heights = [96, 126, 156, 186]
    for i, t in enumerate(canon["tiers"]):
        x = 40 + i * (sw + sgap)
        h = heights[i]
        y = base - h
        fill = [SOFT, "#E4ECF2", BLUE, NAVY][i]
        fg = INK if i < 2 else "#FFFFFF"
        sub = "#444444" if i < 2 else "#DCE8F0"
        o.append(f'<rect x="{x}" y="{y}" width="{sw}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="1"/>')
        o.append(text(x + 14, y + 26, f"INDEX {t['min']} TO {t['max']}", 11, sub, MONO, 500, spacing=1.5))
        o.append(text(x + 14, y + 54, t["label"], 21, fg, weight=500))
        tools = ", ".join(t["tools"][:4])
        words, lines, cur = tools.split(" "), [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 34:
                lines.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        for n, ln in enumerate(lines[:3]):
            o.append(text(x + 14, y + 78 + n * 18, ln, 13, sub))
    o.append("</svg>")
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(o) + "\n")
    print(f"wrote {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
