"""Draw L0014's two pinned figures from recorded data only.

  lines/L0014/pinned/phase-diagram.svg
      Gamma against f* for every step of the fast pass without friction, one
      panel: mark = structure (pattern shape, kink, flat), colour = period of
      the pattern band (evidence/E0186-results.json).
  lines/L0014/pinned/hysteresis-diagrams.svg
      Pattern amplitude against Gamma, way up and way down, one panel per
      frequency (amplitudes from evidence/E0060-results.json, copied into
      E0169 and E0186).

usage: python3 tools/l0014_pinned.py lines/L0014/pinned
"""
import json
import math
import sys
from pathlib import Path

INK, MUTED, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"
# categorical slots 1-4 of the reference palette, fixed order
SHAPE_COL = {"squares": "#2a78d6", "stripes": "#eb6834", "hexagons": "#1baf7a", "mixed": "#eda100"}
WEAK = "#b9b8b2"
UP, DOWN = "#2a78d6", "#eb6834"
FONT = 'font-family="Helvetica, Arial, DejaVu Sans, sans-serif"'
NEWEST = "2026-11-19"   # last fast-pass loop finished (E0060); labels computed 2026-11-30 (E0169)


def text(s, x, y, t, size=12, fill=INK, anchor="start", bold=False, rot=None):
    tr = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    b = ' font-weight="bold"' if bold else ""
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
             f'text-anchor="{anchor}"{b}{tr}>{t}</text>')


def marker(shape, x, y, r, tip):
    c = SHAPE_COL.get(shape)
    t = f"<title>{tip}</title>"
    if shape == "squares":
        return (f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" '
                f'fill="{c}" stroke="{SURF}" stroke-width=".8">{t}</rect>')
    if shape == "stripes":
        return (f'<rect x="{x - r * 1.5:.1f}" y="{y - r * 0.6:.1f}" width="{3 * r:.1f}" height="{1.2 * r:.1f}" '
                f'rx="1" fill="{c}" stroke="{SURF}" stroke-width=".8">{t}</rect>')
    if shape == "hexagons":
        pts = " ".join(f"{x + r * 1.1 * math.cos(a * math.pi / 3):.1f},{y + r * 1.1 * math.sin(a * math.pi / 3):.1f}"
                       for a in range(6))
        return f'<polygon points="{pts}" fill="{c}" stroke="{SURF}" stroke-width=".8">{t}</polygon>'
    if shape == "mixed":
        pts = f"{x:.1f},{y - r * 1.2:.1f} {x + r * 1.2:.1f},{y:.1f} {x:.1f},{y + r * 1.2:.1f} {x - r * 1.2:.1f},{y:.1f}"
        return f'<polygon points="{pts}" fill="{c}" stroke="{SURF}" stroke-width=".8">{t}</polygon>'
    if shape == "weak":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.55:.1f}" fill="{WEAK}">{t}</circle>'
    # flat
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.6:.1f}" fill="{SURF}" stroke="{WEAK}" '
            f'stroke-width="1">{t}</circle>')


PER_COL = {"f": "#6f6e69", "f/2": "#2a78d6", "f/4": "#eb6834"}
PER_LIGHT = {"f": "#d0cfca", "f/2": "#a9c9ef", "f/4": "#f6c1a6"}
KINK = "#7b4fc4"


def kind(row):
    return row["structure"]


def struct_marker(k, x, y, r, tip):
    t = f"<title>{tip}</title>"
    if k == "kink":
        pts = (f"{x - r * 1.3:.1f},{y + r * 0.8:.1f} {x - r * 0.2:.1f},{y + r * 0.8:.1f} "
               f"{x + r * 0.2:.1f},{y - r * 0.8:.1f} {x + r * 1.3:.1f},{y - r * 0.8:.1f}")
        return f'<polyline points="{pts}" fill="none" stroke="{KINK}" stroke-width="1.8">{t}</polyline>'
    if k == "long-wave":
        return (f'<rect x="{x - r * 1.3:.1f}" y="{y - r * 0.9:.1f}" width="{2.6 * r:.1f}" height="{1.8 * r:.1f}" '
                f'fill="none" stroke="{SHAPE_COL["squares"]}" stroke-width="1.3">{t}</rect>')
    if k == "box-scale":
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.8:.1f}" fill="none" stroke="{KINK}" '
                f'stroke-width="1.3">{t}</circle>')
    return marker(k, x, y, r, tip)


def period_cell(per, lean, share, x, y, w, h, tip):
    t = f"<title>{tip}</title>"
    if per is None:
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.1" fill="{GRID}">{t}</circle>')
    if per in PER_COL:
        c = PER_COL[per]
    else:
        c = PER_LIGHT[lean]
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="{c}">{t}</rect>')


PCOL = {"f": "#1baf7a", "f/2": "#2a78d6", "f/4": "#eb6834", None: "#52514e"}
PTINT = {"f": "#a8e3cd", "f/2": "#a9c9ef", "f/4": "#f6c1a6"}


def glyph(k, x, y, r, c, tip=""):
    """One mark: shape = what the layer does, colour c = how often the pattern repeats."""
    t = f"<title>{tip}</title>" if tip else ""
    if k == "squares":
        return f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" fill="{c}">{t}</rect>'
    if k == "stripes":
        return (f'<rect x="{x - r * 1.5:.1f}" y="{y - r * .55:.1f}" width="{3 * r:.1f}" height="{1.1 * r:.1f}" '
                f'fill="{c}">{t}</rect>')
    if k == "hexagons":
        pts = " ".join(f"{x + r * 1.15 * math.cos(a * math.pi / 3):.1f},{y + r * 1.15 * math.sin(a * math.pi / 3):.1f}"
                       for a in range(6))
        return f'<polygon points="{pts}" fill="{c}">{t}</polygon>'
    if k == "mixed":
        return (f'<polygon points="{x:.1f},{y - r * 1.25:.1f} {x + r * 1.25:.1f},{y:.1f} {x:.1f},{y + r * 1.25:.1f} '
                f'{x - r * 1.25:.1f},{y:.1f}" fill="{c}">{t}</polygon>')
    if k == "long-wave":
        return (f'<rect x="{x - r * 1.2:.1f}" y="{y - r * .85:.1f}" width="{2.4 * r:.1f}" height="{1.7 * r:.1f}" '
                f'fill="none" stroke="{c}" stroke-width="1.4">{t}</rect>')
    if k == "kink":
        pts = (f"{x - r * 1.4:.1f},{y + r * .8:.1f} {x - r * .25:.1f},{y + r * .8:.1f} "
               f"{x + r * .25:.1f},{y - r * .8:.1f} {x + r * 1.4:.1f},{y - r * .8:.1f}")
        return f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2">{t}</polyline>'
    if k == "box-scale":
        return (f'<polygon points="{x:.1f},{y - r * 1.1:.1f} {x + r * 1.1:.1f},{y + r * .8:.1f} '
                f'{x - r * 1.1:.1f},{y + r * .8:.1f}" fill="none" stroke="{c}" stroke-width="1.4">{t}</polygon>')
    if k == "subflat":
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .7:.1f}" fill="{SURF}" stroke="{PCOL["f/2"]}" '
                f'stroke-width="1.6">{t}</circle>')
    if k == "flat":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .6:.1f}" fill="{SURF}" stroke="{WEAK}">{t}</circle>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .5:.1f}" fill="{WEAK}">{t}</circle>'   # weak


def mark_of(row):
    """(glyph kind, colour) for one step."""
    k = row["structure"]
    if k in ("weak", "flat"):
        # no pattern to time: tell a flat layer landing every other cycle from one that does not
        return ("subflat" if (row.get("zcm_f2_ratio") or 0) >= 0.1 else k), None
    if row["short_var"] < 0.05:
        return k, PCOL[None]
    p = row["short_period"]
    if p in PCOL:
        return k, PCOL[p]
    return k, PTINT[row.get("short_lean") or max(zip(("f", "f/2", "f/4"), row["short_shares"]),
                                                 key=lambda t: t[1])[0]]


def phase_diagram(d, out):
    X0, X1 = 90, 760
    W, H = 1180, 1000
    Y0, Y1 = 120, 900
    G_LO, G_HI = 1.65, 7.05
    F_LO, F_HI = 0.25, 0.92

    def gy(g):
        return Y1 - (g - G_LO) / (G_HI - G_LO) * (Y1 - Y0)

    def gx(f):
        return X0 + 24 + (math.log(f) - math.log(F_LO)) / (math.log(F_HI) - math.log(F_LO)) * (X1 - X0 - 48)

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" {FONT}>',
         f'<rect width="{W}" height="{H}" fill="{SURF}"/>']
    text(s, X0, 32, "Phase diagram, friction off: what the layer does at every step of the fast pass "
         "(mark) and how often its pattern repeats (colour)", 18, bold=True)
    text(s, X0, 54, "Engine: this program's event-driven code with the friction coefficient set to zero, no contact "
         "method. Box 100 x 100 sphere diameters (D), N 60000, layer depth 5.42 D, one seed.", 12, MUTED)
    text(s, X0, 71, "Gamma stepped 1.7 to 7.0 and back by 0.05, 25 drive cycles per step (no settling); labels from "
         "the last 8 cycles of each step. Newest data " + NEWEST + ".", 12, MUTED)
    text(s, X0, 88, "Sources: evidence/E0060-results.json (the loops), evidence/E0186-results.json (labels, "
         "2026-11-30). Drawn by tools/l0014_pinned.py.", 12, MUTED)
    for g10 in range(20, 71, 5):
        g = g10 / 10
        y = gy(g)
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        text(s, X0 - 6, y + 4, f"{g:.1f}", 11, MUTED, "end")
    s.append(f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="{MUTED}"/>')
    s.append(f'<line x1="{X0}" x2="{X0}" y1="{Y0}" y2="{Y1}" stroke="{MUTED}"/>')
    text(s, X0 - 44, (Y0 + Y1) / 2, "Gamma (peak plate acceleration / g)", 13, rot=-90, anchor="middle")
    text(s, (X0 + X1) / 2, Y1 + 42, "f* (drive frequency, log scale)", 13, anchor="middle")
    dx, r = 9, 3.2
    for lp in d["loops"]:
        f = lp["f_star"]
        x = gx(f)
        text(s, x, Y1 + 20, f"{f:.2f}".lstrip("0"), 11, MUTED, "middle")
        for row in lp["steps"]:
            k, c = mark_of(row)
            xs = x + (-dx if row["branch"] == "down" else dx)
            tip = f'{f} {row["gamma"]} {row["branch"]}'
            s.append(glyph(k, xs, gy(row["gamma"]), r, c, tip))
    text(s, gx(0.27) - dx - 1, Y0 - 4, "down", 9.5, MUTED, "end")
    text(s, gx(0.27) + dx + 1, Y0 - 4, "up", 9.5, MUTED, "start")

    lx, ly = X1 + 40, Y0 + 10
    text(s, lx, ly, "Mark: what the layer does", 13, bold=True)
    items = [("squares", "squares"), ("stripes", "stripes"), ("hexagons", "hexagons"),
             ("mixed", "mixed (pattern, no clear shape)"),
             ("long-wave", "long-wave pattern (33-50 D)"),
             ("kink", "kink: two flat halves landing on"), (None, "alternate cycles, joined by a step"),
             ("box-scale", "box-scale structure, not a kink"),
             ("subflat", "flat, whole layer landing every"), (None, "other cycle (subharmonic flat)"),
             ("weak", "weak, whole layer every cycle"), ("flat", "flat, whole layer every cycle")]
    yy = ly + 8
    for k, lab in items:
        yy += 19 if k else 14
        if k:
            s.append(glyph(k, lx + 8, yy - 4, 4.5, PCOL["f/2"] if k not in ("subflat", "weak", "flat") else None))
        text(s, lx + 24, yy, lab, 11.5)
    yy += 36
    text(s, lx, yy, "Colour: how often the pattern repeats", 13, bold=True)
    yy += 4
    for c, lab in [(PCOL["f"], "every cycle (f)"), (PCOL["f/2"], "every 2 cycles (f/2)"),
                   (PCOL["f/4"], "every 4 cycles (f/4)"), (PTINT["f"], "unsteady, leaning f"),
                   (PTINT["f/2"], "unsteady, leaning f/2"), (PTINT["f/4"], "unsteady, leaning f/4"),
                   (PCOL[None], "kink or box-scale with no pattern")]:
        yy += 19
        s.append(f'<rect x="{lx + 3}" y="{yy - 9}" width="10" height="10" fill="{c}"/>')
        text(s, lx + 24, yy, lab, 11.5)
    yy += 36
    notes = [
        "Each column is one loop: marks left of the",
        "frequency are the way down, right the way up.",
        "All 2130 steps ran to the end.",
        "Pattern: wavelengths 33 D and shorter. Its",
        "period: last 8 cycles, at the quarter cycle",
        "where it is strongest, split into parts that",
        "repeat every 1, 2 and 4 cycles; a label needs",
        "half the variance, else 'unsteady'. Colour is",
        "drawn only where that band carries at least",
        "0.05 D^2. Weak: below 0.05 D^2; flat: below",
        "0.002 D^2. Every kink's box-scale part repeats",
        "every 2 cycles. 'Landing every other cycle':",
        "the layer's centre-of-mass motion every 2",
        "cycles is at least 0.1 of its every-cycle part.",
        "One seed, 25 cycles a step: not a physical result.",
    ]
    for i, t in enumerate(notes):
        text(s, lx, yy + i * 15, t, 11.5, MUTED)
    s.append("</svg>")
    Path(out).write_text("\n".join(s) + "\n")


def hysteresis(d, out):
    cols, rows = 5, 2
    PW, PH = 196, 210          # plot area per panel
    MX, MY = 64, 64            # gaps
    LEFT, TOP = 70, 130
    W = LEFT + cols * PW + (cols - 1) * MX + 30
    H = TOP + rows * PH + (rows - 1) * MY + 150
    G_LO, G_HI = 1.7, 7.0
    amax = max(r["A"] for lp in d["loops"] for r in lp["steps"])
    A_HI = math.ceil(amax * 2) / 2

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" {FONT}>',
         f'<rect width="{W}" height="{H}" fill="{SURF}"/>']
    text(s, LEFT, 34, "Hysteresis diagrams, friction off: pattern amplitude going up and down in Gamma", 20, bold=True)
    text(s, LEFT, 58, "Fast pass: Gamma 1.7 to 7.0 and back in steps of 0.05, 25 drive cycles a step (no settling), "
         "one seed. Engine: this program's code with friction set to zero, no contact method.", 12.5, MUTED)
    text(s, LEFT, 76, "Box 100 x 100 sphere diameters (D), N 60000, layer depth 5.42 D. Newest data " + NEWEST +
         ". Source: evidence/E0060-results.json. Drawn by tools/l0014_pinned.py.", 12.5, MUTED)
    # legend row
    lx, ly = LEFT, 104
    for col, lab, dash in [(UP, "way up", ""), (DOWN, "way down", "")]:
        s.append(f'<line x1="{lx}" x2="{lx + 26}" y1="{ly - 4}" y2="{ly - 4}" stroke="{col}" '
                 f'stroke-width="{1 if dash else 2}" stroke-dasharray="{dash}"/>')
        text(s, lx + 32, ly, lab, 12)
        lx += 32 + 8 * len(lab) + 30
    loops = sorted(d["loops"], key=lambda l: l["f_star"])
    for i, lp in enumerate(loops):
        cx = LEFT + (i % cols) * (PW + MX)
        cy = TOP + (i // cols) * (PH + MY)

        def px(g):
            return cx + (g - G_LO) / (G_HI - G_LO) * PW

        def py(a):
            return cy + PH - a / A_HI * PH

        for g in range(2, 8):
            s.append(f'<line x1="{px(g):.1f}" x2="{px(g):.1f}" y1="{cy}" y2="{cy + PH}" stroke="{GRID}"/>')
            text(s, px(g), cy + PH + 15, str(g), 10.5, MUTED, "middle")
        a = 0.0
        while a <= A_HI + 1e-9:
            s.append(f'<line x1="{cx}" x2="{cx + PW}" y1="{py(a):.1f}" y2="{py(a):.1f}" stroke="{GRID}"/>')
            if i % cols == 0:
                text(s, cx - 6, py(a) + 4, f"{a:.1f}", 10.5, MUTED, "end")
            a = round(a + 0.5, 2)
        s.append(f'<line x1="{cx}" x2="{cx + PW}" y1="{cy + PH}" y2="{cy + PH}" stroke="{MUTED}"/>')
        s.append(f'<line x1="{cx}" x2="{cx}" y1="{cy}" y2="{cy + PH}" stroke="{MUTED}"/>')
        text(s, cx, cy - 8, f"f* {lp['f_star']:.2f}", 13, bold=True)
        for br, col in (("down", DOWN), ("up", UP)):
            rows_ = sorted((r for r in lp["steps"] if r["branch"] == br), key=lambda r: r["gamma"])
            for key, w, dash in (("A", 2, ""),):
                pts = " ".join(f"{px(r['gamma']):.1f},{py(r[key]):.1f}" for r in rows_)
                s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}" '
                         f'stroke-dasharray="{dash}" stroke-linejoin="round" opacity="{0.6 if dash else 1}"/>')
            for r in rows_:
                s.append(f'<circle cx="{px(r["gamma"]):.1f}" cy="{py(r["A"]):.1f}" r="5" fill="transparent">'
                         f'<title>{r["gamma"]} {br}: A {r["A"]}, all {r["A_all"]}, {kind(r)}</title></circle>')
        if i // cols == rows - 1:
            text(s, cx + PW / 2, cy + PH + 34, "Gamma", 12, anchor="middle")
        if i % cols == 0:
            text(s, cx - 40, cy + PH / 2, "amplitude (D)", 12, anchor="middle", rot=-90)
    y = TOP + rows * PH + (rows - 1) * MY + 64
    for t in [
        "Amplitude (solid): the pattern's height variation in sphere diameters, from the layer surface's ring spectrum at "
        "wavelengths L/3 and shorter, with the white (random) part removed.",
        "Not drawn: structure at half-box and whole-box wavelengths (50 and 100 D). From Gamma 5 up, at f* 0.50 and below, "
        "the height variation including it is about 2 to 3 times",
        "the pattern's amplitude, 4 to 9 times its variance (median per loop; evidence/E0186-results.json).",
        "Every step of all ten loops ran its 25 cycles: no loop failed or was stopped. 25 cycles a step may be too short for "
        "the layer to settle, so a gap between",
        "the way up and the way down can be lag behind the ramp rather than hysteresis; the slow loops (L0017) test that. "
        "One seed: not a physical result.",
    ]:
        text(s, LEFT, y, t, 11.5, MUTED)
        y += 16
    s.append("</svg>")
    Path(out).write_text("\n".join(s) + "\n")


def main(outdir):
    d = json.load(open("evidence/E0186-results.json"))
    Path(outdir).mkdir(parents=True, exist_ok=True)
    phase_diagram(d, f"{outdir}/phase-diagram.svg")
    hysteresis(d, f"{outdir}/hysteresis-diagrams.svg")


if __name__ == "__main__":
    main(sys.argv[1])
