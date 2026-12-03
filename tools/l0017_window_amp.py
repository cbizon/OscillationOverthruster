"""Corrected band amplitude A of a step over cycles 100-200 and over the last 100 cycles.

usage: l0017_window_amp.py FIELDS_NPZ [...]   (32 frames a cycle, frame 0 dropped;
same formula as tools/settle_loop_gap.py)
"""
import sys, numpy as np, json
def amp(spec):
    band = spec[:, 2:]; P = band.mean(axis=0)
    return float(np.sqrt(max(P.sum() - len(P) * np.median(P), 0.0)))
out={}
for p in sys.argv[1:]:
    spec=np.load(p)["spec"].astype(float)[1:]
    out[p]=dict(frames=len(spec), A_100_200=round(amp(spec[100*32:200*32]),4), A_last100=round(amp(spec[-100*32:]),4))
print(json.dumps(out,indent=1))
