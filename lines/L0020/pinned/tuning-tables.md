# Grapenuts tuning: results per setting

Updated 2026-12-04 21:59Z from evidence/L0020-judge-2026-12-03.json, drawn by tools/tune_tables.py. Grapenuts is the separate code under evaluation; lasting contacts in it become springs applied as small kicks. Only two of its settings change here: the spring stiffness and the kicks per contact time (time steps per spring contact). All runs: 120 drive cycles on Hatteras; 2D layers 100 sphere diameters wide with depth x 100 spheres; 3D case Gamma 5, f* 0.44, 2400 spheres, width 20.

Columns: **survived** = cycles completed of 120 (slow episodes in brackets). **bulk** = the referee's rule (each quantity's 100-cycle mean, cycles 20 to 120, within 3.62 block standard deviations of a 10-block baseline) against sequel's unmodified engine; 'no baseline yet' where no run of sequel's engine or of the 1998 C code has completed the condition. **worst** = the bulk quantity furthest from the baseline, in block standard deviations, with grapenuts' and the baseline's means. **net** and **cycles** = energy error (energy change minus all booked energy flows, springs' dissipation counted) as a fraction of the booked throughput: summed over the run, and the smallest and largest single cycle; negative is a loss. **gaining contacts** = share of whole spring contacts that ended with more energy than they started with. **overlap** = largest overlap, in sphere diameters. **CPU** = CPU seconds per cycle, grapenuts then the baseline engine at the same condition on Hatteras.

## Result

**Cheapest passing setting: stiffness 1e10 with 20 kicks per contact time**, three seeds at every condition. Every one of its runs completed 120 cycles with no slow episode: the 13 small conditions (39 runs) and the three 60,000-sphere conditions (9 runs). It passes the bulk check at every condition with a one-state baseline; at the two-state condition (Gamma 3.5, f* 0.3, depth 10) runs are reported by the state they reach. At 60,000 spheres, Gamma 6, it is within the spread of five fresh starts of sequel's engine; one of its seeds fails the referee's block rule there, which the engine's own fresh starts also fail (see the 60,000-sphere section). At 60,000 spheres, Gamma 3 and Gamma 5, there is no baseline: sequel's engine does not complete those conditions, so only survival is judged there. The cheaper settings tried (stiffness 1e8 with 20 or 10 kicks) fail at 60,000 spheres, Gamma 6.

Cost of one seed of every check at this setting: 33.3 CPU hours on Hatteras (2D grid and 2400-sphere case 6.7; 60,000 spheres: Gamma 6 1.5, Gamma 3 2.1, Gamma 5 23.0). Per cycle at 60,000 spheres: Gamma 6 43 to 45 CPU seconds (sequel's engine: about 21 settled, 21 to 153 averaged over whole runs, which include bursts); Gamma 3 62 to 68; Gamma 5 524 to 789 across seeds, mean 690. For comparison, the 2D grid alone costs 71.2 CPU hours a seed at stiffness 1e10 with 320 kicks (evidence/L0020-cost-summary-2026-12-04-run2.json).

Energy is reported, not judged. No instant collision gained energy beyond round-off in any run. Spring contacts are different: a small share of them end with more energy than they started with, where the gain is the net work over the contact's whole life, pushing and sideways together. Single kicks of sliding friction add energy more often: summed over every kick that added energy, they come to about 4 percent of the contacts' net loss, almost all of it taken back later in the same contact (the last column). At 60,000 spheres with this setting (evidence/L0020-soft-energy-60k-2026-12-04.json):

| condition | seed | spring contacts | share ending with a net gain | summed gain / net loss of all contacts | energy-gaining collisions | friction kicks that added energy, summed / net loss |
|---|---|---|---|---|---|---|
| Gamma 3, f* 0.44 | 1 | 39,461,970 | 0.29% | 204 / 2,164,826 (0.009%) | 0 | 4.1% |
| Gamma 3, f* 0.44 | 2 | 40,923,786 | 0.30% | 217 / 2,224,858 (0.010%) | 0 | 4.1% |
| Gamma 3, f* 0.44 | 3 | 39,639,775 | 0.28% | 209 / 2,179,586 (0.010%) | 0 | 4.1% |
| Gamma 5, f* 0.44 | 1 | 755,248,011 | 1.61% | 1,315 / 4,254,900 (0.031%) | 0 | 4.0% |
| Gamma 5, f* 0.44 | 2 | 919,764,890 | 1.84% | 1,435 / 4,464,992 (0.032%) | 0 | 4.0% |
| Gamma 5, f* 0.44 | 3 | 872,098,417 | 1.75% | 1,441 / 4,510,650 (0.032%) | 0 | 4.0% |
| Gamma 6, f* 0.84 | 1 | 28,552,629 | 0.17% | 129 / 1,104,060 (0.012%) | 0 | 4.3% |
| Gamma 6, f* 0.84 | 2 | 28,881,860 | 0.17% | 130 / 1,114,577 (0.012%) | 0 | 4.3% |
| Gamma 6, f* 0.84 | 3 | 28,685,056 | 0.17% | 133 / 1,109,651 (0.012%) | 0 | 4.3% |

**Gamma 3.5, f* 0.3, depth 10 has two states.** A run there settles either into the state of the baseline (horizontal kinetic energy about 1.71) or into a calmer one (about 1.27, with every bulk quantity 10 to 78 block standard deviations off). Which one depends on the seed, at every setting tried. As Chris decided (Dec 1), a run that settles in the calm state does not count as failing the bulk check; the table reports it as 'calm state' with its distance from the baseline. From ten fresh starts of each code (seeds 4 to 13, evidence/E0175-states.json): grapenuts at stiffness 1e8 with 20 kicks reached the calm state in 6 and the baseline state in 4; sequel's unmodified engine reached the calm state in 2 and the baseline state in 2, and its other 6 starts never finished their first cycle. With the earlier fresh starts, grapenuts is calm in 13 of 19 and the engine in 2 of 6 (Fisher's exact test, two-sided, p = 0.18: no detectable difference, with few engine runs). In the calm state the two codes are close but not identical: taken one run at a time, each bulk mean of the engine's two calm runs lies within 2.8 grapenuts seed-to-seed standard deviations of grapenuts' calm runs (largest: vertical temperature, -2.84), and both engine runs sit slightly low in thickness, vertical kinetic energy and vertical temperature, by at most 2.1 percent (evidence/E0175-calm-state-per-run.json).

**At stiffness 1e8 grapenuts sits slightly off sequel's engine, whatever the kicks.** At Gamma 3.5, f* 0.5, depth 5, 6 fresh seeds of sequel's unmodified engine fail the bulk rule 0 times; 18 fresh grapenuts seeds at stiffness 1e8 (5, 20 and 80 kicks) fail 3 times. Pooled, grapenuts' vertical temperature sits 1.62 block standard deviations above the engine's fresh seeds and its layer 1.53 thicker, the same at every kick count; its runs also spread twice as widely (1.48 against 0.70 in vertical temperature). Runs failing there, all seeds, stiffness 1e8: 5 kicks 2 of 7; 10 kicks 0 of 2; 20 kicks 1 of 9; 40 kicks 1 of 3; 80 kicks 1 of 9. **Pooled, a stiffer spring makes the offset smaller; single settings scatter.** Six fresh seeds per setting, offsets from the engine's fresh seeds in block standard deviations: stiffness 1e09, 80 kicks: 1 of 6 fail, thickness +0.81, vertical temperature +0.78; stiffness 1e10, 320 kicks: 1 of 6 fail, thickness +0.04, vertical temperature +0.27; stiffness 1e10, 10 kicks: 2 of 6 fail, thickness +1.66, vertical temperature +1.57; stiffness 1e10, 20 kicks: 0 of 6 fail, thickness +0.67, vertical temperature +1.09; stiffness 1e10, 80 kicks: 1 of 6 fail, thickness +1.19, vertical temperature +0.57. Single settings at stiffness 1e10 with 20 kicks or more scatter from +0.0 to +1.2 in thickness. Pooled over 20, 80 and 320 kicks at stiffness 1e10 (18 seeds): thickness +0.63 (Welch t 2.0), vertical temperature +0.64 (t 1.5), against about +1.5 at stiffness 1e8; 10 kicks was left out of that pool after the data had been seen.

**Gamma 3.5, f* 0.3, depth 15 also has two states, and neither baseline code runs there.** A grapenuts run settles either hot (horizontal kinetic energy about 2.95, layer about 13.3 thick) or cool (about 1.94, about 14.9 thick), judged over cycles 20 to 120 (hot above 2.6, cool below 2.2). Both states occur at stiffness 1e8 with 20 and with 80 kicks, so the seed decides; the softer and coarser settings were hot more often. Runs per setting: stiffness 1e+10, 320 kicks: 0 hot, 1 cool; stiffness 1e+09, 80 kicks: 0 hot, 1 cool; stiffness 1e+08, 80 kicks: 2 hot, 3 cool, 1 between; stiffness 1e+08, 40 kicks: 0 hot, 3 cool; stiffness 1e+08, 20 kicks: 5 hot, 1 cool; stiffness 1e+08, 10 kicks: 3 hot, 0 cool; stiffness 1e+08, 5 kicks: 1 hot, 0 cool; stiffness 3e+07, 20 kicks: 3 hot, 0 cool; stiffness 3e+07, 10 kicks: 1 hot, 0 cool.

**3D, 60,000 spheres (width 100, depth 5.42), Gamma 6, f* 0.84.** Each grapenuts setting is set against fresh starts of sequel's engine (seeds 1, 2, 4, 5, 6), every run measured over the same cycles (20 to 120, and 60 to 120). The table gives each setting's mean over its seeds as the difference from the engine seeds' mean, in percent and in engine seed-to-seed standard deviations (sd); a setting passes if every quantity is within 3.61 sd in both windows; Chris accepted this rule for this condition on Dec 4. With 5 engine seeds the standard deviation is itself rough (it could be half to several times larger). Judged with the referee's rule against the engine's seed-1 long run (cycles 20 to 120), the engine's own fresh seeds fail 2 of 4 (plate-contact fraction seed 2 +1.73, seed 4 +3.98, seed 5 +1.01, seed 6 +3.70 block standard deviations), so that rule alone overstates differences between fresh starts at this size. The engine's seed 3 stopped in cycle 69 with overlapping spheres (a non-physical state of the engine).

| quantity | engine seed sd, % (20-120 / 60-120) | stiffness 1e8/20 kicks, seeds 1, 2, 3 (20-120 / 60-120) | stiffness 1e10/20 kicks, seeds 1, 2, 3 (20-120 / 60-120) | stiffness 1e10/320 kicks, seeds 1 (20-120 / 60-120) | stiffness 1e8/10 kicks, seeds 1, 2, 3 (20-120 / 60-120) |
|---|---|---|---|---|---|
| height of the centre of mass | 0.033 / 0.040 | -0.00% (-0.1 sd) / -0.00% (-0.1 sd) | -0.00% (-0.1 sd) / -0.01% (-0.2 sd) | -0.03% (-0.8 sd) / -0.00% (-0.1 sd) | +0.02% (+0.5 sd) / +0.02% (+0.6 sd) |
| thickness | 0.106 / 0.087 | +0.10% (+1.0 sd) / +0.09% (+1.1 sd) | +0.05% (+0.4 sd) / +0.07% (+0.8 sd) | -0.14% (-1.3 sd) / -0.11% (-1.2 sd) | +0.24% (+2.2 sd) / +0.24% (+2.8 sd) |
| vertical kinetic energy | 0.024 / 0.018 | -0.09% (-3.6 sd) / -0.10% (-5.7 sd) | -0.03% (-1.3 sd) / -0.04% (-2.4 sd) | +0.06% (+2.6 sd) / +0.02% (+0.9 sd) | -0.10% (-4.3 sd) / -0.11% (-5.9 sd) |
| horizontal kinetic energy | 0.776 / 0.831 | +1.54% (+2.0 sd) / +1.71% (+2.1 sd) | +0.02% (+0.0 sd) / +0.15% (+0.2 sd) | -0.53% (-0.7 sd) / +0.07% (+0.1 sd) | +1.52% (+2.0 sd) / +1.74% (+2.1 sd) |
| vertical temperature | 0.200 / 0.138 | +0.49% (+2.4 sd) / +0.37% (+2.7 sd) | +0.22% (+1.1 sd) / +0.24% (+1.8 sd) | -0.36% (-1.8 sd) / -0.33% (-2.4 sd) | +0.94% (+4.7 sd) / +0.93% (+6.8 sd) |
| horizontal temperature | 0.777 / 0.830 | +1.53% (+2.0 sd) / +1.71% (+2.1 sd) | +0.02% (+0.0 sd) / +0.16% (+0.2 sd) | -0.53% (-0.7 sd) / +0.06% (+0.1 sd) | +1.52% (+2.0 sd) / +1.74% (+2.1 sd) |
| plate-contact fraction | 0.141 / 0.116 | +0.29% (+2.1 sd) / +0.27% (+2.3 sd) | +0.03% (+0.2 sd) / +0.09% (+0.8 sd) | -0.01% (-0.1 sd) / -0.04% (-0.4 sd) | +0.44% (+3.1 sd) / +0.43% (+3.8 sd) |

Survival and CPU seconds per cycle on Hatteras (one value per seed). Every grapenuts run listed completed 120 cycles with no slow episode.

| condition | sequel's engine | grapenuts 1e10, 20 kicks | grapenuts 1e8, 20 kicks | grapenuts 1e8, 10 kicks |
|---|---|---|---|---|
| Gamma 6, f* 0.84 | 60 (seed 1), 38, 21, 153, 84 | 45, 43, 45 | 139, 142, 150 | 86, 87, 69 |
| Gamma 3, f* 0.44 | stops in cycle 1 (3 seeds); no baseline | 68, 62, 62 | 190 | 95 |
| Gamma 5, f* 0.44 | no baseline | 524, 789, 756 | 1056 | 479 |

Stiffness 1e10 with 320 kicks (seed 1) cost 254 CPU seconds per cycle at Gamma 6.

Sequel's engine at Gamma 6 runs in bursts: in each seed a few cycles take far more events (collisions and other scheduled updates) than the rest, so its cost per cycle depends on which cycles are averaged. Its runs record only total CPU time, so the cost over a window of cycles is estimated from the events counted in every cycle (CPU time taken as proportional to events). That assumption is rough: whole-run CPU seconds per event per sphere differ between seeds, 0.18 to 0.24, a difference of about a quarter; lowest in seed 5, the run with the largest burst. Settled, the engine costs about 21 CPU seconds per cycle; the windowed estimates carry about 20 percent uncertainty from the assumption (evidence/L0020-engine-g6-window-cost-2026-12-04.json).

| engine seed | whole run | CPU seconds per event per sphere (whole run) | cycles 20-120 (estimated) | cycles 60-120 (estimated) | busiest cycle (events per sphere; median cycle) |
|---|---|---|---|---|---|
| 1 | 60 (1020 cycles) | 0.200 | 138 | 217 | cycle 291 (35,270; 123) |
| 2 | 38 (120 cycles) | 0.203 | 42 | 57 | cycle 89 (11,702; 64) |
| 4 | 21 (120 cycles) | 0.229 | 21 | 21 | cycle 7 (146; 65) |
| 5 | 153 (120 cycles) | 0.183 | 17 | 17 | cycle 3 (89,411; 65) |
| 6 | 84 (120 cycles) | 0.236 | 96 | 145 | cycle 89 (31,936; 64) |

## Overview

| setting | seeds | survived 120 cycles | bulk at the three conditions with a one-state baseline | two-state condition (baseline state / calm state) | CPU hours for one seed of the grid (mean over seeds) |
|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 41 of 41 | 9 of 9 pass | 1 / 4 | 71.2 (13 of 13 conditions finished) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 39 of 39 | 9 of 9 pass | 1 / 2 | 6.7 (13 of 13 conditions finished) |
| stiffness 1e+09, 80 kicks | 1, 2, 3 | 15 of 15 | 3 of 3 pass | 0 / 3 | 16.2 (13 of 13 conditions finished) |
| stiffness 1e+08, 80 kicks | 1, 2, 3, 4, 5, 6 | 42 of 42 | 9 of 9 pass | 1 / 2 | 15.1 (13 of 13 conditions finished) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 39 of 39 | 8 of 9 pass | 0 / 3 | 8.5 (13 of 13 conditions finished) |
| stiffness 1e+08, 20 kicks | 1, 2, 3, 4, 5, 6 | 42 of 42 | 9 of 9 pass | 1 / 2 | 5.1 (13 of 13 conditions finished) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 39 of 39 | 9 of 9 pass | 0 / 3 | 2.7 (13 of 13 conditions finished) |
| stiffness 1e+08, 5 kicks | 1 | 13 of 13 | 2 of 3 pass | 0 / 1 | 1.4 (13 of 13 conditions finished) |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 39 of 39 | 9 of 9 pass | 2 / 1 | 3.5 (13 of 13 conditions finished) |
| stiffness 3e+07, 10 kicks | 1 | 13 of 13 | 3 of 3 pass | 0 / 1 | 2.2 (13 of 13 conditions finished) |

## Stiffness 1e+10, 320 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | plate-contact fraction -1.0 (0.0142 vs 0.0143) | -6.9e-09 | -2.6e-07 to +4.7e-08 | 0.00072 | 6.7e-05 | 0.234 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | vertical temperature -1.4 (1.17 vs 1.19) | +5.8e-10 | -3.3e-07 to +4.6e-08 | 0.0006 | 7.9e-05 | 0.297 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | vertical temperature +0.6 (1.2 vs 1.19) | +7.4e-09 | -1.0e-07 to +7.3e-08 | 0.0004 | 8.2e-05 | 0.298 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -77.6 (1.26 vs 1.71) | -1.2e-06 | -5.2e-06 to -4.4e-08 | 0.0033 | 1.1e-04 | 13.4 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | pass | horizontal kinetic energy -3.3 (1.69 vs 1.71) | -2.3e-06 | -7.2e-06 to +9.3e-08 | 0.0047 | 1.4e-04 | 17.4 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -78.0 (1.26 vs 1.71) | -1.3e-06 | -1.1e-05 to +1.9e-08 | 0.0044 | 9.9e-05 | 17.3 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -75.0 (1.28 vs 1.71) | -1.2e-06 | -4.5e-06 to -3.8e-07 | 0.0039 | 1.1e-04 | 13.5 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -75.0 (1.28 vs 1.71) | -1.2e-06 | -4.5e-06 to -3.8e-07 | 0.0039 | 1.1e-04 | 14.7 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.4e-06 | -1.2e-05 to +9.9e-06 | 0.0046 | 1.3e-04 | 66.1 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -3.8e-06 | -2.4e-05 to -1.4e-06 | 0.01 | 1.3e-04 | 94 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -3.4e-06 | -1.5e-05 to -8.2e-07 | 0.011 | 1.3e-04 | 72.6 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.5 (0.377 vs 0.372) | +6.3e-09 | -6.5e-08 to +3.4e-08 | 0.00083 | 4.8e-05 | 0.152 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | vertical temperature +2.8 (0.378 vs 0.372) | +3.9e-09 | -2.0e-07 to +2.7e-08 | 0.00022 | 4.7e-05 | 0.198 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | plate-contact fraction +2.5 (0.023 vs 0.0227) | +6.6e-09 | -3.8e-08 to +3.1e-08 | 0.00063 | 4.9e-05 | 0.201 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +0.9 (0.012 vs 0.0119) | -6.4e-07 | -1.3e-06 to +1.1e-08 | 0.0031 | 7.7e-05 | 6.35 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | vertical temperature -1.6 (0.501 vs 0.524) | -7.6e-07 | -2.5e-06 to +1.3e-08 | 0.0035 | 7.1e-05 | 10.8 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | plate-contact fraction +1.7 (0.0121 vs 0.0119) | -6.2e-07 | -1.2e-06 to +2.7e-08 | 0.0032 | 8.2e-05 | 6.31 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -7.3e-06 | -1.4e-05 to -3.2e-07 | 0.0078 | 1.2e-04 | 60.3 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -7.0e-06 | -9.8e-06 to +3.4e-06 | 0.0077 | 1.1e-04 | 74.2 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -7.2e-06 | -1.1e-05 to -5.6e-07 | 0.0079 | 1.1e-04 | 76.1 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.0e-07 | -3.3e-06 to +3.2e-07 | 0.074 | 6.8e-05 | 20.1 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -1.6e-07 | -4.4e-06 to +3.7e-07 | 0.02 | 7.1e-05 | 5.02 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -1.0e-07 | -1.4e-06 to +8.4e-08 | 0.0025 | 8.5e-05 | 1.28 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -4.8e-06 | -4.2e-05 to +1.3e-04 | 0.063 | 1.4e-04 | 279 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -4.8e-06 | -1.5e-05 to +1.4e-04 | 0.06 | 1.6e-04 | 361 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -5.2e-06 | -3.2e-05 to +4.0e-05 | 0.078 | 1.1e-04 | 373 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.1e-05 | -2.5e-05 to +1.0e-04 | 0.024 | 2.0e-04 | 440 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.2e-05 | -4.4e-05 to +5.6e-06 | 0.05 | 2.0e-04 | 881 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.0e-05 | -2.5e-05 to +6.5e-05 | 0.047 | 2.0e-04 | 1.02e+03 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.6e-07 | -3.4e-06 to +5.8e-08 | 0.05 | 5.2e-05 | 4.86 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -6.7e-09 | -3.3e-07 to +1.6e-07 | 0.0021 | 6.3e-05 | 0.678 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -5.0e-09 | -2.8e-07 to +1.3e-07 | 0.0066 | 4.2e-05 | 0.895 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -5.2e-06 | -1.5e-05 to +1.0e-07 | 0.057 | 7.8e-05 | 144 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -4.8e-06 | -1.4e-05 to +4.6e-06 | 0.041 | 8.5e-05 | 179 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -5.3e-06 | -2.4e-05 to +1.0e-06 | 0.059 | 7.8e-05 | 157 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.3e-05 | -2.8e-05 to +2.3e-05 | 0.048 | 1.3e-04 | 663 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.2e-05 | -2.8e-05 to +2.6e-06 | 0.046 | 1.1e-04 | 558 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.3e-05 | -3.0e-05 to +1.4e-05 | 0.049 | 1.5e-04 | 662 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -1.0e-06 | -1.6e-06 to +1.7e-07 | 0.0036 | 5.0e-05 | 48.5 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -9.4e-07 | -1.6e-06 to +5.8e-07 | 0.0036 | 5.7e-05 | 46.3 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -1.0e-06 | -1.7e-06 to +3.0e-07 | 0.0037 | 4.8e-05 | 50.1 / – |

## Stiffness 1e+10, 20 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical kinetic energy +1.7 (2.84 vs 2.81) | +2.8e-06 | -1.3e-07 to +6.2e-06 | 0.00028 | 8.1e-05 | 0.2 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | horizontal temperature -1.2 (0.388 vs 0.41) | +2.6e-06 | -2.6e-06 to +6.0e-06 | 0.00092 | 7.5e-05 | 0.194 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | vertical kinetic energy -1.3 (2.79 vs 2.81) | +2.7e-06 | +1.7e-07 to +8.3e-06 | 0.00061 | 8.1e-05 | 0.156 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.3 (1.27 vs 1.71) | -2.4e-05 | -1.5e-04 to +2.8e-05 | 0.0039 | 1.2e-04 | 1.81 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.8 (1.27 vs 1.71) | -2.5e-05 | -2.1e-04 to +2.4e-05 | 0.0033 | 1.3e-04 | 1.78 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | pass | vertical kinetic energy -2.4 (5.92 vs 5.95) | -5.3e-05 | -2.2e-04 to -1.0e-06 | 0.0047 | 1.2e-04 | 2.27 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.4e-04 | -5.1e-04 to -5.1e-05 | 0.0068 | 1.7e-04 | 9.51 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.0e-04 | -5.3e-04 to -3.3e-05 | 0.013 | 1.7e-04 | 9.04 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -9.0e-05 | -5.6e-04 to -1.5e-05 | 0.012 | 1.4e-04 | 6.71 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | plate-contact fraction +1.3 (0.0228 vs 0.0227) | +1.6e-06 | -1.6e-05 to +5.8e-06 | 0.0011 | 4.0e-05 | 0.172 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | vertical temperature +1.9 (0.376 vs 0.372) | +1.7e-06 | -3.0e-07 to +5.4e-06 | 0.0002 | 4.8e-05 | 0.172 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | vertical kinetic energy +1.4 (0.926 vs 0.924) | +1.6e-06 | -8.9e-07 to +5.5e-06 | 0 | 4.6e-05 | 0.136 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +2.2 (0.0121 vs 0.0119) | -1.5e-05 | -6.0e-05 to +4.0e-06 | 0.0033 | 7.2e-05 | 0.98 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | horizontal temperature +1.4 (0.156 vs 0.146) | -1.7e-05 | -5.3e-05 to +7.9e-06 | 0.0036 | 7.8e-05 | 1.03 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | layer thickness +1.5 (3.77 vs 3.72) | -1.4e-05 | -4.8e-05 to +4.3e-06 | 0.0034 | 6.6e-05 | 0.786 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -3.2e-04 to -6.2e-06 | 0.0084 | 9.9e-05 | 6.71 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.7e-04 | -3.4e-04 to -1.1e-05 | 0.008 | 1.2e-04 | 6.34 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -3.4e-04 to -6.3e-06 | 0.0084 | 1.1e-04 | 6.79 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | +3.2e-06 | -1.7e-04 to +4.6e-05 | 0.075 | 7.0e-05 | 1.51 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | +4.1e-06 | -3.6e-05 to +8.4e-05 | 0.025 | 7.9e-05 | 0.629 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | +6.2e-06 | -3.3e-06 to +1.7e-05 | 0.0073 | 7.4e-05 | 0.395 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.9e-04 | -6.5e-04 to +7.4e-04 | 0.081 | 1.4e-04 | 42.4 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -1.7e-04 | -5.5e-04 to +4.0e-03 | 0.064 | 1.3e-04 | 31.2 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -1.6e-04 | -4.5e-04 to +6.9e-04 | 0.069 | 1.4e-04 | 25.2 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.7e-04 | -6.2e-04 to +9.1e-03 | 0.052 | 2.2e-04 | 103 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -2.6e-04 | -4.4e-04 to +2.5e-05 | 0.013 | 2.0e-04 | 38.9 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.6e-04 | -7.1e-04 to +1.5e-04 | 0.041 | 1.8e-04 | 51.7 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | +8.8e-06 | -1.2e-05 to +1.8e-05 | 0.0012 | 3.7e-05 | 0.235 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | +8.7e-06 | -2.3e-05 to +2.2e-05 | 0.0017 | 6.4e-05 | 0.249 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | +8.4e-06 | -3.0e-05 to +1.7e-05 | 0.0093 | 4.4e-05 | 0.26 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -3.8e-04 to +2.6e-04 | 0.064 | 8.8e-05 | 19.8 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -5.4e-04 to +1.5e-05 | 0.06 | 8.5e-05 | 16.6 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -4.8e-04 to +1.9e-05 | 0.058 | 9.1e-05 | 12.6 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.9e-04 | -5.7e-04 to +1.7e-03 | 0.043 | 1.4e-04 | 65.1 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -3.0e-04 | -6.1e-04 to +3.7e-05 | 0.045 | 1.3e-04 | 54.3 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -3.4e-04 | -6.8e-04 to +6.6e-04 | 0.054 | 1.2e-04 | 67.9 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -2.4e-05 | -4.2e-05 to +4.3e-06 | 0.0031 | 5.4e-05 | 5.27 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -2.8e-05 | -4.4e-05 to +5.0e-06 | 0.0038 | 5.0e-05 | 6.9 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -2.7e-05 | -3.8e-05 to +6.3e-06 | 0.0037 | 6.7e-05 | 5.39 / – |

## Stiffness 1e+09, 80 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | horizontal temperature -0.8 (0.395 vs 0.41) | +4.5e-07 | -8.4e-07 to +1.5e-06 | 0.0011 | 2.5e-04 | 0.21 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -78.5 (1.26 vs 1.71) | -1.9e-05 | -6.0e-05 to -9.5e-06 | 0.0051 | 3.9e-04 | 5.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -74.2 (1.28 vs 1.71) | -1.9e-05 | -7.3e-05 to -8.9e-07 | 0.0057 | 3.8e-04 | 5.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.8 (1.27 vs 1.71) | -1.9e-05 | -6.8e-05 to -1.0e-06 | 0.0071 | 4.1e-04 | 6.04 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -4.3e-05 | -2.3e-04 to -2.5e-06 | 0.0098 | 5.2e-04 | 27.4 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature -2.2 (0.368 vs 0.372) | +4.3e-07 | -6.8e-07 to +9.0e-07 | 0.00048 | 1.6e-04 | 0.148 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | horizontal kinetic energy +1.2 (0.157 vs 0.148) | -1.7e-05 | -2.9e-05 to -2.8e-07 | 0.0059 | 2.5e-04 | 3.43 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.3e-05 | -1.5e-04 to -2.0e-06 | 0.012 | 3.9e-04 | 22.4 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.1e-06 | -2.4e-05 to +4.2e-06 | 0.047 | 2.8e-04 | 3.03 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -6.4e-05 | -2.2e-04 to +1.2e-03 | 0.061 | 4.6e-04 | 77.2 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -9.3e-05 | -1.9e-04 to +4.6e-04 | 0.03 | 6.5e-04 | 131 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -7.8e-07 | -3.8e-05 to +2.4e-06 | 0.014 | 1.6e-04 | 0.573 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -7.4e-05 | -1.6e-04 to +2.3e-06 | 0.046 | 2.8e-04 | 35.6 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.3e-04 | -3.1e-04 to +1.5e-04 | 0.048 | 4.0e-04 | 146 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -2.1e-05 | -3.2e-05 to +1.6e-05 | 0.007 | 1.6e-04 | 32.8 / – |

## Stiffness 1e+08, 80 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical kinetic energy -1.6 (2.78 vs 2.81) | -6.6e-07 | -3.9e-06 to +1.6e-06 | 0.002 | 8.2e-04 | 0.295 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | vertical temperature +1.0 (1.21 vs 1.19) | -7.9e-07 | -5.5e-06 to +1.9e-06 | 0.0019 | 8.5e-04 | 0.304 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | plate-contact fraction -2.1 (0.014 vs 0.0143) | -7.3e-07 | -5.5e-06 to +1.6e-06 | 0.002 | 8.4e-04 | 0.299 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | pass | centre-of-mass height +1.1 (15.5 vs 15.4) | -6.8e-05 | -9.7e-05 to +3.3e-05 | 0.0078 | 1.4e-03 | 8.39 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -74.5 (1.28 vs 1.71) | -5.1e-05 | -1.5e-04 to +2.2e-05 | 0.0081 | 1.3e-03 | 7.84 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.2 (1.27 vs 1.71) | -4.9e-05 | -1.5e-04 to +1.5e-05 | 0.0084 | 1.3e-03 | 7.48 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -9.2e-05 | -3.2e-04 to +1.6e-07 | 0.013 | 1.7e-03 | 30.8 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.1e-04 | -2.9e-04 to -3.9e-06 | 0.011 | 1.9e-03 | 30.8 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -9.3e-05 | -2.6e-04 to +7.0e-06 | 0.012 | 1.6e-03 | 30.2 / – |
| Gamma 3.5, f* 0.3, depth 15 | 4 | 120/120 (0) | no baseline yet |  | -1.2e-04 | -2.5e-04 to +1.7e-05 | 0.012 | 1.7e-03 | 42.1 / – |
| Gamma 3.5, f* 0.3, depth 15 | 5 | 120/120 (0) | no baseline yet |  | -9.3e-05 | -3.4e-04 to -7.4e-06 | 0.012 | 1.6e-03 | 39 / – |
| Gamma 3.5, f* 0.3, depth 15 | 6 | 120/120 (0) | no baseline yet |  | -1.3e-04 | -2.8e-04 to +9.0e-05 | 0.013 | 2.0e-03 | 42.6 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | centre-of-mass height -2.6 (4.51 vs 4.52) | +7.4e-07 | -5.3e-06 to +2.7e-06 | 0.0012 | 4.8e-04 | 0.178 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | centre-of-mass height -1.6 (4.51 vs 4.52) | +6.8e-07 | -3.4e-06 to +1.6e-06 | 0.0014 | 4.7e-04 | 0.179 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | centre-of-mass height -2.3 (4.51 vs 4.52) | +6.3e-07 | -8.3e-06 to +1.7e-06 | 0.0015 | 4.9e-04 | 0.182 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +3.0 (0.0122 vs 0.0119) | -5.2e-05 | -7.9e-05 to -2.5e-06 | 0.0088 | 7.9e-04 | 4.89 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | plate-contact fraction +1.5 (0.0121 vs 0.0119) | -5.4e-05 | -8.6e-05 to -2.0e-06 | 0.0093 | 8.3e-04 | 4.89 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | plate-contact fraction +1.8 (0.0121 vs 0.0119) | -5.3e-05 | -7.9e-05 to -9.8e-06 | 0.0091 | 7.8e-04 | 4.79 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.6e-04 | -2.2e-04 to -6.9e-06 | 0.014 | 1.2e-03 | 22.8 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.8e-04 | -2.8e-04 to -5.3e-06 | 0.015 | 1.2e-03 | 23.3 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.6e-04 | -2.6e-04 to -7.2e-06 | 0.014 | 1.3e-03 | 22.9 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-05 | -1.5e-04 to +2.8e-05 | 0.07 | 8.4e-04 | 5.34 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -1.5e-05 | -6.0e-05 to +1.5e-04 | 0.048 | 1.0e-03 | 2.84 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -1.6e-05 | -5.7e-05 to +4.8e-05 | 0.035 | 9.5e-04 | 2.76 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.2e-04 | -2.3e-04 to +1.3e-03 | 0.06 | 1.4e-03 | 56.5 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -1.2e-04 | -3.5e-04 to +1.1e-03 | 0.062 | 1.3e-03 | 57 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -1.1e-04 | -2.8e-04 to +1.6e-03 | 0.049 | 1.3e-03 | 49.9 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.8e-04 | -2.6e-04 to +4.9e-04 | 0.036 | 1.9e-03 | 115 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.8e-04 | -3.8e-04 to +7.5e-04 | 0.037 | 2.1e-03 | 115 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.8e-04 | -3.4e-04 to +1.3e-03 | 0.046 | 2.1e-03 | 149 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.3e-05 | -6.2e-05 to +4.4e-06 | 0.012 | 5.4e-04 | 0.83 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -1.1e-05 | -2.3e-05 to +5.8e-06 | 0.0063 | 6.3e-04 | 0.677 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -1.0e-05 | -2.5e-05 to +5.2e-06 | 0.0067 | 5.7e-04 | 0.66 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.5e-04 | -2.9e-04 to +1.1e-03 | 0.045 | 1.1e-03 | 30.8 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -1.7e-04 | -3.4e-04 to +6.1e-06 | 0.055 | 9.9e-04 | 34.6 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -1.8e-04 | -3.6e-04 to +1.4e-04 | 0.061 | 9.1e-04 | 36.6 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.5e-04 | -3.8e-04 to +4.1e-04 | 0.055 | 1.4e-03 | 105 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -2.5e-04 | -3.8e-04 to +2.7e-04 | 0.054 | 1.9e-03 | 106 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.6e-04 | -4.1e-04 to +7.9e-05 | 0.054 | 1.4e-03 | 103 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -7.0e-05 | -8.8e-05 to -3.0e-06 | 0.011 | 6.8e-04 | 54.5 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -7.0e-05 | -9.0e-05 to -2.3e-06 | 0.011 | 6.2e-04 | 55.1 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -7.3e-05 | -9.3e-05 to -3.6e-06 | 0.011 | 5.3e-04 | 58.2 / – |

## Stiffness 1e+08, 40 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | centre-of-mass height +0.7 (8.41 vs 8.39) | -1.0e-06 | -1.2e-05 to +5.0e-06 | 0.002 | 8.8e-04 | 0.225 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | vertical temperature +1.9 (1.22 vs 1.19) | -1.1e-06 | -1.2e-05 to +5.4e-06 | 0.002 | 8.3e-04 | 0.296 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | layer thickness +1.6 (3.8 vs 3.72) | -9.3e-08 | -7.9e-06 to +4.7e-06 | 0.002 | 8.4e-04 | 0.213 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -77.8 (1.26 vs 1.71) | -1.2e-04 | -5.1e-04 to -5.7e-06 | 0.0095 | 1.4e-03 | 4.15 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -77.5 (1.26 vs 1.71) | -1.2e-04 | -2.6e-04 to -1.7e-05 | 0.0076 | 1.3e-03 | 5.28 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.5 (1.27 vs 1.71) | -1.2e-04 | -2.6e-04 to +6.1e-04 | 0.0069 | 1.2e-03 | 4.13 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -5.7e-04 to +1.5e-04 | 0.01 | 1.9e-03 | 15.7 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -7.3e-04 to -6.3e-06 | 0.011 | 1.6e-03 | 23.4 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -4.7e-04 to +1.8e-05 | 0.011 | 1.6e-03 | 16.6 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | horizontal kinetic energy -1.4 (0.0907 vs 0.0915) | +2.9e-06 | -1.3e-05 to +5.6e-06 | 0.0016 | 5.3e-04 | 0.158 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | **fail** | vertical temperature +5.1 (0.382 vs 0.372) | +2.8e-06 | -1.3e-05 to +7.0e-06 | 0.0021 | 5.2e-04 | 0.216 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | centre-of-mass height -2.4 (4.51 vs 4.52) | +2.7e-06 | -1.5e-05 to +6.7e-06 | 0.0016 | 5.1e-04 | 0.155 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +2.2 (0.0121 vs 0.0119) | -1.3e-04 | -2.0e-04 to -1.2e-05 | 0.0095 | 9.5e-04 | 2.66 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | centre-of-mass height +1.5 (9.04 vs 9.01) | -1.3e-04 | -1.9e-04 to -1.7e-05 | 0.0095 | 9.0e-04 | 2.71 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | vertical temperature +1.5 (0.546 vs 0.524) | -1.3e-04 | -1.9e-04 to -2.8e-05 | 0.0093 | 8.7e-04 | 2.67 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.7e-04 | -5.1e-04 to -1.3e-05 | 0.014 | 1.2e-03 | 12.8 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -3.7e-04 | -5.2e-04 to -3.1e-05 | 0.015 | 1.2e-03 | 12.2 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -5.4e-04 to -1.6e-05 | 0.014 | 1.2e-03 | 12.8 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -4.2e-05 | -1.0e-04 to +1.6e-04 | 0.022 | 7.9e-04 | 1.16 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -4.5e-05 | -1.5e-04 to +6.4e-05 | 0.051 | 8.3e-04 | 3.45 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -3.1e-05 | -8.3e-05 to +1.1e-05 | 0.018 | 8.6e-04 | 1.08 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -2.7e-04 | -7.9e-04 to +2.0e-03 | 0.059 | 1.7e-03 | 29.1 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -2.7e-04 | -5.5e-04 to +1.1e-03 | 0.06 | 1.4e-03 | 37.8 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -3.1e-04 | -6.8e-04 to +5.4e-04 | 0.072 | 1.6e-03 | 33.7 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.8e-04 | -6.2e-04 to +1.6e-03 | 0.042 | 2.2e-03 | 67 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -5.9e-04 to +1.9e-03 | 0.03 | 2.0e-03 | 66.5 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -3.7e-04 | -6.4e-04 to +1.6e-03 | 0.049 | 1.9e-03 | 75.8 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.3e-05 | -1.2e-04 to +1.5e-05 | 0.0085 | 5.4e-04 | 0.49 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -3.0e-05 | -8.8e-05 to +3.2e-05 | 0.013 | 6.3e-04 | 0.451 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -2.8e-05 | -5.6e-05 to +2.0e-05 | 0.0064 | 4.9e-04 | 0.605 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -6.2e-04 to +3.8e-04 | 0.056 | 1.0e-03 | 17.7 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -6.9e-04 to +1.8e-04 | 0.056 | 1.0e-03 | 16.9 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -6.5e-04 to +1.1e-04 | 0.052 | 9.2e-04 | 16.3 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -5.1e-04 | -7.6e-04 to +7.8e-04 | 0.057 | 1.6e-03 | 54.9 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -5.5e-04 | -7.9e-04 to +2.8e-04 | 0.059 | 1.5e-03 | 72.9 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -5.2e-04 | -7.7e-04 to +2.9e-04 | 0.052 | 1.6e-03 | 55.1 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -1.5e-04 | -1.9e-04 to +2.4e-05 | 0.011 | 6.9e-04 | 29.8 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -1.4e-04 | -1.8e-04 to -9.4e-06 | 0.011 | 6.3e-04 | 36.5 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -1.4e-04 | -1.7e-04 to +2.9e-06 | 0.011 | 5.7e-04 | 27.5 / – |

## Stiffness 1e+08, 20 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.3 (1.23 vs 1.19) | -3.1e-06 | -2.8e-05 to +1.3e-05 | 0.0019 | 8.7e-04 | 0.19 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | plate-contact fraction +1.8 (0.0146 vs 0.0143) | +5.0e-08 | -1.9e-05 to +1.8e-05 | 0.0019 | 8.7e-04 | 0.249 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | layer thickness -0.8 (3.68 vs 3.72) | -2.0e-06 | -3.1e-05 to +1.3e-05 | 0.002 | 8.6e-04 | 0.238 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -74.9 (1.28 vs 1.71) | -3.1e-04 | -6.4e-04 to +1.7e-03 | 0.0078 | 1.4e-03 | 2.45 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | pass | vertical kinetic energy +1.2 (5.97 vs 5.95) | -3.8e-04 | -5.5e-04 to -1.1e-05 | 0.0081 | 1.6e-03 | 3.27 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -78.5 (1.26 vs 1.71) | -3.1e-04 | -9.8e-04 to -2.2e-05 | 0.0077 | 1.4e-03 | 2.98 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -6.4e-04 | -1.5e-03 to -1.4e-05 | 0.012 | 1.7e-03 | 9.68 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -6.5e-04 | -1.8e-03 to -2.1e-05 | 0.012 | 2.0e-03 | 12.7 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -6.4e-04 | -1.4e-03 to +4.4e-04 | 0.012 | 2.0e-03 | 9.76 / – |
| Gamma 3.5, f* 0.3, depth 15 | 4 | 120/120 (0) | no baseline yet |  | -5.1e-04 | -1.7e-03 to -1.5e-05 | 0.014 | 2.0e-03 | 11.9 / – |
| Gamma 3.5, f* 0.3, depth 15 | 5 | 120/120 (0) | no baseline yet |  | -6.4e-04 | -1.2e-03 to -2.8e-05 | 0.013 | 2.1e-03 | 12.9 / – |
| Gamma 3.5, f* 0.3, depth 15 | 6 | 120/120 (0) | no baseline yet |  | -6.4e-04 | -1.9e-03 to -1.3e-05 | 0.012 | 1.8e-03 | 13 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | horizontal kinetic energy -2.7 (0.09 vs 0.0915) | +8.8e-06 | -4.8e-05 to +1.8e-05 | 0.0016 | 5.0e-04 | 0.143 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | vertical kinetic energy +2.2 (0.928 vs 0.924) | +7.8e-06 | -4.5e-05 to +2.7e-05 | 0.0021 | 5.1e-04 | 0.187 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | horizontal kinetic energy -3.0 (0.0898 vs 0.0915) | +8.1e-06 | -4.9e-05 to +1.8e-05 | 0.0014 | 5.0e-04 | 0.199 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | centre-of-mass height -1.7 (8.97 vs 9.01) | -3.7e-04 | -5.4e-04 to -1.6e-05 | 0.0095 | 8.8e-04 | 1.55 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | horizontal temperature +1.1 (0.154 vs 0.146) | -3.6e-04 | -5.1e-04 to -1.5e-05 | 0.0096 | 8.5e-04 | 2.01 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | plate-contact fraction +2.6 (0.0122 vs 0.0119) | -3.7e-04 | -6.2e-04 to -3.7e-05 | 0.0097 | 8.6e-04 | 2.47 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.8e-04 | -1.2e-03 to -5.2e-05 | 0.015 | 1.3e-03 | 7.4 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -8.3e-04 | -1.2e-03 to -3.5e-05 | 0.015 | 1.3e-03 | 8.99 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -8.8e-04 | -1.1e-03 to -3.6e-05 | 0.015 | 1.2e-03 | 11 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.4e-04 | -3.6e-04 to +4.0e-04 | 0.036 | 9.4e-04 | 0.924 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -1.4e-04 | -3.5e-04 to +4.7e-05 | 0.041 | 9.6e-04 | 1.24 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -7.7e-05 | -1.9e-04 to +8.9e-06 | 0.012 | 9.9e-04 | 0.559 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -7.2e-04 | -1.1e-03 to +1.7e-03 | 0.063 | 1.5e-03 | 16.4 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -7.6e-04 | -1.9e-03 to +3.1e-03 | 0.074 | 1.4e-03 | 23.5 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -6.4e-04 | -1.3e-03 to +2.5e-03 | 0.057 | 1.5e-03 | 19.1 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.0e-04 | -1.1e-03 to +4.6e-03 | 0.039 | 1.9e-03 | 35.1 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -9.0e-04 | -1.9e-03 to +3.4e-03 | 0.054 | 2.0e-03 | 55 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -8.2e-04 | -1.2e-03 to +3.3e-03 | 0.028 | 2.3e-03 | 33.1 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.0e-04 | -2.1e-04 to +6.5e-05 | 0.0073 | 6.0e-04 | 0.3 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -1.0e-04 | -3.4e-04 to +5.5e-05 | 0.0083 | 6.4e-04 | 0.398 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -1.0e-04 | -2.1e-04 to +4.9e-05 | 0.0078 | 4.9e-04 | 0.386 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -8.3e-04 | -1.3e-03 to +8.5e-04 | 0.053 | 9.0e-04 | 11.6 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -8.9e-04 | -1.8e-03 to +3.6e-04 | 0.066 | 9.0e-04 | 13.5 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -8.2e-04 | -1.4e-03 to +4.8e-04 | 0.056 | 1.2e-03 | 9.2 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.8e-03 to +1.0e-03 | 0.058 | 1.6e-03 | 45.2 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.1e-03 | -1.8e-03 to +9.3e-03 | 0.058 | 1.5e-03 | 38.5 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -2.2e-03 to +3.5e-04 | 0.058 | 1.3e-03 | 28.7 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -3.1e-04 | -3.8e-04 to -2.7e-05 | 0.011 | 6.6e-04 | 19.4 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -3.1e-04 | -3.9e-04 to -2.2e-05 | 0.011 | 6.4e-04 | 15.6 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -3.1e-04 | -3.7e-04 to -2.7e-05 | 0.011 | 7.1e-04 | 15.4 / – |

## Stiffness 1e+08, 10 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature -1.2 (1.17 vs 1.19) | +2.1e-05 | -7.4e-05 to +7.5e-05 | 0.0021 | 8.5e-04 | 0.163 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | horizontal temperature -1.6 (0.38 vs 0.41) | +2.3e-05 | -6.0e-05 to +7.4e-05 | 0.0024 | 8.5e-04 | 0.21 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | vertical temperature -1.4 (1.17 vs 1.19) | +2.3e-05 | -5.7e-05 to +7.6e-05 | 0.0022 | 8.6e-04 | 0.159 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.6 (1.27 vs 1.71) | -9.1e-04 | -2.1e-03 to -5.4e-05 | 0.01 | 1.2e-03 | 1.51 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -77.3 (1.26 vs 1.71) | -9.5e-04 | -2.5e-03 to -1.7e-05 | 0.0085 | 1.4e-03 | 1.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -75.9 (1.27 vs 1.71) | -9.3e-04 | -2.5e-03 to -2.9e-05 | 0.0084 | 1.2e-03 | 1.49 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.8e-03 | -3.2e-03 to +9.2e-04 | 0.012 | 1.8e-03 | 7.68 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.7e-03 | -3.8e-03 to -8.1e-05 | 0.013 | 2.1e-03 | 7.67 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.7e-03 | -3.5e-03 to +1.7e-03 | 0.015 | 2.2e-03 | 6.2 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature -2.4 (0.368 vs 0.372) | +5.5e-05 | -1.4e-04 to +1.1e-04 | 0.0015 | 5.1e-04 | 0.137 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | centre-of-mass height -1.7 (4.51 vs 4.52) | +5.3e-05 | -1.5e-04 to +8.5e-05 | 0.0017 | 5.2e-04 | 0.177 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | horizontal temperature +2.3 (0.092 vs 0.0908) | +5.3e-05 | -1.9e-04 to +9.0e-05 | 0.0014 | 5.0e-04 | 0.133 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +0.9 (0.012 vs 0.0119) | -1.1e-03 | -1.7e-03 to -1.2e-04 | 0.01 | 7.7e-04 | 1.04 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | plate-contact fraction +2.6 (0.0122 vs 0.0119) | -1.1e-03 | -1.6e-03 to -1.1e-04 | 0.011 | 8.6e-04 | 1.3 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | plate-contact fraction +1.2 (0.012 vs 0.0119) | -1.2e-03 | -1.7e-03 to -1.7e-04 | 0.01 | 7.5e-04 | 1.04 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -3.1e-03 to -8.0e-05 | 0.016 | 1.3e-03 | 4.18 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -3.1e-03 to -1.3e-04 | 0.016 | 1.3e-03 | 5.29 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -2.9e-03 to -1.2e-04 | 0.016 | 1.3e-03 | 4.18 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -4.6e-04 | -1.1e-03 to +2.5e-04 | 0.04 | 8.4e-04 | 0.706 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -5.6e-04 | -1.6e-03 to +4.6e-04 | 0.068 | 9.6e-04 | 0.943 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -2.8e-04 | -8.0e-04 to +1.2e-04 | 0.017 | 9.0e-04 | 0.453 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.8e-03 | -3.0e-03 to +2.4e-03 | 0.053 | 1.4e-03 | 9.76 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -1.7e-03 | -2.8e-03 to +3.7e-03 | 0.051 | 1.3e-03 | 10.1 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -1.8e-03 | -2.8e-03 to +1.8e-03 | 0.056 | 1.3e-03 | 8.26 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-03 | -3.1e-03 to +2.2e-02 | 0.048 | 2.2e-03 | 22.2 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -2.2e-03 | -4.0e-03 to +2.5e-02 | 0.055 | 1.9e-03 | 28.7 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.2e-03 | -3.6e-03 to +7.1e-03 | 0.046 | 1.9e-03 | 20 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.4e-04 | -6.4e-04 to +2.0e-04 | 0.0073 | 5.5e-04 | 0.233 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -3.2e-04 | -7.0e-04 to +1.8e-04 | 0.0084 | 6.4e-04 | 0.295 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -3.7e-04 | -8.0e-04 to +2.9e-04 | 0.019 | 4.7e-04 | 0.264 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-03 | -3.4e-03 to +1.8e-03 | 0.052 | 1.3e-03 | 4.77 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -2.4e-03 | -3.8e-03 to +7.9e-04 | 0.064 | 8.9e-04 | 7.02 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -3.1e-03 to +1.8e-03 | 0.061 | 8.8e-04 | 5.28 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.9e-03 | -4.0e-03 to +2.9e-03 | 0.064 | 1.7e-03 | 16.3 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -2.9e-03 | -4.1e-03 to +1.2e-02 | 0.062 | 1.7e-03 | 16.2 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -2.9e-03 | -5.0e-03 to +5.5e-04 | 0.062 | 1.6e-03 | 16.1 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -7.8e-04 | -1.1e-03 to +1.1e-03 | 0.012 | 6.3e-04 | 11.6 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -7.8e-04 | -1.1e-03 to -5.4e-05 | 0.012 | 6.8e-04 | 11.1 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -7.7e-04 | -1.1e-03 to -1.5e-05 | 0.012 | 5.9e-04 | 9.28 / – |

## Stiffness 1e+08, 5 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.3 (1.23 vs 1.19) | +3.6e-04 | +6.5e-05 to +6.1e-04 | 0.0028 | 9.7e-04 | 0.214 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -76.3 (1.27 vs 1.71) | -3.2e-03 | -7.0e-03 to -2.1e-04 | 0.014 | 1.2e-03 | 1.1 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -5.6e-03 | -9.2e-03 to -3.7e-04 | 0.018 | 1.7e-03 | 5.07 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | **fail** | vertical temperature +4.5 (0.381 vs 0.372) | +4.0e-04 | -4.2e-04 to +6.8e-04 | 0.0021 | 5.1e-04 | 0.135 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +1.8 (0.0121 vs 0.0119) | -4.1e-03 | -5.5e-03 to -3.3e-04 | 0.015 | 8.6e-04 | 0.708 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -7.4e-03 | -1.1e-02 to -2.0e-04 | 0.024 | 1.2e-03 | 3.42 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.5e-03 | -4.0e-03 to +1.9e-03 | 0.067 | 1.1e-03 | 0.484 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -6.6e-03 | -1.1e-02 to +3.8e-03 | 0.092 | 1.4e-03 | 5.61 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -5.9e-03 | -9.1e-03 to +3.3e-05 | 0.034 | 2.4e-03 | 8.82 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.1e-03 | -2.3e-03 to +1.3e-03 | 0.011 | 5.8e-04 | 0.198 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -7.7e-03 | -1.0e-02 to +1.1e-02 | 0.079 | 9.6e-04 | 3.22 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.4e-03 | -1.2e-02 to +9.0e-03 | 0.076 | 1.5e-03 | 9.06 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -2.5e-03 | -3.8e-03 to +1.3e-04 | 0.014 | 5.9e-04 | 5.24 / – |

## Stiffness 3e+07, 20 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | layer thickness +1.4 (3.79 vs 3.72) | -2.9e-05 | -8.6e-05 to +6.5e-06 | 0.0027 | 1.5e-03 | 0.2 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | vertical temperature +2.7 (1.23 vs 1.19) | -3.7e-05 | -8.0e-05 to +1.2e-05 | 0.003 | 1.5e-03 | 0.207 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | layer thickness +1.1 (3.77 vs 3.72) | -3.4e-05 | -1.2e-04 to +1.5e-05 | 0.003 | 1.5e-03 | 0.203 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | pass | centre-of-mass height +2.5 (15.5 vs 15.4) | -5.4e-04 | -1.2e-03 to -1.3e-05 | 0.0097 | 2.7e-03 | 2.56 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | pass | layer thickness +1.9 (8.1 vs 8.03) | -5.4e-04 | -1.1e-03 to -1.4e-05 | 0.0094 | 2.7e-03 | 2.55 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy +5.1 (1.74 vs 1.71) | -5.3e-04 | -1.1e-03 to +1.3e-04 | 0.0094 | 2.5e-03 | 2.57 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -7.9e-04 | -2.4e-03 to +1.3e-05 | 0.013 | 3.3e-03 | 9.64 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -8.4e-04 | -1.7e-03 to +7.8e-05 | 0.012 | 3.5e-03 | 9.47 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -8.5e-04 | -1.6e-03 to +9.5e-04 | 0.012 | 3.4e-03 | 9.52 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | plate-contact fraction -3.0 (0.0224 vs 0.0227) | -1.4e-06 | -1.3e-04 to +1.4e-05 | 0.0022 | 9.3e-04 | 0.149 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | vertical kinetic energy +2.8 (0.928 vs 0.924) | -1.4e-06 | -1.2e-04 to +1.9e-05 | 0.002 | 9.9e-04 | 0.147 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 3 | 120/120 (0) | pass | vertical temperature +2.6 (0.378 vs 0.372) | -3.6e-07 | -1.5e-04 to +1.5e-05 | 0.0021 | 9.4e-04 | 0.151 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | vertical temperature +2.1 (0.555 vs 0.524) | -5.4e-04 | -7.6e-04 to -2.6e-05 | 0.011 | 1.8e-03 | 1.64 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | plate-contact fraction +2.9 (0.0122 vs 0.0119) | -5.3e-04 | -7.1e-04 to -4.4e-05 | 0.011 | 1.6e-03 | 1.65 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 3 | 120/120 (0) | pass | plate-contact fraction +1.7 (0.0121 vs 0.0119) | -5.4e-04 | -7.1e-04 to -5.4e-05 | 0.011 | 1.5e-03 | 1.65 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.7e-03 to -6.2e-05 | 0.016 | 2.5e-03 | 6.16 / – |
| Gamma 3.5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.7e-03 to -6.7e-05 | 0.016 | 2.4e-03 | 6.24 / – |
| Gamma 3.5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.5e-03 to -4.6e-05 | 0.015 | 2.2e-03 | 6.23 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -2.4e-04 | -5.9e-04 to +2.9e-04 | 0.038 | 1.7e-03 | 0.879 / – |
| Gamma 5, f* 0.3, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -2.6e-04 | -7.8e-04 to +1.3e-04 | 0.035 | 1.7e-03 | 0.927 / – |
| Gamma 5, f* 0.3, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -1.8e-04 | -4.0e-04 to +5.8e-05 | 0.033 | 2.0e-03 | 0.864 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -8.7e-04 | -1.3e-03 to +1.6e-03 | 0.055 | 2.6e-03 | 11.8 / – |
| Gamma 5, f* 0.3, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -7.9e-04 | -1.6e-03 to +7.5e-03 | 0.053 | 2.3e-03 | 11.3 / – |
| Gamma 5, f* 0.3, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -8.1e-04 | -1.5e-03 to +2.1e-03 | 0.046 | 2.3e-03 | 10.7 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.0e-03 | -1.5e-03 to +3.8e-03 | 0.042 | 3.5e-03 | 27.2 / – |
| Gamma 5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.0e-03 | -1.9e-03 to +6.3e-03 | 0.036 | 5.0e-03 | 23.3 / – |
| Gamma 5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.0e-03 | -1.6e-03 to +3.1e-03 | 0.023 | 4.6e-03 | 20.7 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -4.0e-04 to +5.8e-05 | 0.0098 | 1.1e-03 | 0.349 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -3.0e-04 to +3.1e-05 | 0.0096 | 1.0e-03 | 0.342 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -2.0e-04 | -2.9e-04 to +3.8e-05 | 0.0086 | 1.2e-03 | 0.326 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.1e-03 | -1.9e-03 to +1.2e-03 | 0.051 | 1.9e-03 | 7.23 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -1.1e-03 | -1.7e-03 to +2.8e-03 | 0.049 | 1.7e-03 | 7.18 / – |
| Gamma 5, f* 0.5, depth 10 | 3 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.8e-03 to +3.4e-03 | 0.055 | 1.6e-03 | 7.59 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.5e-03 | -2.0e-03 to +2.6e-03 | 0.058 | 2.5e-03 | 27.1 / – |
| Gamma 5, f* 0.5, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.5e-03 | -2.4e-03 to +2.3e-03 | 0.056 | 3.2e-03 | 27.1 / – |
| Gamma 5, f* 0.5, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -1.4e-03 | -2.2e-03 to +9.9e-03 | 0.053 | 2.4e-03 | 20.5 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -4.6e-04 | -5.9e-04 to +1.3e-04 | 0.013 | 1.3e-03 | 15.4 / – |
| Gamma 5, f* 0.44, 3D | 2 | 120/120 (0) | no baseline yet |  | -4.7e-04 | -6.1e-04 to +1.8e-05 | 0.013 | 1.3e-03 | 15.3 / – |
| Gamma 5, f* 0.44, 3D | 3 | 120/120 (0) | no baseline yet |  | -4.7e-04 | -6.2e-04 to -2.8e-05 | 0.012 | 1.1e-03 | 18.9 / – |

## Stiffness 3e+07, 10 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +1.8 (1.22 vs 1.19) | -8.4e-05 | -2.4e-04 to +3.1e-05 | 0.0028 | 1.5e-03 | 0.174 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | calm state (not counted) | horizontal kinetic energy -24.5 (1.57 vs 1.71) | -1.5e-03 | -3.6e-03 to -6.6e-05 | 0.011 | 2.5e-03 | 1.56 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -4.3e-03 to +6.9e-04 | 0.012 | 3.6e-03 | 5.63 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | horizontal temperature -2.0 (0.0897 vs 0.0908) | +3.5e-05 | -4.2e-04 to +9.0e-05 | 0.002 | 9.1e-04 | 0.141 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +1.7 (0.0121 vs 0.0119) | -1.6e-03 | -2.4e-03 to -1.5e-04 | 0.012 | 1.6e-03 | 1.08 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.9e-03 | -4.0e-03 to -1.2e-04 | 0.017 | 2.4e-03 | 3.67 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -7.9e-04 | -1.3e-03 to +1.1e-03 | 0.025 | 1.6e-03 | 0.664 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -4.3e-03 to +1.1e-02 | 0.058 | 3.2e-03 | 8.42 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.4e-03 | -3.8e-03 to +7.5e-05 | 0.021 | 3.9e-03 | 14.3 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -7.0e-04 | -1.0e-03 to +1.5e-04 | 0.0098 | 1.0e-03 | 0.326 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -3.0e-03 | -4.1e-03 to +1.0e-03 | 0.055 | 1.9e-03 | 5.32 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.4e-03 | -4.7e-03 to +7.9e-03 | 0.057 | 3.4e-03 | 14.9 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -1.1e-03 | -1.7e-03 to -7.1e-05 | 0.013 | 1.1e-03 | 11.3 / – |

## Conditions with no baseline: bulk means by setting

Neither sequel's unmodified engine nor the 1998 C code completes these conditions, so the bulk rule cannot be applied. Each row gives the 100-cycle means (cycles 20 to 120) of one setting: the mean over its seeds, and in brackets the spread (largest minus smallest) where more than one seed has finished. If the physics does not depend on the knobs, the rows agree within the seed spread. Units: heights in sphere diameters, energies and temperatures per sphere in the program's units.

### Gamma 3.5, f* 0.3, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 22.19 (0.1) | 14.87 (0.18) | 9.789 (0.044) | 1.945 (0.0059) | 5.995 (0.061) | 1.823 (0.0064) | 0.01455 (0.00019) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 22.27 (0.23) | 14.19 (1.6) | 9.647 (0.34) | 2.33 (1) | 5.757 (0.56) | 2.249 (1.1) | 0.01393 (0.0015) |
| stiffness 1e+09, 80 kicks | 1 | 22.13 | 14.77 | 9.765 | 1.963 | 5.969 | 1.84 | 0.01459 |
| stiffness 1e+08, 80 kicks | 1, 2, 3, 4, 5, 6 | 22.3 (0.26) | 14.19 (1.8) | 9.652 (0.4) | 2.354 (1) | 5.751 (0.62) | 2.277 (1.1) | 0.01395 (0.0016) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 22.24 (0.039) | 14.93 (0.15) | 9.825 (0.019) | 1.932 (0.0082) | 6.025 (0.046) | 1.81 (0.0079) | 0.01458 (7.5e-05) |
| stiffness 1e+08, 20 kicks | 1, 2, 3, 4, 5, 6 | 22.4 (0.32) | 13.56 (1.6) | 9.527 (0.38) | 2.78 (1) | 5.539 (0.61) | 2.748 (1.1) | 0.01337 (0.0017) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 22.41 (0.011) | 13.29 (0.12) | 9.478 (0.06) | 2.956 (0.0091) | 5.463 (0.07) | 2.941 (0.011) | 0.01313 (4.4e-05) |
| stiffness 1e+08, 5 kicks | 1 | 22.45 | 13.32 | 9.485 | 2.937 | 5.485 | 2.919 | 0.01314 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 22.43 (0.059) | 13.42 (0.46) | 9.486 (0.068) | 2.859 (0.29) | 5.474 (0.11) | 2.83 (0.32) | 0.01318 (0.00027) |
| stiffness 3e+07, 10 kicks | 1 | 22.49 | 13.33 | 9.498 | 2.956 | 5.485 | 2.94 | 0.0131 |

### Gamma 3.5, f* 0.5, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 13.8 (0.015) | 5.994 (0.022) | 3.062 (0.011) | 0.4879 (0.0037) | 1.007 (0.01) | 0.4837 (0.0036) | 0.007495 (7.4e-05) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 13.74 (0.12) | 6.051 (0.15) | 3.083 (0.057) | 0.4562 (0.11) | 1.04 (0.081) | 0.4512 (0.11) | 0.007695 (0.00042) |
| stiffness 1e+09, 80 kicks | 1 | 13.81 | 5.997 | 3.063 | 0.4887 | 1.014 | 0.4842 | 0.007551 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 13.7 (0.16) | 6.119 (0.15) | 3.104 (0.051) | 0.4087 (0.13) | 1.075 (0.083) | 0.4011 (0.13) | 0.007909 (0.00043) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 13.78 (0.076) | 6.023 (0.071) | 3.072 (0.029) | 0.4774 (0.054) | 1.028 (0.04) | 0.4732 (0.057) | 0.007662 (0.00018) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 13.77 (0.13) | 6.016 (0.096) | 3.067 (0.033) | 0.4613 (0.084) | 1.022 (0.076) | 0.457 (0.087) | 0.007704 (0.00041) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 13.79 (0.045) | 5.997 (0.032) | 3.06 (0.017) | 0.4788 (0.03) | 1.01 (0.028) | 0.475 (0.03) | 0.007642 (0.00012) |
| stiffness 1e+08, 5 kicks | 1 | 13.8 | 6.001 | 3.064 | 0.4967 | 1.015 | 0.4934 | 0.007641 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 13.8 (0.031) | 6.024 (0.031) | 3.077 (0.019) | 0.4954 (0.0054) | 1.033 (0.026) | 0.492 (0.0061) | 0.007689 (0.00014) |
| stiffness 3e+07, 10 kicks | 1 | 13.63 | 6.201 | 3.141 | 0.3696 | 1.122 | 0.3598 | 0.008261 |

### Gamma 5, f* 0.3, depth 5

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 11.97 (0.13) | 4.369 (4.9) | 7.085 (0.91) | 0.1916 (0.27) | 2.132 (5.1) | 0.1866 (0.26) | 0.0241 (0.0067) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 12.02 (0.084) | 4.475 (4.5) | 7.121 (0.67) | 0.1829 (0.18) | 2.21 (5) | 0.1781 (0.18) | 0.02389 (0.0056) |
| stiffness 1e+09, 80 kicks | 1 | 11.97 | 2.852 | 7.369 | 0.1142 | 0.4853 | 0.1116 | 0.02585 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 11.99 (0.24) | 3.112 (1.3) | 7.309 (0.26) | 0.1269 (0.088) | 0.6715 (0.69) | 0.1242 (0.086) | 0.02556 (0.0032) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 12.01 (0.2) | 4.241 (3.9) | 7.07 (0.82) | 0.1912 (0.21) | 1.8 (3.8) | 0.186 (0.21) | 0.0236 (0.0063) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 11.98 (0.086) | 4.317 (4.8) | 7.132 (0.82) | 0.1798 (0.23) | 2.133 (5.1) | 0.1748 (0.22) | 0.02453 (0.0062) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 11.99 (0.18) | 4.224 (4.5) | 7.155 (0.75) | 0.1766 (0.23) | 1.953 (4.5) | 0.1718 (0.22) | 0.02431 (0.0067) |
| stiffness 1e+08, 5 kicks | 1 | 11.95 | 2.916 | 7.341 | 0.1103 | 0.5343 | 0.1087 | 0.0261 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 12.02 (0.1) | 3.534 (1.8) | 7.219 (0.38) | 0.151 (0.076) | 1.094 (1.8) | 0.1482 (0.075) | 0.02473 (0.004) |
| stiffness 3e+07, 10 kicks | 1 | 12.07 | 3.266 | 7.265 | 0.1662 | 0.6264 | 0.1636 | 0.02513 |

### Gamma 5, f* 0.3, depth 10

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 23.45 (0.16) | 4.928 (0.072) | 14.8 (0.087) | 0.1842 (0.024) | 0.5953 (0.038) | 0.1717 (0.028) | 0.01415 (0.00013) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 23.45 (0.069) | 4.582 (0.11) | 14.91 (0.077) | 0.1405 (0.042) | 0.5041 (0.029) | 0.1311 (0.037) | 0.01417 (0.00029) |
| stiffness 1e+09, 80 kicks | 1 | 23.42 | 4.595 | 14.87 | 0.1497 | 0.5244 | 0.1378 | 0.01416 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 23.5 (0.12) | 5.031 (0.62) | 14.82 (0.18) | 0.1843 (0.075) | 0.6316 (0.18) | 0.1692 (0.067) | 0.01431 (0.00049) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 23.42 (0.17) | 4.787 (0.68) | 14.85 (0.22) | 0.1659 (0.12) | 0.5534 (0.15) | 0.1545 (0.12) | 0.01437 (0.00025) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 23.43 (0.017) | 4.735 (0.54) | 14.88 (0.18) | 0.1582 (0.068) | 0.5465 (0.16) | 0.1467 (0.061) | 0.01431 (9.2e-05) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 23.51 (0.086) | 5.294 (0.73) | 14.66 (0.34) | 0.2657 (0.17) | 0.7044 (0.25) | 0.2441 (0.15) | 0.01417 (0.00025) |
| stiffness 1e+08, 5 kicks | 1 | 23.4 | 4.872 | 14.81 | 0.178 | 0.5825 | 0.1661 | 0.01428 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 23.49 (0.021) | 5.409 (0.77) | 14.59 (0.42) | 0.2869 (0.18) | 0.7699 (0.3) | 0.266 (0.17) | 0.01427 (0.0004) |
| stiffness 3e+07, 10 kicks | 1 | 23.55 | 5.091 | 14.8 | 0.219 | 0.649 | 0.2003 | 0.01435 |

### Gamma 5, f* 0.3, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 35.32 (0.21) | 10.52 (4.5) | 19.37 (4) | 2.145 (2.6) | 2.187 (1.8) | 0.9095 (0.89) | 0.008082 (0.0015) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 35.37 (0.77) | 10.41 (6) | 19.12 (6.2) | 2.3 (4.1) | 2.119 (2.6) | 0.8972 (1.2) | 0.007989 (0.0029) |
| stiffness 1e+09, 80 kicks | 1 | 35.12 | 11.44 | 18.79 | 2.269 | 2.597 | 1.057 | 0.008248 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 35.22 (0.29) | 9.795 (3.5) | 20.14 (2.9) | 1.617 (1.9) | 1.829 (1.5) | 0.7472 (0.68) | 0.008754 (0.0012) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 35.3 (0.56) | 10.05 (4.7) | 19.75 (4.6) | 1.834 (3) | 2.008 (2.2) | 0.7994 (0.95) | 0.008454 (0.0021) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 35.21 (0.59) | 10.23 (5.3) | 19.86 (5.1) | 1.663 (3.3) | 1.966 (2.3) | 0.831 (1.1) | 0.008658 (0.0023) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 35.25 (0.26) | 9.068 (1.4) | 21.04 (1.9) | 1.038 (1.5) | 1.493 (0.68) | 0.5574 (0.41) | 0.009019 (0.00082) |
| stiffness 1e+08, 5 kicks | 1 | 35.13 | 13.35 | 16.08 | 3.914 | 3.856 | 1.541 | 0.007213 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 35.51 (0.084) | 11.28 (3.9) | 18.53 (3.8) | 2.689 (2.4) | 2.586 (1.7) | 1.047 (0.85) | 0.007871 (0.0015) |
| stiffness 3e+07, 10 kicks | 1 | 35.38 | 13.36 | 16.09 | 4.287 | 3.548 | 1.572 | 0.006964 |

### Gamma 5, f* 0.44, 3D, 2400 spheres

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 7.711 (0.035) | 2.815 (0.025) | 3.149 (0.027) | 0.2921 (0.032) | 0.2783 (0.0043) | 0.155 (0.0063) | 0.02042 (0.00013) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 7.666 (0.1) | 2.836 (0.067) | 3.114 (0.14) | 0.2748 (0.061) | 0.2877 (0.038) | 0.1819 (0.082) | 0.02048 (0.00071) |
| stiffness 1e+09, 80 kicks | 1 | 7.723 | 2.831 | 3.133 | 0.3058 | 0.2812 | 0.1534 | 0.02023 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 7.717 (0.0057) | 2.858 (0.031) | 3.089 (0.064) | 0.3378 (0.039) | 0.2814 (0.0069) | 0.1593 (0.0049) | 0.02034 (0.00047) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 7.706 (0.034) | 2.836 (0.041) | 3.131 (0.076) | 0.3039 (0.065) | 0.2793 (0.011) | 0.158 (0.011) | 0.02061 (0.00071) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 7.707 (0.013) | 2.833 (0.11) | 3.125 (0.19) | 0.3051 (0.1) | 0.283 (0.019) | 0.1607 (0.028) | 0.02042 (0.00093) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 7.717 (0.0052) | 2.829 (0.081) | 3.134 (0.12) | 0.3066 (0.076) | 0.2823 (0.02) | 0.155 (0.025) | 0.02042 (0.00054) |
| stiffness 1e+08, 5 kicks | 1 | 7.662 | 2.738 | 3.237 | 0.1999 | 0.2822 | 0.1713 | 0.02083 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 7.696 (0.031) | 2.846 (0.087) | 3.106 (0.13) | 0.2996 (0.073) | 0.2982 (0.016) | 0.1762 (0.024) | 0.02022 (0.00052) |
| stiffness 3e+07, 10 kicks | 1 | 7.711 | 2.899 | 3.031 | 0.366 | 0.2933 | 0.1661 | 0.02022 |

### Gamma 5, f* 0.5, depth 5

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 5.948 (0.088) | 2.092 (0.21) | 2.547 (0.087) | 0.07147 (0.021) | 0.2818 (0.067) | 0.07052 (0.021) | 0.02849 (0.0014) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 5.982 (0.07) | 2.185 (0.15) | 2.511 (0.062) | 0.08127 (0.016) | 0.2973 (0.042) | 0.08013 (0.016) | 0.02827 (0.00093) |
| stiffness 1e+09, 80 kicks | 1 | 5.968 | 2.134 | 2.519 | 0.08091 | 0.2852 | 0.08 | 0.02811 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 5.969 (0.027) | 2.16 (0.019) | 2.518 (0.022) | 0.078 (0.0063) | 0.2923 (0.013) | 0.0769 (0.0064) | 0.02848 (0.00064) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 5.975 (0.023) | 2.174 (0.036) | 2.517 (0.022) | 0.07775 (0.005) | 0.2926 (0.02) | 0.07667 (0.005) | 0.02847 (0.0004) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 5.98 (0.043) | 2.181 (0.086) | 2.508 (0.044) | 0.08244 (0.016) | 0.2988 (0.034) | 0.08131 (0.016) | 0.02824 (0.00094) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 5.987 (0.024) | 2.186 (0.095) | 2.507 (0.05) | 0.08157 (0.017) | 0.3079 (0.02) | 0.08061 (0.016) | 0.028 (0.00027) |
| stiffness 1e+08, 5 kicks | 1 | 5.978 | 2.171 | 2.512 | 0.0795 | 0.2818 | 0.07801 | 0.02856 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 6.003 (0.017) | 2.222 (0.044) | 2.495 (0.048) | 0.08821 (0.013) | 0.3109 (0.016) | 0.08702 (0.013) | 0.0279 (0.00083) |
| stiffness 3e+07, 10 kicks | 1 | 5.996 | 2.214 | 2.496 | 0.08093 | 0.3097 | 0.0801 | 0.02788 |

### Gamma 5, f* 0.5, depth 10

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 11.43 (0.0051) | 3.499 (0.092) | 5.281 (0.042) | 0.07763 (0.017) | 0.2393 (0.028) | 0.07332 (0.017) | 0.01551 (0.00021) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 11.4 (0.014) | 3.387 (0.074) | 5.311 (0.021) | 0.06359 (0.01) | 0.2083 (0.022) | 0.06024 (0.0087) | 0.01545 (0.00017) |
| stiffness 1e+09, 80 kicks | 1 | 11.36 | 3.448 | 5.287 | 0.06934 | 0.222 | 0.06573 | 0.01567 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 11.4 (0.053) | 3.415 (0.15) | 5.302 (0.045) | 0.06938 (0.022) | 0.2183 (0.04) | 0.06606 (0.02) | 0.01553 (5e-05) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 11.38 (0.047) | 3.368 (0.028) | 5.323 (0.019) | 0.06198 (0.007) | 0.2131 (0.0093) | 0.05903 (0.0053) | 0.0155 (0.00021) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 11.38 (0.042) | 3.399 (0.092) | 5.307 (0.022) | 0.06461 (0.013) | 0.216 (0.027) | 0.06158 (0.011) | 0.0156 (7.6e-05) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 11.4 (0.07) | 3.439 (0.12) | 5.295 (0.025) | 0.07087 (0.0089) | 0.2261 (0.033) | 0.0676 (0.009) | 0.01558 (0.0002) |
| stiffness 1e+08, 5 kicks | 1 | 11.37 | 3.312 | 5.36 | 0.05385 | 0.2016 | 0.05204 | 0.01562 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 11.41 (0.062) | 3.433 (0.15) | 5.304 (0.06) | 0.06901 (0.02) | 0.2299 (0.023) | 0.06522 (0.017) | 0.01549 (5.9e-05) |
| stiffness 3e+07, 10 kicks | 1 | 11.37 | 3.364 | 5.318 | 0.06361 | 0.2124 | 0.06075 | 0.01557 |

### Gamma 5, f* 0.5, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 17.04 (0.033) | 5.181 (0.076) | 7.884 (0.041) | 0.1202 (0.024) | 0.3116 (0.02) | 0.1113 (0.021) | 0.01035 (9.1e-05) |
| stiffness 1e+10, 20 kicks | 1, 2, 3 | 17.05 (0.056) | 5.292 (0.25) | 7.792 (0.16) | 0.1585 (0.064) | 0.3332 (0.046) | 0.1447 (0.059) | 0.01036 (6.1e-05) |
| stiffness 1e+09, 80 kicks | 1 | 16.99 | 5.183 | 7.857 | 0.1277 | 0.3012 | 0.1149 | 0.01044 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 17.03 (0.053) | 5.065 (0.12) | 7.93 (0.037) | 0.1132 (0.02) | 0.285 (0.034) | 0.1058 (0.019) | 0.0104 (9.7e-05) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 17.05 (0.025) | 5.141 (0.16) | 7.904 (0.059) | 0.1229 (0.029) | 0.3006 (0.031) | 0.1143 (0.025) | 0.01042 (0.00023) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 17 (0.016) | 5.101 (0.077) | 7.902 (0.042) | 0.125 (0.015) | 0.2908 (0.015) | 0.1146 (0.011) | 0.01049 (0.00016) |
| stiffness 1e+08, 10 kicks | 1, 2, 3 | 17.05 (0.099) | 5.212 (0.14) | 7.868 (0.081) | 0.1383 (0.02) | 0.316 (0.035) | 0.124 (0.012) | 0.01042 (0.00023) |
| stiffness 1e+08, 5 kicks | 1 | 17.01 | 5.27 | 7.839 | 0.1323 | 0.33 | 0.1185 | 0.01055 |
| stiffness 3e+07, 20 kicks | 1, 2, 3 | 17.06 (0.046) | 5.18 (0.19) | 7.905 (0.064) | 0.1221 (0.037) | 0.3155 (0.044) | 0.1123 (0.03) | 0.01045 (7.9e-05) |
| stiffness 3e+07, 10 kicks | 1 | 17.06 | 5.383 | 7.778 | 0.1763 | 0.3566 | 0.1596 | 0.01043 |

