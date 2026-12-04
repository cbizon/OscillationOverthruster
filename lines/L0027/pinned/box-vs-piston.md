# Shaken box against piston: how far the 2D test layers run

Data: experiment E0246 (Dec 3 2026), `evidence/E0246-results.json`, run folder artifact A0919; where
each run stopped from replays of the same runs (E0251, Dec 3 2026), `evidence/E0251-results.json`.
Code: branch `method/box` (the rolling-contact method of L0023 with one switch for the side walls).

**Piston**: the side walls stand still and only the bottom plate moves. **Shaken box**: the side
walls move up and down with the plate. The walls are vertical planes, so the box changes only the
wall's velocity in the wall collision law (the friction and the vertical push on a ball touching a
wall). The work the moving walls do is booked in the energy audit.

Test layers: 2D, 100 balls, 20 diameters wide, about 5 deep, Gamma 2. "Method on" is the
rolling-contact method with rest speed 0.01; "method off" is the unmodified engine. Each run had a
CPU cap of 1200 s. "Cycles reached" is simulated time at the stop divided by the drive period
(0.84 = stopped 84% of the way through the first cycle).

| Layer | Method | Piston: cycles reached | Piston stopped at | Box: cycles reached | Box stopped at |
|---|---|---|---|---|---|
| f* 0.3, seed 1 | on  | 0.80 (CPU cap) | **right wall**: a loop at one instant, a ball touching the wall | 0.84 | **left wall**: a column of three balls stacked against the wall |
| f* 0.3, seed 2 | on  | 0.92 | mid-layer pack, 9 diameters from a wall | 0.82 | a chain of balls whose overlapping pair is 3 diameters from the right wall (the chain's last ball touches the wall) |
| f* 0.4, seed 1 | on  | 0.99 | pack 2.3 diameters from the left wall | 0.93 | **right-hand corner**: a pile against the wall |
| f* 0.3, seed 1 | off | 18.97 | **right wall** (borderline): a pair 0.98 diameters from it | 0.90 (CPU cap) | mid-layer: one ball bouncing on the plate ever faster, 6.6 diameters from a wall |
| f* 0.3, seed 2 | off | 4.98 (CPU cap) | one ball bouncing on the plate ever faster, 2.5 diameters from the left wall | 0.94 (CPU cap) | **left wall**: the left part of the layer packed and moving with the plate, balls touching the wall |
| f* 0.4, seed 1 | off | 50.98 | a pair 7 diameters from the left wall | 10.98 | **right-hand corner**: a ball between the plate, the wall and the ball above |

"At a wall" (bold) means a ball named in the stop report is within one diameter of a side wall;
for a run that hit the CPU cap, which names no ball, the balls of the five most frequent touches in
its last 2,000 events. Every stop that is not a CPU cap is an overlap past the round-off limit
(1.01 to 1.39 times it).

Reading: the shaken box does not remove the stalls. With the method on it stops about as early as
the piston or earlier; with the method off it stops far sooner. Four of the six box stops and two
of the six piston stops (one borderline) are at a side wall, and the two agree in only two of the
six rows: both wall settings stall both at walls and away from them, and six pairs do not show
that the box moves the stalls to the walls.
