"""Draw the Wave-4-state (formerly Calm) and Wave-3-state (formerly Usual) movies and frame figures from recorded
sphere positions (positions.npz written by tools/l0024_record_positions.py).

usage:
  uv run --with matplotlib --with pillow python tools/l0024_movies.py \
      movie OUT.gif LABEL=positions.npz [LABEL=positions.npz ...] [--cycles N]
  ... frames OUT.png --cycle C LABEL=positions.npz ...
  ... profile OUT.png LABEL=positions.npz ...

Each panel is a side view of the 2D box: every sphere a disc of its true
diameter at (x, z), coloured by its sideways velocity v_x (blue left, red
right, white still; scale fixed for all panels, in units of sqrt(g D)), the
plate a grey band. Panels share a phase: frame i of every run is at the same
time in the drive cycle (all runs were continued from a cycle boundary with
32 frames per cycle).

`profile` draws, for each run, sideways kinetic energy per sphere against
height above the plate, averaged over all recorded frames, and the layer's
height profile h(x) (mean height of the spheres in 2 D wide columns) at a
few phases, to show where in the layer the two states differ.
"""
import os
import sys
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import EllipseCollection
from matplotlib.patches import Rectangle

FRAMES_PER_CYCLE = 32
VMAX = 1.5


def load(spec):
    label, path = spec.split("=", 1)
    d = np.load(path)
    return dict(label=label, r=d["r"], v=d["v"], plate=d["plate_z"],
                time=d["time"], diam=d["diam"])


def zrange(runs):
    lo = min(float(r["plate"].min()) for r in runs) - 0.8
    hi = max(float(np.percentile(r["r"][:, :, 2], 99.5)) for r in runs) + 2.0
    return lo, hi


def make_panel(ax, run, L, z0, z1):
    ax.set_xlim(0, L)
    ax.set_ylim(z0, z1)
    ax.set_aspect("equal")
    ax.set_yticks([])
    ax.tick_params(labelsize=7)
    plate = ax.add_patch(Rectangle((0, z0 - 5), L, run["plate"][0] - (z0 - 5),
                                   color="0.55", lw=0))
    d = run["diam"][0]
    coll = EllipseCollection(d, d, np.zeros_like(d), units="xy",
                             offsets=run["r"][0][:, [0, 2]], offset_transform=ax.transData,
                             cmap="RdBu_r", edgecolors="0.3", linewidths=0.15)
    coll.set_clim(-VMAX, VMAX)
    coll.set_array(run["v"][0][:, 0])
    ax.add_collection(coll)
    title = ax.set_title(run["label"], fontsize=8, loc="left")
    return dict(plate=plate, coll=coll, title=title)


def set_frame(panel, run, i, z0, L):
    panel["coll"].set_offsets(run["r"][i][:, [0, 2]])
    panel["coll"].set_array(run["v"][i][:, 0])
    panel["coll"].set_widths(run["diam"][i])
    panel["coll"].set_heights(run["diam"][i])
    p = run["plate"][i]
    panel["plate"].set_height(p - (z0 - 5))


def phase_text(run, i):
    T = (run["time"][1] - run["time"][0]) * FRAMES_PER_CYCLE
    c = run["time"][i] / T
    return f"cycle {int(np.floor(c + 1e-6))}, phase {abs(c - np.floor(c + 1e-6)):.3f}"


def movie(out, runs, cycles=None):
    from matplotlib.animation import FuncAnimation, PillowWriter
    L = 100.0
    z0, z1 = zrange(runs)
    n = min(len(r["r"]) for r in runs)
    if cycles:
        n = min(n, cycles * FRAMES_PER_CYCLE)
    h = (z1 - z0) / L * 10
    fig, axes = plt.subplots(len(runs), 1, figsize=(10, len(runs) * (h + 0.45) + 0.6),
                             squeeze=False)
    panels = [make_panel(ax, r, L, z0, z1) for ax, r in zip(axes[:, 0], runs)]
    sup = fig.suptitle("", fontsize=9)
    fig.text(0.99, 0.005, "colour: sideways velocity v_x, -1.5 (blue) to +1.5 (red) sqrt(gD); "
             "Gamma 3.5, f* 0.3, depth 10, 1000 spheres, width 100 D",
             ha="right", va="bottom", fontsize=6)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))

    def update(i):
        for p, r in zip(panels, runs):
            set_frame(p, r, i, z0, L)
        sup.set_text(phase_text(runs[0], i))
        return []

    anim = FuncAnimation(fig, update, frames=n, blit=False)
    anim.save(out, writer=PillowWriter(fps=12), dpi=72)
    plt.close(fig)


def frames(out, runs, cycle, nphase=8, step=None, dpi=60):
    """Rows: runs; columns: nphase frames spread over two drive cycles from `cycle`."""
    L = 100.0
    z0, z1 = zrange(runs)
    step = step or (2 * FRAMES_PER_CYCLE) // nphase
    T = (runs[0]["time"][1] - runs[0]["time"][0]) * FRAMES_PER_CYCLE
    i0 = int(np.argmin(np.abs(runs[0]["time"] / T - cycle)))
    idx = [i0 + k * step for k in range(nphase)]
    h = (z1 - z0) / L * 4.0
    fig, axes = plt.subplots(nphase, len(runs), figsize=(4.2 * len(runs), nphase * (h + 0.35) + 1.0),
                             squeeze=False)
    for c, r in enumerate(runs):
        for k, i in enumerate(idx):
            ax = axes[k, c]
            p = make_panel(ax, r, L, z0, z1)
            set_frame(p, r, i, z0, L)
            p["title"].set_text((r["label"] + "\n" if k == 0 else "") + phase_text(r, i))
            if k < nphase - 1:
                ax.set_xticks([])
    fig.suptitle("Wave-4 state (formerly Calm) against Wave-3 state (formerly Usual), Gamma 3.5, f* 0.3, depth 10 (1000 spheres, "
                 "width 100 sphere diameters): side views over two drive cycles.\n"
                 "Colour: sideways velocity, blue = left, red = right, scale -1.5 to +1.5 "
                 "sqrt(g D). Grey band: the plate. x in sphere diameters.", fontsize=9)
    footer = os.environ.get("L0024_FOOTER")
    if footer:
        fig.text(0.01, 0.003, footer, fontsize=8, ha="left", va="bottom", wrap=True)
    fig.tight_layout(rect=(0, 0.06 if footer else 0, 1, 0.94))
    fig.savefig(out, dpi=dpi)
    plt.close(fig)


def profile(out, runs):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    for r in runs:
        z = r["r"][:, :, 2] - r["plate"][:, None]
        vx2 = 0.5 * r["v"][:, :, 0] ** 2
        bins = np.arange(0, 40.5, 1.0)
        tot = np.histogram(z.ravel(), bins, weights=vx2.ravel())[0]
        cnt = np.histogram(z.ravel(), bins)[0]
        m = cnt > 50
        a1.plot(bins[:-1][m] + 0.5, tot[m] / cnt[m], label=r["label"])
        nb = 50
        ix = np.minimum((r["r"][:, :, 0] / 100 * nb).astype(int), nb - 1)
        hx = np.array([np.bincount(ix[f], z[f], nb) / np.maximum(np.bincount(ix[f], None, nb), 1)
                       for f in range(len(z))])
        hx -= hx.mean(axis=1, keepdims=True)
        a2.plot(np.arange(len(z)) / FRAMES_PER_CYCLE, hx.std(axis=1), label=r["label"], lw=0.8)
    a1.set_xlabel("height above plate (sphere diameters)")
    a1.set_ylabel("mean sideways kinetic energy per sphere (m g D)")
    a1.legend(fontsize=7)
    a2.set_xlabel("cycles since the continuation began")
    a2.set_ylabel("spread of the layer's surface height h(x)\n(standard deviation over 2 D columns, D)")
    fig.suptitle("Where the Wave-4 and Wave-3 states differ (Gamma 3.5, f* 0.3, depth 10), "
                 "from recorded sphere positions over 20 cycles", fontsize=9)
    fig.tight_layout()
    fig.savefig(out, dpi=80)
    plt.close(fig)


def main(argv):
    kind, out = argv[0], argv[1]
    rest = argv[2:]
    opts = {}
    for key in ("--cycles", "--cycle", "--dpi", "--nphase"):
        if key in rest:
            j = rest.index(key)
            opts[key] = int(rest[j + 1])
            del rest[j:j + 2]
    runs = [load(s) for s in rest]
    if kind == "movie":
        movie(out, runs, opts.get("--cycles"))
    elif kind == "frames":
        frames(out, runs, opts.get("--cycle", 0), dpi=opts.get("--dpi", 60),
               nphase=opts.get("--nphase", 8))
    elif kind == "profile":
        profile(out, runs)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
