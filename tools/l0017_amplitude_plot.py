"""Draw L0017's pinned plot: pattern amplitude against Gamma for each slow loop.

usage: l0017_amplitude_plot.py OUT.svg

Reads only committed evidence files (paths below).  One panel per frequency
f* (all loops so far use the frictionless model, so friction is a panel
label, not a panel).  In each panel, each loop is one colour; the way up is a
solid line with filled dots, the way down a dashed line with open dots.
Every loop is read over the same window: the last 100 cycles of each step
(the whole step for the 100-cycle loop; for the 25-cycle loop, the whole step,
which is all it has).  Panels for loops that are still running or have no
data yet say so.  The f* 0.27 panel also shows the quench test (E0162):
separate runs that settle a square pattern at Gamma 2.2 and then drop straight
to one Gamma and settle again, drawn as diamonds at that Gamma (last 100
cycles of the run after the drop).  Where a quench run was continued (E0196
continues the Gamma 1.8 run, E0203 the Gamma 1.95 run), the continuation's last
100 cycles replace the original's; the same for a loop step continued as its
own run (E0228 continues the f* 0.38 way-down Gamma 2.0 step; E0230 both
f* 0.30 Gamma 1.85 steps; E0231 the f* 0.27 way-up 1.8 step).  Extra runs at
one Gamma from other initial conditions (E0231 seeds 2 and 3) are drawn as
filled triangles; seed-1 loop steps continued to a new Gamma (E0260, extra
points marked "new_gamma") as open triangles, pointing down for the way down
and up for the way up; an extra run continued later (E0270 continues
E0260's 1.75 run, extra point marked "replaces_extra") replaces that point
with the continuation's last 100 cycles.  Repeat seeds of a quench Gamma (E0202,
seeds 16 and 17 at 1.85) are drawn as their own diamonds.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "evidence"

COL = {"25": "#9aa5b1", "100": "#2a7ab0", "400": "#c0582b", "settle": "#2e8b57"}


def load(p):
    p = EV / p
    return json.loads(p.read_text()) if p.exists() else None


def f044_series():
    """(label, colour, up[(g,A)], down[(g,A)]) for the f* 0.44 loops."""
    out = []
    e69 = load("E0069-results.json")
    up = [(r["gamma"], r["25"]["up_A"]) for r in e69["table"]]
    dn = [(r["gamma"], r["25"]["down_A"]) for r in e69["table"]]
    out.append(("25 cycles a step (fast pass, whole step)", COL["25"], up, dn))
    e64 = load("E0064-results.json")
    up = [(s["gamma"], s["A"]) for s in e64["steps"] if s["direction"] == "up"]
    dn = [(s["gamma"], s["A"]) for s in e64["steps"] if s["direction"] == "down"]
    out.append(("100 cycles a step", COL["100"], up, dn))
    l1 = load("E0069-last100.json")
    if l1:
        up = [(s["gamma"], s["A_last100"]) for s in l1["steps"] if s["branch"] == "up"]
        dn = [(s["gamma"], s["A_last100"]) for s in l1["steps"] if s["branch"] == "down"]
        out.append(("400 cycles a step (last 100)", COL["400"], up, dn))
    e90 = load("E0090-results.json")
    up = [(s["gamma"], s["A_last100"]) for s in e90["steps"] if s["branch"] == "up"]
    dn = [(s["gamma"], s["A_last100"]) for s in e90["steps"] if s["branch"] == "down"]
    out.append(("settle-then-step, 200 to 400 cycles (last 100)", COL["settle"], up, dn))
    return out


def new_series(fstar, exp):
    """Settle-then-step loop at a lower f*, if its evidence exists."""
    d = load(f"{exp}-results.json")
    if not d:
        return [], f"{exp}: running on Hatteras, no steps collected yet", []
    up = [(s["gamma"], s["A_last100"]) for s in d["steps"] if s["branch"] == "up"]
    dn = [(s["gamma"], s["A_last100"]) for s in d["steps"] if s["branch"] == "down"]
    note = d.get("state_note", "") or NOTES.get(exp, "")
    extra, notes = [], []
    for cont in LOOP_CONT.get(exp, []):  # a loop step continued as its own run
        c = load(cont)
        if c:
            reps = c.get("replacements", [dict(c["replaces"], A_last100=c["A_last100"])] if "replaces" in c else [])
            for k in reps:
                br = up if k["branch"] == "up" else dn
                br[:] = [(g, k["A_last100"] if g == k["gamma"] else a) for g, a in br]
            for e in c.get("extra_points", []):
                if e.get("replaces_extra"):  # a continued extra run: its last 100 cycles replace the earlier point
                    extra = [x for x in extra if (x[0], x[2]) != (e["gamma"], e.get("branch", "up"))]
                extra.append((e["gamma"], e["A_last100"], e.get("branch", "up"), bool(e.get("new_gamma"))))
            if cont in CONT_NOTES:
                notes.append(CONT_NOTES[cont])
    note = "; ".join(notes) or note
    return [("settle-then-step (last 100)", COL["settle"], up, dn)], note, extra


def quench_points():
    """(Gamma, A_last100) after the drop, from the quench test evidence."""
    d = load("E0162-interim.json")  # per-run steps (E0162-results.json is the judgement)
    if not d:
        return []
    pts = {(st["gamma"], j.get("seed")): st["A_last100"] for j in d["jobs"]
           for st in j["steps"] if st["step"] > 0}
    for cont in ("E0196-results.json", "E0203-results.json"):  # continued quench runs
        c = load(cont)
        if c:
            last = max(c["steps"], key=lambda st: st["step"])
            # replaces the run at that Gamma (one seed per Gamma in E0162)
            key = next(k for k in pts if k[0] == last["gamma"])
            pts[key] = last["A_last100"]
    rep = load("E0202-results.json")  # repeat seeds at 1.85
    if rep:
        for sd in rep["seeds"]:
            last = max(sd["steps"], key=lambda st: st["step"])
            pts[(last["gamma"], sd["seed"])] = last["A_last100"]
    return sorted((g, a) for (g, _), a in pts.items())


QCOL = "#b8860b"

LOOP_CONT = {"E0145": ["E0228-results.json"], "E0163": ["E0230-results.json"], "E0147": ["E0231-results.json", "E0260-results.json", "E0270-results.json", "E0276-results.json"]}
CONT_NOTES = {"E0228-results.json": "way-down Gamma 2.0 point: last 100 of 1000 more cycles (E0228); the stripes melted",
              "E0230-results.json": "both Gamma 1.85 points: last 100 of 1000 more cycles on each branch (E0230); the gap held",
              "E0231-results.json": "way-up 1.8: last 100 of 1000 more cycles (E0231); filled triangles: seeds 2 and 3 at 1.8",
              "E0260-results.json": "open triangles: seed 1 run 1000 cycles at a new Gamma, apex down from the way-down 1.8 squares (1.775, 1.75, 1.725), apex up from the way-up 1.8 flat layer (1.825) (E0260); the 1.75 triangle is the last 100 of 2000 cycles (E0270)",
              "E0276-results.json": "filled triangles at 1.825: seeds 2 and 3 run 1000 cycles from their flat 1.8 layer (E0276)"}

NOTES = {}

PANELS = [
    dict(title="f* 0.44, no friction, N 60000, box 100 D, depth 5.42 D, seed 1",
         series=f044_series, note=""),
    dict(title="f* 0.38, no friction, same layer, seed 1", fstar=0.38, exp="E0145"),
    dict(title="f* 0.33, no friction, same layer, seed 1 (whole loop: E0146 and its last two steps, E0259)", fstar=0.33, exp="E0259"),
    dict(title="f* 0.30, no friction, same layer, seed 1", fstar=0.30, exp="E0163"),
    dict(title="f* 0.27, no friction, same layer, seed 1 (triangles: see note; quench runs: seeds 11 to 17)",
         fstar=0.27, exp="E0147", quench=True),
]


def svg(out):
    W, PH, PW = 760, 300, 640
    x0, gx0, gx1 = 80, 1.55, 2.65
    ymax = 1.9
    H = 70 + len(PANELS) * (PH + 60) + 40
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'font-family="Helvetica,Arial,sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         '<text x="20" y="24" font-size="16" font-weight="bold">Pattern amplitude against '
         'driving acceleration Gamma, slow loops of line L0017</text>',
         '<text x="20" y="44">Amplitude: noise-corrected band amplitude of the layer height '
         '(diameters D), last 100 cycles of each step. Solid, filled: way up. '
         'Dashed, open: way down.</text>',
         '<text x="20" y="60">A gap between the two at the same Gamma would be hysteresis. '
         'Drawn by tools/l0017_amplitude_plot.py from evidence/ files.</text>']
    for i, p in enumerate(PANELS):
        top = 80 + i * (PH + 60)
        if "series" in p:
            series, note, extra = p["series"](), p["note"], []
        else:
            series, note, extra = new_series(p["fstar"], p["exp"])
        qp = quench_points() if p.get("quench") else []
        ys = [a for _, _, u, d in series for _, a in u + d] + [a for _, a in qp] + [e[1] for e in extra]
        ym = max(0.7, min(ymax, (max(ys) if ys else 0.7) * 1.1))

        def X(g):
            return x0 + (g - gx0) / (gx1 - gx0) * PW

        def Y(a):
            return top + 20 + PH - 40 - a / ym * (PH - 40)

        s.append(f'<text x="{x0}" y="{top + 12}" font-weight="bold">{p["title"]}</text>')
        s.append(f'<rect x="{x0}" y="{top + 20}" width="{PW}" height="{PH - 40}" '
                 'fill="none" stroke="#333"/>')
        g = 1.6
        while g <= gx1 + 1e-9:
            s.append(f'<line x1="{X(g):.1f}" y1="{Y(0):.1f}" x2="{X(g):.1f}" y2="{Y(0) + 4:.1f}" stroke="#333"/>')
            s.append(f'<text x="{X(g):.1f}" y="{Y(0) + 16:.1f}" text-anchor="middle">{g:.1f}</text>')
            g += 0.1
        a = 0.0
        while a <= ym + 1e-9:
            s.append(f'<line x1="{x0 - 4}" y1="{Y(a):.1f}" x2="{x0}" y2="{Y(a):.1f}" stroke="#333"/>')
            s.append(f'<text x="{x0 - 7}" y="{Y(a) + 4:.1f}" text-anchor="end">{a:.1f}</text>')
            a += 0.2 if ym < 1.0 else 0.4
        s.append(f'<text x="{x0 + PW / 2}" y="{Y(0) + 32:.1f}" text-anchor="middle">Gamma (peak plate acceleration / g)</text>')
        s.append(f'<text x="{x0 - 45}" y="{top + PH / 2}" transform="rotate(-90 {x0 - 45} {top + PH / 2})" '
                 'text-anchor="middle">amplitude (D)</text>')
        for j, (lab, c, up, dn) in enumerate(series):
            for pts, dash, fill in ((sorted(up), "", c), (sorted(dn), ' stroke-dasharray="5,3"', "white")):
                if pts:
                    d = " ".join(f"{X(g):.1f},{Y(a):.1f}" for g, a in pts)
                    s.append(f'<polyline points="{d}" fill="none" stroke="{c}" stroke-width="1.6"{dash}/>')
                    for g, a in pts:
                        s.append(f'<circle cx="{X(g):.1f}" cy="{Y(a):.1f}" r="3" fill="{fill}" stroke="{c}"/>')
            ly = top + 34 + j * 15
            s.append(f'<line x1="{x0 + 10}" y1="{ly - 4}" x2="{x0 + 30}" y2="{ly - 4}" stroke="{c}" stroke-width="2"/>')
            s.append(f'<text x="{x0 + 36}" y="{ly}">{lab}</text>')
        for g, a, br, newg in extra:  # filled = other seeds; open = seed 1 at a new Gamma
            cx, cy = X(g), Y(a)
            if newg:
                fill = 'fill="white"'
                d = 1 if br == "down" else -1  # apex down on the way down, up on the way up
                pts = f"{cx:.1f},{cy + 5 * d:.1f} {cx + 5:.1f},{cy - 4 * d:.1f} {cx - 5:.1f},{cy - 4 * d:.1f}"
            else:
                fill = f'fill="{COL["settle"]}" fill-opacity="0.5"'
                pts = f"{cx:.1f},{cy - 5:.1f} {cx + 5:.1f},{cy + 4:.1f} {cx - 5:.1f},{cy + 4:.1f}"
            s.append(f'<polygon points="{pts}" {fill} stroke="#333" stroke-width="0.6"/>')
        if qp:
            for g, a in qp:
                cx, cy = X(g), Y(a)
                s.append(f'<polygon points="{cx:.1f},{cy - 5:.1f} {cx + 5:.1f},{cy:.1f} {cx:.1f},{cy + 5:.1f} {cx - 5:.1f},{cy:.1f}" '
                         f'fill="{QCOL}" stroke="#333" stroke-width="0.6"/>')
            ly = top + 34 + len(series) * 15
            s.append(f'<polygon points="{x0 + 20},{ly - 9} {x0 + 25},{ly - 4} {x0 + 20},{ly + 1} {x0 + 15},{ly - 4}" fill="{QCOL}"/>')
            s.append(f'<text x="{x0 + 36}" y="{ly}">quench: pattern from Gamma 2.2, dropped to this Gamma, '
                     'run 200 to 800 cycles after the drop (last 100 cycles)</text>')
            note = note and note + " (diamonds: quench runs)"
        if note and series and not qp:
            # a note beside data: bottom right, where the patterned branch is high
            s.append(f'<text x="{x0 + PW - 10}" y="{top + PH - 34}" text-anchor="end" fill="#666">{note}</text>')
        elif note:
            # one line per part of the note ("; " separated), wrapped to the panel width
            import textwrap
            lines = [w for part in note.split("; ") for w in textwrap.wrap(part, 110)]
            ny = (top + PH - 34 - 13 * (len(lines) - 1)) if qp else top + PH / 2
            spans = "".join(f'<tspan x="{x0 + PW / 2}" dy="{0 if i == 0 else 13}">{t}</tspan>'
                            for i, t in enumerate(lines))
            s.append(f'<text x="{x0 + PW / 2}" y="{ny}" text-anchor="middle" fill="#666" font-size="11">{spans}</text>')
    s.append("</svg>")
    Path(out).write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    svg(sys.argv[1])
