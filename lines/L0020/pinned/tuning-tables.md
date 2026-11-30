# Grapenuts tuning: results per setting

Updated 2026-11-30 17:58Z from evidence/E0168-E0174-E0183-judge.json, drawn by tools/tune_tables.py. Grapenuts is the separate code under evaluation; lasting contacts in it become springs applied as small kicks. Only two of its settings change here: the spring stiffness and the kicks per contact time (time steps per spring contact). All runs: 120 drive cycles on Hatteras; 2D layers 100 sphere diameters wide with depth x 100 spheres; 3D case Gamma 5, f* 0.44, 2400 spheres, width 20.

Columns: **survived** = cycles completed of 120 (slow episodes in brackets). **bulk** = the referee's rule (each quantity's 100-cycle mean, cycles 20 to 120, within 3.62 block standard deviations of a 10-block baseline) against sequel's unmodified engine; 'no baseline yet' where no run of sequel's engine or of the 1998 C code has completed the condition. **worst** = the bulk quantity furthest from the baseline, in block standard deviations, with grapenuts' and the baseline's means. **net** and **cycles** = energy error (energy change minus all booked energy flows, springs' dissipation counted) as a fraction of the booked throughput: summed over the run, and the smallest and largest single cycle; negative is a loss. **gaining contacts** = share of whole spring contacts that ended with more energy than they started with. **overlap** = largest overlap, in sphere diameters. **CPU** = CPU seconds per cycle, grapenuts then the baseline engine at the same condition on Hatteras.

**Gamma 3.5, f* 0.3, depth 10 has two states.** A run there settles either into the state of the baseline (horizontal kinetic energy about 1.71) or into a calmer one (about 1.27, with every bulk quantity 10 to 78 block standard deviations off). Which one depends on the seed, at every setting tried. A 'fail (calm state)' there says which state the run reached. From ten fresh starts of each code (seeds 4 to 13, evidence/E0175-states.json): grapenuts at stiffness 1e8 with 20 kicks reached the calm state in 6 and the baseline state in 4; sequel's unmodified engine reached the calm state in 2 and the baseline state in 2, and its other 6 starts never finished their first cycle. With the earlier fresh starts, grapenuts is calm in 13 of 19 and the engine in 2 of 6 (Fisher's exact test, two-sided, p = 0.18: no detectable difference, with few engine runs). In the calm state the two codes are close but not identical: taken one run at a time, each bulk mean of the engine's two calm runs lies within 2.8 grapenuts seed-to-seed standard deviations of grapenuts' calm runs (largest: vertical temperature, -2.84), and both engine runs sit slightly low in thickness, vertical kinetic energy and vertical temperature, by at most 2.1 percent (evidence/E0175-calm-state-per-run.json).

**Single runs scatter more than the rule's limit allows for.** At Gamma 3.5, f* 0.5, depth 5, the vertical-temperature offset of the 15 runs judged (all settings) has a spread of 2.41 block standard deviations between runs, with no order by kicks; 2 of them fail on it. A test with fresh seeds of sequel's own engine beside grapenuts at 5, 20 and 80 kicks (E0184) measures how often a run fails there by chance.

## Overview

| setting | seeds | survived 120 cycles | bulk at the three conditions with a one-state baseline | two-state condition (baseline state / calm state) | CPU hours for one seed of the grid |
|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 13 of 13 | 3 of 3 pass | 1 / 2 | 21.4 (11 of 13 conditions finished) |
| stiffness 1e+09, 80 kicks | 1, 2, 3 | 15 of 15 | 3 of 3 pass | 0 / 3 | 16.2 (13 of 13 conditions finished) |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 39 of 39 | 9 of 9 pass | 1 / 2 | 14.5 (13 of 13 conditions finished) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 28 of 28 | 8 of 9 pass | 0 / 3 | 7.9 (13 of 13 conditions finished) |
| stiffness 1e+08, 20 kicks | 1, 2, 3, 4, 5, 6 | 42 of 42 | 9 of 9 pass | 1 / 2 | 5.0 (13 of 13 conditions finished) |
| stiffness 1e+08, 10 kicks | 1, 2 | 18 of 18 | 6 of 6 pass | 0 / 2 | 2.7 (13 of 13 conditions finished) |
| stiffness 1e+08, 5 kicks | 1 | 13 of 13 | 2 of 3 pass | 0 / 1 | 1.4 (13 of 13 conditions finished) |
| stiffness 3e+07, 20 kicks | 1 | 13 of 13 | 3 of 3 pass | 1 / 0 | 3.7 (13 of 13 conditions finished) |

## Stiffness 1e+10, 320 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | plate-contact fraction -1.0 (0.0142 vs 0.0143) | -6.9e-09 | -2.6e-07 to +4.7e-08 | 0.00072 | 6.7e-05 | 0.234 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -77.6 (1.26 vs 1.71) | -1.2e-06 | -5.2e-06 to -4.4e-08 | 0.0033 | 1.1e-04 | 13.4 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | pass | horizontal kinetic energy -3.3 (1.69 vs 1.71) | -2.3e-06 | -7.2e-06 to +9.3e-08 | 0.0047 | 1.4e-04 | 17.4 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -75.0 (1.28 vs 1.71) | -1.2e-06 | -4.5e-06 to -3.8e-07 | 0.0039 | 1.1e-04 | 13.5 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.4e-06 | -1.2e-05 to +9.9e-06 | 0.0046 | 1.3e-04 | 66.1 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.5 (0.377 vs 0.372) | +6.3e-09 | -6.5e-08 to +3.4e-08 | 0.00083 | 4.8e-05 | 0.152 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +0.9 (0.012 vs 0.0119) | -6.4e-07 | -1.3e-06 to +1.1e-08 | 0.0031 | 7.7e-05 | 6.35 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -7.3e-06 | -1.4e-05 to -3.2e-07 | 0.0078 | 1.2e-04 | 60.3 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.0e-07 | -3.3e-06 to +3.2e-07 | 0.074 | 6.8e-05 | 20.1 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -4.8e-06 | -4.2e-05 to +1.3e-04 | 0.063 | 1.4e-04 | 279 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.6e-07 | -3.4e-06 to +5.8e-08 | 0.05 | 5.2e-05 | 4.86 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -5.2e-06 | -1.5e-05 to +1.0e-07 | 0.057 | 7.8e-05 | 144 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -1.0e-06 | -1.6e-06 to +1.7e-07 | 0.0036 | 5.0e-05 | 48.5 / – |

## Stiffness 1e+09, 80 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | horizontal temperature -0.8 (0.395 vs 0.41) | +4.5e-07 | -8.4e-07 to +1.5e-06 | 0.0011 | 2.5e-04 | 0.21 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -78.5 (1.26 vs 1.71) | -1.9e-05 | -6.0e-05 to -9.5e-06 | 0.0051 | 3.9e-04 | 5.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -74.2 (1.28 vs 1.71) | -1.9e-05 | -7.3e-05 to -8.9e-07 | 0.0057 | 3.8e-04 | 5.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -76.8 (1.27 vs 1.71) | -1.9e-05 | -6.8e-05 to -1.0e-06 | 0.0071 | 4.1e-04 | 6.04 / 2.29 |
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
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -74.5 (1.28 vs 1.71) | -5.1e-05 | -1.5e-04 to +2.2e-05 | 0.0081 | 1.3e-03 | 7.84 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -76.2 (1.27 vs 1.71) | -4.9e-05 | -1.5e-04 to +1.5e-05 | 0.0084 | 1.3e-03 | 7.48 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -9.2e-05 | -3.2e-04 to +1.6e-07 | 0.013 | 1.7e-03 | 30.8 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.1e-04 | -2.9e-04 to -3.9e-06 | 0.011 | 1.9e-03 | 30.8 / – |
| Gamma 3.5, f* 0.3, depth 15 | 3 | 120/120 (0) | no baseline yet |  | -9.3e-05 | -2.6e-04 to +7.0e-06 | 0.012 | 1.6e-03 | 30.2 / – |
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
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -77.8 (1.26 vs 1.71) | -1.2e-04 | -5.1e-04 to -5.7e-06 | 0.0095 | 1.4e-03 | 4.15 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -77.5 (1.26 vs 1.71) | -1.2e-04 | -2.6e-04 to -1.7e-05 | 0.0076 | 1.3e-03 | 5.28 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -76.5 (1.27 vs 1.71) | -1.2e-04 | -2.6e-04 to +6.1e-04 | 0.0069 | 1.2e-03 | 4.13 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -5.7e-04 to +1.5e-04 | 0.01 | 1.9e-03 | 15.7 / – |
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
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.8e-04 | -6.2e-04 to +1.6e-03 | 0.042 | 2.2e-03 | 67 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.3e-05 | -1.2e-04 to +1.5e-05 | 0.0085 | 5.4e-04 | 0.49 / – |
| Gamma 5, f* 0.5, depth 5 | 2 | 120/120 (0) | no baseline yet |  | -3.0e-05 | -8.8e-05 to +3.2e-05 | 0.013 | 6.3e-04 | 0.451 / – |
| Gamma 5, f* 0.5, depth 5 | 3 | 120/120 (0) | no baseline yet |  | -2.8e-05 | -5.6e-05 to +2.0e-05 | 0.0064 | 4.9e-04 | 0.605 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -6.2e-04 to +3.8e-04 | 0.056 | 1.0e-03 | 17.7 / – |
| Gamma 5, f* 0.5, depth 10 | 2 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -6.9e-04 to +1.8e-04 | 0.056 | 1.0e-03 | 16.9 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -5.1e-04 | -7.6e-04 to +7.8e-04 | 0.057 | 1.6e-03 | 54.9 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -1.5e-04 | -1.9e-04 to +2.4e-05 | 0.011 | 6.9e-04 | 29.8 / – |

## Stiffness 1e+08, 20 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.3 (1.23 vs 1.19) | -3.1e-06 | -2.8e-05 to +1.3e-05 | 0.0019 | 8.7e-04 | 0.19 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 2 | 120/120 (0) | pass | plate-contact fraction +1.8 (0.0146 vs 0.0143) | +5.0e-08 | -1.9e-05 to +1.8e-05 | 0.0019 | 8.7e-04 | 0.249 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 5 | 3 | 120/120 (0) | pass | layer thickness -0.8 (3.68 vs 3.72) | -2.0e-06 | -3.1e-05 to +1.3e-05 | 0.002 | 8.6e-04 | 0.238 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -74.9 (1.28 vs 1.71) | -3.1e-04 | -6.4e-04 to +1.7e-03 | 0.0078 | 1.4e-03 | 2.45 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | pass | vertical kinetic energy +1.2 (5.97 vs 5.95) | -3.8e-04 | -5.5e-04 to -1.1e-05 | 0.0081 | 1.6e-03 | 3.27 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 3 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -78.5 (1.26 vs 1.71) | -3.1e-04 | -9.8e-04 to -2.2e-05 | 0.0077 | 1.4e-03 | 2.98 / 2.29 |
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
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -76.6 (1.27 vs 1.71) | -9.1e-04 | -2.1e-03 to -5.4e-05 | 0.01 | 1.2e-03 | 1.51 / 2.29 |
| Gamma 3.5, f* 0.3, depth 10 | 2 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -77.3 (1.26 vs 1.71) | -9.5e-04 | -2.5e-03 to -1.7e-05 | 0.0085 | 1.4e-03 | 1.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.8e-03 | -3.2e-03 to +9.2e-04 | 0.012 | 1.8e-03 | 7.68 / – |
| Gamma 3.5, f* 0.3, depth 15 | 2 | 120/120 (0) | no baseline yet |  | -1.7e-03 | -3.8e-03 to -8.1e-05 | 0.013 | 2.1e-03 | 7.67 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature -2.4 (0.368 vs 0.372) | +5.5e-05 | -1.4e-04 to +1.1e-04 | 0.0015 | 5.1e-04 | 0.137 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 5 | 2 | 120/120 (0) | pass | centre-of-mass height -1.7 (4.51 vs 4.52) | +5.3e-05 | -1.5e-04 to +8.5e-05 | 0.0017 | 5.2e-04 | 0.177 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +0.9 (0.012 vs 0.0119) | -1.1e-03 | -1.7e-03 to -1.2e-04 | 0.01 | 7.7e-04 | 1.04 / 0.318 |
| Gamma 3.5, f* 0.5, depth 10 | 2 | 120/120 (0) | pass | plate-contact fraction +2.6 (0.0122 vs 0.0119) | -1.1e-03 | -1.6e-03 to -1.1e-04 | 0.011 | 8.6e-04 | 1.3 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.3e-03 | -3.1e-03 to -8.0e-05 | 0.016 | 1.3e-03 | 4.18 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -4.6e-04 | -1.1e-03 to +2.5e-04 | 0.04 | 8.4e-04 | 0.706 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.8e-03 | -3.0e-03 to +2.4e-03 | 0.053 | 1.4e-03 | 9.76 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-03 | -3.1e-03 to +2.2e-02 | 0.048 | 2.2e-03 | 22.2 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.4e-04 | -6.4e-04 to +2.0e-04 | 0.0073 | 5.5e-04 | 0.233 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-03 | -3.4e-03 to +1.8e-03 | 0.052 | 1.3e-03 | 4.77 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.9e-03 | -4.0e-03 to +2.9e-03 | 0.064 | 1.7e-03 | 16.3 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -7.8e-04 | -1.1e-03 to +1.1e-03 | 0.012 | 6.3e-04 | 11.6 / – |

## Stiffness 1e+08, 5 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.3 (1.23 vs 1.19) | +3.6e-04 | +6.5e-05 to +6.1e-04 | 0.0028 | 9.7e-04 | 0.214 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -76.3 (1.27 vs 1.71) | -3.2e-03 | -7.0e-03 to -2.1e-04 | 0.014 | 1.2e-03 | 1.1 / 2.29 |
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
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | pass | centre-of-mass height +2.5 (15.5 vs 15.4) | -5.4e-04 | -1.2e-03 to -1.3e-05 | 0.0097 | 2.7e-03 | 2.56 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -7.9e-04 | -2.4e-03 to +1.3e-05 | 0.013 | 3.3e-03 | 9.64 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | plate-contact fraction -3.0 (0.0224 vs 0.0227) | -1.4e-06 | -1.3e-04 to +1.4e-05 | 0.0022 | 9.3e-04 | 0.149 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | vertical temperature +2.1 (0.555 vs 0.524) | -5.4e-04 | -7.6e-04 to -2.6e-05 | 0.011 | 1.8e-03 | 1.64 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.7e-03 to -6.2e-05 | 0.016 | 2.5e-03 | 6.16 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -2.4e-04 | -5.9e-04 to +2.9e-04 | 0.038 | 1.7e-03 | 0.879 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -8.7e-04 | -1.3e-03 to +1.6e-03 | 0.055 | 2.6e-03 | 11.8 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.0e-03 | -1.5e-03 to +3.8e-03 | 0.042 | 3.5e-03 | 27.2 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -4.0e-04 to +5.8e-05 | 0.0098 | 1.1e-03 | 0.349 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -1.1e-03 | -1.9e-03 to +1.2e-03 | 0.051 | 1.9e-03 | 7.23 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.5e-03 | -2.0e-03 to +2.6e-03 | 0.058 | 2.5e-03 | 27.1 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -4.6e-04 | -5.9e-04 to +1.3e-04 | 0.013 | 1.3e-03 | 15.4 / – |

## Conditions with no baseline: bulk means by setting

Neither sequel's unmodified engine nor the 1998 C code completes these conditions, so the bulk rule cannot be applied. Each row gives the 100-cycle means (cycles 20 to 120) of one setting: the mean over its seeds, and in brackets the spread (largest minus smallest) where more than one seed has finished. If the physics does not depend on the knobs, the rows agree within the seed spread. Units: heights in sphere diameters, energies and temperatures per sphere in the program's units.

### Gamma 3.5, f* 0.3, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 22.19 | 14.98 | 9.816 | 1.943 | 6.031 | 1.819 | 0.01463 |
| stiffness 1e+09, 80 kicks | 1 | 22.13 | 14.77 | 9.765 | 1.963 | 5.969 | 1.84 | 0.01459 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 22.26 (0.067) | 14.61 (1.2) | 9.743 (0.27) | 2.088 (0.47) | 5.896 (0.39) | 1.981 (0.52) | 0.01433 (0.00079) |
| stiffness 1e+08, 40 kicks | 1 | 22.24 | 15.01 | 9.837 | 1.931 | 6.051 | 1.807 | 0.01461 |
| stiffness 1e+08, 20 kicks | 1, 2, 3, 4, 5, 6 | 22.4 (0.32) | 13.56 (1.6) | 9.527 (0.38) | 2.78 (1) | 5.539 (0.61) | 2.748 (1.1) | 0.01337 (0.0017) |
| stiffness 1e+08, 10 kicks | 1, 2 | 22.41 (0.0052) | 13.28 (0.12) | 9.472 (0.06) | 2.958 (0.0057) | 5.456 (0.07) | 2.943 (0.0081) | 0.01314 (4.4e-05) |
| stiffness 1e+08, 5 kicks | 1 | 22.45 | 13.32 | 9.485 | 2.937 | 5.485 | 2.919 | 0.01314 |
| stiffness 3e+07, 20 kicks | 1 | 22.41 | 13.71 | 9.524 | 2.669 | 5.54 | 2.615 | 0.01335 |

### Gamma 3.5, f* 0.5, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 13.8 | 6.003 | 3.069 | 0.4903 | 1.012 | 0.486 | 0.007514 |
| stiffness 1e+09, 80 kicks | 1 | 13.81 | 5.997 | 3.063 | 0.4887 | 1.014 | 0.4842 | 0.007551 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 13.7 (0.16) | 6.119 (0.15) | 3.104 (0.051) | 0.4087 (0.13) | 1.075 (0.083) | 0.4011 (0.13) | 0.007909 (0.00043) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 13.78 (0.076) | 6.023 (0.071) | 3.072 (0.029) | 0.4774 (0.054) | 1.028 (0.04) | 0.4732 (0.057) | 0.007662 (0.00018) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 13.77 (0.13) | 6.016 (0.096) | 3.067 (0.033) | 0.4613 (0.084) | 1.022 (0.076) | 0.457 (0.087) | 0.007704 (0.00041) |
| stiffness 1e+08, 10 kicks | 1 | 13.77 | 6.009 | 3.063 | 0.4623 | 1.02 | 0.4578 | 0.007691 |
| stiffness 1e+08, 5 kicks | 1 | 13.8 | 6.001 | 3.064 | 0.4967 | 1.015 | 0.4934 | 0.007641 |
| stiffness 3e+07, 20 kicks | 1 | 13.78 | 6.038 | 3.084 | 0.4985 | 1.041 | 0.4956 | 0.007775 |

### Gamma 5, f* 0.3, depth 5

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 11.9 | 2.593 | 7.435 | 0.08631 | 0.3921 | 0.08445 | 0.02673 |
| stiffness 1e+09, 80 kicks | 1 | 11.97 | 2.852 | 7.369 | 0.1142 | 0.4853 | 0.1116 | 0.02585 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 11.99 (0.24) | 3.112 (1.3) | 7.309 (0.26) | 0.1269 (0.088) | 0.6715 (0.69) | 0.1242 (0.086) | 0.02556 (0.0032) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 12.01 (0.2) | 4.241 (3.9) | 7.07 (0.82) | 0.1912 (0.21) | 1.8 (3.8) | 0.186 (0.21) | 0.0236 (0.0063) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 11.98 (0.086) | 4.317 (4.8) | 7.132 (0.82) | 0.1798 (0.23) | 2.133 (5.1) | 0.1748 (0.22) | 0.02453 (0.0062) |
| stiffness 1e+08, 10 kicks | 1 | 12.01 | 3.052 | 7.346 | 0.1243 | 0.5519 | 0.1213 | 0.02585 |
| stiffness 1e+08, 5 kicks | 1 | 11.95 | 2.916 | 7.341 | 0.1103 | 0.5343 | 0.1087 | 0.0261 |
| stiffness 3e+07, 20 kicks | 1 | 12.01 | 3.069 | 7.324 | 0.129 | 0.5535 | 0.1275 | 0.02563 |

### Gamma 5, f* 0.3, depth 10

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 23.43 | 4.975 | 14.79 | 0.1755 | 0.6138 | 0.1604 | 0.01419 |
| stiffness 1e+09, 80 kicks | 1 | 23.42 | 4.595 | 14.87 | 0.1497 | 0.5244 | 0.1378 | 0.01416 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 23.5 (0.12) | 5.031 (0.62) | 14.82 (0.18) | 0.1843 (0.075) | 0.6316 (0.18) | 0.1692 (0.067) | 0.01431 (0.00049) |
| stiffness 1e+08, 40 kicks | 1 | 23.45 | 5.104 | 14.72 | 0.2416 | 0.6168 | 0.2265 | 0.01426 |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 23.43 (0.017) | 4.735 (0.54) | 14.88 (0.18) | 0.1582 (0.068) | 0.5465 (0.16) | 0.1467 (0.061) | 0.01431 (9.2e-05) |
| stiffness 1e+08, 10 kicks | 1 | 23.51 | 5.658 | 14.45 | 0.3691 | 0.8325 | 0.3371 | 0.01408 |
| stiffness 1e+08, 5 kicks | 1 | 23.4 | 4.872 | 14.81 | 0.178 | 0.5825 | 0.1661 | 0.01428 |
| stiffness 3e+07, 20 kicks | 1 | 23.48 | 5.007 | 14.81 | 0.193 | 0.6342 | 0.175 | 0.01444 |

### Gamma 5, f* 0.3, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+09, 80 kicks | 1 | 35.12 | 11.44 | 18.79 | 2.269 | 2.597 | 1.057 | 0.008248 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 35.22 (0.29) | 9.795 (3.5) | 20.14 (2.9) | 1.617 (1.9) | 1.829 (1.5) | 0.7472 (0.68) | 0.008754 (0.0012) |
| stiffness 1e+08, 40 kicks | 1 | 35.17 | 9.16 | 20.45 | 1.408 | 1.612 | 0.6458 | 0.008829 |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 35.21 (0.59) | 10.23 (5.3) | 19.86 (5.1) | 1.663 (3.3) | 1.966 (2.3) | 0.831 (1.1) | 0.008658 (0.0023) |
| stiffness 1e+08, 10 kicks | 1 | 35.17 | 8.563 | 21.77 | 0.4973 | 1.202 | 0.3778 | 0.009322 |
| stiffness 1e+08, 5 kicks | 1 | 35.13 | 13.35 | 16.08 | 3.914 | 3.856 | 1.541 | 0.007213 |
| stiffness 3e+07, 20 kicks | 1 | 35.46 | 9.202 | 20.52 | 1.443 | 1.624 | 0.6167 | 0.008668 |

### Gamma 5, f* 0.44, 3D, 2400 spheres

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 7.729 | 2.826 | 3.149 | 0.3007 | 0.2776 | 0.1512 | 0.0205 |
| stiffness 1e+09, 80 kicks | 1 | 7.723 | 2.831 | 3.133 | 0.3058 | 0.2812 | 0.1534 | 0.02023 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 7.717 (0.0057) | 2.858 (0.031) | 3.089 (0.064) | 0.3378 (0.039) | 0.2814 (0.0069) | 0.1593 (0.0049) | 0.02034 (0.00047) |
| stiffness 1e+08, 40 kicks | 1 | 7.729 | 2.863 | 3.085 | 0.3413 | 0.285 | 0.1595 | 0.02014 |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 7.707 (0.013) | 2.833 (0.11) | 3.125 (0.19) | 0.3051 (0.1) | 0.283 (0.019) | 0.1607 (0.028) | 0.02042 (0.00093) |
| stiffness 1e+08, 10 kicks | 1 | 7.719 | 2.861 | 3.087 | 0.3436 | 0.2752 | 0.1564 | 0.02049 |
| stiffness 1e+08, 5 kicks | 1 | 7.662 | 2.738 | 3.237 | 0.1999 | 0.2822 | 0.1713 | 0.02083 |
| stiffness 3e+07, 20 kicks | 1 | 7.706 | 2.89 | 3.039 | 0.3426 | 0.3066 | 0.1807 | 0.01995 |

### Gamma 5, f* 0.5, depth 5

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 5.913 | 2 | 2.586 | 0.06234 | 0.2583 | 0.06122 | 0.02887 |
| stiffness 1e+09, 80 kicks | 1 | 5.968 | 2.134 | 2.519 | 0.08091 | 0.2852 | 0.08 | 0.02811 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 5.969 (0.027) | 2.16 (0.019) | 2.518 (0.022) | 0.078 (0.0063) | 0.2923 (0.013) | 0.0769 (0.0064) | 0.02848 (0.00064) |
| stiffness 1e+08, 40 kicks | 1, 2, 3 | 5.975 (0.023) | 2.174 (0.036) | 2.517 (0.022) | 0.07775 (0.005) | 0.2926 (0.02) | 0.07667 (0.005) | 0.02847 (0.0004) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 5.98 (0.043) | 2.181 (0.086) | 2.508 (0.044) | 0.08244 (0.016) | 0.2988 (0.034) | 0.08131 (0.016) | 0.02824 (0.00094) |
| stiffness 1e+08, 10 kicks | 1 | 5.994 | 2.209 | 2.5 | 0.08282 | 0.2985 | 0.08203 | 0.02818 |
| stiffness 1e+08, 5 kicks | 1 | 5.978 | 2.171 | 2.512 | 0.0795 | 0.2818 | 0.07801 | 0.02856 |
| stiffness 3e+07, 20 kicks | 1 | 6.003 | 2.2 | 2.525 | 0.08157 | 0.3034 | 0.08034 | 0.02839 |

### Gamma 5, f* 0.5, depth 10

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1 | 11.42 | 3.496 | 5.286 | 0.07569 | 0.2409 | 0.07119 | 0.01553 |
| stiffness 1e+09, 80 kicks | 1 | 11.36 | 3.448 | 5.287 | 0.06934 | 0.222 | 0.06573 | 0.01567 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 11.4 (0.053) | 3.415 (0.15) | 5.302 (0.045) | 0.06938 (0.022) | 0.2183 (0.04) | 0.06606 (0.02) | 0.01553 (5e-05) |
| stiffness 1e+08, 40 kicks | 1, 2 | 11.37 (0.029) | 3.375 (0.014) | 5.316 (0.0019) | 0.06363 (0.0041) | 0.2156 (0.0036) | 0.06026 (0.0032) | 0.01555 (0.0001) |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 11.38 (0.042) | 3.399 (0.092) | 5.307 (0.022) | 0.06461 (0.013) | 0.216 (0.027) | 0.06158 (0.011) | 0.0156 (7.6e-05) |
| stiffness 1e+08, 10 kicks | 1 | 11.44 | 3.504 | 5.286 | 0.07523 | 0.2427 | 0.07187 | 0.01554 |
| stiffness 1e+08, 5 kicks | 1 | 11.37 | 3.312 | 5.36 | 0.05385 | 0.2016 | 0.05204 | 0.01562 |
| stiffness 3e+07, 20 kicks | 1 | 11.42 | 3.5 | 5.268 | 0.07968 | 0.2384 | 0.07418 | 0.01549 |

### Gamma 5, f* 0.5, depth 15

| setting | seeds | centre-of-mass height | layer thickness | vertical kinetic energy | horizontal kinetic energy | vertical temperature | horizontal temperature | plate-contact fraction |
|---|---|---|---|---|---|---|---|---|
| stiffness 1e+09, 80 kicks | 1 | 16.99 | 5.183 | 7.857 | 0.1277 | 0.3012 | 0.1149 | 0.01044 |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 17.03 (0.053) | 5.065 (0.12) | 7.93 (0.037) | 0.1132 (0.02) | 0.285 (0.034) | 0.1058 (0.019) | 0.0104 (9.7e-05) |
| stiffness 1e+08, 40 kicks | 1 | 17.06 | 5.186 | 7.894 | 0.1203 | 0.3143 | 0.1123 | 0.0104 |
| stiffness 1e+08, 20 kicks | 1, 2, 3 | 17 (0.016) | 5.101 (0.077) | 7.902 (0.042) | 0.125 (0.015) | 0.2908 (0.015) | 0.1146 (0.011) | 0.01049 (0.00016) |
| stiffness 1e+08, 10 kicks | 1 | 17.05 | 5.153 | 7.899 | 0.1277 | 0.2994 | 0.1173 | 0.01036 |
| stiffness 1e+08, 5 kicks | 1 | 17.01 | 5.27 | 7.839 | 0.1323 | 0.33 | 0.1185 | 0.01055 |
| stiffness 3e+07, 20 kicks | 1 | 17.08 | 5.146 | 7.932 | 0.1079 | 0.3042 | 0.1009 | 0.01041 |

