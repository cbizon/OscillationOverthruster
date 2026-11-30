"""Draw lines/L0014/pinned/representative-images.png: height maps of the layer
at representative steps of the friction-off fast pass, four consecutive drive
cycles each at the same moment of the cycle, so a pattern that repeats every
two cycles (f/2) shows as a flip from one column to the next and one that
repeats every four (f/4) as a flip every two columns.

Examples are chosen by fixed rules from evidence/E0186-results.json (listed in
EXAMPLES below: for each kind, the step that scores highest on the stated
measure), not by eye. Images come from the per-step snapshots in the E0186
data folder (artifact A0614; float16 height above the plate, mean removed,
40 x 40 bins of 2.5 D).

usage: uv run --no-project --with matplotlib --with numpy python \
         tools/l0014_images.py SNAP_DIR OUT.png
"""
import glob
import json
import sys

import numpy as np

PAT = 0.05


def pick(loops, cond, score):
    best = None
    for lp in loops:
        for r in lp["steps"]:
            if cond(lp["f_star"], r):
                sc = score(r)
                if best is None or sc > best[0]:
                    best = (sc, lp["f_star"], r)
    return best


EXAMPLES = [
    ("Squares, every 2 cycles (f/2), near onset",
     "squares with the largest f/2 share, Gamma below 3",
     lambda f, r: r["structure"] == "squares" and r["short_period"] == "f/2" and r["gamma"] < 3,
     lambda r: r["short_shares"][1]),
    ("Stripes, every 2 cycles (f/2), near onset",
     "stripes with the largest f/2 share, Gamma below 3.5",
     lambda f, r: r["structure"] == "stripes" and r["short_period"] == "f/2" and r["gamma"] < 3.5,
     lambda r: r["short_shares"][1]),
    ("'Mixed' near onset: an unclear region",
     "mixed at f* 0.27 or 0.30, Gamma 2.5 to 3.5, strongest pattern band",
     lambda f, r: f <= 0.30 and r["structure"] == "mixed" and 2.5 <= r["gamma"] <= 3.5,
     lambda r: r["short_var"]),
    ("Kink in a flat layer (flat f/2)",
     "kink with the weakest pattern band, box band at least 0.5 D^2",
     lambda f, r: r["structure"] == "kink" and r["box_var"] >= 0.5,
     lambda r: -r["short_var"] / r["box_var"]),
    ("Flat layer flying every 2 cycles (no kink)",
     "weak or flat, largest whole-layer f/2 motion",
     lambda f, r: r["structure"] in ("weak", "flat"),
     lambda r: r["zcm_f2_ratio"] or 0),
    ("Kink with a pattern on top",
     "kink at f* 0.74 with the strongest pattern band",
     lambda f, r: f == 0.74 and r["structure"] == "kink",
     lambda r: r["short_var"]),
    ("Pattern repeating every 4 cycles (f/4)",
     "pattern band f/4 with the largest f/4 share",
     lambda f, r: r["short_var"] >= PAT and r["short_period"] == "f/4",
     lambda r: r["short_shares"][2]),
    ("High Gamma, low frequency: unsteady",
     "f* 0.27, Gamma at least 6, strongest pattern band",
     lambda f, r: f == 0.27 and r["gamma"] >= 6,
     lambda r: r["short_var"]),
]


def main(snapdir, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = json.load(open("evidence/E0186-results.json"))
    snaps = {}
    for p in glob.glob(f"{snapdir}/f*-*.npz"):
        fs = p.split("/")[-1].split("-")[0][1:]
        z = np.load(p)
        for k in z.files:
            if k.endswith("__full"):
                snaps[(fs, k[:-6])] = z[k].astype(float)
            elif k.endswith("__short"):
                snaps[(fs, k[:-7], "short")] = z[k].astype(float)
    rows = []
    for title, rule, cond, score in EXAMPLES:
        b = pick(d["loops"], cond, score)
        if b is None:
            rows.append((title, rule, None, None, None))
            continue
        _, f, r = b
        key = r["step_dir"].split("/")[-1]
        S = snaps[(f"{f:.2f}", key, "short")].reshape(4, -1)
        r = dict(r, corr=[float(np.corrcoef(S[0], S[j])[0, 1]) for j in (1, 2, 3)])
        rows.append((title, rule, f, r, snaps[(f"{f:.2f}", key)]))
    n = len(rows)
    fig, ax = plt.subplots(n, 5, figsize=(11, 2.25 * n + 1.3),
                           gridspec_kw={"width_ratios": [1, 1, 1, 1, 1.55]})
    fig.suptitle("Representative height maps, friction off (fast pass, one seed)", x=0.02, ha="left",
                 fontsize=14, fontweight="bold")
    fig.text(0.02, 1 - 0.62 / (2.25 * n + 1.3),
             "Height of the layer above the plate (mean removed) seen from above, 100 x 100 sphere diameters (D), at the\n"
             "same moment of four consecutive drive cycles. Light = high, dark = low; one grey scale per row (range at right).\n"
             "Correlation -1 = peaks and valleys swapped (for squares this looks like the same lattice shifted), +1 = the same.\n"
             "Examples picked by a fixed rule (right). Data: evidence/E0186-results.json, artifact A0614; simulated by\n"
             "2026-11-19, drawn 2026-11-30 by tools/l0014_images.py.",
             fontsize=8.5, color="#52514e", va="top")
    for i, (title, rule, f, r, G) in enumerate(rows):
        for j in range(4):
            a = ax[i, j]
            a.set_xticks([]); a.set_yticks([])
            if G is None:
                continue
            m = np.abs(G).max()
            a.imshow(G[j].T, origin="lower", cmap="gray", vmin=-m, vmax=m, extent=(0, 100, 0, 100),
                     interpolation="nearest")
            if i == 0:
                a.set_title(f"cycle n{'' if j == 0 else ' + ' + str(j)}", fontsize=10)
        t = ax[i, 4]
        t.axis("off")
        if G is None:
            t.text(0, 0.9, title, fontsize=10, fontweight="bold", va="top")
            t.text(0, 0.6, "none found by the rule:\n" + rule, fontsize=8.5, va="top")
            continue
        m = np.abs(G).max()
        lines = [f"f* {f:.2f}, Gamma {r['gamma']}, way {r['branch']}",
                 f"pattern band: {r['short_period']}, {r['short_var']:.2f} D^2",
                 f"box band: {r['box_period']}, {r['box_var']:.2f} D^2",
                 f"whole layer every-2 / every-cycle motion: {r['zcm_f2_ratio']:.2f}",
                 "pattern-band correlation with cycle n: " + ", ".join(f"{c:+.2f}" for c in r["corr"]),
                 f"grey scale: -{m:.1f} to +{m:.1f} D",
                 "rule: " + rule]
        t.text(0, 0.98, title, fontsize=10, fontweight="bold", va="top", wrap=True)
        t.text(0, 0.78, "\n".join(lines), fontsize=8.3, va="top", color="#0b0b0b", wrap=True)
    fig.tight_layout(rect=(0, 0, 1, 1 - 1.55 / (2.25 * n + 1.3)))
    fig.savefig(out, dpi=72)
    print(out)
    for title, rule, f, r, G in rows:
        print(title, "|", f, r and r["gamma"], r and r["branch"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
