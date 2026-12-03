# Walls against periodic sides: how far each test layer gets

Data: the comparison of walls and periodic sides run on Dec 3, 2026 (experiment E0248,
`evidence/E0248-results.json`), with the periodic code as first built. A rerun of the periodic
runs with one round-off scale for pairs meeting across the place where the sides join is in
progress (E0249).

Test layers: the three 2D layers line L0023 traced (100 balls, box 20 ball diameters wide,
Gamma 2, depth 5; f* 0.3 seeds 1 and 2, f* 0.4 seed 1), started from the same initial state.
"Method on" is the rolling-contact method with rest speed 0.01; "method off" is the plain
engine. Each run is capped at 1200 s of CPU. "Cycles" is simulated time in drive cycles
(7.4536 time units for f* 0.3, 5.5902 for f* 0.4). An "overlap stop" is the round-off overlap
check stopping the run (two balls, or a ball and the plate, overlapping by more than round-off).

| layer | method | walls: cycles reached, how it ended | periodic sides: cycles reached, how it ended |
|---|---|---|---|
| f* 0.3 seed 1 | on  | 0.801, same-instant loop next to the right wall (to the CPU cap) | 0.871, overlap stop (two balls) |
| f* 0.3 seed 2 | on  | 0.921, overlap stop (two balls, mid-box) | 0.962, overlap stop (two balls) |
| f* 0.4 seed 1 | on  | 0.993, overlap stop (two balls, 3 diameters from the left wall) | 1.002, overlap stop (ball and plate, just after the first cycle) |
| f* 0.3 seed 1 | off | 18.97, overlap stop (two balls) | 1.002, overlap stop (ball and plate, just after the first cycle) |
| f* 0.3 seed 2 | off | 4.98, CPU cap | 3.99, CPU cap |
| f* 0.4 seed 1 | off | 50.98, overlap stop (two balls) | 5.02, overlap stop caused by a defect of the periodic code (fixed in the rerun) |

Reading: with the method on, periodic sides get each layer a few hundredths of a cycle further,
and no layer gets past its first cycle either way. With the method off, periodic sides do worse.
