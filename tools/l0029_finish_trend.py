"""Hours a running step still needs if its costly and cheap cycles keep their
recent straight-line trend, instead of the step's mean (limit_outlook).

usage: python3 tools/l0029_finish_trend.py STEP_CYCLES.json STEP LIMIT_OUTLOOK.json F_STAR CYCLES_PER_STEP OUT.json

From STEP_CYCLES.json (tools/l0029_step_cycles.py) take the step's events per
sphere cycle by cycle, split by parity (costly / cheap).  Fit a straight line
to the last N cycles of each parity (N = all, last 6, last 4) and carry it
forward over the cycles left; also give the "stay at the latest value" case.
CPU seconds per event-per-sphere come from LIMIT_OUTLOOK.json's row for the
loop (its low and high finish hours divided by its mean-priced events left),
so the result is in the same units as limit_outlook.
"""
import json
import sys


def fit(ys):
    n = len(ys)
    if n < 2:
        return ys[-1], 0.0
    xm = (n - 1) / 2
    ym = sum(ys) / n
    sxx = sum((i - xm) ** 2 for i in range(n))
    b = sum((i - xm) * (y - ym) for i, y in enumerate(ys)) / sxx
    return ym - b * xm, b


def main(sc_path, step, lo_path, fstar, per_step, out):
    sc = json.load(open(sc_path))
    row = next(r for r in sc["rows"] if r["step"] == step)
    p = row["costly_parity_first_cycle_index"]
    ev = row["events_per_sphere"]
    done = len(ev)
    lo = json.load(open(lo_path))
    lr = next(r for r in lo["rows"] if abs(r["f_star"] - fstar) < 1e-9)
    ce, ch = lr["events_per_sphere_mean_even_odd"]
    left = list(range(done, per_step))
    kinds = ["C" if (i % 2) == p else "c" for i in left]
    mean_ev = sum(ce if k == "C" else ch for k in kinds)
    s_lo = lr["hours_to_finish_low"] * 3600 / mean_ev
    s_hi = lr["hours_to_finish_high"] * 3600 / mean_ev
    series = {"C": ev[p::2], "c": ev[1 - p::2]}
    cases = {}
    for name, n in (("trend_all", None), ("trend_last6", 6), ("trend_last4", 4), ("stay_latest", 0)):
        tot = 0.0
        per = []
        for i, k in zip(left, kinds):
            ys = series[k]
            j = (i - (p if k == "C" else 1 - p)) // 2  # index within parity series
            if n == 0:
                y = ys[-1]
            else:
                use = ys if n is None else ys[-n:]
                a, b = fit(use)
                y = a + b * (j - (len(ys) - len(use)))
            per.append(round(y, 1))
            tot += y
        cases[name] = {"events_per_sphere_left": per, "hours_low": round(tot * s_lo / 3600, 1),
                       "hours_high": round(tot * s_hi / 3600, 1)}
    res = {"method": __doc__, "step": step, "f_star": fstar, "cycles_done": done,
           "kinds_left": "".join(kinds), "hours_left_to_limit": lr["hours_left"],
           "cpu_s_per_event_per_sphere": [round(s_lo, 3), round(s_hi, 3)],
           "mean_priced_hours": [lr["hours_to_finish_low"], lr["hours_to_finish_high"]],
           "costly_series": series["C"], "cheap_series": series["c"], "cases": cases}
    json.dump(res, open(out, "w"), indent=1)
    for k, v in cases.items():
        print(k, v)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
