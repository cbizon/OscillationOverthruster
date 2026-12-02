"""Judge L0021's squares jump test (E0188): which pattern does a frictionless
layer form after a jump from Gamma 1.5 to Gamma 3.0, f* 0.27 (Moon, Swift and
Swinney 2004, Fig. 4a), and does it stand still?

usage: l0021_e0188_shapes.py OUT.json PNG_DIR SEED=DIR[@ARTIFACT] [...]

DIR is the job's settle_ramp output folder (ramp.jsonl, step-000-g1.5/,
step-001-g3.0/). Shapes come from tools/pattern_shape.analyse, unchanged
(labels squares / stripes / hexagons / mixed / flat from the time-averaged
power spectrum at the phase of largest height variance):
  last500       window of the last 500 cycles (the registered judgement)
  at_<C>        25-cycle window ending at cycle C after the jump, for
                C = 80 (Moon's last frame), 500, 1000, 2000, 3000
Standing or moving (from the stored height fields, 40 x 40 bins, four per
cycle, at the chosen phase of the last-500 window, mean removed):
  corr_<g>      mean correlation coefficient between the field at cycle c and
                at c + g, over c in the last 500 cycles (g = 2, 100, 500;
                even gaps, because the pattern repeats every two cycles).
                Near 1: the pattern stands still; near 0: it has moved or
                rearranged.
  block_top     the strongest folded wavevector in each 50-cycle block of
                the last 500 cycles (from pattern_shape with a 50-cycle
                window), so a change of the dominant mode shows.
PNG_DIR gets one grey image per seed and checkpoint cycle (the chosen phase,
10 pixels per bin), named s<SEED>-c<C>.png.
"""
import hashlib
import io
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pattern_shape  # noqa: E402

CHECKS = (80, 500, 1000, 2000, 3000)


def window(src, upto, _unused=None):
    """An in-memory copy of fields.npz holding only fields up to cycle `upto`."""
    d = np.load(src)
    T = float(d["T"])
    keep = d["field_time"] <= upto * T + 1e-6
    p = io.BytesIO()
    np.savez(p, field_time=d["field_time"][keep], field=d["field"][keep],
             L=d["L"], dim=d["dim"], nb=d["nb"], T=d["T"])
    p.seek(0)
    return p


def standing(src, phase, start):
    d = np.load(src)
    T = float(d["T"])
    ft = d["field_time"]
    ph = np.rint((ft % T) / T * 4).astype(int) % 4
    cyc = np.floor(ft / T + 1e-9).astype(int)
    sel = (ph == phase) & (cyc >= start)
    F = d["field"][sel].astype(float)
    c = cyc[sel]
    F -= F.mean(axis=(1, 2), keepdims=True)
    F /= np.sqrt((F ** 2).mean(axis=(1, 2), keepdims=True))
    by_c = {int(ci): i for i, ci in enumerate(c)}
    out = {}
    for g in (2, 100, 500):
        cs = [ci for ci in by_c if ci + g in by_c]
        if cs:
            out[f"corr_{g}"] = round(float(np.mean([(F[by_c[ci]] * F[by_c[ci + g]]).mean() for ci in cs])), 3)
    return out, F, c


def main(argv):
    out, png_dir = Path(argv[0]), Path(argv[1])
    png_dir.mkdir(parents=True, exist_ok=True)
    res = {"experiment_id": "E0188", "script": "tools/l0021_e0188_shapes.py", "seeds": {}}
    for arg in argv[2:]:
        seed, rest = arg.split("=", 1)
        d, _, art = rest.partition("@")
        d = Path(d)
        ramp = [json.loads(l) for l in (d / "ramp.jsonl").read_text().splitlines() if l.strip()]
        src = d / "step-001-g3.0" / "fields.npz"
        r = {"artifact": art or None, "fields_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
             "jump_after_cycles": ramp[0]["cycles"], "cycles_at_3": ramp[1]["cycles"],
             "outcome_at_3": ramp[1]["outcome"], "slow_episodes": ramp[0]["slow_episodes"] + ramp[1]["slow_episodes"],
             "audit_failures": ramp[0]["audit_failures"] + ramp[1]["audit_failures"],
             "amp_last100": ramp[1]["amplitude_mean_last100"], "amp_prev100": ramp[1]["amplitude_mean_prev100"],
             "settled_at_3": ramp[1]["settled"]}
        full, _ = pattern_shape.analyse(src, 500)
        r["last500"] = full
        tops = []
        if True:  # (windows are built in memory)
            tmp = None
            for C in CHECKS:
                a, last = pattern_shape.analyse(window(src, C, tmp), 25)
                r[f"at_{C}"] = a
                m = np.abs(last).max() or 1.0
                img = np.clip((last / m * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
                pattern_shape.png_write(png_dir / f"s{seed}-c{C}.png",
                                        np.kron(img.T[::-1], np.ones((10, 10), dtype=np.uint8)))
            for C in range(2550, 3001, 50):
                a, _ = pattern_shape.analyse(window(src, C, tmp), 50)
                tops.append({"to_cycle": C, "shape": a["shape"], "top": a["top_modes"][0]})
        r["block_top"] = tops
        st, _, _ = standing(src, full["phase_quarter"], 2500)
        r.update(st)
        res["seeds"][seed] = r
        print(seed, "last500", full["shape"], "k", full["k_peak"], "psi2/4/6", full["psi2"], full["psi4"],
              full["psi6"], "ortho", full["ortho_ratio"], st,
              "| at", {C: r[f"at_{C}"]["shape"] for C in CHECKS})
    labels = [r["last500"]["shape"] for r in res["seeds"].values()]
    sq = sum(s == "squares" for s in labels)
    # "disordered moving" = labelled mixed and the field at the chosen phase
    # correlates below 0.5 with itself 100 cycles later (decision D0202,
    # recorded in ledger/decisions.jsonl; the 500-cycle gap has at most one
    # pair inside a 500-cycle window, so it cannot be used).
    res["moving_rule"] = "shape mixed and corr_100 < 0.5"
    stripes_or_moving = sum(s == "stripes" or (s == "mixed" and r["corr_100"] < 0.5)
                            for s, r in zip(labels, res["seeds"].values()))
    res["count_squares"] = sq
    res["count_stripes_or_disordered_moving"] = stripes_or_moving
    res["verdict"] = ("squares (Chris's doubt supported)" if sq >= 2 else
                      "stripes or disordered moving (Moon supported)" if stripes_or_moving >= 2 else
                      "neither (inconclusive by the registered rule)")
    print(res["verdict"])
    out.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
