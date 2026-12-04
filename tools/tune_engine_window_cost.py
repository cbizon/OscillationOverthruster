"""L0020: sequel's engine at 60,000 spheres, Gamma 6, f* 0.84: cost per cycle by window.

The engine's summary.json gives only total CPU seconds; its audit.json gives
events per sphere for every cycle. CPU seconds per cycle over a window
(cycles 20 to 120, 60 to 120) are estimated as the whole-run CPU seconds per
cycle times (mean events per sphere per cycle in the window / mean over all
cycles), i.e. assuming CPU time proportional to events. Also reports the
cycle with the most events. Each RUN is SEED=mirror/<EXP>/hatteras-<JOB>.

    uv run --frozen python tools/tune_engine_window_cost.py 1=E0179/hatteras-166757 ... --out evidence/X.json
"""

import argparse
import hashlib
import json
import statistics as st
from pathlib import Path

MIRROR = Path.home() / "Projects/experiments/sequel-data/mirror"
WINDOWS = {"20-120": (20, 120), "60-120": (60, 120)}


def src(p: Path) -> dict:
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rows = []
    for spec in a.runs:
        seed, rel = spec.split("=")
        d = MIRROR / rel / "out/run"
        s = json.loads((d / "summary.json").read_text())
        au = json.loads((d / "audit.json").read_text())
        ev = {c["cycle"]: c["events_per_particle"] for c in au}
        n = s["cycles_completed"]
        all_mean = st.mean(ev[c] for c in range(1, n + 1))
        cpc = s["cpu_seconds"] / n
        peak = max(ev, key=ev.get)
        r = dict(seed=int(seed), source=rel, cycles=n, cpu_seconds_per_cycle_all=cpc,
                 events_per_particle_cycle_all=all_mean,
                 cpu_seconds_per_event_per_particle=cpc / all_mean, peak_cycle=peak, peak_events_per_particle=ev[peak],
                 median_events_per_particle=st.median(ev.values()), windows={},
                 summary=src(d / "summary.json"), audit=src(d / "audit.json"))
        for w, (lo, hi) in WINDOWS.items():
            m = st.mean(ev[c] for c in range(lo, min(hi, n) + 1))
            r["windows"][w] = dict(events_per_particle_cycle=m, est_cpu_seconds_per_cycle=cpc * m / all_mean)
        rows.append(r)
        print(seed, n, f"all {cpc:.1f}", " ".join(f"{w} {v['est_cpu_seconds_per_cycle']:.1f}"
                                                   for w, v in r["windows"].items()),
              f"peak cycle {peak} {ev[peak]:.0f}")
    a.out.write_text(json.dumps(dict(tool="tools/tune_engine_window_cost.py " + " ".join(a.runs),
                                     assumption="CPU time proportional to events within a run", runs=rows),
                                indent=1) + "\n")


if __name__ == "__main__":
    main()
