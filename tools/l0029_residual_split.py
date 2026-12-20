"""Split each step's audit miss into the springs' share and what is left (L0029 loops, E0294).

The referee's energy residual leaves out the springs' own booked dissipation
(term "Energy residual with springs counted"), so its miss grows with the share
of the cycle's throughput the springs dissipate.  For every finished or running
step of every loop in the mirror (newest job per f*, as tools/l0029_mirror_report.py),
this writes: Gamma, direction, cycles, worst |referee residual|, worst |residual
with springs counted|, largest spring-dissipation share of throughput, energy gains.

usage: python3 tools/l0029_residual_split.py OUT.json [MIRROR_DIR]
"""
import glob
import json
import os
import re
import sys

out = sys.argv[1]
mirror = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser(
    "~/Projects/experiments/sequel-data/mirror")
FLOWS = ("plate_work", "plate_dissipation", "pair_dissipation", "wall_dissipation",
         "soft_dissipation", "nudge_energy")

latest = {}
for exp in ("E0274", "E0294"):
    for d in sorted(glob.glob(os.path.join(mirror, exp, "hatteras-*"))):
        loop = os.path.join(d, "out", "loop")
        steps = sorted(s for s in glob.glob(os.path.join(loop, "step-*")) if os.path.isdir(s))
        if not steps:
            continue
        summ = json.load(open(os.path.join(steps[0], "summary.json")))
        f = summ.get("f_star") or summ.get("fstar")
        if f is None:
            continue
        job = int(d.rsplit("-", 1)[1])
        if f not in latest or job > latest[f][0]:
            latest[f] = (job, loop, exp + "/" + os.path.basename(d))

rows = []
for f, (job, loop, name) in sorted(latest.items(), reverse=True):
    prev = None
    steps = []
    for s in sorted(x for x in glob.glob(os.path.join(loop, "step-*")) if os.path.isdir(x)):
        m = re.match(r"step-(\d+)-g([\d.]+)$", os.path.basename(s))
        g = float(m.group(2))
        direction = "up" if prev is None or g > prev else "down"
        # the turn at 7.0 and at 1.7: direction follows the order the steps run in
        prev = g
        p = os.path.join(s, "audit.json")
        if not os.path.exists(p):
            continue
        a = json.load(open(p))
        a = a if isinstance(a, list) else a.get("cycles", [])
        if not a:
            continue
        def thr(c):
            return sum(abs(c.get(k, 0.0)) for k in FLOWS)
        steps.append(dict(
            step=os.path.basename(s), gamma=g, direction=direction, cycles=len(a),
            worst_referee_residual=round(max(abs(c["referee_residual_rel"]) for c in a), 5),
            worst_residual_springs_counted=float("%.3g" % max(abs(c["energy_residual_rel"]) for c in a)),
            max_spring_share=round(max(abs(c["soft_dissipation"]) / thr(c) for c in a), 5),
            energy_gains=sum(c.get("energy_gains", 0) for c in a)))
    gap = [abs(s["worst_referee_residual"] - s["max_spring_share"]) for s in steps]
    rows.append(dict(
        f_star=f, job=name, steps=steps,
        worst_referee=max(steps, key=lambda s: s["worst_referee_residual"]) if steps else None,
        worst_springs_counted=max(steps, key=lambda s: s["worst_residual_springs_counted"]) if steps else None,
        largest_gap_referee_vs_spring_share=round(max(gap), 5) if gap else None,
        energy_gains=sum(s["energy_gains"] for s in steps)))
    w, k = rows[-1]["worst_referee"], rows[-1]["worst_springs_counted"]
    print(f"f* {f}: worst referee {100 * w['worst_referee_residual']:.2f}% at {w['gamma']} {w['direction']}"
          f" (spring share {100 * w['max_spring_share']:.2f}%); worst springs-counted"
          f" {k['worst_residual_springs_counted']:.2e} at {k['gamma']} {k['direction']};"
          f" gains {rows[-1]['energy_gains']}")
json.dump({"source": "audit.json of each step in the mirror (newest job per f*)", "tolerance": 1e-8,
           "rows": rows}, open(out, "w"), indent=1)
print("wrote", out)
