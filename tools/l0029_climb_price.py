"""Scenario prices (not bounds) of the rest of the climb (L0029 loops, E0274) from the costly stretch to Gamma 7.0.

usage: python3 tools/l0029_climb_price.py PROGRESS.json OUT.json

PROGRESS.json is a `tools/l0029_mirror_report.py loops` report.  For each loop
the starting cost is the CPU seconds per cycle of its running hold (or of the
last finished hold, if the running one has fewer than 2 cycles).  Above Gamma
5.0 the cost per cycle comes from finished grapenuts runs of this line with the
same box and setting (paper points E0272: 200 cycles each from a fresh layer;
pilot E0273: 4 cycles from a fresh layer), taking the anchors of the nearest
measured frequency group.  Those runs started fresh, while the loops arrive
from below (D0282), so the anchors are indicative.

Between the loop's present hold and Gamma 5.0 the cost is not measured.  Five
scenarios span it (they are scenarios, not bounds: the rise per step is capped
at 2, and the return crossing on the way down is not priced):
  low:  the present hold is the peak; cost falls log-linearly to the Gamma 5.0
        anchor.
  peak46: cost keeps rising by the loop's last hold-to-hold factor (capped at
        2) until Gamma 4.6, then falls log-linearly to the 5.0 anchor (the
        checker's Dec 7 case: the two leading loops rose until 4.6).
  plateau46: as peak46 up to 4.6, then stays at that peak until Gamma 4.95.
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
# scenario: (Gamma the rise continues to, or None; keep the peak until 4.95?)
SCEN = {"low": (None, False), "peak46": (4.6, False), "plateau46": (4.6, True),
        "mid": (4.7, False), "high": (4.7, True)}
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


def scenario(kind, g_now, c_now, factor, above):
    ab = [(g, c) for g, c, _ in above]
    peak_by, hold = SCEN[kind]
    g_peak, c_peak = g_now, c_now
    if peak_by is not None:
        while g_peak < peak_by - 1e-9:
            g_peak = round(g_peak + STEP, 2)
            c_peak *= factor
    pts = [(g_now, c_now), (g_peak, c_peak)]
    if hold:
        pts.append((4.95, c_peak))
    pts = [p for p in pts if p[0] < 5.0 - 1e-9] + ab
    # collapse duplicates keeping the last
    d = {}
    for g, c in pts:
        d[g] = c
    return sorted(d.items())


def main(prog, out):
    rows = json.load(open(prog))["rows"]
    res = []
    for r in rows:
        f = r["f_star"]
        holds = [h for h in r["last_holds"] if h["cycles_completed"] >= 2]
        cur = holds[-1]
        prev = holds[-2]
        factor = min(CAP, max(1.0, cur["cpu_seconds_per_cycle"] / prev["cpu_seconds_per_cycle"]))
        running = r["running"]
        g_now, c_now = cur["gamma"], cur["cpu_seconds_per_cycle"]
        if running and running["gamma"] == g_now:
            cycles_left_now = HOLD - running["cycles_completed"]
        else:
            cycles_left_now = HOLD  # running hold has <2 cycles: count it whole at the last finished hold's cost
            g_now = running["gamma"] if running else round(g_now + STEP, 2)
        above = ABOVE[group(f)]
        out_s = {}
        for kind in SCEN:
            pts = scenario(kind, g_now, c_now, factor, above)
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
        res.append({"f_star": f, "group": group(f), "gamma_now": g_now,
                    "cpu_s_per_cycle_now": c_now, "measured_on_hold": cur["gamma"],
                    "hold_to_hold_factor_last": round(cur["cpu_seconds_per_cycle"] / prev["cpu_seconds_per_cycle"], 2),
                    "factor_used": round(factor, 2), "scenarios": out_s})
    tot = {k: round(sum(x["scenarios"][k]["cpu_hours_to_gamma_7"] for x in res)) for k in SCEN}
    json.dump({"source": prog, "method": __doc__.strip(), "anchors_above_5": ABOVE,
               "loops": res, "total_cpu_hours_rest_of_climb": tot,
               "longest_loop_days": {k: max(x["scenarios"][k]["days_to_gamma_7_one_core"] for x in res) for k in tot}},
              open(out, "w"), indent=1)
    print("wrote", out, tot)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
