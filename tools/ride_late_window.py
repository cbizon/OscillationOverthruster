"""Mean horizontal kinetic energy of each judged run over a later window, from
the 10-cycle bins that tools/ride_window_judge.py wrote, in baseline block
standard deviations.  Answers the Nov 30 checker's request for the cycles
40-120 figure of E0172 (does a run's failure come from a start-up transient?).

    uv run python tools/ride_late_window.py RESULTS.json FROM TO BASELINE_JSON OUT.json

Bins are equal-weight 10-cycle means (the bins hold near-equal sample counts,
so this is close to, not identical with, a sample mean over the window).
"""
import hashlib
import json
import sys
from pathlib import Path

res, a, b, base, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4]), Path(sys.argv[5])
d = json.loads(Path(res).read_text())
q = json.loads(base.read_text())["quantities"]["ke_horizontal"]
rows = []
for r in d["runs"]:
    bins = r.get("ke_horizontal_by_10_cycles", {})
    v = [bins[str(c)] for c in range(a, b, 10) if str(c) in bins]
    m = sum(v) / len(v)
    rows.append(dict(job=r["job"], artifact=r["artifact"], window=[a, b], bins_used=len(v),
                     ke_horizontal_mean=round(m, 4),
                     sigmas_vs_baseline=round((m - q["mean"]) / q["sd"], 2)))
    print(rows[-1])
out.write_text(json.dumps(dict(source=res, source_sha256=hashlib.sha256(Path(res).read_bytes()).hexdigest(),
                               baseline=str(base), baseline_sha256=hashlib.sha256(base.read_bytes()).hexdigest(),
                               baseline_mean=q["mean"], baseline_block_sd=q["sd"],
                               tool="tools/ride_late_window.py", runs=rows), indent=1) + "\n")
