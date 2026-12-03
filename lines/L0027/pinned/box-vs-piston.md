# Shaken box against piston: how far the 2D test layers run

Data: experiment E0246 (Dec 3 2026), `evidence/E0246-results.json`, run folder artifact A0919.
Code: branch `method/box` (the rolling-contact method of L0023 with one switch for the side walls).

**Piston**: the side walls stand still and only the bottom plate moves. **Shaken box**: the side
walls move up and down with the plate. The walls are vertical planes, so the box changes only the
wall's velocity in the wall collision law (the friction and the vertical push on a ball touching a
wall). The work the moving walls do is booked in the energy audit.

Test layers: 2D, 100 balls, 20 diameters wide, about 5 deep, Gamma 2. "Method on" is the
rolling-contact method with rest speed 0.01; "method off" is the unmodified engine. Each run had a
CPU cap of 1200 s. "Cycles reached" is simulated time at the stop divided by the drive period
(0.84 = stopped 84% of the way through the first cycle).

| Layer | Method | Piston: cycles reached | Box: cycles reached | Box stopped at |
|---|---|---|---|---|
| f* 0.3, seed 1 | on  | 0.80 (loop at one instant, next to the right wall) | 0.84 | left wall: a column of three balls stacked against the wall |
| f* 0.3, seed 2 | on  | 0.92 | 0.82 | a chain of seven balls from the plate to a ball against the right wall |
| f* 0.4, seed 1 | on  | 0.99 | 0.93 | right-hand corner: a pile against the wall |
| f* 0.3, seed 1 | off | 18.97 | 0.90 (CPU cap) | mid-layer: one ball bouncing on the plate ever faster |
| f* 0.3, seed 2 | off | 4.98 (CPU cap) | 0.94 (CPU cap) | left third of the layer packed and moving with the plate, against the left wall |
| f* 0.4, seed 1 | off | 50.98 | 10.98 | right-hand corner: a ball between the plate, the wall and the ball above |

Every stop that is not a CPU cap is an overlap past the round-off limit (1.01 to 1.39 times it).
Every run whose layer moved into a stack or pile with the plate stopped there.

Reading: the shaken box does not remove the stalls. With the method on it stops about as early as
the piston or earlier; with the method off it stops far sooner. Four of the six box stops are at a
side wall, in a stack or pile that moves with the plate and the walls.
