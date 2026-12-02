"""Surface profile of a 2D layer from checkpoints: the 90th percentile of
sphere heights in 25 bins of 4 diameters across the box (L = 100), one frame
per checkpoint (drive phase 0, the cycle boundary). Descriptive only: one
frame cannot count standing-wave half-wavelengths reliably (L0024 used 32
frames per cycle). Writes the JSON given as the last argument.

    uv run python tools/ride_ckpt_profile.py OUT.json LABEL=ARTIFACT:PATH ...
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ride_e0225_collect import get  # noqa: E402


def main(out, specs):
    rows = {}
    for spec in specs:
        label, ap = spec.split("=", 1)
        art, path = ap.split(":", 1)
        f = get(art, path)
        d = np.load(f)
        S = d["S"][:-1]
        x, z = S[:, 0], S[:, 2]
        b = np.clip((x / 100 * 25).astype(int), 0, 24)
        top = [round(float(np.percentile(z[b == k], 90)), 2) for k in range(25)]
        peaks = [k * 4 + 2 for k in range(25) if top[k] > 20 and
                 top[k] >= max(top[max(k - 1, 0):k + 2])]
        rows[label] = dict(artifact=art, path=path, cycle=int(d["cycle"]),
                           sha256=hashlib.sha256(f.read_bytes()).hexdigest(),
                           z90_by_4_diameters=top, local_maxima_above_20_at_x=peaks)
        print(label, int(d["cycle"]), peaks)
    Path(out).write_text(json.dumps(dict(tool="tools/ride_ckpt_profile.py", note=__doc__.strip(),
                                         profiles=rows), indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
