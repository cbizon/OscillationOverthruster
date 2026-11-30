"""Snapshot grid for the quench test (E0162): one row per step folder, five
height snapshots at the same drive phase (quarter 3), taken at the step's first
cycle, a quarter and half way through, and its last two cycles.  Grey is the
mean height, dark below, light above (40 grey levels per sphere diameter).

usage: l0017_quench_snapshots.py OUT_PNG OUT_JSON STEPDIR [STEPDIR ...]

STEPDIR holds fields.npz.  OUT_JSON lists, per row, the cycles shown and the
height standard deviation of each snapshot (in sphere diameters).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pattern_shape import png_write  # noqa: E402

out_png, out_json = sys.argv[1], sys.argv[2]
rows, info = [], []
for sd in map(Path, sys.argv[3:]):
    d = np.load(sd / "fields.npz")
    F = d["field"].astype(float)
    ft = d["field_time"]
    T = float(d["T"])
    ph = np.rint((ft % T) / T * 4).astype(int) % 4
    cyc = np.floor(ft / T + 1e-9).astype(int)
    idx = np.where(ph == 3)[0]
    n = len(idx)
    pick = [idx[0], idx[n // 4], idx[n // 2], idx[-2], idx[-1]]
    tiles = []
    for i in pick:
        a = F[i] - F[i].mean()
        tiles.append(np.clip(128 + a * 40, 0, 255))
        tiles.append(np.full((a.shape[0], 3), 255))
    rows.append(np.hstack(tiles))
    rows.append(np.full((3, rows[-1].shape[1]), 255))
    info.append({"step": str(sd), "cycles": [int(cyc[i]) for i in pick],
                 "height_std": [round(float(F[i].std()), 3) for i in pick]})
img = np.vstack(rows).astype(np.uint8)
img = np.kron(img, np.ones((3, 3), dtype=np.uint8))
png_write(out_png, img)
Path(out_json).write_text(json.dumps({"png": out_png, "rows": info}, indent=1) + "\n")
