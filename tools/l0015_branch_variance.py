"""Band variance of one nudge loop's way up and way down, step by step, from a
survey file (tools/l0013_phase_survey.py output), with where the patterned
cut-off would put each branch's lower edge for several cut-offs.

Usage: uv run python tools/l0015_branch_variance.py OUT SURVEY.json [GMIN GMAX]
"""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone


def main():
    out, survey = sys.argv[1], sys.argv[2]
    gmin = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
    gmax = float(sys.argv[4]) if len(sys.argv) > 4 else 4.5
    raw = open(survey, "rb").read()
    loop = json.loads(raw)["loops"][0]
    branch = {"up": {}, "down": {}}

    def index(s):
        st = s["step"]
        return st if isinstance(st, int) else int(str(st).split("-")[1])

    # The way down is only the steps after the top of the loop; the opening
    # descent from the start Gamma (before the way up) is also labelled "down".
    top = max(loop["steps"], key=lambda s: (s["gamma"], -index(s)))
    for s in loop["steps"]:
        d = s.get("direction")
        if d not in branch or s.get("band_variance") is None:
            continue
        if d == "down" and index(s) < index(top):
            continue
        g = round(s["gamma"], 2)
        if not gmin - 1e-9 <= g <= gmax + 1e-9:
            continue
        branch[d][g] = {
            "step": s["step"],
            "band_variance": s["band_variance"],
            "wavelength": s.get("wavelength"),
            "psi4": s.get("psi4"),
            "shape": s.get("shape"),
            "cycles_used": s.get("cycles_used"),
        }
    gammas = sorted(set(branch["up"]) | set(branch["down"]))
    rows = []
    for g in gammas:
        u, dn = branch["up"].get(g), branch["down"].get(g)
        row = {"gamma": g, "up": u, "down": dn}
        if u and dn and u["band_variance"] > 0:
            row["down_over_up"] = round(dn["band_variance"] / u["band_variance"], 3)
        rows.append(row)

    def edge(d, cut):
        # lowest Gamma at or above which every step up to 3.95 is patterned
        gs = sorted(g for g in branch[d] if g <= 3.95)
        e = None
        for g in reversed(gs):
            if branch[d][g]["band_variance"] >= cut:
                e = g
            else:
                break
        return e

    cuts = [0.10, 0.12, 0.14, 0.15, 0.16, 0.18, 0.20]
    edges = [{"cut": c, "up_lowest_patterned": edge("up", c),
              "down_lowest_patterned": edge("down", c)} for c in cuts]
    ratios = [r["down_over_up"] for r in rows
              if "down_over_up" in r and 3.15 - 1e-9 <= r["gamma"] <= 3.95 + 1e-9]
    ratios.sort()
    res = {
        "made_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "made_by": "tools/l0015_branch_variance.py",
        "survey": {"path": os.path.abspath(survey), "bytes": len(raw),
                   "sha256": hashlib.sha256(raw).hexdigest()},
        "f_star": loop["f_star"],
        "what": ("band variance (height variation at pattern wavelengths, the "
                 "survey's measure) of each step on the way up and the way down, "
                 "Gamma %.2f to %.2f; lowest edge of the patterned range for "
                 "several cut-offs (program cut-off 0.15)" % (gmin, gmax)),
        "edges_by_cutoff": edges,
        "down_over_up_3.15_to_3.95": {
            "n": len(ratios), "min": ratios[0] if ratios else None,
            "median": ratios[len(ratios) // 2] if ratios else None,
            "max": ratios[-1] if ratios else None},
        "rows": rows,
    }
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    for e in edges:
        print(e)
    print(res["down_over_up_3.15_to_3.95"])
    for r in rows:
        u, dn = r["up"], r["down"]
        print(r["gamma"],
              u and (u["band_variance"], u["wavelength"], u["psi4"], u["shape"]),
              dn and (dn["band_variance"], dn["wavelength"], dn["psi4"], dn["shape"]),
              r.get("down_over_up"))


if __name__ == "__main__":
    main()
