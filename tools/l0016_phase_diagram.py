"""Draw L0016's pinned phase diagram (lines/L0016/pinned/phase-diagram.svg).

Every condition the baseline fast pass ran (E0073: the unmodified engine, with
friction), Gamma against f*, from recorded data only:
  evidence/E0170-steps.json  per step: Gamma, branch, outcome, and the pattern
                             numbers of tools/pattern_shape.py (written by
                             tools/l0016_step_survey.py next to the data).
Marks: the way down from Gamma 3.0 left of each frequency's column, the way back
up right of it, the first step (Gamma 3.0, 50 cycles) on the column.  Shape
of the pattern by colour and marker; filled if the band variance (height
variance at the pattern's wavelengths) is at least 0.5 D^2 (patterned, the
threshold of decision D0127), hollow if below (weak pattern); a small grey dot
if the tool calls it flat (below 0.002 D^2).  A step that did not finish is
marked by why it stopped.

Above Gamma 5 (a separate panel of the same axes): the loops started at Gamma
6.0 (E0206, evidence/E0206-results.json; 100 cycles at 6.0, then 25 cycles a
step of 0.1), the down loop left of the column, the up loop right of it, and
the up loop's return from Gamma 7.0 further right.  These runs kept no height
fields, so a finished step is a small open circle, except where a 25-cycle
continuation of that step's end state was labelled (E0218,
evidence/E0218-results.json), which draws the label's shape at that step.

Usage: python3 tools/l0016_phase_diagram.py lines/L0016/pinned/phase-diagram.svg
"""
import json
import math
import sys
from collections import Counter

STEPS = "evidence/E0170-steps.json"
HIGH = "evidence/E0206-results.json"
CONT = "evidence/E0218-results.json"
PATTERNED = 0.5

INK, MUTED, GRID, SURF = "#1f1f1d", "#6b6b66", "#e4e3df", "#ffffff"
RED = "#c0392b"
SHAPES = {  # label: (colour, marker, legend text)
    "squares": ("#2a78d6", "square", "squares"),
    "stripes": ("#eb6834", "bar", "stripes"),
    "hexagons": ("#1baf7a", "hex", "hexagons"),
    "mixed": ("#eda100", "circle", "mixed (none of the three)"),
}

W, H = 1000, 1320
X0, X1, Y0, Y1 = 90, 700, 140, 1240
G_LO, G_HI = 2.0, 7.1
G_GAP = (4.6, 4.95)  # nothing ran here; drawn as a break in the axis
F_LO, F_HI = 0.25, 0.92


def gx(f):
    return X0 + (math.log(f) - math.log(F_LO)) / (math.log(F_HI) - math.log(F_LO)) * (X1 - X0)


def gy(g):
    return Y1 - (g - G_LO) / (G_HI - G_LO) * (Y1 - Y0)


def marker(kind, x, y, colour, filled, tip, r=4.6):
    fill = colour if filled else SURF
    a = f'fill="{fill}" stroke="{colour}" stroke-width="1.6"'
    t = f"<title>{tip}</title>"
    if kind == "square":
        return f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" {a}>{t}</rect>'
    if kind == "bar":
        return f'<rect x="{x - r - 1:.1f}" y="{y - r / 2:.1f}" width="{2 * r + 2:.1f}" height="{r:.1f}" {a}>{t}</rect>'
    if kind == "hex":
        pts = " ".join(f"{x + r * 1.1 * math.cos(math.pi / 3 * i):.1f},{y + r * 1.1 * math.sin(math.pi / 3 * i):.1f}"
                       for i in range(6))
        return f'<polygon points="{pts}" {a}>{t}</polygon>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" {a}>{t}</circle>'


def stop_mark(mode, x, y, tip):
    t = f"<title>{tip}</title>"
    if mode == "physical_failure":
        h = 5
        return (f'<g stroke="{RED}" stroke-width="2.4" stroke-linecap="round">{t}'
                f'<line x1="{x - h:.1f}" y1="{y - h:.1f}" x2="{x + h:.1f}" y2="{y + h:.1f}"/>'
                f'<line x1="{x - h:.1f}" y1="{y + h:.1f}" x2="{x + h:.1f}" y2="{y - h:.1f}"/></g>')
    if mode == "frozen_time":
        h = 6
        return (f'<polygon points="{x:.1f},{y - h:.1f} {x + h:.1f},{y + h * 0.8:.1f} {x - h:.1f},{y + h * 0.8:.1f}" '
                f'fill="{SURF}" stroke="{RED}" stroke-width="2">{t}</polygon>')
    # cpu_budget or anything else: a stop bar
    return (f'<g stroke="{INK}" stroke-width="2.6" stroke-linecap="round">{t}'
            f'<line x1="{x - 6:.1f}" y1="{y:.1f}" x2="{x + 6:.1f}" y2="{y:.1f}"/></g>')


def high(add, counts):
    """The Gamma-6 loops (E0206) and the labels of their continued states (E0218)."""
    loops = json.load(open(HIGH))["loops"]
    labels = {}
    for r in json.load(open(CONT))["rows"]:
        if r.get("shape_short"):
            art, step = r["source"].split()[:2]
            step = step.rstrip(",")
            labels[(art, step)] = r
            if step == "step-000":  # the 100-cycle hold is identical in both loops of a frequency
                labels[(r["f_star"], "hold")] = r
    dx = 8
    for lp in loops:
        f = lp["f_star"]
        x = gx(f)
        top = False
        for st in lp["steps"]:
            g = st["gamma"]
            if st["step"] == "step-000-g6.0":
                off = 0
            elif lp["branch"] == "down":
                off = -dx
            else:
                top = top or g >= 7.0 - 1e-9
                off = 2 * dx if (top and g < 7.0 - 1e-9) else dx
            y = gy(g)
            tip = (f'f* {f}, Gamma {g}, {"down loop" if lp["branch"] == "down" else "up loop"}, {st["outcome"]}, '
                   f'{st["cycles_completed"]} cycles')
            if st["outcome"] != "completed":
                if off == 0 and lp["branch"] == "up":
                    off = dx // 2  # the two identical failed starts side by side
                elif off == 0:
                    off = -dx // 2
                add(stop_mark(st["outcome"], x + off, y, tip))
                counts["high stop " + st["outcome"]] += 1
                continue
            lab = labels.get((f, "hold")) if off == 0 else labels.get((lp["artifact"], st["step"][:8]))
            if lab is not None:
                bv = lab["short_var"]
                tip += (f'; continued {lab["cycles_completed"]} cycles (E0218): pattern repeats every four cycles ({lab["short_period"]}), '
                        f'{lab["shape_short"]}, band variance {bv} D^2')
                c, kind, _ = SHAPES[lab["shape_short"]]
                add(marker(kind, x + off, y, c, bv >= PATTERNED, tip))
                counts["high " + lab["shape_short"] + (" patterned" if bv >= PATTERNED else " weak")] += 1
                continue
            add(f'<circle cx="{x + off:.1f}" cy="{y:.1f}" r="3" fill="none" stroke="{MUTED}">'
                f'<title>{tip}; no height fields</title></circle>')
            counts["high no fields"] += 1


def main(out):
    d = json.load(open(STEPS))
    loops = sorted(d["loops"], key=lambda lp: lp["settings"]["f_star"] if lp["settings"] else 0)
    st0 = next(lp["settings"] for lp in loops if lp["settings"])
    commits = {lp["settings"]["engine_commit"][:7] for lp in loops if lp["settings"]}
    counts = Counter()
    s = []
    add = s.append
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'font-family="Helvetica, Arial, DejaVu Sans, sans-serif">')
    add(f'<rect width="{W}" height="{H}" fill="{SURF}"/>')
    add(f'<text x="{X0}" y="34" font-size="20" fill="{INK}" font-weight="bold">'
        'L0016 phase diagram: unmodified engine with friction, fast pass</text>')
    add(f'<text x="{X0}" y="118" font-size="13" fill="{MUTED}">Above Gamma 5: loops started at Gamma 6.0, Hatteras, Dec 1-3 2026 '
        '(E0206); labels of continued states (E0218), 2026-12-03.</text>')
    add(f'<text x="{X0}" y="58" font-size="13" fill="{MUTED}">Engine: main, no long-contact method '
        f'({len(commits)} commits, engine code identical). Box 100 x 100 sphere diameters (D), '
        f'N {st0["particle_count"]}, depth {st0["depth"]} D.</text>')
    add(f'<text x="{X0}" y="78" font-size="13" fill="{MUTED}">Each loop: Gamma 3.0 (50 cycles), down in '
        'steps of 0.05 (25 cycles each) until a step did not finish, then up until a step did not finish.</text>')
    add(f'<text x="{X0}" y="98" font-size="13" fill="{MUTED}">Runs E0073, Mac, Nov 18-20 2026 (newest data '
        '2026-11-20); patterns labelled 2026-11-30 (E0170, evidence/E0170-steps.json).</text>')
    g = G_LO
    while g <= G_HI + 1e-9:
        y = gy(g)
        if round(g * 100) % 50 == 0 and not (G_GAP[0] < g < G_GAP[1]):
            add(f'<line x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
            add(f'<text x="{X0 - 8}" y="{y + 4:.1f}" font-size="12" fill="{MUTED}" text-anchor="end">{g:.1f}</text>')
        g = round(g + 0.05, 2)
    add(f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="{MUTED}"/>')
    add(f'<line x1="{X0}" x2="{X0}" y1="{Y0}" y2="{Y1}" stroke="{MUTED}"/>')
    add(f'<rect x="{X0 - 6}" y="{gy(G_GAP[1]):.1f}" width="{X1 - X0 + 6}" height="{gy(G_GAP[0]) - gy(G_GAP[1]):.1f}" '
        f'fill="#f4f3f0"/>')
    add(f'<text x="{(X0 + X1) / 2}" y="{(gy(G_GAP[0]) + gy(G_GAP[1])) / 2 + 4:.1f}" font-size="12" fill="{MUTED}" '
        'text-anchor="middle">Below: loops from Gamma 3.0 (E0073). Above: loops started at Gamma 6.0 (E0206).</text>')
    add(f'<text x="30" y="{(Y0 + Y1) / 2}" font-size="14" fill="{INK}" text-anchor="middle" '
        f'transform="rotate(-90 30 {(Y0 + Y1) / 2})">Gamma (peak plate acceleration / g)</text>')
    add(f'<text x="{(X0 + X1) / 2}" y="{Y1 + 44}" font-size="14" fill="{INK}" text-anchor="middle">'
        'f* (dimensionless drive frequency, log scale)</text>')

    dx = 8
    for lp in loops:
        if not lp["settings"]:
            continue
        f = lp["settings"]["f_star"]
        x = gx(f)
        add(f'<text x="{x:.1f}" y="{Y1 + 20}" font-size="12" fill="{MUTED}" text-anchor="middle">{f:.2f}</text>')
        for stp in lp["steps"]:
            off = {"start": 0, "down": -dx, "up": dx}[stp["branch"]]
            y = gy(stp["gamma"])
            tip = (f'f* {f}, Gamma {stp["gamma"]}, {stp["branch"]}, {stp["outcome"]}, '
                   f'{stp["cycles"]} cycles')
            if stp["outcome"] != "completed":
                add(stop_mark(stp["outcome"], x + off, y, tip))
                counts["stop " + stp["outcome"]] += 1
                continue
            if "shape" not in stp:
                add(f'<circle cx="{x + off:.1f}" cy="{y:.1f}" r="3" fill="none" stroke="{MUTED}">'
                    f'<title>{tip}; no height fields</title></circle>')
                counts["no fields"] += 1
                continue
            bv = stp["band_variance"]
            tip += f'; {stp["shape"]}, band variance {bv} D^2, wavelength {stp["wavelength"]} D'
            if stp["shape"] == "flat":
                add(f'<circle cx="{x + off:.1f}" cy="{y:.1f}" r="2.2" fill="{MUTED}"><title>{tip}</title></circle>')
                counts["flat"] += 1
                continue
            c, kind, _ = SHAPES[stp["shape"]]
            add(marker(kind, x + off, y, c, bv >= PATTERNED, tip))
            counts[stp["shape"] + (" patterned" if bv >= PATTERNED else " weak")] += 1
        if not any(x_["outcome"] == "completed" for x_ in lp["steps"]):
            add(f'<text x="{x:.1f}" y="{gy(3.0) - 22:.1f}" font-size="10" fill="{MUTED}" '
                'text-anchor="middle">first step</text>')
            add(f'<text x="{x:.1f}" y="{gy(3.0) - 10:.1f}" font-size="10" fill="{MUTED}" '
                'text-anchor="middle">failed</text>')

    high(add, counts)

    lx, ly = 728, 160
    add(f'<text x="{lx}" y="{ly}" font-size="13" fill="{INK}" font-weight="bold">Pattern seen</text>')
    add(f'<text x="{lx}" y="{ly + 16}" font-size="11" fill="{MUTED}">(shape of the height field over the</text>')
    add(f'<text x="{lx}" y="{ly + 30}" font-size="11" fill="{MUTED}">step\'s last 25 cycles, by an automatic</text>')
    add(f'<text x="{lx}" y="{ly + 44}" font-size="11" fill="{MUTED}">label from its power spectrum)</text>')
    y = ly + 68
    for key, (c, kind, lab) in SHAPES.items():
        add(marker(kind, lx + 8, y - 4, c, True, lab))
        add(marker(kind, lx + 26, y - 4, c, False, lab + ", weak"))
        add(f'<text x="{lx + 40}" y="{y}" font-size="12" fill="{INK}">{lab}</text>')
        y += 22
    add(f'<circle cx="{lx + 8}" cy="{y - 4}" r="2.2" fill="{MUTED}"/>')
    add(f'<text x="{lx + 40}" y="{y}" font-size="12" fill="{INK}">flat (no pattern)</text>')
    y += 22
    add(f'<circle cx="{lx + 8}" cy="{y - 4}" r="3" fill="none" stroke="{MUTED}"/>')
    add(f'<text x="{lx + 40}" y="{y}" font-size="12" fill="{INK}">finished, no height fields</text>')
    y += 22
    for t in ["Filled: patterned (band variance at",
              "least 0.5 D^2). Hollow: weak pattern",
              "(0.002 to 0.5 D^2)."]:
        add(f'<text x="{lx}" y="{y}" font-size="11" fill="{MUTED}">{t}</text>')
        y += 14
    y += 14
    add(f'<text x="{lx}" y="{y}" font-size="13" fill="{INK}" font-weight="bold">Step did not finish</text>')
    y += 22
    for mode, lab in [("physical_failure", ["engine failed: particles", "overlapped"]),
                      ("frozen_time", ["engine failed: simulated", "time stopped advancing"]),
                      ("cpu_budget", ["stopped by its CPU cap", "(0.5 CPU-h down, 2 up)"])]:
        add(stop_mark(mode, lx + 8, y - 4, lab[0]))
        add(f'<text x="{lx + 26}" y="{y}" font-size="12" fill="{INK}">{lab[0]}</text>')
        add(f'<text x="{lx + 26}" y="{y + 14}" font-size="12" fill="{INK}">{lab[1]}</text>')
        y += 36
    y += 6
    for t in ["In each column, marks left of the",
              "frequency are the way down from",
              "Gamma 3.0, marks right of it the way",
              "back up; the mark on it is the first",
              "step. Every step is one seed, 25",
              "cycles, not settled. The automatic",
              "label is strict: a pattern still",
              "forming, or one the box's integer",
              "wavelengths cannot fit, is 'mixed'.",
              "Wavelengths shorter than 12.5 D (an",
              "eighth of the box) are not measured.",
              "",
              "Above Gamma 5: two loops per",
              "frequency from Gamma 6.0 (100",
              "cycles), steps of 0.1: down loop left,",
              "up loop right, its return from 7.0",
              "further right. No height fields were",
              "kept: an open circle is a finished",
              "step without a label. A shape is the",
              "label of a 25-cycle continuation of",
              "that step (all 14 labelled repeat",
              "every four cycles). Identical starts",
              "that failed are drawn as a pair."]:
        add(f'<text x="{lx}" y="{y}" font-size="11.5" fill="{MUTED}">{t}</text>')
        y += 15
    add("</svg>")
    open(out, "w").write("\n".join(s) + "\n")
    print(dict(counts))


if __name__ == "__main__":
    main(sys.argv[1])
