"""L0020: survival and cost of finished Hatteras jobs, from their mirrored summary.json.

Each JOB argument is EXPERIMENT:JOB_ID:ARTIFACT. Reads
sequel-data/mirror/<EXPERIMENT>/hatteras-<JOB_ID>/out/run/summary.json and
writes one row per job (code, stiffness, kicks, condition, seed, outcome,
cycles, slow episodes, worst energy residual, energy gains, events per sphere
per cycle, CPU seconds and CPU seconds per cycle) plus the source file's path,
size and SHA-256.

    uv run --frozen python tools/tune_collect_jobs.py E0213:167375:A0845 ... --out evidence/X.json
"""

import argparse
import hashlib
import json
from pathlib import Path

MIRROR = Path.home() / "Projects/experiments/sequel-data/mirror"


def row(spec: str) -> dict:
    exp, job, art = spec.split(":")
    p = MIRROR / exp / f"hatteras-{job}" / "out/run/summary.json"
    raw = p.read_bytes()
    s = json.loads(raw)
    c = s.get("contact") or {}
    grapenuts = "stiffness" in c
    cyc = s["cycles_completed"]
    soft = s.get("soft") or {}
    return dict(
        experiment=exp, job=f"hatteras-{job}", artifact=art,
        code="grapenuts" if grapenuts else "engine",
        stiffness=c.get("stiffness"), kicks=c.get("steps_per_contact"),
        dim=s.get("dim"), particle_count=s.get("particle_count"), width=s.get("width"),
        depth=s.get("depth"), gamma=s["gamma"], f_star=s["f_star"], seed=s["seed"],
        outcome=s["outcome"], cycles_completed=cyc,
        slow_episodes=len(s.get("slow_episodes") or []),
        worst_energy_residual=s.get("worst_energy_residual"),
        energy_gains=s.get("energy_gains"),
        max_pair_overlap=soft.get("max_pair_overlap"),
        events_per_particle_cycle=s.get("events_per_particle_cycle"),
        cpu_seconds=s["cpu_seconds"],
        cpu_seconds_per_cycle=s["cpu_seconds"] / cyc if cyc else None,
        source=dict(path=str(p), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest()),
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jobs", nargs="+")
    ap.add_argument("--note", default="")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    out = dict(tool="tools/tune_collect_jobs.py " + " ".join(a.jobs), note=a.note,
               runs=[row(j) for j in a.jobs])
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    for r in out["runs"]:
        print(r["job"], r["code"], r["stiffness"], r["kicks"], r["particle_count"], r["gamma"],
              r["f_star"], r["depth"], r["seed"], r["outcome"], r["cycles_completed"],
              r["slow_episodes"], round(r["cpu_seconds_per_cycle"], 1))


if __name__ == "__main__":
    main()
