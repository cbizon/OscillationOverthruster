# What happens when a ball "collapses on the plate"

Line L0028, inelastic collapse. As of Dec 8 2026. Data: the one-ball and
few-ball study (E0254), the lone-ball threshold and the vertical two-ball
calculation (E0256), the two-ball calculation under two restitution laws,
vertical and oblique (E0265), which contact's friction the oblique
collapse needs (E0269, with the plate-friction-off runs completed in
E0271), the test cases under a linear law (E0268 on Hatteras, ended at its 24-hour
limit; the two 3D runs were continued from their checkpoints in E0275,
where both finished 200 cycles), and the nudge engine (E0267); evidence in
the `evidence/` files named after each experiment; figure
`lines/L0028/pinned/sequence.svg`. Units: ball diameter D, gravity g, time
sqrt(D/g), speed sqrt(gD).

Two words, used as Chris defined them (Dec 3):

- **Collapse** (inelastic collapse): the flight times add up to a finite
  time before lift-off, through infinitely many collisions. No event-driven
  simulation can step through it; it cannot be waited out.
- **Finite stall**: the motion reaches lift-off after a finite, possibly
  very large, number of collisions. It can be waited out.

What an engine does is said in plain words: event cap reached, overlap stop,
frozen time, slow stretch.

## The restitution law in the code

Both engines (main, and the branch used by the 2D test layers) use the
paper's law for every plate, wall and ball-ball collision, with u the normal
approach speed:

    e(u) = 1 - 0.3 u^0.75   for u < 1
    e(u) = 0.7              for u >= 1

So e goes to 1 as u goes to 0. The engine's plate collision, called directly
at every speed from 1e-13 to 1, matches this to within 1.2e-5 relative down
to u = 1e-6. Below an impact speed of about 2e-9 (at the plate speed of the
stalled runs, about 2.3; 5e-10 at a plate speed of 0.25), the change the law
asks for is smaller than the last digit of the ball's velocity, so plate
collisions are exactly elastic in the engine (the elastic floor).

## Why e -> 1 does not prevent a collapse, and what a linear law changes

A ball bouncing on the plate while the plate pushes up feels the effective
gravity G = 1 - Gamma sin(omega t) > 0. A bounce at impact speed u lasts 2u/G
and costs 0.3 u^1.75 of speed under the paper's law. Averaged:

    d(u^(1/4))/dt = -0.3 G / 8      (plus a small term from G changing)

so u reaches zero in the finite time 8 u^(1/4) / (0.3 G): a collapse,
because 1 - e shrinks more slowly than u (exponent 0.75 < 1).

Under the linear law (1 - e = 0.3 u), u after n bounces is
u0 / (1 + 0.3 n u0): the flight times add up like a logarithm and never reach
a finite total. A lone ball cannot collapse; it reaches lift-off after a
finite number of bounces. Computed exactly (plate frame), from impact speed
1e-5 at time 6.67: 107,927 bounces to lift-off at 8.07, lowest impact speed
5.6e-7, 300 times above the elastic floor. Under the paper's law the same
start comes to rest at about 7.72, before lift-off.

## What the stalled ball actually did

The two stalled runs: stationary walls, f* 0.3 seed 2, ball 5; shaken box,
f* 0.3 seed 1, ball 68. Both had the contact method off.

1. The ball is the bottom ball of a close-packed pile resting on the plate,
   with two balls above it (balls 12 and 16; balls 69 and 58), touching it
   about 30 degrees from vertical.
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
   on it.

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

## The ball alone

One ball alone on the plate, started from the stalled ball's own states, run
to the end of the cycle (7.45; lift-off is at 8.07) with a cap of five
million events, paper's law:

- Ball 68, above the elastic floor: in the three starts where the exact
  model collapses within the cycle (impact speeds 3.8e-6, 2.8e-6, 9.7e-7;
  exact rest at 7.37, 7.30, 7.13), main's engine reaches the event cap and
  the test layers' engine stops on a plate overlap. In the five starts where
  it does not (2.3e-4 down to 1.2e-5), both engines finish. One exception:
  the test layers' engine also stopped on an overlap from 3.6e-8, whose
  exact rest (7.64) comes after the cycle end.
- Starts already below the elastic floor are not a model calculation: the
  exact ball collapses, but main's engine bounces on round-off and gets
  through, its speed growing from 5e-14 to 9e-8 (energy the engine adds).
- In the layer, the pile above brings the bottom ball from 1e-2 to 5e-14
  within one cycle.

Freeze or grind is decided by how the plate-root search books a touch
shorter than its resolution: main books it at its best estimate (the engine
grinds); the test layers' engine books it at zero gap or just before (time
freezes). Main's choice patched into the test layers' engine reproduces
main's result exactly.

## Two balls in exact arithmetic

Plate frame, gaps carried directly, so slow motion keeps full precision.
Bottom ball on the plate, top ball on it.

**Vertical stack (head-on collisions only):**

| start | law | result | events to the end | lowest impact speed (plate / pair) |
| --- | --- | --- | --- | --- |
| made-up, 1e-5 at 6.67, top ball resting | paper | collapse: rest at about 7.06 (extrapolated from 1e-9) | 34 + 34 million to reach 1e-9 | below 1e-9 |
| made-up, 1e-5 at 7.0, top ball resting | paper | collapse: rest at about 7.60 | 34 + 34 million to reach 1e-9 | below 1e-9 |
| made-up, 1e-5 at 6.67, top ball resting | linear | finite stall: lift-off | 277,570 + 277,570 | 4.0e-7 / 3.6e-16 (first touch of a resting pair) |
| made-up, 1e-5 at 7.0, top ball 1e-9 above, approaching | linear | finite stall: lift-off | 75,565 + 20,878 | 6.8e-7 / 5.8e-6 |
| stalled pair 5 and 12 at 7.237, projected onto the vertical | paper | finite stall: lift-off | 1,376 + 558 | 3.6e-5 / 1.6e-4 |
| same | linear | finite stall: lift-off | 839 + 366 | 7.8e-5 / 4.4e-4 |
| stalled pair 68 and 69 at 6.6736, projected | paper | finite stall: lift-off | 7,111 + 3,718 | 4.2e-6 / 9.8e-6 |
| same | linear | finite stall: lift-off | 1,353 + 822 | 1.8e-4 / 3.6e-4 |

Under the paper's law a slow vertical stack collapses, at about twice one
ball's rate (W = (2E)^(1/8) of the stack's energy falls at 0.078 to 0.080 G
against 0.0375 G for one ball). Under the linear law nothing collapses. But
the real pairs, projected onto the vertical, start too fast to collapse
before lift-off even under the paper's law, yet both engines failed on these
same pairs: the vertical stack does not reproduce the failure.

**Oblique pair: a two-ball cut-out of the real geometry.** The two disks of each stalled pair as
they were (contact about 30 degrees from vertical, the top disk sliding over
the bottom one at 0.01 to 0.02), with the model's full collision rule
(friction coefficient 0.5, rolling limit 0.35, spin), the engine's own
collision arithmetic, positions and gaps carried exactly in the plate frame.
Only these two disks: the top disk's other neighbours in the pile (its second
support) are left out, so this is a two-ball cut-out, not the pile.

| pair | law | pair's approach speed per pair collision | ends at (finite time) | lift-off |
| --- | --- | --- | --- | --- |
| 5 and 12 | paper | x 0.959 over 11 decades | 7.2743 | 8.07 |
| 5 and 12 | linear | x 0.962 over 13 decades | 7.2769 | 8.07 |
| 68 and 69 | paper | x 0.964 over 13 decades | 6.7045 | 8.07 |
| 68 and 69 | linear | x 0.964 over 13 decades | 6.7055 | 8.07 |

Between pair collisions the bottom disk bounces on the plate; at each pair
collision the approach speed is a fixed fraction lower than at the last, and
the time to the next pair collision shrinks by the same fraction: a
geometric series, so the collisions crowd into a finite time well before
lift-off. That is a collapse, under the linear law as much as under the
paper's, because at these speeds both laws have e within a hair of 1: the
restitution law is not what removes the motion; friction is.

Which friction (checks only; the model has friction at both contacts):

| friction switched off at | 5 and 12 | 68 and 69 |
| --- | --- | --- |
| nowhere (the model) | collapse, x 0.96 per pair collision, ends 7.27-7.28 | collapse, x 0.96, ends 6.70-6.71 |
| both contacts | no collapse: ratio 0.995, top disk slides off | no collapse, top disk slides off |
| the disk-disk contact only | collapse, x 0.969-0.986, ends 7.306-7.314 | collapse, x 0.958-0.972, ends 6.730-6.735 |
| the plate only | no collapse: lift-off reached; pair approach speed x 1.007-1.010 per pair collision, lowest 1.5e-5, top disk slides down to 40 degrees | no collapse: lift-off reached; x 0.999-1.003, lowest 1.9e-4, top disk slides off (82-84 degrees) |

(Both laws in each cell. With plate friction off, the pairs stop colliding
by 7.39 to 7.98 and all four runs reach lift-off after 413 to 711 plate
events.) So friction at the plate, the bottom disk's contact with the
plate, is needed for the collapse: with it the pair collapses even with a
frictionless disk-disk contact, and without it the pair does not collapse
even with friction between the disks. How plate friction makes each pair
collision a fixed fraction slower (the impulse balance over one plate
bounce and one pair collision) is not yet worked out. The
engines failed on the same cut-outs at the same place (main reached five
million events at 7.2745 and 6.7021; the test layers' engine stopped on an
overlap at 7.2733).

The calculation itself ends at its own round-off floor: once the pair's
approach speed is below about the sliding speed times 1e-16 (about 2e-18),
doubles cannot resolve it. Everything above that (11 to 13 decades) is in
the table.

## The nudge

The nudge engine raises the ball to two floating-point steps above the plate
after every plate collision (delta, measured: about 4.6e-16 at these
heights). That adds G delta of energy per hit, which balances the paper's
loss of 0.3 u^2.75 at the nudge settling speed u* = (G delta / 0.3)^(1/2.75),
about 4e-6; the bounce then lasts 2u*/G.

- A lone ball from the squeezed states (impact speed 5.6e-14) is pumped up
  to u* and stays there to the end of the cycle: settled speed 0.93 and 0.99
  of u*, events per time unit 1.08 and 1.01 of G/(2u*) (balls 5 and 68).
- The stalled pairs settle much lower: the bottom ball at about 8e-8 to
  9e-8, 0.02 of u*, with 80 times more plate events per time unit (about 1e7)
  and nearly as many pair events. They still reach the end of the cycle
  (7.45, before lift-off at 8.07; not run on to lift-off), in about 2
  million plate events.

So the nudge works by putting a floor under the collapse: the speed can no
longer go to zero, and the number of events per cycle becomes finite. For a
lone ball the floor is where Chris's balance puts it; under a ball the
floor is about 50 times lower and the event rate about 80 times higher.

## The test cases under the linear law

Main's engine, contact method off, no nudge, the referee's long-contact
script with only the restitution exponent changed, 200 cycles requested, no
CPU cap (E0268 on Hatteras, one job of 24 hours). The law acted in every
case: the first difference is a ball-ball collision in the first cycle at
impact speed 0.21 to 0.28, where the engine applied e = 0.88 to 0.91 (paper)
and 0.91 to 0.94 (linear), each its law to all digits. Cycles here count
from 1 (the referee's files count from 0).

| case | paper's law | linear law |
| --- | --- | --- |
| 2D test layer, f* 0.3, seed 1 | time froze in cycle 96 | 200 cycles, about 16,000 events and 0.04 CPU s per cycle |
| 2D test layer, f* 0.3, seed 2 | 200 cycles, through two slow stretches (cycles 1 and 114), 9.9 billion events, 6.8 CPU hours | 200 cycles, 4 million events, 17 CPU seconds |
| 2D test layer, f* 0.4, seed 1 | 200 cycles | 200 cycles |
| 2D Gamma 5, f* 0.3, depth 10 | overlap stop in cycle 3, after 4.4 billion events | overlap stop in cycle 9, after 2.2 billion events |
| 3D Gamma 5, f* 0.44, one seed | continued past the 24-hour limit: 200 cycles, 103 CPU hours; eleven slow stretches of over 100 million events (89 billion events, 79 CPU hours in all), every one ended before lift-off; the longest, cycle 53, 29 billion events and 26 CPU hours | continued past the 24-hour limit: 200 cycles, 41 CPU hours; seven slow stretches of over 100 million events (34 billion events, 28 CPU hours in all), every one ended before lift-off; the longest, cycle 163, 19 billion events and 15 CPU hours |

Lowest impact speeds: on the three test layers the linear law never had a
plate or ball-ball collision slower than 1e-8 (at most a few hundred slower
than 1e-6). In every slow stretch, under either law, 99% or more of the
events are plate or ball-ball collisions slower than 1e-8 (inside the two 3D
stretches, measured over 8 CPU hours of their continuation, 99.9998% of
plate and ball-ball collisions under the linear law and 99.998% under the
paper's law).

On the three 2D test layers the linear law finishes all 200 cycles, and
cheaply. In the thick layers it does not remove the slow stretches or the
depth-10 overlap. That fits the two-ball cut-out, whose collapse needs
plate friction whatever the law.

The two 3D runs were continued from their last checkpoints with no CPU
limit and a log of simulated time every 5 CPU minutes (E0275), and both
finished 200 cycles. Every slow stretch, under either law, ended by itself
before the plate's lift-off phase (0.032 into the next cycle; the closest
call ended 0.044 of a cycle before it): finite stalls, not collapses. The
log covers the long stretches below; the trend is the change in simulated
time advanced per 5 CPU minutes, judged by the median of the last third
over the first third, and by a fit to the logarithm of the step in
standard errors corrected for correlation between neighbouring windows
(a single burst window cannot dominate either).

| 3D slow stretch | from phase | last slow step at phase | events | CPU hours | simulated time per 5 CPU minutes, through the stretch |
| --- | --- | --- | --- | --- | --- |
| linear law, cycle 163 | 0.925 | 0.938 | 19 billion | 15 | near-constant, rising about 15% (median of last third / first third 1.14), then breaking up in the last sixth |
| paper's law, cycle 53 | 0.834 | 0.870 | 29 billion | 26 | rising steadily through the stretch: last third / first third 1.3, counting only the part after phase 0.844, where the earlier job's last short stretch began |
| paper's law, cycle 161 | 0.923 | 0.965 | 20 billion | 18 | rising steadily: median of last third / first third 1.3 (log fit 2.5 standard errors) |
| paper's law, cycle 173 | 0.948 | 0.988 | 5 billion | 4 | rising: median of last third / first third 2.0 (log fit 6.9 standard errors) |
| paper's law, cycle 181 | 0.874 | 0.882 | 18 billion | 16 | slowing: median of last third / first third 0.61 (log fit -3.4 standard errors), yet it ended |

Inside each stretch 99.998% or more of plate and ball-ball collisions were
slower than 1e-8 (measured in the first 8 CPU hours of the continuation),
and simulated time advanced by about 2e-12 to 9e-12 time units per event.
One stretch (cycle 181) slowed by about 40% over its length and still
ended, so a slowing stretch is not by itself a sign of collapse. Each long
stretch costs hours to a day of CPU: in this one 3D layer (Gamma 5, f* 0.44,
one seed) the slow stretches took about three quarters of the paper's-law
run's CPU and two thirds of the linear-law run's. They are finite stalls
that are very expensive, not collapses the engine cannot pass; other 3D
driving conditions have not been run.

Where both laws ran (from cycle 21, blocks of 10 cycles), the bulk barely
moves: on the test layers centre-of-mass height, layer thickness and kinetic
energy agree within 2% (the largest difference, 2.0% in layer thickness on
f* 0.3 seed 2, is 1.5 standard errors; the most significant, 1.5% in
centre-of-mass height on the same layer, is 3.1 standard errors). In 3D, over the full 200 cycles, the linear law's horizontal kinetic
energy (the share of motion along the plate) keeps rising until about
cycle 50 and then settles about 58% higher than under the paper's law
(0.41 against 0.26). Over cycles 61 to 200 (14 blocks of 10 cycles, error
corrected for correlation between neighbouring blocks) that difference is
18 standard errors; the centre of mass is 1.3% higher (3.8 standard
errors), the thickness 2.9% higher (2.6), vertical kinetic energy 3.2%
lower (1.0) and total kinetic energy 1.7% higher (0.5). The earlier 30-cycle
comparison (thickness 3.4% lower) came before the linear run had settled.
So in 3D the law changes the horizontal motion a lot and the layer's height
and thickness by a few percent: for one seed, it is not a drop-in
replacement there.

## What this means

- A ball pressed on the plate under a ball that leans on it at an angle
  collapses in the model itself (shown for the two-ball cut-out): the
  collisions crowd into a finite time, whatever the restitution law, and
  friction at the plate is needed for it. Changing the law to 1 - e = 0.3 u removes the collapse of
  a lone ball and of a vertical stack, but not this one.
- An event-driven engine cannot step through a collapse. It freezes, grinds
  or overlaps, and the last stretch is round-off in any case.
- The nudge works because it puts a floor under the collapse: a finite
  number of events per cycle, but about ten million per time unit under a
  ball, and it adds energy to do it.
- The model's own end state is lasting contact (the bottom ball resting on
  the plate, the ball above resting on it) until lift-off. A fix that puts
  the pile into that state at the moment the collapse is detected (capture)
  follows the model; the size of its error is bounded by the bounce heights
  left when it acts.
