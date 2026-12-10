"""Draw L0015's pinned phase diagram with the pattern at every step of the nudge loops.

usage: l0015_pattern_diagram.py OUT_SVG SURVEY_JSON [SURVEY_JSON ...] [--date YYYY-MM-DD]
                                [--model nudge] [--source "text naming the data"]

SURVEY_JSON is output of tools/l0013_phase_survey.py (one record per stored step of a loop,
with the pattern label from tools/pattern_shape.py); only loops of --model are drawn
(default nudge; another model only to test the drawing). Where several files hold the
same f*, the last one given wins (a later survey of a longer loop replaces an earlier one).

One column per f*. In each column the first step of the loop is in the centre, the first
way down just left of it, the way up right of it, and the way back down after the loop's
highest step further left. Each step is one mark, as in
L0013's diagram (tools/l0013_phase_diagram.py, whose marks and rules are reused):
patterned steps (band variance >= 0.15 D^2) coloured and shaped by label, unpatterned
steps a grey dot, steps that did not complete a cross, steps without height snapshots
an open circle. A transition is a step whose kind differs from the step before it in the
same direction; a short black tick on the outer side of the column marks each one, so
the pattern boundaries on the way up and the way down can be read off separately.

--stopped F:AFTER_STEP:GAMMA:DIRECTION:OUTCOME (repeatable) adds a stopped step that is no
longer in the loop folder (a frozen step removed before the loop was continued past it),
drawn as a cross right after step AFTER_STEP, e.g. 0.84:180:4.55:down:frozen_time.
"""
import json
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from l0013_phase_diagram import COL, FLAT, GRID, INK, MUTED, PATTERNED, kind, marker  # noqa: E402

FS = [0.27, 0.30, 0.33, 0.38, 0.44, 0.50, 0.57, 0.65, 0.74, 0.84]
G_LO, G_HI = 1.65, 7.05
PX0, PY0, PW, PH = 90, 130, 760, 820
W, H = PX0 + PW + 290, PY0 + PH + 80


def gy(g):
    return PY0 + PH - (g - G_LO) / (G_HI - G_LO) * PH


def load(paths, model):
    loops = {}
    for p in paths:
        for lp in json.load(open(p))["loops"]:
            if lp["model"] == model:
                loops[round(lp["f_star"], 2)] = lp
    return loops


def main(out, paths, date, model, source, stopped=()):
    loops = load(paths, model)
    for spec in stopped:
        f, after, g, d, why = spec.split(":")
        loops[round(float(f), 2)]["steps"].append(dict(step=int(after) + 0.5, gamma=float(g), direction=d,
                                                       outcome=why, shape=None))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Helvetica, Arial, DejaVu Sans, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#fcfcfb"/>',
         f'<text x="{PX0}" y="34" font-size="20" font-weight="bold" fill="{INK}">'
         f'Phase diagram, nudge contact method: pattern at every Gamma step</text>',
         f'<text x="{PX0}" y="58" font-size="13" fill="{MUTED}">Box 100 x 100 sphere diameters, '
         'N 60000 spheres, layer depth 5.42 sphere diameters, with friction, one seed per loop, '
         '25 drive cycles per Gamma step of 0.05 (not settled).</text>',
         f'<text x="{PX0}" y="76" font-size="13" fill="{MUTED}">Pattern label from the height '
         f'snapshots of each step (tools/pattern_shape.py). Data: {source}. Newest data {date}.</text>',
         f'<text x="{PX0}" y="94" font-size="13" fill="{MUTED}">In each column: centre the first step '
         '(Gamma 3.0), just left the way down, right the way up, far left the way back down from the top. Black ticks: the kind of pattern '
         'changes from the step before.</text>']
    if model != "nudge":
        s.append(f'<text x="{PX0}" y="112" font-size="13" fill="#b4302a">TEST DRAWING with model '
                 f'"{model}", not the nudge.</text>')
    g = 2.0
    while g <= 7.0 + 1e-9:
        y = gy(g)
        s.append(f'<line x1="{PX0}" x2="{PX0+PW}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        s.append(f'<text x="{PX0-6}" y="{y+4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{g:.1f}</text>')
        g += 0.5
    s.append(f'<line x1="{PX0}" x2="{PX0+PW}" y1="{PY0+PH}" y2="{PY0+PH}" stroke="{MUTED}"/>')
    cw = PW / len(FS)
    count, ticks = {}, 0
    for j, f in enumerate(FS):
        xc = PX0 + cw * (j + 0.5)
        s.append(f'<text x="{xc:.1f}" y="{PY0+PH+16}" font-size="11" fill="{MUTED}" '
                 f'text-anchor="middle">{f:.2f}</text>')
        lp = loops.get(f)
        if lp is None or not lp["steps"]:
            s.append(f'<text x="{xc:.1f}" y="{gy(3.0):.1f}" font-size="10" fill="{MUTED}" '
                     'text-anchor="middle">not labelled yet</text>')
            continue
        prev, prev_g = {}, {}
        steps = sorted(lp["steps"], key=lambda r: r["step"])
        top = max(range(len(steps)), key=lambda i: steps[i]["gamma"])
        for i, r in enumerate(steps):
            k = kind(r)
            count[k] = count.get(k, 0) + 1
            d = r["direction"]
            if d == "down" and i > top:
                d = "back down"         # the descent after the top of the loop
            dx = {"down": -9, "up": 9, "back down": -21}.get(d, 0)
            tip = (f'f* {f}, Gamma {r["gamma"]}, {d}, step {r["step"]}, {r["outcome"]}, '
                   f'label {r.get("shape")}, band variance {r.get("band_variance")}, '
                   f'wavelength {r.get("wavelength")}')
            y = gy(r["gamma"])
            p = prev.get(d)
            if (p is not None and p != k and d != "start"
                    and abs(r["gamma"] - prev_g[d]) < 0.051):
                x1 = xc + (dx + 6 if d == "up" else dx - 15)
                # halfway between this step and the one before it in the same direction
                yt = y +(gy(r["gamma"] - 0.05) - y) / 2 if d == "up" else y + (gy(r["gamma"] + 0.05) - y) / 2
                s.append(f'<line x1="{x1:.1f}" x2="{x1+9:.1f}" y1="{yt:.1f}" y2="{yt:.1f}" '
                         f'stroke="{INK}" stroke-width="1.4"><title>f* {f}, {d}: {p} to {k} '
                         f'at Gamma {r["gamma"]}</title></line>')
                ticks += 1
            prev[d], prev_g[d] = k, r["gamma"]
            s.append(marker(xc + dx, y, k, tip))
    s.append(f'<text x="{PX0+PW/2:.1f}" y="{PY0+PH+38}" font-size="12" fill="{INK}" '
             'text-anchor="middle">f* (dimensionless drive frequency)</text>')
    s.append(f'<text x="30" y="{PY0+PH/2}" font-size="13" fill="{INK}" text-anchor="middle" '
             f'transform="rotate(-90 30 {PY0+PH/2})">Gamma (peak plate acceleration / g)</text>')
    lx, ly = PX0 + PW + 30, PY0
    s.append(f'<text x="{lx}" y="{ly}" font-size="13" font-weight="bold" fill="{INK}">Mark</text>')
    items = [("squares", "squares"), ("stripes", "stripes"), ("hexagons", "hexagons"),
             ("mixed", "patterned, shape not clear"), ("flat", "not patterned"),
             ("stopped", "step did not complete"), ("missing", "no height snapshot")]
    for n, (k, lab) in enumerate(items):
        y = ly + 24 + n * 20
        s.append(marker(lx + 6, y - 4, k, lab))
        s.append(f'<text x="{lx+18}" y="{y}" font-size="12" fill="{INK}">{lab}</text>')
    y = ly + 24 + len(items) * 20
    s.append(f'<line x1="{lx}" x2="{lx+10}" y1="{y-4}" y2="{y-4}" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<text x="{lx+18}" y="{y}" font-size="12" fill="{INK}">kind of pattern changes</text>')
    y += 30
    for t in ["Patterned: height variance at",
              "wavelengths 12.5 to 100 sphere",
              f"diameters of at least {PATTERNED} (sphere",
              "diameter squared). Labels from",
              "the orientation of the spectrum:",
              "squares (two directions at right",
              "angles), stripes (one), hexagons",
              "(three at 60 degrees). The rule is",
              "strict: many squares seen by eye",
              "are labelled 'shape not clear'.",
              "",
              "Steps are 25 cycles each and do",
              "not settle. Where the way down and",
              "the way up differ, part of the gap",
              "is lag behind the ramp, so it is",
              "provisional, not yet hysteresis.",
              "",
              "Crosses: a step that stopped (an",
              "old CPU cap, frozen time or a",
              "non-physical state). Where a cross",
              "has no marks above it, the loop",
              "has not gone further yet."]:
        s.append(f'<text x="{lx}" y="{y}" font-size="11.5" fill="{MUTED}">{t}</text>')
        y += 15
    s.append("</svg>")
    open(out, "w").write("\n".join(s) + "\n")
    print("marks", dict(sorted(count.items())), "transitions", ticks)


if __name__ == "__main__":
    a = sys.argv[1:]
    opt, stopped = {}, []
    while "--stopped" in a:
        i = a.index("--stopped")
        stopped.append(a[i + 1])
        del a[i:i + 2]
    for key in ("--date", "--model", "--source"):
        if key in a:
            i = a.index(key)
            opt[key] = a[i + 1]
            del a[i:i + 2]
    main(a[0], a[1:], opt.get("--date", "unknown"), opt.get("--model", "nudge"),
         opt.get("--source", "survey files given on the command line"), stopped)
