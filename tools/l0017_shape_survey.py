"""Pattern shape of every step of a loop, with a picture strip per loop.

usage: l0017_shape_survey.py OUT_JSON PNG_DIR LOOP_LABEL=LOOPDIR[:CYCLES] ...

For each LOOPDIR (step-NNN-gG/fields.npz from tools/field_recorder.py), every
step is labelled by tools/pattern_shape.analyse over its last CYCLES cycles
(default 25).  Branch: "up" until the largest Gamma, "down" after.  Writes
OUT_JSON (per step: Gamma, branch, label, k_peak, wavelength, psi2/4/6,
perpendicular ratio, band variance, file size and SHA-256) and one PNG per
loop in PNG_DIR: two rows of height maps (top: way up, bottom: way down),
one column per Gamma in increasing order, each map scaled to its own range
(light = high), 4 pixels per bin.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pattern_shape import analyse, png_write  # noqa: E402


def main(argv):
    out, png_dir = Path(argv[0]), Path(argv[1])
    png_dir.mkdir(parents=True, exist_ok=True)
    res = {}
    for item in argv[2:]:
        label, rest = item.split("=", 1)
        loop, _, cyc = rest.partition(":")
        cyc = int(cyc or 25)
        dirs = sorted(Path(loop).glob("step-*-g*"), key=lambda d: int(d.name.split("-")[1]))
        dirs = [d for d in dirs if (d / "fields.npz").exists()]
        gs = [float(d.name.split("-g")[1]) for d in dirs]
        steps_all = [int(d.name.split("-")[1]) for d in dirs]
        rows = []
        pics = {}
        for d, g, k in zip(dirs, gs, steps_all):
            r, last = analyse(d / "fields.npz", cyc)
            fz = d / "fields.npz"
            # branch from the step number: the loop turns at its largest Gamma
            r.update(step=k, gamma=g, bytes=fz.stat().st_size,
                     sha256=hashlib.sha256(fz.read_bytes()).hexdigest())
            rows.append(r)
            pics[k] = last
        # the turn: the largest Gamma in the whole loop is reached at the
        # largest up step; steps after the gap in numbering are the way down
        ks = [r["step"] for r in rows]
        gap_at = next((i for i in range(1, len(ks)) if ks[i] - ks[i - 1] > 1), None)
        top = max(range(len(rows)), key=lambda i: rows[i]["gamma"]) if gap_at is None else gap_at - 1
        for i, r in enumerate(rows):
            r["branch"] = "up" if i <= top else "down"
        res[label] = rows
        up = sorted([r for r in rows if r["branch"] == "up"], key=lambda r: r["gamma"])
        dn = sorted([r for r in rows if r["branch"] == "down"], key=lambda r: r["gamma"])
        ncol = max(len(up), len(dn), 1)
        tile = 160
        gapp = 4
        M = np.full((2 * tile + gapp, ncol * (tile + gapp)), 255, np.uint8)
        for row, lst in enumerate((up, dn)):
            for c, r in enumerate(lst):
                h = pics[r["step"]]
                m = np.abs(h).max() or 1.0
                img = np.clip((h / m * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
                img = np.kron(img.T[::-1], np.ones((4, 4), dtype=np.uint8))
                y0, x0 = row * (tile + gapp), c * (tile + gapp)
                M[y0:y0 + tile, x0:x0 + tile] = img
        png_write(png_dir / f"{label}.png", M)
        print(label)
        for r in up + dn:
            print(f"  {r['branch']:4s} {r['gamma']:.2f} {r['shape']:8s} k {r['k_peak']} "
                  f"psi2/4/6 {r['psi2']:.2f} {r['psi4']:.2f} {r['psi6']:.2f} "
                  f"perp {r['ortho_ratio']:.2f} var {r['band_variance']:.3f}")
    out.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
