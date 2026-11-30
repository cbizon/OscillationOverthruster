"""Period and kink measures for one fast-pass step, from its stored files.

usage: l0014_period.py OUT.json SNAP.npz MANIFEST.tsv PREFIX LABEL=stepdir ...

For each step directory (fields.npz and quantities.npz, written by
tools/field_recorder.py and the referee), using the last W = 8 drive cycles:

Bulk motion (quantities.npz, 32 frames a cycle): the centre-of-mass height
zcm is cut into cycles X[n, frame].  Over the W cycles it is split into
  harmonic  the mean cycle (repeats every cycle)
  f/2       the part that flips sign every cycle: mean_n (-1)^n (X_n - mean)
  f/4       the part that repeats every four cycles but not every two
            (the cos and sin of pi n / 2 components)
  rest      what is left (noise, drift)
and each is reported as an rms height in sphere diameters (D).  zcm_f2 /
zcm_f is how strongly the whole layer's flight repeats every two cycles.

Pattern (fields.npz, height above the plate minus its mean, 40 x 40 bins of
2.5 D, four phases a cycle): the field is split into two bands of the box's
Fourier modes:
  short  |k| = 3 .. 8 (wavelengths L/3 = 33 D down to L/8 = 12.5 D):
         the pattern
  box    1 <= |k| < 3 (wavelengths 100 D down to 35 D): box-scale structure,
         such as a kink between two regions moving out of phase
At the quarter-cycle phase where the short band varies most, the W fields of
each band are split, point by point, into harmonic, f/2 and f/4 parts as
above; s1, s2, s4 are their shares of the band's variance (sum <= 1, the
rest is unsteady).

Period label (short band):
  "flat"      short-band variance below 0.002 D^2 (the shape classifier's
              threshold for flat)
  "f", "f/2", "f/4"   the largest of s1, s2, s4, if it is at least 0.5
  "unsteady"  otherwise (the pattern changes over the 8 cycles)
The same is done for the box band ("box_period").

Shape (short band only, so box-scale modes cannot be mistaken for a
pattern): tools/pattern_shape.py's rules, unchanged, applied to the ring
|k| = 3 .. 8 instead of 1 .. 8.

Each input fields.npz and quantities.npz is hashed as read and compared with
the artifact manifest (lines PREFIX/LABEL/...); a mismatch is an error.

SNAP.npz gets, per step, the short-band and full fields at the chosen phase
in the last four cycles (float16), for drawing images.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

W = 8
FLAT = 0.002


def periodic_parts(Y):
    """Y[n, ...] over W cycles -> variance shares of harmonic, f/2, f/4."""
    n = np.arange(Y.shape[0]).reshape((-1,) + (1,) * (Y.ndim - 1))
    tot = ((Y - Y.mean(axis=0)) ** 2).mean() + (Y.mean(axis=0) ** 2).mean()
    m = Y.mean(axis=0)
    a2 = (Y * (-1.0) ** n).mean(axis=0)
    c4 = (Y * np.cos(np.pi * n / 2)).mean(axis=0)
    s4 = (Y * np.sin(np.pi * n / 2)).mean(axis=0)
    p1 = (m ** 2).mean()
    p2 = (a2 ** 2).mean()
    p4 = 2 * ((c4 ** 2).mean() + (s4 ** 2).mean())
    return tot, p1, p2, p4


def bandpass(F, nb, kmin, kmax):
    f = np.fft.fftfreq(nb) * nb
    kx, ky = np.meshgrid(f, f, indexing="ij")
    kk = np.hypot(kx, ky)
    mask = (kk >= kmin - 1e-9) & (kk < kmax)
    return np.real(np.fft.ifft2(np.fft.fft2(F, axes=(-2, -1)) * mask, axes=(-2, -1))), kk


def shape_short(G, nb, L):
    """pattern_shape.py's label on the ring |k| = 3..8."""
    P = (np.abs(np.fft.fft2(G, axes=(1, 2))) ** 2).mean(axis=0) / nb ** 4
    f = np.fft.fftfreq(nb) * nb
    kx, ky = np.meshgrid(f, f, indexing="ij")
    kk = np.hypot(kx, ky)
    band = (kk >= 3) & (kk <= 8)
    ring_power = np.bincount(np.rint(kk[band]).astype(int), weights=P[band], minlength=9)
    k_peak = int(np.argmax(ring_power[3:]) + 3)
    ring = band & (np.abs(kk - k_peak) <= 0.75)
    th = np.arctan2(ky, kx)
    Pw = P[ring]
    tot = Pw.sum()
    psi = {m: float(np.abs((Pw * np.exp(1j * m * th[ring])).sum()) / tot) for m in (2, 4, 6)}
    idx = np.argwhere(ring)
    modes = {}
    for i, j in idx:
        a, b = int(f[i]), int(f[j])
        if b < 0 or (b == 0 and a < 0):
            a, b = -a, -b
        modes[(a, b)] = modes.get((a, b), 0.0) + P[i, j]
    top = sorted(modes.items(), key=lambda m: -m[1])[:1]
    th0 = np.arctan2(top[0][0][1], top[0][0][0])

    def cone(center):
        d1 = np.angle(np.exp(1j * (th[ring] - center)))
        d2 = np.angle(np.exp(1j * (th[ring] - center - np.pi)))
        m = (np.abs(d1) <= np.radians(15)) | (np.abs(d2) <= np.radians(15))
        return float(Pw[m].sum())

    ortho = cone(th0 + np.pi / 2) / max(cone(th0), 1e-30)
    bv = float(P[band].sum())
    if bv < FLAT:
        s = "flat"
    elif psi[4] >= 0.5 and ortho >= 0.4:
        s = "squares"
    elif psi[2] >= 0.5 and ortho < 0.25:
        s = "stripes"
    elif psi[6] >= 0.5 and psi[4] < 0.3 and psi[2] < 0.3:
        s = "hexagons"
    else:
        s = "mixed"
    return s, k_peak, round(L / k_peak, 1), psi, ortho


def label(p, tot, floor):
    if tot < floor:
        return "flat"
    sh = np.array(p) / tot
    i = int(np.argmax(sh))
    return ["f", "f/2", "f/4"][i] if sh[i] >= 0.5 else "unsteady"


def analyse(d, man, key):
    out = {}
    for name in ("fields.npz", "quantities.npz"):
        h = hashlib.sha256((d / name).read_bytes()).hexdigest()
        want = man.get(f"{key}/{name}")
        if want != h:
            raise SystemExit(f"{d/name}: sha256 {h} != manifest {want}")
        out[f"{name.split('.')[0]}_sha256"] = h
    q = np.load(d / "quantities.npz")
    z = q["zcm"][:-1]
    nc = len(z) // 32
    X = z[: nc * 32].reshape(nc, 32)[-W:]
    X = X - X.mean()
    tot, p1, p2, p4 = periodic_parts(X)
    rest = max(tot - p1 - p2 - p4, 0.0)
    out.update(zcm_f=round(float(np.sqrt(p1)), 4), zcm_f2=round(float(np.sqrt(p2)), 4),
               zcm_f4=round(float(np.sqrt(p4)), 4), zcm_rest=round(float(np.sqrt(rest)), 4))
    fz = np.load(d / "fields.npz")
    T = float(fz["T"]); L = float(fz["L"]); nb = int(fz["nb"])
    ft = fz["field_time"]; F = fz["field"].astype(float)
    ph = np.rint((ft % T) / T * 4).astype(int) % 4
    cyc = np.floor(ft / T + 1e-9).astype(int)
    keep = cyc >= cyc.max() - W + 1
    best, res = None, {}
    for p in range(4):
        sel = keep & (ph == p)
        if sel.sum() < W:
            continue
        G = F[sel][-W:]
        S, _ = bandpass(G, nb, 3, 8 + 1e-9)
        B, _ = bandpass(G, nb, 1, 3)
        res[p] = (G, S, B)
        v = S.var(axis=(1, 2)).mean()
        if best is None or v > best[1]:
            best = (p, v)
    if best is None:   # step stopped before W cycles: nothing to label
        out["too_short"] = True
        out["cycles"] = int(len(np.unique(cyc)))
        return out, None, None
    p, _ = best
    G, S, B = res[p]
    for nm, Y in (("short", S), ("box", B)):
        tot, p1, p2, p4 = periodic_parts(Y)
        out[f"{nm}_var"] = round(float(tot), 5)
        out[f"{nm}_shares"] = [round(float(x / tot), 3) if tot > 0 else 0 for x in (p1, p2, p4)]
        out[f"{nm}_period"] = label((p1, p2, p4), tot, FLAT)
    out["phase_quarter"] = p
    out["box_fraction"] = round(out["box_var"] / max(out["box_var"] + out["short_var"], 1e-12), 3)
    s, k, wl, psi, ortho = shape_short(G, nb, L)
    out.update(shape_short=s, k_peak_short=k, wavelength_short=wl,
               psi2=round(psi[2], 3), psi4=round(psi[4], 3), psi6=round(psi[6], 3),
               ortho_ratio=round(ortho, 3))
    return out, G[-4:].astype(np.float16), S[-4:].astype(np.float16)


def main(argv):
    outp, snap, manp, prefix = Path(argv[0]), Path(argv[1]), Path(argv[2]), argv[3]
    man = {}
    for line in manp.read_text().splitlines():
        h, _, path = line.split("\t")
        man[path] = h
    res, snaps = {}, {}
    for a in argv[4:]:
        lab, p = a.split("=", 1)
        if not ((Path(p) / "fields.npz").exists() and (Path(p) / "quantities.npz").exists()):
            res[lab] = {"missing": True}   # step without stored fields (did not finish)
            print(lab, "missing", flush=True)
            continue
        r, g, s = analyse(Path(p), man, f"{prefix}/{lab}")
        res[lab] = r
        if g is None:
            print(lab, "too short", r["cycles"], flush=True)
            continue
        snaps[f"{lab}__full"] = g
        snaps[f"{lab}__short"] = s
        print(lab, r["short_period"], r["box_period"], r["shape_short"], r["box_fraction"],
              r["zcm_f"], r["zcm_f2"], r["zcm_f4"], flush=True)
    outp.write_text(json.dumps(res, indent=1) + "\n")
    np.savez_compressed(snap, **snaps)


if __name__ == "__main__":
    main(sys.argv[1:])
