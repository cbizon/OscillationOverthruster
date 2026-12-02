"""Collect E0221's (ride v2.4) or E0222's (ride v2.5) local runs into
evidence/<EXP>-results.json.

For every run folder runs/<EXP>/<nz|b><X>_g<G>_f<F>_d<D>/ (X: the capture
threshold for E0221, the cluster-bounce switch for E0222) it reads summary.json
(outcome, cycles, audit), counters.json if the run ended (else the last line
of counters_by_cycle.jsonl), and records size and SHA-256 of summary.json and
quantities.npz.  Also records every trace (trace_*/loop_trace.json): the
cycle reached, the freeze time (null if it did not freeze) and its first
events.

    python3 tools/e0221_collect.py E0221|E0222
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

EXP = sys.argv[1]
R = Path.home() / "Projects/experiments/sequel-data/runs" / EXP
OUT = Path(__file__).resolve().parent.parent / f"evidence/{EXP}-results.json"


def filerec(p):
    if not p.exists():
        return None
    return dict(path=str(p), bytes=p.stat().st_size,
                sha256=hashlib.sha256(p.read_bytes()).hexdigest())


runs = {}
for d in sorted(R.iterdir()):
    m = re.fullmatch(r"(nz|b)([0-9.]+)_g([0-9.]+)_f([0-9.]+)_d([0-9.]+)", d.name)
    if not m or not d.is_dir():
        continue
    rec = {"capture_nz" if m[1] == "nz" else "cluster_bounce": float(m[2]),
           "gamma": float(m[3]), "f_star": float(m[4]), "depth": float(m[5])}
    s = d / "summary.json"
    if s.exists():
        sj = json.loads(s.read_text())
        rec.update({k: sj.get(k) for k in (
            "outcome", "cycles_completed", "worst_energy_residual", "energy_gains",
            "cpu_seconds")})
        rec["engine_commit"] = sj["engine"]["commit"]
        rec["audit_failures"] = len(sj.get("audit_failures", []))
        rec["slow_episodes"] = len(sj.get("slow_episodes", []))
        if sj.get("slow_episodes"):
            rec["last_slow_episode"] = sj["slow_episodes"][-1]
    c = d / "counters.json"
    if c.exists():
        cnt = json.loads(c.read_text())["counters"]
        rec["counters_from"] = "counters.json (run ended)"
    else:
        lines = (d / "counters_by_cycle.jsonl").read_text().splitlines()
        cnt = json.loads(lines[-1])["counters"] if lines else {}
        rec["counters_from"] = "last line of counters_by_cycle.jsonl (run not ended)"
    rec["counters"] = {k: cnt.get(k) for k in (
        "C_EVENTS", "C_PP", "C_TINYPP", "C_CAPTURE", "C_SCAPTURE", "C_CASCADE",
        "C_RELEASE", "C_ROOTIT", "C_BOUNCE")}
    rec["files"] = [filerec(d / "summary.json"), filerec(d / "quantities.npz")]
    if EXP == "E0222":
        # first cycle whose counters differ from v2.4's run of the same
        # condition (E0221, threshold 0.5), C_BOUNCE left out
        ref = R.parent / "E0221" / ("nz0.5_" + d.name.split("_", 1)[1]) / "counters_by_cycle.jsonl"
        a = [json.loads(x)["counters"] for x in (d / "counters_by_cycle.jsonl").read_text().splitlines()]
        b = [json.loads(x)["counters"] for x in ref.read_text().splitlines()] if ref.exists() else []
        first = None
        for k in range(min(len(a), len(b))):
            # slot 25 is unnamed ("c25") in v2.4 and C_BOUNCE in v2.5
            if ({q: v for q, v in a[k].items() if q != "C_BOUNCE"}
                    != {q: v for q, v in b[k].items() if q != "c25"}):
                first = k + 1
                break
        rec["first_cycle_differing_from_v24"] = first
        rec["first_cycle_with_bounce"] = next((k + 1 for k, c in enumerate(a) if c.get("C_BOUNCE", 0) > 0), None)
        rec["v24_cycles_compared"] = len(b)
    runs[d.name] = rec

traces = {}
for p in sorted(R.glob("trace_*/loop_trace.json")):
    name = p.parent.name
    if p.exists():
        t = json.loads(p.read_text())
        traces[name] = dict(
            cycle_reached=t["cycle"], frozen_time=t["frozen_time"],
            spheres_that_changed_state=t["spheres_that_changed_state"],
            first_events=t["events"][:3], file=filerec(p))

at = subprocess.check_output(["date", "-u", "+%FT%TZ"]).decode().strip()
OUT.write_text(json.dumps(dict(experiment_id=EXP, at=at, tool="tools/e0221_collect.py",
                               host="local (Linux; trajectories differ from Hatteras)",
                               runs=runs, traces=traces), indent=1) + "\n")
print(OUT)
