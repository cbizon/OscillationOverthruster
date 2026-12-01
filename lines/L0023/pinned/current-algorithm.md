# Rolling-contact method: the algorithm

As specified by Chris on 2026-12-01 15:47 (`lines/L0023/instruction.md`). Two dimensions
only: balls move in the x–z plane (z up) and spin about the y axis. Units: ball diameter
D, gravity g, ball mass.

What exists in code (branch `method/roll`): the stuck state, inside the event engine;
the rolling state (equation, stored path, lift-off, slow touch, a ball rolling on a
rolling ball) as a separate module, checked in hand-built small cases. Freezing and the
fast-touch rule are checked only in those small cases, not yet in the event engine.
As of 2026-12-01; the small-case checks are in `evidence/E0208-results.json`.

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

## How the rolling path is stored

The equation is integrated by a Taylor series in time, of order 24. At the start of a
step the series of sin θ and cos θ follow from that of θ by the standard recurrences,
and the equation gives each next coefficient of θ. The step ends where the last two
terms fall below 1e-17 of max(1, |θ|), at the end of the lower ball's current step
(where its polynomial changes), or at the end of the lower ball's path. Each step is
stored as its polynomial in time: the ball's path for the collision search. When the
lower ball rolls, its own polynomial gives the series of its acceleration and spin rate
for the ball above, so a pile is integrated from the bottom up, each ball alone.
Lift-off is the first time the push N reaches zero, found by bisection on the stored
polynomial to the last bit of time.

## Parameters

| Name | Value | What it controls |
|---|---|---|
| rest speed | 0.01 √(gD) | a touch slower than this becomes a lasting contact; a faster one is an ordinary collision |
| friction coefficient | 0.5 (the paper's) | plate friction on a stuck ball; for a rolling contact it is only the limit against which the needed friction is counted |
| moment of inertia factor K | 0.4 (solid ball) | gives the 5/7 in the rolling equation |
| Taylor order of the stored path | 24 | terms kept per step of the rolling equation |
| step end of the stored path | last two terms below 1e-17 of max(1, |θ|) | how closely the stored path follows the equation: within round-off of a 30-digit integration |
| overlap allowed as round-off | 4 × 2.2e-16 × the largest coordinate or (speed × time) involved, about 1e-14 D in the test layers | any deeper overlap stops the run with a report; nothing in the method accepts an overlap |

Not in the method: a joint solve over several balls, a sliding state between balls, any
tolerance beyond round-off.

## Known error, by design

A rolling ball does not press on the ball under it, so a support carries no load from
above. Runs of this method report where that shows: the push the upper ball would put on
the lower one, against the lower ball's own push on its support, and the work booked as
work by a given lower-ball path (case 9).

## Cases the rules do not settle

Each with the choice made. Cases 1 to 5 were put to Chris on Dec 1 and have no answer
yet, so the proposals are used.

1. **How fast the ball rolls just after a slow touch.** The impulse acts on the arriving
   ball only, at the contact point (the lower ball is not moved), so the arriving ball
   keeps its angular momentum about the contact point; that fixes θ' after the touch.
   If the lower ball moves or spins (it is rolling), this is taken in the frame moving
   with the lower ball's centre, and the no-slip condition uses the lower ball's spin.
   The energy removed is then half the approach speed squared plus K/(1+K) times half
   the slip speed squared (slip against the lower ball's surface), per unit mass.
2. **Two contacts that do not prop the ball.** A rolling ball slowly touches a second
   ball, but straight down is not between the two contact directions. It rolls on the
   contact it is pressed against (the one whose push stays positive) and the other
   contact is dropped.
3. **Two stuck balls touching slowly side by side.** Each holds the plate and the other
   ball; straight down is the plate's direction, on the edge of "between". The edge
   counts, so both become frozen.
4. **A fast touch on a supported ball that is then fast against its support.** The
   support is hit like any ball (it leaves its state and collides), and its own supports
   are resolved the same way, downwards, at the same instant.
5. **What a ball keeps when it becomes frozen.** Its velocity is set to the plate's and
   its spin to zero; the energy removed is booked as a loss.
6. **"Not moving away" when a ball freezes.** A contact already held as rolling has no
   normal velocity by construction and counts as not moving away; only the new contact
   is judged, by its approach speed. Recomputing the held contact's normal velocity gives
   a round-off number of either sign, which must not decide.
7. **The ball under a rolling ball becomes free** (it lifts off, is hit, or is
   released). The upper ball's path is integrated again from the lower ball's new path.
   For a free lower ball (acceleration −g, no spin change) the push on the upper ball is
   −m d θ'², so it is free at the same instant; no rule is added.
8. **A frozen ball whose remaining support is still rolling.** Rule 8 says it rolls on
   it, but its velocity (the plate's) is not then along the rolling arc. Proposed: treat
   it as a slow touch on that support (case 1), so the normal part is removed and booked;
   if that touch would be fast, it is a fast touch (rule 2). Not yet met in a case.
9. **Energy that crosses a rolling contact.** The lower ball does not feel the push, so
   the work done on the upper ball through the lower ball's surface comes from no ball's
   books. It is booked as its own term, work by a given lower-ball path, so that the
   books close and the known error is a visible number.
