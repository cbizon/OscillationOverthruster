"""Snapshot grid for the quench test (E0162): one row per step folder, five
height snapshots at the same drive phase (quarter 3), taken at the step's first
cycle, a quarter and half way through, and its last two cycles.  Grey is the
mean height, dark below, light above (40 grey levels per sphere diameter).

usage: l0017_quench_snapshots.py OUT_PNG OUT_JSON [LABEL=]STEPDIR [...]

STEPDIR holds fields.npz.  An optional LABEL (e.g. "seed 2, way up, Gamma 1.8")
names the row.  Besides OUT_PNG, a labelled copy is written next to it with
the extension .svg: the same picture with a title, each row's label and the
cycle of each snapshot under it.  OUT_JSON lists, per row, the cycles shown and the
height standard deviation of each snapshot (in sphere diameters).
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pattern_shape import png_write  # noqa: E402

out_png, out_json = sys.argv[1], sys.argv[2]
rows, info, labels = [], [], []
for arg in sys.argv[3:]:
    lab, _, sd = arg.rpartition("=") if "=" in arg else ("", "", arg)
    sd = Path(sd)
    labels.append(lab or sd.name)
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

# labelled SVG copy: the PNG embedded, a title, a label above each row
import base64  # noqa: E402
tile_w = (F.shape[2] + 3) * 3
row_h = (F.shape[1] + 3) * 3
lab_h, top = 34, 30
H = top + len(info) * (row_h + lab_h)
W = img.shape[1]
png_b64 = base64.b64encode(Path(out_png).read_bytes()).decode()
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="13">',
         '<rect width="100%" height="100%" fill="white"/>',
         f'<text x="4" y="18" font-size="15">Height snapshots at drive phase 3/4 (grey = mean height, light = higher; 40 grey levels per diameter). Source: {Path(out_json).name}</text>']
for r, (lab, row) in enumerate(zip(labels, info)):
    y0 = top + r * (row_h + lab_h)
    parts.append(f'<text x="4" y="{y0 + 14}" font-weight="bold">{lab}</text>')
    for c, cy in enumerate(row["cycles"]):
        parts.append(f'<text x="{c * tile_w + 4}" y="{y0 + 30}">cycle {cy} of the step</text>')
    parts.append(f'<svg x="0" y="{y0 + lab_h}" width="{W}" height="{row_h}" viewBox="0 {r * row_h} {W} {row_h}" preserveAspectRatio="none">'
                 f'<image width="{W}" height="{img.shape[0]}" href="data:image/png;base64,{png_b64}"/></svg>')
parts.append('</svg>')
Path(out_png).with_suffix(".svg").write_text("\n".join(parts) + "\n")
for lab, row in zip(labels, info):
    row["label"] = lab
Path(out_json).write_text(json.dumps({"png": out_png, "rows": info}, indent=1) + "\n")
