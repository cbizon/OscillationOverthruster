"""Checks for a loop step continued as a new fixed-length step (E0228, E0230, E0231).

usage: l0017_continuation.py OUT_JSON LOOPDIR PREV_STEP NEW_STEP REF_EVIDENCE

LOOPDIR      fetched loop folder (ramp.jsonl, step-NNN-gG/fields.npz ...)
PREV_STEP    index of the step that was continued; NEW_STEP the continuation
REF_EVIDENCE evidence JSON whose "files" list (path, sha256) records the
             original loop's step files; every copied step 0..PREV_STEP is
             compared with it. "-" for a fresh run with no copied steps
             (E0231 seeds 2, 3): no checksum comparison, continuity is then
             step PREV_STEP's last field against NEW_STEP's first.

Reports:
  continuity      max |difference| between the last stored height field of
                  PREV_STEP and the first of NEW_STEP (0 = exact continuation)
  copied_checksums  per copied file: sha256 here, sha256 recorded, match
  windows         corrected band amplitude (formula of tools/settle_loop_gap.py,
                  32 spectrum frames a cycle, frame 0 dropped) over the last
                  100 cycles and over cycles 600-800 and 800-1000 of NEW_STEP
  blocks25        the same over consecutive 25-cycle blocks
  slope_last400   least-squares slope of the 25-cycle blocks over the last
                  400 cycles, in D per 100 cycles
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


def amp(spec):
    band = spec[:, 2:]
    P = band.mean(axis=0)
    return float(np.sqrt(max(P.sum() - len(P) * np.median(P), 0.0)))


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


out, loop, prev, new, ref = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
step = {int(p.name[5:8]): p for p in loop.glob("step-*") if p.is_dir()}
recorded = {} if ref == "-" else {f["path"]: f["sha256"] for f in json.loads(Path(ref).read_text())["files"]}

checks = []
for k in ([] if ref == "-" else range(prev + 1)):
    for name in ("fields.npz", "quantities.npz"):
        rel = f"{step[k].name}/{name}"
        here = sha(step[k] / name)
        checks.append(dict(path=rel, sha256=here, recorded=recorded.get(rel), match=here == recorded.get(rel)))

fp = np.load(step[prev] / "fields.npz")
fn = np.load(step[new] / "fields.npz")
cont = float(np.abs(fp["field"][-1].astype(float) - fn["field"][0].astype(float)).max())

spec = fn["spec"].astype(float)[1:]
cyc = len(spec) // 32
w = lambda a, b: round(amp(spec[a * 32:b * 32]), 4)
blocks = [w(i, i + 25) for i in range(0, cyc - cyc % 25, 25)]
x = np.arange(len(blocks))[-16:] * 25.0
slope = float(np.polyfit(x, blocks[-16:], 1)[0] * 100) if len(blocks) >= 16 else None

res = dict(
    loop=str(loop), prev_step=prev, new_step=new, new_step_cycles=cyc,
    continuity=dict(max_abs_height_difference=cont, prev_field_time=float(fp["field_time"][-1]),
                    new_field_time=float(fn["field_time"][0])),
    copied_checksums=dict(all_match=all(c["match"] for c in checks) if checks else None, files=checks),
    windows=dict(A_last100=w(cyc - 100, cyc), A_600_800=w(600, 800) if cyc >= 800 else None,
                 A_800_1000=w(800, 1000) if cyc >= 1000 else None),
    blocks25=blocks,
    slope_last400_D_per_100_cycles=None if slope is None else round(slope, 4),
    new_step_files=[dict(path=f"{step[new].name}/{n}", bytes=(step[new] / n).stat().st_size, sha256=sha(step[new] / n))
                    for n in ("fields.npz", "quantities.npz")],
)
Path(out).write_text(json.dumps(res, indent=1))
print(json.dumps({k: v for k, v in res.items() if k not in ("copied_checksums", "new_step_files")}, indent=1))
print("copied checksums all match:", res["copied_checksums"]["all_match"], len(checks), "files")
