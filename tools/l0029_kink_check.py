"""Does a box-wide wave alternate from cycle to cycle?  (L0029, E0294)

A step whose strongest wave spans the box (k_peak 1) can be a kink: two halves
of the layer landing on alternate cycles, with a sharp boundary between them;
or a standing heap/tilt that keeps the same side high every cycle.  For each
fields.npz (height field stored at four phases of each cycle), this takes the
box-wide Fourier mode along the axis where it is strongest, projects each frame
onto that mode's phase from the first frame, and compares frames one cycle
apart at the same phase: a kink flips sign every cycle (correlation -1), a
heap keeps it (+1).  Also gives the sharpness of the boundary: the steepest
height jump across one cell of the half-box mean profile, as a fraction of the
difference between the two halves.

usage: python3 tools/l0029_kink_check.py OUT.json LABEL=fields.npz ...
"""
import json
import sys

import numpy as np


def one(path):
    z = np.load(path)
    f = z["field"].astype(float)              # frames x n x n
    nf, n, _ = f.shape
    per = int(len(z["kept_frames"]))          # frames per cycle
    f = f - f.mean(axis=(1, 2), keepdims=True)
    x = np.arange(n)
    e = np.exp(-2j * np.pi * x / n)
    ax_amp = {0: np.abs((f.mean(axis=2) * e).sum(axis=1)).mean(),   # varies along rows
              1: np.abs((f.mean(axis=1) * e).sum(axis=1)).mean()}   # varies along columns
    ax = max(ax_amp, key=ax_amp.get)
    prof = f.mean(axis=2) if ax == 0 else f.mean(axis=1)            # frames x n
    a = (prof * e).sum(axis=1)
    ref = np.angle(a[0])
    proj = np.real(a * np.exp(-1j * ref)) * 2 / n                   # signed amplitude, D
    cyc = (nf - 1) // per
    by_phase = {}
    for p in range(per):
        s = proj[p:p + per * cyc:per]
        flips = int(np.sum(np.sign(s[1:]) != np.sign(s[:-1])))
        corr = float(np.corrcoef(s[1:], s[:-1])[0, 1]) if len(s) > 2 else None
        by_phase[p] = dict(signed_amplitude_D=[round(float(v), 3) for v in s],
                           flips=flips, pairs=len(s) - 1,
                           lag1_correlation=None if corr is None else round(corr, 3))
    # boundary sharpness on the last frame of the strongest phase
    p_best = max(by_phase, key=lambda p: np.mean(np.abs(by_phase[p]["signed_amplitude_D"])))
    last = prof[p_best + per * (cyc - 1)]
    jump = np.abs(np.diff(np.r_[last, last[:1]])).max()
    halves = abs(np.sort(last)[-n // 2:].mean() - np.sort(last)[:n // 2].mean())
    return dict(axis=ax, frames=nf, frames_per_cycle=per, cycles=cyc,
                cell_D=float(z["L"]) / n, by_phase=by_phase, strongest_phase=p_best,
                steepest_jump_over_half_difference=round(float(jump / halves), 3) if halves else None)


def main():
    out, rows = sys.argv[1], {}
    for arg in sys.argv[2:]:
        label, path = arg.split("=", 1)
        r = one(path)
        rows[label] = dict(source=path.split("tmp/fetch/")[-1], **r)
        b = r["by_phase"][r["strongest_phase"]]
        print(label, "axis", r["axis"], "phase", r["strongest_phase"], "flips", b["flips"], "of", b["pairs"],
              "lag1", b["lag1_correlation"], "amp", b["signed_amplitude_D"][:6],
              "jump/halves", r["steepest_jump_over_half_difference"])
    json.dump({"what": __doc__.split("\n\n")[1].replace("\n", " "), "rows": rows}, open(out, "w"), indent=1)
    print("wrote", out)


if __name__ == "__main__":
    main()
