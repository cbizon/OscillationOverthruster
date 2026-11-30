# The three join loops, event by event

Measured 2026-11-30 from the states saved on Hatteras just before each loop
(experiment E0142, artifacts A0246, A0247, A0248), replayed locally with
`scripts/rest_plate/diag/join_seq.py` (experiment E0143; numbers in
`evidence/E0143-results.json`). All three loops repeat locally from these states.

Terms used:
- **stack**: a group of spheres moving together while touching, integrated as
  one rigid-contact system (contacts are either *rolling*, no slip, or
  *sliding*, Coulomb friction at mu times the push).
- **push** N: the normal contact force a contact must carry for the chosen
  labels; N < 0 means the contact would have to pull, so the code drops it.
- **touch projection**: at a touch the code removes the normal approach at
  every contact of the new stack at once, with normal impulses only.
- **search floor**: the pair search counts a touch when the squared distance
  minus the squared contact distance, hv, is at or below -0.5e-13 and the pair
  is closing (d hv/dt < 0). It books a touch where hv reaches that level, so
  a touching pair always starts its stack about 4.5e-14 to 5e-14 overlapped.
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
   +1.1e-7 at 1e-6, gap back above zero (+1.1e-14) by 1e-6. No contact
   changes label in that time. **The pair really opens and never closes again.**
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
   +6.2e-14 at 1e-12, +6.2e-12 at 1e-10, +6.2e-10 at 1e-8, +6.2e-8 at 1e-6; no
   label changes. **The pair really opens.**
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

## Fixes, each tied to the step it changes

1. **Step 5, all three loops.** After a pulling contact is dropped, measure
   that pair's touch from its restart gap (as already done for pairs inside a
   stack and for the plate): the parts may re-touch only when the gap closes
   by the search floor below where they started, or when they approach faster
   than round-off. Seed 1 and f* 0.4 then separate as they physically do.
2. **Step 4, seed 2.** A sphere handed back as a rider with plate slip at or
   below the slip floor (1e-10) starts its ride rolling (slip set to zero), as
   the stack treated it. Its motion then agrees with the stack's.
3. **Steps 3 and 4, seed 2.** With fixes 1 and 2 the pair closes for real at
   +1.09e-9, when 27-on-22 rolls; the join there has the push +0.76 measured
   above and should hold. No new solver is needed for these three loops.
