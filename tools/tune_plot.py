"""L0020 pinned plot: grapenuts' energy error against kicks per contact time.

Left: one isolated spring collision (E0156, stiffness 1e8). Right: a 2D layer
(Gamma 5, f* 0.3, depth 5, N 500, L 100, seed 1, 30 cycles; E0157, E0159),
largest single-cycle residual in magnitude, one line per stiffness. Both in
the layer audit's unit: residual / booked throughput, springs' dissipation
counted. Dashed: the referee's 1e-8. Plain SVG, no plotting library.

    python3 tools/tune_plot.py OUT.svg
"""

import json
import math
import sys
from pathlib import Path

DATA = Path("~/Projects/experiments/sequel-data/runs").expanduser()
COLORS = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]   # fixed categorical order
INK, MUTED, GRID = "#1f1f1e", "#6b6a64", "#e4e3de"


def isolated():
    rows = json.loads((DATA / "E0156" / "results.json").read_text())["rows"]
    cases = [("pair", 1.0, 0.0, "pair, head-on, speed 1"),
             ("pair", 0.1, 0.0, "pair, head-on, speed 0.1"),
             ("pair", 1.0, 5.0, "pair, grazing"),
             ("plate", 2.0, 0.0, "sphere on plate, speed 2")]
    out = []
    for kind, vn, vt, label in cases:
        pts = sorted((r["steps_per_contact"], abs(r["residual_rel_throughput"]))
                     for r in rows if r["kind"] == kind and r["vn"] == vn
                     and r["vt"] == vt and r["stiffness"] == 1e8)
        out.append((label, pts))
    return out


def layer():
    series = {}
    for exp in ("E0157", "E0159"):
        for d in sorted((DATA / exp).glob("g5-f0.3-k*-n*")):
            if not (d / "audit.json").exists():
                continue
            s = json.loads((d / "summary.json").read_text())
            audit = json.loads((d / "audit.json").read_text())
            if s["cycles_completed"] < 10:
                continue
            k = s["contact"]["stiffness"]
            worst = max(abs(r["energy_residual_rel"]) for r in audit)
            series.setdefault(k, []).append((s["contact"]["steps_per_contact"], worst))
    return [(f"stiffness {k:.0e}".replace("e+", "e"), sorted(p)) for k, p in sorted(series.items())]


def panel(x0, y0, w, h, title, data, xr, yr):
    lx = lambda v: x0 + w * (math.log10(v) - xr[0]) / (xr[1] - xr[0])
    ly = lambda v: y0 + h - h * (math.log10(v) - yr[0]) / (yr[1] - yr[0])
    s = [f'<text x="{x0}" y="{y0 - 14}" font-size="14" fill="{INK}" font-weight="600">{title}</text>']
    for e in range(yr[0], yr[1] + 1):
        y = ly(10 ** e)
        s.append(f'<line x1="{x0}" x2="{x0 + w}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        s.append(f'<text x="{x0 - 6}" y="{y + 4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">1e{e}</text>')
    for n in (10, 20, 40, 80, 160, 320, 640, 1280, 2560):
        if xr[0] <= math.log10(n) <= xr[1]:
            x = lx(n)
            s.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y0 + h}" y2="{y0 + h + 4}" stroke="{MUTED}"/>')
            s.append(f'<text x="{x:.1f}" y="{y0 + h + 17}" font-size="11" fill="{MUTED}" text-anchor="middle">{n}</text>')
    y8 = ly(1e-8)
    s.append(f'<line x1="{x0}" x2="{x0 + w}" y1="{y8:.1f}" y2="{y8:.1f}" stroke="{INK}" stroke-dasharray="5 4"/>')
    s.append(f'<text x="{x0 + w - 4}" y="{y8 - 5:.1f}" font-size="11" fill="{INK}" text-anchor="end">referee tolerance 1e-8</text>')
    s.append(f'<text x="{x0 + w / 2}" y="{y0 + h + 36}" font-size="12" fill="{INK}" text-anchor="middle">kicks per contact time</text>')
    for i, (label, pts) in enumerate(data):
        c = COLORS[i]
        path = " ".join(f"{'M' if j == 0 else 'L'}{lx(n):.1f},{ly(max(v, 10 ** yr[0])):.1f}" for j, (n, v) in enumerate(pts))
        s.append(f'<path d="{path}" fill="none" stroke="{c}" stroke-width="2"/>')
        for n, v in pts:
            s.append(f'<circle cx="{lx(n):.1f}" cy="{ly(max(v, 10 ** yr[0])):.1f}" r="4" fill="{c}" stroke="white" stroke-width="2"><title>{label}, {n:g} kicks: {v:.2e}</title></circle>')
        ly_leg = y0 + 14 + 18 * i
        s.append(f'<line x1="{x0 + w + 16}" x2="{x0 + w + 34}" y1="{ly_leg}" y2="{ly_leg}" stroke="{c}" stroke-width="2"/>')
        s.append(f'<text x="{x0 + w + 40}" y="{ly_leg + 4}" font-size="11" fill="{INK}">{label}</text>')
    return s


def main():
    out = Path(sys.argv[1])
    W, H = 1100, 470
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         f'<text x="20" y="26" font-size="16" font-weight="700" fill="{INK}">Grapenuts energy error against the spring time step</text>',
         f'<text x="20" y="46" font-size="12" fill="{MUTED}">Residual = change of energy minus all booked work and dissipation (springs\' dissipation counted), as a fraction of the booked throughput.</text>',
         f'<text x="20" y="62" font-size="12" fill="{MUTED}">Data: isolated-collision scan (E0156) and layer pilots (E0157, E0159), run Nov 30, 2026 with grapenuts 486d8eb dynamics.</text>']
    s += panel(70, 100, 330, 290, "One isolated spring collision (stiffness 1e8)", isolated(), (1, 3.45), (-9, -1))
    s += panel(620, 100, 270, 290, "2D layer, Gamma 5, f* 0.3, depth 5: worst cycle of 30", layer(), (1.2, 3.45), (-9, -3))
    s.append(f'<text transform="translate(22,245) rotate(-90)" font-size="12" fill="{INK}" text-anchor="middle">|residual| / throughput</text>')
    s.append(f'<text x="20" y="{H - 12}" font-size="11" fill="{MUTED}">Isolated collisions always gain energy against the books; layer cycles can gain or lose (magnitude shown). Spring stiffness in units of m g / D.</text>')
    s.append("</svg>")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
