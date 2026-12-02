"""Pictures of the labelled high-Gamma continuations (E0218), for a by-eye shape check.

usage: l0016_e0218_states.py PERIOD_DIR INTERIM.json OUT.png

PERIOD_DIR holds the period tool's outputs <artifact>.json and <artifact>.npz
(tools/l0014_period.py); INTERIM.json is an E0218 evidence file whose "rows"
give each artifact's f*, Gamma and source.  For every labelled state, one
row of four panels: the height above the plate (full field, 40 x 40 bins of
2.5 D, mean removed) at the quarter-cycle phase the period tool chose, in
each of the last four drive cycles.  In a pattern that repeats every four
cycles, panels two cycles apart are each other's negative (peaks where the
other has valleys).  Greyscale (saved as 8-bit grey to stay small), one shared colour range per row (+-3 standard
deviations of that row).
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def main():
    pdir, interim, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    rows = [r for r in json.load(open(interim))["rows"] if r.get("short_period")]
    rows.sort(key=lambda r: (r["f_star"], r["gamma"]))
    fig, axes = plt.subplots(len(rows), 4, figsize=(6.4, 1.65 * len(rows)))
    for i, r in enumerate(rows):
        a = r["artifact"]
        lab = json.load(open(pdir / f"{a}.json"))
        step = next(iter(lab))
        z = np.load(pdir / f"{a}.npz")
        F = z[f"{step}__full"].astype(float)
        F = F - F.mean(axis=(1, 2), keepdims=True)
        v = 3 * F.std()
        for j in range(4):
            ax = axes[i, j]
            ax.imshow(F[j].T, origin="lower", cmap="gray", vmin=-v, vmax=v,
                      extent=(0, 100, 0, 100))
            ax.set_xticks([]); ax.set_yticks([])
            if j == 0:
                cyc = "" if r.get("cycles_completed", 25) >= 25 else \
                    f"\nonly {r['cycles_completed']} cycles (clock stuck)"
                ax.set_ylabel(f"f* {r['f_star']}  Γ {r['gamma']}\n{r['source_short']}{cyc}",
                              fontsize=6.5)
            if i == 0:
                ax.set_title(f"cycle n{'' if j == 3 else f'-{3 - j}'}", fontsize=7)
        axes[i, 3].text(104, 50, f"{lab[step]['short_period']}\n{lab[step]['shape_short']}\n"
                        f"{100 / lab[step]['wavelength_short']:.0f} waves",
                        fontsize=6.5, va="center")
    fig.suptitle("Unmodified engine, each stored state continued at its own Gamma for 25 cycles\n"
                 "unless marked (E0218); "
                 "height above plate, box 100 D, same phase in the last four cycles;"
                 "\nright: period label, shape label, waves across box", fontsize=7)
    fig.subplots_adjust(left=0.17, right=0.86, top=0.94, bottom=0.01, wspace=0.05, hspace=0.12)
    import io
    from PIL import Image
    buf = io.BytesIO()
    fig.savefig(buf, dpi=100)
    Image.open(buf).convert("L").save(out, optimize=True)


if __name__ == "__main__":
    main()
