"""L0017 pinned figure: what the pattern looks like at each frequency.

usage:
  l0017_pattern_figure.py tiles FSTAR FETCH_DIR TILE_DIR
  l0017_pattern_figure.py draw OUT.svg TILE_DIR [GMIN GMAX]

Sources (SOURCES below) are committed evidence files: for each f* the shape
survey of its slow settle-then-step loop (tools/l0017_shape_survey.py, last 25
cycles of each step), with continued steps substituted where a step was run
longer as its own experiment (the same substitutions as the pinned amplitude
plot), and for f* 0.44 the 25-cycle fast pass (E0144), which has stored height
maps while the settled f* 0.44 loop does not.

"tiles": with the artifacts of one f* fetched under FETCH_DIR
(program fetch A....:out/loop and so on), finds each step's fields.npz by its
step folder name, checks it against the SHA-256 the survey recorded, reduces it
to the height map that tools/pattern_shape.analyse picks (last 25 cycles, the
quarter-cycle phase with most height variation) and writes
TILE_DIR/f<FSTAR>.npz.  This keeps the fetched data needed only briefly.

"draw": one block per f*, two rows (way up, way down), one column per Gamma
from GMIN to GMAX (default 1.6 to 2.3), each map scaled to its own range
(light = high), the shape label under each map, a note on each block's source.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pattern_shape  # noqa: E402

EV = Path(__file__).resolve().parent.parent / "evidence"

# f*: survey file, key in it, artifacts holding its fields, substitutions
# (file, key-or-None, step, branch); a key of None reads "shape_last25".
SOURCES = {
    "0.27": dict(survey="E0147-shape.json", key="f027", artifacts=["A0897", "A0927"],
                 subs=[("E0231-shape.json", "a", 3, "up")],
                 note="settled loop (E0147), way-up 1.8 continued to 1300 cycles (E0231)"),
    "0.30": dict(survey="E0163-shape.json", key="f030", artifacts=["A0892", "A0910", "A0917"],
                 subs=[("E0230-shape.json", "up", 6, "up"), ("E0230-shape.json", "down", 20, "down")],
                 note="settled loop (E0163), both Gamma 1.85 steps continued 1000 cycles (E0230)"),
    "0.33": dict(survey="E0146-shape.json", key="f033", artifacts=["A0932"], subs=[],
                 note="settled loop (E0146); way down stops at 1.7 for now (finishing, E0259)"),
    "0.38": dict(survey="E0145-shape.json", key="f038", artifacts=["A0891", "A0898"],
                 subs=[("E0228-results.json", None, 19, "down")],
                 note="settled loop (E0145), way-down 2.0 continued 1000 cycles (E0228)"),
    "0.44": dict(survey="E0144-results.json", key="f0.44", artifacts=["A0057"], subs=[],
                 note="fast pass (E0144): 25 cycles a step, not settled"),
}


def rows_for(fstar):
    src = SOURCES[fstar]
    rows = [dict(r) for r in json.loads((EV / src["survey"]).read_text())[src["key"]]]
    for f, key, step, branch in src["subs"]:
        d = json.loads((EV / f).read_text())
        r = next(r for r in d[key] if r["step"] == step) if key else d["shape_last25"]
        r = dict(r, branch=branch)
        rows = [x for x in rows if not (x["branch"] == branch and abs(x["gamma"] - r["gamma"]) < 1e-9)] + [r]
    return rows


def find(fetch, fields, sha):
    """The fetched fields.npz with this step folder name and checksum."""
    name = Path(fields).parent.name
    for p in Path(fetch).rglob(f"{name}/fields.npz"):
        if hashlib.sha256(p.read_bytes()).hexdigest() == sha:
            return p
    raise SystemExit(f"not found under {fetch}: {fields} with sha256 {sha[:12]}")


def tiles(fstar, fetch, tile_dir, gmin=1.6 - 1e-9, gmax=2.3 + 1e-9):
    out = {}
    for r in rows_for(fstar):
        if not gmin <= r["gamma"] <= gmax:
            continue
        p = find(fetch, r["fields"], r["sha256"])
        _, h = pattern_shape.analyse(p, 25)
        k = f'{r["branch"]}_{r["gamma"]:.3f}'
        out[k] = h.astype(np.float32)
        out[k + "_shape"] = np.array(r["shape"] if r["band_variance"] >= 0.5 else "flat")
    Path(tile_dir).mkdir(parents=True, exist_ok=True)
    np.savez(Path(tile_dir) / f"f{fstar}.npz", **out)
    print(fstar, len(out) // 2, "maps")


def draw(out, tile_dir, gmin=1.6, gmax=2.3):
    blocks = [(f, np.load(Path(tile_dir) / f"f{f}.npz")) for f in sorted(SOURCES)
              if (Path(tile_dir) / f"f{f}.npz").exists()]
    keys = {k for _, t in blocks for k in t.files if not k.endswith("_shape")}
    gammas = sorted({float(k.split("_")[1]) for k in keys if gmin - 1e-9 <= float(k.split("_")[1]) <= gmax + 1e-9})
    px, gap = 2, 3
    tile = 40 * px
    rowh = tile + 14
    W_img = len(gammas) * (tile + gap)
    H_img = len(blocks) * (2 * rowh + 30)
    img = np.full((H_img, W_img), 255, np.uint8)
    texts = []
    y = 0
    for f, t in blocks:
        y += 30
        texts.append((4, y - 8, f"f* {f}: {SOURCES[f]['note']}", True))
        for br in ("up", "down"):
            texts.append((-6, y + tile / 2, "way up" if br == "up" else "way down", False))
            for c, g in enumerate(gammas):
                k = f"{br}_{g:.3f}"
                if k not in t.files:
                    continue
                h = t[k].astype(float)
                m = np.abs(h).max() or 1.0
                a = np.clip((h / m * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
                a = np.kron(a.T[::-1], np.ones((px, px), dtype=np.uint8))
                x0 = c * (tile + gap)
                img[y:y + tile, x0:x0 + tile] = a[:tile, :tile]
                texts.append((x0 + tile / 2, y + tile + 11, str(t[k + "_shape"]), None))
            y += rowh
    tmp = Path(out).with_suffix(".tmp.png")
    pattern_shape.png_write(tmp, img)
    b64 = base64.b64encode(tmp.read_bytes()).decode()
    tmp.unlink()
    L, T = 70, 100
    W = L + W_img + 10
    H = T + H_img + 20
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="11">',
         f'<rect width="{W}" height="{H}" fill="white"/>',
         '<text x="10" y="20" font-size="15" font-weight="bold">The pattern near onset without friction, by frequency f*, coming from below (way up) and from above (way down)</text>',
         '<text x="10" y="38">Layer height maps seen from above (light = high), box 100 D square, 60000 spheres, depth 5.42 D, seed 1; each map scaled to its own range, so a flat layer shows noise.</text>',
         '<text x="10" y="53">Each map: last 25 cycles of the step at the quarter-cycle phase with most height variation. Word under each map: shape label from tools/pattern_shape.py,</text>',
         '<text x="10" y="68">or "flat" when the band variance is below 0.5 D^2 (no pattern). Drawn by tools/l0017_pattern_figure.py from the evidence files named in each block.</text>']
    for c, g in enumerate(gammas):
        s.append(f'<text x="{L + c * (tile + gap) + tile / 2}" y="{T - 6}" text-anchor="middle">{g:g}</text>')
    s.append(f'<text x="{L + W_img / 2}" y="{T - 20}" text-anchor="middle" font-weight="bold">Gamma (peak plate acceleration / g)</text>')
    s.append(f'<image x="{L}" y="{T}" width="{W_img}" height="{H_img}" xlink:href="data:image/png;base64,{b64}"/>')
    for x, yy, txt, bold in texts:
        if bold is True:
            s.append(f'<text x="10" y="{T + yy}" font-weight="bold" font-size="12">{txt}</text>')
        elif bold is False:
            s.append(f'<text x="{L - 6}" y="{T + yy}" text-anchor="end">{txt}</text>')
        else:
            s.append(f'<text x="{L + x}" y="{T + yy}" text-anchor="middle" font-size="9">{txt}</text>')
    s.append('</svg>')
    Path(out).write_text("\n".join(s) + "\n")
    print(out, Path(out).stat().st_size)


if __name__ == "__main__":
    if sys.argv[1] == "tiles":
        tiles(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        draw(sys.argv[2], sys.argv[3], *map(float, sys.argv[4:6]))
