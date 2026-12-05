"""Per-step table of one ramp loop folder: Gamma, direction, outcome, cycles, CPU hours.

Usage: python3 tools/l0015_step_costs.py OUT.json LOOP_DIR [--from-step N] [--note TEXT]

Reads each step-*/summary.json (rewritten at every cycle end by tools/ramp.py),
records the summary's path, size and SHA-256, and writes OUT.json.
Direction is inferred from the Gamma sequence (up if above the previous step's Gamma).
"""
import argparse
import datetime as dt
import glob
import hashlib
import json
import os


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("loop_dir")
    ap.add_argument("--from-step", type=int, default=0)
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    rows, prev = [], None
    for s in sorted(p for p in glob.glob(os.path.join(a.loop_dir, "step-*")) if os.path.isdir(p)):
        name = os.path.basename(s)
        idx = int(name.split("-")[1])
        f = os.path.join(s, "summary.json")
        if not os.path.exists(f):
            continue
        raw = open(f, "rb").read()
        d = json.loads(raw)
        g = float(name.split("-g")[1])
        direction = None if prev is None else ("up" if g > prev else "down")
        prev = g
        if idx < a.from_step:
            continue
        cpu = d.get("cpu_seconds")
        rows.append({
            "step": name, "gamma": g, "direction": direction,
            "outcome": d.get("outcome"),
            "cycles_completed": d.get("cycles_completed"),
            "cpu_hours": round(cpu / 3600, 3) if cpu is not None else d.get("cpu_hours"),
            "energy_gains": d.get("energy_gains", 0),
            "audit_failures": d.get("audit_failures", 0),
            "summary_file": {"path": f, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()},
        })
    out = {"at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "loop_dir": a.loop_dir, "note": a.note, "steps": rows}
    json.dump(out, open(a.out, "w"), indent=1)
    for r in rows:
        print(r["step"], r["direction"], r["outcome"], r["cycles_completed"], r["cpu_hours"])


if __name__ == "__main__":
    main()
