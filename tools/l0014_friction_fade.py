"""E0193: does the pattern with friction fade before the friction run stops,
and is the fade separable from the engine slowing down before it stops?

Inputs
  evidence/E0187-results.json      per-step labels, friction and friction off
  FETCH/A0068/main-3d-f<f>/ramp.jsonl and step-*/summary.json
                                   (program fetch of the small files of A0068)

Outputs
  evidence/E0193-results.json
  lines/L0014/friction-fade.svg    pattern-band variance and engine cost per
                                   cycle against Gamma, way up, f* 0.30-0.84

usage: python3 tools/l0014_friction_fade.py FETCH_DIR
"""
import hashlib
import json
import math
import sys
from pathlib import Path

ONSET = 0.1      # whole-layer every-two-cycle ratio that marks onset (as E0187 (b))
G_REF = (3.5, 3.7)   # reference window for engine cost per cycle


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(fetch):
    fetch = Path(fetch).expanduser()
    ev = json.load(open("evidence/E0187-results.json"))
    out = {"experiment": "E0193", "inputs": {"evidence/E0187-results.json": sha("evidence/E0187-results.json")},
           "fetched_files": {}, "by_f_star": {}}
    for lp in ev["loops"]:
        f = lp["f_star"]
        if f < 0.29:
            continue
        key = f"{f:.2f}"
        ld = fetch / "A0068" / f"main-3d-f{key}"
        ramp = [json.loads(x) for x in open(ld / "ramp.jsonl")]
        out["fetched_files"][f"main-3d-f{key}/ramp.jsonl"] = sha(ld / "ramp.jsonl")
        ramp_by_step = {r["step"]: r for r in ramp}
        # way up = steps after the lowest Gamma of the loop
        low_i = min(range(len(ramp)), key=lambda i: ramp[i]["gamma"])
        rows = []
        for row in lp["steps"]:
            si = int(row["step"].split("-")[1])
            if si <= ramp[low_i]["step"] or row["gamma"] < 3.3:
                continue
            r = ramp_by_step.get(si, {})
            sm = ld / row["step"] / "summary.json"
            epc = None
            if sm.exists():
                out["fetched_files"][f"main-3d-f{key}/{row['step']}/summary.json"] = sha(sm)
                epc = json.load(open(sm)).get("events_per_particle_cycle")
            cyc = r.get("cycles")
            rows.append({
                "step": row["step"], "gamma": row["gamma"],
                "var_friction": row.get("short_var"), "var_off": (row.get("off") or {}).get("short_var"),
                "zcm_f2_ratio_friction": row.get("zcm_f2_ratio"),
                "zcm_f2_ratio_off": (row.get("off") or {}).get("zcm_f2_ratio"),
                "outcome": r.get("outcome"), "cycles": cyc,
                "cpu_s_per_cycle": (r["cpu_seconds"] / cyc) if cyc else None,
                "slow_episodes": r.get("slow_episodes"),
                "events_per_particle_cycle": epc,
            })
        rows.sort(key=lambda x: x["gamma"])
        last_failed = ramp[-1] if ramp[-1]["outcome"] != "completed" else None
        ref = [x["cpu_s_per_cycle"] for x in rows if G_REF[0] - 1e-9 <= x["gamma"] <= G_REF[1] + 1e-9
               and x["cpu_s_per_cycle"] and x["cycles"] == 25]
        ref_e = [x["events_per_particle_cycle"] for x in rows if G_REF[0] - 1e-9 <= x["gamma"] <= G_REF[1] + 1e-9
                 and x["events_per_particle_cycle"] and x["cycles"] == 25]
        cref = sorted(ref)[len(ref) // 2] if ref else None
        eref = sorted(ref_e)[len(ref_e) // 2] if ref_e else None
        for x in rows:
            x["cost_ratio"] = round(x["cpu_s_per_cycle"] / cref, 2) if (cref and x["cpu_s_per_cycle"]) else None
            x["events_ratio"] = (round(x["events_per_particle_cycle"] / eref, 2)
                                 if (eref and x["events_per_particle_cycle"]) else None)
        # complete steps with a label
        lab = [x for x in rows if x["var_friction"] is not None and x["cycles"] == 25]
        onset = next((x for x in lab if (x["zcm_f2_ratio_friction"] or 0) >= ONSET), None)
        res = {"rows": rows, "reference_cpu_s_per_cycle": cref, "reference_events_per_particle_cycle": eref,
               "final_step": last_failed}
        if onset:
            after = [x for x in lab if x["gamma"] >= onset["gamma"] - 1e-9]
            # peak at or after onset, allowing the step just before onset
            before = [x for x in lab if x["gamma"] < onset["gamma"] - 1e-9][-1:]
            cand = before + after
            peak = max(cand, key=lambda x: x["var_friction"])
            last = lab[-1]
            n_fall = 0
            for a, b in zip(lab[::-1][1:], lab[::-1]):
                if b["var_friction"] < a["var_friction"]:
                    n_fall += 1
                else:
                    break
            last3 = lab[-3:]
            clean_last3 = [x for x in lab if x["gamma"] >= peak["gamma"] and (x["cost_ratio"] or 0) <= 2
                           and (x["slow_episodes"] or 0) == 0]
            # fade measured only over steps that ran at normal cost
            clean_last = clean_last3[-1] if clean_last3 else None
            res.update({
                "onset_gamma_friction": onset["gamma"],
                "peak_gamma": peak["gamma"], "peak_var": peak["var_friction"],
                "last_complete_gamma": last["gamma"], "last_var": last["var_friction"],
                "peak_to_last_var_ratio": round(peak["var_friction"] / last["var_friction"], 2),
                "peak_to_last_height_ratio": round(math.sqrt(peak["var_friction"] / last["var_friction"]), 2),
                "consecutive_falling_steps_at_end": n_fall,
                "off_var_at_peak_gamma": peak["var_off"], "off_var_at_last_gamma": last["var_off"],
                "last3": [{k: x[k] for k in ("gamma", "cycles", "slow_episodes", "cost_ratio", "events_ratio",
                                             "var_friction", "var_off")} for x in last3],
                "last3_any_cost_over_2x": any((x["cost_ratio"] or 0) > 2 or (x["events_ratio"] or 0) > 2
                                              for x in last3),
                "last3_any_slow_episode": any((x["slow_episodes"] or 0) > 0 for x in last3),
                "fade_over_normal_cost_steps": (None if not clean_last else {
                    "to_gamma": clean_last["gamma"],
                    "var_ratio": round(peak["var_friction"] / clean_last["var_friction"], 2)}),
            })
        out["by_f_star"][key] = res
    # judgement
    fade = [k for k in ("0.38", "0.44", "0.50", "0.57", "0.65", "0.74")
            if out["by_f_star"].get(k, {}).get("peak_to_last_var_ratio", 0) >= 2]
    fade_clean = [k for k in fade
                  if (out["by_f_star"][k].get("fade_over_normal_cost_steps") or {}).get("var_ratio", 0) >= 2]
    stall_tied = [k for k in fade if out["by_f_star"][k]["last3_any_cost_over_2x"]
                  or out["by_f_star"][k]["last3_any_slow_episode"]]
    out["judgement"] = {
        "fade_factor_2_at": fade, "fade_part_falsified": len(fade) < 3,
        "fades_where_last3_cost_over_2x_or_slow": stall_tied,
        "stall_part_falsified": bool(stall_tied),
        "fade_factor_2_using_only_normal_cost_steps": fade_clean,
    }
    Path("evidence/E0193-results.json").write_text(json.dumps(out, indent=1) + "\n")
    draw(out, "lines/L0014/friction-fade.svg")


def draw(out, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 8, "svg.fonttype": "none"})
    keys = [k for k in out["by_f_star"] if k >= "0.38"]
    fig, axs = plt.subplots(2, len(keys), figsize=(1.9 * len(keys), 4.4), sharex=True,
                            gridspec_kw={"height_ratios": [2, 1]})
    for j, k in enumerate(keys):
        rows = [x for x in out["by_f_star"][k]["rows"] if x["var_friction"] is not None]
        g = [x["gamma"] for x in rows]
        a, b = axs[0, j], axs[1, j]
        a.plot(g, [x["var_friction"] for x in rows], "o-", ms=3, color="#2a78d6", label="friction")
        a.plot(g, [x["var_off"] for x in rows], "s-", ms=3, color="#eb6834", label="friction off")
        part = [x for x in rows if x["cycles"] != 25]
        a.plot([x["gamma"] for x in part], [x["var_friction"] for x in part], "o", ms=6, mfc="none",
               color="#0b0b0b", label="step cut short")
        on = out["by_f_star"][k].get("onset_gamma_friction")
        if on:
            for ax in (a, b):
                ax.axvline(on, color="#7b4fc4", lw=0.8, ls="--")
        a.set_yscale("log")
        a.set_ylim(0.003, 10)
        a.set_title(f"f* {k}")
        cr = [(x["gamma"], x["cost_ratio"]) for x in out["by_f_star"][k]["rows"] if x["cost_ratio"]]
        b.semilogy([c[0] for c in cr], [c[1] for c in cr], "o-", ms=3, color="#52514e")
        b.axhline(2, color="#b9b8b2", lw=0.8)
        b.set_ylim(0.5, 50)
        b.set_xlabel("Gamma (way up)")
        if j == 0:
            a.set_ylabel("pattern-band variance (D^2)")
            b.set_ylabel("CPU per cycle\n/ at Gamma 3.5-3.7")
            a.legend(fontsize=6.5, loc="lower left")
    fig.suptitle("Pattern strength with and without friction as the whole layer starts landing every other cycle "
                 "(dashed line), and the friction run's cost per cycle\n"
                 "Fast pass, 25 cycles a step, one seed. Friction: baseline fast pass (L0016's data); "
                 "labels evidence/E0187-results.json, cost from its step records; drawn by "
                 "tools/l0014_friction_fade.py, 2026-12-01", fontsize=7.5)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(path)


if __name__ == "__main__":
    main(sys.argv[1])
