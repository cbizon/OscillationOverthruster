"""Pattern label of every stored step of the three 3D fast passes (L0013 phase diagram).

usage: l0013_phase_survey.py OUT_JSON MODEL:FSTAR=LOOPDIR[,LOOPDIR...] ...

For each loop (one model at one f*), the LOOPDIRs are searched in the order
given: a step number is taken from the first folder that has it (so a later
continuation of a loop, which holds a copy of the earlier steps plus new
ones, is given first and the original folder after it).  The step list and
outcomes come from each folder's ramp.jsonl (later lines for the same step
number replace earlier ones); the direction of a step is "start" for step 0,
otherwise "up" or "down" from the sign of the change in Gamma from the step
before.

Each step that has a fields.npz is labelled by tools/pattern_shape.analyse
(last 25 cycles; quarter-cycle phase of largest height variance; power
spectrum over the ring |k| = 1..8; labels squares, stripes, hexagons,
mixed, flat).  Steps that did not complete are labelled from the cycles
they stored, and their outcome is kept.  The script writes, per step:
model, f*, step, Gamma, direction, outcome, cycles run, source folder, and
the classifier's numbers (band variance, k_peak, wavelength, psi2/4/6,
perpendicular ratio, label), plus the SHA-256 and size of the fields file.
Runs next to the data on Hatteras; the output is small JSON.
"""
import hashlib
import json
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pattern_shape import analyse  # noqa: E402


def ramp_rows(d):
    rows = {}
    rj = d / "ramp.jsonl"
    if rj.exists():
        for line in rj.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                rows[int(r["step"])] = r
    return rows


def step_dirs(d):
    out = {}
    for p in d.glob("step-*-g*"):
        if p.is_dir():
            out[int(p.name.split("-")[1])] = p
    return out


def survey_loop(model, f, dirs):
    ramp, sdir, src = {}, {}, {}
    for d in reversed(dirs):          # earlier folders first, later ones override
        for k, r in ramp_rows(d).items():
            ramp[k] = r
        for k, p in step_dirs(d).items():
            sdir[k] = p
            src[k] = str(d)
    rows = []
    prev_g = None
    for k in sorted(set(ramp) | set(sdir)):
        r = ramp.get(k, {})
        p = sdir.get(k)
        g = float(r["gamma"]) if "gamma" in r else float(p.name.split("-g")[1])
        direction = "start" if k == 0 else ("up" if prev_g is not None and g > prev_g + 1e-9
                                            else "down" if prev_g is not None and g < prev_g - 1e-9
                                            else "same")
        prev_g = g
        row = {"model": model, "f_star": f, "step": k, "gamma": g, "direction": direction,
               "outcome": r.get("outcome", "no ramp record"), "cycles": r.get("cycles"),
               "source": src.get(k)}
        fz = p / "fields.npz" if p else None
        if fz is not None and fz.exists():
            try:
                a, _ = analyse(fz, 25)
                a.pop("fields", None)
                row.update(a)
                row["fields_bytes"] = fz.stat().st_size
                row["fields_sha256"] = hashlib.sha256(fz.read_bytes()).hexdigest()
            except Exception as e:  # a truncated file of a stopped step
                row["shape"] = "unreadable"
                row["error"] = f"{type(e).__name__}: {e}"
        else:
            row["shape"] = "no fields"
        rows.append(row)
    return rows


def main(argv):
    out = Path(argv[0])
    res = {"loops": []}
    for item in argv[1:]:
        key, rest = item.split("=", 1)
        model, f = key.split(":")
        dirs = [Path(x) for x in rest.split(",")]
        missing = [str(d) for d in dirs if not d.is_dir()]
        try:
            rows = survey_loop(model, float(f), [d for d in dirs if d.is_dir()])
        except Exception:
            rows = []
            traceback.print_exc()
        res["loops"].append({"model": model, "f_star": float(f), "dirs": [str(d) for d in dirs],
                             "missing_dirs": missing, "steps": rows})
        n = sum(1 for r in rows if r.get("shape") not in ("no fields", "unreadable"))
        print(f"{model} f* {f}: {len(rows)} steps, {n} labelled, missing {missing}", flush=True)
        out.write_text(json.dumps(res, indent=1) + "\n")   # checkpoint after each loop
    out.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
