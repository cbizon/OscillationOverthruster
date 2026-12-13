"""Which climb-price scenario do the loops follow?  (L0029, E0274)

usage: python3 tools/l0029_case_check.py OLD_PRICE.json NEW_PROGRESS.json OUT.json

OLD_PRICE.json is a `tools/l0029_climb_price.py` output made from an earlier
progress report; NEW_PROGRESS.json a later `tools/l0029_mirror_report.py loops`
report.  For every hold measured in the new report (finished, or running with
at least MIN_CYCLES cycles) at a Gamma above the old price's starting Gamma,
it prints each scenario's predicted CPU s per cycle there and the measured
value, and the ratio measured / predicted.  A running hold's first cycles
alternate cheap and costly, so its mean over an odd number of cycles is
biased; the measured cost is also given parity-balanced (CPU s per
collision-per-sphere times the mean of the even-cycle and odd-cycle means of
collisions per sphere), and the ratios use the balanced value.  The
costly-cycle and cheap-cycle events per sphere are given too.
"""
import json
import math
import sys

MIN_CYCLES = 2


def loginterp(pts, g):
    pts = sorted(pts)
    if g <= pts[0][0]:
        return pts[0][1]
    for (g0, c0), (g1, c1) in zip(pts, pts[1:]):
        if g0 <= g <= g1:
            w = (g - g0) / (g1 - g0)
            return math.exp((1 - w) * math.log(c0) + w * math.log(c1))
    return pts[-1][1]


def balanced(h):
    ev = h.get("events_per_sphere_by_cycle") or []
    if len(ev) < 2 or not h.get("cpu_seconds"):
        return h["cpu_seconds_per_cycle"]
    rate = h["cpu_seconds"] / sum(ev)
    even, odd = ev[0::2], ev[1::2]
    return rate * 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


def main(old, new, out):
    price = {l["f_star"]: l for l in json.load(open(old))["loops"]}
    rows = json.load(open(new))["rows"]
    res = []
    for r in rows:
        f = r["f_star"]
        if f not in price:
            continue  # loop not priced (it had turned at Gamma 7.0): no case to check
        p = price[f]
        holds = list(r["last_holds"])
        if r["running"] and r["running"]["cycles_completed"] >= 1 \
                and r["running"]["step"] not in [h["step"] for h in holds]:
            holds.append(r["running"])
        for h in holds:
            if h["gamma"] <= p["measured_on_hold"] + 1e-9:
                continue
            ev = h["events_per_sphere_by_cycle"]
            entry = {"f_star": f, "gamma": h["gamma"], "outcome": h["outcome"],
                     "cycles": h["cycles_completed"],
                     "measured_cpu_s_per_cycle": h["cpu_seconds_per_cycle"],
                     "events_per_sphere_by_cycle": ev,
                     "previous_hold_gamma": p["measured_on_hold"],
                     "previous_hold_cpu_s_per_cycle": p["cpu_s_per_cycle_now"]}
            if h["cycles_completed"] >= MIN_CYCLES:
                bal = balanced(h)
                entry["measured_cpu_s_per_cycle_balanced"] = round(bal, 1)
                entry["costly_cycle_events_mean"] = round(sum(sorted(ev)[len(ev) // 2:]) / len(ev[len(ev) // 2:]), 1)
                entry["cheap_cycle_events_mean"] = round(sum(sorted(ev)[:len(ev) // 2]) / (len(ev) // 2), 1)
                entry["predicted_cpu_s_per_cycle"] = {}
                entry["measured_over_predicted"] = {}
                for k, s in p["scenarios"].items():
                    pred = loginterp([tuple(x) for x in s["cost_points_used"]], h["gamma"])
                    entry["predicted_cpu_s_per_cycle"][k] = round(pred, 1)
                    entry["measured_over_predicted"][k] = round(bal / pred, 2)
            else:
                entry["note"] = f"fewer than {MIN_CYCLES} cycles: not compared"
            res.append(entry)
    json.dump({"old_price": old, "new_progress": new, "method": __doc__.strip(), "holds": res},
              open(out, "w"), indent=1)
    for e in res:
        print(e["f_star"], e["gamma"], e["cycles"], e["measured_cpu_s_per_cycle"],
              e.get("measured_cpu_s_per_cycle_balanced"),
              e.get("measured_over_predicted", e.get("note")))


if __name__ == "__main__":
    main(*sys.argv[1:4])
