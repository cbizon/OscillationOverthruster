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
"""
import json
import sys


def balanced(h):
    ev = h["events_per_sphere_by_cycle"]
    rate = h["cpu_seconds"] / sum(ev)
    even, odd = ev[0::2], ev[1::2]
    return rate * 0.5 * (sum(even) / len(even) + sum(odd) / len(odd))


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
        seq, prev = [], None
        for h in holds:
            b = balanced(h)
            hi, lo = kinds(h["events_per_sphere_by_cycle"])
            e = {"gamma": h["gamma"], "outcome": h["outcome"], "cycles": h["cycles_completed"],
                 "cpu_s_per_cycle_balanced": round(b, 1),
                 "costly_cycle_events_per_sphere": round(hi, 1),
                 "cheap_cycle_events_per_sphere": round(lo, 1)}
            if prev:
                e["balanced_over_previous"] = round(b / prev[0], 2)
                e["costly_over_previous"] = round(hi / prev[1], 2)
            seq.append(e)
            prev = (b, hi)
        last = seq[-1].get("balanced_over_previous")
        reading = None if last is None else ("falling" if last < 0.9 else ("flat" if last <= 1.1 else "rising"))
        res.append({"f_star": r["f_star"], "holds": seq, "latest_reading": reading})
        print(r["f_star"], reading, [(e["gamma"], e["cpu_s_per_cycle_balanced"], e.get("balanced_over_previous"),
                                     e["costly_cycle_events_per_sphere"]) for e in seq])
    json.dump({"source": prog, "method": __doc__.strip(), "loops": res}, open(out, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
