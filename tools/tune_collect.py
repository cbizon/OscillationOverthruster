"""L0020 tuning: summarise grapenuts runs of scripts/sequel_long_contact.py.

For each run folder (summary.json + audit.json) gives: outcome, cycles,
slow episodes, CPU seconds per cycle, largest overlap, and the energy error
with the springs' dissipation counted, in one unit everywhere (fraction of
the booked throughput, i.e. sum of |plate work| + |each dissipation book|):

- net: sum over the run's cycles of the residual / sum of throughput
- cycle range: smallest and largest single-cycle residual / that cycle's
  throughput (both signs kept)
- positive cycles: how many cycles had a net gain

    uv run python tools/tune_collect.py RUN_DIR [RUN_DIR ...] [--json out.json]
"""

import argparse
import json
from pathlib import Path

BOOKS = ("plate_work", "plate_dissipation", "pair_dissipation", "wall_dissipation",
         "soft_dissipation", "nudge_energy")


def summarise(folder: Path) -> dict:
    s = json.loads((folder / "summary.json").read_text())
    audit = json.loads((folder / "audit.json").read_text())
    thru = [sum(abs(r.get(b, 0.0)) for b in BOOKS) for r in audit]
    res = [r["energy_residual"] for r in audit]
    rel = [r["energy_residual_rel"] for r in audit]
    soft = s.get("soft", {})
    cycles = s["cycles_completed"]
    return dict(
        run=folder.name, path=str(folder),
        gamma=s["gamma"], f_star=s["f_star"], depth=s["depth"], dim=s["dim"],
        N=s["particle_count"], L=s["width"], seed=s["seed"],
        stiffness=s["contact"].get("stiffness"),
        steps_per_contact=s["contact"].get("steps_per_contact"),
        outcome=s["outcome"], cycles=cycles, cycles_requested=s["cycles_requested"],
        slow_episodes=len(s["slow_episodes"]),
        cpu_seconds=s["cpu_seconds"],
        cpu_per_cycle=s["cpu_seconds"] / cycles if cycles else None,
        net_residual=sum(res) / sum(thru) if thru and sum(thru) else None,
        cycle_min=min(rel) if rel else None, cycle_max=max(rel) if rel else None,
        positive_cycles=sum(1 for x in res if x > 0),
        worst_momentum=s["worst_momentum_residual"],
        energy_gain_events=s["energy_gains"],
        max_overlap=max(soft.get("max_pair_overlap", 0.0), soft.get("max_plate_overlap", 0.0)),
        springs_made=soft.get("springs_made"), kicks=soft.get("kicks"),
        engine_commit=s["engine"].get("commit"),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+", type=Path)
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()
    rows = []
    for folder in args.runs:
        if not (folder / "summary.json").exists():
            continue
        r = summarise(folder)
        rows.append(r)
        fmt = lambda x: "  -  " if x is None else f"{x:+.1e}"
        print(f"{r['run']:28s} {r['outcome']:16s} {r['cycles']:4d} cyc "
              f"{(r['cpu_per_cycle'] or 0):7.2f} s/cyc  net {fmt(r['net_residual'])}  "
              f"cycles {fmt(r['cycle_min'])}..{fmt(r['cycle_max'])}  pos {r['positive_cycles']:3d}  "
              f"overlap {r['max_overlap']:.1e}")
    if args.json:
        args.json.write_text(json.dumps(dict(runs=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
