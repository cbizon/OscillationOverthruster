"""Which standing wave each run's layer forms: project the surface height h(x)
(mean height above the plate of the spheres in 2 D wide columns, minus its
mean) onto the wall-fitting cosines cos(n pi x / L), n = 1..12 (n = number of
half-wavelengths across the box, wavelength 2 L / n), at every recorded frame.
Reports, per run, the power share of each n over all frames and the dominant
n in each cycle at the frame of that cycle where the surface is roughest.

usage: l0024_wavelength.py OUT.json LABEL=positions.npz ...
"""
import json
import sys

import numpy as np

NB, NMAX, FPC, L = 50, 12, 32, 100.0


def modes(path):
    d = np.load(path)
    r, plate = d["r"], d["plate_z"]
    x, z = r[:, :, 0], r[:, :, 2] - plate[:, None]
    xc = (np.arange(NB) + 0.5) * L / NB
    basis = np.array([np.cos(n * np.pi * xc / L) for n in range(1, NMAX + 1)])
    ix = np.minimum((x / L * NB).astype(int), NB - 1)
    P = []
    for f in range(len(r)):
        cnt = np.bincount(ix[f], minlength=NB)
        h = np.bincount(ix[f], z[f], NB) / np.maximum(cnt, 1)
        h = np.where(cnt > 0, h, h[cnt > 0].mean())
        h -= h.mean()
        a = basis @ h * 2 / NB
        P.append(a ** 2 / 2)
    return np.array(P)


def main(argv):
    out = {"method": __doc__.split("\n\n")[0], "runs": {}}
    for spec in argv[1:]:
        label, path = spec.split("=", 1)
        P = modes(path)
        share = P.sum(0) / P.sum()
        per_cycle = []
        for c in range(len(P) // FPC):
            blk = P[c * FPC:(c + 1) * FPC]
            f = int(np.argmax(blk.sum(1)))
            per_cycle.append(int(np.argmax(blk[f])) + 1)
        out["runs"][label] = dict(
            power_share_by_n={str(n + 1): round(float(s), 4) for n, s in enumerate(share)},
            dominant_n=int(np.argmax(share)) + 1,
            dominant_wavelength_D=round(2 * L / (int(np.argmax(share)) + 1), 1),
            dominant_n_each_cycle=per_cycle, positions=path)
    json.dump(out, open(argv[0], "w"), indent=1)
    for k, v in out["runs"].items():
        top = sorted(v["power_share_by_n"].items(), key=lambda t: -t[1])[:3]
        print(k, "dominant n", v["dominant_n"], "top", top, "per cycle", v["dominant_n_each_cycle"])


if __name__ == "__main__":
    main(sys.argv[1:])
