"""Judge L0021's 60-cycle onset loop (E0190) by its registered rule, and add the
Moon-like single-mode amplitude the checker asked for.

usage: l0021_e0190_loop.py OUT.json SEED=DIR [SEED=DIR ...]

Each DIR holds one seed's loop output as settle_ramp wrote it
(step-NNN-gX.X/blocks.json and fields.npz, ramp order = step order).

Registered measure (E0190 registration, settle_ramp's corrected_amplitude):
  per step, the last 20-cycle block of blocks.json: square root of the band
  power in modes 3 and up, averaged over all 32 recorded phases of every
  cycle, minus (number of modes x median mode power) as a noise floor.

Moon-like measure (not registered; checker's request, decision recorded):
  frames at phase 0 only (frame index 0 within the cycle: the plate is at its
  middle position moving up, since the plate height is A sin(omega t)), which
  is Moon, Swift and Swinney's strobe phase.  Mode powers averaged over the
  last 20 such frames of the step (one per cycle) and, separately, the last
  10 (Moon averaged ten frames); the amplitude is that of the strongest mode
  k = 1..25 (wavelengths 200 D down to 8 D), as a sine amplitude sqrt(2 P) in
  particle diameters.  No noise correction.

Rule (registered, applied to both measures): threshold = half the mean of the
amplitude at Gamma 2.8 at the start and at the end of the loop.  Onset down =
the last step on the way down that is above threshold before the amplitude
first falls below.  Onset up = the lowest Gamma on the way up from which every
higher step is above threshold.  Width = onset up - onset down.  Reproduced:
width >= 0.2 in at least two of three seeds; not reproduced: width <= 0.1 in
at least two of three; otherwise inconclusive.  Meaningful only if the
amplitude at 2.8 (start) is at least 4x that at 1.5.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

FPC = 32
BLOCK = 20


def steps(d):
    out = []
    for p in sorted(Path(d).glob("step-*-g*")):
        if not p.is_dir():
            continue
        b = json.loads((p / "blocks.json").read_text())
        f = np.load(p / "fields.npz")
        spec = f["spec"].astype(float)
        frame = f["frame"].astype(int)
        # settle_ramp drops the first frame (phase 0 before any cycle); the
        # phase-0 frames that end each cycle are the later frame==0 entries.
        idx0 = np.nonzero(frame == 0)[0]
        idx0 = idx0[idx0 > 0]
        n_cyc = b["cycles"]
        assert len(idx0) == n_cyc, (p, len(idx0), n_cyc)
        moon = {}
        for n in (20, 10):
            P = spec[idx0[-n:]].mean(axis=0)
            k = int(np.argmax(P))
            moon[n] = (float(np.sqrt(2 * P[k])), k + 1)
        out.append(dict(step=p.name, gamma=b["gamma"], cycles=n_cyc,
                        blocks=b["amplitude"], A=b["amplitude"][-1],
                        moon20=moon[20][0], moon20_k=moon[20][1],
                        moon10=moon[10][0], moon10_k=moon[10][1],
                        fields_sha256=hashlib.sha256((p / "fields.npz").read_bytes()).hexdigest()))
    return out


def judge(st, key):
    n = len(st)
    i_min = min(range(n), key=lambda i: st[i]["gamma"])
    down, up = st[:i_min + 1], st[i_min:]
    a28 = [st[0][key], st[-1][key]]
    thr = 0.5 * float(np.mean(a28))
    ratio = st[0][key] / down[-1][key]
    onset_down = None
    for s in down:
        if s[key] < thr:
            break
        onset_down = s["gamma"]
    onset_up = None
    for s in reversed(up):
        if s[key] < thr:
            break
        onset_up = s["gamma"]
    width = None if onset_up is None or onset_down is None else round(onset_up - onset_down, 3)
    return dict(threshold=round(thr, 4), a28_start_end=[round(x, 4) for x in a28],
                a15=round(down[-1][key], 4), ratio_28_over_15=round(ratio, 2),
                meaningful=bool(ratio >= 4), onset_down=onset_down, onset_up=onset_up,
                width=width)


def present_5x(st, key):
    """Descriptive, not registered for E0190: a step 'has a pattern' when its
    amplitude exceeds five times the amplitude at Gamma 1.5.  Returns the
    last Gamma with a pattern on the way down (before the first step without)
    and the first Gamma with a pattern on the way up."""
    i_min = min(range(len(st)), key=lambda i: st[i]["gamma"])
    floor = st[i_min][key]
    down_last = None
    for s in st[:i_min + 1]:
        if s[key] <= 5 * floor:
            break
        down_last = s["gamma"]
    up_first = next((s["gamma"] for s in st[i_min:] if s[key] > 5 * floor), None)
    return dict(floor_a15=round(floor, 4), down_last_present=down_last, up_first_present=up_first)


def verdict(widths):
    w = [x for x in widths if x is not None]
    if sum(x >= 0.2 - 1e-9 for x in w) >= 2:
        return "reproduced"
    if sum(x <= 0.1 + 1e-9 for x in w) >= 2:
        return "not reproduced"
    return "inconclusive"


def main():
    out = Path(sys.argv[1])
    seeds = {}
    for arg in sys.argv[2:]:
        seed, d = arg.split("=", 1)
        st = steps(d)
        seeds[seed] = dict(dir=d, steps=st,
                           registered=judge(st, "A"),
                           moon_like_20=judge(st, "moon20"),
                           moon_like_10=judge(st, "moon10"),
                           descriptive_5x={m: present_5x(st, k) for m, k in
                                           (("registered", "A"), ("moon_like_20", "moon20"))})
    res = dict(experiment_id="E0190", script="tools/l0021_e0190_loop.py", seeds=seeds,
               verdict={m: dict(widths={s: seeds[s][m]["width"] for s in seeds},
                                verdict=verdict([seeds[s][m]["width"] for s in seeds]))
                        for m in ("registered", "moon_like_20", "moon_like_10")})
    out.write_text(json.dumps(res, indent=1) + "\n")
    for m, v in res["verdict"].items():
        print(m, v)
    for s in seeds:
        print(s, {m: seeds[s][m] for m in ("registered", "moon_like_20", "moon_like_10")})


if __name__ == "__main__":
    main()
