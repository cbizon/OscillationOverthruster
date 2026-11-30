"""E0186: merge the period and kink labels of every fast-pass step (friction off)
with the earlier shape labels (evidence/E0169-results.json), judge the
registered predictions, and write evidence/E0186-results.json.

usage: python3 tools/l0014_period_collect.py PERIOD_DIR
  PERIOD_DIR holds f<f*>-NN.json from tools/l0014_period_all.sh.

Structure label per step (D0155), from the two Fourier bands:
  "flat"      pattern band and box band both below 0.002 D^2
  "weak"      both below 0.05 D^2 (some structure, too weak to call)
  "kink"      box band carries at least half the variance and repeats every
              two cycles, and the whole-box mode is the strongest of |k| 1..8:
              regions moving out of phase, joined by a kink (D0155, D0157)
  "long-wave" the same but with |k| 2 or 3 strongest: a pattern of wavelength
              33 to 50 D, too long for the pattern band (D0157)
  <shape>     otherwise, if the pattern band reaches 0.05 D^2: its shape
              (squares, stripes, hexagons, mixed) on the pattern band
  "box-scale" otherwise (box band dominant, not repeating every two cycles)
"""
import glob
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

PAT = 0.05
FLAT = 0.002


def structure(r):  # r carries k_peak_E0169
    sv, bv = r["short_var"], r["box_var"]
    if sv < FLAT and bv < FLAT:
        return "flat"
    if sv < PAT and bv < PAT:
        return "weak"
    if r["box_fraction"] >= 0.5 and r["box_period"] == "f/2":
        # D0157: a kink only if the whole-box mode (k = 1) is the strongest of
        # |k| 1..8; with k 2 or 3 strongest it is a long-wavelength pattern
        return "kink" if r["k_peak_E0169"] == 1 else "long-wave"
    if sv >= PAT:
        return r["shape_short"]
    return "box-scale"


def lean(shares):
    """Largest of harmonic, f/2, f/4 and its share (display only, D0156)."""
    i = max(range(3), key=lambda j: shares[j])
    return ["f", "f/2", "f/4"][i], shares[i]


def main(pdir):
    old = json.load(open("evidence/E0169-results.json"))
    loops = []
    for lp in old["loops"]:
        f = lp["f_star"]
        fs = f"{f:.2f}"
        mine = {}
        for p in sorted(glob.glob(f"{pdir}/f{fs}-*.json")):
            mine.update(json.load(open(p)))
        steps = []
        for r in lp["steps"]:
            key = Path(r["fields"]).parent.name
            m = mine[key]
            row = {k: r[k] for k in ("step", "gamma", "branch", "A", "A_all", "shape", "k_peak",
                                     "band_variance")}
            row["shape_E0169"] = row.pop("shape")
            row["k_peak_E0169"] = row.pop("k_peak")
            row["band_variance_E0169"] = row.pop("band_variance")
            row.update({k: v for k, v in m.items()})
            row["structure"] = structure({**m, "k_peak_E0169": row["k_peak_E0169"]})
            lp_, sh = lean(m["short_shares"])
            row["short_lean"], row["short_lean_share"] = lp_, sh
            row["zcm_f2_ratio"] = round(m["zcm_f2"] / m["zcm_f"], 4) if m["zcm_f"] > 0 else None
            row["step_dir"] = f"A0057:mu0-3d-f{fs}/{key}"
            steps.append(row)
        if len(steps) != 213:
            raise SystemExit(f"f* {fs}: {len(steps)} steps")
        loops.append({"f_star": f, "steps": steps})

    pred = {}
    # (a) f/2 near onset
    a = {}
    for lp in loops:
        if lp["f_star"] > 0.45:
            continue
        pat = [r for r in lp["steps"] if r["gamma"] < 3 and r["short_var"] >= PAT]
        c = Counter(r["short_period"] for r in pat)
        a[f'{lp["f_star"]:.2f}'] = {"patterned": len(pat), "periods": dict(c),
                                    "f2_fraction": round(c["f/2"] / len(pat), 3) if pat else None}
    pred["a"] = {"by_f_star": a,
                 "falsified": any(v["f2_fraction"] is None or v["f2_fraction"] < 0.5 for v in a.values())}
    # (b) f/4 above 5.5
    b = {f'{lp["f_star"]:.2f}': sum(1 for r in lp["steps"] if r["gamma"] > 5.5 and r["short_var"] >= PAT
                                    and r["short_period"] == "f/4") for lp in loops}
    pred["b"] = {"f4_patterned_steps_above_5.5": b, "falsified": sum(b.values()) == 0}
    # (c) box-wavelength 'patterned' steps above 4 are kinks
    rows = [r for lp in loops for r in lp["steps"]
            if r["gamma"] > 4 and r["band_variance_E0169"] >= PAT and r["k_peak_E0169"] == 1]
    nf2 = sum(1 for r in rows if r["box_period"] == "f/2")
    nweak = sum(1 for r in rows if r["box_period"] == "f/2" and r["short_var"] < PAT)
    pred["c"] = {"steps": len(rows), "box_period_f2": nf2,
                 "box_f2_with_weak_pattern_band": nweak,
                 "falsified": len(rows) == 0 or nf2 < len(rows) / 2 or nweak == 0}
    # (d) whole-layer f/2
    allr = [r for lp in loops for r in lp["steps"]]
    nd = sum(1 for r in allr if r["zcm_f2_ratio"] is not None and r["zcm_f2_ratio"] >= 0.1)
    pred["d"] = {"steps": len(allr), "zcm_f2_ratio_ge_0.1": nd,
                 "max_zcm_f2_ratio": max(r["zcm_f2_ratio"] for r in allr),
                 "falsified": nd > len(allr) / 10}

    # summaries for the answers
    summ = {}
    for lp in loops:
        fs = f'{lp["f_star"]:.2f}'
        summ[fs] = {}
        for br in ("up", "down"):
            rr = sorted((r for r in lp["steps"] if r["branch"] == br), key=lambda r: r["gamma"])
            kinks = [r["gamma"] for r in rr if r["structure"] == "kink"]
            flatkink = [r["gamma"] for r in rr if r["structure"] == "kink" and r["short_var"] < PAT]
            uni = [r["gamma"] for r in rr if r["structure"] in ("weak", "flat")
                   and r["zcm_f2_ratio"] is not None and r["zcm_f2_ratio"] >= 0.1]
            bulk = [r["gamma"] for r in rr if r["zcm_f2_ratio"] is not None and r["zcm_f2_ratio"] >= 0.1]
            summ[fs][br] = {
                "subharmonic_flat_uniform_steps": len(uni),
                "subharmonic_flat_uniform_gamma_range": [min(uni), max(uni)] if uni else None,
                "whole_layer_f2_first_gamma": bulk[0] if bulk else None,
                "whole_layer_f2_steps": len(bulk),
                "structure": dict(Counter(r["structure"] for r in rr)),
                "short_period_patterned": dict(Counter(r["short_period"] for r in rr if r["short_var"] >= PAT)),
                "short_lean_patterned": dict(Counter(r["short_lean"] for r in rr if r["short_var"] >= PAT)),
                "kink_gamma_range": [min(kinks), max(kinks)] if kinks else None,
                "kink_steps": len(kinks),
                "kink_with_weak_pattern_band_steps": len(flatkink),
                "kink_with_weak_pattern_band_gamma_range": [min(flatkink), max(flatkink)] if flatkink else None,
            }
    import statistics as st
    ratio = {}
    for lp in loops:
        rr = [r["A_all"] / r["A"] for r in lp["steps"] if r["gamma"] >= 5 and r["A"] > 0]
        ratio[f'{lp["f_star"]:.2f}'] = {"median_A_all_over_A": round(st.median(rr), 2),
                                        "median_variance_ratio": round(st.median([x * x for x in rr]), 2)}
    files = sorted(glob.glob(f"{pdir}/f*-*.json")) + sorted(glob.glob(f"{pdir}/f*-*.npz"))
    out = {
        "experiment": "E0186",
        "what": ("tools/l0014_period.py on every stored step of the fast pass without friction (E0060, A0057). "
                 "Per step: period label of the pattern band (|k| 3..8) and box band (|k| < 3) over the last 8 "
                 "cycles; shares of variance repeating every cycle / every two / every four; shape on the pattern "
                 "band; centre-of-mass f/2 and f/4 rms; structure label (D0155). Inputs hashed as read and checked "
                 "against ledger/manifests/A0057-2.tsv."),
        "thresholds": {"patterned_D2": PAT, "flat_D2": FLAT, "label_share": 0.5, "cycles": 8},
        "predictions": pred,
        "amplitude_ratio_gamma_ge_5": ratio,
        "summary_by_f_star": summ,
        "tool": {p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
                 for p in ("tools/l0014_period.py", "tools/l0014_period_collect.py")},
        "data_files": [{"path": p.replace(str(Path.home()), "~"), "bytes": Path(p).stat().st_size,
                        "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for p in files],
        "loops": loops,
    }
    Path("evidence/E0186-results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(pred, indent=1))
    for fs, v in summ.items():
        for br in ("up", "down"):
            print(fs, br, "uniform-flat-f/2", v[br]["subharmonic_flat_uniform_steps"],
                  v[br]["subharmonic_flat_uniform_gamma_range"], "bulk f/2 from", v[br]["whole_layer_f2_first_gamma"],
                  v[br]["whole_layer_f2_steps"], "|", v[br]["structure"], v[br]["short_period_patterned"], v[br]["kink_gamma_range"],
                  v[br]["kink_with_weak_pattern_band_gamma_range"])


if __name__ == "__main__":
    main(sys.argv[1:][0])
