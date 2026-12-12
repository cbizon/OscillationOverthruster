"""Was each loop's newest saved state taken inside a cycle?  (E0294 save check)

For the newest step summary of each E0294 loop: CPU s at the save minus the CPU s its
completed cycles would cost at the previous finished step's rate (CPU s per collision-
per-sphere times the collisions per sphere of the completed cycles, from audit.json).
A large positive excess means the save was written partway into the next cycle, since
summary.json is rewritten only at a save.  Rate differences between steps make this an
estimate; read only excesses that are large compared with the completed cycles' cost.
usage: python3 tools/l0029_save_excess.py OUT.json [MIRROR_DIR]
"""
import json, os, sys, glob
out = sys.argv[1]
mirror = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/Projects/experiments/sequel-data/mirror/E0294")
rows = []
for job in sorted(glob.glob(mirror + "/hatteras-*")):
    steps = sorted(glob.glob(job + "/out/loop/step-*/summary.json"))
    if len(steps) < 2:
        continue
    def load(p):
        s = json.load(open(p)); a = json.load(open(os.path.join(os.path.dirname(p), "audit.json")))
        return s, [r["events_per_particle"] for r in a]
    s, ev = load(steps[-1])
    if "cycles_completed" not in s:
        continue  # a step that has just started (stub summary): nothing saved inside it yet
    rate = None
    for p in reversed(steps[:-1]):
        sp, evp = load(p)
        if sp["outcome"] == "completed" and sum(evp) > 0:
            rate = sp["cpu_seconds"] / sum(evp); prev = sp["gamma"]; break
    done = s["cycles_completed"]
    est = rate * sum(ev[:done]) if rate else None
    rows.append({"f_star": s["f_star"], "gamma": s["gamma"], "cycles_completed": done,
                 "cpu_seconds_at_save": round(s["cpu_seconds"], 1),
                 "rate_from_step_gamma": prev, "cpu_s_per_collision_per_sphere": round(rate, 3),
                 "estimated_cpu_s_of_completed_cycles": round(est, 1),
                 "excess_cpu_s": round(s["cpu_seconds"] - est, 1),
                 "excess_over_estimate": round((s["cpu_seconds"] - est) / est, 2)})
rows.sort(key=lambda r: r["f_star"])
json.dump({"method": __doc__, "rows": rows}, open(out, "w"), indent=1)
for r in rows:
    print(r["f_star"], r["gamma"], r["cycles_completed"], r["cpu_seconds_at_save"], r["estimated_cpu_s_of_completed_cycles"], r["excess_cpu_s"], r["excess_over_estimate"])
