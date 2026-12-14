"""Hold-to-hold cost of the L0029 loops (E0274): has the cost peaked?

usage: python3 tools/l0029_hold_trend.py PROGRESS.json OUT.json

PROGRESS.json is a `tools/l0029_mirror_report.py loops` report.  For each loop
and each hold in it (finished, or running with at least 2 cycles), gives the
parity-balanced CPU s per cycle (CPU s per collision-per-sphere times the mean
of the even-cycle and odd-cycle means of collisions per sphere; cheap and
costly cycles alternate, so this gives the two kinds equal weight), the costly-
and cheap-cycle collisions per sphere (means of the larger and smaller of each
consecutive pair, over the hold's last 10 cycles or all if fewer), and the
ratio of each to the previous hold.  A loop's reading is 'falling' if its
latest hold's balanced cost is below 0.9 of the hold before, 'flat' if within
0.9-1.1, 'rising' above 1.1.

A running step's CPU is taken at its newest save, which now falls partway
through a cycle, while its collisions count only finished cycles: its balanced
cost is then too high (most of all with few cycles).  So a running step also
gets `cpu_s_per_cycle_balanced_prev_rate`: its finished cycles' parity-balanced
collisions per sphere times the CPU s per collision-per-sphere of the step
before it (finished).  In the slow stretch that rate has risen 1.2-1.6 x a step
in every rising loop, so there the two values bracket the step's cost (the
previous-rate value low, the newest-save value high); `upper_bound` marks a
running step's newest-save value, `few_cycles` one built on fewer than 6.

The previous-rate value is a floor only while the CPU s per collision-per-sphere
is rising.  `prev_rate_is_floor` says whether it rose at the last finished step
(its rate over the rate of the finished step before it, `last_rate_change`).
Where it fell (as at f* 0.84 from Gamma 4.8), the previous-rate value can be
above the true cost; then quote the newest-save value alone, as an upper bound
(`quote` gives the figure or range to report).
"""
import json
import sys


def balanced(h):
    ev = h["events_per_sphere_by_cycle"]
    rate = h["cpu_seconds"] / sum(ev)
    even, odd = ev[0::2], ev[1::2]
    return rate * 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


def rate(h):
    """CPU s per collision-per-sphere of a step."""
    return h["cpu_seconds"] / sum(h["events_per_sphere_by_cycle"])


def balanced_at(h, r):
    """Parity-balanced CPU s per cycle of h's finished cycles at rate r."""
    ev = h["events_per_sphere_by_cycle"]
    even, odd = ev[0::2], ev[1::2]
    return r * 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


def kinds(ev):
    tail = ev[-10:] if len(ev) >= 10 else ev
    if len(tail) % 2:
        tail = tail[1:]
    pairs = list(zip(tail[0::2], tail[1::2]))
    hi = sum(max(p) for p in pairs) / len(pairs)
    lo = sum(min(p) for p in pairs) / len(pairs)
    return hi, lo


def main(prog, out):
    res = []
    for r in json.load(open(prog))["rows"]:
        holds = [h for h in r["last_holds"] if h["cycles_completed"] >= 2]
        seq, prev, rates = [], None, []
        for h in holds:
            b = balanced(h)
            hi, lo = kinds(h["events_per_sphere_by_cycle"])
            e = {"gamma": h["gamma"], "outcome": h["outcome"], "cycles": h["cycles_completed"],
                 "cpu_s_per_cycle_balanced": round(b, 1),
                 "costly_cycle_events_per_sphere": round(hi, 1),
                 "cheap_cycle_events_per_sphere": round(lo, 1)}
            if h["outcome"] == "running":
                e["upper_bound"] = True
                e["few_cycles"] = h["cycles_completed"] < 6
                if prev and prev[2] is not None:
                    bp = balanced_at(h, prev[2])
                    e["cpu_s_per_cycle_balanced_prev_rate"] = round(bp, 1)
                    e["prev_rate_over_previous"] = round(bp / prev[0], 2)
                    if len(rates) >= 2:
                        e["last_rate_change"] = round(rates[-1] / rates[-2], 2)
                        e["prev_rate_is_floor"] = rates[-1] >= rates[-2]
                    else:
                        e["prev_rate_is_floor"] = None
                    if e["prev_rate_is_floor"]:
                        e["quote"] = [round(min(bp, b), 1), round(b, 1)]
                    else:
                        e["quote"] = ["at most", round(b, 1)]
                e["cpu_s_per_collision_per_sphere"] = round(rate(h), 2)
            if prev:
                e["balanced_over_previous"] = round(b / prev[0], 2)
                e["costly_over_previous"] = round(hi / prev[1], 2)
            seq.append(e)
            prev = (b, hi, rate(h) if h["outcome"] != "running" else None)
            if h["outcome"] != "running":
                rates.append(rate(h))
        last = seq[-1].get("balanced_over_previous")
        reading = None if last is None else ("falling" if last < 0.9 else ("flat" if last <= 1.1 else "rising"))
        res.append({"f_star": r["f_star"], "holds": seq, "latest_reading": reading})
        print(r["f_star"], reading, [(e["gamma"], e["cpu_s_per_cycle_balanced"], e.get("balanced_over_previous"),
                                     e["costly_cycle_events_per_sphere"]) for e in seq])
        if seq[-1].get("upper_bound"):
            e = seq[-1]
            print("   running", e["gamma"], e["cycles"], "cycles: newest save", e["cpu_s_per_cycle_balanced"],
                  "prev rate", e.get("cpu_s_per_cycle_balanced_prev_rate"), "x prev", e.get("prev_rate_over_previous"),
                  "floor?", e.get("prev_rate_is_floor"), e.get("last_rate_change"), "quote", e.get("quote"))
    json.dump({"source": prog, "method": __doc__.strip(), "loops": res}, open(out, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
