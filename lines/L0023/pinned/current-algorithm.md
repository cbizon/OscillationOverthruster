# Rolling-contact method: the algorithm

As specified by Chris on 2026-12-01 15:47 and 19:54 (`lines/L0023/instruction.md`). Two
dimensions only: balls move in the x–z plane (z up) and spin about the y axis. Units:
ball diameter D, gravity g, ball mass.

What exists in code (branch `method/roll`), as of 2026-12-03: all three lasting states
(stuck, rolling, frozen) and every rule below are in the event engine. The hand-built
small cases are in `evidence/E0208-results.json`, `evidence/E0209-results.json` and
`evidence/E0210-results.json`. The three 2D test layers are in
`evidence/E0227-results.json` (and, with the code of 2026-12-02, in
`evidence/E0211-results.json`): none completes its first drive cycle with the method as
it stands; they reach 0.81, 0.91 and 0.97 of it.

## The problem it solves

The base engine is the event-driven hard-sphere code of Bizon et al. (1998): balls fly
under gravity between instantaneous collisions, and the plate moves as
z_p(t) = A sin(ωt). A ball that rests on the plate, or on another ball, collides with
its support faster and faster, and the event loop stalls. This method replaces a slow
touch by a lasting contact. A slow touch ends the approach and the slip at once; what is
left is rolling, which is slow, about as slow as the plate's own motion. So a ball in
lasting contact needs no force network: it is solved alone, as one of three simple states.

## The three states of a ball in lasting contact

- **Stuck to the plate.** It follows the plate vertically, at the height its touch was
  booked at (case 21), and slides sideways against plate friction until it rolls.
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

The arc is drawn at the centre distance the two balls had when the touch was booked
(zero gap, or the round-off-sized gap just before it), not at the sum of the radii, so
forming a rolling contact moves no ball. The arc keeps that distance for as long as the
contact is held (case 20). The equation itself uses the sum of the radii; the two differ
by round-off.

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

## Settled cases

Cases 1 to 9 were cases the rules did not settle; Chris made all nine rules, as written
here, on 2026-12-01 19:54.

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
   it, but its velocity (the plate's) is not then along the rolling arc. It is treated
   as a touch on that support judged by its approach speed: slow, the normal part is
   removed and booked as in case 1; fast, it is a fast touch (rule 2); moving away, it
   is free.
9. **Energy that crosses a rolling contact.** The lower ball does not feel the push, so
   the work done on the upper ball through the lower ball's surface comes from no ball's
   books. It is booked as its own term, work by a given lower-ball path, so that the
   books close and the known error is a visible number.

## New cases the rules do not settle

Each with the choice made in the engine. Cases 10 to 19 were told to Chris on 2026-12-02,
cases 20 to 22 and the change to case 12 on 2026-12-03; none is answered yet. The ones
that change what the test layers do: 12, 13, 17, 18, 20, 21 and 22.

10. **A pair above left approaching after a fast touch.** Rule 2 resolves a fast touch
    downwards, against supports. The support can bounce back up (off the plate, say) and
    approach the ball that hit it again at the same instant (found in the fast-touch
    small case). The engine's search finds such a pair at contact and closing, and books
    it as a touch at the same instant, judged by its approach speed like any other.
11. **A slow touch between two free balls.** Rule 3 speaks of a free ball touching the
    plate or a ball in a lasting state. Two free balls touching slowly collide by the
    engine's own law, as in the unmodified engine.
12. **A slow touch where the free ball cannot rest on the other ball** (the push on it
    would not be positive: it touches the side or the lower half). If the other ball is
    stuck or frozen: rule 3 and then rule 6 at the same instant. The free ball's approach
    and slip at the contact are removed and booked, the other ball is not moved, and the
    free ball is free at once. If the other ball is *rolling*, the rolling ball gives way,
    wherever the free ball is: the touch is an ordinary collision by the engine's law, the
    rolling ball leaves its state, and each ball it rested on that it now approaches is hit
    by the engine's law too, downwards to the plate (the default Chris was given on
    2026-12-02; without it a rolling ball presses a free ball against a wall without end).
13. **The lower ball's path changes without a jump in its velocity** (its own path is
    integrated again, or a ball under it changes state). The upper ball is judged as a
    touch on it (case 8). Its normal velocity is then round-off; a normal velocity
    smaller than 1e-12 √(gD) counts as held, and the touch rule keeps its rolling rate
    exactly. A larger separating velocity frees it, a fast one is a fast touch.
14. **No prop, and no push on the new contact** (case 2 cannot choose). An ordinary
    collision by the engine's law.
15. **A stuck ball reaching a side wall slowly.** The plate and the wall prop it (the
    edge counts, as in case 3), so it freezes. Fast, it bounces as before.
16. **Rolling over or released with the plate.** A rolling episode counts as ended by the
    plate's release when its lift-off falls within 1% of a plate period before the plate's
    release; otherwise as rolled over. The lift-off times themselves are recorded.
17. **A stuck ball slowly touched by a free ball that cannot rest on it** (the free ball
    is beside it or lower, case 12). The stuck ball then holds two slow contacts, the
    plate and this one, and straight down is the plate's direction, so it freezes (rule
    7 with the edge counting, as in case 3), with the plate recorded as its only
    support, until the plate's release. Without this a stuck ball that is still sliding
    presses into the free ball again at once, at zero approach speed, without end.
18. **A rolling ball slowly touches a second ball in a lasting state that does not prop
    it, while its push on its present support is still positive** (case 2 cannot choose).
    An ordinary collision by the engine's law, and its supports are resolved as in rule 2.
19. **Energy at a slow touch on a lower ball that spins.** The slip is removed against
    the lower ball's surface, which moves along the arc at the lower ball's radius times
    its spin. The impulse times that surface velocity is work done by the lower ball's
    given spin and is booked under work by a given lower-ball path (case 9); the loss
    booked for the touch is the rest, which is never a gain.

20. **A contact held without a break keeps its booked centre distance.** A ball that
    rolls on a ball, freezes with that ball as a support, and rolls on it again (or whose
    lower ball's path is integrated again) is still in the same contact. Its arc keeps the
    centre distance booked when the contact formed; the distance is not measured again
    from the two positions. Measured again at every round of a freeze ratchet, it lost
    about 4e-16 each time, always the same way, and walked the pair 1e-13 into each other.
21. **A ball that becomes stuck stays where its touch was booked.** Its centre rides at
    the height above the plate it had at the touch (one radius, within round-off), not
    exactly one radius, so becoming stuck moves no ball. A frozen ball that goes on as a
    stuck ball, and a stuck ball that freezes, hand that stored height over unchanged.
22. **Plate touches are predicted again after the change of time origin.** At the end of
    a drive cycle the clock is set back by one period. The plate's height A sin(ωt) is
    not the same number before and after (ωT equals 2π only to round-off; the difference
    is 6.9e-16 D at f* 0.3), so a plate touch predicted before the change is predicted
    again from the ball's own path. This also applies with the method off.

## Where the rules, as they stand, do not get through

Seen in the three 2D test layers on 2026-12-03 (`evidence/E0227-results.json`); told to
Chris the same day.

- **Freeze ratchet.** A ball frozen on two supports, one of which moves away very slowly
  (a stuck ball drifting along the plate at about 1e-7 √(gD), or a ball rolling slowly).
  The support leaves (rule 8), the ball rolls on its other support, reaches the first one
  again within about 3e-6 time units, and freezes again (rule 7). Each round costs two
  events and a new stored path. In the f* 0.3 seed 1 layer a ball froze 11,540 times and
  a frozen ball lost a support 10,754 times before the layer stopped at t = 6.074. The
  rules say each step; they give no state for a ball that leans on a slowly moving support.
- **A pile knocked free by a slow touch.** When a rolling ball gives way to a free ball
  (case 12), every ball under it that it approaches is hit by the engine's law, down to
  the plate, however slow the touch. In the f* 0.4 layer a touch at 2e-5 √(gD) frees a
  pile of four, the stuck ball at its foot bounces on the plate, the pile forms again and
  is freed again, with the touch three times slower and three times sooner each round
  (seven rounds down to 2e-8 √(gD), the last 1e-7 time units apart). Judging the balls
  under the rolling ball by the rest speed instead (so that they stay) does not end
  either: the same touch then repeats several hundred thousand times.
- **A touch the stuck-ball search refuses.** In such a pile the balls touch again and
  again at gaps of round-off size, some of them below zero by up to 2e-15 D. The overlap
  check as defined (limit about 8e-15 to 1.2e-14 D for these pairs) accepts them. The
  search that finds a stuck ball's next touch uses a smaller limit for the same pair,
  because it takes the two balls' relative speed times the time where the check takes
  each ball's own, and it stops the run at 5e-15 and 8e-15 D. The f* 0.3 seed 2 and
  f* 0.4 layers stop this way at t = 6.813 and t = 5.401. With the method off the same
  engine stops the same way after 18 and 50 cycles.
