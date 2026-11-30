"""Classify the shape of the pattern in a step's stored height fields.

usage: pattern_shape.py OUT.json [--png-dir DIR] [--last-cycles N] LABEL=fields.npz ...

For each fields.npz (written by tools/field_recorder.py; 3D only), take the
stored height fields of the last N cycles (default 25; four phases per
cycle), pick the phase of the cycle with the largest mean variance (the
moment the pattern is most developed), and for those fields compute the 2D
power spectrum P(kx, ky) (integer box modes, k = 1 is one wavelength across
the box).  Over the ring |k| = 1 .. 8 (wavelengths L down to L/8) find

  k_peak        the |k| carrying the most power, and the wavelength L/k_peak
  psi2          |sum P e^{2i theta}| / sum P over the dominant ring
                (|k| within 0.75 of k_peak): 1 for stripes (one direction),
                0 for squares or hexagons
  psi4          the same with e^{4i theta}: 1 for squares (two directions at
                90 degrees) and for stripes, 0 for hexagons
  psi6          the same with e^{6i theta}: 1 for hexagons and stripes, 0 for
                squares
  top_modes     the four strongest wavevectors (folded so ky >= 0) and their
                share of the ring's power
  ortho_ratio   power within 15 degrees of the direction perpendicular to the
                strongest mode, over the power within 15 degrees of the
                strongest mode (1 for perfect squares, 0 for stripes)

Shape (a label, computed only from the numbers above):
  "squares"   psi4 >= 0.5 and ortho_ratio >= 0.4
  "stripes"   psi2 >= 0.5 and ortho_ratio < 0.25
  "hexagons"  psi6 >= 0.5 and psi4 < 0.3 and psi2 < 0.3
  "mixed"     otherwise; "flat" if the band variance is below 0.002 D^2
The square box with periodic sides only allows wavevectors on the integer
grid, so at k_peak 3 to 4 a hexagonal pattern can only be approximate; the
labels describe what the box holds, not what an infinite layer would.

With --png-dir, writes one grey-scale image per input (the chosen phase in
the last stored cycle, 10 pixels per bin), named LABEL.png.
"""
import json
import struct
import sys
import zlib
from pathlib import Path

import numpy as np


def png_write(path, img):
    """8-bit greyscale PNG without any imaging library."""
    h, w = img.shape
    raw = b"".join(b"\x00" + img[i].tobytes() for i in range(h))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n")
        f.write(chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)))
        f.write(chunk(b"IDAT", zlib.compress(raw, 9)))
        f.write(chunk(b"IEND", b""))


def analyse(path, last_cycles=25):
    d = np.load(path)
    if int(d["dim"]) != 3:
        raise SystemExit(f"{path}: not 3D")
    T = float(d["T"])
    L = float(d["L"])
    ft = d["field_time"]
    F = d["field"].astype(float)
    nb = F.shape[1]
    phase = np.rint((ft % T) / T * 4).astype(int) % 4
    cyc = np.floor(ft / T + 1e-9).astype(int)
    keep = cyc >= cyc.max() - last_cycles + 1
    var_by_phase = [F[keep & (phase == p)].var(axis=(1, 2)).mean()
                    if np.any(keep & (phase == p)) else 0.0 for p in range(4)]
    p_best = int(np.argmax(var_by_phase))
    sel = keep & (phase == p_best)
    G = F[sel]
    P = (np.abs(np.fft.fft2(G, axes=(1, 2))) ** 2).mean(axis=0) / nb ** 4
    f = np.fft.fftfreq(nb) * nb
    kx, ky = np.meshgrid(f, f, indexing="ij")
    kk = np.hypot(kx, ky)
    band = (kk >= 1) & (kk <= 8)
    ring_power = np.bincount(np.rint(kk[band]).astype(int), weights=P[band],
                             minlength=9)
    k_peak = int(np.argmax(ring_power[1:]) + 1)
    ring = band & (np.abs(kk - k_peak) <= 0.75)
    th = np.arctan2(ky, kx)
    Pw = P[ring]
    tot = Pw.sum()
    psi = {n: float(np.abs((Pw * np.exp(1j * n * th[ring])).sum()) / tot)
           for n in (2, 4, 6)}
    # strongest modes, folded so that k and -k count once
    idx = np.argwhere(ring)
    modes = {}
    for i, j in idx:
        a, b = int(f[i]), int(f[j])
        if b < 0 or (b == 0 and a < 0):
            a, b = -a, -b
        modes[(a, b)] = modes.get((a, b), 0.0) + P[i, j]
    top = sorted(modes.items(), key=lambda m: -m[1])[:4]
    th0 = np.arctan2(top[0][0][1], top[0][0][0])

    def cone(center):
        dth = np.angle(np.exp(1j * (th[ring] - center)))
        dth2 = np.angle(np.exp(1j * (th[ring] - center - np.pi)))
        m = (np.abs(dth) <= np.radians(15)) | (np.abs(dth2) <= np.radians(15))
        return float(Pw[m].sum())

    ortho = cone(th0 + np.pi / 2) / max(cone(th0), 1e-30)
    band_var = float(P[band].sum())
    if band_var < 0.002:
        shape = "flat"
    elif psi[4] >= 0.5 and ortho >= 0.4:
        shape = "squares"
    elif psi[2] >= 0.5 and ortho < 0.25:
        shape = "stripes"
    elif psi[6] >= 0.5 and psi[4] < 0.3 and psi[2] < 0.3:
        shape = "hexagons"
    else:
        shape = "mixed"
    last = G[-1]
    return {
        "fields": str(path),
        "cycles_used": int(sel.sum()),
        "phase_quarter": p_best,
        "var_by_phase": [round(float(v), 5) for v in var_by_phase],
        "band_variance": round(band_var, 5),
        "k_peak": k_peak,
        "wavelength": round(L / k_peak, 1),
        "ring_power": [round(float(x), 5) for x in ring_power[1:]],
        "psi2": round(psi[2], 3),
        "psi4": round(psi[4], 3),
        "psi6": round(psi[6], 3),
        "ortho_ratio": round(ortho, 3),
        "top_modes": [{"k": list(m), "share": round(float(p / tot), 3)} for m, p in top],
        "shape": shape,
    }, last


def main(argv):
    out = Path(argv[0])
    args = argv[1:]
    png_dir = None
    last_cycles = 25
    items = []
    while args:
        a = args.pop(0)
        if a == "--png-dir":
            png_dir = Path(args.pop(0))
        elif a == "--last-cycles":
            last_cycles = int(args.pop(0))
        else:
            label, p = a.split("=", 1)
            items.append((label, p))
    res = {}
    for label, p in items:
        r, last = analyse(p, last_cycles)
        res[label] = r
        print(label, r["shape"], "k", r["k_peak"], "psi2/4/6", r["psi2"], r["psi4"], r["psi6"],
              "ortho", r["ortho_ratio"], "var", r["band_variance"])
        if png_dir:
            png_dir.mkdir(parents=True, exist_ok=True)
            m = np.abs(last).max() or 1.0
            img = np.clip((last / m * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8)
            img = np.kron(img.T[::-1], np.ones((10, 10), dtype=np.uint8))
            png_write(png_dir / f"{label}.png", img)
    out.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
