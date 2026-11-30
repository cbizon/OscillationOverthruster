"""Pattern shape and outcome of every step of the baseline fast-pass loops (E0073).

usage: l0016_step_survey.py OUT_JSON ROOT

ROOT holds the loop folders (any depth): each loop folder has ramp.jsonl and
step-NNN-gG/ folders written by tools/ramp.py with field_recorder.py.  The
E0073 loops start at Gamma 3.0, go down to where a step does not finish (the
floor), then go up until a step does not finish.  For every step in ramp.jsonl
this records Gamma, branch ("start", "down" or "up", from the order of the
Gammas), the outcome and cycles completed (from ramp.jsonl), the engine commit
and run settings (from the step's summary.json), and for completed steps with
a fields.npz the pattern numbers of tools/pattern_shape.analyse over the last
25 cycles (shape label, band variance, k_peak, wavelength, psi2/4/6,
perpendicular ratio), with the fields file's size and SHA-256.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pattern_shape import analyse  # noqa: E402

KEEP = ("shape", "band_variance", "k_peak", "wavelength", "psi2", "psi4", "psi6",
        "ortho_ratio", "phase_quarter", "cycles_used")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def survey(loop):
    rows = [json.loads(x) for x in open(loop / "ramp.jsonl") if x.strip()]
    out, prev, settings = [], None, None
    for r in rows:
        g = r["gamma"]
        branch = "start" if prev is None else ("down" if g < prev else "up")
        prev = g
        d = loop / f"step-{r['step']:03d}-g{g}"
        rec = {"step": r["step"], "gamma": g, "branch": branch, "outcome": r["outcome"],
               "cycles": r["cycles"], "cpu_seconds": round(r["cpu_seconds"], 1),
               "audit_failures": r.get("audit_failures")}
        sp = d / "summary.json"
        if sp.exists():
            s = json.load(open(sp))
            if settings is None:
                settings = {k: s.get(k) for k in ("dim", "f_star", "particle_count", "width",
                                                  "depth", "seed")}
                settings["engine_commit"] = s.get("engine", {}).get("commit")
                settings["engine_branch"] = s.get("engine", {}).get("branch")
        fp = d / "fields.npz"
        if r["outcome"] == "completed" and fp.exists():
            try:
                a, _ = analyse(fp, 25)
                rec.update({k: a[k] for k in KEEP})
                rec["fields_bytes"] = fp.stat().st_size
                rec["fields_sha256"] = sha(fp)
            except Exception as e:  # recorded, not hidden
                rec["analysis_error"] = repr(e)
        out.append(rec)
    return {"loop": loop.name, "settings": settings, "steps": out}


def main(out, root):
    loops = sorted({p.parent for p in Path(root).rglob("ramp.jsonl")}, key=lambda p: p.name)
    res = {"source_root": str(root), "loops": []}
    for lp in loops:
        s = survey(lp)
        res["loops"].append(s)
        n = sum(1 for x in s["steps"] if "shape" in x)
        print(lp.name, len(s["steps"]), "steps,", n, "labelled", flush=True)
    Path(out).write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
