"""Merge E0167 survey JSONs (one per job part) and count what E0167 is judged by.

Usage: python tools/l0013_survey_summary.py [--loops] OUT.json SURVEY.json [SURVEY.json ...]

Writes OUT.json with: the source files (path, size, SHA-256), the merged loops (with --loops,
for tools/l0013_phase_diagram.py),
and per model and f*: number of steps, outcomes, the smallest Gamma on the way
up (start step included) with band variance >= 0.15 D^2 and >= 0.5 D^2 that
follows at least one flat step (band variance below the threshold) in the loop's
own history; a loop with no flat step before its first patterned step on the
way up is "patterned_throughout" and has no onset; the loop's path (start Gamma
and the Gamma where each leg of steps in one direction begins); and
the pattern labels of patterned steps. Prediction counts that need a model not
present are left out ("missing_models").
"""
import hashlib
import json
import os
import sys
from collections import Counter

THRESHOLDS = (0.15, 0.5)
UP = ("up", "start")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def bv(s):
    return s.get("band_variance") or 0.0


def main(out, paths, with_loops=False):
    sources, loops = [], []
    for p in paths:
        sources.append({"path": os.path.abspath(p), "bytes": os.path.getsize(p), "sha256": sha256(p)})
        loops += json.load(open(p))["loops"]
    keys = [(l["model"], l["f_star"]) for l in loops]
    assert len(keys) == len(set(keys)), "overlapping model/f* keys"
    per = []
    for l in sorted(loops, key=lambda l: (l["model"], l["f_star"])):
        st = sorted(l["steps"], key=lambda s: s["step"])
        path = []
        for s in st:
            if not path or path[-1][0] != s["direction"]:
                path.append([s["direction"], s["gamma"]])
        row = {"model": l["model"], "f_star": l["f_star"], "steps": len(st), "path": path,
               "outcomes": dict(Counter(s["outcome"] for s in st)),
               "missing_dirs": l.get("missing_dirs", [])}
        for th in THRESHOLDS:
            onset, throughout, seen_flat = None, False, False
            for s in st:
                if s["outcome"] == "completed" and bv(s) < th:
                    seen_flat = True
                if s["direction"] in UP and bv(s) >= th:
                    if seen_flat:
                        onset = s["gamma"] if onset is None else min(onset, s["gamma"])
                    elif onset is None:
                        throughout = True
            row[f"onset_up_{th}"] = onset
            row[f"patterned_throughout_{th}"] = throughout and onset is None
            row[f"labels_{th}"] = dict(Counter(s["shape"] for s in st if bv(s) >= th))
        per.append(row)
    models = {l["model"] for l in loops}
    res = {"experiment_id": "E0167", "sources": sources, "per_loop": per,
           "missing_models": sorted({"mu0", "nudge", "baseline"} - models)}
    for th in THRESHOLDS:
        p = {}
        # (i) friction models patterned on the way up below Gamma 3.0, f* 0.30-0.84
        for m in ("nudge", "baseline"):
            if m in models:
                rows = [r for r in per if r["model"] == m and 0.295 <= r["f_star"] <= 0.845]
                below = lambda r: r[f"onset_up_{th}"] is not None and r[f"onset_up_{th}"] < 3.0 - 1e-9
                thr = lambda r: r[f"patterned_throughout_{th}"]
                p[f"i_{m}"] = {"loops": len(rows),
                               "onset_below_3.0": sum(1 for r in rows if below(r)),
                               "patterned_throughout": [r["f_star"] for r in rows if thr(r)],
                               "fails": [r["f_star"] for r in rows if not (below(r) or thr(r))]}
        # (ii) nudge vs baseline label agreement
        if {"nudge", "baseline"} <= models:
            idx = {}
            for l in loops:
                for s in l["steps"]:
                    if bv(s) >= th and s["shape"] not in ("mixed", "flat"):
                        idx[(l["model"], l["f_star"], round(s["gamma"], 3), s["direction"])] = s["shape"]
            pairs = [(v, idx.get(("baseline",) + k[1:])) for k, v in idx.items() if k[0] == "nudge"]
            pairs = [(a, b) for a, b in pairs if b is not None]
            p["ii"] = {"matched": len(pairs), "agree": sum(a == b for a, b in pairs),
                       "fraction": (sum(a == b for a, b in pairs) / len(pairs)) if pairs else None}
        # (iii) friction off, f* 0.50-0.84, way up below Gamma 3.5
        if "mu0" in models:
            n = 0
            for l in loops:
                if l["model"] == "mu0" and 0.495 <= l["f_star"] <= 0.845:
                    n += sum(1 for s in l["steps"] if s["direction"] in UP and s["gamma"] < 3.5 - 1e-9 and bv(s) >= th)
            p["iii_patterned_steps"] = n
        res[f"predictions_{th}"] = p
    if with_loops:
        res["loops"] = loops
    json.dump(res, open(out, "w"), indent=1)
    for r in per:
        print(r["model"], r["f_star"], r["steps"], r["onset_up_0.15"], r["onset_up_0.5"])
    for th in THRESHOLDS:
        print(th, res[f"predictions_{th}"])


if __name__ == "__main__":
    a = sys.argv[1:]
    wl = "--loops" in a
    a = [x for x in a if x != "--loops"]
    main(a[0], a[1:], wl)
