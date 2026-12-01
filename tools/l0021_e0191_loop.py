"""Judge L0021's settled onset loop (E0191) by its registered rule.

usage: l0021_e0191_loop.py OUT.json SEED=DIR[@ARTIFACT] [...]

DIR holds one seed's settle_ramp output (ramp.jsonl, step-NNN-gX.X/ with
blocks.json, fields.npz, summary.json).  E0191 ran 50-cycle blocks, so the
registered window (last 20 cycles of each step, D0167) is computed here from
fields.npz with settle_ramp's own corrected_amplitude formula (copied below),
not read from blocks.json.  The last 100 cycles are reported alongside.

Rule, threshold, onsets, widths, verdict and the descriptive five-times count
are those of tools/l0021_e0190_loop.py (imported), so both loops are judged
identically.  The Moon-like measure is computed as there (phase-0 frames,
strongest mode k = 1..25, last 20 and last 10 cycles).

Also reported per step: cycles run, whether settle_ramp declared it settled,
and whether it stopped at the 3000-cycle cap.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l0021_e0190_loop import judge, present_5x, verdict  # noqa: E402

FPC = 32
BAND_LO = 3  # settle_ramp.BAND_LO


def corrected_amplitude(spec_frames):
    """settle_ramp.corrected_amplitude, verbatim."""
    band = spec_frames[:, BAND_LO - 1:]
    P = band.mean(axis=0)
    return float(np.sqrt(max(P.sum() - len(P) * np.median(P), 0.0)))


def steps(d):
    d = Path(d)
    ramp = [json.loads(l) for l in (d / "ramp.jsonl").read_text().splitlines() if l.strip()]
    out = []
    dirs = [p for p in sorted(d.glob("step-*-g*")) if p.is_dir()]
    assert len(dirs) == len(ramp), (d, len(dirs), len(ramp))
    for p, r in zip(dirs, ramp):
        b = json.loads((p / "blocks.json").read_text())
        f = np.load(p / "fields.npz")
        spec = f["spec"].astype(float)
        frame = f["frame"].astype(int)
        n_cyc = b["cycles"]
        assert abs(r["gamma"] - b["gamma"]) < 1e-9 and r["cycles"] == n_cyc, (p, r, b)
        assert len(spec) >= 1 + n_cyc * FPC, (p, len(spec), n_cyc)
        last = {}
        for n in (20, 100):
            f0, f1 = 1 + (n_cyc - n) * FPC, 1 + n_cyc * FPC
            last[n] = corrected_amplitude(spec[f0:f1])
        idx0 = np.nonzero(frame == 0)[0]
        idx0 = idx0[idx0 > 0]
        assert len(idx0) == n_cyc, (p, len(idx0), n_cyc)
        moon = {}
        for n in (20, 10):
            P = spec[idx0[-n:]].mean(axis=0)
            k = int(np.argmax(P))
            moon[n] = (float(np.sqrt(2 * P[k])), k + 1)
        out.append(dict(step=p.name, gamma=b["gamma"], cycles=n_cyc,
                        settled=bool(r["settled"]), at_cap=bool(n_cyc >= 3000),
                        outcome=r["outcome"], cpu_seconds=r["cpu_seconds"],
                        blocks50=b["amplitude"],
                        A=last[20], A100=last[100],
                        moon20=moon[20][0], moon20_k=moon[20][1],
                        moon10=moon[10][0], moon10_k=moon[10][1],
                        fields_sha256=hashlib.sha256((p / "fields.npz").read_bytes()).hexdigest()))
    return out


def main():
    out = Path(sys.argv[1])
    seeds = {}
    for arg in sys.argv[2:]:
        seed, d = arg.split("=", 1)
        d, _, art = d.partition("@")
        st = steps(d)
        seeds[seed] = dict(dir=d, artifact=art or None, steps=st,
                           cpu_hours=round(sum(s["cpu_seconds"] for s in st) / 3600, 3),
                           unsettled_steps=[s["step"] for s in st if not s["settled"]],
                           steps_at_cap=[s["step"] for s in st if s["at_cap"]],
                           registered=judge(st, "A"),
                           last100=judge(st, "A100"),
                           moon_like_20=judge(st, "moon20"),
                           moon_like_10=judge(st, "moon10"),
                           descriptive_5x={m: present_5x(st, k) for m, k in
                                           (("registered", "A"), ("last100", "A100"),
                                            ("moon_like_20", "moon20"))})
    ms = ("registered", "last100", "moon_like_20", "moon_like_10")
    res = dict(experiment_id="E0191", script="tools/l0021_e0191_loop.py", seeds=seeds,
               verdict={m: dict(widths={s: seeds[s][m]["width"] for s in seeds},
                                verdict=verdict([seeds[s][m]["width"] for s in seeds]))
                        for m in ms})
    out.write_text(json.dumps(res, indent=1) + "\n")
    for m, v in res["verdict"].items():
        print(m, v)
    for s in seeds:
        print(s, {m: seeds[s][m] for m in ms}, seeds[s]["descriptive_5x"],
              "unsettled", seeds[s]["unsettled_steps"], "cap", seeds[s]["steps_at_cap"])


if __name__ == "__main__":
    main()
