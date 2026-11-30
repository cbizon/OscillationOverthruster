# Grapenuts tuning: results per setting

Updated 2026-11-30 04:52Z from evidence/E0160-E0161-judge.json, drawn by tools/tune_tables.py. Grapenuts is the separate code under evaluation; lasting contacts in it become springs applied as small kicks. Only two of its settings change here: the spring stiffness and the kicks per contact time (time steps per spring contact). All runs: 120 drive cycles on Hatteras; 2D layers 100 sphere diameters wide with depth x 100 spheres; 3D case Gamma 5, f* 0.44, 2400 spheres, width 20.

Columns: **survived** = cycles completed of 120 (slow episodes in brackets). **bulk** = the referee's rule (each quantity's 100-cycle mean, cycles 20 to 120, within 3.62 block standard deviations of a 10-block baseline) against sequel's unmodified engine; 'no baseline yet' where no run of sequel's engine or of the 1998 C code has completed the condition. **worst** = the bulk quantity furthest from the baseline, in block standard deviations, with grapenuts' and the baseline's means. **net** and **cycles** = energy error (energy change minus all booked energy flows, springs' dissipation counted) as a fraction of the booked throughput: summed over the run, and the smallest and largest single cycle; negative is a loss. **gaining contacts** = share of whole spring contacts that ended with more energy than they started with. **overlap** = largest overlap, in sphere diameters. **CPU** = CPU seconds per cycle, grapenuts then the baseline engine at the same condition on Hatteras.

## Stiffness 1e+10, 320 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | plate-contact fraction -1.0 (0.0142 vs 0.0143) | -6.9e-09 | -2.6e-07 to +4.7e-08 | 0.00072 | 6.7e-05 | 0.234 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** | horizontal kinetic energy -77.6 (1.26 vs 1.71) | -1.2e-06 | -5.2e-06 to -4.4e-08 | 0.0033 | 1.1e-04 | 13.4 / 2.29 |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature +2.5 (0.377 vs 0.372) | +6.3e-09 | -6.5e-08 to +3.4e-08 | 0.00083 | 4.8e-05 | 0.152 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +0.9 (0.012 vs 0.0119) | -6.4e-07 | -1.3e-06 to +1.1e-08 | 0.0031 | 7.7e-05 | 6.35 / 0.318 |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.0e-07 | -3.3e-06 to +3.2e-07 | 0.074 | 6.8e-05 | 20.1 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.6e-07 | -3.4e-06 to +5.8e-08 | 0.05 | 5.2e-05 | 4.86 / – |

## Stiffness 1e+09, 80 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | horizontal temperature -0.8 (0.395 vs 0.41) | +4.5e-07 | -8.4e-07 to +1.5e-06 | 0.0011 | 2.5e-04 | 0.21 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | **fail** | horizontal kinetic energy -78.5 (1.26 vs 1.71) | -1.9e-05 | -6.0e-05 to -9.5e-06 | 0.0051 | 3.9e-04 | 5.93 / 2.29 |
| Gamma 3.5, f* 0.3, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -4.3e-05 | -2.3e-04 to -2.5e-06 | 0.0098 | 5.2e-04 | 27.4 / – |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | vertical temperature -2.2 (0.368 vs 0.372) | +4.3e-07 | -6.8e-07 to +9.0e-07 | 0.00048 | 1.6e-04 | 0.148 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | horizontal kinetic energy +1.2 (0.157 vs 0.148) | -1.7e-05 | -2.9e-05 to -2.8e-07 | 0.0059 | 2.5e-04 | 3.43 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -8.3e-05 | -1.5e-04 to -2.0e-06 | 0.012 | 3.9e-04 | 22.4 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -3.1e-06 | -2.4e-05 to +4.2e-06 | 0.047 | 2.8e-04 | 3.03 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -7.8e-07 | -3.8e-05 to +2.4e-06 | 0.014 | 1.6e-04 | 0.573 / – |

## Stiffness 1e+08, 80 kicks per contact time

| condition | seed | survived | bulk | worst | net | cycles | gaining contacts | overlap | CPU s/cycle (grapenuts / baseline) |
|---|---|---|---|---|---|---|---|---|---|
| Gamma 3.5, f* 0.3, depth 5 | 1 | 120/120 (0) | pass | vertical kinetic energy -1.6 (2.78 vs 2.81) | -6.6e-07 | -3.9e-06 to +1.6e-06 | 0.002 | 8.2e-04 | 0.295 / 0.0586 |
| Gamma 3.5, f* 0.3, depth 10 | 1 | 120/120 (0) | pass | centre-of-mass height +1.1 (15.5 vs 15.4) | -6.8e-05 | -9.7e-05 to +3.3e-05 | 0.0078 | 1.4e-03 | 8.39 / 2.29 |
| Gamma 3.5, f* 0.5, depth 5 | 1 | 120/120 (0) | pass | centre-of-mass height -2.6 (4.51 vs 4.52) | +7.4e-07 | -5.3e-06 to +2.7e-06 | 0.0012 | 4.8e-04 | 0.178 / 0.0454 |
| Gamma 3.5, f* 0.5, depth 10 | 1 | 120/120 (0) | pass | plate-contact fraction +3.0 (0.0122 vs 0.0119) | -5.2e-05 | -7.9e-05 to -2.5e-06 | 0.0088 | 7.9e-04 | 4.89 / 0.318 |
| Gamma 3.5, f* 0.5, depth 15 | 1 | 120/120 (0) | no baseline yet |  | -1.6e-04 | -2.2e-04 to -6.9e-06 | 0.014 | 1.2e-03 | 22.8 / – |
| Gamma 5, f* 0.3, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -2.1e-05 | -1.5e-04 to +2.8e-05 | 0.07 | 8.4e-04 | 5.34 / – |
| Gamma 5, f* 0.5, depth 5 | 1 | 120/120 (0) | no baseline yet |  | -1.3e-05 | -6.2e-05 to +4.4e-06 | 0.012 | 5.4e-04 | 0.83 / – |

