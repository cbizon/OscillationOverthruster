"""Wave number of the layer's surface in the first two drive cycles after the
cycle-120 checkpoint (cycles 120 to 121 and 121 to 122), for each run.

Two surfaces, both over 50 columns 2 D wide across the walled box:
  mean-column  the mean height above the plate of the spheres in each column
               (the surface of tools/l0024_wavelength.py, E0220)
  top          the height above the plate below which 90 percent of each
               column's spheres sit (the top-of-layer surface the checker
               used in its review of E0220)
Empty columns take the mean of the others (as in E0220). Each surface, minus
its mean, is projected onto the wall-fitting cosines cos(n pi x / L),
n = 1..12 (n = number of half-wavelengths across the box).

Per run, cycle and surface: the dominant n at the frame of the cycle where that
surface is roughest (E0220's per-cycle rule), the power share of each n summed
over the cycle's 32 frames, and the dominant n at the first frame (1/32 cycle
after the checkpoint, the frame nearest cycle 120).

usage: l0024_wave_at_120.py OUT.json LABEL=positions.npz ...
"""
import json
import sys

import numpy as np

NB, NMAX, FPC, L = 50, 12, 32, 100.0
XC = (np.arange(NB) + 0.5) * L / NB
BASIS = np.array([np.cos(n * np.pi * XC / L) for n in range(1, NMAX + 1)])


def surfaces(x, z):
    ix = np.minimum((x / L * NB).astype(int), NB - 1)
    mean, top = np.zeros(NB), np.zeros(NB)
    filled = np.zeros(NB, bool)
    for b in range(NB):
        zb = z[ix == b]
        if len(zb):
            mean[b], top[b], filled[b] = zb.mean(), np.percentile(zb, 90), True
    for h in (mean, top):
        h[~filled] = h[filled].mean()
    return {"mean-column": mean, "top": top}, int((~filled).sum())


def powers(h):
    h = h - h.mean()
    a = BASIS @ h * 2 / NB
    return a ** 2 / 2


def main(argv):
    out = {"method": __doc__.split("\n\nusage")[0], "runs": {}}
    for spec in argv[1:]:
        label, path = spec.split("=", 1)
        d = dict(np.load(path))
        r, plate = d["r"], d["plate_z"]
        P = {"mean-column": [], "top": []}
        empty = []
        for f in range(len(r)):
            s, e = surfaces(r[f, :, 0], r[f, :, 2] - plate[f])
            empty.append(e)
            for k in P:
                P[k].append(powers(s[k]))
        res = {"frames": len(r), "times": [float(d["time"][0]), float(d["time"][-1])],
               "max_empty_columns": int(max(empty)), "cycles": []}
        for c in range(len(r) // FPC):
            row = {"cycle": f"{120 + c} to {121 + c}"}
            for k in P:
                blk = np.array(P[k][c * FPC:(c + 1) * FPC])
                f = int(np.argmax(blk.sum(1)))
                share = blk.sum(0) / blk.sum()
                row[k] = {
                    "dominant_n_roughest_frame": int(np.argmax(blk[f])) + 1,
                    "roughest_frame": f,
                    "share_of_that_n_at_roughest_frame": round(float(blk[f].max() / blk[f].sum()), 3),
                    "dominant_n_cycle_power": int(np.argmax(share)) + 1,
                    "power_share_by_n": {str(n + 1): round(float(v), 3) for n, v in enumerate(share)},
                    "dominant_n_first_frame": int(np.argmax(blk[0])) + 1,
                }
            res["cycles"].append(row)
        out["runs"][label] = res
        c0 = res["cycles"][0]
        print(label, *(f"{k}: rough {c0[k]['dominant_n_roughest_frame']} cyc {c0[k]['dominant_n_cycle_power']} "
                       f"first {c0[k]['dominant_n_first_frame']}" for k in P),
              "| next cycle", *(res["cycles"][1][k]["dominant_n_roughest_frame"] for k in P) if len(res["cycles"]) > 1 else "")
    json.dump(out, open(argv[0], "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
