"""L0020 tuning: one table per grapenuts setting, from the bulk judge output.

Reads one or more judge files written by tools/tune_judge.py and writes a
Markdown page with, for each (stiffness, kicks per contact time) setting and
each grid condition and seed: survival, bulk verdict against the baseline,
the quantity furthest from the baseline, the energy error (net over the run
and the range of single cycles, both signs, as a fraction of the booked
throughput with the springs' dissipation counted), the share of whole
contacts that gained energy, the largest overlap, and CPU seconds per cycle
beside the baseline's (sequel's engine on Hatteras, from its own run summary).

    uv run python tools/tune_tables.py evidence/L0020-judge-2026-12-02.json --trend evidence/L0020-no-baseline-trend.json \
        --states evidence/E0175-states.json --out lines/L0020/pinned/tuning-tables.md
"""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

MIRROR = Path("~/Projects/experiments/sequel-data/mirror").expanduser()
HERE = Path(__file__).resolve().parent.parent
TWO_STATE = (3.5, 0.3, 10.0)   # the layer has two lasting states here (see the note in the page)
GRID = [(g, f, d) for g in (3.5, 5.0) for f in (0.3, 0.5) for d in (5.0, 10.0, 15.0)] + [(5.0, 0.44, 5.42)]
NAMES = dict(zcm="centre-of-mass height", thickness="layer thickness", ke_vertical="vertical kinetic energy",
             ke_horizontal="horizontal kinetic energy", temp_vertical="vertical temperature",
             temp_horizontal="horizontal temperature", plate_contact="plate-contact fraction")


def baseline_cpu(artifact):
    for rec in (HERE / "evidence").glob("*/hatteras-*.json"):
        r = json.loads(rec.read_text())
        if r.get("artifact_id") == artifact:
            s = Path(r["mirror"]) / "out" / "run" / "summary.json"
            if s.exists():
                d = json.loads(s.read_text())
                return d["cpu_seconds"] / d["cycles_completed"]
    return None


def contacts(path):
    s = json.loads((Path(path) / "summary.json").read_text())["soft"]
    closed = s.get("contacts_closed") or 0
    return (s.get("contacts_gained", 0) / closed if closed else None), s.get("contact_gain_sum"), s.get("contact_gross_sum")


def two_state_text(states):
    text = ("**Gamma 3.5, f* 0.3, depth 10 has two states.** A run there settles either into the state of the "
            "baseline (horizontal kinetic energy about 1.71) or into a calmer one (about 1.27, with every bulk "
            "quantity 10 to 78 block standard deviations off). Which one depends on the seed, at every setting "
            "tried. As Chris decided (Dec 1), a run that settles in the calm state does not count as failing the "
            "bulk check; the table reports it as 'calm state' with its distance from the baseline.")
    if states:
        d = json.loads(states.read_text())
        c = d["counts"]
        f = d["fisher_two_sided"]["registered"]
        low = d["low_state_bulk_means"]
        each = {q: [(e - v["grapenuts_mean"]) / v["grapenuts_sd"] for e in v["engine_values"]] for q, v in low.items()}
        wq = max(each, key=lambda q: max(abs(x) for x in each[q]))
        worst = max(each[wq], key=abs)
        rel = max(abs(e - v["grapenuts_mean"]) / v["grapenuts_mean"] for v in low.values() for e in v["engine_values"])
        engine_fail = len(d.get("engine_runs_without_count", []))
        text += (f" From ten fresh starts of each code (seeds 4 to 13, {states}): grapenuts at stiffness 1e8 with 20 "
                 f"kicks reached the calm state in {c['grapenuts']['low']} and the baseline state in "
                 f"{c['grapenuts']['high']}; sequel's unmodified engine reached the calm state in "
                 f"{c['engine']['low']} and the baseline state in {c['engine']['high']}, and its other "
                 f"{engine_fail} starts never finished their first cycle. With the earlier fresh starts, grapenuts "
                 f"is calm in {f['grapenuts_low_high'][0]} of {sum(f['grapenuts_low_high'])} and the engine in "
                 f"{f['engine_low_high'][0]} of {sum(f['engine_low_high'])} (Fisher's exact test, two-sided, "
                 f"p = {f['p']:.2f}: no detectable difference, with few engine runs). In the calm state the two "
                 f"codes are close but not identical: taken one run at a time, each bulk mean of the engine's two "
                 f"calm runs lies within {abs(worst):.1f} grapenuts seed-to-seed standard deviations of grapenuts' "
                 f"calm runs (largest: {NAMES[wq]}, {worst:+.2f}), and both engine runs sit slightly low in "
                 f"thickness, vertical kinetic energy and vertical temperature, by at most {100 * rel:.1f} percent "
                 f"(evidence/E0175-calm-state-per-run.json).")
    return text


def scatter_text(rows):
    """Seed-scatter test at Gamma 3.5, f* 0.5, depth 5 (evidence/E0184-offsets.json, E0184-results.json)."""
    off_path = HERE / "evidence" / "E0184-offsets.json"
    res_path = HERE / "evidence" / "E0184-results.json"
    if not off_path.exists():
        return ""
    off = json.loads(off_path.read_text())
    table = json.loads(res_path.read_text())["table"]
    q = off["per_quantity"]
    per = "; ".join(f"{k.replace('1e+08/', '')} kicks {v['fails']} of {v['runs']}" for k, v in
                    sorted(((k, v) for k, v in table.items() if k.startswith("1e+08/")),
                           key=lambda kv: float(kv[0].split('/')[1])))
    return (f"**At stiffness 1e8 grapenuts sits slightly off sequel's engine, whatever the kicks.** At Gamma 3.5, "
            f"f* 0.5, depth 5, {off['engine_runs']} fresh seeds of sequel's unmodified engine fail the bulk rule "
            f"{off['engine_fails']} times; {off['grapenuts_runs']} fresh grapenuts seeds at stiffness 1e8 (5, 20 and "
            f"80 kicks) fail {off['grapenuts_fails']} times. Pooled, grapenuts' vertical temperature sits "
            f"{q['temp_vertical']['difference']:.2f} block standard deviations above the engine's fresh seeds and its "
            f"layer {q['thickness']['difference']:.2f} thicker, the same at every kick count; its runs also spread "
            f"twice as widely ({q['temp_vertical']['grapenuts_sd']:.2f} against {q['temp_vertical']['engine_sd']:.2f} "
            f"in vertical temperature). Runs failing there, all seeds, stiffness 1e8: {per}." + stiffness_text())


def stiffness_text():
    """Six fresh seeds per setting at stiffness 1e9 and 1e10 (evidence/E0200-offsets.json)."""
    path = HERE / "evidence" / "E0200-offsets.json"
    if not path.exists():
        return ""
    o = json.loads(path.read_text())
    st = o["settings"]
    per = "; ".join(f"stiffness {k.split('/')[0].replace('+', '')}, {k.split('/')[1]} kicks: {v['fails']} of {v['runs']} fail, "
                    f"thickness {v['per_quantity']['thickness']['difference']:+.2f}, vertical temperature "
                    f"{v['per_quantity']['temp_vertical']['difference']:+.2f}"
                    for k, v in st.items() if not k.startswith("1e+08"))
    p = o["pooled"]["stiffness 1e10 (20, 80, 320 kicks)"]["per_quantity"]
    th = sorted(v['per_quantity']['thickness']['difference'] for k, v in st.items()
                if k.startswith("1e+10") and not k.endswith("/10"))
    return (f" **Pooled, a stiffer spring makes the offset smaller; single settings scatter.** Six fresh "
            f"seeds per setting, offsets from the engine's fresh seeds in block standard deviations: {per}. Single "
            f"settings at stiffness 1e10 with 20 kicks or more scatter from {th[0]:+.1f} to {th[-1]:+.1f} in thickness. "
            f"Pooled over 20, 80 and 320 kicks at stiffness 1e10 (18 seeds): thickness "
            f"{p['thickness']['difference']:+.2f} (Welch t {p['thickness']['welch_t']:.1f}), vertical temperature "
            f"{p['temp_vertical']['difference']:+.2f} (t {p['temp_vertical']['welch_t']:.1f}), against about +1.5 at "
            f"stiffness 1e8; 10 kicks was left out of that pool after the data had been seen.")


def d15_text():
    """States reached at Gamma 3.5, f* 0.3, depth 15 (evidence/E0183-results.json)."""
    path = HERE / "evidence" / "E0183-results.json"
    if not path.exists():
        return ""
    tally = json.loads(path.read_text())["tally"]
    parts = "; ".join(f"stiffness {k.split('/')[0]}, {k.split('/')[1]} kicks: {v['hot']} hot, {v['cool']} cool"
                      + (f", {v['between']} between" if v["between"] else "")
                      for k, v in sorted(tally.items(), key=lambda kv: (-float(kv[0].split('/')[0]), -float(kv[0].split('/')[1]))))
    return ("**Gamma 3.5, f* 0.3, depth 15 also has two states, and neither baseline code runs there.** A grapenuts "
            "run settles either hot (horizontal kinetic energy about 2.95, layer about 13.3 thick) or cool (about "
            "1.94, about 14.9 thick), judged over cycles 20 to 120 (hot above 2.6, cool below 2.2). Both states "
            f"occur at stiffness 1e8 with 20 and with 80 kicks, so the seed decides; the softer and coarser settings "
            f"were hot more often. Runs per setting: {parts}.")


def big_text():
    """60,000-sphere 3D results (newest of evidence/E0216-spread-5seeds.json, E0216-spread.json,
    E0212-spread.json; runs from E0213-results.json, E0217-g6-results.json, L0020-collect-2026-12-03.json, E0229-results.json)."""
    ev = HERE / "evidence"
    spf = next((ev / f for f in ("E0216-spread-5seeds.json", "E0216-spread.json", "E0212-spread.json")
                if (ev / f).exists()), None)
    if spf is None:
        return ""
    sp = json.loads(spf.read_text())
    runs = json.loads((ev / "E0213-results.json").read_text())["runs"]
    if (ev / "E0217-g6-results.json").exists():
        runs += json.loads((ev / "E0217-g6-results.json").read_text())["runs"]
    for f in ("L0020-collect-2026-12-03.json", "E0229-results.json"):
        if (ev / f).exists():
            runs += [r for r in json.loads((ev / f).read_text())["runs"] if r.get("particle_count") == 60000]
    names = dict(zcm="height of the centre of mass", thickness="thickness", ke_vertical="vertical kinetic energy",
                 ke_horizontal="horizontal kinetic energy", temp_vertical="vertical temperature",
                 temp_horizontal="horizontal temperature", plate_contact="plate-contact fraction")
    w20, w60 = sp["windows"]
    eng = sorted(int(s) for s in sp["engine_seeds"])
    lines = ["**3D, 60,000 spheres (width 100, depth 5.42), Gamma 6, f* 0.84.** Each grapenuts setting is set against "
             f"fresh starts of sequel's engine (seeds {', '.join(map(str, eng))}), every run measured over the same "
             "cycles (20 to 120, and 60 to 120). The table gives each setting's mean over its seeds as the difference "
             "from the engine seeds' mean, in percent and in engine seed-to-seed standard deviations (sd); a setting "
             "passes if every quantity is within 3.61 sd in both windows; Chris accepted this rule for this condition on "
             "Dec 4. With "
             f"{len(eng)} engine seeds the standard deviation is itself rough (it could be half to several times "
             "larger). Judged with the referee's rule against the engine's seed-1 long run (cycles 20 to 120), the "
             "engine's own fresh seeds fail "
             f"{sum(not v['passes'] for v in w20['engine_seed_judged'].values())} of {len(w20['engine_seed_judged'])}"
             " (plate-contact fraction "
             + ", ".join(f"seed {s} {v['sigmas']['plate_contact']:+.2f}" for s, v in sorted(w20['engine_seed_judged'].items()))
             + " block standard deviations), so that rule alone overstates differences between fresh starts at this "
             "size. The engine's seed 3 stopped in cycle 69 with overlapping spheres (a non-physical state of the "
             "engine).", "",
             "| quantity | engine seed sd, % (20-120 / 60-120) | " +
             " | ".join(f"stiffness {k} kicks, seeds {', '.join(str(x) for x in v)} (20-120 / 60-120)"
                        for k, v in sp["grapenuts"].items()) + " |",
             "|---|---|" + "---|" * len(sp["grapenuts"])]
    for q in w20["quantities"]:
        a, b = w20["quantities"][q], w60["quantities"][q]
        cells = []
        for k in sp["grapenuts"]:
            x, y = a["settings"][k], b["settings"][k]
            cells.append(f"{x['diff_percent']:+.2f}% ({x['mean_sds_from_engine']:+.1f} sd) / "
                         f"{y['diff_percent']:+.2f}% ({y['mean_sds_from_engine']:+.1f} sd)")
        lines.append(f"| {names.get(q, q)} | {a['engine_seed_sd_percent']:.3f} / {b['engine_seed_sd_percent']:.3f} | "
                     + " | ".join(cells) + " |")

    def cost(code, k, kicks, g):
        rs = [r for r in runs if r["code"] == code and r["stiffness"] == k and r["kicks"] == kicks and r["gamma"] == g
              and r["outcome"] == "completed"]
        return ", ".join(f"{r['cpu_seconds_per_cycle']:.0f}" for r in sorted(rs, key=lambda r: r["seed"])) or "-"
    lines += ["", "Survival and CPU seconds per cycle on Hatteras (one value per seed). Every grapenuts run listed "
              "completed 120 cycles with no slow episode.", "",
              "| condition | sequel's engine | grapenuts 1e10, 20 kicks | grapenuts 1e8, 20 kicks | grapenuts 1e8, 10 kicks |",
              "|---|---|---|---|---|",
              f"| Gamma 6, f* 0.84 | 60 (seed 1), {cost('engine', None, None, 6)} | {cost('grapenuts', 1e10, 20, 6)} | "
              f"{cost('grapenuts', 1e8, 20, 6)} | {cost('grapenuts', 1e8, 10, 6)} |",
              f"| Gamma 3, f* 0.44 | stops in cycle 1 (3 seeds); no baseline | {cost('grapenuts', 1e10, 20, 3)} | "
              f"{cost('grapenuts', 1e8, 20, 3)} | {cost('grapenuts', 1e8, 10, 3).replace('-', 'running')} |",
              f"| Gamma 5, f* 0.44 | no baseline | {cost('grapenuts', 1e10, 20, 5).replace('-', 'running')} | "
              f"{cost('grapenuts', 1e8, 20, 5)} | {cost('grapenuts', 1e8, 10, 5).replace('-', 'running')} |",
              "", "Stiffness 1e10 with 320 kicks (seed 1) cost 254 CPU seconds per cycle at Gamma 6."]
    wfs = sorted(ev.glob("L0020-engine-g6-window-cost-*.json"))
    if wfs:
        wf = wfs[-1]
        w = sorted(json.loads(wf.read_text())["runs"], key=lambda r: r["seed"])
        lines += ["", "Sequel's engine at Gamma 6 runs in bursts: in each seed a few cycles take far more events (collisions and other scheduled updates) "
                  "than the rest, so its cost per cycle depends on which cycles are averaged. Its runs record only "
                  "total CPU time, so the cost over a window of cycles is estimated from the events counted in "
                  "every cycle (CPU time taken as proportional to events). That assumption is rough: whole-run CPU "
                  "seconds per event per sphere differ between seeds, 0.18 to 0.24, a difference of about a quarter; lowest in seed 5, "
                  "the run with the largest burst. Settled, the engine costs about 21 CPU seconds per cycle; the "
                  "windowed estimates carry about 20 percent uncertainty from the assumption "
                  f"({wf.relative_to(HERE)}).", "",
                  "| engine seed | whole run | CPU seconds per event per sphere (whole run) | cycles 20-120 (estimated) | cycles 60-120 (estimated) | "
                  "busiest cycle (events per sphere; median cycle) |", "|---|---|---|---|---|---|"]
        for r in w:
            lines.append(f"| {r['seed']} | {r['cpu_seconds_per_cycle_all']:.0f} ({r['cycles']} cycles) | "
                         f"{r['cpu_seconds_per_cycle_all'] / r['events_per_particle_cycle_all']:.3f} | "
                         f"{r['windows']['20-120']['est_cpu_seconds_per_cycle']:.0f} | "
                         f"{r['windows']['60-120']['est_cpu_seconds_per_cycle']:.0f} | cycle {r['peak_cycle']} "
                         f"({r['peak_events_per_particle']:,.0f}; {r['median_events_per_particle']:.0f}) |")
    return "\n".join(lines)


def final_text(cost_file, soft_file):
    """The tuning result as it stands, from tools/tune_cost_summary.py and tools/tune_soft_energy_60k.py output."""
    if not cost_file:
        return ""
    c = json.loads(cost_file.read_text())
    t = c["totals_one_seed"]["1e+10/20"]
    g5 = c["big_runs"]["1e+10/20 Gamma 5"]["per_cycle"]
    g3 = c["big_runs"]["1e+10/20 Gamma 3"]["per_cycle"]
    g6 = c["big_runs"]["1e+10/20 Gamma 6"]["per_cycle"]
    eng = c["big_runs"]["engine Gamma 6"]["per_cycle"]
    out = ["## Result", "",
           "**Cheapest passing setting: stiffness 1e10 with 20 kicks per contact time**, three seeds at every "
           "condition. Every one of its runs completed 120 cycles with no slow episode: the 13 small conditions "
           "(39 runs) and the three 60,000-sphere conditions (9 runs). It passes the bulk check at every condition "
           "with a one-state baseline; at the two-state condition (Gamma 3.5, f* 0.3, depth 10) runs are reported by "
           "the state they reach. At 60,000 spheres, Gamma 6, it is within the spread of five fresh starts of "
           "sequel's engine; one of its seeds fails the referee's block rule there, which the engine's own fresh "
           "starts also fail (see the 60,000-sphere section). At 60,000 spheres, Gamma 3 and Gamma 5, there is no "
           "baseline: sequel's engine does not complete those conditions, so only survival is judged there. "
           "The cheaper settings tried (stiffness 1e8 with 20 or 10 kicks) fail at 60,000 spheres, Gamma 6.", "",
           f"Cost of one seed of every check at this setting: {t['total_cpu_hours']:.1f} CPU hours on Hatteras "
           f"(2D grid and 2400-sphere case {t['grid_seed_cpu_hours']:.1f}; 60,000 spheres: Gamma 6 "
           f"{t['big_cpu_hours']['6']:.1f}, Gamma 3 {t['big_cpu_hours']['3']:.1f}, Gamma 5 {t['big_cpu_hours']['5']:.1f}). "
           f"Per cycle at 60,000 spheres: Gamma 6 {min(g6):.0f} to {max(g6):.0f} CPU seconds (sequel's engine: about "
           f"21 settled, {min(eng):.0f} to {max(eng):.0f} averaged over whole runs, which include bursts); Gamma 3 "
           f"{min(g3):.0f} to {max(g3):.0f}; Gamma 5 {min(g5):.0f} to {max(g5):.0f} across seeds, mean "
           f"{sum(g5) / len(g5):.0f}. For comparison, the 2D grid alone costs "
           f"{c['grid_seed_cpu_hours']['1e+10/320']:.1f} CPU hours a seed at stiffness 1e10 with 320 kicks "
           f"({cost_file.relative_to(HERE)})."]
    if soft_file:
        s = [r for r in json.loads(soft_file.read_text())["runs"] if r["stiffness"] == 1e10 and r["kicks"] == 20]
        out += ["", "Energy is reported, not judged. No instant collision gained energy beyond round-off in any run. "
                "Spring contacts are different: a small share of them end with more energy than they started with, "
                "where the gain is the net work over the contact's whole life, pushing and sideways together. "
                "Single kicks of sliding friction add energy more often: summed over every kick that added energy, "
                "they come to about 4 percent of the contacts' net loss, almost all of it taken back later in the "
                "same contact (the last column). At 60,000 spheres with this setting "
                f"({soft_file.relative_to(HERE)}):", "",
                "| condition | seed | spring contacts | share ending with a net gain | summed gain / net loss of all contacts | energy-gaining collisions | friction kicks that added energy, summed / net loss |",
                "|---|---|---|---|---|---|---|"]
        for r in s:
            out.append(f"| Gamma {r['gamma']:g}, f* {r['f_star']:g} | {r['seed']} | {r['contacts_closed']:,} | "
                       f"{r['share_gained']:.2%} | {r['gain_sum']:,.0f} / {r['net_contact_loss']:,.0f} "
                       f"({r['gain_over_loss']:.3%}) | {r['energy_gaining_collisions']} | {r['friction_kick_gain_over_loss']:.1%} |")
    return "\n".join(out)


def trend_tables(trend):
    """One table per condition with no baseline: settings as rows, the seven bulk means as columns."""
    out = ["## Conditions with no baseline: bulk means by setting", "",
           "Neither sequel's unmodified engine nor the 1998 C code completes these conditions, so the bulk rule "
           "cannot be applied. Each row gives the 100-cycle means (cycles 20 to 120) of one setting: the mean over "
           "its seeds, and in brackets the spread (largest minus smallest) where more than one seed has finished. "
           "If the physics does not depend on the knobs, the rows agree within the seed spread. Units: heights in "
           "sphere diameters, energies and temperatures per sphere in the program's units.", ""]
    keys = list(NAMES)
    conds = sorted({(r["cond"]["gamma"], r["cond"]["f_star"], r["cond"]["depth"], r["dim"]) for r in trend})
    for g, f, d, dim in conds:
        sel = [r for r in trend if (r["cond"]["gamma"], r["cond"]["f_star"], r["cond"]["depth"], r["dim"]) == (g, f, d, dim)]
        name = f"Gamma {g:g}, f* {f:g}, " + ("3D, 2400 spheres" if dim == 3 else f"depth {d:g}")
        out += [f"### {name}", "",
                "| setting | seeds | " + " | ".join(NAMES[k] for k in keys) + " |",
                "|---|---|" + "---|" * len(keys)]
        for k, n in sorted({(r["stiffness"], r["steps"]) for r in sel}, reverse=True):
            rs = [r for r in sel if (r["stiffness"], r["steps"]) == (k, n)]
            cells = []
            for q in keys:
                v = [r["means"][q] for r in rs]
                m = sum(v) / len(v)
                cells.append(f"{m:.4g}" + (f" ({max(v) - min(v):.2g})" if len(v) > 1 else ""))
            out.append(f"| stiffness {k:.0e}, {n:.0f} kicks | {', '.join(str(r['seed']) for r in sorted(rs, key=lambda r: r['seed']))} | "
                       + " | ".join(cells) + " |")
        out.append("")
    return out


def fmt(x, spec="%.1e"):
    return "–" if x is None else spec % x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("judges", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--trend", type=Path, default=None,
                    help="tools/tune_trend.py output: bulk means at conditions with no baseline")
    ap.add_argument("--states", type=Path, default=None,
                    help="tools/tune_states.py output: state counts at the two-state condition")
    ap.add_argument("--cost", type=Path, default=None, help="tools/tune_cost_summary.py output")
    ap.add_argument("--soft", type=Path, default=None, help="tools/tune_soft_energy_60k.py output")
    args = ap.parse_args()
    rows = []
    for j in args.judges:
        rows += [r for r in json.loads(j.read_text())["rows"] if r.get("run") and r.get("state") == "COMPLETED"]
    cpu_cache = {}
    settings = sorted({(r["stiffness"], r["steps"]) for r in rows}, reverse=True)
    out = ["# Grapenuts tuning: results per setting", "",
           f"Updated {datetime.now(timezone.utc):%Y-%m-%d %H:%M}Z from {', '.join(str(j) for j in args.judges)}, "
           "drawn by tools/tune_tables.py. Grapenuts is the separate code under evaluation; lasting contacts in it "
           "become springs applied as small kicks. Only two of its settings change here: the spring stiffness "
           "and the kicks per contact time (time steps per spring contact). All runs: 120 drive cycles on Hatteras; "
           "2D layers 100 sphere diameters wide with depth x 100 spheres; 3D case Gamma 5, f* 0.44, 2400 spheres, width 20.",
           "",
           "Columns: **survived** = cycles completed of 120 (slow episodes in brackets). **bulk** = the referee's "
           "rule (each quantity's 100-cycle mean, cycles 20 to 120, within 3.62 block standard deviations of a "
           "10-block baseline) against sequel's unmodified engine; 'no baseline yet' where no run of sequel's engine "
           "or of the 1998 C code has completed the condition. **worst** = the bulk quantity furthest from the baseline, in "
           "block standard deviations, with grapenuts' and the baseline's means. **net** and **cycles** = energy "
           "error (energy change minus all booked energy flows, springs' dissipation counted) as a fraction of the "
           "booked throughput: summed over the run, and the smallest and largest single cycle; negative is a loss. "
           "**gaining contacts** = share of whole spring contacts that ended with more energy than they started "
           "with. **overlap** = largest overlap, in sphere diameters. **CPU** = CPU seconds per cycle, grapenuts "
           "then the baseline engine at the same condition on Hatteras.", "",
           final_text(args.cost and args.cost.resolve(), args.soft and args.soft.resolve()), "",
           two_state_text(args.states), "",
           scatter_text(rows), "",
           d15_text(), "",
           big_text(), "",
           "## Overview", "",
           "| setting | seeds | survived 120 cycles | bulk at the three conditions with a one-state baseline | two-state condition (baseline state / calm state) | CPU hours for one seed of the grid (mean over seeds) |",
           "|---|---|---|---|---|---|"]
    for k, n in settings:
        sel = [r for r in rows if (r["stiffness"], r["steps"]) == (k, n)]
        seeds = sorted({r["seed"] for r in sel})
        done = [r for r in sel if r["run"]["outcome"] == "completed" and not r["run"]["slow_episodes"]]
        judged = [r for r in sel if r.get("bulk_passes") is not None
                  and (r["cond"]["gamma"], r["cond"]["f_star"], r["cond"]["depth"]) != TWO_STATE]
        two = [r for r in sel if r.get("bulk_passes") is not None
               and (r["cond"]["gamma"], r["cond"]["f_star"], r["cond"]["depth"]) == TWO_STATE]
        per_cond = {}
        for r in sel:
            per_cond.setdefault((r["dim"], r["cond"]["gamma"], r["cond"]["f_star"], r["cond"]["depth"]), []).append(
                r["run"]["cpu_seconds"])
        cpu = sum(sum(v) / len(v) for v in per_cond.values()) / 3600
        out.append(f"| stiffness {k:.0e}, {n:.0f} kicks | {', '.join(map(str, seeds))} | {len(done)} of {len(sel)} | "
                   f"{sum(r['bulk_passes'] for r in judged)} of {len(judged)} pass | "
                   f"{sum(r['bulk_passes'] for r in two)} / {sum(not r['bulk_passes'] for r in two)} | "
                   f"{cpu:.1f} ({len(per_cond)} of 13 conditions finished) |")
    out.append("")
    for k, n in settings:
        out += [f"## Stiffness {k:.0e}, {n:.0f} kicks per contact time", "",
                "| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        sel = [r for r in rows if (r["stiffness"], r["steps"]) == (k, n)]
        for g, f, d in GRID:
            for r in sorted((r for r in sel if (r["cond"]["gamma"], r["cond"]["f_star"], r["cond"]["depth"]) == (g, f, d)),
                            key=lambda r: r["seed"]):
                ru = r["run"]
                cond = f"Gamma {g:g}, f* {f:g}, " + ("3D" if r["dim"] == 3 else f"depth {d:g}")
                surv = f"{ru['cycles']}/120 ({ru['slow_episodes']})" + ("" if ru["outcome"] == "completed" else f" {ru['outcome']}")
                base = r.get("baseline")
                if ru["outcome"] != "completed":
                    bulk, worst = "not yet", ""
                elif r.get("bulk_passes") is None:
                    bulk, worst = "no baseline yet", ""
                else:
                    bulk = "pass" if r["bulk_passes"] else "**fail**"
                    if (g, f, d) == TWO_STATE and not r["bulk_passes"]:
                        bulk = "calm state (not counted)"
                    q, v = max(r["quantities"].items(), key=lambda kv: abs(kv[1]["sigmas"]))
                    worst = f"{NAMES[q]} {v['sigmas']:+.1f} ({v['candidate_mean']:.3g} vs {v['baseline_mean']:.3g})"
                share, _, _ = contacts(ru["path"])
                bcpu = None
                if base:
                    a = base["artifact"]
                    cpu_cache.setdefault(a, baseline_cpu(a))
                    bcpu = cpu_cache[a]
                out.append(f"| {cond} | {r['seed']} | {surv} | {bulk} | {worst} | {fmt(ru['net_residual'], '%+.1e')} | "
                           f"{fmt(ru['cycle_min'], '%+.1e')} to {fmt(ru['cycle_max'], '%+.1e')} | {fmt(share, '%.2g')} | "
                           f"{fmt(ru['max_overlap'], '%.1e')} | {ru['cpu_per_cycle']:.3g} / {fmt(bcpu, '%.3g')} |")
        out.append("")
    if args.trend:
        out += trend_tables(json.loads(args.trend.read_text())["rows"])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
