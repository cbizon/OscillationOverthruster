"""Run referee/c_baseline.py from a stored copy of its patched C source.

The referee's c_baseline.py builds the 1998 C code from the benchmark
repository (~/Projects/experiments/balls_56_independent), which exists only on
Chris's Mac.  Every pilot run it made kept its patched, configured source in
``seed-<n>/src`` (artifact A0002, now on Hatteras).  This wrapper loads the
referee's c_baseline.py unchanged and replaces only ``materialize_source``: it
copies the stored source tree (without the built ``grains`` binary and the
``*.orig`` patch backups) instead of copying the port and applying the three
patches.  ``configure`` then rewrites every compile-time parameter in
``main.h`` as usual, so the build differs from the pilot's only in the values
the arguments set (cycles, seed).  The recorded source hashes are the pilot's
(read from its run.json) plus the SHA-256 of the copied tree.

After the run, the 10-block baseline is computed next to the data with the
referee's bulk.py (``--from-cycle 20 --cycles 100 --blocks 10``) and written
to OUTDIR/baseline.json, because the trajectory of a 1020-cycle deep run is
too large to fetch.

    uv run python tools/c_baseline_src.py --src <stored src> --pilot-run-json <run.json> \\
        <c_baseline.py arguments>
"""
import importlib.util
import json
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

HUGE_FLAG = "-DHUGE=0x1.fffffep+127f"
HERE = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / "referee" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    argv = sys.argv[1:]
    src = Path(argv[argv.index("--src") + 1]).resolve()
    pilot = json.loads(Path(argv[argv.index("--pilot-run-json") + 1]).read_text())
    for flag in ("--src", "--pilot-run-json"):
        k = argv.index(flag)
        del argv[k:k + 2]
    cb = load("c_baseline")

    def materialize_source(destination: Path) -> dict:
        shutil.copytree(src, destination,
                        ignore=shutil.ignore_patterns("grains", "*.orig"))
        for path in destination.rglob("*"):
            if path.is_file():
                path.chmod(path.stat().st_mode | stat.S_IWUSR)
        # The stored main.h was already configured once, so DENSIFY is
        # commented out there; configure() expects the port's active line and
        # comments it out itself.  Restore the port's line first.
        header = destination / "main.h"
        text = header.read_text()
        text, count = re.subn(r"^//#define[ \t]+DENSIFY\b(.*)$", r"#define DENSIFY\1",
                              text, count=1, flags=re.MULTILINE)
        if count != 1:
            raise ValueError("stored main.h has no commented DENSIFY line")
        header.write_text(text)
        hashes = dict(pilot["source_hashes"])
        hashes["huge_compile_flag"] = HUGE_FLAG
        hashes["stored_src_tree"] = cb.tree_sha256(destination)
        hashes["stored_src_from"] = str(src)
        return hashes

    cb.materialize_source = materialize_source

    # The 1998 code uses the old SVID constant HUGE as "no event".  The pilot
    # was built with Apple clang, whose math.h defines HUGE as MAXFLOAT (the
    # largest float, 0x1.fffffep+127f); glibc's math.h does not define it in
    # C++ mode, so g++ on Hatteras fails.  Build with HUGE set to the pilot's
    # value on the command line (D0126); the source stays as stored.
    def compile_source(source: Path):
        executable = source / "grains"
        built = subprocess.run(["g++", "-w", "-O2", "-std=gnu++17", HUGE_FLAG,
                                *cb.SOURCE_FILES, "-lm", "-o", str(executable)],
                               cwd=source, text=True, capture_output=True)
        if built.returncode != 0:
            raise RuntimeError(f"C compile failed:\n{built.stdout}{built.stderr}")
        compiler = subprocess.run(["g++", "--version"], check=True,
                                  capture_output=True, text=True).stdout.splitlines()[0]
        return executable, compiler

    cb.compile_source = compile_source
    cb.main(argv)

    outdir = Path(argv[argv.index("--outdir") + 1]).expanduser().resolve()
    summary = json.loads((outdir / "summary.json").read_text())
    seed = summary["selected_seed"]
    if seed is None:
        print("no completed seed; no baseline")
        return
    bulk = load("bulk")
    traj = outdir / f"seed-{seed}" / "trajectory.npz"
    base = bulk.baseline(traj, 20, 100, 10, 2)
    (outdir / "baseline.json").write_text(json.dumps(base, indent=1, default=float) + "\n")
    print("baseline written", outdir / "baseline.json")


if __name__ == "__main__":
    main()
