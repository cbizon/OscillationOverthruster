# The three join loops, event by event

Measured 2026-11-30 from the states saved on Hatteras just before each loop
(experiment E0142, artifacts A0246, A0247, A0248), replayed locally with
`scripts/rest_plate/diag/join_seq.py` (experiment E0143; numbers in
`evidence/E0143-results.json`). All three loops repeat locally from these states.
The pair followed to 1e-5 and the ordinary-collision check are from
`scripts/rest_plate/diag/join_collide.py` (experiment E0164,
`evidence/E0164-results.json`); the zero-gap booking trial is experiment E0166
(`evidence/E0166-results.json`). Updated 2026-11-30.

Terms used:
- **stack**: a group of spheres moving together while touching, integrated as
  one rigid-contact system (contacts are either *rolling*, no slip, or
  *sliding*, Coulomb friction at mu times the push).
- **push** N: the normal contact force a contact must carry for the chosen
  labels; N < 0 means the contact would have to pull, so the code drops it.
- **touch projection**: at a touch the code removes the normal approach at
  every contact of the new stack at once, with normal impulses only.
- **search floor** (1e-13): the pair search works on hv, the squared centre
  distance minus the squared contact distance (about twice the gap, since the
  spheres have diameter 1). It reports a touch at the first point it checks
  where hv is at or below -0.5e-13 and the pair is closing. It moves towards
  contact by steps that cannot take hv below -1e-13 even in the worst case,
  and for a steady approach such a step lands just above -1e-13. So touches
  are booked between hv = -1e-13 and -0.5e-13, in practice near -1e-13: a
  pair that has just touched starts about 4.5e-14 to 5e-14 overlapped (the
  restarts below sit at hv = -0.88e-13 to -1.03e-13).
- Velocities: "opening" means the gap is growing; relative normal acceleration
  is positive when it opens the pair.

## Seed 1 at t = 5.92284941094384

1. **Touch.** Sphere 93 (stack of 84, 93) touches sphere 94 (stack of 92, 94,
   86). Gap -4.7e-14 (overlap at the search floor). Approach speed 9.3e-4
   before the touch projection, 5.8e-18 after.
2. **Contacts of the joined stack (5 spheres, 7 contacts).**
   - 93 on plate: rolling (carried over rolling from its stack, held), slip 7e-33, N 6.10
   - 84 on 93: sliding (carried over sliding), slip 0.0080, N 3.12
   - 92 on plate: rolling (held), slip 8e-19, N 5.84
   - 94 on 92: sliding (carried over), slip 8.5e-4, N 2.72
   - 92 on side wall: sliding (carried over), slip 0.66, N 0.73
   - 86 on 94: sliding (carried over), slip 0.0136, N 1.30
   - **new 93-94: sliding**, put there by the slip test (slip 0.0425, far above
     the 1e-9 rolling threshold): the two surfaces really slide past each other.
     N = **-0.111**, so it is dropped.
3. **Push at the new contact under other labels.** All rolling: +2.23.
   84-on-93 rolling alone: +1.68. The new contact rolling alone: +0.67.
   94-on-92, wall, 86-on-94 rolling alone: still pulls (-0.15, -0.18, -0.20).
   Every labelling that makes it push declares a contact rolling whose slip is
   0.008 or 0.04, i.e. contradicts the measured slip.
4. **After the drop.** Parts restart as stacks (84, 93) and (92, 94, 86).
   Pair 93-94: gap -4.7e-14, relative normal velocity -5.8e-18 (closing by
   round-off), relative normal acceleration **+0.114 (opening)**. Followed
   forward: velocity +1.1e-13 at 1e-12, +1.1e-11 at 1e-10, +1.1e-9 at 1e-8,
   +1.1e-7 at 1e-6, +1.1e-6 at 1e-5. The pair starts moving apart at once,
   but the two spheres **stay overlapped** (gap -4.7e-14 to -4.9e-14) until
   between 1e-7 and 1e-6 after the restart; the gap is +1.1e-14 at 1e-6,
   +1.8e-13 at 2e-6 and +5.6e-12 at 1e-5. No contact changes label up to 1e-5,
   and the pair does not close again in that time.
5. **Why the re-touch is booked at the same instant.** The search sees the pair
   at hv = -9.5e-14 (below the -0.5e-13 level) and closing at d hv/dt = -1.2e-17,
   the round-off approach left by the touch projection. Both conditions hold
   at once, so it reports a touch at zero delay. 1e-14 later d hv/dt is already
   +2.1e-15 (opening). The loop is the search counting a round-off approach of
   an already-overlapped pair as a touch.

**Physically right outcome:** the two separate (the new contact slides and
would have to pull).

## f* 0.4 at t = 5.370815348342263

The first call here joins stack (22, 25 ...) at a 22-25 touch; the joined
8-sphere stack finds the old contact 14-20 (carried over sliding) pulling and
drops it. From then on the loop is 14-20 touching again, joining, and dropping
14-20. The sequence below is the looping join.

1. **Touch.** Sphere 14 (stack of 8, 9, 10, 14, 15) touches sphere 20 (stack of
   20, 25, 22). Gap -4.4e-14. Approach 6.5e-17 before the projection, 6.3e-17
   after (already a round-off approach: this is a re-touch).
2. **Contacts (8 spheres, 9 contacts).** 8 on plate rolling (held), N 4.67;
   9 on 8 rolling (held), N 1.44; 10 on 9 sliding (carried, slip 0.0021), N 0.47;
   14 on 8 sliding (carried, slip 0.0034), N 1.67; 15 on 14 sliding (carried,
   slip 0.041), N 0.55; 20 on plate rolling (held), N 5.53; 25 on 20 sliding
   (carried, slip 0.0019), N 3.74; 22 on 25 sliding (slip 0.023), N 1.91;
   **new 14-20 sliding** by the slip test (slip 0.0178), N = **-0.143**, dropped.
3. **Other labels.** All rolling: +1.85. 14-on-8 rolling alone: +0.13;
   25-on-20 rolling alone: +1.68; new contact rolling alone: +0.69. Others
   alone still pull (10-on-9 -0.21, 15-on-14 -1.14, 22-on-25 -0.14). Again,
   every labelling that pushes declares rolling a contact with slip 0.002 to
   0.02.
4. **After the drop.** Pair 14-20: gap -4.4e-14, relative normal velocity
   -6.3e-17 (round-off closing), acceleration **+0.062 (opening)**. Velocity
   +6.2e-14 at 1e-12, +6.2e-12 at 1e-10, +6.2e-10 at 1e-8, +6.2e-8 at 1e-6,
   +6.2e-7 at 1e-5; no label changes up to 1e-5. The pair **stays overlapped**
   for about 1.2e-6: gap -4.4e-14 at 1e-7, -1.3e-14 at 1e-6, +8.1e-14 at 2e-6,
   +3.1e-12 at 1e-5. It does not close again within 1e-5.
5. **Same instant.** The search sees hv = -8.8e-14 and d hv/dt = -4.4e-16:
   touch at zero delay. 1e-14 later d hv/dt is +9e-16.

**Physically right outcome:** separate.

## Seed 2 at t = 6.588484909318842

1. **Touch.** Sphere 25, riding the plate alone (rolling), touches sphere 27
   of the stack (22, 27, 26).
   Gap -5.1e-14. Approach 4.1e-16 before the projection, -7.9e-17 (opening)
   after.
2. **Contacts (4 spheres, 5 contacts).** 22 on plate rolling (held), N 6.50;
   **27 on 22 sliding** (carried over sliding, slip **4.2e-9**, just above the
   1e-9 rolling threshold), N 2.35; 26 on 22 rolling (held), N 1.45; 25 on
   plate rolling (slip 1.0e-10, below the threshold), N 2.33; **new 25-27
   sliding** by the slip test (slip 0.026), N = **-0.069**, dropped.
3. **Other labels.** All rolling: +1.18. 27-on-22 rolling alone (new contact
   still sliding): **+0.76**. New contact rolling alone: +0.87. So the pull
   comes from labelling 27-on-22 sliding on a slip of 4.2e-9.
4. **After the drop.** Followed as stacks: pair 25-27 relative normal velocity
   +7.9e-17, acceleration +0.099 (opening) until 27-on-22 stops slipping and
   rolls at 6.588484910409646, **1.09e-9 later**; the acceleration then turns
   to **-0.73 (closing)**: velocity -6.4e-9 at 1e-8, -7.3e-7 at 1e-6. But the
   code does not move 25 as a stack: alone on the plate, it is handed back as a
   plate rider, whose closed-form ride treats its 1.0e-10 plate slip as real
   sliding with full friction until it rolls. In the queue's own view the pair
   is closing from the restart: d hv/dt -2.3e-16 at 0, -1.3e-14 at 1e-14,
   -1.0e-12 at 1e-12.
5. **Same instant.** The search sees hv = -1.03e-13 (below the level) and the
   pair closing (from the rider's motion): touch at zero delay. Some calls the
   search first steps 1e-14 (its minimum step), so the loop creeps forward by
   about 1e-14 per few calls instead of stopping still.

**Physically right outcome:** stay in contact and press. The 4.2e-9 slip of
27-on-22 dies within 1.1e-9; with it rolling the new contact pushes (+0.76),
and the pair closes then anyway.

## Is it the Nov 28 failure?

- **Seed 1: no.** No contact with a tiny slip is involved; the new contact
  itself slides on a real slip (0.04) and really pulls; the pair opens. The
  loop is the search reporting a touch for an overlapped pair closing at 1e-17.
- **f* 0.4: no.** Same as seed 1 (new-contact slip 0.018, opening at +0.062,
  search sees closing at 4e-16).
- **Seed 2: yes**, with one addition. A contact sliding on a tiny slip
  (27 on 22, 4.2e-9) makes the new contact pull; it rolls 1.09e-9 later and
  the pair closes. The slip floor (rolling below 1e-10) and the 1e-9 rolling
  threshold did not catch it because the slip is 4.2 times the threshold: it
  is a real, dying slip, not a round-off residue. The re-touch at the same
  instant (instead of 1.09e-9 later) comes from sphere 25 being handed back as
  a rider that slides on its 1e-10 residual plate slip, which the stack had
  counted as rolling.

## Is the pull right? Checked without the join

From each saved state the touching pair was treated as an ordinary collision,
with no join: the engine's own two-sphere collision rule (restitution and
friction) on the pair alone, then each of the two stacks removing any approach
this created at its own contacts, and both stacks followed forward to 1e-5.

- **Seed 1 (93-94): the pull is right; the pair separates and stays apart.**
  Before the touch the pair approaches at 9.3e-4. The collision bounces it
  apart at +9.2e-4 (restitution 0.998 at this speed). But the two stacks then
  correct their own contacts (10 contacts take an impulse), and that sends 93
  back towards 94 at 1.8e-4. Left there, the pair would come back and overlap
  without limit (-1.8e-9 by 1e-5). Repeating collision and correction in turn,
  as free spheres would collide one pair at a time, shrinks the approach by
  about a third each round (1.8e-4, 6.6e-5, 2.4e-5, ...). After 26 rounds it is
  at round-off (-4e-16). From there the pair opens under +0.114: gap -4.6e-14
  at 1e-7, +8e-15 at 1e-6, +1.8e-13 at 2e-6, +5.6e-12 at 1e-5, with no contact
  changing label. That is the same motion as the code's state after the drop,
  which has the same gap of +5.6e-12 at 1e-5.
- **f* 0.4 (14-20): separates.** The looping touch is already a re-touch at a
  round-off approach (6.5e-17), so a collision changes nothing (no rounds
  needed). The check here is only the parts' own forces, which open the pair
  (+0.062): gap -1.3e-14 at 1e-6, +8.1e-14 at 2e-6, +3.1e-12 at 1e-5. The real
  first touch of 14 and 20 came earlier and is not in the saved state.
- **Seed 2 (25-27), for comparison: presses.** Once 27-on-22 rolls, 1.09e-9
  after the restart, the pair accelerates together at -0.73. With no contact
  between them they would overlap by 4.2e-13 at 1e-6 and 3.7e-11 at 1e-5.

## Where a touch is booked

The pair search for a stack sphere (or a plate rider meeting a stack sphere)
reports a touch at the first point it checks where hv (squared distance minus
squared contact distance, about twice the gap) is at or below -0.5e-13 and the
pair is closing. Its steps towards contact are sized so that hv cannot fall
below -1e-13 even in the worst case allowed by a bound on the pair's
acceleration. For a steady approach the bound is loose, so each step lands
just above -1e-13. **Touches are therefore booked between hv = -1e-13 and
-0.5e-13, in practice near -1e-13** (a gap of about -5e-14). That is why the
restarts sit at -0.88e-13 to -1.03e-13, not at -0.5e-13 as this file first
said. Seed 2's -1.03e-13 is below the floor because the loop there creeps
forward by 1e-14 every few calls while the pair keeps closing, so each re-touch
is booked a little deeper. The searches between a plate rider and a free
sphere or another rider are different: they book a touch anywhere with
hv ≤ +1e-13 while closing, which can be up to 5e-14 before contact or inside it.

## Every rule that accepts or keeps an overlap

Nothing in the code removes an overlap between two spheres or at a wall:
touches and collisions change velocities only. The only position change is a
round-off snap of a plate rider onto the plate. An overlap stays until the pair
opens on its own. Below 2e-8 it is carried along; deeper, the run stops.

| Rule | What it accepts | Added for (decision, date) | Still fixed? |
|---|---|---|---|
| Overlap stop at 2e-8 | Any overlap shallower than 2e-8 is run on | Base engine; rider searches moved to it in D0079 (Nov 25) after a capture left a pair 5e-14 overlapped and the old 1e-13 limit stopped the run | No run has stopped on that since. It is a stop line, not a fix |
| Contact band, 1e-13 in hv | A closing pair with hv ≤ 1e-13 counts as touching | D0079 (Nov 25), same failure | Yes, as far as the records show |
| Round-off rule | A closing pair inside the band is a touch only if it would go on below the floor | D0092 (Nov 26): seed 1 at 5.8707, the dropped pair 93-94 re-touched at an approach of 7e-18, a same-instant loop | That instant passes. The same kind of loop is back at all three current loops (restart below the half floor, approach at round-off) |
| Report at half the floor | The touch is booked only once hv ≤ -0.5e-13, about 2.5e-14 to 5e-14 inside | D0102 (Nov 28): f* 0.4 at 5.2816, a touch reported 6e-7 before the real crossing while a contact was still sliding; the join pulled and was dropped over and over | No. The loops moved (E0121), and today's three loops run through this rule |
| Start-gap offset at a side wall | A stack sphere that starts inside a wall by round-off is cut only if it goes deeper | D0098 (Nov 27): sphere 92 handed back 1.5e-7 past the wall, then a wall loop at 5.9183 | Yes: passed since |
| Start-gap offset inside a stack | Two stack spheres with no contact that start overlapped are cut only if they go deeper | D0100 (Nov 27): spheres 84 and 93 of one stack overlapped by 4.6e-5 unchecked | Yes: not seen since |
| Extra floor on that offset, 2.5e-14 | A further round-off margin | D0104 (Nov 28): a kept sphere's span was cut every 4.45e-10 by gap noise | Yes: that chatter is gone |
| Start-gap offset at the plate | A stack sphere with no plate contact that starts below the plate by round-off | D0113 (Nov 29): seed 2 at 6.3463, a stack cut by the plate at its own first instant, forever | Yes: passed to 6.58 |

Each of the three offsets measures a crossing from the start gap when that is
already negative. So an overlap present at a span's start is kept, and a pair
can go deeper by up to the floor at each restart before anything notices. How
often this happens over a whole run, and whether any one pair deepens, is being
measured on the cluster (experiment E0165).

## Trial: touches booked at zero gap, never inside

The trial changes only the search for pairs involving a stack sphere (which
includes a plate rider meeting a stack sphere, the pair kind in all three
loops). Every existing run has it switched off. With it on:

- A closing pair is booked when hv is between 0 and +1e-13, i.e. at contact or
  up to 5e-14 before it, never inside.
- A pair found already overlapped is booked only if it is closing faster than
  round-off (rate of hv below -1e-13). When its velocity is at round-off, it is
  booked only if its acceleration closes it, judged from the rate 1e-10 later.
- An overlapped pair that is opening is stepped past, by steps that can
  deepen it by at most 0.5e-13 in hv in the worst case.

Each saved state was run with the trial off (the current code) and on, up to
the state's stop time (one step of 0.01).

- **Seed 1: the loop is gone.** The first call is the same 93-94 touch, whose
  new contact pulls and is dropped, as before. The second call already
  differs: the current code re-touches 93-94 at the same instant (it does so
  300 times and stops), while the trial steps past the opening pair. Its next
  call is a different join (86-87) at 5.923844. It reaches the step's end,
  5.93, after 80 calls and 162 CPU seconds, with no other pulling contact
  dropped. New paths over the run: 102 touches booked before contact, 18
  overlapped pairs booked as closing by velocity, 5 by acceleration, and 28
  steps past an overlapped opening pair. Deepest overlap after the first
  difference: two spheres 5.1e-14 (86 and 94, already in contact), plate
  3.1e-15, side wall 2.9e-14. These are the size of the overlaps the state
  started with, not deeper.
- **f* 0.4: the loop is gone.** The first call (a 22-25 join that drops the
  old 14-20 contact) is the same. In the second call the current code
  re-touches 14-20 at the same instant (it loops), while the trial moves on to
  5.370821. It ran 125 calls to 5.37395 before its CPU cap of 840 seconds. This
  layer is slow, about 7 CPU seconds a call, so it did not reach the step's end
  (5.38). New paths: 359 touches booked before contact, 4 overlapped pairs
  booked by velocity, 16 by acceleration, and 26 steps past an opening pair.
  **But an overlap got deeper,** and not through the trial's search. Between
  5.3715001 and 5.3715059 a stack containing sphere 8 ends four spans in a row
  with a cut inside the stack, each restart starting from a negative gap. The
  deepest overlap between two spheres goes from 5.1e-14 to 7.4e-14, 9.6e-14
  and 1.2e-13, and later reaches 1.22e-13 (spheres 9 and 10). This is the
  deepening over successive restarts that the start-gap offsets allow.
- **Seed 2: the loop stays, and it is the Nov 28 failure.** The 25-27 touch
  joins, the new contact pulls because 27-on-22 is labelled sliding on its
  4.2e-9 slip, and the contact is dropped, as before. Sphere 25 is handed back
  to ride the plate and slides on its 1e-10 leftover slip. The trial's
  acceleration test then sees the overlapped pair closing (598 times in 300
  calls) and books it again at the same instant. The current code creeps
  forward by 1e-14 every few calls (the overlap deepens from 5.1e-14 to
  5.3e-14 over 300 calls). The trial stays exactly at 6.588484909318842 and
  the overlap does not deepen. The first call that differs is the sixth.
  **What breaks:** a pair that is overlapped and at rest is now judged by its
  acceleration. Where a contact is labelled sliding on a slip that dies within
  1e-9 (or a rider slides on a leftover slip), that acceleration is the
  sliding one, and the join lands while the label is still wrong. This is the
  failure that reporting the touch at half the floor was added for (Nov 28),
  and the trial brings it back at seed 2, at the same instant as the loop.

## What I now propose (not built)

1. **Book every touch at zero gap or just before it, never inside.** Use the
   trial's rule in every pair search (stack pairs, as tried, and also plate
   riders against free spheres and other riders, which still book inside),
   and remove reporting at half the floor. This changes **step 1** of each
   sequence (the pair starts its contact at zero gap, not 5e-14 inside) and
   **step 5** (an overlapped pair that is opening is stepped past, not
   re-touched at the same instant). On the trial it removes the seed 1 and
   f* 0.4 loops.
2. **For seed 2, the held fix 2:** a sphere handed back to ride the plate with
   a leftover slip at or below the slip floor (1e-10) starts rolling, as the
   stack had it. This changes **step 4** at seed 2: the rider no longer
   slides, so the pair opens (+0.099) until 27-on-22 rolls 1.09e-9 later, then
   closes for real and joins with the push +0.76 measured in step 3. Without
   it, rule 1 alone leaves seed 2 looping.
3. **Stop overlaps deepening at stack restarts.** The f* 0.4 trial shows an
   overlap doubling over four restarts of one stack, each measured from its
   negative start gap. A restart should measure a crossing from zero, or from
   the start gap without the extra floor, so that an overlap can only stay
   the same or shrink. This changes the start-gap offsets (wall, inside a
   stack, plate), not any step of the three sequences. I would wait for the
   cluster measurement of overlap depth over whole runs (experiment E0165)
   before choosing which offset.
