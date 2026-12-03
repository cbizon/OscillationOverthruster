"""E0237 collection: ride v2.6 (wedged capture) traces and local Gamma 5 runs.

For each trace folder (tools/ride_loop_trace.py output): cycle and time of the
freeze, the pairs of the repeating events at the freeze with each sphere's
riding state [state, supporter, group root], contact-normal vertical
component, closing speed and gap.
For each lc run folder (tools/e0237_run.sh): outcome, cycles, CPU, audit
failures, energy gains, final counters (wedged captures C_WEDGE, bounces,
plate and sphere captures, cascades), and, against the v2.5 run of the same
condition in runs/E0222 (b1_...), the first cycle whose cumulative counters
differ (counters_by_cycle.jsonl).

usage: e0237_collect.py OUT.json
"""
import glob
import hashlib
import json
import os
import sys
from collections import Counter
from pathlib import Path

DATA = Path.home() / "Projects/experiments/sequel-data/runs"
R, OLD = DATA / "E0237", DATA / "E0222"
KEYS = ("C_WEDGE", "C_BOUNCE", "C_CAPTURE", "C_SCAPTURE", "C_CASCADE", "C_RELEASE", "C_EGAIN")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def trace(d):
    f = d / "loop_trace.json"
    if not f.exists():
        return None
    t = json.loads(f.read_text())
    ev = t["events"]
    pairs = Counter((e["i"], e["partner"]) for e in ev if e["type"] == "EV_PP")
    ex = {}
    for e in ev:
        k = (e["i"], e["partner"])
        if e["type"] == "EV_PP" and k not in ex:
            ex[k] = {x: e.get(x) for x in ("before_i", "before_j", "nz_ji", "vn_ji", "gap")}
    return dict(path=str(f), sha256=sha(f), cycle=t["cycle"], frozen_time=t["frozen_time"],
                riding_at_freeze=t["riding_at_freeze"], events_traced=len(ev),
                pairs={f"{a}-{b}": dict(count=n, **ex[(a, b)]) for (a, b), n in pairs.most_common(6)})


def counters_by_cycle(d):
    f = d / "counters_by_cycle.jsonl"
    return [json.loads(l)["counters"] for l in f.read_text().splitlines() if l.strip()] if f.exists() else []


def run(d):
    s = json.loads((d / "summary.json").read_text())
    c = json.loads((d / "counters.json").read_text())["counters"] if (d / "counters.json").exists() else {}
    out = dict(path=str(d), outcome=s["outcome"], cycles_completed=s["cycles_completed"],
               frozen_cycle=s.get("frozen_cycle"), frozen_phase=s.get("frozen_phase"),
               cpu_seconds=round(s["cpu_seconds"]), audit_failures=s["audit_failures"],
               energy_gains=s["energy_gains"], worst_energy_residual=s["worst_energy_residual"],
               slow_episodes=len(s["slow_episodes"]),
               counters={k: c.get(k, c.get("c26") if k == "C_WEDGE" else None) for k in KEYS},
               summary_sha256=sha(d / "summary.json"))
    name = d.name.split("_", 2)[2]                    # g.._f.._d..
    old = OLD / f"b1_{name}"
    if d.name.startswith("w1_nz0.5_") and old.exists():
        a, b = counters_by_cycle(d), counters_by_cycle(old)
        first = None
        for k, (x, y) in enumerate(zip(a, b)):
            if any(x.get(q) != y.get(q) for q in y):
                first = k + 1
                break
        so = json.loads((old / "summary.json").read_text())
        out["v25"] = dict(path=str(old), outcome=so["outcome"], cycles_completed=so["cycles_completed"],
                          first_cycle_counters_differ=first, cycles_compared=min(len(a), len(b)))
    return out


def main(argv):
    res = dict(experiment_id="E0237", tool="tools/e0237_collect.py",
               traces={d.name: trace(d) for d in sorted(R.glob("trace_w*")) if d.is_dir()},
               runs={d.name: run(d) for d in sorted(R.glob("w*_nz*")) if d.is_dir()
                     and (d / "summary.json").exists()})
    Path(argv[0]).write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["traces"].items():
        print(k, v and (v["cycle"], v["frozen_time"], list(v["pairs"])[:3]))
    for k, v in res["runs"].items():
        print(k, v["outcome"], v["cycles_completed"], v["counters"], v.get("v25"))


if __name__ == "__main__":
    main(sys.argv[1:])
