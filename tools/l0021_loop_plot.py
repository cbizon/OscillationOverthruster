"""Draw L0021's pinned plot: pattern amplitude against Gamma in Moon, Swift and
Swinney's frictionless onset loop, as run by this engine.

usage: l0021_loop_plot.py OUT.svg

Reads only the committed evidence files evidence/E0190-results.json and
evidence/E0191-results.json (written by tools/l0021_e0190_loop.py and
tools/l0021_e0191_loop.py).  Two rows: top, the loop run as Moon ran it (60
cycles a step); bottom, the same loop with every step run until settled.
Two panels a row, same Gamma axis: left, the registered amplitude
(noise-corrected band amplitude, modes 3 and up, all phases, last 20 cycles
of each step); right, the Moon-like amplitude (strongest single mode at the
strobe phase, last 20 cycles).  Colour is the
branch (blue: Gamma going down from 2.8; orange: coming back up); marker
shape is the random start (seed).  Grey bands mark where Moon et al. report
the pattern vanishing on the way down (1.7) and appearing on the way up
(1.95), read by eye from their Fig. 1.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROWS = [(json.loads((ROOT / "evidence/E0190-results.json").read_text()),
         "60 cycles at every step, as Moon et al. ran it (E0190)"),
        (json.loads((ROOT / "evidence/E0191-results.json").read_text()),
         "every step run until settled: 200 to 650 cycles (E0191)")]

DOWN, UP = "#2a78d6", "#eb6834"
INK, MUTED, GRID = "#222222", "#666666", "#e4e4e0"
W, H = 980, 860
PW, PH = 400, 300
X0S = [70, 550]
Y0S = [100, 490]
GMIN, GMAX = 1.45, 2.85
MARK = ["circle", "square", "triangle"]


def gx(x0, g):
    return x0 + (g - GMIN) / (GMAX - GMIN) * PW


def ay(a, amax, Y0):
    return Y0 + PH - a / amax * PH


def marker(shape, x, y, col):
    if shape == "circle":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    if shape == "square":
        return f'<rect x="{x-4:.1f}" y="{y-4:.1f}" width="8" height="8" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    return (f'<polygon points="{x:.1f},{y-5:.1f} {x-4.5:.1f},{y+4:.1f} {x+4.5:.1f},{y+4:.1f}" '
            f'fill="{col}" stroke="#fff" stroke-width="1.5"/>')


def panel(x0, Y0, EV, key, title, amax):
    s = []
    s.append(f'<text x="{x0}" y="{Y0-14}" font-size="14" fill="{INK}" font-weight="600">{title}</text>')
    for gm, lab in ((1.7, "Moon: gone (down)"), (1.95, "Moon: appears (up)")):
        x = gx(x0, gm)
        s.append(f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{Y0+PH}" stroke="#bbbbbb" stroke-width="6" opacity="0.5"/>')
        s.append(f'<text x="{x+5:.1f}" y="{Y0+12 if gm < 1.8 else Y0+26}" font-size="10" fill="{MUTED}">{lab}</text>')
    for i in range(0, int(amax / 0.25) + 1):
        a = i * 0.25
        y = ay(a, amax, Y0)
        s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+PW}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        s.append(f'<text x="{x0-8}" y="{y+4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{a:.2f}</text>')
    for k in range(15, 29):
        g = k / 10
        x = gx(x0, g)
        s.append(f'<line x1="{x:.1f}" y1="{Y0+PH}" x2="{x:.1f}" y2="{Y0+PH+4}" stroke="{MUTED}"/>')
        if k % 2 == 1:
            s.append(f'<text x="{x:.1f}" y="{Y0+PH+18}" font-size="11" fill="{MUTED}" text-anchor="middle">{g:.1f}</text>')
    s.append(f'<line x1="{x0}" y1="{Y0+PH}" x2="{x0+PW}" y2="{Y0+PH}" stroke="{MUTED}"/>')
    s.append(f'<text x="{x0+PW/2}" y="{Y0+PH+38}" font-size="12" fill="{INK}" text-anchor="middle">Gamma (peak plate acceleration / g)</text>')
    s.append(f'<text x="{x0-48}" y="{Y0+PH/2}" font-size="12" fill="{INK}" text-anchor="middle" '
             f'transform="rotate(-90 {x0-48} {Y0+PH/2})">amplitude (particle diameters)</text>')
    for si, (seed, v) in enumerate(sorted(EV["seeds"].items())):
        st = v["steps"]
        i_min = min(range(len(st)), key=lambda i: st[i]["gamma"])
        for part, col in ((st[:i_min + 1], DOWN), (st[i_min:], UP)):
            pts = " ".join(f'{gx(x0, p["gamma"]):.1f},{ay(p[key], amax, Y0):.1f}' for p in part)
            s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" opacity="0.8"/>')
        for part, col in ((st[:i_min + 1], DOWN), (st[i_min + 1:], UP)):
            for p in part:
                s.append(marker(MARK[si], gx(x0, p["gamma"]), ay(p[key], amax, Y0), col))
    return s


def main():
    out = Path(sys.argv[1])
    amax = 1.75
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
         f'<text x="20" y="24" font-size="16" fill="{INK}" font-weight="700">Moon et al. (2004) frictionless onset loop, '
         f'rerun in this engine, fast and settled</text>',
         f'<text x="20" y="44" font-size="11" fill="{MUTED}">8900 spheres, 200 x 10 diameters, periodic sides, no friction, '
         f'f* 0.3, depth 4.02; Gamma 2.8 down to 1.5 and back up in steps of 0.1. Each point: last 20 cycles of a step.</text>',
         f'<text x="20" y="60" font-size="11" fill="{MUTED}">Data: evidence/E0190-results.json (seeds 31-33, runs of Nov 30, 2026) and '
         f'evidence/E0191-results.json (seeds 41-43, runs of Nov 30 - Dec 1, 2026).</text>']
    for (ev, rowtitle), y0 in zip(ROWS, Y0S):
        s.append(f'<text x="20" y="{y0-36}" font-size="14" fill="{INK}" font-weight="700">{rowtitle}</text>')
        s += panel(X0S[0], y0, ev, "A", "Registered amplitude (all phases, modes 3 and up)", amax)
        s += panel(X0S[1], y0, ev, "moon20", "Moon-like amplitude (strongest mode, strobe phase)", amax)
    ly = H - 34
    s.append(f'<line x1="70" y1="{ly}" x2="96" y2="{ly}" stroke="{DOWN}" stroke-width="2"/>'
             f'<text x="102" y="{ly+4}" font-size="12" fill="{INK}">Gamma going down</text>')
    s.append(f'<line x1="230" y1="{ly}" x2="256" y2="{ly}" stroke="{UP}" stroke-width="2"/>'
             f'<text x="262" y="{ly+4}" font-size="12" fill="{INK}">Gamma coming back up</text>')
    x = 430
    for si in range(3):
        s.append(marker(MARK[si], x, ly, MUTED))
        s.append(f'<text x="{x+10}" y="{ly+4}" font-size="12" fill="{INK}">random start {si+1}</text>')
        x += 120
    s.append(f'<text x="70" y="{ly+22}" font-size="11" fill="{MUTED}">grey bands: Moon et al. Fig. 1 onsets, read by eye</text>')
    s.append("</svg>")
    out.write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
