"""E0242 collection: ride v2.9 (merge two riding groups on any slow contact) local Gamma 5 runs.

For each lc run folder (tools/ride_g5_run.sh output, runs/E0242/p1_nz0.5_g.._f.._d..):
outcome, cycles, CPU, audit failures, energy gains, final counters including
the merge counter (C_PINCH, slot 27; shown as c27 by older names), and the
first cycle whose cumulative counters differ from (a) cluster bounce, v2.5
(runs/E0222/b1_...), and (b) wedged capture, v2.6 at threshold 0.5
(runs/E0237/w1_nz0.5_...), from counters_by_cycle.jsonl.  A run identical to
v2.6 tests nothing: the merge rule never acted.

usage: e0242_collect.py OUT.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import e0237_collect as base  # noqa: E402

DATA = base.DATA
R = DATA / "E0242"
KEYS = base.KEYS + ("C_PINCH",)


def first_diff(a, b):
    for k, (x, y) in enumerate(zip(a, b)):
        if any(x.get(q) != y.get(q) for q in y):
            return k + 1
    return None


def compare(d, old):
    if not old.exists():
        return None
    so = json.loads((old / "summary.json").read_text())
    a, b = base.counters_by_cycle(d), base.counters_by_cycle(old)
    return dict(path=str(old), outcome=so["outcome"], cycles_completed=so["cycles_completed"],
                first_cycle_counters_differ=first_diff(a, b), cycles_compared=min(len(a), len(b)))


def run(d):
    s = json.loads((d / "summary.json").read_text())
    c = json.loads((d / "counters.json").read_text())["counters"] if (d / "counters.json").exists() else {}
    name = d.name.split("_", 2)[2]
    return dict(path=str(d), outcome=s["outcome"], cycles_completed=s["cycles_completed"],
                cpu_seconds=round(s["cpu_seconds"]), audit_failures=s["audit_failures"],
                energy_gains=s["energy_gains"], worst_energy_residual=s["worst_energy_residual"],
                slow_episodes=len(s["slow_episodes"]),
                counters={k: c.get(k, c.get({"C_WEDGE": "c26", "C_PINCH": "c27"}.get(k, ""))) for k in KEYS},
                counter_names=sorted(c), summary_sha256=base.sha(d / "summary.json"),
                vs_v25=compare(d, DATA / "E0222" / f"b1_{name}"),
                vs_v26=compare(d, DATA / "E0237" / f"w1_nz0.5_{name}"))


def main(argv):
    res = dict(experiment_id="E0242", tool="tools/e0242_collect.py",
               runs={d.name: run(d) for d in sorted(R.glob("p1_nz*")) if d.is_dir()
                     and (d / "summary.json").exists()})
    Path(argv[0]).write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res["runs"].items():
        print(k, v["outcome"], v["cycles_completed"], v["cpu_seconds"], v["energy_gains"],
              v["counters"], (v["vs_v25"] or {}).get("first_cycle_counters_differ"),
              (v["vs_v26"] or {}).get("first_cycle_counters_differ"))


if __name__ == "__main__":
    main(sys.argv[1:])
