# The ride method (analytical motion for lasting contacts)

As of 2026-11-30. Code: branch `method/ride`, version 2.1 (commit 3b09560),
inside sequel's event-driven engine (`granular/edmd.py`). Line L0019.

## Problem it solves

In an event-driven simulation of hard spheres on a vibrating plate, a sphere
resting on the plate (or on another resting sphere) while the plate pushes it
upward turns into an endless series of ever-smaller bounces, and simulated
time stops advancing. The ride method replaces such a lasting contact with
exact motion: a sphere that lands slowly enough rides the plate along the
plate's own sinusoidal path, with no bounces, until the plate's downward
acceleration exceeds gravity and lets it go. Ordinary collisions are left
alone.

## What happens

Each sphere is in one of three states: **free** (ballistic flight under
gravity), **riding** (moving with the plate, directly or through a chain of
spheres beneath it), or **recently released**.

1. **Capture on the plate.** At a plate collision, if the sphere approaches
   the plate slower than `v_capture` and the plate's acceleration is above
   minus gravity (the plate can hold it), the collision is made perfectly
   inelastic in the vertical: the sphere's vertical velocity becomes the
   plate's, its height is set to plate surface plus radius, and it becomes
   riding. Horizontal velocity and spin are kept. The lost energy is booked
   as plate dissipation.
2. **Capture on a riding sphere.** At a collision between a free sphere and
   a riding sphere, if the free sphere is above the riding one, approaching
   slower than `v_capture`, and the plate can hold it, the free sphere joins
   the riding sphere's cluster: its vertical velocity becomes the plate's,
   and the whole cluster takes the mass-weighted mean horizontal velocity
   (horizontal momentum conserved). Its offset from the plate is fixed. The
   energy lost is booked as collision dissipation; the vertical impulse is
   booked as the plate's.
3. **Riding motion.** A riding sphere's height is
   `z(t) = A sin(omega t) + offset`, its vertical velocity
   `A omega cos(omega t)`; horizontally it moves in a straight line with
   its cluster. Nothing is integrated numerically.
4. **Release.** Every riding sphere is released at the same scheduled
   instant: the phase where the plate's acceleration falls to minus gravity
   (`sin(omega t) = 1/Gamma`, rising). It becomes free with its current
   velocity. A riding sphere that takes an ordinary collision, or hits a
   side wall, is knocked free at once, and the spheres it supports are
   released with it.
5. **Finding the next contact of a riding sphere.** Pairs where at least one
   sphere is riding do not move on parabolas, so their next contact is found
   by stepping forward in time: with `f(tau)` = squared centre distance minus
   squared contact distance and `M` a bound on `|f''|` over the search
   window, each step is the largest that keeps the lower bound
   `f + f' s - M s^2 / 2` positive, so no contact is skipped.
   - If the pair is already within the contact band (gap below
     `STUCK_ROOT_GAP`) and approaching faster than `STUCK_VN_MIN`, that is
     the contact.
   - If it is within the band, not approaching, and its normal acceleration
     pushes it together (a **pressed contact**, typically a free sphere after
     a very slow bounce on a riding sphere), the step is the largest that
     keeps `f` above `-2 sigma PRESS_MARGIN`, from the same bound `M`. The
     contact this finds is at most `PRESS_MARGIN` deep.
   - If the search takes `STUCK_ROOT_MAXIT` steps, the sphere is
     re-predicted from the last time known to be contact-free.
   Pairs of riding spheres in the same cluster do not move relative to each
   other, and their search ends at once.
6. **Energy audit.** Every capture, snap and release is booked, so the
   referee's per-cycle balance (plate work = change of layer energy +
   dissipation) closes to round-off.

## Parameters

| name | value | what it controls |
| --- | --- | --- |
| `v_capture` | 1e-4 (in units of sqrt(g D)) | approach speed below which a landing becomes a ride; set by `SEQUEL_V_CAPTURE` in the runs |
| `STUCK_ROOT_GAP` | 1e-10 | width of the contact band in the riding-pair search (relative, times the contact distance) |
| `STUCK_VN_MIN` | 1e-14 | approach speed inside the band that counts as a contact |
| `PRESS_MARGIN` | 1e-8 D | deepest overlap allowed when stepping through a pressed contact; half the engine's existing overlap tolerance (2e-8 D) |
| `STUCK_ROOT_MAXIT` | 10000 | steps before the search re-predicts from the last safe time |

The collision model (restitution law, friction, rolling limit) is the
paper's, unchanged.
