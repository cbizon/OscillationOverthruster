# Walls against periodic sides: how far each test layer gets

Data: runs of Dec 3, 2026. Walls: experiment E0248 (`evidence/E0248-results.json`). Periodic
sides: experiment E0249 (`evidence/E0249-results.json`), with the periodic code in its current
form (one round-off scale for all pairs). The walled code is the same in both, event for event.

Test layers: the three 2D layers line L0023 traced (100 balls, box 20 ball diameters wide,
Gamma 2, depth 5; f* 0.3 seeds 1 and 2, f* 0.4 seed 1), started from the same initial state.
"Method on" is the rolling-contact method with rest speed 0.01; "method off" is the plain
engine. Each run is capped at 1200 s of CPU. "Cycles" is simulated time in drive cycles
(7.4536 time units for f* 0.3, 5.5902 for f* 0.4). An "overlap stop" is the round-off overlap
check stopping the run (two balls, or a ball and the plate, overlapping by more than round-off).
A "stall" is a run that spends the rest of its CPU cap without finishing a cycle (simulated
time barely advancing). x is the position across the box, from 0 to 20.

| layer | method | walls: cycles reached, how it ended | periodic sides: cycles reached, how it ended |
|---|---|---|---|
| f* 0.3 seed 1 | on  | 0.801, same-instant loop next to the right wall | 0.879, overlap stop (two balls at x 13.7 and 14.4) |
| f* 0.3 seed 2 | on  | 0.921, overlap stop (two balls at x 9.8 and 10.3, mid-box) | 0.961, overlap stop (two balls at x 19.6 and 20.0) |
| f* 0.4 seed 1 | on  | 0.993, overlap stop (two balls at x 2.8 and 3.5) | 0.981, overlap stop (two rolling balls at x 7.3 and 8.3) |
| f* 0.3 seed 1 | off | 18.97, overlap stop (two balls) | 1.002, overlap stop (ball and plate, just after the first cycle ends) |
| f* 0.3 seed 2 | off | 4.98, stall | 3.99, stall |
| f* 0.4 seed 1 | off | 50.98, overlap stop (two balls) | 6.07, stall |

Reading: with the method on, no layer gets past its first cycle with walls or without, and the
stops are mostly away from the walls; periodic sides move them by a few hundredths of a cycle,
either way. With the method off, periodic sides end earlier in all three layers.
