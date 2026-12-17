"""Cost of the same Gamma step on the way up and on the way down (L0029 loops).

usage: python3 tools/l0029_up_down.py OUT.json

The loops run their Gamma steps in the order 3.0 -> 7.0 -> 1.7 -> 3.0, so a
loop that has turned at 7.0 visits each Gamma between 3.0 and 7.0 twice.  For
every loop in the mirror (newest job per f*, as tools/l0029_mirror_report.py
picks it) and every Gamma it has run both ways (the descending step finished,
or running with at least 2 cycles), this gives for each direction the
parity-balanced CPU s per cycle (tools/l0029_hold_trend.py `balanced`: CPU s
per collision-per-sphere times the mean of the even- and odd-cycle means of
collisions per sphere), the costly- and cheap-cycle collisions per sphere
(`kinds`: means over the step's last 10 cycles), the springs made per cycle
(mean over all cycles), and the ratios down / up of the balanced cost, the
costly-cycle collisions, the parity-balanced collisions per sphere (mean of the
even- and odd-cycle means) and the springs made per cycle.

A running descending step's CPU is read at its newest save, partway through a
cycle, so its balanced cost is high; it also gets the value at the CPU rate
(per collision-per-sphere) of the loop's previous finished step
(`down_over_up_balanced_prev_rate`; see tools/l0029_hold_trend.py), and the
two bracket it while that rate is rising step to step.  `contrast` counts, over
finished descending steps, how often the costly cycle has more collisions per
sphere going down than up (by 5% or more) and the cheap cycle fewer.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glob  # noqa: E402
import l0029_mirror_report as mr  # noqa: E402
from l0029_hold_trend import balanced, balanced_at, kinds, rate  # noqa: E402


def loop_dirs():
    latest = {}
    for exp in mr.LOOP_EXPERIMENTS:
        for d in sorted(glob.glob(os.path.join(mr.MIRROR, exp, "hatteras-*")),
                        key=lambda p: int(p.rsplit("-", 1)[1])):
            steps = [s for s in sorted(glob.glob(os.path.join(d, "out", "loop", "step-*")))
                     if os.path.isdir(s)]
            if steps:
                latest[mr.load(os.path.join(steps[0], "summary.json"))["f_star"]] = (d, steps)
    return latest


def describe(h):
    ev = h["events_per_sphere_by_cycle"]
    hi, lo = kinds(ev)
    sp = h["springs_made_by_cycle"]
    return {"step": h["step"], "outcome": h["outcome"], "cycles": h["cycles_completed"],
            "cpu_s_per_cycle_balanced": round(balanced(h), 1),
            "costly_cycle_events_per_sphere": round(hi, 1),
            "cheap_cycle_events_per_sphere": round(lo, 1),
            "events_per_sphere_balanced": round(bal_events(ev), 1),
            "springs_made_per_cycle": round(sum(sp) / len(sp))}


def bal_events(ev):
    even, odd = ev[0::2], ev[1::2]
    if not odd:
        return sum(even) / len(even)
    return 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


def main(out):
    res = []
    for f_star, (d, steps) in sorted(loop_dirs().items()):
        rows = [mr.hold_row(s) for s in steps]
        seen = {}
        pairs = []
        last_rate = None
        for h in rows:
            g = round(h["gamma"], 3)
            this_rate = last_rate
            if h["outcome"] != "running" and h["events_per_sphere_by_cycle"]:
                last_rate = rate(h)
            if g in seen:
                if len(h["events_per_sphere_by_cycle"]) < 2:
                    continue
                up, down = describe(seen[g]), describe(h)
                if h["outcome"] == "running" and this_rate is not None:
                    down["cpu_s_per_cycle_balanced_prev_rate"] = round(balanced_at(h, this_rate), 1)
                    down["upper_bound"] = True
                pairs.append({"gamma": g, "up": up, "down": down,
                              "down_over_up_balanced": round(down["cpu_s_per_cycle_balanced"]
                                                             / up["cpu_s_per_cycle_balanced"], 2),
                              "down_over_up_costly_events": round(down["costly_cycle_events_per_sphere"]
                                                                  / up["costly_cycle_events_per_sphere"], 2),
                              "down_over_up_events_balanced": round(down["events_per_sphere_balanced"]
                                                                    / up["events_per_sphere_balanced"], 2),
                              "down_over_up_springs": round(down["springs_made_per_cycle"]
                                                            / up["springs_made_per_cycle"], 2)})
            elif len(h["events_per_sphere_by_cycle"]) >= 2:
                seen[g] = h
        for p in pairs:
            if "cpu_s_per_cycle_balanced_prev_rate" in p["down"]:
                p["down_over_up_balanced_prev_rate"] = round(p["down"]["cpu_s_per_cycle_balanced_prev_rate"]
                                                             / p["up"]["cpu_s_per_cycle_balanced"], 2)
        fin = [p for p in pairs if p["down"]["outcome"] != "running"]
        contrast = {"finished_descending_steps": len(fin),
                    "costly_more_going_down_by_5pct": sum(p["down"]["costly_cycle_events_per_sphere"]
                                                          >= 1.05 * p["up"]["costly_cycle_events_per_sphere"] for p in fin),
                    "cheap_fewer_going_down": sum(p["down"]["cheap_cycle_events_per_sphere"]
                                                  < p["up"]["cheap_cycle_events_per_sphere"] for p in fin)}
        if pairs:
            print(f_star, "contrast", contrast)
            res.append({"f_star": f_star, "job": os.path.basename(d), "contrast": contrast, "pairs": pairs})
            for p in pairs:
                print(f_star, p["gamma"], p["up"]["cpu_s_per_cycle_balanced"], p["down"]["cpu_s_per_cycle_balanced"],
                      p["down_over_up_balanced"], p["up"]["costly_cycle_events_per_sphere"],
                      p["down"]["costly_cycle_events_per_sphere"], p["down"]["outcome"], p["down"]["cycles"],
                      p.get("down_over_up_balanced_prev_rate", ""),
                      "ev", p["down_over_up_events_balanced"], "springs", p["down_over_up_springs"])
    with open(out, "w") as f:
        json.dump({"source": "mirror of hatteras jobs " + ", ".join(mr.LOOP_EXPERIMENTS),
                   "method": __doc__, "loops": res}, f, indent=1)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1])
