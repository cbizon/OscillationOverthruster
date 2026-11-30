"""L0017 pinned figure: what the pattern looks like at each frequency.

usage: l0017_pattern_figure.py SURVEY_JSON FETCHED_A0057_DIR OUT.svg [GMIN GMAX]

SURVEY_JSON is the output of tools/l0017_shape_survey.py (evidence/E0144-
results.json); the height maps are re-read from the fetched fields.npz files
it lists (verified against the SHA-256 recorded there).  For each f*, two
rows of height maps (way up, way down), one column per Gamma from GMIN to
GMAX (default 1.7 to 2.4), light = high, each map scaled to its own range,
with the registered shape label under each map.  The maps are embedded as
one PNG in the SVG.
"""
import base64
import hashlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pattern_shape  # noqa: E402

survey = json.loads(Path(sys.argv[1]).read_text())
root = Path(sys.argv[2])
out = Path(sys.argv[3])
gmin = float(sys.argv[4]) if len(sys.argv) > 4 else 1.7
gmax = float(sys.argv[5]) if len(sys.argv) > 5 else 2.4
labels = sorted(survey)
gammas = sorted({r["gamma"] for rows in survey.values() for r in rows
                 if gmin - 1e-9 <= r["gamma"] <= gmax + 1e-9})
px = 2
tile = 40 * px
gap = 3
rowh = tile + 14
nrow = 2 * len(labels)
W_img = len(gammas) * (tile + gap)
H_img = nrow * rowh + len(labels) * 16
img = np.full((H_img, W_img), 255, np.uint8)
texts = []
y = 0
for lab in labels:
    y += 16
    texts.append((4, y - 4, f"f* {lab[1:]}", True))
    for br in ("up", "down"):
        texts.append((-6, y + tile / 2, "way up" if br == "up" else "way down", False))
        for c, g in enumerate(gammas):
            r = next((r for r in survey[lab] if r["branch"] == br and abs(r["gamma"] - g) < 1e-9), None)
            if r is None:
                continue
            p = Path(r["fields"])
            if not p.exists():
                p = root / Path(r["fields"]).relative_to(Path(r["fields"]).parents[2])
            assert hashlib.sha256(p.read_bytes()).hexdigest() == r["sha256"], p
            _, h = pattern_shape.analyse(p, 25)
            m = np.abs(h).max() or 1.0
            t = np.clip((h / m * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
            t = np.kron(t.T[::-1], np.ones((px, px), dtype=np.uint8))
            x0 = c * (tile + gap)
            img[y:y + tile, x0:x0 + tile] = t
            texts.append((x0 + tile / 2, y + tile + 11, r["shape"], None))
        y += rowh
tmp = out.with_suffix(".tmp.png")
pattern_shape.png_write(tmp, img)
b64 = base64.b64encode(tmp.read_bytes()).decode()
tmp.unlink()
L = 90
T = 92
W = L + W_img + 10
H = T + H_img + 40
s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="11">',
     f'<rect width="{W}" height="{H}" fill="white"/>',
     '<text x="10" y="20" font-size="15" font-weight="bold">The pattern that forms near onset, no friction, by frequency f*</text>',
     '<text x="10" y="38">Layer height maps (light = high), seen from above, box 100 D square, 60000 spheres, depth 5.42 D, seed 1.</text>',
     '<text x="10" y="53">From the fast pass of Nov 16 (25 cycles a step, not settled); the snapshot of the last cycle at the quarter-cycle phase with most height variation.</text>',
     '<text x="10" y="68">Word under each map: shape label from tools/pattern_shape.py (squares, stripes, hexagons, mixed). Data: evidence/E0144-results.json.</text>']
for c, g in enumerate(gammas):
    s.append(f'<text x="{L + c * (tile + gap) + tile / 2}" y="{T - 6}" text-anchor="middle">{g:.2f}</text>')
s.append(f'<text x="{L + W_img / 2}" y="{T - 20}" text-anchor="middle" font-weight="bold">Gamma (peak plate acceleration / g)</text>')
s.append(f'<image x="{L}" y="{T}" width="{W_img}" height="{H_img}" xlink:href="data:image/png;base64,{b64}"/>')
for x, yy, t, bold in texts:
    if bold is True:
        s.append(f'<text x="10" y="{T + yy}" font-weight="bold" font-size="13">{t}</text>')
    elif bold is False:
        s.append(f'<text x="{L - 6}" y="{T + yy}" text-anchor="end">{t}</text>')
    else:
        s.append(f'<text x="{L + x}" y="{T + yy}" text-anchor="middle" font-size="9">{t}</text>')
s.append('</svg>')
out.write_text("\n".join(s) + "\n")
print(out, out.stat().st_size)
