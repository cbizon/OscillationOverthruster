"""Pattern amplitude over the last 100 cycles of every step of a fixed-rate loop.

usage: l0017_last100.py LOOPDIR CYCLES_PER_STEP OUT_JSON

LOOPDIR holds step-NNN-gG/fields.npz (written by tools/field_recorder.py, 32
frames per cycle, frame 0 the start).  For each step: A over the whole step
and A over its last 100 cycles, with the same noise-corrected band amplitude
as tools/settle_ramp.py and tools/settle_loop_gap.py (band from the third
ring up, the median power per ring subtracted).  The branch is "up" until the
largest Gamma, "down" after.  Gap = down minus up at the same Gamma.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

BAND_LO = 3
FPC = 32


def amp(spec):
    band = spec[:, BAND_LO - 1:]
    P = band.mean(axis=0)
    return float(np.sqrt(max(P.sum() - len(P) * np.median(P), 0.0)))


loop, n, out = Path(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
dirs = sorted(loop.glob("step-*-g*"), key=lambda d: int(d.name.split("-")[1]))
rows, files = [], []
gmax_seen = False
gs = [float(d.name.split("-g")[1]) for d in dirs]
top = int(np.argmax(gs))
for i, d in enumerate(dirs):
    fz = d / "fields.npz"
    spec = np.load(fz)["spec"].astype(float)[1:1 + n * FPC]
    assert len(spec) == n * FPC, (d, len(spec))
    files.append(dict(path=str(fz), bytes=fz.stat().st_size,
                      sha256=hashlib.sha256(fz.read_bytes()).hexdigest()))
    rows.append(dict(step=i, gamma=gs[i], branch="up" if i <= top else "down",
                     A_step=round(amp(spec), 4), A_last100=round(amp(spec[-100 * FPC:]), 4)))
table = []
for g in sorted({r["gamma"] for r in rows}):
    u = [r for r in rows if r["gamma"] == g and r["branch"] == "up"]
    w = [r for r in rows if r["gamma"] == g and r["branch"] == "down"]
    if u and w:
        table.append(dict(gamma=g, up_last100=u[0]["A_last100"], down_last100=w[0]["A_last100"],
                          gap_last100=round(w[0]["A_last100"] - u[0]["A_last100"], 4),
                          up_step=u[0]["A_step"], down_step=w[0]["A_step"],
                          gap_step=round(w[0]["A_step"] - u[0]["A_step"], 4)))
out.write_text(json.dumps(dict(loopdir=str(loop), cycles_per_step=n, steps=rows,
                               table=table, files=files), indent=1) + "\n")
for t in table:
    print(t)
