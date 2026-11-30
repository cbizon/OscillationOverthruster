"""Twelve equal-time-bin means of each bulk quantity for ride runs, to tell a
different steady state from a slow transient.  Reads quantities.npz files
already fetched to tmp/fetch (by tools/ride_bulk_judge.py) and writes JSON.

    uv run python tools/ride_timeseries.py OUT.json LABEL=ARTIFACT ...
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

FETCH = Path("~/Projects/experiments/sequel-data/tmp/fetch").expanduser()
out = {"tool": "tools/ride_timeseries.py", "bins": 12, "runs": {}}
for arg in sys.argv[2:]:
    label, art = arg.split("=")
    path = FETCH / art / "out/run/quantities.npz"
    d = np.load(path)
    idx = np.array_split(np.arange(len(d["time"])), 12)
    out["runs"][label] = {
        "artifact": art, "path_in_artifact": "out/run/quantities.npz",
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "time_range": [float(d["time"].min()), float(d["time"].max())],
        "bin_means": {q: [round(float(d[q][i].mean()), 4) for i in idx]
                      for q in d.files if q not in ("time", "drive_phase", "particle_count")},
    }
Path(sys.argv[1]).write_text(json.dumps(out, indent=1) + "\n")
print("wrote", sys.argv[1])
