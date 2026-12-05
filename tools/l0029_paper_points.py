"""Pictures of the grapenuts runs at the 1998 paper's Figure 1 points (L0029, E0272).

usage: python tools/l0029_paper_points.py OUT.png DATE POINT [POINT ...]
       POINT = "label|Gamma|f*|paper's reading|path/to/fields.npz"

For each point: the layer's height field (40 x 40 bins over the 100 x 100
box, height of the layer's top surface minus its mean, as recorded by
tools/gn_field_recorder.py) in the last four completed cycles, all at the same
phase of the drive.  The phase is the stored one (0, 1/4, 1/2 or 3/4 of the
cycle) whose height-field variance, averaged over the last eight cycles, is
largest.  A pattern that repeats every two cycles shows as columns 1 and 3
alike and 2 opposite; every four cycles, as only columns 1 and 1+4 alike.

       python tools/l0029_paper_points.py --stats path/to/fields.npz
prints, as JSON, the picture's phase and the cycle-to-cycle correlations:
the Pearson correlation of the height field at that phase in cycle c with
the field at the same phase in cycle c+k, for k = 1, 2 and 4, averaged over
the eight start cycles c = n-11 ... n-4 (n the last completed cycle), so all
three lags use the same eight starts and stay inside the run.  A pattern
repeating every 2 cycles (f/2) gives about -1 at k=1 and +1 at k=2; every
4 cycles (f/4), negative at k=2 and positive at k=4.
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def pick(d):
    kept = list(d["kept_frames"])
    f = d["field"]
    per = len(kept)
    ncyc = (len(f) - 1) // per           # field 0 is cycle 0 frame 0; then per frames a cycle
    var = f.reshape(len(f), -1).var(axis=1)
    best, bestv = 0, -1.0
    for j in range(per):
        idx = [1 + (c - 1) * per + j for c in range(max(1, ncyc - 7), ncyc + 1)]
        idx = [i for i in idx if i < len(f)]
        v = float(np.mean(var[idx]))
        if v > bestv:
            best, bestv = j, v
    cols = [1 + (c - 1) * per + best for c in range(ncyc - 3, ncyc + 1)]
    return kept[best], ncyc, cols


def stats(path):
    import json
    d = np.load(path)
    kept = list(d["kept_frames"])
    per = len(kept)
    f = d["field"]
    frame, ncyc, _ = pick(d)
    j = kept.index(frame)
    at = lambda c: f[1 + (c - 1) * per + j].ravel()  # noqa: E731
    out = {"phase_of_32": int(frame), "cycles": int(ncyc),
           "start_cycles": [ncyc - 11, ncyc - 4]}
    for k in (1, 2, 4):
        out["corr_lag%d" % k] = round(float(np.mean(
            [np.corrcoef(at(c), at(c + k))[0, 1] for c in range(ncyc - 11, ncyc - 3)])), 3)
    out["field_variance_last8_mean"] = float(np.mean([at(c).var() for c in range(ncyc - 7, ncyc + 1)]))
    print(json.dumps(out))


def main():
    if sys.argv[1] == "--stats":
        for path in sys.argv[2:]:
            stats(path)
        return
    out, date, pts = sys.argv[1], sys.argv[2], [p.split("|") for p in sys.argv[3:]]
    fig, axes = plt.subplots(len(pts), 4, figsize=(9, 2.3 * len(pts) + 0.8), squeeze=False)
    for r, (lab, g, fs, paper, path) in enumerate(pts):
        d = np.load(path)
        frame, ncyc, cols = pick(d)
        fl = d["field"]
        lim = float(np.max(np.abs(fl[cols]))) or 1.0
        for c, i in enumerate(cols):
            ax = axes[r][c]
            ax.imshow(fl[i].T, origin="lower", cmap="RdBu_r", vmin=-lim, vmax=lim,
                      extent=[0, float(d["L"]), 0, float(d["L"])])
            ax.set_xticks([])
            ax.set_yticks([])
            ax.set_title("cycle %d" % (ncyc - 3 + c), fontsize=8)
            if c == 0:
                ax.set_ylabel("(%s) Gamma %s, f* %s\npaper: %s\nphase %d/32" % (lab, g, fs, paper, frame),
                              fontsize=8)
    fig.suptitle("Grapenuts at the Figure 1 points of Bizon et al. 1998: height of the layer's surface "
                 "(red high, blue low; 100 x 100 box)\n60,000 spheres, depth 5.42, stiffness 1e10, "
                 "20 kicks per contact time, seed 1, fresh start; drawn %s" % date, fontsize=9)
    fig.tight_layout()
    fig.savefig(out, dpi=90)


if __name__ == "__main__":
    main()
