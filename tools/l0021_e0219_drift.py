"""Do the stripes of L0021's periodic-sides squares jump test (E0219) travel,
or stand with a fluctuating crossing mode?  Added after the registered
judgement (which labelled all three seeds "mixed" with corr_100 0.39-0.44).

usage: l0021_e0219_drift.py OUT.json SEED=FIELDS.npz[@ARTIFACT] [...]

For each seed, at the phase quarter of largest height variance (same choice
as tools/pattern_shape.analyse over the last 500 cycles) and on every second
cycle of the same parity as the last field (the pattern repeats every two
cycles), the height field (40 x 40 bins, mean removed) is Fourier
transformed and the coefficients of the two wavelength-50 D modes along the
box axes are followed:
  share_02, share_20   power of mode (0, +-2) and (+-2, 0) over the total
                       power of the field, averaged over blocks of cycles
  shift_D              position of the (0, 2) stripes along the second
                       axis, unwrapped (stripe period 50 D), relative to its
                       value at the first frame of the window
Reported over the whole run at Gamma 3.0 in 500-cycle blocks, and for the
last 500 cycles: net shift, largest |shift| and rms change of the position
between frames 100 cycles apart.
"""
import json
import sys
from pathlib import Path

import numpy as np


def main(argv):
    out = Path(argv[0])
    res = {"script": "tools/l0021_e0219_drift.py", "added_after_data": True, "seeds": {}}
    for arg in argv[1:]:
        seed, rest = arg.split("=", 1)
        src, _, art = rest.partition("@")
        d = np.load(src)
        T, L = float(d["T"]), float(d["L"])
        ft = d["field_time"]
        F = d["field"].astype(float)
        nb = F.shape[1]
        ph = np.rint((ft % T) / T * 4).astype(int) % 4
        cyc = np.floor(ft / T + 1e-9).astype(int)
        last = cyc >= cyc.max() - 499
        p_best = int(np.argmax([F[last & (ph == p)].var(axis=(1, 2)).mean() for p in range(4)]))
        sel = (ph == p_best) & (cyc % 2 == cyc.max() % 2)
        G = F[sel]
        c = cyc[sel]
        G = G - G.mean(axis=(1, 2), keepdims=True)
        A = np.fft.fft2(G, axes=(1, 2))
        tot = (np.abs(A) ** 2).sum(axis=(1, 2))
        s02 = (np.abs(A[:, 0, 2]) ** 2 + np.abs(A[:, 0, -2]) ** 2) / tot
        s20 = (np.abs(A[:, 2, 0]) ** 2 + np.abs(A[:, -2, 0]) ** 2) / tot
        phi = np.unwrap(np.angle(A[:, 0, 2]))
        pos = -phi / (2 * np.pi) * (L / 2)  # stripe period L/2 = 50 D
        blocks = []
        for b0 in range(0, int(c.max()), 500):
            m = (c > b0) & (c <= b0 + 500)
            if m.any():
                blocks.append({"cycles": [b0, b0 + 500], "share_02": round(float(s02[m].mean()), 3),
                               "share_20": round(float(s20[m].mean()), 3),
                               "shift_D": round(float(pos[m][-1] - pos[m][0]), 2)})
        m = c >= c.max() - 499
        pl, cl = pos[m] - pos[m][0], c[m]
        idx = {int(x): i for i, x in enumerate(cl)}
        d100 = [pl[idx[x + 100]] - pl[idx[x]] for x in idx if x + 100 in idx]
        res["seeds"][seed] = {
            "artifact": art or None, "phase_quarter": p_best, "frames": int(sel.sum()),
            "blocks_500": blocks,
            "last500": {"share_02": round(float(s02[m].mean()), 3), "share_20": round(float(s20[m].mean()), 3),
                        "net_shift_D": round(float(pl[-1]), 2), "max_abs_shift_D": round(float(np.abs(pl).max()), 2),
                        "rms_shift_100_cycles_D": round(float(np.sqrt(np.mean(np.square(d100)))), 2)},
        }
        print(seed, res["seeds"][seed]["last500"], [(b["cycles"][1], b["share_02"], b["share_20"], b["shift_D"]) for b in blocks])
    out.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
