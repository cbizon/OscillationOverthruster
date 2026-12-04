# What happens when a ball "collapses on the plate"

Line L0028, inelastic collapse. As of Dec 4 2026; data from the one-ball and
few-ball study (E0254) and the two-ball exact calculation (E0256),
`evidence/E0254-results.json`, `evidence/E0256-results.json`, figure
`lines/L0028/pinned/sequence.svg`. Units: ball diameter D, gravity g, time
sqrt(D/g), speed sqrt(gD).

## The restitution law in the code

Both engines (main, and the branch used by the 2D test layers) use the
paper's law for every plate, wall and ball-ball collision, with u the normal
approach speed:

    e(u) = 1 - 0.3 u^0.75   for u < 1
    e(u) = 0.7              for u >= 1

So e goes to 1 as u goes to 0. Measured on 33,000 logged engine collisions,
the restitution actually applied matches this to round-off for u >= 1e-6
(no logged collision fell between 0.01 and 1; the engine's own plate
collision called directly at every speed from 1e-13 to 1 fills that band).
Below an impact speed of about 2e-9 (at the plate speed of the stalls, about
2.3; 5e-10 at a plate speed of 0.25), the change the law asks for (0.3
u^1.75) is smaller than the last digit of the ball's velocity, so plate
collisions are exactly elastic in the engine.

## Why e -> 1 does not stop the collapse

Take a ball bouncing on the plate while the plate pushes up, so the
effective gravity G = 1 - Gamma sin(omega t) is positive. Each bounce loses
0.3 u^1.75 of impact speed and lasts 2u/G. Averaged over many bounces:

    d(u^(1/4))/dt = -0.3 G / 8      (plus a small term from G changing)

u^(1/4) falls at a steady rate, so u reaches zero in the finite time
8 u^(1/4) / (0.3 G), through infinitely many bounces. This is an
inelastic collapse. It happens because 1 - e shrinks more slowly than u
(exponent 0.75 < 1). Only an exponent of 1 or more would make the total time
infinite. A stepped exact calculation (the plate-frame reference) confirms
this: ball 68 alone, from an impact speed of 9.7e-7, comes to rest at time
7.13, well before lift-off at 8.07.

## What the stalled ball actually did

The two stalled runs: stationary walls, f* 0.3 seed 2, ball 5; shaken box,
f* 0.3 seed 1, ball 68. Both had the contact method off.

1. The ball is the bottom ball of a close-packed pile resting on the plate,
   with two balls above it (balls 12 and 16; balls 69 and 58).
2. For most of a cycle it is hit alternately from below (the plate) and from
   above (those balls). Its speed relative to the plate falls from about 1e-2
   to 1e-10 over about 2,500 of its own events, much faster than a lone ball
   would slow down.
3. At an impact speed of about 5e-14, the ball above touches it for the last
   time. Each bounce is now about 1e-27 D high, far below the 1e-16 D that a
   height near 1 can resolve.
4. Twelve more plate bounces follow, each shorter. The relative speed rounds
   down to one last digit (4e-16), and the next bounce is shorter than the
   plate-root search's time resolution (2e-14).
5. The search books the next touch at zero gap or just before it (zero-gap
   booking), which here is the same instant. Every further plate collision
   happens at that instant, and time stops. The ball above is still resting
   on it. It only looks alone because no other event can come first.

Last ball-ball and first plate-only events of ball 5:

| time (local, cycle 4) | event | gap to plate | speed relative to plate after |
| --- | --- | --- | --- |
| 7.277874959185177 | ball 12 hits ball 5 | -1.3e-15 | -6.5e-11 |
| 7.277874959185177 | plate hits ball 5 | -1.3e-15 | +6.5e-11 |
| 7.277874959444350 | ball 12 hits ball 5 (last time) | -2.2e-16 | -5.4e-14 |
| 7.277874959444350 | plate | -2.2e-16 | +5.4e-14 |
| 7.277874959444429 | plate | 0 | +4.8e-14 |
| 7.277874959444702 | plate | -6.7e-16 | +2.0e-14 |
| 7.277874959444746 | plate | -2.3e-15 | +8.9e-16 |
| 7.277874959444746 | plate, then 2,000+ more at this same time | -2.2e-16 | 0 |

## The ball alone, and the smallest simulation that stalls

- **A lone ball stalls too, once it is slow enough.** One ball alone on the
  plate, started from the stalled ball's own states, was run to the end of
  the cycle (time 7.45; lift-off is at 8.07) with a cap of five million
  events. Whether it gets there is decided by the exact model: if the exact
  ball comes to rest on the plate before the end of the window, an engine
  with no capture has to step through infinitely many bounces.
  - Ball 68, impact speeds 2.3e-4 down to 1.2e-5: the exact ball rests only
    after the window (or not before lift-off); both engines finish.
  - Ball 68, impact speeds 3.8e-6, 2.8e-6 and 9.7e-7: the exact ball rests at
    7.37, 7.30 and 7.13, inside the window; main's engine hits the event cap
    and the test runs' engine stops on a plate overlap, all three times.
  - Starts already below the elastic floor (5e-10 down to 5e-14) are not a
    model calculation any more: the exact ball rests inside the window, but
    the engine bounces on round-off. Main's engine gets through in 1.1 to 1.8
    million events with speeds growing by round-off (to 9e-8 from 5e-14:
    energy that the engine adds; the exact ball would be at rest). The test
    runs' engine finishes two, stops on an overlap in one and freezes in one
    (the squeezed state, after 12 bounces).
  - In the layer, the pile above is what brings the bottom ball to these
    speeds fast: it gets from 1e-2 to 5e-14 within one cycle.
- **Two balls are enough.** The bottom ball plus any one ball resting on it
  stalls in all four pairs tried. In the test runs' engine the result is
  frozen time, or one overlap stop. In main's engine it is a grind of about
  1e-9 time units per 1,000 events.
- **Freeze or grind is decided by one choice.** It is how the plate-root
  search books a touch shorter than its resolution. Main books it at the
  search's best estimate, even if that is 1e-15 below the plate. The test
  runs' engine (zero-gap booking, from line L0009) books it at zero gap or
  just before, which can be the same instant. With main's choice patched into
  a copy, the test runs' engine gives exactly main's result.

## Two balls in exact arithmetic

The same exact calculation for two balls stacked vertically on the plate
(the bottom ball on the plate, the top ball on it, head-on collisions only,
the paper's law at both contacts), carried in the plate's frame so slow
motion keeps full precision. W = (2E)^(1/8), with E the stack's energy in the
plate's frame, plays the role of u^(1/4).

- The stack comes to rest in finite time, like one ball. W falls in a
  straight line against the time integral of G (within 1.4% of its span) at
  a rate c = 0.078 to 0.080 times G, twice one ball's 0.0375 (0.3/8; the same
  code with one ball gives 0.039). So a pile collapses faster than one ball.
- Three starts (impact speed 1e-5 at two phases; one with the top ball
  thrown upward) all rest well before lift-off: 34 million plate and 34
  million ball-ball collisions to get from 1e-5 down to 1e-9.
- From the squeezed states, the exact vertical pair rests 0.005 (piston run)
  and 0.002 (shaken box) after the instant at which the engine froze. The
  freeze is therefore still numerical, but only just: the model was about to
  put the ball into lasting contact anyway. Not yet done: the real oblique
  pair, with friction.

## What this means

The paper's model itself sends a ball pressed onto the plate into lasting
contact in a finite time, alone or under other balls. An event-driven engine
cannot step through infinitely many collisions. It either freezes or grinds,
and below about 2e-9 it is working on round-off, not on the model.

What a capture costs, from the exact model: a ball captured onto the plate
at impact speed v would otherwise have bounced lower than v^2/(2G) and come to
rest within 8 v^(1/4)/(0.3 G). At v = 1e-6 that is a height below 5e-13 D / G for
at most 0.84 / G time units (much shorter once the pile above speeds the
collapse up). The engine's stuck-ball rule (capture below a set speed)
acts as intended on the lone ball: one capture, and the cycle finishes.
