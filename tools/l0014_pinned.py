"""Draw L0014's two pinned figures from recorded data only.

  lines/L0014/pinned/phase-diagram.svg
      Gamma against f* for every step of the fast pass without friction, each
      step marked by its pattern shape label (evidence/E0169-results.json).
  lines/L0014/pinned/hysteresis-diagrams.svg
      Pattern amplitude against Gamma, way up and way down, one panel per
      frequency (amplitudes from evidence/E0060-results.json, copied into
      E0169).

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


def kind(row):
    if row["shape"] == "flat":
        return "flat"
    return row["shape"] if row["patterned"] else "weak"


def phase_diagram(d, out):
    W, H = 1060, 900
    X0, X1, Y0, Y1 = 90, 760, 120, 830
    G_LO, G_HI = 1.65, 7.05
    F_LO, F_HI = 0.25, 0.92

    def gx(f):
        return X0 + (math.log(f) - math.log(F_LO)) / (math.log(F_HI) - math.log(F_LO)) * (X1 - X0)

    def gy(g):
        return Y1 - (g - G_LO) / (G_HI - G_LO) * (Y1 - Y0)

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" {FONT}>',
         f'<rect width="{W}" height="{H}" fill="{SURF}"/>']
    text(s, X0, 34, "Phase diagram, friction off: pattern shape at every step of the fast pass", 20, bold=True)
    text(s, X0, 58, "Engine: this program's event-driven code with the friction coefficient set to zero, "
         "no contact method. Box 100 x 100 sphere diameters (D), N 60000,", 12.5, MUTED)
    text(s, X0, 76, "layer depth 5.42 D, one seed. Gamma stepped 1.7 to 7.0 and back by 0.05, 25 drive cycles "
         "per step (no settling). Newest data " + NEWEST + ".", 12.5, MUTED)
    text(s, X0, 94, "Sources: evidence/E0060-results.json (the loops), evidence/E0169-results.json "
         "(shape labels, 2026-11-30). Drawn by tools/l0014_pinned.py.", 12.5, MUTED)
    for g10 in range(20, 71, 5):
        g = g10 / 10
        y = gy(g)
        s.append(f'<line x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        text(s, X0 - 8, y + 4, f"{g:.1f}", 12, MUTED, "end")
    s.append(f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="{MUTED}"/>')
    s.append(f'<line x1="{X0}" x2="{X0}" y1="{Y0}" y2="{Y1}" stroke="{MUTED}"/>')
    text(s, 30, (Y0 + Y1) / 2, "Gamma (peak plate acceleration / g)", 14, rot=-90, anchor="middle")
    text(s, (X0 + X1) / 2, Y1 + 46, "f* (dimensionless drive frequency, log scale)", 14, anchor="middle")
    dx, r = 8, 2.9
    for lp in d["loops"]:
        f = lp["f_star"]
        x = gx(f)
        text(s, x, Y1 + 20, f"{f:.2f}", 12, MUTED, "middle")
        for row in lp["steps"]:
            side = -dx if row["branch"] == "down" else dx
            tip = (f'{row["gamma"]} {row["branch"]}: {row["shape"]}, var {row["band_variance"]}, '
                   f'A {row["A"]}')
            s.append(marker(kind(row), x + side, gy(row["gamma"]), r, tip))
    text(s, gx(0.27) - dx - 2, Y0 - 8, "down", 10, MUTED, "end")
    text(s, gx(0.27) + dx + 2, Y0 - 8, "up", 10, MUTED, "start")

    lx, ly = 790, 136
    text(s, lx, ly, "Pattern shape label", 13, bold=True)
    text(s, lx, ly + 16, "(fixed classifier on the layer's height", 11, MUTED)
    text(s, lx, ly + 30, "map, one moment per cycle)", 11, MUTED)
    y = ly + 56
    for k, lab in [("squares", "squares"), ("stripes", "stripes"), ("hexagons", "hexagons"),
                   ("mixed", "mixed (none of these clearly)"), ("weak", "barely patterned"),
                   ("flat", "flat")]:
        s.append(marker(k, lx + 8, y - 4, 5.5, lab))
        text(s, lx + 22, y, lab, 12)
        y += 22
    y += 8
    notes = [
        "Each column is one loop. Marks left",
        "of the frequency are the way down,",
        "right of it the way up.",
        "",
        "Every one of the 2130 steps ran to",
        "the end: none failed or was stopped.",
        "",
        "'Barely patterned': height variance",
        "at wavelengths L/8 to L below",
        "0.05 D^2 (labelled, but too weak",
        "to call). 'Flat': below 0.002 D^2.",
        "",
        "Not shown: whether the pattern",
        "repeats every 2 or every 4 drive",
        "cycles; the label looks at one",
        "moment of the cycle only.",
        "",
        "The strict label undercounts: by",
        "eye most 'mixed' steps near onset",
        "at f* 0.27 and 0.30 are squares",
        "with defects, and at 0.44 stripes",
        "still forming. One seed at 25",
        "cycles a step: not a physical result.",
    ]
    for t in notes:
        text(s, lx, y, t, 11.5, MUTED)
        y += 15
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
        "the height variation including it is about 4 to 9 times",
        "the pattern's (median per loop; evidence/E0169-results.json).",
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
    d = json.load(open("evidence/E0169-results.json"))
    Path(outdir).mkdir(parents=True, exist_ok=True)
    phase_diagram(d, f"{outdir}/phase-diagram.svg")
    hysteresis(d, f"{outdir}/hysteresis-diagrams.svg")


if __name__ == "__main__":
    main(sys.argv[1])
