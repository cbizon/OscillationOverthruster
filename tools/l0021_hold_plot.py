"""Draw L0021's pinned plot of the two-start holds at Moon's onset.

usage: l0021_hold_plot.py OUT.svg

Reads only evidence/E0197-results.json and evidence/E0197-modes.json (written
by tools/l0021_e0197_hold.py and tools/l0021_e0197_modes.py). Three panels,
one per Gamma held (1.9, 2.0, 2.1). In each: pattern amplitude (settle_ramp's
noise-corrected band amplitude, modes 3 and up, all phases) per 50-cycle block
through the 3000-cycle hold, for six runs: three random starts (seeds; line
style) each begun from a flat layer settled at Gamma 1.5 (blue) and from a
full pattern settled at Gamma 2.8 (orange). The dot at cycle 0 is the start
state's amplitude (last 100 settling cycles). Each panel names the wave
pattern (number of waves across the 200 D box) the runs end in.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "evidence/E0197-results.json").read_text())
MODES = json.loads((ROOT / "evidence/E0197-modes.json").read_text())["runs"]

FLAT, PAT = "#2a78d6", "#eb6834"
INK, MUTED, GRID = "#222222", "#666666", "#e4e4e0"
W, H = 1000, 470
PW, PH = 270, 280
X0S = [70, 385, 700]
Y0 = 110
AMAX = 1.2
DASH = {"51": "", "52": "6,3", "53": "2,3"}


def px(x0, c):
    return x0 + c / 3000 * PW


def py(a):
    return Y0 + PH - min(a, AMAX) / AMAX * PH


def panel(x0, g):
    s = [f'<text x="{x0}" y="{Y0-30}" font-size="15" fill="{INK}" font-weight="600">Gamma {g}</text>']
    ends = sorted({MODES[f"{st}-{g}-{sd}"]["hold_last500"]["mode"]
                   for st in ("flat", "pattern") for sd in DASH})
    verdicts = [R["pairs"][g][sd]["cls"] for sd in sorted(DASH)]
    s.append(f'<text x="{x0}" y="{Y0-12}" font-size="12" fill="{MUTED}">ends in: '
             f'{" or ".join(str(e) for e in ends)} waves; pairs: {", ".join(verdicts)}</text>')
    for a in (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2):
        y = py(a)
        s.append(f'<line x1="{x0}" x2="{x0+PW}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        s.append(f'<text x="{x0-6}" y="{y+4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{a:.1f}</text>')
    for c in (0, 1000, 2000, 3000):
        s.append(f'<text x="{px(x0,c):.1f}" y="{Y0+PH+16}" font-size="11" fill="{MUTED}" text-anchor="middle">{c}</text>')
    s.append(f'<line x1="{x0}" x2="{x0+PW}" y1="{Y0+PH}" y2="{Y0+PH}" stroke="{MUTED}"/>')
    for st, col in (("flat", FLAT), ("pattern", PAT)):
        for sd, dash in DASH.items():
            r = R["runs"][f"{st}-{g}-{sd}"]
            pts = [(0, r["start_amp"])] + [((i + 1) * 50, a) for i, a in enumerate(r["hold_blocks"])]
            d = " ".join(f"{px(x0,c):.1f},{py(a):.1f}" for c, a in pts)
            s.append(f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="1.6" '
                     f'stroke-dasharray="{dash}" stroke-linejoin="round"/>')
            s.append(f'<circle cx="{px(x0,0):.1f}" cy="{py(r["start_amp"]):.1f}" r="4" fill="{col}" '
                     f'stroke="#fff" stroke-width="1.5"/>')
    return s


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<text x="20" y="28" font-size="17" fill="{INK}" font-weight="600">Moon\'s frictionless onset, '
         'held 3000 cycles from a flat and from a patterned start</text>',
         f'<text x="20" y="48" font-size="12" fill="{MUTED}">200 x 10 D box, periodic sides, f* 0.3, '
         'depth 4.02; this engine, three seeds. Data: two-start holds E0197 (Hatteras, Dec 1 2026), '
         'judged by tools/l0021_e0197_hold.py. Verdict: ' + R["verdict"] + '.</text>']
    for x0, g in zip(X0S, ("1.9", "2.0", "2.1")):
        s += panel(x0, g)
    s.append(f'<text x="{W/2}" y="{Y0+PH+38}" font-size="12" fill="{INK}" text-anchor="middle">'
             'cycles at the held Gamma (dot at 0: amplitude of the start state)</text>')
    s.append(f'<text transform="translate(22,{Y0+PH/2}) rotate(-90)" font-size="12" fill="{INK}" '
             'text-anchor="middle">pattern amplitude, 50-cycle blocks (flat layer about 0.03)</text>')
    ly = H - 30
    items = [(FLAT, "", "flat start (settled at Gamma 1.5)"), (PAT, "", "patterned start (settled at Gamma 2.8)"),
             (MUTED, DASH["51"], "seed 51"), (MUTED, DASH["52"], "seed 52"), (MUTED, DASH["53"], "seed 53")]
    x = 70
    for col, dash, lab in items:
        s.append(f'<line x1="{x}" x2="{x+26}" y1="{ly}" y2="{ly}" stroke="{col}" stroke-width="2" stroke-dasharray="{dash}"/>')
        s.append(f'<text x="{x+32}" y="{ly+4}" font-size="12" fill="{INK}">{lab}</text>')
        x += 40 + 7 * len(lab)
    s.append("</svg>")
    Path(sys.argv[1]).write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
