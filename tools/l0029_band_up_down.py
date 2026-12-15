"""Pattern strength (band variance) going down against going up, per loop.

usage: python3 tools/l0029_band_up_down.py SURVEY.json OUT.json

SURVEY.json is a combined tools/l0013_phase_survey.py output (evidence/E0294-survey-*.json).
For every Gamma a loop has visited on its way down from 7.0, gives band
variance (square sphere diameters) going up and going down, their ratio, and
the strongest wave (k_peak, box wavelengths) in each direction.  Steps not
completed (the running step) are marked.
"""
import json
import sys


def main(survey, out_path):
    loops = json.load(open(survey))["loops"]
    out = []
    for L in loops:
        st = L["steps"]
        up = {s["gamma"]: s for s in st if s["direction"] in ("start", "up")}
        rows = []
        for s in st:
            if s["direction"] != "down" or s["gamma"] not in up:
                continue
            u = up[s["gamma"]]
            bu, bd = u.get("band_variance"), s.get("band_variance")
            rows.append({"gamma": s["gamma"], "band_variance_up": bu, "band_variance_down": bd,
                         "down_over_up": round(bd / bu, 3) if bu and bd is not None else None,
                         "k_peak_up": u.get("k_peak"), "k_peak_down": s.get("k_peak"),
                         "down_completed": s.get("outcome") == "completed"})
        if rows:
            done = [r["down_over_up"] for r in rows if r["down_completed"] and r["down_over_up"] is not None]
            out.append({"f_star": L["f_star"], "steps": rows,
                        "ratio_range_completed": [min(done), max(done)] if done else None})
            print(L["f_star"], len(rows), "completed down steps ratio range", out[-1]["ratio_range_completed"])
    json.dump({"source": survey, "loops": out}, open(out_path, "w"), indent=1)
    print("wrote", out_path)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
