"""Height-map pictures of the baseline fast pass (L0016, E0073), for judging by
eye against the 1998 paper and against the automatic pattern label (E0207).

Two figures:

  grid   : one picture per frequency (columns, f* 0.30 to 0.84) and per Gamma
           every 0.2 (rows), first the way down from Gamma 3.0, then the way
           up; each tile is labelled with the automatic shape label and band
           variance the phase diagram uses (evidence/E0170-steps.json).
  near   : the steps nearest to the paper's simulated points (a) Gamma 3.0,
           f* 0.27 squares, (b) Gamma 3.0, f* 0.44 stripes and (c)/(d) Gamma
           4.0, f* 0.38 hexagons (Bizon et al. PRL 80, 57 (1998), Fig. 1),
           each shown at two consecutive drive cycles at the same moment of
           the cycle, so a pattern that repeats every two cycles shows its
           two phases, as in the paper's (c) and (d).

Images: the stored per-step snapshots of the friction-baseline labelling
(E0187, artifact A0632, sequel-data/runs/E0187/period/fF-NN.npz, key
'step-KKK-gG__full'): layer height above the plate in 40 x 40 bins of 2.5 D,
mean removed, at the quarter of the drive cycle where the pattern varies
most, for the last four cycles of the step.  Bright is high, as in the
paper.  Grey scale per tile from -3 to +3 standard deviations of that tile,
so weak patterns are visible; the band variance in the label says how
strong the pattern is (patterned at 0.5 D^2 or more).

usage: uv run --no-project --with matplotlib --with numpy python \
         tools/l0016_pattern_grid.py SNAP_DIR STEPS_JSON OUTDIR
"""
import glob
import json
import os
import sys

import numpy as np

FREQS = ["0.30", "0.33", "0.38", "0.44", "0.50", "0.57", "0.65", "0.74", "0.84"]
PATTERNED = 0.5


def load_snaps(snapdir):
    snaps = {}
    for f in FREQS:
        for p in sorted(glob.glob(os.path.join(snapdir, f"f{f}-*.npz"))):
            d = np.load(p)
            for k in d.files:
                if k.endswith("__full"):
                    step = int(k.split("-")[1])
                    snaps[(f, step)] = d[k].astype(np.float32)
    return snaps


def load_steps(path):
    d = json.load(open(path))
    out = {}
    for lp in d["loops"]:
        f = "%.2f" % lp["settings"]["f_star"]
        out[f] = lp["steps"]
    return out


def find(steps, g, branch):
    for s in steps:
        if s.get("outcome") == "completed" and abs(s["gamma"] - g) < 1e-6 and \
                (s["branch"] == branch or (branch == "down" and s["branch"] == "start")):
            return s
    return None


def tile(ax, img, title, fs=6):
    sd = float(img.std()) or 1.0
    ax.imshow(img.T, origin="lower", cmap="gray", vmin=-3 * sd, vmax=3 * sd,
              interpolation="bicubic")
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, fontsize=fs, pad=2)


def save_grey(fig, out, dpi):
    """Save as an 8-bit greyscale PNG (the figure has no colour), to stay
    under the pinned-file size limit."""
    import io
    from PIL import Image
    buf = io.BytesIO()
    fig.savefig(buf, dpi=dpi, format="png")
    buf.seek(0)
    Image.open(buf).convert("L").save(out, optimize=True)


def lab(s):
    v = s.get("band_variance")
    sh = s.get("shape", "?")
    strong = v is not None and v >= PATTERNED
    return "%s%s %.2f" % (sh, "" if strong else " (weak)", v if v is not None else float("nan"))


def grid(snaps, steps, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rows = [("down", g) for g in (3.0, 2.8, 2.6, 2.4, 2.2)] + \
           [("up", round(2.4 + 0.2 * i, 1)) for i in range(10)]
    fig, axs = plt.subplots(len(rows), len(FREQS), figsize=(1.25 * len(FREQS) + 0.9, 1.32 * len(rows) + 1.0))
    for i, (br, g) in enumerate(rows):
        for j, f in enumerate(FREQS):
            ax = axs[i, j]
            s = find(steps[f], g, br)
            if s is None or (f, s["step"]) not in snaps:
                ax.axis("off")
                ax.text(0.5, 0.5, "no step", ha="center", va="center", fontsize=6, color="0.6",
                        transform=ax.transAxes)
            else:
                tile(ax, snaps[(f, s["step"])][-1], lab(s))
            if j == 0:
                ax.text(-0.12, 0.5, "%s\nGamma %.1f" % ("way down" if br == "down" else "way up", g),
                        transform=ax.transAxes, ha="right", va="center", fontsize=7)
            if i == 0:
                ax.text(0.5, 1.28, "f* %s" % f, transform=ax.transAxes, ha="center", fontsize=8,
                        weight="bold")
    fig.suptitle("Baseline fast pass (unmodified engine, friction on; N 60000, box 100 D, depth 5.42; seed 1; "
                 "25 cycles a step): layer height at the last cycle of each step\n"
                 "Bright = high; grey scale per tile (+-3 standard deviations). Label: automatic shape label and "
                 "band variance in D^2 ('weak' below 0.5).\nData: E0073 loops (Nov 2026), snapshots A0632; "
                 "labels evidence/E0170-steps.json. f* 0.27 has no completed step.", fontsize=7.5)
    fig.subplots_adjust(left=0.1, right=0.995, bottom=0.005, top=0.925, wspace=0.08, hspace=0.32)
    save_grey(fig, out, 72)


NEAR = [
    ("(a) paper: Gamma 3.00, f* 0.27, squares every 2 cycles. f* 0.27 has no baseline data; nearest f* 0.30",
     [("0.30", 3.0, "down"), ("0.30", 2.9, "up"), ("0.30", 3.0, "up"), ("0.30", 3.1, "up"), ("0.33", 3.0, "up")]),
    ("(b) paper: Gamma 3.00, f* 0.44, stripes every 2 cycles",
     [("0.44", 3.0, "down"), ("0.44", 2.9, "up"), ("0.44", 3.0, "up"), ("0.44", 3.1, "up"), ("0.38", 3.0, "up")]),
    ("(b) neighbours in f*: f* 0.50 at Gamma 3.0 and 3.1 on the way up, f* 0.44 higher up (3.4, 3.7)",
     [("0.50", 3.0, "down"), ("0.50", 3.0, "up"), ("0.50", 3.1, "up"), ("0.44", 3.4, "up"), ("0.44", 3.7, "up")]),
    ("(c)/(d) paper: Gamma 4.00, f* 0.38, hexagons every 2 cycles",
     [("0.38", 3.9, "up"), ("0.38", 4.0, "up"), ("0.38", 4.1, "up"), ("0.33", 4.0, "up"), ("0.44", 4.0, "up")]),
]


def near(snaps, steps, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ncol = 10
    fig, axs = plt.subplots(len(NEAR), ncol, figsize=(1.45 * ncol, 1.85 * len(NEAR) + 0.9))
    for i, (title, pts) in enumerate(NEAR):
        axs[i, 0].text(0.0, 1.42, title, transform=axs[i, 0].transAxes, fontsize=8.5, weight="bold")
        for j, (f, g, br) in enumerate(pts):
            s = find(steps[f], g, br)
            for c in range(2):
                ax = axs[i, 2 * j + c]
                if s is None or (f, s["step"]) not in snaps:
                    ax.axis("off")
                    if c == 0:
                        ax.text(0.5, 0.5, "f* %s G %.1f %s:\nno step" % (f, g, br), ha="center", va="center",
                                fontsize=6, transform=ax.transAxes)
                    continue
                im = snaps[(f, s["step"])]
                n = im.shape[0]
                ttl = ("f* %s, G %.1f, %s\n%s\ncycle n-1" % (f, g, br, lab(s)) if c == 0
                       else "\n\ncycle n")
                tile(ax, im[n - 2 + c], ttl, fs=6)
    fig.suptitle("Baseline fast pass near the paper's simulated points (Bizon et al. 1998, Fig. 1 (a) to (d)): "
                 "two consecutive cycles of each step, same moment of the cycle\n"
                 "Bright = high; grey scale per tile. G = Gamma; label = automatic shape label, band variance in "
                 "D^2. Unmodified engine, friction on, N 60000, box 100 D, depth 5.42, seed 1, 25 cycles a step.\n"
                 "Data: E0073 loops, snapshots A0632, labels evidence/E0170-steps.json. "
                 "No baseline data above Gamma 4.4: points (e) to (h) await the Gamma-6 loops.", fontsize=8)
    fig.subplots_adjust(left=0.01, right=0.995, bottom=0.01, top=0.86, wspace=0.06, hspace=0.75)
    save_grey(fig, out, 80)


if __name__ == "__main__":
    snapdir, stepsjson, outdir = sys.argv[1:4]
    snaps = load_snaps(snapdir)
    steps = load_steps(stepsjson)
    grid(snaps, steps, os.path.join(outdir, "pattern-grid.png"))
    near(snaps, steps, os.path.join(outdir, "near-paper-points.png"))
    print(len(snaps), "snapshots")
