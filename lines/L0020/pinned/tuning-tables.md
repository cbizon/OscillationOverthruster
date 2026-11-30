# Grapenuts tuning: results per setting

Updated 2026-11-30 15:08Z from evidence/E0160-E0161-judge.json, drawn by tools/tune_tables.py. Grapenuts is the separate code under evaluation; lasting contacts in it become springs applied as small kicks. Only two of its settings change here: the spring stiffness and the kicks per contact time (time steps per spring contact). All runs: 120 drive cycles on Hatteras; 2D layers 100 sphere diameters wide with depth x 100 spheres; 3D case Gamma 5, f* 0.44, 2400 spheres, width 20.

Columns: **survived** = cycles completed of 120 (slow episodes in brackets). **bulk** = the referee's rule (each quantity's 100-cycle mean, cycles 20 to 120, within 3.62 block standard deviations of a 10-block baseline) against sequel's unmodified engine; 'no baseline yet' where no run of sequel's engine or of the 1998 C code has completed the condition. **worst** = the bulk quantity furthest from the baseline, in block standard deviations, with grapenuts' and the baseline's means. **net** and **cycles** = energy error (energy change minus all booked energy flows, springs' dissipation counted) as a fraction of the booked throughput: summed over the run, and the smallest and largest single cycle; negative is a loss. **gaining contacts** = share of whole spring contacts that ended with more energy than they started with. **overlap** = largest overlap, in sphere diameters. **CPU** = CPU seconds per cycle, grapenuts then the baseline engine at the same condition on Hatteras.

**Gamma 3.5, f* 0.3, depth 10 has two states.** A run there settles either into the state of the baseline (horizontal kinetic energy about 1.71) or into a calmer one (about 1.27, with every bulk quantity 10 to 78 block standard deviations off). Which one depends on the seed, at every setting tried; sequel's unmodified engine, started from the calm state, stays in it for 300 cycles. A 'fail (calm state)' there says which state the run reached, not that the setting changes the physics. How often each code reaches each state is being measured.

## Overview

| setting | seeds | survived 120 cycles | bulk at the three conditions with a one-state baseline | two-state condition (baseline state / calm state) | CPU hours for one seed of the grid |
|---|---|---|---|---|---|
| stiffness 1e+10, 320 kicks | 1, 2, 3 | 13 of 13 | 3 of 3 pass | 1 / 2 | 21.4 (11 of 13 conditions finished) |
| stiffness 1e+09, 80 kicks | 1, 2, 3 | 15 of 15 | 3 of 3 pass | 0 / 3 | 16.2 (13 of 13 conditions finished) |
| stiffness 1e+08, 80 kicks | 1, 2, 3 | 39 of 39 | 9 of 9 pass | 1 / 2 | 14.5 (13 of 13 conditions finished) |
| stiffness 1e+08, 40 kicks | 1 | 13 of 13 | 3 of 3 pass | 0 / 1 | 7.9 (13 of 13 conditions finished) |
| stiffness 1e+08, 20 kicks | 1 | 13 of 13 | 3 of 3 pass | 0 / 1 | 5.0 (13 of 13 conditions finished) |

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
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -77.8 (1.26 vs 1.71) | -1.2e-04 | -5.1e-04 to -5.7e-06 | 0.0095 | 1.4e-03 | 4.15 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-04 | -5.7e-04 to +1.5e-04 | 0.01 | 1.9e-03 | 15.7 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | horizontal kinetic energy -1.4 (0.0907 vs 0.0915) | +2.9e-06 | -1.3e-05 to +5.6e-06 | 0.0016 | 5.3e-04 | 0.158 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +2.2 (0.0121 vs 0.0119) | -1.3e-04 | -2.0e-04 to -1.2e-05 | 0.0095 | 9.5e-04 | 2.66 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.7e-04 | -5.1e-04 to -1.3e-05 | 0.014 | 1.2e-03 | 12.8 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -4.2e-05 | -1.0e-04 to +1.6e-04 | 0.022 | 7.9e-04 | 1.16 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -2.7e-04 | -7.9e-04 to +2.0e-03 | 0.059 | 1.7e-03 | 29.1 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -3.8e-04 | -6.2e-04 to +1.6e-03 | 0.042 | 2.2e-03 | 67 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.3e-05 | -1.2e-04 to +1.5e-05 | 0.0085 | 5.4e-04 | 0.49 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -3.6e-04 | -6.2e-04 to +3.8e-04 | 0.056 | 1.0e-03 | 17.7 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -5.1e-04 | -7.6e-04 to +7.8e-04 | 0.057 | 1.6e-03 | 54.9 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -1.5e-04 | -1.9e-04 to +2.4e-05 | 0.011 | 6.9e-04 | 29.8 / – |

## Stiffness 1e+08, 20 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.3 (1.23 vs 1.19) | -3.1e-06 | -2.8e-05 to +1.3e-05 | 0.0019 | 8.7e-04 | 0.19 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** (calm state) | horizontal kinetic energy -74.9 (1.28 vs 1.71) | -3.1e-04 | -6.4e-04 to +1.7e-03 | 0.0078 | 1.4e-03 | 2.45 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -6.4e-04 | -1.5e-03 to -1.4e-05 | 0.012 | 1.7e-03 | 9.68 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | horizontal kinetic energy -2.7 (0.09 vs 0.0915) | +8.8e-06 | -4.8e-05 to +1.8e-05 | 0.0016 | 5.0e-04 | 0.143 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | centre-of-mass height -1.7 (8.97 vs 9.01) | -3.7e-04 | -5.4e-04 to -1.6e-05 | 0.0095 | 8.8e-04 | 1.55 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.8e-04 | -1.2e-03 to -5.2e-05 | 0.015 | 1.3e-03 | 7.4 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.4e-04 | -3.6e-04 to +4.0e-04 | 0.036 | 9.4e-04 | 0.924 / – |
| Gamma 5, f* 0.3, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -7.2e-04 | -1.1e-03 to +1.7e-03 | 0.063 | 1.5e-03 | 16.4 / – |
| Gamma 5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.0e-04 | -1.1e-03 to +4.6e-03 | 0.039 | 1.9e-03 | 35.1 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.0e-04 | -2.1e-04 to +6.5e-05 | 0.0073 | 6.0e-04 | 0.3 / – |
| Gamma 5, f* 0.5, depth 10 | 1 | 120/120 (0) | no baseline yet |  | -8.3e-04 | -1.3e-03 to +8.5e-04 | 0.053 | 9.0e-04 | 11.6 / – |
| Gamma 5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.2e-03 | -1.8e-03 to +1.0e-03 | 0.058 | 1.6e-03 | 45.2 / – |
| Gamma 5, f* 0.44, 3D | 1 | 120/120 (0) | no baseline yet |  | -3.1e-04 | -3.8e-04 to -2.7e-05 | 0.011 | 6.6e-04 | 19.4 / – |

