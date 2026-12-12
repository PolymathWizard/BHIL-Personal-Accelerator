#!/usr/bin/env python3
"""BHIL Personal Accelerator support graphics SG01 to SG14.

Writes self-contained SVG (brand fonts embedded) to ./out/svg and 2x PNG to ./out/png.
Register: BHIL Brand Guidelines v1.0, white ground, 760x460 logical canvas.

Unlike the rest of this repository, this script is not stdlib-only. It needs the
three brand fonts from npm, Python Playwright and Chrome. No gate depends on it.

Most figures read data/canon.json and the worked example, so a rules change
shows up here on the next run. The table in docs/figures.md says which.
"""
import base64
import json
import os
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
OUT = os.path.join(HERE, "out")
sys.path.insert(0, os.path.join(ROOT, "skills", "personal-accelerator", "scripts"))
import accel_core as core  # noqa: E402

W, H = 760, 460
INK, NAVY = "#0A0A0A", "#0D1B2E"
BLUE, BLUE2, BLUE3, BRIGHT = "#4FA3D1", "#2E80B0", "#1E3A5F", "#6CC0E8"
COPPER, STONE, RULE, PAPER3, WHITE = "#D97757", "#6B6258", "#D9D9D4", "#F3F3F0", "#FFFFFF"

FONTS = [
    ("Newsreader", 400, "normal", "newsreader/files/newsreader-latin-400-normal.woff2"),
    ("Newsreader", 500, "normal", "newsreader/files/newsreader-latin-500-normal.woff2"),
    ("Newsreader", 400, "italic", "newsreader/files/newsreader-latin-400-italic.woff2"),
    ("IBM Plex Sans", 400, "normal", "ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2"),
    ("IBM Plex Sans", 600, "normal", "ibm-plex-sans/files/ibm-plex-sans-latin-600-normal.woff2"),
    ("IBM Plex Mono", 400, "normal", "ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2"),
    ("IBM Plex Mono", 500, "normal", "ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2"),
]
FAM = {
    "serif": "'Newsreader',Georgia,serif",
    "sans": "'IBM Plex Sans',Helvetica,Arial,sans-serif",
    "mono": "'IBM Plex Mono',Menlo,monospace",
}

with open(os.path.join(ROOT, "data", "canon.json"), encoding="utf-8") as _fh:
    CANON = json.load(_fh)
META = CANON["meta"]
SOURCE = f"SOURCE  BHIL PERSONAL ACCELERATOR CANON {META['ref']} V{META['version']} · {META['status']} · DECEMBER 2026"


def font_css():
    css = []
    for fam, wt, st, path in FONTS:
        with open(os.path.join(HERE, "node_modules/@fontsource", path), "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        css.append(f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};"
                   f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "".join(css)


def wrap(s, n):
    """Greedy word wrap by character count."""
    lines, cur = [], ""
    for word in s.split():
        if cur and len(cur) + 1 + len(word) > n:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        lines.append(cur)
    return lines


class Fig:
    def __init__(self, num, section, title, dek, source=SOURCE):
        self.num, self.el = num, []
        self.chevron(36, 24.5)
        self.t(46, 30, f"FIG. {num:02d} · {section}", "mono", 7.5, BLUE2, w=500, ls=0.22)
        self.t(36, 58, title, "serif", 20.5, INK, w=500)
        self.t(36, 77, dek, "serif", 12, STONE, italic=True)
        self.line(36, 420, 724, 420, RULE)
        self.t(36, 437, source, "mono", 6.3, STONE, ls=0.2)
        self.t(724, 437, "BHIL · HUMAN-DIRECTED. AI-ENABLED. COMMERCIALLY TESTED.",
               "mono", 6.3, INK, anchor="end", ls=0.2, w=500)

    def chevron(self, x, y, c=BLUE2, s=5):
        self.el.append(f'<path d="M{x},{y} l{s},{s*0.6:.1f} l-{s},{s*0.6:.1f} z" fill="{c}"/>')

    def t(self, x, y, s, fam="sans", size=8, fill=INK, w=400, anchor="start", ls=0, italic=False):
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        l = f' letter-spacing="{ls}em"' if ls else ""
        i = ' font-style="italic"' if italic else ""
        self.el.append(f'<text x="{x}" y="{y}" font-family="{FAM[fam]}" font-size="{size}" font-weight="{w}" '
                       f'fill="{fill}"{a}{l}{i}>{escape(str(s))}</text>')

    def ts(self, x, y, lines, lh=10, **kw):
        for i, s in enumerate(lines):
            self.t(x, y + i * lh, s, **kw)

    def line(self, x1, y1, x2, y2, c=RULE, sw=1, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = f' marker-end="url(#a{c[1:]})"' if arrow else ""
        self.el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}"{d}{m}/>')

    def path(self, d, c=BLUE2, sw=1, dash=None, arrow=False):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        m = f' marker-end="url(#a{c[1:]})"' if arrow else ""
        self.el.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"{da}{m}/>')

    def rect(self, x, y, w, h, c=BLUE2, fill="none", sw=1, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        st = f'stroke="{c}" stroke-width="{sw}"' if c else 'stroke="none"'
        self.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {st}{da}/>')

    def diamond(self, x, y, r=5, c=COPPER, fill=COPPER):
        self.el.append(f'<path d="M{x},{y-r} L{x+r},{y} L{x},{y+r} L{x-r},{y} z" fill="{fill}" stroke="{c}"/>')

    def tag(self, x, y, s, c=BLUE2, fill="none", tc=None, anchor="start", size=6.3):
        """Small mono caps tag in a hairline box. x is the left edge, or the right edge when anchor is end."""
        w = len(s) * size * 0.72 + 10
        x0 = x - w if anchor == "end" else x
        self.rect(x0, y - 8.5, w, 12, c, fill)
        self.t(x0 + w / 2, y, s, "mono", size, tc or c, w=500, anchor="middle", ls=0.08)
        return w

    def svg(self, fonts):
        cols = [BLUE2, COPPER, STONE, INK, BLUE3, NAVY]
        markers = "".join(
            f'<marker id="a{c[1:]}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0,0.8 L7.5,4 L0,7.2 z" fill="{c}"/></marker>' for c in cols)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
                f"<defs><style>{fonts}</style>{markers}</defs>"
                f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' + "".join(self.el) + "</svg>")


DISP = {d["id"]: d for d in CANON["suitability"]["dispositions"]}
DISP_STYLE = {  # stroke, fill, text
    "AUTOMATE": (NAVY, NAVY, WHITE),
    "BUILD": (BLUE2, BLUE2, WHITE),
    "ASSIST": (BLUE2, PAPER3, INK),
    "KEEP_HUMAN": (COPPER, WHITE, INK),
}
SHORT = {"AUTOMATE": "AUTOMATE", "BUILD": "BUILD", "ASSIST": "ASSIST", "KEEP_HUMAN": "KEEP HUMAN"}


# ---------------------------------------------------------------------------
def sg01():
    f = Fig(1, "THE METHOD", "Seven phases, eleven prompts, and four stops for a person",
            "COMPASS runs left to right. The rules are locked in the first prompt, before any of your work is looked at.")
    phases = CANON["phases"]
    bw, gap, y, bh = 91, 8.5, 104, 62
    for i, ph in enumerate(phases):
        x = 36 + i * (bw + gap)
        first = i == 0
        f.rect(x, y, bw, bh, NAVY if first else BLUE2, NAVY if first else "none")
        f.t(x + 9, y + 27, ph["letter"], "mono", 21, WHITE if first else BLUE2, w=500)
        f.t(x + 9, y + 47, ph["name"].upper(), "sans", 8, WHITE if first else INK, w=600, ls=0.06)
        if i < len(phases) - 1:
            f.line(x + bw + 1, y + bh / 2, x + bw + gap - 1.5, y + bh / 2, INK, 0.8, arrow=True)
        rows = [p for p in CANON["prompts"] if p["phase"] == ph["name"]]
        for n, p in enumerate(rows):
            ry = y + bh + 22 + n * 34
            f.line(x, ry - 12, x + bw, ry - 12, RULE)
            f.t(x, ry, p["id"], "mono", 7, BLUE2, w=500, ls=0.1)
            if p["checkpoint"]:
                f.diamond(x + bw - 5, ry - 3, 4)
            f.ts(x, ry + 11, wrap(p["name"], 19), 9, fam="sans", size=7.6, fill=INK)
    f.t(36, 312, "LOCKED IN P01, BEFORE ANY DATA", "mono", 6.3, BLUE3, w=500, ls=0.18)
    x = 36
    for label in ("7 WEIGHTS", "4 BANDS", "5 GATES", "4 LEVELS", "5 EVIDENCE TAGS", "10 PACKAGE SECTIONS"):
        x += f.tag(x, 332, label, NAVY, NAVY, WHITE, size=6.8) + 8
    f.t(x + 4, 332, "One file. Nothing changes after the inventory starts.", "serif", 10, STONE, italic=True)
    f.rect(36, 352, 688, 50, None, PAPER3)
    f.diamond(52, 370, 4.5)
    stops = ", ".join(p["id"] for p in CANON["prompts"] if p["checkpoint"])
    f.t(64, 373, f"A PERSON APPROVES AFTER {stops}", "mono", 7, INK, w=500, ls=0.12)
    f.t(64, 390, "Consent, your level, the ranking and the package. Nothing is sent, scheduled or deleted without a yes.",
        "sans", 8, STONE)
    return f


def sg02():
    s = CANON["suitability"]
    f = Fig(2, "SCORING", "Seven questions score a task, and two of them are measured",
            "Each gets 1 to 5 points. Frequency and time come from numbers you can log. You judge the other five.")
    ask = {"frequency": "How many times a month?", "time_cost": "How many minutes each time?",
           "structure": "How alike is it each time?", "context": "Could an AI read what it needs?",
           "checkability": "Would you spot a mistake cheaply?", "safety": "What happens if a wrong one goes out?",
           "value": "Who would notice if it were twice as good?"}
    f.t(36, 104, "DIMENSION", "mono", 6.3, BLUE3, w=500, ls=0.18)
    f.t(206, 104, "WEIGHT", "mono", 6.3, BLUE3, w=500, ls=0.18)
    f.t(452, 104, "THE QUESTION", "mono", 6.3, BLUE3, w=500, ls=0.18)
    for i, d in enumerate(s["dimensions"]):
        y = 112 + i * 36
        f.line(36, y, 724, y, RULE)
        measured = d["id"] in s["derive"]
        f.t(36, y + 21, d["label"], "sans", 9.2, INK, w=600)
        f.rect(206, y + 11, d["weight"] * 11, 14, NAVY if measured else BLUE2, NAVY if measured else BLUE2)
        f.t(206 + d["weight"] * 11 + 7, y + 22, str(d["weight"]), "mono", 9, INK, w=500)
        f.tag(392, y + 22, "MEASURED" if measured else "JUDGED", NAVY if measured else BLUE2, anchor="start")
        f.t(452, y + 22, ask[d["id"]], "serif", 10.5, INK, italic=True)
    y = 112 + 7 * 36
    f.line(36, y, 724, y, RULE)
    f.rect(36, y + 12, 688, 30, None, PAPER3)
    f.t(48, y + 31, "SCORE = SUM OF WEIGHT × (POINTS − 1) ÷ 4, ROUNDED HALF UP, MINIMUM 1.  WEIGHTS TOTAL 100.",
        "mono", 7, INK, w=500, ls=0.1)
    return f


def sg03():
    s = CANON["suitability"]
    f = Fig(3, "BANDS AND GATES", "Four bands, and five gates that can only lower a result",
            "The score picks a band. Then each gate that applies sets a ceiling. No gate ever raises a task.")
    x0, x1, y, h = 36, 724, 104, 40
    px = (x1 - x0) / 100
    for d in sorted(s["dispositions"], key=lambda d: d["min"]):
        c, fill, tc = DISP_STYLE[d["id"]]
        xa, xb = x0 + (d["min"] - 1) * px, x0 + d["max"] * px
        f.rect(xa, y, xb - xa, h, c, fill, dash="3 2" if d["id"] == "KEEP_HUMAN" else None)
        f.t(xa + 9, y + 17, SHORT[d["id"]], "mono", 7.5, tc, w=500, ls=0.14)
        f.t(xa + 9, y + 31, f"{d['min']} to {d['max']}", "sans", 8.5, tc)
        f.t(xa, y + h + 11, str(d["min"]), "mono", 6.5, STONE)
    f.t(x1, y + h + 11, "100", "mono", 6.5, STONE, anchor="end")
    ty = 182
    f.t(36, ty, "GATE", "mono", 6.3, BLUE3, w=500, ls=0.18)
    f.t(190, ty, "WHEN IT APPLIES", "mono", 6.3, BLUE3, w=500, ls=0.18)
    f.t(724, ty, "CEILING", "mono", 6.3, BLUE3, w=500, ls=0.18, anchor="end")
    short = {"G1": "Health, personal, financial or client data, and no approved place to process it",
             "G2": "New number judgment, facts that cannot be looked up, or subtle cause and effect",
             "G3": "The expertise people pay you for",
             "G4": "You could not cheaply tell that the output was wrong (checkability 1 or 2)",
             "G5": "A mistake could not be undone (safety 1)"}
    for i, g in enumerate(s["gates"]):
        ry = ty + 8 + i * 34
        f.line(36, ry, 724, ry, RULE)
        f.t(36, ry + 21, g["id"], "mono", 8.5, BLUE2, w=500)
        f.t(58, ry + 21, g["name"], "sans", 9.2, INK, w=600)
        f.t(190, ry + 21, short[g["id"]], "sans", 8.4, STONE)
        c, fill, tc = DISP_STYLE[g["effect"]]
        f.tag(724, ry + 21, SHORT[g["effect"]], c, fill, tc, anchor="end")
    f.line(36, ty + 8 + 5 * 34, 724, ty + 8 + 5 * 34, RULE)
    f.t(36, 404, "A task still marked Automate after every gate is a 10X candidate. That is a claim about one task, never a whole job.",
        "serif", 10.5, INK, italic=True)
    return f


def sg04():
    f = Fig(4, "THE LEVELS", "Four levels, each with its own tools and its own package",
            "Your level decides how much you are handed. A lower level gets a shorter plan, never a lesser one.")
    cw, gap, base = 163, 12, 404
    heights = [226, 250, 274, 298]
    styles = [(BLUE2, WHITE, INK, STONE), (BLUE2, PAPER3, INK, STONE), (BLUE2, BLUE2, WHITE, "#E3F0F7"), (NAVY, NAVY, WHITE, BRIGHT)]
    centre = {"beginner": "Three habits in 30 days", "intermediate": "Projects in real use in 60 days",
              "advanced": "Work that starts without you", "expert": "A system that improves itself"}
    for i, t in enumerate(CANON["tiers"]):
        c, fill, tc, sc = styles[i]
        x, h = 36 + i * (cw + gap), heights[i]
        y = base - h
        f.rect(x, y, cw, h, c, fill)
        f.t(x + 11, y + 18, f"INDEX {t['min']} TO {t['max']}", "mono", 6.5, sc, w=500, ls=0.16)
        f.t(x + 11, y + 42, t["label"], "serif", 18, tc, w=500)
        f.ts(x + 11, y + 58, wrap(centre[t["id"]], 30), 10, fam="serif", size=9.6, fill=sc, italic=True)
        f.line(x + 11, y + 72, x + cw - 11, y + 72, sc, 0.6)
        f.t(x + 11, y + 87, "TOOLS", "mono", 6, sc, w=500, ls=0.18)
        f.ts(x + 11, y + 100, wrap(", ".join(t["tools"]), 31), 10.5, fam="sans", size=8, fill=tc)
        f.t(x + 11, y + 150, "OPPORTUNITIES SHOWN", "mono", 6, sc, w=500, ls=0.18)
        f.t(x + 11, y + 170, str(t["opportunity_cap"]), "mono", 15, tc, w=500)
        f.t(x + 11, y + 190, "MOVES UP WHEN", "mono", 6, sc, w=500, ls=0.18)
        f.ts(x + 11, y + 203, wrap(t["graduation"][0], 31)[:3], 10.5, fam="sans", size=8, fill=tc)
    return f


def sg05():
    with open(os.path.join(ROOT, "examples", "maya-placement.json"), encoding="utf-8") as fh:
        res = core.place(CANON, json.load(fh))
    f = Fig(5, "PLACEMENT", "The level comes from the work. Self-rating never counts.",
            "The worked example, an invented operations manager. Bars are what her samples showed. Diamonds are her own rating.")
    sx, unit = 270, 62
    f.t(36, 104, "DIMENSION", "mono", 6.3, BLUE3, w=500, ls=0.18)
    f.t(196, 104, "WEIGHT", "mono", 6.3, BLUE3, w=500, ls=0.18)
    for n in range(5):
        f.t(sx + n * unit, 104, str(n), "mono", 6.5, STONE, anchor="middle")
    f.t(724, 104, "EVIDENCE", "mono", 6.3, BLUE3, w=500, ls=0.18, anchor="end")
    for i, r in enumerate(res["rows"]):
        y = 112 + i * 38
        f.line(36, y, 724, y, RULE)
        f.t(36, y + 23, r["label"], "sans", 9.2, INK, w=600)
        f.t(196, y + 23, str(r["weight"]), "mono", 8.5, STONE)
        for n in range(5):
            f.line(sx + n * unit, y + 8, sx + n * unit, y + 30, RULE, 0.6)
        if r["observed"]:
            f.rect(sx, y + 13, r["observed"] * unit, 12, BLUE2, BLUE2)
        else:
            f.rect(sx - 1.5, y + 13, 3, 12, BLUE2, BLUE2)
        if r["stated"] is not None:
            f.diamond(sx + r["stated"] * unit, y + 19, 5, COPPER, WHITE)
        checked = r["evidence"] in ("VERIFIED", "CORROBORATED")
        f.tag(724, y + 23, r["evidence"], BLUE2 if checked else STONE, BLUE2 if checked else "none",
              WHITE if checked else STONE, anchor="end")
    y = 112 + 6 * 38
    f.line(36, y, 724, y, RULE)
    f.rect(36, y + 10, 688, 44, None, PAPER3)
    f.t(48, y + 29, f"INDEX {res['index']} OF 100 · {res['working'].upper()} · CONFIDENCE {res['confidence'].upper()}",
        "mono", 8, INK, w=500, ls=0.12)
    f.t(48, y + 45, f"{res['verified']} of 6 dimensions rest on checked evidence. With fewer than 4, the package is built one level lower.",
        "sans", 8.2, STONE)
    f.rect(560, y + 21, 22, 9, BLUE2, BLUE2)
    f.t(588, y + 29, "observed, counted", "sans", 7.6, INK)
    f.diamond(571, y + 42, 4.5, COPPER, WHITE)
    f.t(588, y + 45, "own rating, shown only", "sans", 7.6, INK)
    return f


def sg06():
    scored, _ = core.score_file(CANON, os.path.join(ROOT, "examples", "maya-tasks.csv"))
    tenx = sum(1 for r in scored if r["ten_x"])
    gated = sum(1 for r in scored if r["gates"])
    words = {1: "one", 2: "two", 3: "three"}
    f = Fig(6, "WORKED EXAMPLE", f"Ten tasks in, {words.get(tenx, tenx)} 10X candidate out, {words.get(gated, gated)} held back by gates",
            "One invented person's month, scored by the tools in this repository. The biggest block of time is not the best place to start.")
    bx, unit, top = 232, 3.6, 110
    for edge, lab in ((40, "40"), (60, "60"), (80, "80"), (100, "100")):
        f.line(bx + edge * unit, top - 2, bx + edge * unit, top + len(scored) * 28, RULE, 0.8, dash="2 2")
        f.t(bx + edge * unit, top - 6, lab, "mono", 6.3, STONE, anchor="middle")
    f.t(36, top - 6, "TASK", "mono", 6.3, BLUE3, w=500, ls=0.18)
    f.t(724, top - 6, "HOURS A YEAR", "mono", 6.3, BLUE3, w=500, ls=0.18, anchor="end")
    for i, r in enumerate(scored):
        y = top + i * 28
        f.line(36, y, 724, y, RULE)
        f.t(36, y + 18, r["task"], "sans", 8.6, INK, w=600 if r["ten_x"] else 400)
        c, fill, tc = DISP_STYLE[r["final"]]
        f.rect(bx, y + 8, r["score"] * unit, 13, c, fill, dash="3 2" if r["final"] == "KEEP_HUMAN" else None)
        f.t(bx + r["score"] * unit + 6, y + 18.5, str(r["score"]), "mono", 8.5, INK, w=500)
        lx = bx + r["score"] * unit + 26
        f.t(lx, y + 18.5, SHORT[r["final"]], "mono", 6.5, COPPER if r["final"] == "KEEP_HUMAN" else BLUE3, w=500, ls=0.12)
        lx += len(SHORT[r["final"]]) * 5.7 + 12
        if r["ten_x"]:
            f.tag(lx, y + 18.5, "10X CANDIDATE", NAVY, NAVY, WHITE)
        if r["gates"]:
            f.tag(lx, y + 18.5, "GATE " + " ".join(r["gates"]), COPPER)
        f.t(724, y + 18.5, f"{r['hours_year']:.0f}", "mono", 8.5, STONE, anchor="end")
    f.line(36, top + len(scored) * 28, 724, top + len(scored) * 28, RULE)
    return f


def sg07():
    f = Fig(7, "EVIDENCE", "Five tags say how much weight a claim can bear",
            "Every statement about your work carries one. What you say about yourself is recorded, and it is still only STATED.")
    style = [(NAVY, NAVY, WHITE, 196), (BLUE2, BLUE2, WHITE, 172), (BLUE2, PAPER3, INK, 148), (STONE, WHITE, STONE, 124), (COPPER, WHITE, INK, 148)]
    for i, e in enumerate(CANON["evidence_tiers"]):
        y = 100 + i * 62
        c, fill, tc, bw = style[i]
        f.line(36, y, 724, y, RULE)
        f.rect(36, y + 14, bw, 26, c, fill, dash="3 2" if i == 4 else None)
        f.t(46, y + 31, e["tag"], "mono", 7.5, tc, w=500, ls=0.12)
        f.ts(250, y + 24, wrap(e["meaning"], 92), 11, fam="sans", size=9, fill=INK, w=600)
        f.t(250, y + 24 + 11 * len(wrap(e["meaning"], 92)) + 3, e["example"], "serif", 9.6, STONE, italic=True)
    f.line(36, 100 + 5 * 62, 724, 100 + 5 * 62, RULE)
    return f


def sg08():
    f = Fig(8, "PRIVACY", "It reads what you approve, and five things never happen",
            "The consent table starts with every source set to no. Names and dates are used before contents, at every level.")
    left = ["What you type and paste", "A time log you kept", "File names and dates in a folder you name",
            "Chat export titles, and first words if you opt in", "Connected apps, at Advanced and above, metadata first"]
    right = ["Reads a source you did not approve", "Opens a file when its name and date answer the question",
             "Prints more than seven words from a chat export", "Sends, publishes, schedules or deletes without your approval",
             "Copies passwords, keys or regulated data into any output"]
    for col, (x, head, items, c) in enumerate(((36, "WITH YOUR YES", left, BLUE2), (392, "NEVER", right, COPPER))):
        f.t(x, 106, head, "mono", 7.5, c if col == 0 else COPPER, w=500, ls=0.2)
        f.line(x, 114, x + 332, 114, INK, 0.8)
        for i, s in enumerate(items):
            y = 114 + i * 46
            if col == 0:
                f.rect(x, y + 17, 10, 10, BLUE2, BLUE2)
            else:
                f.rect(x, y + 17, 10, 10, COPPER, WHITE, 1.4)
                f.line(x + 2.5, y + 19.5, x + 7.5, y + 24.5, COPPER, 1.2)
                f.line(x + 7.5, y + 19.5, x + 2.5, y + 24.5, COPPER, 1.2)
            f.ts(x + 20, y + 26 if len(wrap(s, 50)) == 1 else y + 21, wrap(s, 50), 11.5, fam="sans", size=9.4, fill=INK)
            f.line(x, y + 46, x + 332, y + 46, RULE)
    f.rect(36, 358, 688, 44, None, PAPER3)
    f.t(48, 376, "THE ANALYSIS TOOLS MAKE NO NETWORK CALLS AND WRITE A FILE ONLY WHEN YOU PASS --OUT", "mono", 7, INK, w=500, ls=0.1)
    f.t(48, 392, "They are short on purpose. Read them before you run them, or run them yourself and paste the output.", "sans", 8.4, STONE)
    return f


def sg09():
    f = Fig(9, "TOOLS", "Twelve rungs of tooling. Stop at the first one that works.",
            "Each rung costs more to set up and to keep running than the one below. A rung above your level is a reason to level up.")
    rungs = [("A well-written request", "A better first answer", 0), ("A saved prompt", "No retyping", 0),
             ("Custom instructions", "Your preferences apply everywhere", 1), ("A Project with files", "The AI already knows this workstream", 1),
             ("Memory", "Facts carry between chats", 1), ("A connector", "The AI reads the live source", 2),
             ("A skill", "A repeatable procedure with its own checks", 2), ("A scheduled task", "The work starts without you", 2),
             ("Subagents", "Separate workers, independent review", 3), ("Hooks", "Rules enforced by the system", 3),
             ("Plugins and integrations", "Packaged, shareable capability", 3), ("Automated tests", "You know when a change made things worse", 3)]
    styles = [(BLUE2, WHITE, INK), (BLUE2, PAPER3, INK), (BLUE2, BLUE2, WHITE), (NAVY, NAVY, WHITE)]
    names = [t["label"] for t in CANON["tiers"]]
    for i, (name, adds, lvl) in enumerate(rungs):
        col, row = divmod(i, 6)
        x, y = 36 + col * 352, 100 + row * 44
        c, fill, tc = styles[lvl]
        f.line(x, y, x + 336, y, RULE)
        f.rect(x, y + 10, 26, 24, c, fill)
        f.t(x + 13, y + 26, f"{i + 1:02d}", "mono", 8.5, tc, w=500, anchor="middle")
        f.t(x + 36, y + 20, name, "sans", 9.2, INK, w=600)
        f.t(x + 36, y + 33, adds, "sans", 8, STONE)
        f.t(x + 336, y + 20, names[lvl].upper(), "mono", 6, BLUE3, w=500, ls=0.14, anchor="end")
    f.line(36, 364, 372, 364, RULE)
    f.line(388, 364, 724, 364, RULE)
    f.t(36, 388, "Ask of each opportunity: would the rung below do? If yes, use it.", "serif", 11, INK, italic=True)
    f.t(36, 404, "Anything that can send, publish or delete needs a person's approval at every rung.", "sans", 8.4, COPPER)
    return f


def sg10():
    f = Fig(10, "THE PACKAGE", "One package, ten sections, sized to the level",
            "Every section appears at every level. Lower levels get shorter sections, so the document grows with you.")
    what = ["Your level, worked out from samples", "Your workflows as steps, judgment marked", "Every task scored, with the arithmetic",
            "Prompts written from your own examples", "Ready to copy", "The lightest setup that fits",
            "What to build, in order", "What never to share, and what is held back", "A baseline, so next month is honest",
            "Tomorrow, then 30, 60 and 90 days"]
    cw, ch, gx, gy = 130, 112, 9.5, 10
    for i, name in enumerate(CANON["package_sections"]):
        row, col = divmod(i, 5)
        x, y = 36 + col * (cw + gx), 100 + row * (ch + gy)
        person = i in (2, 7)
        f.rect(x, y, cw, ch, COPPER if person else BLUE2, "none")
        f.t(x + 10, y + 22, f"{i + 1:02d}", "mono", 13, COPPER if person else BLUE2, w=500)
        f.ts(x + 10, y + 42, wrap(name, 21), 11.5, fam="sans", size=9.2, fill=INK, w=600)
        f.ts(x + 10, y + 42 + 11.5 * len(wrap(name, 21)) + 5, wrap(what[i], 26), 10, fam="sans", size=7.8, fill=STONE)
    y = 100 + 2 * ch + gy + 12
    f.rect(36, y, 688, 46, None, PAPER3)
    f.t(48, y + 18, "OPPORTUNITIES SHOWN IN SECTION 03", "mono", 6.5, BLUE3, w=500, ls=0.16)
    x = 48
    for t in CANON["tiers"]:
        f.t(x, y + 36, f"{t['opportunity_cap']}", "mono", 12, INK, w=500)
        f.t(x + 22, y + 36, t["label"], "sans", 8.6, STONE)
        x += 150
    f.t(712, y + 18, "COPPER: WHERE KEEP HUMAN IS RECORDED", "mono", 6.5, COPPER, w=500, ls=0.14, anchor="end")
    return f


def sg11():
    f = Fig(11, "GETTING STARTED", "Four ways in, from one prompt to the full skill",
            "All four use the same rules and give comparable results. Many people open the Leverage Finder first, then run the skill.")
    paths = [("One prompt", "Any chat assistant", "Your top three opportunities, with a starter prompt each", "15 MIN", "prompts/quick-start.md"),
             ("The Leverage Finder", "A web browser", "Your ranked list, computed exactly, on a page that works offline", "10 MIN", "docs/tools/leverage-finder.html"),
             ("The Claude skill", "Claude with skills", "The full ten-section package, with four approval stops", "60 TO 90 MIN", "dist/personal-accelerator.zip"),
             ("The command line", "Python 3.9 or later", "Reports from your own log, folders and chat export", "20 MIN", "accelerate.py")]
    cw, gap, y, h = 163, 12, 100, 300
    for i, (name, need, get, time, where) in enumerate(paths):
        x = 36 + i * (cw + gap)
        main = i == 2
        f.rect(x, y, cw, h, NAVY if main else BLUE2, NAVY if main else "none")
        tc, sc, lc = (WHITE, BRIGHT, BRIGHT) if main else (INK, STONE, BLUE3)
        f.t(x + 12, y + 30, f"{i + 1:02d}", "mono", 16, BRIGHT if main else BLUE2, w=500)
        f.ts(x + 12, y + 58, wrap(name, 16), 19, fam="serif", size=17, fill=tc, w=500)
        f.line(x + 12, y + 96, x + cw - 12, y + 96, sc, 0.6)
        f.t(x + 12, y + 114, "YOU NEED", "mono", 6, lc, w=500, ls=0.18)
        f.ts(x + 12, y + 128, wrap(need, 28), 11, fam="sans", size=8.8, fill=tc)
        f.t(x + 12, y + 158, "YOU GET", "mono", 6, lc, w=500, ls=0.18)
        f.ts(x + 12, y + 172, wrap(get, 28), 11, fam="sans", size=8.8, fill=tc)
        f.t(x + 12, y + 232, "TIME", "mono", 6, lc, w=500, ls=0.18)
        f.t(x + 12, y + 250, time, "mono", 10, tc, w=500)
        f.line(x + 12, y + 266, x + cw - 12, y + 266, sc, 0.6)
        f.ts(x + 12, y + 281, wrap(where, 30), 9, fam="mono", size=6.4, fill=sc)
    return f


def sg12():
    r = CANON["reaudit"]
    f = Fig(12, "SUSTAIN", "Every thirty days: compare, retire, and compound one lesson",
            "The re-audit replaces estimates with measurements. It must leave behind exactly one lasting improvement.")
    boxes = [(96, 112, "01", "COMPARE", "Measured numbers against the baseline. Estimates become VERIFIED or get revised.", BLUE2, "none", INK),
             (402, 112, "02", "RETIRE", "Anything used fewer than three times: remove, fix or keep. An unused tool is a cost.", BLUE2, "none", INK),
             (402, 268, "03", "UPGRADE EVIDENCE", "Rows that were STATED are rescored from what the log now shows.", BLUE2, "none", INK),
             (96, 268, "04", "COMPOUND", "One lesson, chosen by you, becomes a rule, a check or a test. Dated in the change log.", COPPER, "none", INK)]
    bw, bh = 262, 88
    for x, y, n, name, body, c, fill, tc in boxes:
        f.rect(x, y, bw, bh, c, fill, 1.4 if c == COPPER else 1)
        f.t(x + 12, y + 24, n, "mono", 12, c, w=500)
        f.t(x + 36, y + 23, name, "mono", 8, tc, w=500, ls=0.16)
        f.ts(x + 12, y + 44, wrap(body, 56), 12, fam="sans", size=8.8, fill=STONE)
    f.line(96 + bw + 3, 156, 402 - 4, 156, INK, 0.9, arrow=True)
    f.line(533, 112 + bh + 3, 533, 268 - 4, INK, 0.9, arrow=True)
    f.line(402 - 3, 312, 96 + bw + 4, 312, INK, 0.9, arrow=True)
    f.line(227, 268 - 3, 227, 112 + bh + 4, INK, 0.9, arrow=True)
    f.t(380, 228, f"{r['sweep_days']} DAYS", "mono", 13, INK, w=500, anchor="middle", ls=0.1)
    f.t(380, 244, "then round again", "serif", 10.5, STONE, anchor="middle", italic=True)
    f.rect(36, 368, 688, 34, None, PAPER3)
    f.t(48, 389, f"THE LEVEL IS RE-PLACED EVERY {r['replacement_days']} DAYS.  ONE NEW THING AT A TIME, ONLY AFTER THE LAST WAS USED FIVE TIMES.",
        "mono", 6.8, INK, w=500, ls=0.1)
    return f


def sg13():
    f = Fig(13, "SUPPORT", "Five kinds of problem, and where each one goes",
            "Try the troubleshooting table first. Then pick the form that fits. Every accepted change passes the same gates.")
    rows = [("Something does not work", "Troubleshooting table and FAQ", "docs/getting-started.md, docs/faq.md", "No issue needed", BLUE2),
            ("It is wrong or out of date", "Correction form", "The canonical source file, then a rebuild", "A dated source", BLUE2),
            ("A score looks wrong", "Rubric challenge form", "data/canon.json, a version bump, a changelog entry", "Inputs and the arithmetic line", BLUE2),
            ("I have an idea", "Suggestion form", "Quick wins, prompts, tools or a level playbook", "The level it is for", BLUE2),
            ("It could expose someone's data", "Private security advisory", "A fix and a regression test that names the bug", "A synthetic file that reproduces it", COPPER)]
    cols = [(36, "YOU HAVE"), (222, "GO TO"), (392, "WHAT CHANGES"), (590, "BRING")]
    for x, head in cols:
        f.t(x, 104, head, "mono", 6.3, BLUE3, w=500, ls=0.18)
    for i, (have, goto, changes, bring, c) in enumerate(rows):
        y = 112 + i * 44
        f.line(36, y, 724, y, RULE)
        f.ts(36, y + 20 if len(wrap(have, 30)) > 1 else y + 26, wrap(have, 30), 11, fam="sans", size=9, fill=INK, w=600)
        f.line(186, y + 22, 212, y + 22, c, 0.9, arrow=True)
        f.rect(222, y + 10, 140, 24, c, "none", 1.4 if c == COPPER else 1)
        f.t(292, y + 25.5, goto, "sans", 8.2, INK, w=600, anchor="middle")
        f.line(364, y + 22, 384, y + 22, c, 0.9, arrow=True)
        f.ts(392, y + 20 if len(wrap(changes, 36)) > 1 else y + 26, wrap(changes, 36), 11, fam="sans", size=8.4, fill=INK)
        f.ts(590, y + 20 if len(wrap(bring, 26)) > 1 else y + 26, wrap(bring, 26), 11, fam="sans", size=8.4, fill=STONE)
    y = 112 + 5 * 44
    f.line(36, y, 724, y, RULE)
    f.rect(36, y + 12, 688, 44, None, PAPER3)
    f.t(48, y + 30, "EVERY CHANGE PASSES: DASH GATE · VALIDATE · SELF-TEST · DRIFT GATE · PACKAGE GATE · STRICT DOCS BUILD",
        "mono", 6.8, INK, w=500, ls=0.1)
    f.t(48, y + 46, "Never put real personal, client or employer data in an issue. Use an invented case.", "sans", 8.4, COPPER)
    return f


def sg14():
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import resources_lib
    quadra, _directory, _findings = resources_lib.load_quadra()
    quadra.sort(key=lambda r: r["rank"])
    f = Fig(14, "RESOURCE LIBRARY", "Three free vendor academies lead, and none of them is neutral",
            "Seventeen resources scored in the BHIL QUADRA report. Midlines at 65. Scores are analyst judgments against a locked rubric.",
            source="SOURCE  BHIL QUADRA REPORT · DECEMBER 2026 · NUMBER = RANK")
    x0, x1, y0, y1 = 70, 470, 104, 392          # plot box
    cmin, cmax, amin, amax = 45, 90, 52, 84     # vision on x, execution on y
    px = lambda c: x0 + (c - cmin) / (cmax - cmin) * (x1 - x0)
    py = lambda a: y1 - (a - amin) / (amax - amin) * (y1 - y0)
    f.rect(x0, y0, x1 - x0, y1 - y0, RULE, "none")
    f.line(px(65), y0, px(65), y1, INK, 0.8, dash="3 3")
    f.line(x0, py(65), x1, py(65), INK, 0.8, dash="3 3")
    for lab, x, y, anchor in (("LEADERS", px(80) - 6, y0 + 13, "end"), ("CHALLENGERS", x0 + 6, y0 + 13, "start"),
                              ("VISIONARIES", x1 - 6, y1 - 7, "end"), ("NICHE", x0 + 6, y1 - 7, "start")):
        f.t(x, y, lab, "mono", 6.5, BLUE3, w=500, ls=0.18, anchor=anchor)
    f.rect(px(80), py(amax), px(cmax) - px(80), py(70) - py(amax), COPPER, "none", 1.2, dash="4 3")
    f.t(px(85), py(77.6), "NOBODY", "mono", 6, COPPER, w=500, ls=0.14, anchor="middle")
    f.t(px(85), py(76.4), "IS HERE", "mono", 6, COPPER, w=500, ls=0.14, anchor="middle")
    for v in (50, 65, 80):
        f.t(px(v), y1 + 12, str(v), "mono", 6.5, STONE, anchor="middle")
    for v in (55, 65, 75):
        f.t(x0 - 7, py(v) + 2.5, str(v), "mono", 6.5, STONE, anchor="end")
    f.t((x0 + x1) / 2, y1 + 24, "COMPLETENESS OF VISION", "mono", 6.3, BLUE3, w=500, ls=0.18, anchor="middle")
    f.el.append(f'<text transform="translate({x0 - 28},{(y0 + y1) / 2}) rotate(-90)" font-family="{FAM["mono"]}" font-size="6.3" '
                f'font-weight="500" fill="{BLUE3}" text-anchor="middle" letter-spacing="0.18em">ABILITY TO EXECUTE</text>')
    style = {"Leader": (NAVY, NAVY, WHITE), "Challenger": (BLUE2, BLUE2, WHITE), "Visionary": (BLUE2, WHITE, BLUE3), "Niche Player": (STONE, WHITE, STONE)}
    for r in quadra:
        c, fill, tc = style[r["quadrant"]]
        x, y = px(r["cov"]), py(r["ate"])
        f.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.2" fill="{fill}" stroke="{c}" stroke-width="1.2"/>')
        f.t(round(x, 1), round(y + 2.4, 1), str(r["rank"]), "mono", 6.4, tc, w=500, anchor="middle")
    lx = 492
    f.t(lx, 104, "RANK", "mono", 6, BLUE3, w=500, ls=0.16)
    f.t(lx + 30, 104, "RESOURCE", "mono", 6, BLUE3, w=500, ls=0.16)
    f.t(724, 104, "SCORE", "mono", 6, BLUE3, w=500, ls=0.16, anchor="end")
    short = {"Anthropic Academy / Claude Academy (AI Fluency)": "Anthropic / Claude Academy", "Microsoft Learn + AI Skills Navigator (Copilot training)": "Microsoft Learn / Navigator",
             "Google AI Essentials (+ Google Prompting Essentials)": "Google AI Essentials", "DeepLearning.AI, Generative AI for Everyone": "GenAI for Everyone (Ng)",
             "Vanderbilt, Prompt Engineering for ChatGPT (Jules White)": "Vanderbilt Prompt Eng.", "LinkedIn Learning AI library (incl. Career Essentials in GenAI)": "LinkedIn Learning",
             "Udemy top AI/ChatGPT bestsellers": "Udemy bestsellers", "One Useful Thing / Ethan Mollick (Wharton)": "One Useful Thing (Mollick)",
             "Section (AI Academy)": "Section", "SmarterX / Marketing AI Institute AI Academy": "SmarterX / MAII", "Maven AI cohort courses": "Maven cohorts",
             "The Rundown AI (newsletter + AI University)": "The Rundown AI", "Elements of AI (University of Helsinki / MinnaLearn)": "Elements of AI",
             "YouTube creator tier (Jeff Su, Skill Leap AI, Futurepedia)": "YouTube creator tier"}
    for i, r in enumerate(quadra):
        y = 112 + i * 16.6
        f.line(lx, y, 724, y, RULE, 0.6)
        c, fill, tc = style[r["quadrant"]]
        f.el.append(f'<circle cx="{lx + 8}" cy="{y + 8.6}" r="5.6" fill="{fill}" stroke="{c}" stroke-width="1"/>')
        f.t(lx + 8, y + 10.8, str(r["rank"]), "mono", 5.6, tc, w=500, anchor="middle")
        f.t(lx + 30, y + 11.2, short.get(r["name"], r["name"]), "sans", 7.8, INK, w=600 if r["rank"] <= 3 else 400)
        f.t(724, y + 11.2, f"{r['composite']:.1f}", "mono", 7.4, INK, w=500, anchor="end")
    f.line(lx, 112 + 17 * 16.6, 724, 112 + 17 * 16.6, RULE, 0.6)
    return f


FIGS = [("SG01_method", sg01), ("SG02_scoring-rubric", sg02), ("SG03_bands-and-gates", sg03), ("SG04_four-levels", sg04),
        ("SG05_placement", sg05), ("SG06_worked-example", sg06), ("SG07_evidence-tags", sg07), ("SG08_privacy", sg08),
        ("SG09_tool-ladder", sg09), ("SG10_package", sg10), ("SG11_ways-in", sg11), ("SG12_re-audit-loop", sg12),
        ("SG13_support-routing", sg13), ("SG14_quadra-quadrant", sg14)]


def main():
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "png"), exist_ok=True)
    fonts = font_css()
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        for name, fn in FIGS:
            if only and name.split("_")[0] not in only:
                continue
            svg = fn().svg(fonts)
            with open(os.path.join(OUT, "svg", name + ".svg"), "w", encoding="utf-8") as fh:
                fh.write(svg)
            page.set_content(f'<html><body style="margin:0">{svg}</body></html>')
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(120)
            page.screenshot(path=os.path.join(OUT, "png", name + ".png"), clip={"x": 0, "y": 0, "width": W, "height": H})
            print("wrote", name)
        browser.close()


if __name__ == "__main__":
    main()
