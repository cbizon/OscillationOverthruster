"""Run the referee's referee/c_baseline.py unchanged, then its 10-block baseline.

For Chris's Mac (host "mac"), where the benchmark repository the referee's
script builds the 1998 C code from exists, and where the Nov 5 pilot
completed.  Unlike tools/c_baseline_src.py (the Hatteras wrapper), nothing in
c_baseline.py is replaced: it copies the port, applies the three patches and
builds with the Mac's compiler, exactly as the referee wrote it.

After the run, the 10-block baseline is computed next to the data with the
referee's bulk.py (from cycle 20, 100 cycles per block, 10 blocks, period 2,
as every baseline of this line) and written to OUTDIR/baseline.json.

    uv run python tools/c_baseline_mac.py <c_baseline.py arguments>
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / "referee" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    argv = sys.argv[1:]
    load("c_baseline").main(argv)
    outdir = Path(argv[argv.index("--outdir") + 1]).expanduser().resolve()
    summary = json.loads((outdir / "summary.json").read_text())
    seed = summary["selected_seed"]
    if seed is None:
        print("no completed seed; no baseline")
        return
    base = load("bulk").baseline(outdir / f"seed-{seed}" / "trajectory.npz", 20, 100, 10, 2)
    (outdir / "baseline.json").write_text(json.dumps(base, indent=1, default=float) + "\n")
    print("baseline written", outdir / "baseline.json")


if __name__ == "__main__":
    main()
