"""Will each loop's running Gamma step finish before its job's time limit?

usage: python3 tools/l0029_limit_outlook.py PROGRESS.json HOURS_LEFT OUT.json

PROGRESS.json is a `tools/l0029_mirror_report.py loops` report; HOURS_LEFT the
wall hours (= CPU hours, one core) left to the limit.  Each remaining cycle of
the running step is priced by its kind: the loops alternate costly and cheap
cycles, so the cycles of the running step are split by parity (even / odd
cycle index), and each remaining cycle gets the mean events per sphere of its
parity.  Two CPU rates per event-per-sphere:

  low  = the previous finished step's CPU seconds / its events per sphere
         (a floor while the rate rises from step to step);
  high = the running step's CPU at its newest save / events of its finished
         cycles (includes the partial cycle, so it overstates).

A step with fewer than 2 finished cycles has no parity means and is not priced.
The verdict is "yes" if high <= HOURS_LEFT, "no" if low > HOURS_LEFT, else
"uncertain".  Loops that have turned at Gamma 7.0 run cheap steps and are
priced the same way.
"""
import json
import sys


def main(progress_path, hours_left, out_path, hold=25):
    rows = json.load(open(progress_path))["rows"]
    out = []
    for loop in rows:
        run = loop["running"]
        done = [h for h in loop["last_holds"] if h["outcome"] != "running"]
        rec = {"f_star": loop["f_star"], "job": loop["job"]}
        if run is None or run["cycles_completed"] < 2 or not done:
            rec.update(gamma=run and run["gamma"], cycles_completed=run and run["cycles_completed"],
                       verdict="not priced (fewer than 2 finished cycles)")
            out.append(rec)
            continue
        ev = run["events_per_sphere_by_cycle"][:run["cycles_completed"]]
        mean = {p: sum(ev[p::2]) / len(ev[p::2]) for p in (0, 1)}
        n = run["cycles_completed"]
        remaining = list(range(n, hold))
        ev_left = sum(mean[i % 2] for i in remaining)
        prev = done[-1]
        low_rate = prev["cpu_seconds"] / sum(prev["events_per_sphere_by_cycle"])
        high_rate = run["cpu_seconds"] / sum(ev)
        low_h, high_h = ev_left * low_rate / 3600, ev_left * high_rate / 3600
        verdict = "yes" if high_h <= hours_left else ("no" if low_h > hours_left else "uncertain")
        rec.update(gamma=run["gamma"], cycles_completed=n, cycles_left=len(remaining),
                   events_per_sphere_mean_even_odd=[round(mean[0], 1), round(mean[1], 1)],
                   kinds_left="".join("C" if mean[i % 2] >= mean[1 - i % 2] else "c" for i in remaining),
                   hours_to_finish_low=round(low_h, 1), hours_to_finish_high=round(high_h, 1),
                   hours_left=hours_left, verdict=verdict)
        out.append(rec)
        print(loop["f_star"], run["gamma"], n, rec["kinds_left"], rec["hours_to_finish_low"],
              rec["hours_to_finish_high"], verdict)
    json.dump({"source": progress_path, "hours_left": hours_left, "hold": hold, "rows": out},
              open(out_path, "w"), indent=1)
    print("wrote", out_path)


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]), sys.argv[3])
