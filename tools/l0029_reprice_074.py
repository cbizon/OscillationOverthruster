"""f* 0.74: reprice the way to Gamma 1.7 with the running 1.8 step's remaining cycles at its newest cycle's cost (checker 2026-12-30). Run from the repo top: python3 tools/l0029_reprice_074.py"""
import json, hashlib, datetime
fp = json.load(open('evidence/E0294-flat-price-074-2026-12-30.json'))
cb = json.load(open('evidence/E0294-cycle-bounds-2026-12-30.json'))
row = [r for r in cb['rows'] if r['f_star'] == 0.74][0]
meas = {g: s for g, c, s in fp['measured_down_steps']}
done_cpu = row['at_prev_rate']['finished_cycles_cpu_s']   # 11 finished cycles at the 1.85 step's CPU per kick
newest = row['at_prev_rate']['newest_cycle_cpu_s']
n = row['cycles_finished']; CYC = 25
prev_mean = row['prev_cpu_s_per_cycle']
cases = {}
def price(name, rest_per_cycle, r, note):
    rest_s = (CYC - n) * rest_per_cycle
    m18 = (done_cpu + rest_s) / CYC
    c175 = r * m18; c17 = r * c175
    down_h = rest_s / 3600 + CYC * (c175 + c17) / 3600
    cost = dict(meas); cost[1.8] = m18; cost[1.75] = c175
    up_g = [round(1.75 + 0.05 * k, 2) for k in range(12)]
    up_h = sum(CYC * cost[g] / 3600 for g in up_g)
    cases[name] = {"note": note, "rest_of_1.8_cpu_s_per_cycle": round(rest_per_cycle, 1),
        "rest_of_1.8_hours": round(rest_s / 3600, 1), "step_1.8_mean_cpu_s_per_cycle": round(m18, 1),
        "step_1.8_over_1.85": round(m18 / prev_mean, 3), "ratio_per_step_below_1.8": r,
        "cpu_s_per_cycle_1.75_1.7": [round(c175), round(c17)],
        "down_to_1.7_days": round(down_h / 24, 1), "up_1.75_to_2.3_days_assumed_same_as_down": round(up_h / 24, 1),
        "total_days": round((down_h + up_h) / 24, 1)}
for r in (1.5, 1.6):
    price(f"rest_at_newest_cycle_r{r}", newest, r, "remaining 14 cycles at the newest finished cycle's CPU (19,394.5 s)")
    whole = 1.603 * prev_mean
    rest = (CYC * whole - done_cpu) / (CYC - n)
    price(f"whole_step_1.603x_r{r}", rest, r, "whole 1.8 step = 1.603 x the 1.85 step's mean (same-cycles work ratio), checker Dec 30 finding 2")
src = {p: hashlib.sha256(open(p, 'rb').read()).hexdigest() for p in ('evidence/E0294-flat-price-074-2026-12-30.json', 'evidence/E0294-cycle-bounds-2026-12-30.json')}
out = {"what": "f* 0.74: rest of the way down to Gamma 1.7 (and back up to 2.3) repriced with the running 1.8 step's remaining cycles at its newest cycle's cost, not its 11-cycle mean (checker review 2026-12-30 finding 2). No new data: same mirror data as the 2026-12-30 09:05Z run.",
       "written": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       "sources_sha256": src, "cycles_finished_1.8": n, "finished_cycles_cpu_s": done_cpu,
       "step_1.85_cpu_s_per_cycle": prev_mean, "kicks_by_cycle_G_1.8": row['kicks_by_cycle_G'],
       "method": "One core, 25 cycles a step, CPU h = wall h. Steps 1.75 and 1.7 = r x the step above. Way back up 1.75-2.3 priced at the way down's cost per cycle at the same Gamma (assumption, as tools/l0029_flat_price.py). Day counts are from now (Dec 30 ~09Z mirror).",
       "cases": cases}
json.dump(out, open('evidence/E0294-flat-price-074-2026-12-30-2.json', 'w'), indent=1)
for k, v in cases.items(): print(k, v['rest_of_1.8_hours'], v['step_1.8_over_1.85'], v['down_to_1.7_days'], v['total_days'])
