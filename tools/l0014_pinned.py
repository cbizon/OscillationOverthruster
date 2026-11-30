"""Draw L0014's two pinned figures from recorded data only.

  lines/L0014/pinned/phase-diagram.svg
      Gamma against f* for every step of the fast pass without friction, in
      three panels: structure (pattern shape or kink), period of the pattern
      band, period of the box-scale band (evidence/E0186-results.json).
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


def phase_diagram(d, out):
    PW, GAP = 330, 70
    X0s = [90 + i * (PW + GAP) for i in range(3)]
    W, H = X0s[-1] + PW + 40, 1120
    Y0, Y1 = 150, 900
    G_LO, G_HI = 1.65, 7.05
    F_LO, F_HI = 0.25, 0.92

    def gy(g):
        return Y1 - (g - G_LO) / (G_HI - G_LO) * (Y1 - Y0)

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" {FONT}>',
         f'<rect width="{W}" height="{H}" fill="{SURF}"/>']
    text(s, X0s[0], 34, "Phase diagram, friction off: what the layer does at every step of the fast pass, "
         "and how often it repeats", 20, bold=True)
    text(s, X0s[0], 58, "Engine: this program's event-driven code with the friction coefficient set to zero, "
         "no contact method. Box 100 x 100 sphere diameters (D), N 60000, layer depth 5.42 D, one seed.", 12.5, MUTED)
    text(s, X0s[0], 76, "Gamma stepped 1.7 to 7.0 and back by 0.05, 25 drive cycles per step (no settling); "
         "labels from the last 8 cycles of each step. Newest data " + NEWEST + ".", 12.5, MUTED)
    text(s, X0s[0], 94, "Sources: evidence/E0060-results.json (the loops), evidence/E0186-results.json "
         "(structure and period labels, 2026-11-30). Drawn by tools/l0014_pinned.py.", 12.5, MUTED)
    titles = ["A. What the layer does", "B. How often the pattern repeats",
              "C. How often the box-scale structure repeats"]
    subs = ["(pattern shape, or kink between regions)", "(wavelengths 33 D and shorter)",
            "(wavelengths 35 D and longer)"]
    dx, r = 7, 2.7
    rowh = (Y1 - Y0) / ((G_HI - G_LO) / 0.05) * 0.92
    for pi, X0 in enumerate(X0s):
        X1 = X0 + PW

        def gx(f, X0=X0, X1=X1):
            return X0 + 14 + (math.log(f) - math.log(F_LO)) / (math.log(F_HI) - math.log(F_LO)) * (X1 - X0 - 28)

        text(s, X0, 126, titles[pi], 14, bold=True)
        text(s, X0, 142, subs[pi], 11.5, MUTED)
        for g10 in range(20, 71, 5):
            g = g10 / 10
            y = gy(g)
            s.append(f'<line x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
            text(s, X0 - 6, y + 4, f"{g:.1f}", 11, MUTED, "end")
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="{MUTED}"/>')
        s.append(f'<line x1="{X0}" x2="{X0}" y1="{Y0}" y2="{Y1}" stroke="{MUTED}"/>')
        text(s, X0 - 40, (Y0 + Y1) / 2, "Gamma (peak plate acceleration / g)", 12.5, rot=-90, anchor="middle")
        text(s, (X0 + X1) / 2, Y1 + 40, "f* (drive frequency, log scale)", 12.5, anchor="middle")
        for lp in d["loops"]:
            f = lp["f_star"]
            x = gx(f)
            text(s, x, Y1 + 18, f"{f:.2f}".lstrip("0"), 10.5, MUTED, "middle")
            for row in lp["steps"]:
                xs = x + (-dx if row["branch"] == "down" else dx)
                y = gy(row["gamma"])
                tip = (f'{f} {row["gamma"]} {row["branch"]}: {row["structure"]}; pattern '
                       f'{row["short_period"]} {row["short_var"]}; box {row["box_period"]} {row["box_var"]}')
                if pi == 0:
                    s.append(struct_marker(row["structure"], xs, y, r, tip))
                elif pi == 1:
                    per = row["short_period"] if row["short_var"] >= 0.05 else None
                    lean, sh = max(zip(("f", "f/2", "f/4"), row["short_shares"]), key=lambda t: t[1])
                    s.append(period_cell(per, lean, sh, xs, y, 6, rowh, tip))
                else:
                    per = row["box_period"] if row["box_var"] >= 0.05 else None
                    lean, sh = max(zip(("f", "f/2", "f/4"), row["box_shares"]), key=lambda t: t[1])
                    s.append(period_cell(per, lean, sh, xs, y, 6, rowh, tip))
        text(s, gx(0.27) - dx - 1, Y0 - 2, "down", 9, MUTED, "end")
        text(s, gx(0.27) + dx + 1, Y0 - 2, "up", 9, MUTED, "start")

    # legends
    ly = Y1 + 74
    lx = X0s[0]
    text(s, lx, ly, "A: structure", 12.5, bold=True)
    items = [("squares", "squares"), ("stripes", "stripes"), ("hexagons", "hexagons"),
             ("mixed", "mixed (no clear shape)"), ("kink", "kink: two flat regions out of phase"),
             ("long-wave", "long-wave pattern (33-50 D)"),
             ("box-scale", "box-scale, not repeating every 2"),
             ("weak", "weak (below 0.05 D^2)"), ("flat", "flat (below 0.002 D^2)")]
    for i, (k, lab) in enumerate(items):
        xx, yy = lx + (i % 2) * 190, ly + 20 + (i // 2) * 19
        s.append(struct_marker(k, xx + 6, yy - 4, 4.5, lab))
        text(s, xx + 18, yy, lab, 11.5)
    lx = X0s[1]
    text(s, lx, ly, "B and C: period (drive cycles until it repeats)", 12.5, bold=True)
    items = [("f", None, "every cycle (f)"), ("f/2", None, "every 2 cycles (f/2)"),
             ("f/4", None, "every 4 cycles (f/4)"), (None, "f", "unsteady, leaning f"),
             (None, "f/2", "unsteady, leaning f/2"), (None, "f/4", "unsteady, leaning f/4")]
    for i, (per, lean, lab) in enumerate(items):
        xx, yy = lx + (i // 3) * 190, ly + 20 + (i % 3) * 19
        s.append(period_cell(per if per else "u", lean or "f", 0, xx + 6, yy - 4, 9, 9, lab))
        text(s, xx + 18, yy, lab, 11.5)
    s.append(f'<circle cx="{lx + 6}" cy="{ly + 20 + 3 * 19 - 4}" r="1.6" fill="{GRID}"/>')
    text(s, lx + 18, ly + 20 + 3 * 19, "nothing to label (band below 0.05 D^2)", 11.5)
    lx = X0s[2]
    notes = [
        "Each column is one loop: marks left of the",
        "frequency are the way down, right the way up.",
        "All 2130 steps ran to the end.",
        "Period: each band's last 8 cycles, at the",
        "quarter cycle where the pattern is strongest,",
        "split into parts repeating every cycle, every",
        "2 and every 4; a label needs half the variance.",
        "One seed, 25 cycles a step: not a physical result.",
    ]
    for i, t in enumerate(notes):
        text(s, lx, ly + i * 15, t, 11.5, MUTED)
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
