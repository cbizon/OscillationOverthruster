"""L0020 tuning: energy-error and cost scaling with the kicks per contact time.

Collects grapenuts run folders (tools/tune_collect.summarise), groups them by
condition and stiffness, and for each group with at least two step sizes fits
power laws in the kicks per contact time n:

    |net residual|            ~ a n^-p     (fraction of the booked throughput)
    largest |single cycle|    ~ b n^-q
    CPU seconds per cycle     ~ c n^r

and extrapolates the n at which each error would reach the referee's 1e-8,
with the CPU-hours a 120-cycle run would then take. A fit whose exponent is
not positive (error not falling) reports no extrapolation. Each run also gets
the SHA-256 and size of its summary.json and audit.json.

    uv run python tools/tune_scaling.py --experiment E0158 DIR [DIR ...] --out evidence/E0158-results.json
"""

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tune_collect import summarise  # noqa: E402

TARGET = 1e-8


def fit(xs, ys):
    lx = [math.log(x) for x in xs]
    ly = [math.log(y) for y in ys]
    n = len(lx)
    mx, my = sum(lx) / n, sum(ly) / n
    sxx = sum((x - mx) ** 2 for x in lx)
    slope = sum((x - mx) * (y - my) for x, y in zip(lx, ly)) / sxx
    return slope, math.exp(my - slope * mx)


def files(folder):
    out = {}
    for name in ("summary.json", "audit.json"):
        p = folder / name
        out[name] = dict(path=str(p), bytes=p.stat().st_size,
                         sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--experiment", required=True)
    ap.add_argument("dirs", nargs="+", type=Path)
    ap.add_argument("--min-cycles", type=int, default=5)
    ap.add_argument("--run-cycles", type=int, default=120)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    rows = []
    for d in args.dirs:
        r = summarise(d)
        r["files"] = files(d)
        r["worst_cycle_abs"] = max(abs(r["cycle_min"]), abs(r["cycle_max"]))
        rows.append(r)

    groups = {}
    for r in rows:
        if r["cycles"] < args.min_cycles:
            continue
        key = (r["gamma"], r["f_star"], r["depth"], r["stiffness"])
        groups.setdefault(key, []).append(r)

    fits = []
    for (g, f, d, k), rs in sorted(groups.items()):
        rs = sorted(rs, key=lambda r: r["steps_per_contact"])
        ns = [r["steps_per_contact"] for r in rs]
        entry = dict(gamma=g, f_star=f, depth=d, stiffness=k, steps=ns,
                     cycles=[r["cycles"] for r in rs],
                     net=[r["net_residual"] for r in rs],
                     worst_cycle=[r["worst_cycle_abs"] for r in rs],
                     cpu_per_cycle=[r["cpu_per_cycle"] for r in rs])
        if len(set(ns)) >= 2:
            c_slope, c_amp = fit(ns, entry["cpu_per_cycle"])
            entry["cpu_exponent"] = c_slope
            for name, ys in (("net", [abs(v) for v in entry["net"]]),
                             ("worst_cycle", entry["worst_cycle"])):
                slope, amp = fit(ns, ys)
                e = dict(exponent=-slope)
                if slope < 0:
                    n_needed = (TARGET / amp) ** (1.0 / slope)
                    cpu = c_amp * n_needed ** c_slope
                    e.update(steps_for_1e8=n_needed, cpu_s_per_cycle_then=cpu,
                             cpu_hours_120_cycles_then=cpu * args.run_cycles / 3600)
                else:
                    e.update(steps_for_1e8=None, note="error does not fall with the step")
                entry[f"fit_{name}"] = e
        fits.append(entry)

    out = dict(experiment_id=args.experiment, tool="tools/tune_scaling.py",
               unit="fraction of the booked energy throughput (plate work plus every dissipation book, springs' included)",
               target=TARGET, runs=rows, fits=fits)
    args.out.write_text(json.dumps(out, indent=1) + "\n")
    for e in fits:
        fn, fw = e.get("fit_net", {}), e.get("fit_worst_cycle", {})
        print(f"G{e['gamma']} f{e['f_star']} d{e['depth']:.0f} k{e['stiffness']:.0e} n{e['steps']} "
              f"net {['%.1e' % v for v in e['net']]} worst {['%.1e' % v for v in e['worst_cycle']]} "
              f"cpu {['%.1f' % v for v in e['cpu_per_cycle']]} | net p={fn.get('exponent', float('nan')):.2f} "
              f"n1e-8={fn.get('steps_for_1e8')} cpuh={fn.get('cpu_hours_120_cycles_then')} | "
              f"worst q={fw.get('exponent', float('nan')):.2f} n1e-8={fw.get('steps_for_1e8')} "
              f"cpuh={fw.get('cpu_hours_120_cycles_then')}")


if __name__ == "__main__":
    main()
