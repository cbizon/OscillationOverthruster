# What happens when a ball "collapses on the plate"

Line L0028, inelastic collapse. As of Dec 4 2026; data from the one-ball and
few-ball study (E0254), `evidence/E0254-results.json`, figure
`lines/L0028/pinned/sequence.svg`. Units: ball diameter D, gravity g, time
sqrt(D/g), speed sqrt(gD).

## The restitution law in the code

Both engines (main, and the branch used by the 2D test layers) use the
paper's law for every plate, wall and ball-ball collision, with u the normal
approach speed:

    e(u) = 1 - 0.3 u^0.75   for u < 1
    e(u) = 0.7              for u >= 1

So e goes to 1 as u goes to 0. Measured on 33,000 logged engine collisions,
the restitution actually applied matches this to round-off for u >= 1e-6.
Below about 1e-10, the change the law asks for (about u^1.75) is smaller than
the last digit of a ball's velocity (about 2.3), so the collisions are
exactly elastic in practice.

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

- **Alone, from before the squeeze.** Started from the ball's own state at
  impact speeds of 1.5e-3, 5.6e-4 and 2.8e-5, it never stalls in either
  engine. It bounces and lifts off as the exact model says, with impact
  speeds within 2e-6 (relative) of the reference over the first 2,000 bounces.
- **Alone, from the squeezed state** (5e-14). The exact model would still
  bounce for another 0.010 and then rest until lift-off, 0.80 later.
  - The engine of the test runs freezes after 12 bounces.
  - Main's engine does not freeze. Instead round-off makes the ball gain speed
    (to 9e-8 in 1.6 million bounces), which is energy injected.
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

## What this means

The paper's model itself sends a ball pressed onto the plate into lasting
contact in a finite time, alone or under other balls. An event-driven engine
cannot step through infinitely many collisions. It either freezes or grinds,
and below about 1e-8 it is working on round-off, not on the model.
