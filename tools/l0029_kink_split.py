"""Static and alternating parts of the box-wide wave, per phase  (L0029, E0294)

Reads a kink-check output (tools/l0029_kink_check.py) and, for each height
field and each of the four stored phases, splits the cycle-by-cycle signed
amplitude of the box-wide wave s_1..s_25 into
  static part       = mean of s (a tilt or heap that keeps its side),
  alternating part  = mean over neighbouring cycles of |s_i - s_{i+1}| / 2
                      (two halves swapping every cycle: a kink-like wave),
both in particle diameters (D), over the first and the last ten cycles of the
25-cycle step, so growth inside a step shows.

usage: python3 tools/l0029_kink_split.py KINK.json OUT.json
"""
import json
import sys


def parts(s):
    st = sum(s) / len(s)
    alt = sum(abs(a - b) for a, b in zip(s, s[1:])) / (2 * (len(s) - 1))
    return round(st, 3), round(alt, 3)


src, out = sys.argv[1], sys.argv[2]
rows = json.load(open(src))["rows"]
res = {}
for k, r in rows.items():
    res[k] = {"source": r["source"], "by_phase": {}}
    for p, b in r["by_phase"].items():
        s = b["signed_amplitude_D"]
        a0, b0 = parts(s[:10])
        a1, b1 = parts(s[-10:])
        sa, sb = parts(s)
        res[k]["by_phase"][p] = dict(static_D=sa, alternating_D=sb,
                                     first10_static_D=a0, first10_alternating_D=b0,
                                     last10_static_D=a1, last10_alternating_D=b1)
        print(k, p, "static %.3f alt %.3f | first10 %.3f/%.3f last10 %.3f/%.3f" % (sa, sb, a0, b0, a1, b1))
json.dump({"what": __doc__.strip(), "input": src, "rows": res}, open(out, "w"), indent=1)
print("wrote", out)
