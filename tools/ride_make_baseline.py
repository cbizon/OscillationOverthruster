"""Write a 10-block baseline.json from an unmodified-engine artifact, the same
call tools/ride_bulk_judge.py makes for E0150 (referee/bulk.py baseline from
cycle 20, 100-cycle blocks, 10 blocks, period 2), so that
tools/ride_window_judge.py can judge against it.

    uv run python tools/ride_make_baseline.py A0142 OUT.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ride_bulk_judge import fetch, load_bulk  # noqa: E402


def main():
    artifact, out = sys.argv[1], Path(sys.argv[2])
    bulk = load_bulk()
    base = bulk.baseline(fetch(artifact), 20, 100, 10, 2)
    base["source_artifact"] = artifact
    out.write_text(json.dumps(base, indent=1, default=float) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main()
