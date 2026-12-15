"""Report L0029's running jobs from the mirror (small files only).

usage: python3 tools/l0029_mirror_report.py loops OUT.json
       python3 tools/l0029_mirror_report.py pilot OUT.json

loops: for each loop (E0274, continued as E0294; newest job per f*), holds finished, the hold now running, and per hold
       (last eight) Gamma, cycles done, CPU seconds per cycle and what the
       price (tools/l0029_price.py) assumed for it, events per
       sphere per cycle, soft spring contacts made and hard pair collisions
       per cycle, and referee energy residual per cycle (all from audit.json),
       worst referee residual.
pilot: for each E0273 pilot run, Gamma, f*, and every cycle's referee energy
       residual and events per sphere, from its audit.json.
"""
import glob
import json
import os
import sys

MIRROR = os.path.expanduser("~/Projects/experiments/sequel-data/mirror")
LOOP_EXPERIMENTS = ("E0274", "E0294")   # first jobs, then continuations


def load(p):
    with open(p) as f:
        return json.load(f)


def hold_row(step_dir):
    s = load(os.path.join(step_dir, "summary.json"))
    a = load(os.path.join(step_dir, "audit.json"))
    if "cycles_completed" not in s:
        # a hold that has just started: ramp.py writes a stub summary first
        s = {"gamma": s["ramp"]["gamma"], "f_star": s.get("f_star"), "outcome": "running",
             "cycles_completed": 0, "cpu_seconds": s.get("cpu_seconds", 0.0),
             "worst_referee_residual": None, "energy_gains": 0}
    n = s["cycles_completed"]
    return {
        "step": os.path.basename(step_dir),
        "gamma": s["gamma"],
        "outcome": s["outcome"],
        "cycles_completed": n,
        "cpu_seconds": round(s["cpu_seconds"], 1),
        "cpu_seconds_per_cycle": round(s["cpu_seconds"] / n, 1) if n else None,
        "events_per_sphere_by_cycle": [round(c["events_per_particle"], 1) for c in a],
        "springs_made_by_cycle": [c["springs_made"] for c in a],
        "hard_pair_collisions_by_cycle": [c["hard_pair"] for c in a],
        "referee_residual_by_cycle": [round(c["referee_residual_rel"], 4) for c in a],
        "worst_referee_residual": s["worst_referee_residual"],
        "energy_gains": s["energy_gains"],
    }


def priced(f_star, gamma):
    """CPU s per cycle the committed price (tools/l0029_price.py) assumed."""
    import math
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import l0029_price as lp
    near = min(lp.ANCHORS, key=lambda m: abs(math.log(m) - math.log(f_star)))
    return round(lp.cost(lp.ANCHORS[near], gamma), 1)


def loops():
    out = []
    # E0274 holds the first 5-day jobs, E0294 their continuations (each a full copy of
    # the loop plus new holds); per f* the newest job wins.  Folders without a loop
    # (the pattern-survey jobs filed under E0274) are skipped.
    latest = {}
    for exp in LOOP_EXPERIMENTS:
        for d in sorted(glob.glob(os.path.join(MIRROR, exp, "hatteras-*")),
                        key=lambda p: int(p.rsplit("-", 1)[1])):
            steps = [s for s in sorted(glob.glob(os.path.join(d, "out", "loop", "step-*")))
                     if os.path.isdir(s)]
            if steps:
                latest[load(os.path.join(steps[0], "summary.json"))["f_star"]] = d
    for d in sorted(latest.values(), key=lambda p: os.path.basename(p)):
        steps = sorted(glob.glob(os.path.join(d, "out", "loop", "step-*")))
        steps = [s for s in steps if os.path.isdir(s)]
        rows = [hold_row(s) for s in steps]
        f_star = load(os.path.join(steps[0], "summary.json"))["f_star"]
        for r in rows:
            r["priced_cpu_seconds_per_cycle"] = priced(f_star, r["gamma"])
        done = [r for r in rows if r["outcome"] != "running"]
        out.append({
            "job": os.path.basename(os.path.dirname(d)) + "/" + os.path.basename(d),
            "f_star": f_star,
            "holds_finished": len(done),
            "running": rows[-1] if rows and rows[-1]["outcome"] == "running" else None,
            "cpu_hours_so_far": round(sum(r["cpu_seconds"] for r in rows) / 3600, 1),
            "priced_cpu_hours_for_same_cycles": round(sum(r["priced_cpu_seconds_per_cycle"] * r["cycles_completed"]
                                                          for r in rows) / 3600, 1),
            # Worst audit miss over every step of the loop (not only the last 8), so
            # the daily report reads it fresh each run instead of carrying it forward.
            "worst_referee_residual_all_steps": worst_row(rows),
            "energy_gains_all_steps": sum(r["energy_gains"] or 0 for r in rows),
            "positive_residual_cycles_all_steps": sum(1 for r in rows for x in r["referee_residual_by_cycle"]
                                                      if x is not None and x > 0),
            # Every step's CPU cost next to its worst audit miss, so how the two relate
            # is read, not assumed: [Gamma, direction, cycles, CPU s a cycle, worst miss %].
            "cost_vs_miss_columns": ["gamma", "direction", "cycles", "cpu_s_per_cycle", "worst_miss_pct"],
            "cost_vs_miss": cost_vs_miss(rows),
            "last_holds": rows[-8:],
        })
    allw = [dict(f_star=o["f_star"], **o["worst_referee_residual_all_steps"]) for o in out]
    print("worst residual by loop:", [(w["f_star"], w["gamma"], w["direction"], round(100 * w["worst"], 2), w["outcome"][:3])
                                      for w in allw])
    return out


def cost_vs_miss(rows):
    out, prev_g, direction = [], None, "up"
    for r in rows:
        if prev_g is not None and r["gamma"] < prev_g:
            direction = "down"
        prev_g = r["gamma"]
        w = r["worst_referee_residual"]
        out.append([r["gamma"], direction, r["cycles_completed"], r["cpu_seconds_per_cycle"],
                    None if w is None else round(100 * w, 2)])
    return out


def worst_row(rows):
    """The step with the largest worst referee residual, with its Gamma and direction."""
    best, prev_g, direction = None, None, "up"
    for r in rows:
        if prev_g is not None and r["gamma"] < prev_g:
            direction = "down"
        prev_g = r["gamma"]
        w = r["worst_referee_residual"]
        if w is not None and (best is None or w > best["worst"]):
            best = {"worst": w, "gamma": r["gamma"], "direction": direction, "outcome": r["outcome"]}
    return best


def pilot():
    out = []
    for d in sorted(glob.glob(os.path.join(MIRROR, "E0273", "hatteras-*"))):
        run = os.path.join(d, "out", "run")
        s = load(os.path.join(run, "summary.json"))
        a = load(os.path.join(run, "audit.json"))
        out.append({
            "job": os.path.basename(os.path.dirname(d)) + "/" + os.path.basename(d),
            "gamma": s["gamma"],
            "f_star": s["f_star"],
            "outcome": s["outcome"],
            "referee_residual_by_cycle": [c["referee_residual_rel"] for c in a],
            "events_per_sphere_by_cycle": [round(c["events_per_particle"], 1) for c in a],
            "energy_gains": sum(c["energy_gains"] for c in a),
        })
    return sorted(out, key=lambda r: (r["gamma"], r["f_star"]))


if __name__ == "__main__":
    kind, path = sys.argv[1], sys.argv[2]
    data = {"loops": loops, "pilot": pilot}[kind]()
    with open(path, "w") as f:
        json.dump({"source": "mirror of hatteras jobs, " + kind, "rows": data}, f, indent=1)
    print("wrote", path)
