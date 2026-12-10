"""Compare a new pattern survey of one loop with an earlier one, and list the new labels.

usage: uv run python tools/l0015_survey_compare.py OUT NEW_SURVEY OLD_SURVEY [OLD_SURVEY ...]

Steps are matched by step number (the last OLD file holding a step wins). For shared
steps that have a label in both, the label (shape) and band variance must agree. For
every step of NEW: the kind used on the pinned diagram (tools/l0013_phase_diagram.kind:
stopped / missing / flat = not patterned / shape). For each direction, the runs of the
same kind in order of the steps, so where the pattern starts and ends can be read off.
"""
import datetime, hashlib, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from l0013_phase_diagram import kind  # noqa: E402

out, new, olds = sys.argv[1], sys.argv[2], sys.argv[3:]


def ref(p):
    b = pathlib.Path(p).expanduser().read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def steps(p):
    lp = json.load(open(pathlib.Path(p).expanduser()))["loops"]
    assert len(lp) == 1, p
    return lp[0]["f_star"], {r["step"]: r for r in lp[0]["steps"]}


f, N = steps(new)
O = {}
for p in olds:
    fo, s = steps(p)
    assert round(fo, 2) == round(f, 2)
    O.update(s)
shared = agree = 0
differ = []
for k, r in N.items():
    o = O.get(k)
    if o is None or kind(o) == "missing" or kind(r) == "missing" or o.get("shape") in (None, "no fields", "unreadable"):
        continue
    shared += 1
    if o.get("shape") == r.get("shape") and o.get("band_variance") == r.get("band_variance"):
        agree += 1
    else:
        differ.append({"step": k, "gamma": r["gamma"], "old": [o.get("shape"), o.get("band_variance")],
                       "new": [r.get("shape"), r.get("band_variance")]})
newly = [k for k, r in N.items() if kind(r) != "missing" and (k not in O or kind(O[k]) == "missing" or O[k].get("shape") in (None, "no fields", "unreadable"))]
ordered = sorted(N.values(), key=lambda r: r["step"])
top = max(range(len(ordered)), key=lambda i: ordered[i]["gamma"])
runs = {}
for i, r in enumerate(ordered):
    d = r["direction"]
    if d == "down" and i > top:
        d = "back down"
    kd = kind(r)
    lst = runs.setdefault(d, [])
    if lst and lst[-1]["kind"] == kd:
        lst[-1]["to_gamma"] = r["gamma"]
        lst[-1]["steps"] += 1
    else:
        lst.append({"kind": kd, "from_gamma": r["gamma"], "to_gamma": r["gamma"], "steps": 1})
counts = {}
for k in newly:
    kd = kind(N[k])
    counts[kd] = counts.get(kd, 0) + 1
upb = {r["gamma"]: r for r in N.values() if r["direction"] == "up"}
res = {
    "made_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "made_by": "tools/l0015_survey_compare.py",
    "f_star": f, "new": ref(new), "old": [ref(p) for p in olds],
    "steps_in_new": len(N), "shared_labelled_steps": shared, "shared_agree": agree, "differ": differ,
    "newly_labelled_steps": len(newly), "newly_labelled_kinds": counts,
    "newly_labelled": [{"step": k, "gamma": N[k]["gamma"], "kind": kind(N[k]),
                        "band_variance": N[k].get("band_variance"), "wavelength": N[k].get("wavelength"),
                        "cycles_used": N[k].get("cycles_used"),
                        "up_same_gamma": {q: upb.get(N[k]["gamma"], {}).get(q) for q in ("step", "shape", "band_variance", "wavelength")}}
                       for k in sorted(newly)],
    "runs_by_direction": runs,
}
pathlib.Path(out).write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps({k: v for k, v in res.items() if k not in ("newly_labelled", "old", "new")}, indent=1))
