"""Strength of chosen Fourier modes of the layer's height, per block of cycles.

usage: l0017_mode_amplitudes.py OUT_JSON LABEL=STEPDIR/fields.npz ... [--block 100]

What it measures, for one loop step (fields.npz from tools/field_recorder.py,
four height frames a cycle, frame 0 the start):

1. Take the frame at drive phase quarter 3 of each cycle c (chosen from the
   recorded frame times: time/T - c = 0.75), the phase at which the height
   scatter is largest in these runs, and remove its mean.
2. Fourier transform it over the periodic box (n x n bins). The strength of
   mode k is 2|F_k|/n^2 in diameters (D): the peak height of a single
   sinusoid with that wave vector.
3. Two groups of modes, each reduced to its strongest member in that frame:
   - half_box: wave vectors (2,0) and (0,2), wavelength half the box (50 D in
     a 100 D box);
   - square_modes: (3,0), (0,3), (2,2) and (2,-2), the wave vectors of the
     squares seen at f* 0.27 (wavelength 33 D along the axes, 35 D along the
     diagonals).
   Also height_std, the scatter of the mean-removed frame.
4. Average each over the cycles of a block (default 100 cycles).

Rows written per step: [first cycle of block, half_box, square_modes,
height_std], all in D, rounded to 3 decimals.
"""
import json
import sys

import numpy as np

HALF_BOX = [(2, 0), (0, 2)]
SQUARE = [(3, 0), (0, 3), (2, 2), (2, -2)]


def rows(path, block):
    d = np.load(path)
    F = d["field"].astype(float)
    T = float(d["T"])
    ft = d["field_time"]
    n = F.shape[1]
    q3 = np.flatnonzero(np.rint((ft % T) / T * 4).astype(int) % 4 == 3)
    q3 = q3[np.argsort(ft[q3])]
    cycles = len(q3)
    per = []
    for c in range(cycles):
        h = F[q3[c]]
        h = h - h.mean()
        A = 2 * np.abs(np.fft.fft2(h)) / h.size
        per.append((max(A[i % n, j % n] for i, j in HALF_BOX),
                    max(A[i % n, j % n] for i, j in SQUARE),
                    h.std()))
    per = np.array(per)
    out = []
    for b in range(0, cycles - block + 1, block):
        m = per[b:b + block].mean(axis=0)
        out.append([b] + [round(float(x), 3) for x in m])
    return out


def main(argv):
    block = 100
    if "--block" in argv:
        i = argv.index("--block")
        block = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    res = {"what": __doc__.split("usage")[0].strip(), "block_cycles": block,
           "columns": ["first_cycle", "half_box", "square_modes", "height_std"]}
    for item in argv[1:]:
        label, path = item.split("=", 1)
        res[label] = rows(path, block)
        for r in res[label]:
            print(label, r)
    json.dump(res, open(argv[0], "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
