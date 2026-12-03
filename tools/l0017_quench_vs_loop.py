"""Quench test (E0162) judged against the f* 0.27 settle-then-step loop (E0147).

usage: l0017_quench_vs_loop.py OUT_JSON

Reads only committed evidence:
  evidence/E0147-results.json   way-up and way-down last-100 amplitude per Gamma
                                (tools/settle_loop_gap.py), 25-cycle blocks
  evidence/E0162-interim.json   the five quench runs (seeds 11-15)
  evidence/E0196-results.json   1.8 continued to 700 cycles after the drop
  evidence/E0202-results.json   two more 1.85 seeds (16, 17)
  evidence/E0203-results.json   1.95 continued to 800 cycles after the drop
The end state of each target is the last step of its longest run. Gap = quench
end-state amplitude (last 100 cycles) minus the way-up amplitude (last 100
cycles). Way up counts as flat below band amplitude 0.5 D (the patterned
threshold of band variance 0.5 D^2 corresponds to amplitude about 0.7; every
flat way-up step here is under 0.1). Wander = max minus min of the 25-cycle
blocks in the last 100 cycles.
"""
import json
import sys
from pathlib import Path

EV = Path(__file__).resolve().parent.parent / "evidence"


def load(name):
    return json.loads((EV / name).read_text())


def wander(blocks):
    last = blocks[-4:]
    return round(max(last) - min(last), 4)


loop = load("E0147-results.json")
up = {}
down = {}
for s in loop["steps"]:
    (up if s["branch"] == "up" else down)[s["gamma"]] = s

interim = load("E0162-interim.json")
ends = {}
for j in interim["jobs"]:
    s = j["steps"][-1]
    ends.setdefault(s["gamma"], []).append(
        {"source": "E0162 seed %d" % j["seed"], "cycles_after_drop": s["cycles"],
         "A_last100": s["A_last100"], "wander_last100": s.get("wander_last100"),
         "shape": s["shape"]["shape"]})

e196 = load("E0196-results.json")["steps"][-1]
ends[1.8] = [{"source": "E0162 seed 12 continued (E0196)", "cycles_after_drop": 700,
              "A_last100": e196["A_last100"], "wander_last100": e196["wander_last100"],
              "shape": e196["shape"]["shape"]}]
e203 = load("E0203-results.json")["steps"][-1]
ends[1.95] = [{"source": "E0162 seed 15 continued (E0203)", "cycles_after_drop": 800,
               "A_last100": e203["A_last100"], "wander_last100": e203["wander_last100"],
               "shape": e203["shape"]["shape"]}]
for sd in load("E0202-results.json")["seeds"]:
    s = sd["steps"][-1]
    ends[1.85].append({"source": "E0202 seed %d" % sd["seed"], "cycles_after_drop": s["cycles"],
                       "A_last100": s["A_last100"], "wander_last100": s["wander_last100"],
                       "shape": s["shape"]["shape"],
                       "note": "Gamma 2.2 start %s" % sd["gamma22_shape"]})

rows = []
for g in sorted(ends):
    u = up[g]
    a_up = u["A_last100"]
    flat = a_up < 0.5
    row = {"gamma": g, "way_up_cycles": u["cycles"], "way_up_A_last100": round(a_up, 4),
           "way_up_wander_last100": wander(u["A_by_25_cycles"]), "way_up_flat": flat,
           "way_down_A_last100": round(down[g]["A_last100"], 4) if g in down else None,
           "quench": []}
    for e in ends[g]:
        e = dict(e)
        e["gap_vs_way_up"] = round(e["A_last100"] - a_up, 4)
        row["quench"].append(e)
    rows.append(row)

flat_rows = [r for r in rows if r["way_up_flat"]]
above = [r["gamma"] for r in flat_rows
         if any(q["gap_vs_way_up"] > 0.06 and q["A_last100"] >= 0.5 for q in r["quench"])]
out = {
    "experiment": "E0162",
    "what": __doc__.split("\n")[0],
    "made_by": "tools/l0017_quench_vs_loop.py",
    "targets": rows,
    "way_up_flat_at": [r["gamma"] for r in flat_rows],
    "flat_targets_where_quench_stays_patterned_above_way_up": above,
    "rule": "falsified if the quench stays patterned more than 0.06 D above the way up at two or "
            "more neighbouring target Gammas where the way up is flat",
}
Path(sys.argv[1]).write_text(json.dumps(out, indent=1) + "\n")
for r in rows:
    print(r["gamma"], "up", r["way_up_A_last100"], "flat" if r["way_up_flat"] else "patterned",
          "down", r["way_down_A_last100"],
          [(q["source"], q["A_last100"], q["gap_vs_way_up"], q["shape"]) for q in r["quench"]])
print("flat at", out["way_up_flat_at"], "quench patterned above way up at", above)
