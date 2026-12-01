# Resting-contact method (line L0009): the current algorithm

As built on branch `method/rest` (worktree `sequel-data/worktrees/rest`), commit bbd8c23,
as of the 2026-12-01 04:30Z run of line L0009. Source: `granular/edmd.py`, `granular/sim.py`,
`granular/stack.py`, `granular/rest_kernel.py` on that branch; design in
`lines/L0009/design.md`; decisions D0073 to D0085 and later ones in
`ledger/decisions.jsonl`. Units: sphere diameter D, gravity g, sphere mass.

The base engine is the event-driven hard-sphere code of Bizon et al. (1998): spheres
fly under gravity between instantaneous collisions; collisions use the paper's
restitution e(v) and Walton's friction rule (friction 0.5, rolling limit 0.35); the
plate moves as z_p(t) = A sin(ωt). The method adds lasting contacts without changing
that model, and with the rest speed set to zero it is the base engine exactly.

## Parameters

| Name | Meaning | Value |
|---|---|---|
| rest speed v_rest | below this approach speed a touch becomes a lasting contact | 0.01 √(gD) |
| wake speed v_wake | above this a hit wakes a still sphere (still spheres not built yet) | 0.05 √(gD) |
| overlap check (round-off) | deepest overlap of two spheres, or of a sphere and the plate or a wall, counted as round-off; any deeper overlap stops the run with a report (D0147) | 4 × 2.2e-16 × the largest magnitude in the gap's evaluation: the coordinates, the contact distance, speed × time, and at the plate also A ω t and the ballistic step's terms; about 1e-14 to 2e-14 D in the test layers |
| search floor | a touch is booked when the squared distance minus the squared contact distance is between 0 and this, closing (zero gap or just before it, never inside) | 1e-13 D² |
| integrator tolerance | stack integration, relative / absolute | 1e-12 / 1e-13 |
| slip floor | slip at which a sliding contact counts as come to rest and rolls; below it a sliding contact's friction follows the direction rolling needed (D0107) | 1e-10 |
| rolling slip tolerance | slip above which a rolling contact counts as slipping and is sent sliding (D0109; was 1e-13 before 2026-11-29) | 1e-9 |
| cell-exit sampling | spacing of the check that a stack sphere stays in its cell (plate and side-wall crossings are then found exactly, by bisection) | 2e-4 D of motion |

None of these is physics: v_rest and v_wake are the paper's thresholds (bulk checks at
0.003 and 0.03 are planned to show results don't depend on them); the rest are
numerical settings at round-off.

## States of a sphere

```
FREE    flies on a parabola; ordinary event-driven collisions
RIDER   rests on the plate: height = plate height + radius; horizontal motion in
        closed form (slides with friction 0.5 × contact force until it rolls,
        then rolls at constant speed); leaves at the closed-form release time,
        when the plate's downward acceleration reaches g
STACK   part of a moving stack: a set of spheres in lasting contact with each
        other and with the plate, moved together by integrating their equations
        of motion (see below); its path is stored as short polynomial pieces
STILL   (designed, not built) moves rigidly with the plate when the balance test
        says its contacts can hold it
```

## Events and what they do

```
plate hit by FREE sphere at time t:
    if |approach| < v_rest and the plate pushes (plate acceleration > -g):
        capture: collision with restitution 0 (Walton's tangential rule kept)
        centre put exactly on the plate (round-off size, booked)
        sphere -> RIDER
    else: ordinary plate collision

RIDER release time reached:          RIDER -> FREE (same position, velocity, spin)

two spheres touch, one of them a RIDER:
    if approach < v_rest and the other is FREE:
        remove the approach (restitution-0 touch on the rider, which the plate holds)
        build a moving stack of the two (rider on plate, other sphere on rider)
    elif both RIDERs and approach < v_rest:
        build a moving stack of the two side by side: both plate contacts
        plus the contact between them; one restitution-0 touch over the
        whole stack removes the approach (as at a join, the plate
        immovable). A third rider touching either slower than v_rest joins
        by the stack-touch rule below (its plate contact added), so riders
        in a row become one stack
    else:
        rider -> FREE, ordinary collision

RIDER reaches a side wall:           RIDER -> FREE, ordinary wall collision

sphere k touches a STACK sphere h:
    if k is in another stack:
        if approach < v_rest (any number of spheres; no limit on stack size, D0114):
                                     join the two stacks into one (D0105, 2026-11-28):
                                     every contact of both kept (rolling ones keep
                                     rolling), plus a rolling contact k-h; one
                                     restitution-0 touch over the new stack as below;
                                     if its start is refused, every sphere is handed
                                     back free or riding
        else:                        break both stacks, ordinary collision follows
    elif approach < v_rest:          k joins the stack: contact k-h, plus k-plate
                                     if k was riding; one restitution-0 touch over
                                     the whole new stack removes every closing
                                     contact's approach by normal impulses, the
                                     plate immovable (D0089); contacts that were
                                     rolling in the live stack also have their
                                     slip removed in the same touch, by tangential
                                     impulses on velocities and spins, so they stay
                                     rolling (D0106, 2026-11-29; applies to every
                                     touch below: two stacks, side wall, inner pair)
    else:                            break the stack, ordinary collision follows

contacts at a stack's start (every start: build, join, split, rebuild):
    every pair already at zero gap (within the overlap check's round-off) is
    a candidate contact: sphere and plate, sphere and side wall, two spheres
    of the stack; candidates not yet contacts are added rolling, and if one
    is closing, one restitution-0 touch over the whole stack removes the
    approach; a contact that opened at this same instant is not added again

the opening rule (every stack start, and inside a span whenever a contact's
        push reaches zero or would be negative):
    a contact opens if its gap grows with a velocity above round-off
        (4 x 2.2e-16 x the speeds entering it), or if, with its push at zero,
        its gap's acceleration with the contact removed is positive
    otherwise it stays, labelled "zero push": it carries no force, the stack
        goes on, and it opens when that gap acceleration reaches zero from
        below (a located root, as below); at the next stack start or mode
        change it is tested again from rolling
    a contact that opens:
    at a stack's start (built, joined, or split), before its first piece:
        drop it; if that leaves one part on the plate and other parts off
        it, the stack starts with every sphere, the detached ones as members
        with no contact (gravity only), joined again by the check of pairs
        inside a stack where their gap crosses zero, and released at the
        stack's next span restart (D0103, 2026-11-28);
        otherwise start the parts still joined; single spheres go back
        RIDER/FREE (D0091)
    found later (at a span restart, or after a contact switches between
    rolling and sliding inside a span): the span ends there as at an
    opening contact and the stack splits (D0095, 2026-11-27)
    (before D0091/D0095 the start was refused, every sphere handed back
    unchanged, and the same touch came back at the same instant)

end of a stack's stored span:
    if a contact opened by the opening rule:
        split the stack: parts still on the plate stay stacks (or become RIDER
        when one sphere is left); the rest become FREE
    elif a stack sphere reached a side wall it has no contact with (D0098;
            span cut at the crossing, found by bisection):
        if it moves towards the wall slower than v_rest: it joins the stack
            with a wall contact (normal push, rolling or sliding friction 0.5,
            as the engine's wall collision); one restitution-0 touch over the
            whole stack removes the approach, as at a join
        else: break the stack, then carry out the wall hit at once, in the
            handler, by the engine's own wall collision (restitution e(v),
            Walton friction); only then is anything else handled
        (gap measured from zero; see 'gap at zero at a piece's start' below)
    elif two spheres of the stack with no contact between them touch (D0100,
            2026-11-27; span cut at the crossing, found by bisection):
        if they approach slower than v_rest: a rolling contact between them
            is added; one restitution-0 touch over the whole stack removes
            the approach, as at a join
        else: break the stack; the two collide by the ordinary collision at once
    elif a stack sphere with no plate contact reached the plate (D0093;
            span cut at the crossing, found by bisection, at the last point
            with gap >= 0):
        break the stack; that sphere is handed back by the capture rule at
        once: RIDER if its approach is below v_rest and the plate pushes,
        else FREE and its plate hit is carried out at once, in the handler,
        by the engine's own plate collision (restitution e(v), Walton
        friction); only then is anything else handled
    else (span reached a cell face, the run's stop time, or the store is full):
        start the next span

which crossing ends a span: the earliest of the sampled checks; when two
    checks (inner pair, plate, side wall) first fail in the same sample
    interval, each crossing is found by bisection and the earlier one wins

gap at zero at a piece's start (plate, side wall, or two stack spheres with
        no contact; at most round-off below zero, deeper stops the run; D0148):
    closing (gap rate below -v_round, or rate within ±v_round and its second
        derivative negative; v_round = 1e-13 / (2 × contact distance)):
        the span is cut there, a touch at that instant
    opening: the gap is watched from the first sample in that piece where it
        is >= 0
    no gap is ever measured from a negative start value

after every Python handler call (a stack touch, event, or span end): every
    pair, every sphere and the plate, every sphere and each side wall is
    checked at the event time; an overlap deeper than its round-off threshold
    stops the run with which pair or boundary, how deep, when, and the
    handler call just before it and what it changed

break a stack:  each sphere -> RIDER if it has a plate contact and the plate
                pushes, else FREE; it keeps its position, velocity and spin
```

## A moving stack

```
state: positions, velocities, spins of its spheres; contacts (sphere-sphere,
       sphere-plate or sphere-side-wall), each "rolling" or "sliding"
forces at any instant: one small linear solve (its matrix filled directly from
    each force's effect on the accelerations, 2026-11-27, E0117) —
    each contact's push keeps that contact's approach acceleration at zero;
    rolling contact: friction keeps its slip acceleration at zero;
    sliding contact: friction = 0.5 × push, against the slip
    if the contacts fix the forces more than once over (a sphere rolling on the
    plate and a wall at once can), the smallest forces that do it (D0098; counted)
motion: integrated by an adaptive Dormand-Prince 5(4) method at the tolerances
        above, with dense output; no fixed step, no impulses, no position
        corrections, nothing removed at steps
contact changes, each a located root of the dense output, cut back to it:
    push reaches zero        -> the opening rule: opens (span ends, stack
                                splits) or stays with zero push
    rolling needs > 0.5 push -> contact slides
    sliding slip reaches 0,  -> contact rolls (or slides on if rolling needs
    or its size falls to        more friction than 0.5 × push); the residual
    the slip floor 1e-10        slip, at most 1e-10, is kept while it rolls
                                (D0107: near zero slip the friction direction
                                turns faster than the integrator can follow
                                and the slip circled at ~5e-12 without ever
                                reaching zero, E0131)
at a stack's start and after every contact change: a contact that slips
    more than 1e-9 (D0109), or needs more than 0.5 × push to
    roll, starts sliding; except that a contact which was rolling in the
    live stack the new one comes from (join, split, wall or inner join,
    dropped contact) keeps rolling unless it needs more than 0.5 × push:
    its slip there is the integration's drift, e.g. 1.75e-11 (D0101,
    2026-11-28); the touch's impulses no longer give it slip (D0106: before
    it, seed 1's side-wall joins left such contacts slipping 1.8e-8 to
    3.6e-8, above the start check's 1e-9, and every start was refused, E0130)
plate work and friction loss: integrated with the motion and booked in the
    engine's energy accounts at each span's end, with the plate's vertical
    impulse (change of the stack's vertical momentum plus its weight × time)
```

How the event loop sees a stack (compiled code):

```
span: the stack is integrated in Python from now to the earliest of
      the run's stop time, a contact opening, a stack sphere about to leave its
      cell, reaching a side wall or the plate it has no contact with (exact
      crossing), or a full store (2048 pieces per span)
the store of stack motions has no limit on stack size or on the number of
      stacks: it widens and gains room as needed, its contents copied (D0114)
each integrator step is stored as a quartic polynomial in time per sphere
other spheres search for their first contact with a stack sphere by
      conservative advancement on the stored polynomials: steps that provably
      cannot skip a contact, from the gap, its rate of change, and a bound on
      the acceleration taken from the polynomials; steps are taken from the
      squared gap less half the search floor, so a step never ends inside
      contact; a closing pair with squared gap between 0 and the floor is
      booked there (zero gap or just before it);
      a pair already at contact (squared gap below 0, by round-off) is booked
      if closing by its rate (below -1e-13 on the squared gap), or, when the
      rate is within ±1e-13, by its rate 1e-10 later being lower; otherwise
      the search steps on past it.  The same rule holds for the searches
      between a plate rider and a free sphere or another rider, and the plate
      root of a free sphere returns a time where its gap is >= 0
a contact found, or the span's end, hands control back to Python
```

## Built and tested, and not

| Piece | State |
|---|---|
| Capture on the plate, closed-form ride, release | built, tested; energy books close to 1e-14 |
| Contact searches against riders | built, tested against brute force |
| Moving stacks, integrated offline | built, tested; books close to 3e-13 |
| Event loop stops at a slow touch on a rider and builds the stack | built, tested |
| Stacks fed back into the event loop (spans, searches, join, break, split) | built; no 2D test layer completes its first drive cycle yet. Furthest, on Hatteras: f* 0.4 from 5.31 to 5.37 (about 25,000 CPU s per unit of simulated time, stacks up to 15 spheres, E0137); seed 2 to 6.58 (about 285 CPU s per unit time from 6.34, E0139); seed 1 to 5.9228 (E0135). Each stops in the join loop below |
| Zero-gap booking and the round-off overlap check | built 2026-11-30 (Chris's instruction of Nov 30 08:53; E0181). The three saved loop states are stopped at once by the check (overlaps 4.95e-14, 5.17e-14, 5.08e-14 against thresholds 1.0e-14 to 1.7e-14). Runs from time zero on Hatteras: E0182 |
| Same-instant loop after a dropped join contact | open with the old booking, the one obstacle met by all three 2D test layers (seed 1 at 5.9228, f* 0.4 at 5.3708, seed 2 at 6.5885; traced on Hatteras, E0139 and E0140). A slow touch joins two groups into one stack; at its start the new contact needs a pulling force (push -0.11 to -0.14) and is dropped; the parts restart separately; the same touch is found again at the same instant. Each time the joined stack has several sliding contacts. Locally the f* 0.4 case meets the same refusal (same push) but moves on: whether the parts touch again is decided at round-off. Candidate change: choose all contacts at a stack start at once (a complementarity solve) and make sure a dropped joining contact really separates. The plate-cut loop (a stack cut by the plate at its own first instant, seed 2 at 6.3463) is fixed by the start-gap rule (D0113, E0138) |
| Pairs inside a stack with no contact between them | checked since 2026-11-27 (D0100); E0115 found two such spheres overlapping by 4.6e-5 when their stack broke (E0113's error); in E0116 the check acted once (a join) |
| Plate check for stack spheres without a plate contact | built (D0093); acted twice in E0108 and stopped the plate penetration; the landing on the plate (D0096) acted once in E0109 |
| Side walls as stack contacts | built 2026-11-27 (D0098); in E0111 seed 1 it acted 5 times (2 joins) and the layer passed the side-wall loop at 5.918 |
| Restart of a stack paused at a step's end | handled like a span-end restart since 2026-11-27 (D0099); acted in E0113 |
| Cost of a stack | 99% of a stack's CPU was its force solves (E0112): about 9 per integrator step, about 14 integrator steps per stored piece; a 5-sphere join cost 185 s under the profiler. The direct matrix build (2026-11-27, E0117) makes each solve 6 to 10 times cheaper with the same results (2e-15 where the matrix is well conditioned); not yet timed in a layer. Still open: up to 200 full steps to locate each contact change, and sequential joins at one instant redoing the whole integration |
| Still spheres and the balance test in the event loop | designed, built only as a separate function |
| Bounce off a still sphere between v_rest and v_wake | designed, not built |
| Checkpoints with live stacks | not built (refused with an error) |
| Long-contact test, bulk check, 2D grid | not run |
