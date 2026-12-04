# Walls against periodic sides: how far each test layer gets, before and after the overlap-stop fix

Data: runs of Dec 3 and 4, 2026. Before the fix: walls from experiment E0248
(`evidence/E0248-results.json`), periodic sides from E0249 (`evidence/E0249-results.json`).
After the fix: E0255 (`evidence/E0255-results.json`), engine branch `method/roll-periodic` with
all four parts of the fix (see below). **The after-fix runs were still going on Dec 4 at 01:58 UTC;
"still running at N" is where each one stood then, not where it ends.**

Test layers: the three 2D layers line L0023 traced (100 balls, box 20 ball diameters wide,
Gamma 2, depth 5; f* 0.3 seeds 1 and 2, f* 0.4 seed 1), started from the same initial state.
"Method on" is the rolling-contact method with rest speed 0.01; "method off" is the plain
engine. Each run is capped at 1200 s of CPU. "Cycles" is simulated time in drive cycles
(7.4536 time units for f* 0.3, 5.5902 for f* 0.4). An "overlap stop" is the round-off overlap
check stopping the run (two balls, or a ball and the plate, overlapping by more than the round-off
limit). A "stall" is a run that spends the rest of its CPU cap without finishing a cycle. One run
per layer and setting: differences of a few hundredths of a cycle are within what a round-off-sized
change of the code moves a stop by.

| layer | method | before, walls | before, periodic | after, walls | after, periodic |
|---|---|---|---|---|---|
| f* 0.3 seed 1 | on  | 0.801, same-instant loop at the right wall | 0.879, overlap stop | running | running |
| f* 0.3 seed 2 | on  | 0.921, overlap stop | 0.961, overlap stop | running | running |
| f* 0.4 seed 1 | on  | 0.993, overlap stop | 0.981, overlap stop | running | past its first cycle, still running |
| f* 0.3 seed 1 | off | 18.97, overlap stop | 1.002, overlap stop (plate, at the clock reset) | still running at 401 | still inside its first cycle after about half its CPU cap (stalling) |
| f* 0.3 seed 2 | off | 4.98, stall | 3.99, stall | still running at 351 | past its first cycle, still running |
| f* 0.4 seed 1 | off | 50.98, overlap stop | 6.07, stall | still running at 371 | not started yet |

What the fix is (one engine, walls and periodic sides alike):

1. **Compensated advance.** A free ball's stored position keeps the rounding left over by each
   advance and subtracts it from the next, so a ball moved in many tiny steps (at every touch of
   the plate) no longer drifts sideways one unit in the last place per step.
2. **Carried overlap.** A pair (or a ball and the plate) booked to collide while already
   overlapping by round-off remembers that overlap; later checks allow it plus one evaluation's
   round-off. A contact held over hundreds of collisions no longer trips the limit by
   accumulated rounding; a missed collision (overlaps of 1e-8 and more) still stops the run.
3. **Search overshoot.** A search whose step lands beyond the limit has stepped over the touch;
   it goes back between its last two steps and books the touch where it happens. The searches for
   balls riding the plate also never step from a round-off overlap past the limit.
4. **Balls carried by a free ball.** With the method on, a collision of two free balls where
   either carries a rolling or frozen ball is handled by the lasting-contact handler, which brings
   the balls on it up to date and predicts their touches again.
