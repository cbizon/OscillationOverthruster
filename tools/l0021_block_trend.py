"""Trend of the 50-cycle pattern amplitude over the Gamma 3.0 stage of a jump
test (E0188, E0219), from each job's step-001-g3.0/blocks.json.

usage: l0021_block_trend.py OUT.json SEED=BLOCKS_JSON[@ARTIFACT] [...]

Per seed: number of blocks, mean of the first and last ten blocks, the
least-squares slope (amplitude per 1000 cycles) over all blocks, and mean and
standard deviation from cycle 500 on. Records path, size and SHA-256 of each
blocks file.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np


def main(argv):
    out = Path(argv[0])
    res = {"tool": "tools/l0021_block_trend.py", "seeds": {}}
    for arg in argv[1:]:
        seed, rest = arg.split("=", 1)
        path, _, art = rest.partition("@")
        raw = Path(path).read_bytes()
        a = np.array(json.loads(raw)["amplitude"], float)
        c = np.arange(len(a)) * 50
        res["seeds"][seed] = {
            "blocks_file": path, "artifact": art or None, "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "blocks": len(a), "cycles": int(len(a) * 50),
            "first10_mean": round(float(a[:10].mean()), 3),
            "last10_mean": round(float(a[-10:].mean()), 3),
            "slope_per_1000_cycles": round(float(np.polyfit(c, a, 1)[0] * 1000), 4),
            "from500_mean": round(float(a[10:].mean()), 3),
            "from500_sd": round(float(a[10:].std()), 3),
        }
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res["seeds"], indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
