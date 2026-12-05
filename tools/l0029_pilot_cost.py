"""Cost of the grapenuts cost-pilot runs (E0273) from the mirrored job files.

usage: l0029_pilot_cost.py MIRROR_DIR [OUT_JSON]

MIRROR_DIR is sequel-data/mirror/E0273; each hatteras-<job>/out/run holds
summary.json (Gamma, f*, cycles completed, CPU seconds) and audit.json
(events per sphere in every cycle).  Per run: CPU seconds per cycle over the
whole run, events per sphere in each cycle, and the mean of cycles 3 and 4
(cycles 1 and 2 include settling from the start lattice).  Runs without a
summary yet are listed as running with the cycles their audit has.
"""
import json
import sys
from pathlib import Path

rows = []
for d in sorted(Path(sys.argv[1]).glob("hatteras-*")):
    run = d / "out" / "run"
    audit = json.loads((run / "audit.json").read_text()) if (run / "audit.json").exists() else []
    s = json.loads((run / "summary.json").read_text()) if (run / "summary.json").exists() else {}
    ev = [round(r["events_per_particle"], 1) for r in audit]
    row = dict(job=d.name, gamma=s.get("gamma"), f_star=s.get("f_star"),
               outcome=s.get("outcome", "running/no summary"), cycles=s.get("cycles_completed", len(audit)),
               cpu_seconds=s.get("cpu_seconds"), events_per_sphere_by_cycle=ev,
               events_per_sphere_cycles_3_4=(sum(ev[2:4]) / 2 if len(ev) >= 4 else None),
               slow_episodes=len(s.get("slow_episodes", [])))
    if s.get("cpu_seconds") and s.get("cycles_completed"):
        row["cpu_seconds_per_cycle"] = s["cpu_seconds"] / s["cycles_completed"]
    rows.append(row)
rows.sort(key=lambda r: (r["f_star"] or 9, r["gamma"] or 99))
for r in rows:
    print(r["job"], r["f_star"], r["gamma"], r["outcome"], r["cycles"],
          "%.0f s/cycle" % r["cpu_seconds_per_cycle"] if "cpu_seconds_per_cycle" in r else "-",
          r["events_per_sphere_by_cycle"])
if len(sys.argv) > 2:
    Path(sys.argv[2]).write_text(json.dumps(dict(experiment_id="E0273", source=sys.argv[1], runs=rows),
                                            indent=1) + "\n")
