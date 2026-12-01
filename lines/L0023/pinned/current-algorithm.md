# Rolling-contact method: the algorithm

As specified by Chris on 2026-12-01 15:47 (`lines/L0023/instruction.md`). Only the
first state, a ball stuck to the plate, exists in code (branch `method/roll`); the
rolling and frozen states are specified here and not built. Two dimensions only: balls
move in the x–z plane (z up) and spin about the y axis. Units: ball diameter D, gravity
g, ball mass.

## The problem it solves

The base engine is the event-driven hard-sphere code of Bizon et al. (1998): balls fly
under gravity between instantaneous collisions, and the plate moves as
z_p(t) = A sin(ωt). A ball that rests on the plate, or on another ball, collides with
its support faster and faster, and the event loop stalls. This method replaces a slow
touch by a lasting contact. A slow touch ends the approach and the slip at once; what is
left is rolling, which is slow, about as slow as the plate's own motion. So a ball in
lasting contact needs no force network: it is solved alone, as one of three simple states.

## The three states of a ball in lasting contact

- **Stuck to the plate.** It follows the plate vertically, and slides sideways against
  plate friction until it rolls.
- **Rolling on one ball.** It keeps its distance from the ball under it and moves on an
  arc around that ball's centre. Its spin follows from rolling without slip.
- **Frozen.** It moves rigidly with the plate.

Every other ball is **free**: it flies and collides as in the base engine.

## What happens, in order

1. **Search.** Each ball's next touch (another ball, the plate, a side wall) is found on
   the path its state gives it: a parabola for a free ball, the closed-form ride for a
   stuck ball, the stored arc for a rolling ball, the plate's motion for a frozen ball.
   Every touch is booked at zero gap or just before it, never inside contact.
2. **Judge the touch by its approach speed**, whatever state the two balls are in.
   - *Fast* (approach speed at or above the rest speed): an ordinary collision between
     the two balls, by the engine's own law. If a ball in it has supports, its new
     velocity is then resolved against each support at the same instant, by this same
     speed rule, before anything else is handled.
   - *Slow* (below the rest speed): the approach and the slip at that contact are
     removed, and the contact holds. The energy removed is booked as a loss. A free ball
     that slowly touches the plate becomes stuck. A free ball that slowly touches a
     stuck, rolling or frozen ball rolls on it.
3. **A rolling ball's path.** The ball under it is not moved by it: the lower ball's
   path is taken as given, the way a stuck ball does not move the plate. The rolling
   ball then has one unknown, its angle θ, and one equation (next section). The
   equation is integrated once, when the contact forms, to round-off tolerance, and the
   result is stored as the ball's path for the search. It is integrated again only when
   the lower ball's path changes. Nothing is solved jointly, however many balls are
   piled up: each is solved alone, from the bottom up.
4. **Rolling ends** when the push between the two balls reaches zero (the ball is
   free), at a fast touch (step 2), or when the ball becomes frozen (step 5). The
   friction limit is not applied to a rolling contact; the run counts how often rolling
   would have needed more than 0.5 × the push.
5. **A ball becomes frozen** when it holds two slow contacts that prop it up: straight
   down lies between the two contact directions, and it is not moving away from either.
   The plate and a side wall count as contacts.
6. **A frozen ball is released with the plate**, when the plate's downward acceleration
   reaches g. If one of its supports leaves earlier, it is looked at again: with one
   support left it rolls on it, with none it is free.
7. **A support that is itself still rolling** gets no special treatment. That support
   running into the frozen ball is a touch like any other (step 2). That support rolling
   away is a support leaving (step 6).
8. **A stuck ball** is released when the plate stops pushing it (the plate's downward
   acceleration reaches g).

## The equation of a rolling ball

Ball A (radius r_A) rolls on ball B (radius r_B). d = r_A + r_B is the distance between
their centres. θ is the angle of the line from B's centre to A's centre, measured from
straight up, positive towards +x. B's centre has acceleration (a_x, a_z) and B spins at
rate ω_B, both known functions of time from B's own path. Spin is positive when the top
of a ball moves towards +x. K = 0.4 is the moment of inertia of a solid ball divided by
(mass × radius²).

    A's centre:    x_A = x_B + d sin θ,   z_A = z_B + d cos θ
    A's spin:      ω_A = (d θ' − r_B ω_B) / r_A                    (no slip at the contact)

    θ'' = [ (g + a_z) sin θ − a_x cos θ + K r_B ω_B' ] / ((1 + K) d)

    push on A:     N = m [ (g + a_z) cos θ + a_x sin θ − d θ'² ]   (rolling ends at N = 0)
    friction used: F = −K m (d θ'' − r_B ω_B')                    (counted when |F| > 0.5 N)

With K = 0.4 the factor 1 / ((1 + K) d) is 5 / (7 d). What goes in for the lower ball:

| Lower ball B is | a_x | a_z | ω_B' |
|---|---|---|---|
| stuck to the plate and rolling on it, or frozen | 0 | plate acceleration, −A ω² sin ωt | 0 |
| stuck to the plate and still sliding on it | plate friction, ∓0.5 (g + plate acceleration) | plate acceleration | from the same friction, until it rolls |
| itself rolling on a ball C | from B's own stored arc: C's acceleration plus d_BC (θ_B'' e_along − θ_B'² e_out), with e_along and e_out the unit directions along B's arc and outward from C's centre | same | (d_BC θ_B'' − r_C ω_C') / r_B |

For equal balls on a lower ball that only follows the plate this is Chris's form,
θ'' = (5 / 7D) · (g + plate acceleration) · sin θ: a pendulum upside down, driven by
the plate.

Derivation: Newton's law for A along the arc, m (a_B·e_along + d θ'') = m g sin θ + F, with e_along the direction of increasing θ; the
torque of the friction force on A, K m r_A² ω_A' = −r_A F; and the no-slip condition
above. Eliminating F gives the equation; Newton's law across the arc gives N.

## Parameters

| Name | Value | What it controls |
|---|---|---|
| rest speed | 0.01 √(gD) | a touch slower than this becomes a lasting contact; a faster one is an ordinary collision |
| friction coefficient | 0.5 (the paper's) | plate friction on a stuck ball; for a rolling contact it is only the limit against which the needed friction is counted |
| moment of inertia factor K | 0.4 (solid ball) | gives the 5/7 in the rolling equation |
| integration tolerance of the rolling equation | round-off; the number is set when the integrator is built | how closely the stored arc follows the equation |
| overlap allowed as round-off | 4 × 2.2e-16 × the largest coordinate or (speed × time) involved, about 1e-14 D in the test layers | any deeper overlap stops the run with a report; nothing in the method accepts an overlap |

Not in the method: a joint solve over several balls, a sliding state between balls, any
tolerance beyond round-off.

## Known error, by design

A rolling ball does not press on the ball under it, so a support carries no load from
above. Runs of this method report where that shows.

## Cases the rules do not settle

Found while writing the equation down. Nothing is built, so no choice has been made in
code; each line gives the choice proposed, for Chris to confirm or change.

1. **How fast the ball rolls just after a slow touch.** The rules say the approach and
   the slip are removed. Proposed: the impulse acts on the arriving ball only, at the
   contact point (the lower ball is not moved), so the arriving ball keeps its angular
   momentum about the contact point; that fixes θ' after the touch.
2. **Two contacts that do not prop the ball.** A rolling ball slowly touches a second
   ball, but straight down is not between the two contact directions. Proposed: it rolls
   on the contact it is pressed against (the one whose push stays positive) and the
   other contact is dropped.
3. **Two stuck balls touching slowly side by side.** Each holds the plate and the other
   ball; straight down is the plate's direction, on the edge of "between". Proposed: the
   edge counts, so both become frozen.
4. **A fast touch on a supported ball that is then fast against its support.** The
   engine's collision law changes both balls. Proposed: the support is hit like any ball
   (it leaves its state and collides), and its own supports are resolved the same way,
   downwards, at the same instant.
5. **What a ball keeps when it becomes frozen.** Proposed: its velocity is set to the
   plate's and its spin to zero, the energy removed booked as a loss.
6. **A touch on a stuck ball on `method/roll` today.** With only the stuck-ball code,
   any touch on a stuck ball frees it and the ordinary collision happens. Steps 2 to 7
   replace this when they are built.
