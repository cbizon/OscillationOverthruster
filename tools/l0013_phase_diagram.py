"""Draw L0013's pinned phase diagram (lines/L0013/pinned/phase-diagram.svg).

usage: l0013_phase_diagram.py SURVEY_JSON OUT_SVG [--date YYYY-MM-DD]

SURVEY_JSON is the output of tools/l0013_phase_survey.py (experiment E0167):
one record per stored step of the three 3D fast passes.  One panel per
model (friction off; nudge; unmodified engine with friction), Gamma up the
page, one column per f*.  In each column the way down is drawn left of the
centre and the way up right of it (the first step of a loop, "start", in
the centre).  Each step is one mark:
  - patterned (band variance at least 0.15 D^2): coloured by the
    classifier's label, with a matching marker shape (squares: square,
    stripes: bar, hexagons: hexagon, mixed: diamond);
  - not patterned: a small grey dot;
  - a step that did not complete (CPU cap, frozen time, non-physical state):
    a dark cross, whatever its pattern;
  - a step with no readable height snapshots: an open circle.
Hovering a mark (other than a not-patterned dot) shows its Gamma, label
and band variance.
"""
import json
import sys

PATTERNED = 0.15
COL = {"squares": "#2a78d6", "stripes": "#eb6834", "hexagons": "#1baf7a", "mixed": "#eda100"}
INK, MUTED, GRID, FLAT = "#0b0b0b", "#52514e", "#e4e3df", "#b5b4ae"
MODELS = [("mu0", "Friction off", "unmodified engine, friction set to 0 (E0060)"),
          ("nudge", "Nudge", "nudge contact method, with friction (E0065, E0089)"),
          ("baseline", "Baseline with friction", "unmodified engine, with friction (E0073)")]
FS = [0.27, 0.30, 0.33, 0.38, 0.44, 0.50, 0.57, 0.65, 0.74, 0.84]
G_LO, G_HI = 1.65, 7.05
PW, PH, PX0, PY0, GAP = 360, 820, 80, 150, 40
W, H = PX0 + 3 * PW + 2 * GAP + 250, PY0 + PH + 90


def gy(g):
    return PY0 + PH - (g - G_LO) / (G_HI - G_LO) * PH


DEFS = (f'<defs>'
        f'<rect id="squares" x="-2.6" y="-2.6" width="5.2" height="5.2" fill="{COL["squares"]}"/>'
        f'<rect id="stripes" x="-1.4" y="-3" width="2.8" height="6" fill="{COL["stripes"]}"/>'
        f'<polygon id="hexagons" points="3,0 1.5,2.6 -1.5,2.6 -3,0 -1.5,-2.6 1.5,-2.6" fill="{COL["hexagons"]}"/>'
        f'<polygon id="mixed" points="0,-3 3,0 0,3 -3,0" fill="{COL["mixed"]}"/>'
        f'<circle id="flat" r="1.5" fill="{FLAT}"/>'
        f'<path id="stopped" d="M-3.5,-3.5L3.5,3.5M-3.5,3.5L3.5,-3.5" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<circle id="missing" r="2.6" fill="none" stroke="{INK}" stroke-width="1"/>'
        '</defs>')


def marker(x, y, shape, tip):
    """One mark: a reference to a shape defined once in DEFS, with its hover text."""
    if tip is None:
        return f'<use href="#{shape}" x="{x:.1f}" y="{y:.1f}"/>'
    return f'<use href="#{shape}" x="{x:.1f}" y="{y:.1f}"><title>{tip}</title></use>'


def kind(r):
    if r["outcome"] != "completed":
        return "stopped"
    if r.get("shape") in (None, "no fields", "unreadable"):
        return "missing"
    if r.get("band_variance", 0) < PATTERNED:
        return "flat"
    return r["shape"] if r["shape"] in COL else "flat"


def main(survey, out, date):
    d = json.load(open(survey))
    loops = {(lp["model"], round(lp["f_star"], 2)): lp for lp in d["loops"]}
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Helvetica, Arial, DejaVu Sans, sans-serif">',
         DEFS, f'<rect width="{W}" height="{H}" fill="#fcfcfb"/>',
         f'<text x="{PX0}" y="34" font-size="20" font-weight="bold" fill="{INK}">'
         'Phase diagram of the 3D fast passes: pattern at every Gamma step, three contact models</text>',
         f'<text x="{PX0}" y="58" font-size="13" fill="{MUTED}">Box 100 x 100 sphere diameters, '
         'N 60000 spheres, layer depth 5.42 sphere diameters, one seed per loop, 25 drive cycles per '
         'Gamma step of 0.05 (not settled).</text>',
         f'<text x="{PX0}" y="76" font-size="13" fill="{MUTED}">Pattern label from the height '
         'snapshots of each step (experiment E0167, evidence/E0167-results.json; '
         f'tools/pattern_shape.py). Newest data {date}.</text>',
         f'<text x="{PX0}" y="94" font-size="13" fill="{MUTED}">In each column: left marks the way '
         'down, right marks the way up, centre the first step of the loop.</text>']
    absent = [t for m, t, _ in MODELS if not any(k[0] == m for k in loops)]
    if absent:
        s.append(f'<text x="{PX0}" y="112" font-size="13" fill="#b4302a">Not labelled yet (the labelling '
                 f'job has not run; the pass itself has its snapshots): {", ".join(absent)}.</text>')
    count = {}
    for i, (m, title, sub) in enumerate(MODELS):
        x0 = PX0 + i * (PW + GAP)
        s.append(f'<text x="{x0}" y="{PY0-26}" font-size="15" font-weight="bold" fill="{INK}">{title}</text>')
        s.append(f'<text x="{x0}" y="{PY0-10}" font-size="11" fill="{MUTED}">{sub}</text>')
        g = 2.0
        while g <= 7.0 + 1e-9:
            y = gy(g)
            s.append(f'<line x1="{x0}" x2="{x0+PW}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
            s.append(f'<text x="{x0-6}" y="{y+4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{g:.1f}</text>')
            g += 0.5
        s.append(f'<line x1="{x0}" x2="{x0+PW}" y1="{PY0+PH}" y2="{PY0+PH}" stroke="{MUTED}"/>')
        cw = PW / len(FS)
        for j, f in enumerate(FS):
            xc = x0 + cw * (j + 0.5)
            s.append(f'<text x="{xc:.1f}" y="{PY0+PH+16}" font-size="10.5" fill="{MUTED}" '
                     f'text-anchor="middle">{f:.2f}</text>')
            lp = loops.get((m, f))
            if lp is None or not lp["steps"]:
                s.append(f'<text x="{xc:.1f}" y="{gy(3.0):.1f}" font-size="10" fill="{MUTED}" '
                         'text-anchor="middle">not labelled yet</text>')
                continue
            for r in lp["steps"]:
                k = kind(r)
                count[(m, k)] = count.get((m, k), 0) + 1
                dx = {"down": -6, "up": 6}.get(r["direction"], 0)
                bvar = r.get("band_variance")
                if k == "flat":
                    tip = None  # keeps the file small; not patterned marks carry no hover text
                else:
                    tip = (f'Gamma {r["gamma"]} {r["direction"]}: '
                           f'{r["outcome"] + ", " if r["outcome"] != "completed" else ""}{r.get("shape")}, '
                           f'band variance {"-" if bvar is None else round(bvar, 2)}')
                s.append(marker(xc + dx, gy(r["gamma"]), k, tip))
        s.append(f'<text x="{x0+PW/2:.1f}" y="{PY0+PH+36}" font-size="12" fill="{INK}" '
                 'text-anchor="middle">f* (dimensionless drive frequency)</text>')
    s.append(f'<text x="24" y="{PY0+PH/2}" font-size="13" fill="{INK}" text-anchor="middle" '
             f'transform="rotate(-90 24 {PY0+PH/2})">Gamma (peak plate acceleration / g)</text>')
    lx, ly = PX0 + 3 * PW + 2 * GAP + 20, PY0
    s.append(f'<text x="{lx}" y="{ly}" font-size="13" font-weight="bold" fill="{INK}">Mark</text>')
    items = [("squares", "squares"), ("stripes", "stripes"), ("hexagons", "hexagons"),
             ("mixed", "patterned, shape not clear"),
             ("flat", "not patterned"), ("stopped", "step did not complete"),
             ("missing", "no height snapshot")]
    for n, (k, lab) in enumerate(items):
        y = ly + 24 + n * 20
        s.append(marker(lx + 6, y - 4, k, lab))
        s.append(f'<text x="{lx+18}" y="{y}" font-size="12" fill="{INK}">{lab}</text>')
    y = ly + 24 + len(items) * 20 + 14
    for t in ["Patterned: height variance at",
              f"wavelengths 12.5 to 100 sphere",
              f"diameters of at least {PATTERNED} (diameter",
              "squared). Labels from the",
              "orientation of the spectrum:",
              "squares (two directions at",
              "right angles), stripes (one),",
              "hexagons (three at 60 degrees).",
              "The rule is strict: many squares",
              "seen by eye are labelled 'shape",
              "not clear'.",
              "",
              "The steps are 25 cycles each and",
              "do not settle; the gap between",
              "way down and way up includes",
              "ramp lag, so it is not yet",
              "hysteresis.",
              "",
              "Stopped steps: CPU cap, frozen",
              "time or a non-physical state.",
              "Where a cross has no marks",
              "above it, the loop ended there."]:
        s.append(f'<text x="{lx}" y="{y}" font-size="11.5" fill="{MUTED}">{t}</text>')
        y += 15
    s.append("</svg>")
    open(out, "w").write("\n".join(s) + "\n")
    for k in sorted(count):
        print(k, count[k])


if __name__ == "__main__":
    a = sys.argv[1:]
    date = a[a.index("--date") + 1] if "--date" in a else "unknown"
    main(a[0], a[1], date)
