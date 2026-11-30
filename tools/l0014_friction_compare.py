"""E0187: period and kink labels of the friction baseline fast pass (E0073,
artifact A0068) matched step for step with friction off (evidence/E0186).

usage: python3 tools/l0014_friction_compare.py PERIOD_DIR
  PERIOD_DIR holds f<f*>-NN.json from tools/l0014_period_all.sh run on A0068.

Steps are matched by f*, Gamma (to 0.001) and branch ('up' = Gamma rising).
The baseline's step folders are step-NNN-g<Gamma>; its branch is read from
the order (Gamma rising from the previous step = up).
Writes evidence/E0187-results.json.
"""
import glob
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from l0014_period_collect import structure, PAT  # noqa: E402


def main(pdir):
    off = json.load(open("evidence/E0186-results.json"))
    offmap = {(lp["f_star"], round(r["gamma"], 3), r["branch"]): r for lp in off["loops"] for r in lp["steps"]}
    loops = []
    for lp in off["loops"]:
        f = lp["f_star"]
        fs = f"{f:.2f}"
        mine = {}
        for p in sorted(glob.glob(f"{pdir}/f{fs}-*.json")):
            mine.update(json.load(open(p)))
        keys = sorted(mine, key=lambda k: int(re.match(r"step-(\d+)", k).group(1)))
        steps, prev = [], None
        for k in keys:
            g = float(re.search(r"-g([\d.]+)$", k).group(1))
            br = "down" if prev is None or g < prev else "up"
            if k == keys[0]:
                br = "start"
            prev = g
            m = mine[k]
            row = {"step": k, "gamma": g, "branch": br}
            if m.get("missing") or m.get("too_short"):
                row["missing"] = True
                steps.append(row)
                continue
            # the box-wavelength test needs the strongest |k| 1..8 mode, which
            # E0186 took from E0169; here recompute it from the stored ring is
            # not possible, so the kink label uses the box-band dominance only
            row.update(m)
            row["structure"] = structure({**m, "k_peak_E0169": 1})
            row["zcm_f2_ratio"] = round(m["zcm_f2"] / m["zcm_f"], 4) if m["zcm_f"] > 0 else None
            o = offmap.get((f, round(g, 3), br if br != "start" else "down"))
            if o:
                row["off"] = {k2: o[k2] for k2 in ("short_var", "short_period", "box_var", "box_period",
                                                   "structure", "zcm_f2_ratio", "shape_short")}
            steps.append(row)
        loops.append({"f_star": f, "steps": steps})

    pred = {}
    # (a)
    a = {}
    for lp in loops:
        if not 0.29 < lp["f_star"] < 0.45:
            continue
        rr = [r for r in lp["steps"] if r.get("branch") == "up" and r["gamma"] >= 3.5 and "off" in r
              and (r["short_var"] >= PAT or r["off"]["short_var"] >= PAT)]
        lower = sum(1 for r in rr if r["short_var"] < r["off"]["short_var"])
        a[f'{lp["f_star"]:.2f}'] = {"matched": len(rr), "friction_lower": lower,
                                    "gamma_max": max((r["gamma"] for r in rr), default=None),
                                    "median_ratio_friction_over_off": (sorted(
                                        r["short_var"] / r["off"]["short_var"] for r in rr)[len(rr) // 2]
                                        if rr else None)}
    tot = sum(v["matched"] for v in a.values())
    low = sum(v["friction_lower"] for v in a.values())
    pred["a"] = {"by_f_star": a, "matched": tot, "friction_lower": low, "falsified": not (low > tot / 2)}
    # (b)
    b = {}
    for lp in loops:
        fs = f'{lp["f_star"]:.2f}'
        up = [r for r in lp["steps"] if r.get("branch") == "up" and not r.get("missing")]
        fr = next((r["gamma"] for r in up if (r["zcm_f2_ratio"] or 0) >= 0.1), None)
        offup = sorted((r for r in off["loops"][[l["f_star"] for l in off["loops"]].index(lp["f_star"])]["steps"]
                        if r["branch"] == "up"), key=lambda r: r["gamma"])
        of = next((r["gamma"] for r in offup if (r["zcm_f2_ratio"] or 0) >= 0.1), None)
        b[fs] = {"friction_first_gamma": fr, "off_first_gamma": of,
                 "friction_highest_up_gamma": max((r["gamma"] for r in up), default=None)}
    both = {k: v for k, v in b.items() if v["friction_first_gamma"] is not None and v["off_first_gamma"] is not None}
    pred["b"] = {"by_f_star": b, "falsified": any(v["friction_first_gamma"] > v["off_first_gamma"]
                                                  for v in both.values())}
    # (c)
    rows = [r for lp in loops if lp["f_star"] > 0.45 for r in lp["steps"]
            if not r.get("missing") and r["gamma"] >= 3.8 and (r["zcm_f2_ratio"] or 0) >= 0.1]
    weak = sum(1 for r in rows if r["short_var"] < PAT)
    pred["c"] = {"steps": len(rows), "weak_pattern_band": weak,
                 "gammas": sorted({(r.get("branch"), r["gamma"]) for r in rows}),
                 "falsified": len(rows) == 0 or weak <= len(rows) / 2}
    summ = {}
    for lp in loops:
        rr = [r for r in lp["steps"] if not r.get("missing")]
        summ[f'{lp["f_star"]:.2f}'] = {
            "steps": len(lp["steps"]), "missing": sum(1 for r in lp["steps"] if r.get("missing")),
            "structure": dict(Counter(r["structure"] for r in rr)),
            "short_period_patterned": dict(Counter(r["short_period"] for r in rr if r["short_var"] >= PAT)),
        }
    files = sorted(glob.glob(f"{pdir}/f*-*.json")) + sorted(glob.glob(f"{pdir}/f*-*.npz"))
    out = {"experiment": "E0187",
           "what": "tools/l0014_period.py on every stored step of the baseline fast pass with friction (E0073, "
                   "A0068), matched with friction off (E0186). The kink label here uses box-band dominance and "
                   "period only (the whole-box test of D0157 needs the earlier shape run, not done for A0068).",
           "predictions": pred, "summary_by_f_star": summ,
           "tool": {p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
                    for p in ("tools/l0014_period.py", "tools/l0014_friction_compare.py")},
           "data_files": [{"path": p.replace(str(Path.home()), "~"), "bytes": Path(p).stat().st_size,
                           "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in files],
           "loops": loops}
    Path("evidence/E0187-results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(pred, indent=1))
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
