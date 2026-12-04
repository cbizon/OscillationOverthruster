"""Collect ended E0149 jobs (resumed width-200 friction-off loops of E0074).

Usage: python3 -I tools/collect_e0149.py hatteras-166343 [hatteras-...]
Reads the mirror sequel-data/mirror/E0149/<job>/out/loop/step-*/ (summary.json,
counters.json), the E0149 job record and the cancelled E0074 job record of the same
f*, and the width-100 loop in evidence/E0060-results.json. Merges each loop into
evidence/E0149-results.json (one entry per f*, replaced when re-collected).

Checks per loop (lines/L0018/progress.md, checker Nov 29):
 1. every resumed step's counters.json has mu 0 and mu_override "0";
 2. first resumed step's CPU per cycle within 1.5 times the step before the cancel;
 3. loop CPU = E0074 job cpu_hours + E0149 job cpu_hours (recorded, not a sum of steps);
 4. every step's CPU against its 4 CPU-hour cap (largest use and its margin);
 plus outcome of every step (completed / stop) and completeness (213 steps).
"""
import json, hashlib, re, sys, statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "evidence"
M = Path.home() / "Projects/experiments/sequel-data/mirror/E0149"
OUT = EV / "E0149-results.json"
E0074_JOBS = {"0.57": 164668, "0.50": 164669, "0.44": 164670, "0.38": 164671,
              "0.33": 164672, "0.30": 164673, "0.27": 164674}

e60 = {float(l["f_star"]): l for l in json.load(open(EV / "E0060-results.json"))["loops"]}
res = json.load(open(OUT)) if OUT.exists() else {
    "experiment": "E0149", "line_id": "L0018",
    "source": "tools/collect_e0149.py over sequel-data/mirror/E0149/<job>/out/loop and job records",
    "loops": []}

for job in sys.argv[1:]:
    rec = json.load(open(EV / "E0149" / f"{job}.json"))
    cmd = " ".join(rec["command"])
    fstar = re.search(r"--fstar (\S+)", cmd).group(1)
    gammas = [float(g) for g in re.search(r"--gammas (\S+)", cmd).group(1).split(",")]
    top_i = gammas.index(7.0)
    old = json.load(open(EV / "E0074" / f"hatteras-{E0074_JOBS[fstar]}.json"))
    w100 = {s["step"]: s for s in e60[float(fstar)]["steps"]}
    d = M / job / "out" / "loop"
    steps, interrupted = [], []
    for sd in sorted(p for p in d.iterdir() if p.is_dir() and p.name.startswith("step-")):
        i = int(sd.name.split("-")[1])
        f = sd / "summary.json"
        s = json.load(open(f))
        if "outcome" not in s:
            interrupted.append(dict(step=i, gamma=gammas[i]))
            continue
        c = json.load(open(sd / "counters.json")) if (sd / "counters.json").exists() else {}
        cyc = max(s["cycles_completed"], 1)
        w = w100.get(i)
        steps.append(dict(step=i, gamma=s["gamma"], leg="up" if i <= top_i else "down",
                          resumed=s["engine"]["branch"] == "main",
                          engine_branch=s["engine"]["branch"], engine_commit=s["engine"]["commit"][:12],
                          outcome=s["outcome"], cycles=s["cycles_completed"], cap_cpu_h=s["max_cpu_hours"],
                          cpu_h=round(s["cpu_seconds"] / 3600, 3),
                          cpu_s_per_cycle=round(s["cpu_seconds"] / cyc, 1),
                          width100_cpu_s_per_cycle=w and w["cpu_seconds_per_cycle"] and round(w["cpu_seconds_per_cycle"], 1),
                          cost_ratio=w and w["cpu_seconds_per_cycle"] and round(s["cpu_seconds"] / cyc / w["cpu_seconds_per_cycle"], 2),
                          energy_gains=s["energy_gains"], audit_failures=len(s["audit_failures"]),
                          slow=len(s["slow_episodes"]), mu=c.get("mu"), mu_override=c.get("mu_override"),
                          sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
    res_steps = [s for s in steps if s["resumed"]]
    first = res_steps[0] if res_steps else None
    before = next((s for s in steps if s["step"] == first["step"] - 1), None) if first else None
    largest = max(steps, key=lambda s: s["cpu_h"])
    largest_res = max(res_steps, key=lambda s: s["cpu_h"]) if res_steps else None
    stops = [s for s in steps if s["outcome"] != "completed"]
    L = dict(f_star=fstar, job=job, artifact=rec.get("artifact_id"), slurm_state=rec["state"],
             elapsed=rec["elapsed"], e0074_job=f"hatteras-{E0074_JOBS[fstar]}",
             e0074_artifact=old.get("artifact_id"),
             steps_planned=len(gammas), steps_present=len(steps),
             steps_completed=sum(s["outcome"] == "completed" for s in steps),
             steps_resumed=len(res_steps), interrupted_steps=interrupted,
             stops=[{k: s[k] for k in ("step", "gamma", "leg", "outcome", "cycles", "cap_cpu_h", "cpu_h")} for s in stops],
             complete=len(steps) == len(gammas) and not stops and not interrupted,
             check1_mu0_all_resumed=all(s["mu"] == 0 and str(s["mu_override"]) == "0" for s in res_steps),
             check2_first_resumed=first and dict(step=first["step"], gamma=first["gamma"],
                                                 cpu_s_per_cycle=first["cpu_s_per_cycle"],
                                                 before_cancel=before and before["cpu_s_per_cycle"],
                                                 ratio=before and round(first["cpu_s_per_cycle"] / before["cpu_s_per_cycle"], 2),
                                                 within_1p5=before and first["cpu_s_per_cycle"] / before["cpu_s_per_cycle"] <= 1.5),
             check3_cpu_hours=dict(e0074_job=old["cpu_hours"], e0149_job=rec["cpu_hours"],
                                   loop_total=round(old["cpu_hours"] + rec["cpu_hours"], 2),
                                   sum_of_step_cpu_h=round(sum(s["cpu_h"] for s in steps), 2)),
             check4_step_cap=dict(cap_cpu_h=largest["cap_cpu_h"], largest_step=largest["step"],
                                  largest_gamma=largest["gamma"], largest_leg=largest["leg"],
                                  largest_cpu_h=largest["cpu_h"],
                                  largest_resumed_step=largest_res and largest_res["step"],
                                  largest_resumed_gamma=largest_res and largest_res["gamma"],
                                  largest_resumed_cpu_h=largest_res and largest_res["cpu_h"],
                                  any_cap_stop=any(s["outcome"] == "cap" or "cap" in str(s["outcome"]) for s in stops)),
             energy_gains_any_step=sum(s["energy_gains"] for s in steps),
             audit_failures_any_step=sum(s["audit_failures"] for s in steps),
             slow_episodes_any_step=sum(s["slow"] for s in steps),
             cost_ratio_resumed_steps_median=res_steps and statistics.median(s["cost_ratio"] for s in res_steps if s["cost_ratio"]),
             cost_ratio_down_leg_median=statistics.median(s["cost_ratio"] for s in steps if s["leg"] == "down" and s["cost_ratio"]),
             cost_ratio_up_leg_median=statistics.median(s["cost_ratio"] for s in steps if s["leg"] == "up" and s["cost_ratio"]),
             width100_loop=dict(name=e60[float(fstar)]["name"], state=e60[float(fstar)]["state"],
                                steps_completed=e60[float(fstar)]["steps_completed"],
                                cpu_hours=e60[float(fstar)]["cpu_hours"]),
             steps=steps)
    res["loops"] = [l for l in res["loops"] if l["f_star"] != fstar] + [L]
    res["loops"].sort(key=lambda l: -float(l["f_star"]))

# Running loops (checker Nov 30): progress read from the mirror, so it can be cited.
RUNNING = {"hatteras-166354": "0.33", "hatteras-166357": "0.30", "hatteras-166359": "0.27"}
done_f = {l["f_star"] for l in res["loops"]}
prog = []
for job, fs in RUNNING.items():
    d = M / job / "out" / "loop"
    if fs in done_f or not d.exists():
        continue
    st = []
    for sd in sorted(p for p in d.iterdir() if p.is_dir() and p.name.startswith("step-")):
        s = json.load(open(sd / "summary.json")) if (sd / "summary.json").exists() else {}
        if "outcome" in s:
            st.append(dict(step=int(sd.name.split("-")[1]), gamma=s["gamma"], outcome=s["outcome"],
                           cpu_h=round(s["cpu_seconds"] / 3600, 3), branch=s["engine"]["branch"]))
    last = max(st, key=lambda x: x["step"]) if st else None
    res_st = [x for x in st if x["branch"] == "main"]
    big = max(res_st, key=lambda x: x["cpu_h"]) if res_st else None
    prog.append(dict(f_star=fs, job=job, read_at=__import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
                     steps_finished=len(st), steps_planned=213,
                     last_step=last and dict(step=last["step"], gamma=last["gamma"],
                                             leg="up" if last["step"] <= 106 else "down"),
                     stops=[x for x in st if x["outcome"] != "completed"],
                     largest_resumed_step=big and dict(step=big["step"], gamma=big["gamma"], cpu_h=big["cpu_h"])))
res["in_progress"] = prog

# Totals over the collected loops (cited by E0149's outcome).
Ls = res["loops"]
res["summary"] = dict(
    loops_collected=len(Ls), loops_complete=sum(l["complete"] for l in Ls),
    f_stars=[l["f_star"] for l in Ls],
    resumed_steps_total=sum(l["steps_resumed"] for l in Ls),
    stops_total=sum(len(l["stops"]) for l in Ls),
    check1_all=all(l["check1_mu0_all_resumed"] for l in Ls),
    check2_ratio_range=[min(l["check2_first_resumed"]["ratio"] for l in Ls),
                        max(l["check2_first_resumed"]["ratio"] for l in Ls)],
    e0149_job_cpu_hours_total=round(sum(l["check3_cpu_hours"]["e0149_job"] for l in Ls), 2),
    loop_total_cpu_hours=[l["check3_cpu_hours"]["loop_total"] for l in Ls],
    largest_resumed_step_cpu_h_max=max(l["check4_step_cap"]["largest_resumed_cpu_h"] for l in Ls),
    energy_gains=sum(l["energy_gains_any_step"] for l in Ls),
    audit_failures=sum(l["audit_failures_any_step"] for l in Ls),
    slow_episodes=sum(l["slow_episodes_any_step"] for l in Ls),
    cost_ratio_up_median_range=[min(l["cost_ratio_up_leg_median"] for l in Ls), max(l["cost_ratio_up_leg_median"] for l in Ls)],
    cost_ratio_down_median_range=[min(l["cost_ratio_down_leg_median"] for l in Ls), max(l["cost_ratio_down_leg_median"] for l in Ls)])

json.dump(res, open(OUT, "w"), indent=1)
for L in res["loops"]:
    print(json.dumps({k: v for k, v in L.items() if k != "steps"}, indent=1))
