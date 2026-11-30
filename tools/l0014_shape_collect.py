"""E0169: merge the pattern shape labels of every fast-pass step (friction off)
with the per-step amplitudes already in evidence/E0060-results.json, check the
registered predictions, and write evidence/E0169-results.json.

usage: python3 tools/l0014_shape_collect.py SHAPE_DIR
  SHAPE_DIR holds f<f*>-NN.json from tools/l0014_shape_all.sh.
"""
import glob
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

PATTERNED = 0.05   # band variance (D^2) counted as patterned, as in E0144
FREQS = ["0.27", "0.30", "0.33", "0.38", "0.44", "0.50", "0.57", "0.65", "0.74", "0.84"]


def main(shape_dir):
    e60 = json.load(open("evidence/E0060-results.json"))
    e144 = json.load(open("evidence/E0144-results.json"))
    manifest = {}
    for line in open("ledger/manifests/A0057-2.tsv"):
        sha, size, path = line.rstrip("\n").split("\t")
        manifest[path] = (sha, int(size))
    loops = []
    files = []
    for fs in FREQS:
        f = float(fs)
        lab = {}
        for p in sorted(glob.glob(f"{shape_dir}/f{fs}-*.json")):
            lab.update(json.load(open(p)))
            files.append(p)
        loop = next(l for l in e60["loops"] if abs(l["f_star"] - f) < 1e-9)
        rows = []
        for st in loop["steps"]:
            g = f'{st["gamma"]:.2f}'.rstrip("0")
            name = f'step-{st["step"]:03d}-g{g}{"0" if g.endswith(".") else ""}'
            r = lab.get(name)
            if r is None:
                raise SystemExit(f"f* {fs}: no label for {name}")
            rel = f"mu0-3d-f{fs}/{name}/fields.npz"
            rows.append({
                "step": st["step"], "gamma": st["gamma"], "branch": st["direction"],
                "outcome": st["outcome"], "A": st["A"], "A_all": st["A_all"],
                "shape": r["shape"], "band_variance": r["band_variance"],
                "patterned": r["band_variance"] >= PATTERNED,
                "k_peak": r["k_peak"], "wavelength": r["wavelength"],
                "psi2": r["psi2"], "psi4": r["psi4"], "psi6": r["psi6"],
                "ortho_ratio": r["ortho_ratio"],
                "fields": "A0057:" + rel, "fields_sha256": manifest[rel][0],
            })
        if len(rows) != len(lab):
            raise SystemExit(f"f* {fs}: {len(lab)} labels for {len(rows)} steps")
        loops.append({"f_star": f, "steps_labelled": len(rows), "steps": rows})

    # (a) consistency with E0144
    checked, mismatches = 0, []
    for fs, rows144 in e144.items():
        f = float(fs[1:])
        lp = next(l for l in loops if abs(l["f_star"] - f) < 1e-9)
        by = {(r["step"]): r for r in lp["steps"]}
        for r in rows144:
            checked += 1
            mine = by[r["step"]]
            if mine["shape"] != r["shape"] or abs(mine["band_variance"] - r["band_variance"]) > 1e-9:
                mismatches.append({"f_star": f, "step": r["step"], "E0144": r["shape"], "E0169": mine["shape"]})

    # (b) stripes at f* 0.50-0.84 from onset to Gamma 3.5, per branch
    def window(lp, branch, gmax):
        rows = [r for r in lp["steps"] if r["branch"] == branch and r["gamma"] <= gmax + 1e-9]
        pat = [r for r in rows if r["patterned"]]
        return Counter(r["shape"] for r in pat), len(pat)

    pred_b = {}
    for lp in loops:
        if lp["f_star"] < 0.495:
            continue
        for br in ("up", "down"):
            c, n = window(lp, br, 3.5)
            pred_b[f'{lp["f_star"]:.2f} {br}'] = {"patterned": n, "labels": dict(c),
                                                  "stripes_share": round(c["stripes"] / n, 3) if n else None}
    b_fail = [k for k, v in pred_b.items() if v["patterned"] and v["stripes_share"] < 0.5]

    pred_c = {}
    for lp in loops:
        if lp["f_star"] > 0.305:
            continue
        for br in ("up", "down"):
            rows = [r for r in lp["steps"] if r["branch"] == br and r["gamma"] < 3.0 - 1e-9 and r["patterned"]]
            c = Counter(r["shape"] for r in rows)
            nonmixed = {k: v for k, v in c.items() if k not in ("mixed", "flat")}
            top = max(nonmixed.values()) if nonmixed else 0
            pred_c[f'{lp["f_star"]:.2f} {br}'] = {"patterned": len(rows), "labels": dict(c),
                                                  "squares_lead": c["squares"] == top and top > 0}
    c_fail = [k for k, v in pred_c.items() if not v["squares_lead"]]

    # label counts per loop and branch, all steps
    counts = {f'{lp["f_star"]:.2f}': {br: dict(Counter(r["shape"] if r["patterned"] or r["shape"] == "flat"
                                                       else "weak" for r in lp["steps"] if r["branch"] == br))
                                      for br in ("up", "down")} for lp in loops}

    # how much of the height variation the plotted amplitude A leaves out:
    # median of A_all^2 / A^2 over steps with A > 0.1 D, in two Gamma windows
    import statistics
    box_share = {}
    for lp in loops:
        def med(lo, hi):
            v = [r["A_all"] ** 2 / r["A"] ** 2 for r in lp["steps"] if lo <= r["gamma"] <= hi and r["A"] > 0.1]
            return round(statistics.median(v), 2) if v else None
        box_share[f'{lp["f_star"]:.2f}'] = {"gamma_2.5_to_4.0": med(2.5, 4.0), "gamma_5.0_to_7.0": med(5.0, 7.0)}

    # onset on each branch: lowest Gamma below 3.0 where A >= 0.5 D going up,
    # lowest Gamma anywhere where A >= 0.5 D going down
    onset = {}
    for lp in loops:
        up = [r["gamma"] for r in lp["steps"] if r["branch"] == "up" and r["A"] >= 0.5 and r["gamma"] < 3.0]
        dn = [r["gamma"] for r in lp["steps"] if r["branch"] == "down" and r["A"] >= 0.5]
        onset[f'{lp["f_star"]:.2f}'] = {"up_first": min(up) if up else None, "down_last": min(dn) if dn else None,
                                        "gap": round(min(up) - min(dn), 2) if up and dn else None}

    out = {
        "experiment": "E0169",
        "what": ("tools/pattern_shape.py (unchanged since E0144) on every stored step of the fast pass "
                 "without friction (E0060, artifact A0057: N 60000, box 100 D, depth 5.42, seed 1, "
                 "25 cycles a step, Gamma 1.7 to 7.0 and back in steps of 0.05). Per step: shape label, "
                 "band variance (D^2), dominant wavelength, orientation order; A and A_all copied from "
                 "evidence/E0060-results.json. 'patterned' = band variance >= 0.05 D^2 (as E0144); "
                 "'weak' in counts = labelled but below that."),
        "steps_labelled": sum(l["steps_labelled"] for l in loops),
        "prediction_a": {"checked": checked, "mismatches": mismatches, "holds": not mismatches},
        "prediction_b": {"by_loop": pred_b, "failing": b_fail, "holds": not b_fail},
        "prediction_c": {"by_loop": pred_c, "failing": c_fail, "holds": not c_fail},
        "counts": counts,
        "onset_by_branch": {"what": "A >= 0.5 D: first Gamma (below 3.0) on the way up, last on the way down; "
                            "gap = up_first - down_last; loops start and end at Gamma 1.7", "by_loop": onset},
        "variance_ratio_all_over_A": {"what": "median over steps with A > 0.1 D of A_all^2 / A^2 (height "
                                      "variation with the half-box and whole-box wavelengths, over the plotted "
                                      "pattern amplitude's)", "by_loop": box_share},
        "tool": {"path": "tools/pattern_shape.py",
                 "sha256": hashlib.sha256(Path("tools/pattern_shape.py").read_bytes()).hexdigest()},
        "label_files": [{"path": p, "bytes": Path(p).stat().st_size,
                         "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in files],
        "loops": loops,
    }
    Path("evidence/E0169-results.json").write_text(json.dumps(out, indent=1) + "\n")
    print("steps", out["steps_labelled"], "| a:", checked, "checked,", len(mismatches), "mismatches",
          "| b failing:", b_fail, "| c failing:", c_fail)
    for k, v in counts.items():
        print(k, v)


if __name__ == "__main__":
    main(sys.argv[1])
