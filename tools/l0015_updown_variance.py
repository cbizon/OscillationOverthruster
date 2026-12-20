"""Band variance going up and coming down, Gamma by Gamma, for one nudge loop.

usage: uv run python tools/l0015_updown_variance.py OUT SURVEY [SURVEY ...] [-- T1 T2 ...]

Answers the checker's Dec 20 finding 2 for L0015. Surveys of one loop are merged by step
number (a later file wins, as in tools/l0015_survey_compare.py). The loop is: an opening
descent from the start (steps before the lowest Gamma), the way up (to the highest Gamma),
the way down (after the highest Gamma). For every Gamma reached both on the way up and on
the way down, the band variance (square sphere diameters; the pinned diagram calls a step
patterned at 0.15 or more) and the shape label of each, and down minus up. For each
threshold T (default 0.15 and 0.5, D0131's check), the runs of consecutive readable steps at
or above T on each way, as [lowest, highest] Gamma (steps without snapshots are skipped, so a
run's top is the last readable step).
"""
import datetime
import hashlib
import json
import pathlib
import sys


def ref(p):
    b = pathlib.Path(p).expanduser().read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def runs(rows, t):
    """Runs of consecutive readable steps (in Gamma) at or above t, as [lowest, highest] Gamma."""
    rs = sorted((r for r in rows if r["band_variance"] is not None), key=lambda r: r["gamma"])
    out, cur = [], None
    for r in rs:
        if r["band_variance"] >= t:
            cur = [r["gamma"], r["gamma"]] if cur is None else [cur[0], r["gamma"]]
        elif cur is not None:
            out.append(cur)
            cur = None
    if cur is not None:
        out.append(cur)
    return out


def main(out, paths, thresholds):
    st = {}
    f = None
    for p in paths:
        lp = json.load(open(pathlib.Path(p).expanduser()))["loops"]
        assert len(lp) == 1, p
        f = lp[0]["f_star"]
        for r in lp[0]["steps"]:
            st[r["step"]] = r
    steps = [st[k] for k in sorted(st)]
    g = [round(r["gamma"], 4) for r in steps]
    i_lo = min(range(len(g)), key=lambda i: (g[i], i))
    i_hi = max(range(len(g)), key=lambda i: (g[i], -i))
    up = [r for r in steps[i_lo:i_hi + 1]]
    down = [r for r in steps[i_hi + 1:]]

    def row(r):
        bv = r.get("band_variance")
        return {"step": r["step"], "gamma": round(r["gamma"], 4), "outcome": r.get("outcome"),
                "band_variance": round(bv, 4) if bv is not None else None, "shape": r.get("shape")}

    U = {round(r["gamma"], 4): row(r) for r in up}
    D = {round(r["gamma"], 4): row(r) for r in down}
    pairs = []
    for gm in sorted(set(U) & set(D)):
        u, d = U[gm], D[gm]
        diff = (round(d["band_variance"] - u["band_variance"], 4)
                if u["band_variance"] is not None and d["band_variance"] is not None else None)
        pairs.append({"gamma": gm, "up": u, "down": d, "down_minus_up": diff})
    both = [p for p in pairs if p["down_minus_up"] is not None]
    edges = {str(t): {"up_runs_at_or_above": runs(list(U.values()), t),
                      "down_runs_at_or_above": runs(list(D.values()), t)} for t in thresholds}
    res = {"made_by": "tools/l0015_updown_variance.py",
           "made_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "f_star": f, "surveys": [ref(p) for p in paths],
           "loop": {"opening_descent_steps": i_lo, "lowest_gamma": g[i_lo], "lowest_step": steps[i_lo]["step"],
                    "highest_gamma": g[i_hi], "highest_step": steps[i_hi]["step"],
                    "up_steps": len(up), "down_steps": len(down)},
           "gammas_both_ways": len(pairs), "gammas_both_ways_readable": len(both),
           "edges_by_threshold": edges,
           "pairs": pairs}
    pathlib.Path(out).write_text(json.dumps(res, indent=1) + "\n")
    print(f, res["loop"], edges)
    for p in both:
        print(p["gamma"], p["up"]["band_variance"], p["up"]["shape"], p["down"]["band_variance"], p["down"]["shape"],
              p["down_minus_up"])


if __name__ == "__main__":
    a = sys.argv[2:]
    th = [0.15, 0.5]
    if "--" in a:
        i = a.index("--")
        th = [float(x) for x in a[i + 1:]]
        a = a[:i]
    main(sys.argv[1], a, th)
