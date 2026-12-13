"""Scenario prices (not bounds) of the rest of the climb (L0029 loops, E0274) from the costly stretch to Gamma 7.0.

usage: python3 tools/l0029_climb_price.py PROGRESS.json OUT.json

Two starting costs are priced for a loop whose running step has 2+ cycles:
`scenarios` from the step's CPU at its newest save (which falls partway
through a cycle, so it is high, an upper bound when few cycles are done) and
`scenarios_prev_rate` from its finished cycles' collisions at the previous
finished step's CPU per collision-per-sphere (low while that rate rises step
to step).  `total_cpu_hours_rest_of_climb` and `..._prev_rate` give both.

PROGRESS.json is a `tools/l0029_mirror_report.py loops` report.  For each loop
the starting cost is the parity-balanced CPU seconds per cycle of its running
hold (or of the last finished hold, if the running one has fewer than 2
cycles; in the rising scenarios that hold's cost is then raised by the rise
factor for the just-started hold).  Parity-balanced: cheap and costly cycles
alternate, so a hold's cost is CPU seconds per collision-per-sphere times the
mean of the even-cycle mean and the odd-cycle mean of collisions per sphere
(equal weight to the two kinds, whatever the number of cycles done).  Above Gamma
5.0 the cost per cycle comes from finished grapenuts runs of this line with the
same box and setting (paper points E0272: 200 cycles each from a fresh layer;
pilot E0273: 4 cycles from a fresh layer), taking the anchors of the nearest
measured frequency group.  Those runs started fresh, while the loops arrive
from below (D0282), so the anchors are indicative.

Between the loop's present hold and Gamma 5.0 the cost is not measured.  Six
scenarios span it (they are scenarios, not bounds: the rise per step is capped
at 2, and the return crossing on the way down is not priced):
  low:  the present hold is the peak; cost falls log-linearly to the Gamma 5.0
        anchor.
  peak46: cost keeps rising by the loop's last hold-to-hold factor (capped at
        2) until Gamma 4.6, then falls log-linearly to the 5.0 anchor (the
        checker's Dec 7 case: the two leading loops rose until 4.6).
  plateau46: as peak46 up to 4.6, then stays at that peak until Gamma 4.95.
  flat465: as peak46 up to 4.6, stays at that peak through 4.65 (one more
        step), then falls log-linearly to the 5.0 anchor (what the f* 0.74
        loop did; the checker's Dec 8 case).
  mid:  cost keeps rising by the loop's last measured hold-to-hold factor
        (capped at 2) until Gamma 4.7, then falls log-linearly to the 5.0
        anchor (the nudge loop at f* 0.84 peaked at 4.6; the completely
        inelastic ball model puts the softest landings at 4.6).
  high: as mid up to 4.7, then stays at that peak until Gamma 4.95; the 5.0
        anchor from there.
Each hold is 25 cycles; Gamma steps by 0.05.  One loop runs on one core, so
CPU hours are wall hours.  Remaining holds of the present hold are counted
from its cycles done.
"""
import json
import math
import sys

# Gamma >= 5.0 anchors: (Gamma, CPU s per cycle, source).  Per-cycle cost of a
# paper point = job record cpu_hours * 3600 / 200 cycles.
ABOVE = {
    "low f* (0.27-0.33)": [(5.0, 620.0, "E0272 hatteras-168165, f* 0.44: 34.42 CPU-h / 200 cycles (no lower-f* run at 5.0)"),
                           (5.5, 225.0, "E0273 hatteras-168173, f* 0.27: last cycle 414 events per sphere x 0.54 s"),
                           (7.0, 136.0, "E0273 hatteras-168174, f* 0.27: last cycle 389 events per sphere x 0.35 s")],
    "middle f* (0.38-0.57)": [(5.0, 620.0, "E0272 hatteras-168165, f* 0.44: 34.42 CPU-h / 200 cycles"),
                              (5.79, 153.0, "E0272 hatteras-168166, f* 0.47: 8.50 CPU-h / 200 cycles"),
                              (7.0, 56.4, "E0273 hatteras-168179, f* 0.44: four-cycle mean")],
    "high f* (0.65-0.84)": [(5.0, 620.0, "E0272 hatteras-168165, f* 0.44: 34.42 CPU-h / 200 cycles (no higher-f* run at 5.0)"),
                            (6.0, 43.0, "E0272 hatteras-168167, f* 0.84: 2.38 CPU-h / 200 cycles"),
                            (7.0, 33.0, "E0272 hatteras-168168, f* 0.75: 1.82 CPU-h / 200 cycles")],
}
HOLD = 25
STEP = 0.05
# scenario: (Gamma the rise continues to, or None; Gamma the peak is kept to, or None)
SCEN = {"low": (None, None), "peak46": (4.6, None), "flat465": (4.6, 4.65),
        "plateau46": (4.6, 4.95), "mid": (4.7, None), "high": (4.7, 4.95)}
CAP = 2.0


def group(f):
    return "low f* (0.27-0.33)" if f < 0.35 else ("middle f* (0.38-0.57)" if f < 0.6 else "high f* (0.65-0.84)")


def loginterp(pts, g):
    pts = sorted(pts)
    if g <= pts[0][0]:
        return pts[0][1]
    for (g0, c0), (g1, c1) in zip(pts, pts[1:]):
        if g0 <= g <= g1:
            w = (g - g0) / (g1 - g0)
            return math.exp((1 - w) * math.log(c0) + w * math.log(c1))
    return pts[-1][1]


def gammas(g0):
    n = round((7.0 - g0) / STEP)
    return [round(g0 + STEP * i, 2) for i in range(n + 1)]


def balanced(h):
    """Parity-balanced CPU s per cycle of a hold (see the docstring)."""
    ev = h.get("events_per_sphere_by_cycle") or []
    if len(ev) < 2 or not h.get("cpu_seconds"):
        return h["cpu_seconds_per_cycle"]
    rate = h["cpu_seconds"] / sum(ev)
    even, odd = ev[0::2], ev[1::2]
    return rate * 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


def rate(h):
    ev = h.get("events_per_sphere_by_cycle") or []
    return h["cpu_seconds"] / sum(ev) if ev and h.get("cpu_seconds") else None


def balanced_at(h, r):
    ev = h["events_per_sphere_by_cycle"]
    even, odd = ev[0::2], ev[1::2]
    return r * 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


def scenario(kind, g_now, c_now, factor, above, just_started=False):
    ab = [(g, c) for g, c, _ in above]
    peak_by, hold = SCEN[kind]
    if just_started and peak_by is not None and g_now <= peak_by + 1e-9:
        c_now = c_now * factor  # the just-started hold rises too
    g_peak, c_peak = g_now, c_now
    if peak_by is not None:
        while g_peak < peak_by - 1e-9:
            g_peak = round(g_peak + STEP, 2)
            c_peak *= factor
    pts = [(g_now, c_now), (g_peak, c_peak)]
    if hold is not None and hold > g_peak + 1e-9:
        pts.append((hold, c_peak))
    pts = [p for p in pts if p[0] < 5.0 - 1e-9] + ab
    # collapse duplicates keeping the last
    d = {}
    for g, c in pts:
        d[g] = c
    return sorted(d.items())


TOP_STEPS = 81   # steps 3.0, 3.05, ..., 7.0 (D0280 order): a loop with this many finished has turned


def main(prog, out):
    rows = json.load(open(prog))["rows"]
    res = []
    past_top = []
    for r in rows:
        f = r["f_star"]
        if r["holds_finished"] >= TOP_STEPS:
            # this loop has already climbed to 7.0 and turned down: no climb left to price
            past_top.append(f)
            continue
        holds = [h for h in r["last_holds"] if h["cycles_completed"] >= 2]
        cur = holds[-1]
        prev = holds[-2]
        c_cur, c_prev = balanced(cur), balanced(prev)
        factor = min(CAP, max(1.0, c_cur / c_prev))
        running = r["running"]
        g_now, c_now = cur["gamma"], c_cur
        just_started = False
        if running and running["gamma"] == g_now:
            cycles_left_now = HOLD - running["cycles_completed"]
        else:
            just_started = True
            cycles_left_now = HOLD  # running hold has <2 cycles: count it whole
            g_now = running["gamma"] if running else round(g_now + STEP, 2)
        above = ABOVE[group(f)]
        c_low = c_now
        if cur.get("outcome") == "running" and prev.get("outcome") != "running" and rate(prev):
            c_low = balanced_at(cur, rate(prev))
        out_low = price_all(g_now, c_low, min(CAP, max(1.0, c_low / c_prev)), above, just_started, cycles_left_now)
        out_s = price_all(g_now, c_now, factor, above, just_started, cycles_left_now)
        res.append({"f_star": f, "group": group(f), "gamma_now": g_now,
                    "cpu_s_per_cycle_now": round(c_now, 1), "measured_on_hold": cur["gamma"],
                    "cycles_on_measured_hold": cur["cycles_completed"],
                    "cpu_s_per_cycle_now_prev_rate": round(c_low, 1),
                    "cpu_s_per_cycle_unbalanced": cur["cpu_seconds_per_cycle"],
                    "previous_hold": [prev["gamma"], round(c_prev, 1)],
                    "just_started_hold_priced_with_rise": just_started,
                    "hold_to_hold_factor_last": round(c_cur / c_prev, 2),
                    "factor_used": round(factor, 2), "scenarios": out_s, "scenarios_prev_rate": out_low})
    tot = {k: round(sum(x["scenarios"][k]["cpu_hours_to_gamma_7"] for x in res)) for k in SCEN}
    tot_low = {k: round(sum(x["scenarios_prev_rate"][k]["cpu_hours_to_gamma_7"] for x in res)) for k in SCEN}
    json.dump({"source": prog, "method": __doc__.strip(), "anchors_above_5": ABOVE,
               "loops": res, "loops_past_top_not_priced": past_top, "total_cpu_hours_rest_of_climb": tot,
               "total_cpu_hours_rest_of_climb_prev_rate": tot_low,
               "longest_loop_days": {k: max(x["scenarios"][k]["days_to_gamma_7_one_core"] for x in res) for k in tot},
               "longest_loop_days_prev_rate": {k: max(x["scenarios_prev_rate"][k]["days_to_gamma_7_one_core"]
                                                     for x in res) for k in tot}},
              open(out, "w"), indent=1)
    print("wrote", out, tot, tot_low)


def price_all(g_now, c_now, factor, above, just_started, cycles_left_now):
    out_s = {}
    for kind in SCEN:
        pts = scenario(kind, g_now, c_now, factor, above, just_started)
        secs, to5 = 0.0, 0.0
        for i, g in enumerate(gammas(g_now)):
            n = cycles_left_now if i == 0 else HOLD
            c = loginterp(pts, g) * n
            secs += c
            if g < 5.0 - 1e-9:
                to5 += c
        out_s[kind] = {"cpu_hours_to_gamma_5": round(to5 / 3600, 1),
                       "cpu_hours_to_gamma_7": round(secs / 3600, 1),
                       "days_to_gamma_7_one_core": round(secs / 86400, 1),
                       "cost_points_used": [[g, round(c, 1)] for g, c in pts]}
    return out_s


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
