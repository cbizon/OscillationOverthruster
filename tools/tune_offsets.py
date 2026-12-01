"""L0020: pooled offsets of grapenuts settings from the engine's fresh seeds.

Reads the engine's runs from evidence/E0184-results.json (setting "engine")
and the grapenuts runs of one or more scatter results (tools/tune_scatter.py
output), and for every grapenuts setting gives, per bulk quantity, the mean
and spread of the offset in baseline block deviations, the difference from
the engine's mean, and Welch's t; plus runs beyond the limit.

    python3 tools/tune_offsets.py evidence/E0184-results.json evidence/E0199-results.json --out evidence/E0199-offsets.json
"""
import argparse, json, statistics as st
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("results", nargs="+", type=Path)
ap.add_argument("--out", type=Path, required=True)
a = ap.parse_args()
rows = []
for p in a.results:
    for r in json.loads(p.read_text())["rows"]:
        if "sigmas" in r and r.get("source") == json.loads(p.read_text())["experiment"]:
            rows.append(dict(r, file=str(p)))
eng = [r for r in rows if r["setting"] == "engine"]
out = {"tool": "tools/tune_offsets.py", "inputs": [str(p) for p in a.results],
       "engine_runs": len(eng), "engine_fails": sum(not r["passes"] for r in eng), "settings": {}}
seen = set()
for r in rows:
    s = r["setting"]
    if s == "engine" or s in seen:
        continue
    seen.add(s)
    g = [x for x in rows if x["setting"] == s and x["file"] == r["file"]]
    d = {"runs": len(g), "fails": sum(not x["passes"] for x in g),
         "failing_seeds": {x["seed"]: {k: round(v, 2) for k, v in x["sigmas"].items() if abs(v) > 3.62} for x in g if not x["passes"]},
         "per_quantity": {}}
    for q in eng[0]["sigmas"]:
        e = [x["sigmas"][q] for x in eng]; gg = [x["sigmas"][q] for x in g]
        me, mg, se, sg = st.mean(e), st.mean(gg), st.stdev(e), st.stdev(gg)
        d["per_quantity"][q] = dict(engine_mean=me, engine_sd=se, grapenuts_mean=mg, grapenuts_sd=sg,
                                    difference=mg - me, welch_t=(mg - me) / (se**2/len(e) + sg**2/len(gg)) ** 0.5)
    out["settings"][s] = d
a.out.write_text(json.dumps(out, indent=1))
for s, d in out["settings"].items():
    print(s, f"{d['fails']}/{d['runs']}", {q: (round(v['difference'], 2), round(v['welch_t'], 1)) for q, v in d["per_quantity"].items()}, d["failing_seeds"])


def pooled(rows, eng, settings):
    """Offsets of the runs of several grapenuts settings taken together."""
    g = [x for x in rows if x["setting"] in settings]
    res = {"settings": settings, "runs": len(g), "fails": sum(not x["passes"] for x in g), "per_quantity": {}}
    for q in eng[0]["sigmas"]:
        e = [x["sigmas"][q] for x in eng]; gg = [x["sigmas"][q] for x in g]
        me, mg, se, sg = st.mean(e), st.mean(gg), st.stdev(e), st.stdev(gg)
        res["per_quantity"][q] = dict(difference=mg - me, grapenuts_sd=sg,
                                      welch_t=(mg - me) / (se**2/len(e) + sg**2/len(gg)) ** 0.5)
    return res


pools = {"stiffness 1e8 (5, 20, 80 kicks)": ["1e+08/5", "1e+08/20", "1e+08/80"],
         "stiffness 1e10 (20, 80, 320 kicks)": ["1e+10/20", "1e+10/80", "1e+10/320"],
         "stiffness 1e10 (10, 20, 80, 320 kicks)": ["1e+10/10", "1e+10/20", "1e+10/80", "1e+10/320"]}
out["pooled"] = {}
for name, ss in pools.items():
    if all(s in out["settings"] for s in ss):
        out["pooled"][name] = p = pooled(rows, eng, ss)
        print(name, f"{p['fails']}/{p['runs']}", {q: (round(v['difference'], 2), round(v['welch_t'], 1)) for q, v in p["per_quantity"].items()})
a.out.write_text(json.dumps(out, indent=1))
