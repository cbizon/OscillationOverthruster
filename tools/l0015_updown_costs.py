"""Up-versus-down step cost of one nudge loop, from its ramp.jsonl, plus per-cycle
events per sphere (each cycle's audit.json row) for chosen Gamma values both ways.

usage: l0015_updown_costs.py OUT RAMP_JSONL GAMMA_LIST_FILE LOOP_DIR G[,G...] [--source TEXT]

RAMP_JSONL: the loop's ramp.jsonl (last row per step counts). GAMMA_LIST_FILE: the
comma-separated Gamma list the loop ran (index = step). LOOP_DIR holds
step-KKK-gG/audit.json for the Gamma values named (up and down step each), and
step-KKK-gG/summary.json for every step: its count of saves inside a cycle
(checkpoints_inside_cycle) is given for both directions, because saves inside a cycle
change the trajectory (E0289), so a step run with them is a different draw.
The up branch is the steps from the floor turn to the list's maximum, the way down after it.
"""
import argparse
import hashlib
import json
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("ramp")
ap.add_argument("gammas")
ap.add_argument("loop_dir")
ap.add_argument("per_cycle")
ap.add_argument("--source", default="")
a = ap.parse_args()


def sha(p):
    b = Path(p).read_bytes()
    return dict(path=str(p), sha256=hashlib.sha256(b).hexdigest(), bytes=len(b))


g = Path(a.gammas).read_text().strip().split(",")
top = max(range(len(g)), key=lambda i: float(g[i]))
rows = {}
for line in Path(a.ramp).read_text().splitlines():
    if line.strip():
        r = json.loads(line)
        rows[r["step"]] = r            # last row per step

up = {}
for k in range(top + 1):
    if k > 0 and float(g[k]) > float(g[k - 1]) and k in rows:
        up[g[k]] = k
up[g[top]] = top
table = []
for k in range(top + 1, len(g)):
    if k not in rows:
        continue
    d = rows[k]
    u = rows.get(up.get(g[k]))
    e = dict(gamma=float(g[k]), down_step=k, down_outcome=d["outcome"], down_cycles=d["cycles"],
             down_cpu_hours=round(d["cpu_seconds"] / 3600, 3))
    if u is not None:
        e.update(up_step=u["step"], up_outcome=u["outcome"], up_cycles=u["cycles"],
                 up_cpu_hours=round(u["cpu_seconds"] / 3600, 3))
        if d["outcome"] == "completed" and u["outcome"] == "completed":
            e["down_over_up"] = round(d["cpu_seconds"] / u["cpu_seconds"], 3)
    for side, kk in (("down", k), ("up", up.get(g[k]))):
        if kk is None:
            continue
        sp = Path(a.loop_dir) / ("step-%03d-g%s" % (kk, g[kk])) / "summary.json"
        if sp.exists():
            sj = json.loads(sp.read_text())
            e[side + "_saves_inside_cycle"] = sj.get("checkpoints_inside_cycle", 0)
            # where it ran: CPU-hours are comparable only between steps run on the same kind of machine
            e[side + "_engine_path"] = (sj.get("engine") or {}).get("path")
        ap_ = sp.parent / "audit.json"
        if ap_.exists():     # machine-independent cost: events per sphere summed over the step's cycles
            e[side + "_events_per_sphere"] = round(sum(r["events_per_particle"] for r in json.loads(ap_.read_text())), 1)
    if e.get("up_events_per_sphere") and e.get("down_events_per_sphere") and d["outcome"] == "completed":
        e["down_over_up_events"] = round(e["down_events_per_sphere"] / e["up_events_per_sphere"], 3)
    table.append(e)

per_cycle = {}
for gs in a.per_cycle.split(","):
    for branch, k in (("up", up.get(gs)), ("down", next((k for k in range(top + 1, len(g)) if g[k] == gs), None))):
        if k is None:
            continue
        p = Path(a.loop_dir) / ("step-%03d-g%s" % (k, gs)) / "audit.json"
        if not p.exists():
            continue
        au = json.loads(p.read_text())
        ev = [round(r["events_per_particle"], 1) for r in au]
        per_cycle["%s_%s" % (gs, branch)] = dict(
            step=k, cycles=len(ev), events_per_sphere_by_cycle=ev,
            total=round(sum(ev), 1), odd_cycles_total=round(sum(ev[0::2]), 1),
            even_cycles_total=round(sum(ev[1::2]), 1), largest=max(ev), file=sha(p))

json.dump(dict(source=a.source, ramp=sha(a.ramp), gammas=sha(a.gammas), top_step=top,
               steps_down_vs_up=table, per_cycle=per_cycle), open(a.out, "w"), indent=1)
print(json.dumps([t for t in table if t["gamma"] <= 5.1], indent=0))
for k, v in per_cycle.items():
    print(k, v["cycles"], v["total"], v["odd_cycles_total"], v["even_cycles_total"], v["largest"])
