# Walls against periodic sides: how each test layer ends, before and after the overlap-stop fix

Data: runs of Dec 3 and 4, 2026. Before the fix: walls from experiment E0248
(`evidence/E0248-results.json`), periodic sides from E0249 (`evidence/E0249-results.json`), run
locally. After the fix: E0258 (`evidence/E0258-results.json`), run on the hatteras cluster, engine
branch `method/roll-periodic` with all four parts of the fix (see below). Carry switched off:
E0261 (`evidence/E0261-results.json`), same runs and code with only the carried overlap removed.

Test layers: the three 2D layers line L0023 traced (100 balls, box 20 ball diameters wide,
Gamma 2, depth 5; f* 0.3 seeds 1 and 2, f* 0.4 seed 1), started from the same initial state.
"Method on" is the rolling-contact method with rest speed 0.01; "method off" is the plain
engine. Each run is capped at 1200 s of CPU. Numbers are simulated time in drive cycles
(7.4536 time units for f* 0.3, 5.5902 for f* 0.4) at which the run ended. An "overlap stop" is
the round-off overlap check stopping the run (two balls, or a ball and the plate, overlapping by
more than the round-off limit). A "stall" is a run that spends the rest of its CPU cap without
finishing a cycle: every stall below had 6 million to 384 million events since its last completed
cycle, where a normal cycle has 15,000 to 45,000. One run per layer and setting; where a stall
starts moves with round-off-sized changes of the code or the processor.

| layer | method | before, walls | before, periodic | after, walls | after, periodic |
|---|---|---|---|---|---|
| f* 0.3 seed 1 | on  | 0.80, CPU cap (same-instant loop at the right wall) | 0.88, overlap stop | 0.80, stall | 0.87, stall |
| f* 0.3 seed 2 | on  | 0.92, overlap stop | 0.96, overlap stop | 0.92, stall | 0.92, stall |
| f* 0.4 seed 1 | on  | 0.99, overlap stop | 0.98, overlap stop | 1.01, stall | 1.01, stall |
| f* 0.3 seed 1 | off | 18.97, overlap stop | 1.00, overlap stop (plate) | 162.0, stall | 0.99, stall |
| f* 0.3 seed 2 | off | 4.98, stall | 3.99, stall | 480.0, stall | 2.96, stall |
| f* 0.4 seed 1 | off | 50.98, overlap stop | 6.07, stall | 45.05, stall | 4.00, stall |

With the fix, no run ends on an overlap stop. With the carried overlap switched off and everything
else kept, all six method-on runs end on an overlap stop of round-off size again (at 0.80 to 1.0
cycles); the six method-off runs end exactly as in the table.

What the stalls are (event-by-event count of the stall, one layer each, E0263 and E0264 on
hatteras, `evidence/E0263-results.json`, `evidence/E0264-results.json`):

- **Method on, walls f* 0.3 seed 2.** The engine repeats three events, about a third each:
  ball 41 on the plate, ball 37 resting on 41, 37 touching 38. Their 192,000 repeats of 200,000
  events all fall within 5.7e-5 time units. With the carried overlap switched off, the same run stops on the pair 37-38
  at the same instant (time 6.8588). So with the method on, the carried overlap turns each stop
  into a stall at the same contacts rather than removing the trouble.
- **Method off, walls f* 0.4 seed 1 (cycle 45).** 97% of a million events are the plate touch of
  one ball (98, in the corner at the right wall) that sits on the plate at the plate's own
  speed; the engine predicts the touch a tiny step ahead and skips it as no collision, again and
  again. Simulated time moves 1.2e-5 in the million events. Just before, about eight balls near
  the plate collide with each other at gaps near 1e-12 and speeds near 1e-6. The plain engine
  has no state for a ball at rest on the plate.

Largest carried overlap (the deepest overlap a collision was booked at and then allowed from
then on), after the fix: method off at most 8.4e-15; method on 1.4e-14 to 1.6e-13, except
walls f* 0.4 seed 1 with 2.5e-12, at least 140 times the round-off limit of one pair
(3.6e-15 to 1.8e-14 in these layers).

What the fix is (one engine, walls and periodic sides alike):

1. **Compensated advance.** A free ball's stored position keeps the rounding left over by each
   advance and subtracts it from the next, so a ball moved in many tiny steps (at every touch of
   the plate) does not drift sideways one unit in the last place per step.
2. **Carried overlap.** A pair (or a ball and the plate) booked to collide while already
   overlapping by round-off remembers that overlap; later checks allow it plus one evaluation's
   round-off. Each ball keeps the largest such overlap for the rest of the run, so the allowance
   can grow collision by collision. A missed collision (overlaps of 1e-8 and more) still stops
   the run.
3. **Search overshoot.** A search whose step lands beyond the limit has stepped over the touch;
   it goes back between its last two steps and books the touch where it happens. The searches for
   balls riding the plate also never step from a round-off overlap past the limit. (No run above
   needed the step back.)
4. **Balls carried by a free ball.** With the method on, a collision of two free balls where
   either carries a rolling or frozen ball is handled by the lasting-contact handler, which brings
   the balls on it up to date and predicts their touches again.
