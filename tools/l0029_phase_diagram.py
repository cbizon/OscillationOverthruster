"""Draw L0029's pinned plot: the grapenuts fast pass as hysteresis plots.

usage: l0029_phase_diagram.py OUT.svg --date YYYY-MM-DD [SURVEY_JSON]

SURVEY_JSON is the output of tools/l0013_phase_survey.py run on the
grapenuts loops (model "grapenuts"); without it every panel says the loop
has not run yet.  One panel per frequency f* (ten, 0.27 to 0.84).  In each
panel the band variance (the variance of the layer's height field carried by
wavelengths from the box size down to one eighth of it, last 25 cycles of a
step, in sphere diameters squared) is plotted against Gamma: the way up as a
solid line with filled dots, the way down as a dashed line with open dots.
The dotted horizontal line is the threshold above which a step is called
patterned (0.15 D^2, decision D0131).  The vertical axis is logarithmic
(band variance spans 0.02 to about 30 D^2).  A step whose strongest wave
spans the whole box (k_peak = 1: one wavelength across the box, a box-wide
undulation rather than a cellular pattern) gets a black ring around its dot.
Steps that did not complete (the one each loop was running when its job
ended, or a failed step) are drawn as red crosses at the bottom of the panel.
"""
import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

FSTARS = [0.27, 0.30, 0.33, 0.38, 0.44, 0.50, 0.57, 0.65, 0.74, 0.84]
PATTERNED = 0.15
UP, DOWN = "#2a6fb0", "#c8641e"

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("survey", nargs="?")
ap.add_argument("--date", required=True)
a = ap.parse_args()

loops = {}
if a.survey:
    for lp in json.loads(Path(a.survey).read_text())["loops"]:
        if lp["model"] == "grapenuts":
            loops[round(lp["f_star"], 2)] = lp["steps"]

ymax = max([r.get("band_variance") or 0 for st in loops.values() for r in st] + [1.0]) * 1.5
# lowest completed value / 2, so flat-layer steps (band variance ~0.005) stay on the plot
_vals = [r["band_variance"] for st in loops.values() for r in st
         if r.get("outcome") == "completed" and (r.get("band_variance") or 0) > 0]
ymin = min([0.01] + [v / 2 for v in _vals])
fig, axes = plt.subplots(2, 5, figsize=(17, 7.2), sharex=True, sharey=True)
for ax, f in zip(axes.ravel(), FSTARS):
    ax.set_title("f* = %.2f" % f, fontsize=11)
    ax.axhline(PATTERNED, color="0.6", lw=0.8, ls=":")
    ax.set_xlim(1.6, 7.1)
    ax.set_yscale("log")
    ax.set_ylim(ymin, ymax)
    ax.grid(alpha=0.25, lw=0.5)
    steps = loops.get(f)
    if not steps:
        ax.text(0.5, 0.5, "not run yet", transform=ax.transAxes, ha="center", va="center",
                color="0.45", fontsize=11)
        continue
    for direction, colour, ls, face in (("up", UP, "-", UP), ("down", DOWN, "--", "white")):
        pts = [(r["gamma"], r["band_variance"]) for r in steps
               if (r["direction"] == direction or (direction == "up" and r["direction"] == "start"))
               and r.get("outcome") == "completed" and r.get("band_variance") is not None]
        if pts:
            g, v = zip(*pts)
            ax.plot(g, v, ls=ls, color=colour, lw=1.0, marker="o", ms=3.5, mfc=face, mec=colour,
                    label="way up" if direction == "up" else "way down")
        box = [(r["gamma"], r["band_variance"]) for r in steps
               if (r["direction"] == direction or (direction == "up" and r["direction"] == "start"))
               and r.get("outcome") == "completed" and r.get("k_peak") == 1
               and r.get("band_variance") is not None]
        if box:
            g, v = zip(*box)
            ax.plot(g, v, "o", ms=7, mfc="none", mec="black", mew=0.8,
                    label="strongest wave spans the box (k = 1)")
    bad = [r["gamma"] for r in steps if r.get("outcome") not in ("completed", None)]
    if bad:
        ax.plot(bad, [ymin * 1.5] * len(bad), "x", color="#b00020", ms=6, label="step not completed (running at job end)")
    done = sum(1 for r in steps if r.get("outcome") == "completed")
    ax.text(0.98, 0.95, "%d of 213 steps" % done, transform=ax.transAxes, ha="right", va="top",
            fontsize=8, color="0.3")
for ax in axes[1]:
    ax.set_xlabel("Gamma (peak plate acceleration / g)")
for ax in axes[:, 0]:
    ax.set_ylabel("band variance (D$^2$, log scale)")
handles, labels = [], []
for ax in axes.ravel():
    for h, l in zip(*ax.get_legend_handles_labels()):
        if l not in labels:
            handles.append(h)
            labels.append(l)
if handles:
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False)
fig.suptitle("Fast pass with grapenuts (spring stiffness 1e10, 20 kicks per contact time): pattern strength "
             "against Gamma, way up and way down\n60,000 spheres, box 100 sphere diameters, depth 5.42, "
             "seed 1, steps of 0.05 in Gamma, 25 cycles a step, in the order 3.0 up to 7.0, down to 1.7, up to 3.0\n"
             "(the first climb starts from a fresh, unpatterned layer at Gamma 3.0). "
             "Dotted line: patterned threshold 0.15 D$^2$. Drawn %s from %s."
             % (a.date, Path(a.survey).name if a.survey else "no data (no loop has run yet)"),
             fontsize=10.5)
fig.tight_layout(rect=(0, 0.07, 1, 0.90))
fig.savefig(a.out)
