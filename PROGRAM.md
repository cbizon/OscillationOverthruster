# Program: sequel

Shared. The agent keeps this current; Chris can edit it any time. Read it
after `DIRECTION.md` at the start of every session.

## Research questions

### RQ1: How should long-lasting contacts be handled?

- Hypothesis: at least one method lets the Gamma = 5, f* = 0.44 case run
  indefinitely without injecting energy and without changing agreement with
  the 1998 reference on the other Figure 1 conditions.
- Falsified if: every method tried either stalls, injects energy, or changes
  Figure 1 agreement beyond the referee's tolerance.
- Options are in `notes/contact-options.md` (Chris, Nov 3), which is the
  reference for them:
  1. position nudge onto the plate (astra): a baseline only; it injects
     m g δ per plate hit and will eventually overlap spheres, so it can at
     best postpone a failure;
  2. stuck state on the plate, captured by e = 0, released when the plate's
     acceleration falls to -g: the plate-frame core of option 4;
  3. elastic window near zero speed (e = 1 below v_el): the cheapest test;
  4. persistent contact after González, Risso & Soto (2009), extended to a
     moving plate, friction and spin: the target;
  5. cutoffs: a trigger, not a method; kept as instrumentation.
- Order: 3 and 1 first as cheap baselines that show whether the stalled
  conditions get further, then 2, then 4.
- Status: open.
  - Nov 6: option 3 (elastic window) tried and does not help.
  - Option 1 (nudge) completes 120 cycles at every stalled condition and
    seed, but fails the survival test at 2D Gamma 5, f* 0.3, depth 10
    (overlap at cycle 163, seed 1), and slows there at the other seeds.
  - Nov 7: option 2 (plate-stick) tried; it gets no further than the
    unmodified engine.
  - Nov 8: instrumented replays (E0026) show plate-stick stalls at a free
    sphere pressed on a stuck one: they collide every 2.5e-12 time units
    without separating. The stall ends in an overlap built from rounding.
  - An option-4 design is proposed for review (D0015).
  - Nov 9: redesigned per instruction (D0016, supersedes D0015): one
    resting state, plate as supporter, modelled on González's drum.
  - Nov 11: D0016 approved. v1 to v3 built and tested on
    `method/persistent-contact`. v3 gets no further than v2 on the
    stalled 2D conditions (E0039, E0040). Every stall examined is a
    sphere rolling on the plate with a sphere pressed on it, which the
    approved rest rule never rests (D0020).
  - Nov 12: the stall needs friction to form. With mu = 0 the unmodified
    engine runs every stalled 2D condition without a slow stretch (E0041).
    With friction, the stalling sphere's collision speeds fall
    geometrically, about a thousand collisions from 1e-2 to 1e-10, where
    the paper's normal restitution alone would need about 1.4e8 (E0043):
    an inelastic collapse through the tangential part of the collision
    law. Once collapsed, the contact stays stalled with friction switched
    off, so the resting state itself is a normal-direction problem.
  - Nov 12: normal rest rule built and piloted without friction (E0042,
    E0045). Any step that removes a fixed fraction of a pressed pair's
    energy makes it collapse; waking and recapturing a resting sphere on
    every hit is such a step.
  - Nov 13: the Nov 12 reading is narrowed (D0030). With friction off the
    engine stalled in 1 of 43 runs on the 2D grid (E0046), so friction
    makes the stall far more likely but is not required. "Collapse through
    the tangential law" is a hypothesis; the run that would test it was
    dropped.
  - Nov 13: option 4 is paused by instruction: no builds, no pilots, and
    nothing built on the plate-only rest rule.
  - Nov 16: two side checks by instruction, with option 4 still paused.
    The region-freezing build with friction off freezes almost nothing
    (E0062). At the seven examined stalls, the sphere on the plate always
    has two touching contacts that do not balance the push on it; the
    balancing side neighbour is close but not touching (E0063). Chris's
    view (Nov 16): freeze only when several contacts balance the force.
  - Nov 17: settled-layer stalls are the same pressed pairs (E0066); one
    stall recorded and pictured (E0067): not a long contact but an
    enormous collision rate.
  - Nov 18: pause lifted; held contacts built (normal velocity held at
    zero, sliding free, let go at a pull). No stall on the 2D grid or the
    stall runs; deep Gamma 5 layers are slow (see Option 4).
  - See Current state.

### RQ2: Do the pattern transitions show hysteresis, and where?

- Hypothesis: ramping Gamma up and then down at fixed frequency crosses some
  pattern transitions (e.g. flat to stripes or squares, or hexagons) at
  different Gamma, as seen in experiments.
- Falsified if: with ramps slow enough that the result doesn't depend on ramp
  rate, up and down transitions coincide within run-to-run spread.
- Depends on RQ1 for any condition with long contacts.
- Status: open.
  - Nov 13: plan written, `evidence/phase-diagram-plan.md`, with costs in
    `evidence/phase-diagram-plan-costs.json`. The sweep is not started;
    it waits for Chris.
  - Three engines: nudge (friction), frictionless (unmodified engine,
    mu = 0; a comparison model approved Nov 13 for the phase diagram
    only), and baseline (unmodified engine with friction) where it runs.
  - Pilots (E0050 to E0052): see Current state.
  - Nov 14 (no instruction; fallback): plan revised for the checker's four
    points; recorder, amplitude, transition rule and period rule built and
    tested (E0053 to E0056). The sweep is still not started.

  - Nov 15 (no instruction; fallback): the checker's points on the amplitude
    answered (E0057); two 3D pilots launched (E0058, E0059) and left
    running after the lid was closed at 23:26 (B0005).

  - Nov 16: the staged plan is replaced by a fast pass (instruction of
    Nov 16; plan section 0b): 3D only, ten f\*, Gamma 1.7 to 7.0 and back,
    no transition point, slow loops placed by Chris from the figures. The
    no-friction pass is running (E0060). Both pilots collected (E0058,
    E0059, supported).
  - Nov 17: nudge pass running (E0065), baseline queued (E0068), slow loop
    at f\* 0.44 running (E0064); wider-versus-deeper written.

### RQ3: Does the model produce oscillons?

- Hypothesis: localized, period-two excitations exist in a range of driving
  and layer depth comparable to the experiments.
- Falsified if: a pre-registered search over that range, with an agreed
  definition of an oscillon, finds none.
- Status: open.

### RQ4: Are the results robust to the contact method?

- Any phenomenon from RQ2 or RQ3 is checked with more than one contact method
  from RQ1. Sensitivity is reported as evidence about the method, not hidden.
- Status: open; becomes active once RQ1 has two working candidates.

### RQ0: Is running locally adequate?

- Each session records its run conditions (scheduled versus actual start,
  duration, interruptions such as sleep, CPU-hours used, simulations left
  unfinished or waiting on compute). The checker reviews them.
- Decision point: after two weeks of sessions, Chris decides whether to stay
  local or move to Sterling or Hatteras, from this record.
- Status: open.
  - Nov 18 session: awake on AC, lid open, no sleep events. Free disk 30
    GB at the start and 29 at the end (other use of the Mac; program data
    8.6 GB), under the 40 GB floor all night, launches allowed down to 25.
    Ten cores full all night; three baseline loops paused 1.2 to 1.4 hours to
    give the held-contact runs cores.
  - Nov 17 session: awake on AC, lid open, no sleep events. Ten cores
    full all night; wall clock, not CPU-hours, limits the passes.
  - Nov 16 session: awake on AC, lid open, no sleep events (B0005
    resolved). Nothing else running at the start. Ten cores were not
    enough to finish the night's main job: the ten loops need about two
    days.
  - Nov 15 session: lid closed at 23:26, 19 minutes in (clamshell sleep on
    AC, B0005). Only maintenance wakes after that; two jobs left running.
    Third such night (Nov 8, 9, 15).
  - Nov 14 session: awake on AC, no sleep events; free disk 46 GB at the
    start. Another program (grapenuts) ran 3 to about 10 jobs; load
    average reached 52 around 23:50 with our seven. Timings are upper
    estimates again.
  - Nov 13 session: awake on AC, no sleep events; free disk 47 GB, above
    the floor all session. Six jobs of another program (grapenuts) ran
    throughout, so the session used at most seven cores and its timings
    are upper estimates.
  - Nov 12 session: awake on AC, no sleep events. Free disk was under the
    40 GB floor all session and under the 25 GB hard floor from 23:38
    (swap from other jobs on the Mac, B0004), so most of the night's
    queued runs could not launch.
  - Nov 11 session: awake on AC throughout, no sleep events; the queues
    lost to the Nov 11 00:05 kernel panic were restarted at 23:16.
  - Nov 8: the Mac rebooted at 23:23, after the scheduled 23:00 start. The
    session started at 23:26. No jobs were lost: both were already done.
  - Nov 8: clamshell sleep (lid closed) at 23:57 paused the session and its
    jobs. Blocker B0002.
  - Nov 9: clamshell sleep again at 23:23, fifteen minutes in; jobs got
    about 25 CPU-minutes each by 02:25. B0002 still open.
  - Nov 10: awake on AC all session. Another job on the Mac drove swap up
    and free disk under the floor from 23:11; launches held (B0003).

## Approaches under consideration

The five options in `notes/contact-options.md`.

### Option 3, elastic window

- Branches: `method/elastic-window` (v_el = 0.01) and `-v003` (v_el = 0.03).
- Not a candidate (Nov 6): no better survival than the unmodified engine.

### Option 1, position nudge

- Branch: `method/nudge` (b608fef; 16f3334 with the accumulator fix).
- Frozen tests: 74 of 74 at b608fef (Nov 6, 7) and 16f3334 (E0103, Nov 24).
- The only method that gets through the stalled conditions:
  - 120 cycles at all 8 stalled 2D conditions, and at 3D Gamma 5 at seeds
    1 to 3;
  - 1000 cycles at 7 of 8 (seed 1).
- Where it fails or slows:
  - Overlap at 2D Gamma 5, f* 0.3, depth 10 (cycle 163, seed 1). Seeds 2
    and 3 there completed 1000 cycles but spent 47% and 13% of their CPU in
    slow stretches (E0025).
  - At f* 0.3, depth 15: seed 1 spent 71% of its CPU in slow stretches;
    seeds 2 and 3 none. The f* 0.5, depth 15, seed 2 run had none either.
- Audit failures are almost all energy losses, with two gains (+9.2e-8 and
  +1.4e-8 of throughput; E0023, E0025).
- Bulk physics passes wherever a baseline exists:
  - 2D shallow and deep layers, against the unmodified engine and the C
    code;
  - 2D L = 400 at three conditions, 3 seeds each (Nov 7);
  - 3D case g, provisionally.
- Running (E0028): the referee's 3D Gamma 5 case to 1000 cycles at seeds 2
  to 5.

### Option 2, plate-stick

- Branches: `method/plate-stick` (3900896, v_stick 1e-4) and
  `method/plate-stick-v1e-3` for the pilot.
- Built and tested Nov 7: frozen tests pass, capture, ride and release
  match the closed form, and the energy books balance to round-off.
- Fails survival: 23 of 24 runs overlap where the unmodified engine slows
  (and sometimes clears).
- Every failure is a free sphere pressed at an angle on a stuck one. E0026
  replayed five failures:
  - the pair collides 2.6 to 17 million times without separating;
  - each collision is followed by recapture of the lower sphere, so the
    next collision comes two pressed-contact steps later (2.5e-12 time
    units);
  - rounding of about 1e-15 D per step builds 99.89% to 100% of the 2e-8
    overlap.
- The pressed-contact rule is recorded as D0014.
- Captured spheres are almost always freed by collisions before their
  release phase. One release was seen, in the v_stick 1e-3 3D run.
- Where baselines exist it barely captures, so its bulk passes are
  uninformative.
- Not a candidate as it stands. The pair needs a resting state of its own:
  transitive sticking (a model change Chris ruled out by default) or
  option 4.

### Option 4, persistent contact

- Design: `evidence/D0016-option4-redesign.md` (D0016), approved Nov 11
  with all five choices. A slow hit on a resting sphere is a plate-law
  collision with the impulse along the line of centres.
- Branch `method/persistent-contact` (worktree
  `sequel-data/worktrees/persistent-contact`):
  - v1 094056e: settings and bookkeeping. With the method off it is
    bit-identical to main.
  - v2 c52079f: resting on the plate.
  - v3 e0f8a5f: resting on resting spheres, one supporter, cascade wake.
  - 158add1: explicit slow-hit test.
  - Tests: 74 frozen, 133 branch, plus 1 strict xfail for the rolling
    limitation (`evidence/D0016-build-v1-v3.json`). Details: D0019.
- Pilots, 7 stalled 2D conditions at seed 1 (E0038, E0039, E0040):
  - v2 stalls like plate-stick.
  - v3 completes the same cycles as v2 at 6 of 7 conditions with twice
    the CPU, and overlaps once.
  - Of the five E0026 starts, v3 gets past plate-stick's failure cycle
    in 1.
- Diagnosis (4 stalls examined event by event): a free sphere rolls on
  the plate without slip (speed 0.04 to 1.06), with one sphere pressed
  on it. No sphere is resting at the time. Under the approved rule a
  sphere rests only when its full speed is below v_sleep, which a
  rolling sphere never is.
- Exploratory `method/persistent-contact-roll` (c3dd7b2, `plate_rest =
  roll`): resting on the plate keeps horizontal velocity and spin. The
  lone rolling sphere is fixed, but a layer stalls at a sphere pressed
  on a rolling resting one. Question for Chris (D0020).
- Pinned worktrees for the pilots: `persistent-contact-v2`, `-v3`.
- Nov 12, normal rest rule, `method/persistent-contact-normal` (setting
  `rest_rule = normal`; the default stays D0016's `full`; D0022):
  - 9923d8a: rest on the plate when the vertical speed relative to the
    plate is below v_sleep; horizontal velocity and spin are kept, so the
    sphere slides. Nothing rests on a sphere. Every hit on a resting
    sphere wakes it (`normal_hit = wake`).
  - 8b78fec: `normal_hit = held`: a slow hit from above is one collision
    in which the plate holds the resting sphere vertically and it recoils
    horizontally. Frictionless only.
  - Tests: 74 frozen, 148 branch, 1 skipped, 1 strict xfail.
  - Pinned pilot branches (defaults mu = 0 and the rule on; not for
    merging): `method/persistent-contact-normal-mu0` (b40bfd4),
    `method/persistent-contact-normal-held-mu0` (cba8c0c), and
    `method/mu0-unmodified` (765c1f0) for the frictionless baseline.
  - Proposal for rest on a sphere (D0024, for Chris):
    `evidence/D0024-rest-on-sphere-proposal.md`.
- **Nov 18: pause lifted; held contacts built** (`method/held-contact`,
  worktree `sequel-data/worktrees/held-contact`; pinned fixed-angle pilot
  `method/held-contact-fixed`). Decisions D0049 to D0052.
  - A chattering contact (slow hit on the plate, a side wall, or a held
    sphere; a free pair closing below 1e-10) is held: its normal relative
    velocity is kept at zero by impulses every 5e-4 time units, solved per
    held cluster (projected Gauss-Seidel, pushes only); sliding is free.
    It lets go when the impulse would be a pull, or when hit faster than
    0.01 (then an ordinary collision).
  - v1 09959f7, v2 9860a26 (fast hits free the sphere; warm-started,
    over-relaxed solve), v3 df3f4dc (round-off pair). Tests: 74 frozen and
    110 branch pass with the method on; with it off the engine is main's
    bit for bit.
  - Motion on the sphere lets go at the closed-form angle within 0.04
    degrees; the fixed-angle variant lets go 0.8 degrees after capture (its
    gap constant decides) and churns (`evidence/held-release-angle.json`).
  - Multi-sphere contacts are the rule (`evidence/held-cluster-sizes.json`).
  - Survival on the 2D grid and the stall runs: E0081 (sphere), E0082
    (fixed), `evidence/E0081-E0082-results.json`; see Current state.
- **Paused (Nov 13 instruction; lifted Nov 18).** No builds, no pilots; do not build on
  the plate-only rest rule. The step that was next, normal-only rest with
  friction, was not started. E0045 (held-hit pilot and sweep) and the
  rest of E0042's sweep were dropped with the friction diagnostics
  (D0031).

## Current state

### L0015 (nudge fast pass): f\* 0.27 continued past its 7-day limit; its third Gamma 4.6 cycle is at 2.4 million collisions per sphere (ran Dec 29 20:41Z, started by the service: job end)

- Job 185166 (A1155) hit its limit in the third cycle of the Gamma 4.6 step going up: save 5.3 minutes old, 103 slow stretches, none open,
  no energy gain or audit failure (`evidence/E0291/limit-20261229-027.json`); continued as job 199839, limit about Jan 5 20:44Z.
- That cycle: 2.43 million collisions per sphere (first expensive cycle of the step 0.31 million), phase from 0.791 to at least 0.804 in
  36 CPU-hours, about 3.4 weeks to its end at that pace, 22 cycles of the step still to run (`evidence/E0291/f027-running-cycle-20261229.json`,
  `evidence/E0291/f027-pace-20261229.json`).
- Checker Dec 28 answered: f\* 0.50's time left given as a range (about 3.8 weeks if later expensive cycles go back to the finished ones'
  size, about 6.5 if they equal the running eighth, more if they grow); "ended" now recorded after the final commit.
- Home disk back above the 40 GB floor (54.5 GB free); B0023 resolved.
- Summary: `sessions/2026-12-29-L0015.json`.

### L0015 (nudge fast pass): four loops continued past their 7-day limits; f\* 0.38's and 0.30's single Gamma 4.6 cycles still unfinished, f\* 0.65 over the top and coming down (ran Dec 28 20:47Z, started by the service: job end)

- Jobs 183492, 183493, 183503, 183508 (A1151-A1154) hit their limits with saves 3 to 13 minutes old, no energy gain or audit
  failure (`evidence/E0291/limit-20261228.json`); continued as jobs 198863 (f\* 0.33), 198865 (0.38), 198867 (0.65), 198869 (0.30)
  (`evidence/E0291/resume-check-20261228.json`).
- f\* 0.38's restarted Gamma 4.6 cycle: about 503 CPU-hours of its own, 8.4 million collisions per sphere, phase from 0.889 to 0.942
  in the week; f\* 0.30's third Gamma 4.6 cycle: 8.1 million, phase 0.913 to 0.953 (`evidence/E0291/running-cycle-20261228b.json`).
- f\* 0.33 at Gamma 4.85 coming down: 14 of 25 cycles, one more 7-day job after the current one (`evidence/E0291/cycles-left-20261228.json`).
  f\* 0.65 went up to Gamma 7.0 and back down to 4.65 in the week.
- f\* 0.50's eighth cycle at Gamma 4.65: 1.98 million collisions per sphere at 20:43Z, about 130 CPU-hours (five-plus days) in;
  at least six and a half weeks left (`evidence/E0295/cycles-left-20261228b.json`). Checker Dec 28 answered (duration corrected,
  estimate now made by `tools/l0015_cycles_left.py`, state statement cut).
- Summary: `sessions/2026-12-28-L0015-2.json`.

### L0029 (fast pass, grapenuts), reprice Jan 2: f\* 0.74 finished Gamma 1.8 at 1.46 times its 1.85 step and needs 17 to 18 days more to 1.7; f\* 0.84 finished 1.9 at 2.47 times its 1.95 step, but its 1.85 step so far costs 1.5 to 1.6 times 1.9, so 1.7 is about 20 days off (35 to 57 if steeper multiples return); the slowest climbers, priced from their newest cycles, take 29 to 44 days a step at 4.6 (ran Jan 2 10:14Z, started by the service: timer)

Session summary: `sessions/2027-01-02-L0029.json`. All ten loops running (sixth round, end about Jan 4 09:07-09:14Z, which starts the next run). Every scenario is quoted with the multiple it assumes (`evidence/E0294-flat-price-074-2027-01-02.json`, `evidence/E0294-flat-price-084-2027-01-02.json`). The climbing loops are now priced from their newest costly-and-cheap pair of cycles (`tools/l0029_recent_price.py`, `evidence/E0294-recent-price-2027-01-02.json`): f\* 0.30 35 to 44 days a step, against the 28.5 to 32 from its step average on Dec 31. f\* 0.44 has passed Gamma 7.0 and is coming down. The checker's three Dec 31 findings are answered in the summary.

### L0029 (fast pass, grapenuts), daily report Dec 31: all ten loops running; f\* 0.84 coming down reached Gamma 1.9 at 2.3 to 2.4 times the 1.95 step's cost; f\* 0.74 needs 19 to 21 days more to 1.7; f\* 0.38's 4.6 step costs over four times its 4.55 step (ran Dec 31 09:36Z, started by the service: timer)

Session summary: `sessions/2026-12-31-L0029.json`. Costs from finished cycles only (`evidence/E0294-cycle-bounds-2026-12-31.json`, `evidence/E0294-daily-2026-12-31.json`). f\* 0.74's 1.8 step, 16 of 25 cycles, costs 1.4 to 1.5 times the 1.85 step and finishes about Jan 2; to 1.7 in 19 to 21 days, 39 to 42 with the way back up to 2.3 (`evidence/E0294-flat-price-074-2026-12-31.json`). f\* 0.84 at 1.9, 17 cycles: to 1.7 in 18.5 days at 1.5 times a step, 32.6 at 1.81, 44.8 at 2.0 (`evidence/E0294-flat-price-084-2026-12-31.json`). Climbing: f\* 0.57's 4.65 step 1.12 to 1.17 times its 4.6 step; f\* 0.50's 4.65 about equal to its 4.6 so far (the Dec 30 "below its 4.6 step" is not borne out); f\* 0.65 at 4.75 0.66 to 0.70 times 4.7; f\* 0.38, 0.33, 0.30 take 24 to 32 days a step at 4.6, f\* 0.38 at over four times its 4.55 step and still rising. Slowest loop to Gamma 7.0: 46 to 82 days if its cost peaks at 4.6 (`evidence/E0294-climb-price-2026-12-31.json`). Timer Jan 2 about 10:00Z.

### L0029 (fast pass, grapenuts), Dec 30 second run: no new data; the lower-end comparison of Dec 30 withdrawn as a hysteresis reading, f\* 0.74 repriced (ran Dec 30 10:07Z, started by the service for jobs the 09:05Z run had already collected)

Session summary: `sessions/2026-12-30-L0029-2.json`. All ten sixth-round loops run (about an hour in). Answering the checker's Dec 30 review: below Gamma 3.4 the way up is the start-up of a fresh, unpatterned layer (every loop began at 3.0 from rest), so the Dec 30 finding that the pattern "outlasts the way up" there says nothing about hysteresis and is withdrawn; lower-end hysteresis will be judged only against each loop's way back up from 1.7, and against the nudge loops' lower edge (L0015). f\* 0.74's rest of the 1.8 step repriced at its newest cycle's cost (19,395 CPU s, against the eleven-cycle mean 17,487): about 75 hours left in the step, 23 to 26 days to Gamma 1.7, 45 to 48 with the way back up to 2.3 (`evidence/E0294-flat-price-074-2026-12-30-2.json`).

### L0029 (fast pass, grapenuts), Dec 30: the ten loops reached their five-day limit and run again from where they stopped (end about Jan 4); coming down at f\* 0.84 the pattern stays under a quarter of the way up's from 5.0 to 4.1 (ran Dec 30 09:05Z, started by the service: jobs ended)

Session summary: `sessions/2026-12-30-L0029.json`. All ten fifth-round jobs ended at their limit as planned and were continued (sixth round, end about Jan 4 09:07-09:14Z); the pattern labels of every stored step were redone on the cluster (`evidence/E0294-survey-2026-12-30.json`) and the pinned plot redrawn. f\* 0.84 coming down, against its way up: pattern strength under a quarter from Gamma 5.0 to 4.1, about equal from 3.85 to 3.4, and a tilt that never swaps sides at 4.55 and 4.5 where the way up swapped every cycle (`evidence/E0294-band-up-down-2026-12-30.json`, `evidence/E0294-kink-check-084-2026-12-30.json`). Costs, from finished cycles only (checker Dec 29): f\* 0.74's 1.8 step 1.5 to 1.6 times the 1.85 step, about three and a half weeks to Gamma 1.7 (corrected by the Dec 30 10:07Z run); f\* 0.84 about three and a half weeks to 1.7 if it follows f\* 0.74; f\* 0.57's 4.65 step 1.11 to 1.16 times its 4.6 step, f\* 0.50's below its 4.6 step; the climbing loops at f\* 0.27 to 0.38 take 20 to 30 days a step at 4.6 (`evidence/E0294-cycle-bounds-2026-12-30.json`, `evidence/E0294-flat-price-074-2026-12-30.json`, `evidence/E0294-flat-price-084-2026-12-30.json`, `evidence/E0294-climb-price-2026-12-30.json`). Daily report timer set for Dec 31.

### L0029 (fast pass, grapenuts), daily report Dec 29: all ten loops running a day before their limit; read from finished cycles only, f\* 0.74's Gamma 1.8 step costs about 1.4 to 1.6 times the 1.85 step at an unchanged cost per spring kick, so the Dec 28 "twice the cost, likely a slower node" was wrong, and its way to Gamma 1.7 is three to four weeks (ran Dec 29 10:03Z, started by the service: timer)

Session summary: `sessions/2026-12-29-L0029.json`. The Dec 28 entry's f\* 0.74 figure (2.11 times) divided the CPU at a save made partway through the second cycle by one cycle, and both steps ran on the same node; it and f\* 0.50's "1.64 times at 4.65" are withdrawn (checker Dec 28). New `tools/l0029_cycle_bounds.py` bounds a running step's cost from finished cycles: f\* 0.74's 1.8 step, six cycles, costs 1.36 to 1.59 times the 1.85 step, does 1.42 times its average work (1.63 times its same cycles), and the 1.85 step's cost per spring kick lies inside this step's bounds (`evidence/E0294-cycle-bounds-2026-12-29.json`). Rest of the way to 1.7: 21 days at 1.36 times a step to 27 at 1.63; 42 to 50 with the way back up to 2.3 (`evidence/E0294-flat-price-074-2026-12-29.json`). f\* 0.84 came down to Gamma 2.05 at 0.54 times f\* 0.74's cost there; to 1.7 in 1.3 days (its last ratio, 1.11) to 38 (2.0 a step), 21 at f\* 0.74's average ratio 1.81 (`evidence/E0294-flat-price-084-2026-12-29.json`). Climb to Gamma 7.0, slowest loop: 47 to 69 days if the cost falls after 4.6, 66 to 99 if it holds through 4.65, 185 to 290 if it stays at its 4.6 peak to 4.95, 203 to 325 if it rises to 4.7 then falls, 598 to 998 if it rises and holds (`evidence/E0294-climb-price-2026-12-29.json`). The cost still rises at f\* 0.57 (1.17 to 1.26 times 4.6); f\* 0.50's first costly 4.65 cycle did 0.88 times its late 4.6 cycles' work.

### L0029 (fast pass, grapenuts), daily report Dec 28: all ten loops running; f\* 0.84 came down through the slow stretch to Gamma 2.9 in a day; f\* 0.74 finished 1.85 at 1.59 times the 1.9 step, and the first cycle of 1.8 cost twice as much with only a tenth more work, likely a slower node; the climbing loops' price now quoted with all its scenarios (ran Dec 28 09:49Z, started by the service: timer)

Session summary: `sessions/2026-12-28-L0029.json`. f\* 0.84 finished Gamma 4.5 coming down (its extra contacts fell about sixfold within the step) and every step from 4.45 to 2.95 since; from 4.45 to 3.9 its spring contacts stay 1.1 to 2.2 times the way up's, equal again from 3.85 (`evidence/E0294-up-down-2026-12-28.json`). f\* 0.74's Gamma 1.8 first cycle: CPU 2.11 times the 1.85 step's mean, collisions 1.12 times, spring kicks 1.19 times, so CPU per kick 1.78 times (`evidence/E0294-first-cycle-074-2026-12-28.json`); if that cost holds and later steps cost 1.5 to 2.1 times the one before, the rest of the way to 1.7 takes 34 to 54 days, 60 to 84 with the way back up (`evidence/E0294-flat-price-074-2026-12-28.json`). Climb to Gamma 7.0 for the slowest loop (f\* 0.27): 47 to 73 days if the cost falls after 4.6; 101 if it holds through 4.65; 275 if it stays at its 4.6 peak to 4.95; 309 if it keeps rising to 4.7 then falls; 923 if it rises to 4.7 and holds (`evidence/E0294-climb-price-2026-12-28.json`). f\* 0.57 still rises at 4.65 (1.16 to 1.26 times 4.6); f\* 0.50's first 4.65 cycle cost 1.64 times its 4.6 step. The Dec 27 entry's "185 to 327 if it stays at its peak" mixed two scenarios: 293 is the stay-at-peak figure, 327 the rise-to-4.7-then-fall one.

### L0029 (fast pass, grapenuts), daily report Dec 27: all ten loops running; the climbing loops at f\* 0.30 to 0.57 now take 12 to 30 days per Gamma step on one core, so the slowest needs seven weeks or more to reach Gamma 7.0; f\* 0.84 finished 4.55 coming down at twice the way up's contacts (ran Dec 27 09:32Z, started by the service: timer)

Session summary: `sessions/2026-12-27-L0029.json`. At present costs a 25-cycle step takes 12.6 days at f\* 0.57, 15.5 at 0.50, 25.9 at 0.38, 26.3 at 0.30 and 29.6 at 0.33 (`evidence/E0294-step-days-2026-12-27.json`); the climb to Gamma 7.0 is priced for the slowest loop at 48 to 108 days if the cost falls after 4.6 or 4.65, 185 to 327 if it stays at its peak to 4.95 (`evidence/E0294-climb-price-2026-12-27.json`). Chris is asked once whether to shorten the steps through that stretch; default: keep 25 cycles. f\* 0.84 finished Gamma 4.55 coming down at 2.06 times the way up's spring contacts and 2.47 times its cost, and started 4.5 (`evidence/E0294-up-down-2026-12-27.json`). f\* 0.74's 1.85 step has 19 of 25 cycles at 1.65 times the 1.9 step; rest of the way to 1.7 priced at 25.8 to 46.2 days (47.5 to 74.6 with the way back up to 2.3) for 1.5 to 1.935 times a step (`evidence/E0294-flat-price-074-2026-12-27.json`). No energy gain or positive leftover in any cycle.

### L0029 (fast pass, grapenuts), daily report Dec 26: all ten loops running; f\* 0.84's Gamma 4.55 step coming down keeps about half of 4.6's contacts, still twice the way up's; f\* 0.74's 1.85 step about 1.6 times the 1.9 step so far (ran Dec 26 09:23Z, started by the service: timer)

Session summary: `sessions/2026-12-26-L0029.json`. All ten fifth-round loops run on Hatteras, a day in (limit about Dec 30 08:50-08:58Z). Coming down at f\* 0.84, the 4.55 step's costly cycles make 113 to 131 million spring contacts against 161 to 242 million at 4.6, which is still 2.0 times the way up's at 4.55 (`evidence/E0294-up-down-2026-12-26.json`, `evidence/E0294-step-cycles-084-2026-12-26.json`). f\* 0.74's running 1.85 step (12 of 25 cycles) costs about 1.63 times the 1.9 step; the rest of the way to 1.7 is priced at 26.5 to 46.6 days (47.9 to 74.7 with the way back up to 2.3) for 1.5 to 1.935 times a step (`evidence/E0294-flat-price-074-2026-12-26.json`). f\* 0.44 finished Gamma 4.75 at 0.71 times the 4.7 step and started 4.8. No gains, no positive residual in any cycle. State's contacts sentence corrected (checker): the down pattern grew from about an eighth to a fifth of the way up's.

### L0029 (fast pass, grapenuts), third run Dec 25: nothing to collect; f\* 0.84's way down crossed the pattern cut-off at Gamma 4.6 (0.156 against 0.15) while staying about a fifth of the way up's, so the state now calls it "weaker than the way up", not "weak" (ran Dec 25 11:08Z, started by the service: fallback timer)

Session summary: `sessions/2026-12-25-L0029-3.json`. The fallback timer for the Dec 25 limit fired after the 08:49Z run had already continued, surveyed and redrawn; all ten fifth-round loops are running (about two hours in, limit about Dec 30 08:50-08:58Z). The run answered the checker's second Dec 25 review: the line's state now says f\* 0.84's down branch became patterned by the line's cut-off at Gamma 4.6, and the f\* 0.74 price ranges in the progress notes now carry the ratio each was computed at (1.5: 26.0 days to Gamma 1.7; 1.54: 27.6; 1.935: 45.0; `evidence/E0294-band-up-down-2026-12-25.json`, `evidence/E0294-flat-price-074-2026-12-25.json`).

### L0029 (fast pass, grapenuts), second run Dec 25: no new data; f\* 0.84's doubled contacts coming down were a surge at Gamma 4.65 to 4.6 only, and its down-branch pattern strength has risen at every step since 5.0, so a slow regrowth is open (ran Dec 25 09:55Z, started by the service: jobs already collected)

Session summary: `sessions/2026-12-25-L0029-2.json`. Started by the same ended jobs the 08:49Z run had already collected; the ten fifth-round loops are running. This run answered the checker's review: the line's state now gives f\* 0.84's down-over-up contacts step by step (0.83 to 0.96 at Gamma 4.8 to 4.7, 1.5 and 2.1 at 4.65 and 4.6, 1.3 early in 4.55), the down branch's pattern strength rising from 0.021 at 5.0 to 0.156 at 4.6 (a tenth to a fifth of the way up's), f\* 0.30 and 0.33 back above the pattern cut-off early in their 4.6 steps, and f\* 0.74's price as four to six and a half weeks to Gamma 1.7 (`evidence/E0294-up-down-2026-12-25.json`, `evidence/E0294-band-up-down-2026-12-25.json`, `evidence/E0294-flat-price-074-2026-12-25.json`).

### L0029 (fast pass, grapenuts), all ten loops continued at their fourth limit; coming down at f\* 0.84 to Gamma 4.55 the layer still has a fifth of the way up's pattern, a steady tilt, though its contacts doubled; f\* 0.74's 1.9 step cost 1.69 times the step before (ran Dec 25 08:49Z, started by the service: jobs ended)

Session summary: `sessions/2026-12-25-L0029.json`. The ten round-four jobs ended at the 5-day limit as planned; each loop was continued from its saved state (fifth round, limit about Dec 30 08:50-08:58Z), and the pattern survey and pinned plots were brought up to date (`evidence/E0294-survey-2026-12-25.json`).

- f\* 0.84 coming down, Gamma 4.75 to 4.55: band variance 0.09 to 0.16 against the way up's 0.60 to 0.78. Coming down the layer holds a steady tilt of about 0.3 particle diameters. On the way up at 4.6 and 4.65 the two halves swapped by 0.3 to 0.55 diameters every cycle (`evidence/E0294-kink-split-084-2026-12-25.json`). Contacts in each expensive cycle at 4.6 kept climbing, to about 240 million, 2.1 times the way up's; a cycle cost 2.3 times the way up's (`evidence/E0294-up-down-2026-12-25.json`). The 4.55 step's first expensive cycle made about half as many contacts as 4.6's (one cycle only).
- f\* 0.74: the finished 1.9 step cost 7,348 CPU seconds a cycle, 1.69 times the 1.95 step. The way down to 1.7 now prices at about 33 to 45 days, 57 to 72 with the way back up to 2.3, for 1.69 to 1.94 times a step (`evidence/E0294-flat-price-074-2026-12-25.json`).
- The pinned plot's lower edge now follows the data, so f\* 0.74's flat-layer steps (about 0.005) are shown.

### L0029 (fast pass, grapenuts), f\* 0.84's Gamma 4.6 step coming down should finish about four hours before the Dec 25 limit, its contacts levelled at twice the way up's; f\* 0.74's cost rises about 1.7 to 1.8 times a step at 1.9 (ran Dec 24 09:14Z, started by the service: timer)

Session summary: `sessions/2026-12-24-L0029.json`. All ten loops running, four days into their round (limit about Dec 25 08:36-08:46Z).

- f\* 0.84 coming down at Gamma 4.6 (20 of 25 cycles): contacts in each expensive cycle about 207 to 226 million over the last five, about twice the way up's; a cycle costs about 2.2 times the way up's. Carrying the latest cycles' trend forward, the last five cycles take about 18 to 20 hours against 23.4 left (`evidence/E0294-finish-trend-084-2026-12-24.json`).
- f\* 0.74 at Gamma 1.9 (21 of 25 cycles, finishing about 17:00-19:00Z Dec 24): 1.73 times the 1.95 step so far, 1.70 to 1.77 for the whole step (`evidence/E0294-ratio-074-2026-12-24.json`). At that rate the way down to 1.7 takes about 39 to 44 days, 65 to 72 with the way back up to 2.3 (`evidence/E0294-flat-price-074-2026-12-24.json`).
- Saves, minutes since the last one at the 09:14Z sync: f\* 0.30 293, 0.33 270, 0.38 180, 0.50 63, 0.27 40, the other five under 30 (`evidence/E0294-save-gaps-2026-12-24.json`).

### L0029 (fast pass, grapenuts), coming down at f\* 0.84 the contacts climb again at Gamma 4.6, to about twice the way up's; f\* 0.74's cost growth slowed to 1.6 times a step at 1.9 (ran Dec 23 09:11Z, started by the service: timer)

Session summary: `sessions/2026-12-23-L0029.json`. All ten loops running, three days into their round (limit about Dec 25 08:36-08:46Z).

- f\* 0.84 coming down at Gamma 4.6 (12 of 25 cycles): contacts in each expensive cycle rose from 161-193 million to 218 million, about twice the way up's 93 to 114 million; a cycle costs about 2.2 times the way up's. The level of about 180 million at 4.65 held for only that step's last six expensive cycles (`evidence/E0294-step-cycles-084-2026-12-23.json`).
- f\* 0.74 at Gamma 1.9 (10 of 25 cycles): about 2.0 CPU hours a cycle, 1.6 times the 1.95 step (the two steps before were about 2.1 times each), still rising within the step. At 1.6 to 1.9 times a step the way down to 1.7 takes about five to eight weeks, eight to twelve with the way back up to 2.3 (`evidence/E0294-flat-price-074-2026-12-23.json`).
- Saves, minutes since the last one at the 09:30Z sync: f\* 0.30 258, 0.33 165, 0.27 164, 0.57 124, 0.38 78, the other five under 30 (`evidence/E0294-save-gaps-2026-12-23.json`). Engine tests stopped by their 300-second limit at about 87 percent, no failure shown.

### L0015 (nudge fast pass): f\* 0.50 continued past its 7-day limit at Gamma 4.65; its eighth cycle, unfinished, is already 1.8 million collisions per sphere (ran Dec 28 08:02Z, started by the service: job end)

- f\* 0.50 (job 182441, A1150) at Gamma 4.65 going up: 7 of 25 cycles after 334 CPU-hours; expensive cycles 0.97, 1.01,
  1.13 million collisions per sphere, and the eighth (expensive) at 1.80 million and unfinished; no slow stretch, save 20
  minutes old, no energy gain or audit failure (`evidence/E0295/limit-20261228.json`, `evidence/E0295/running-cycle-20261228.json`).
  At least about six weeks of CPU left in that step (`evidence/E0295/cycles-left-20261228.json`). Continued as job 197147
  (`evidence/E0295/resume-check-20261228.json`).
- Checker Dec 26 answered: job counts now subtract what the running job still has and round up (f\* 0.33 two more jobs
  after the one ending tonight; f\* 0.50 five or more after the new one); f\* 0.27's third Gamma 4.6 cycle, read from its
  running mirror, also crawls (1.85 million collisions per sphere so far, slow stretches from phase 0.776;
  `evidence/E0291/f027-running-cycle-20261228.json`) and is in the state's list.
- Summary: `sessions/2026-12-28-L0015.json`.

### L0015 (nudge fast pass): f\* 0.44 continued past its 7-day limit at Gamma 4.65, whose second cycle crawls like those at 4.6; f\* 0.50's expensive cycles grow, f\* 0.33's have levelled (ran Dec 26 14:10Z, started by the service: job end)

- f\* 0.44 (job 179296, A1149) spent its whole week in the second cycle of Gamma 4.65 going up (the step after the
  overlapped 4.6): 166.9 CPU-hours, 2.6 million collisions per sphere so far, phase at least 0.927, no slow stretch open,
  save 19 minutes old, no energy gain or audit failure (`evidence/E0296/limit-20261226.json`,
  `evidence/E0296/running-cycle-20261226.json`). Continued as job 192888, which picked up from that save (`evidence/E0296/resume-check-20261226.json`).
- Checker Dec 22 answered: f\* 0.50's sixth cycle at Gamma 4.65 ended at 1.13 million collisions per sphere, above the
  earlier 0.97 and 1.01 million, so its expensive cycles grow; about 3.8 to 5.3 weeks of CPU left in that step. f\* 0.33's
  at 4.85 down have levelled near half a million since the third; about 1.4 to 1.9 weeks left
  (`evidence/L0015-running-cycle-20261226.json`, `evidence/L0015-cycles-left-20261226.json`). f\* 0.74's lower patterned
  range ends three steps lower coming down (3.9 against 4.05), not two; state corrected.
- Summary: `sessions/2026-12-26-L0015.json`.

### L0015 (nudge fast pass): f\* 0.74 loop complete and labelled; f\* 0.27 continued at Gamma 4.6 (ran Dec 22 20:25Z, started by the service: job end)

- f\* 0.74 finished its way down to Gamma 2.1 (job 183505, A1126): all 51 steps from 4.6 down ran 25 cycles with
  snapshots, no energy gain or audit failure (`evidence/E0291/f074-complete-20261222.json`). Third complete loop.
- Labelled (E0298): 69 of 69 earlier labels reproduced, 143 new. Lower edge of the patterned range 3.0 both ways; the
  upper window reaches two steps lower going down (5.35 vs 5.45), the lower window ends two steps lower going
  down (3.9 vs 4.05) (`evidence/E0298-labels.json`, `evidence/L0015-updown-variance-074-20261222.json`). Pinned
  diagram redrawn.
- f\* 0.27 hit its 7-day limit at Gamma 4.6 up, cycle 1, save 9.3 min old (`evidence/E0291/limit-20261222-027.json`);
  continued as job 185166.
- f\* 0.33's expensive cycles at Gamma 4.85 keep growing (262k, 442k, 517k collisions per sphere); 2 to 5 more 7-day
  jobs for that step (`evidence/L0015-running-cycle-20261222.json`). f\* 0.50's are level.
- Summary: `sessions/2026-12-22-L0015.json`.

### L0015 (nudge fast pass): five loops continued past their 7-day limits; Gamma 4.6 cycles still crawling (ran Dec 21 20:32Z, started by the service: job end)

- f\* 0.30, 0.33, 0.38, 0.65 and 0.74 hit the cluster's 7-day limit between 20:18 and 20:42Z; saves 2.6 to 19.6 minutes
  old, no energy gain or audit failure (`evidence/E0291/limit-20261221.json`, `limit-20261221b.json`). All five continued
  from their own artifacts and seen saving on (`evidence/E0291/resume-check-20261221.json`, `-b`).
- Still unfinished at Gamma 4.6 going up: f\* 0.38's restarted cycle (336 CPU-hours own, phase at least 0.889) and
  f\* 0.30's third cycle (phase at least 0.913), each over five million collisions per sphere in that cycle.
- Correction to the checker's Dec 21 review: a step's running collision total carries the previous step's; without it
  f\* 0.50's running Gamma 4.65 cycle had about 452,000 collisions per sphere at its limit, below the finished dear
  cycles (`evidence/L0015-running-cycle-20261221.json`, new `tools/l0015_running_cycle.py`). About three more 7-day jobs
  for that step, estimated from finished cycles.
- Summary: `sessions/2026-12-21-L0015-2.json`.

### L0015 (nudge fast pass): f\* 0.50 continued past its 7-day limit at Gamma 4.65, where every other cycle costs about a million collisions per sphere (ran Dec 21 07:49Z, started by the service: job end)

- The f\* 0.50 loop (continued past its frozen 4.6 step, E0295) hit the cluster's 7-day limit at Gamma 4.65 going up:
  5 of 25 cycles in 167 CPU-hours, every other cycle about a million collisions per sphere, the others under 50,000;
  save 1.9 minutes old, no slow stretch, no energy gain or audit failure (`evidence/E0295/limit-20261221.json`).
  Continued from its own artifact as a new 7-day job.
- Checker's Dec 20 points written into the line's state: f\* 0.84's weak way down (Gamma 4.0 to 4.45) follows the skipped
  frozen 4.55 step and nothing above 4.5 has snapshots; with friction at the nudge's own size the unmodified engine stopped
  in all ten slow loops (nine between Gamma 4.0 and 4.4, one on its first step, E0073).
- Summary: `sessions/2026-12-21-L0015.json`.

### L0029 (fast pass, grapenuts), coming down at f\* 0.84 the contacts level off at 1.6 times the way up's; f\* 0.74's flat-layer steps price at six weeks to five months (ran Dec 22 09:10Z, started by the service: timer)

Session summary: `sessions/2026-12-22-L0029.json`. All ten loops running, about two days into their round.

- f\* 0.84 coming down at Gamma 4.65 (finished): contacts in each expensive cycle levelled at about 180 million, 1.6 times the way up's; the step cost 1.55 times the way up's per cycle; the first cycles at 4.6 about twice (`evidence/E0294-step-cycles-084-2026-12-22.json`).
- f\* 0.74 at Gamma 1.95: 1.2 CPU hours a cycle, 2.1 times the step before. If the doubling goes on, the steps to 1.7 take about three months and the way back up to 2.3 two more; about six weeks in all if it slows to 1.5 times a step (`evidence/E0294-flat-price-074-2026-12-22.json`). Chris is asked whether to turn it up at the Dec 25 limit.
- Saves: f\* 0.38 and 0.27 had gone four and a half to five hours without one (`evidence/E0294-save-gaps-2026-12-22.json`).

### L0029 (fast pass, grapenuts), coming down at f\* 0.84 the contacts keep growing to 1.6 times the way up's at Gamma 4.65; saves come up to 2.7 hours apart (ran Dec 21 09:10Z, started by the service: timer)

Session summary: `sessions/2026-12-21-L0029.json`. All ten loops running; all have saved since their restart.

- f\* 0.84 coming down: spring contacts in each expensive cycle grow 1.24 to 1.43 times within each step from Gamma 4.75 to 4.65 and step to step; going up they were flat. Whether the pattern regrows is seen only in the height fields at the Dec 25 limit (`evidence/E0294-step-cycles-084-2026-12-21.json`).
- f\* 0.74 below Gamma 2.1: cost per cycle about doubles each step (1.1 CPU hours at 1.95); the audit miss with springs counted reaches 4e-4 and grows slower than the cost; no energy gains (`evidence/E0294-residual-split-2026-12-21.json`).
- Saves inside a cycle wait for a recorded frame: seven of the eight climbing loops went 1.5 to more than 2.7 hours between saves (`evidence/E0294-save-gaps-2026-12-21.json`).

### L0029 (fast pass, grapenuts), six of ten loops saved past their restart; at f\* 0.84 coming down the swapping wave does not regrow within a step (ran Dec 20 11:11Z, started by the service: fallback timer)

Session summary: `sessions/2026-12-20-L0029-3.json`. Nothing to collect: the Dec 20 limit had been collected at 08:34Z. All ten loops running; f\* 0.84, 0.74, 0.65, 0.57, 0.44 and 0.27 have saved past where they resumed, and the other four are inside their usual 7 to 22 CPU-hour cycle (`evidence/E0294-save-check-2026-12-20-3.json`).

- State corrected for the checker: at f\* 0.84 the way down's swapping part grows within a step at Gamma 4.7 but shrinks at 4.9, as the way up does, so no regrowth shows; a tilt of 0.12 to 0.28 diameters is there both ways (`evidence/E0294-kink-split-084-2026-12-20.json`).

### L0029 (fast pass, grapenuts), at f\* 0.84 the way up's wave between Gamma 5.0 and 4.7 is a weak kink, and coming down only a tilt and a tenth of it remain (ran Dec 20 10:04Z, started by the service for jobs already collected)

Session summary: `sessions/2026-12-20-L0029-2.json`. All ten fourth-round loops running; f\* 0.84, 0.74 and 0.44 already saved past where they resumed.

- f\* 0.84 at Gamma 4.9 and 4.7: going up the box-long wave swaps sides every cycle (0.3 to 0.4 particle diameters); coming down the swapping part is 0.04 to 0.06, with a 0.2 to 0.3 tilt instead, growing about a tenth within a 25-cycle step (`evidence/E0294-kink-split-084-2026-12-20.json`).
- The line's state now gives the way up's loss of pattern by frequency group (checker Dec 20), and the audit's leftover with springs counted (1e-5 to 2.5e-4 against a tolerance of 1e-8) is recorded as a known limit: no claim for grapenuts (D0307).

### L0015 (nudge fast pass): f\* 0.38's restarted Gamma 4.6 cycle passed 300 CPU-hours unfinished; up and down compared step by step (ran Dec 20 09:43Z, started by this line's timer)

Session summary: `sessions/2026-12-20-L0015-2.json`.

- f\* 0.38's restarted second cycle at Gamma 4.6 had 301.1 CPU-hours of its own at 09:32Z and was still unfinished (phase at least
  0.878), so the 300-hour expectation (E0288's first, carried to 0.38) failed for it (`evidence/E0291/f038-300h-20261220b.json`).
- Checker: the unmodified engine with friction ran 288 slow-ramp steps, all below Gamma 4.1, 16 of which stopped; the 185 steps 'on main'
  above 4.5 are all friction-off (`evidence/L0015-main-split-20261220.json`).
- Band variance up against down (`evidence/L0015-updown-variance-057-20261220.json`, `-084-`): same within 0.025 below Gamma 3.3 for
  f\* 0.57 and 0.84; f\* 0.57 keeps a strong pattern going down one step lower (3.7 against 3.75); f\* 0.84 coming down is much weaker
  from 4.0 to 4.45 (0.05-0.15 against 0.29-0.74 going up).
### L0029 (fast pass, grapenuts), coming down at f\* 0.84 the layer stays unpatterned from Gamma 5.05 to 4.7 where the way up was patterned; the box-wide wave is a kink (ran Dec 20 08:34Z, started by the service: the loops' 5-day limit)

Session summary: `sessions/2026-12-20-L0029.json`. All ten loops continued for a fourth 5-day round (to about Dec 25 08:40Z); every stored step surveyed next to the data.

- f\* 0.84 coming down: band variance 0.02 to 0.12 from Gamma 5.05 to 4.7, against 0.15 to 0.63 on the way up; growing back step by step, so lag and a second state are not yet told apart (`evidence/E0294-band-up-down-2026-12-20.json`).
- The box-wide wave at f\* 0.44 (Gamma 4.6, 4.65) and 0.74 (4.65 both ways) flips sign every cycle, 24 of 24 cycle pairs: two halves of the layer swap, a kink (`evidence/E0294-kink-check-2026-12-20.json`).
- f\* 0.74 coming down reached Gamma 2.1; its audit miss (12 percent) is the soft spring contacts' own dissipation, which the referee leaves out; with it counted the residual is at most 2.5e-4 (`evidence/E0294-residual-split-2026-12-20.json`).

### L0029 (fast pass, grapenuts), f\* 0.84 coming down is not dearer than the way up at Gamma 4.7, unlike f\* 0.74 (ran Dec 19 09:29Z, started by this line's timer)

Session summary: `sessions/2026-12-19-L0029.json`. All ten loops running and saving; they run to about Dec 20 08:30Z.

- f\* 0.84 coming down, 24 of 25 cycles into Gamma 4.7: 0.90 to 1.02 times the way up's cost per cycle, 0.91 times the springs and
  0.96 times the collisions; at f\* 0.74 the same step cost 1.21 times (`evidence/E0294-up-down-2026-12-19.json`).
- f\* 0.74 coming down finished 4.55 at 1.58 times the way up, was cheaper again at 4.4 to 4.5 (0.75 to 0.87) and ran down to Gamma 2.5.
- f\* 0.38's fifth cycle at Gamma 4.6 alone took 27 to 72 CPU hours (`evidence/E0294-cycle-cpu-038-2026-12-19.json`). By the limit:
  yes 0.84, 0.57, 0.33; no for the rest (`evidence/E0294-limit-outlook-2026-12-19.json`). CPU in the last seven days 1,679 hours, 16.8 percent.

### L0029 (fast pass, grapenuts), f\* 0.84 coming down is still not dearer than the way up at Gamma 4.75 and 4.7 (ran Dec 18 09:28Z, started by this line's timer)

Session summary: `sessions/2026-12-18-L0029.json`. All ten loops running and saving; they run to about Dec 20 08:30Z.

- f\* 0.84 coming down finished Gamma 4.75 at 0.87 times the way up's cost per cycle; at 4.7 (8 of 25 cycles) it is 0.79 to 1.00
  times, with 0.77 times the springs and 0.84 times the collisions. f\* 0.74 coming down finished 4.6 at 1.79 times and is at 4.55,
  1.61 to 1.76 times (`evidence/E0294-up-down-2026-12-18.json`).
- Correction to the Dec 17 section below (checker): f\* 0.74's first cheaper stretch is 5.1 to 5.3, and springs lead collisions only
  above Gamma 5.05 and below 4.7; from 5.0 to 4.7 the two ratios stay within 0.12 of each other (`evidence/E0294-spring-gap-2026-12-18.json`).
- By the Dec 20 limit: yes 0.84, 0.74, 0.57, 0.33; uncertain 0.30; no 0.65, 0.50, 0.44 (just began 4.7), 0.38, 0.27
  (`evidence/E0294-limit-outlook-2026-12-18.json`). CPU in the last seven days 1,678 hours, 16.8 percent of the week.

### L0029 (fast pass, grapenuts), coming down the cost per cycle follows the soft spring contacts made; f\* 0.84 not yet dearer at Gamma 4.75 (ran Dec 17 09:20Z, started by this line's timer)

Session summary: `sessions/2026-12-17-L0029.json`. All ten loops running and saving; no loop finished a step since Dec 16 except f\* 0.84 (down to 4.75). They run to about Dec 20 08:30Z.

- f\* 0.84 coming down: 0.86 at 4.8, 0.72 to 0.96 times the way up so far at 4.75 (11 of 25 cycles). f\* 0.74 coming down: 1.74 to 1.80
  times the way up at 4.6 (22 cycles). Springs made per cycle track the cost ratio closely, collisions less (at f\* 0.84 Gamma 5.25:
  cost 0.40, springs 0.30, collisions 0.69; at f\* 0.74 Gamma 4.6: cost 1.74 to 1.80, springs 1.73, collisions 1.54)
  (`evidence/E0294-up-down-2026-12-17.json`, which now carries both ratios).
- Correction to the Dec 16 section below: f\* 0.74 has a second cheaper stretch coming down, Gamma 4.75 to 4.85 (0.79 to 0.86), and
  only f\* 0.74 has reached the dearer stretch below 4.75; cost there follows springs made, not collisions.
- By the Dec 20 limit: yes 0.84, 0.74, 0.57, 0.44, 0.33; uncertain 0.30; no 0.65, 0.50, 0.38, 0.27
  (`evidence/E0294-limit-outlook-2026-12-17.json`). CPU in the last seven days 1,678 hours, 16.8 percent of the week.

### L0029 (fast pass, grapenuts), coming down the cost per cycle leaves the way up's in two places: cheaper at Gamma 5.05 to 5.3 (f\* 0.84, 0.74), dearer below 4.75 (f\* 0.74) (ran Dec 16 09:08Z, started by this line's timer)

Session summary: `sessions/2026-12-16-L0029.json`. All ten loops resumed and have saved since; they run to about Dec 20 08:30Z.

- f\* 0.84 coming down ran Gamma 5.3 to 4.85 in a day, at 0.40 to 0.73 times the way up's cost per cycle from 5.3 to 5.05
  and 0.86 to 0.94 from 5.0 to 4.85 (`evidence/E0294-up-down-2026-12-16.json`). Its patterns there wait for the Dec 20 limit.
- f\* 0.74 coming down: 1.21 times the way up at 4.7, 1.38 at 4.65, 1.56 to 1.80 in the running 4.6 step.
- Corrections to the Dec 15 09:27Z section below: both directions at f\* 0.84 drop below the pattern cut-off at the same step,
  5.6, and the strongest wave fits one more time across the box at 5.5 to 5.7 and 5.35 to 5.4 (the same at 5.45),
  not "one box wavelength shorter". CPU actually spent in the last seven days is 1,675 hours, 16.8 percent of the week
  (`evidence/E0294-cpu-week-2026-12-16.json`), not 2,400.

### L0029 (fast pass, grapenuts), coming down at f\* 0.84 the weak pattern is stronger than going up and keeps its higher-Gamma wavelength; Gamma 4.5 layers are weak squares, not flat (ran Dec 15 09:27Z, started by the service for two jobs already collected)

Session summary: `sessions/2026-12-15-L0029-2.json`. No new data: both jobs that started the run were collected at 08:22Z.

- At f\* 0.84 band variance going down is 1.10 to 1.48 times the way up from Gamma 5.75 to 5.35, and the strongest wave
  is one box wavelength shorter at 5.35 to 5.7 (`evidence/E0294-band-up-down-2026-12-15-wavelength.json`); all below
  the pattern cut-off (0.15 square sphere diameters, new term T0131). One seed: followed through 5.3 to 5.05.
- After the turn at 7.0, f\* 0.74 and 0.84 are weaker going down by up to a fifth for about 0.65 in Gamma (likely lag).
- The weekly CPU figure of `program check` sums only experiment outcomes; E0274 and E0294 have none yet. Their
  20 loop jobs used 2,400 CPU hours, all ended Dec 10 or Dec 15 (24 percent of a week's 10,000).

### L0029 (fast pass, grapenuts), all ten loops continued for five more days; at f\* 0.27 and 0.30 the pattern collapsed by Gamma 4.5; coming down at f\* 0.74 the pattern matches the way up (ran Dec 15 08:22Z, started by the service: the loops' 5-day jobs ended)

Session summary: `sessions/2026-12-15-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (redrawn
from `evidence/E0294-survey-2026-12-15.json`; now shows the way down at f\* 0.84 and 0.74).

- Ten continuations run to about Dec 20 08:30Z (`evidence/E0294-submitted-2026-12-15.json`); the limit cost 11.2 CPU
  hours of repeated work over the ten (`evidence/E0294-limit-loss-2026-12-15.json`).
- Band variance going down at f\* 0.74 is 0.97 to 1.02 times the way up from Gamma 5.5 to 4.65
  (`evidence/E0294-band-up-down-2026-12-15.json`); f\* 0.27 fell to 1.5 and 0.30 to 0.05 square sphere diameters at 4.5.
- The energy-audit miss goes with Gamma, not cost (new cost_vs_miss in `tools/l0029_mirror_report.py`); new
  `tools/l0029_limit_outlook.py` prices remaining cycles by kind.
- Next: timer Dec 16 ~08:55Z checks the resumes; continue at the Dec 20 limit.

### L0029 (fast pass, grapenuts), coming down at f\* 0.74 Gamma 4.7 is now dearer than the way up; f\* 0.44 levels at 4.65; worst energy-audit miss 7.4 percent (ran Dec 14 09:37Z, started by this line's timer)

Session summary: `sessions/2026-12-14-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged:
the running jobs' height fields can't be fetched until they end, about Dec 15 08:10Z).

- f\* 0.74 coming down: Gamma 4.7 cost 1.21 times the way up (costly cycles 43 percent more collisions, 18 percent
  more springs); 4.65 has begun at 1.1 to 1.9 times (`evidence/E0294-up-down-2026-12-14.json`).
- f\* 0.44 levelled at Gamma 4.65 (1.06 to 1.07 times 4.6); f\* 0.84 is at 5.25, cheaper every step from 4.95. Others
  2.3 to 3.6 times a step; only 0.38, 0.65 and 0.84 finish their step by Dec 15 (`evidence/E0294-limit-outlook-2026-12-14.json`).
- Worst energy-audit miss 7.4 percent (f\* 0.84, Gamma 4.9), all losses, now read over every step by
  `tools/l0029_mirror_report.py`; `tools/l0029_hold_trend.py` quotes a running step as "at most" where the CPU per
  collision fell. Frozen engine tests: 74 passed.
- Next: at the Dec 15 job end continue, survey (band variance down vs up at 0.74), relabel, redraw.

### L0029 (fast pass, grapenuts), coming down at f\* 0.74 the costly stretch returns at the same Gamma, nearly as dear; running steps now priced as a range (ran Dec 13 09:24Z, started by this line's timer)

Session summary: `sessions/2026-12-13-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged:
the running jobs' height fields can't be fetched until they end, about Dec 15 08:10Z).

- f\* 0.74 coming down: Gamma 4.85, 4.8, 4.75 cost 0.82, 0.79, 0.86 times the way up; now at 4.7. The cheap cycles
  have fewer collisions going down at 43 of 45 steps, so the layer's state differs by direction even where the cost
  matches (`evidence/E0294-up-down-2026-12-13.json`).
- A running step's cost is now a range: newest save (high) to the previous step's CPU per collision (low).
  f\* 0.33 28,000 to 44,000 CPU s a cycle at Gamma 4.55; climb price 3,700 to 93,000 CPU hours
  (`evidence/E0294-climb-price-2026-12-13.json`). f\* 0.84 halved its cost at 4.85; six loops won't finish their step by Dec 15.
- Next: timer Dec 14 ~09:30Z; at the Dec 15 job end survey (band variance down vs up at 0.74), relabel, redraw, continue.

### L0029 (fast pass, grapenuts), coming down at f\* 0.74 the cost per cycle matches the way up at the same Gamma; 0.84 gets cheaper; the slowest loops cost 12 CPU hours a costly cycle (ran Dec 12 09:26Z, started by this line's timer)

Session summary: `sessions/2026-12-12-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged:
the running jobs' height fields can't be fetched until they end, about Dec 15 08:10Z).

- f\* 0.74 turned at Gamma 7.0 and is at 4.85 coming down. Each step down cost within 7 percent of the same Gamma
  on the way up (6.95 to 5.35, 5.05 to 4.9), cheaper only at 5.1 to 5.3 (0.6 to 0.8 times):
  `evidence/E0294-up-down-2026-12-12.json` (new tool `tools/l0029_up_down.py`).
- f\* 0.84 fell at Gamma 4.75 (0.78 times 4.7) after two level steps. Worst energy-audit miss now 6.1 percent
  (0.84, Gamma 4.75, costly cycles), all losses.
- f\* 0.27, 0.30, 0.33 cost about 44,000 to 61,000 CPU s a cycle at Gamma 4.55; they, 0.50 and 0.57 won't finish
  their current step before Dec 15. Climb price 5,000 to 88,000 CPU hours (`evidence/E0294-climb-price-2026-12-12.json`;
  the price no longer counts loops that have turned at 7.0).
- Next: timer Dec 13 ~09:10Z; at the Dec 15 job end survey, relabel (0.27 and 0.30 settled, 0.33 partial), redraw, continue.

### L0029 (fast pass, grapenuts), f\* 0.74 is through the costly stretch and climbs fast; all ten loops save inside a cycle; the rest still slow (ran Dec 11 08:45Z, started by this line's timer)

Session summary: `sessions/2026-12-11-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged: the
height fields of the running jobs can't be fetched until they end, about Dec 15).

- All ten continued loops (E0294) are running and have saved inside a cycle since resuming
  (`evidence/E0294-save-check-2026-12-11.json`).
- f\* 0.74 went from Gamma 4.8 to 6.35 in a day; a cycle's cost fell from about 1,200 CPU s (4.8) to 210 (5.0)
  and 41 (6.3), within 15 percent of every price scenario above 5.9. f\* 0.84 is level for two steps (4.65, 4.7).
- f\* 0.38, 0.44, 0.57, 0.65 still cost 2.5 to 3.5 times more per cycle each step; the rest of the climb prices at
  3,400 to 55,500 CPU hours over six scenarios (`evidence/E0294-climb-price-2026-12-11.json`).
- Checker: "Checkpoint inside a cycle" (shared with L0015) re-defined for both save rules; "Gamma step" no longer
  takes the bare word "step" as another name.

### L0029 (fast pass, grapenuts), eight of ten continued loops already save inside a cycle; the box-wide wave's reading corrected (ran Dec 10 09:06Z, started by the pattern-survey jobs ending)

Session summary: `sessions/2026-12-10-L0029-2.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged).

- All ten continued loops (E0294) are running; eight have saved inside a cycle since resuming. f\* 0.27 and
  0.33 had not after about 45 minutes: a save waits for one of 32 fixed points in a cycle, and in their
  costly cycles one slice passes 20 CPU minutes (`evidence/E0294-resume-check-2026-12-10-0910Z.json`).
- Corrected reading (checker): the box-wide wave grows at f\* 0.44 and 0.74 only; at 0.84 it peaked at
  Gamma 4.5 and is falling; 0.33 carries one (band variance 11 to 14) to Gamma 4.5; the collapses at
  0.27 and 0.33 are read from unfinished Gamma steps.
- The first jobs lost about 47 CPU hours, once, in cycles cut off at their 5-day limit. At f\* 0.33 a
  costly cycle alone costs 19 to 22 CPU hours (9.5 is the mean of a cheap and a costly one).

### L0029 (fast pass, grapenuts), first look at the climb's patterns; the loops continue with saves inside a cycle; f\* 0.74's cost falls three holds in a row (ran Dec 10 08:02Z, started by the loops' jobs ending at the 5-day limit)

Session summary: `sessions/2026-12-10-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (now drawn with data: the first climb, Gamma 3.0 to 4.5-4.8, all ten frequencies).

- All ten first jobs ended at the 5-day limit (E0274, 120 CPU hours each) at Gamma 4.5 to 4.8 and were
  continued with saves inside a cycle every 20 CPU minutes (E0294); the f\* 0.84 job resumed its hold
  at the last whole cycle and saved inside a cycle after 21 CPU minutes (`evidence/E0294-submitted-2026-12-10.json`).
- Patterns on the way up (`evidence/E0274-survey-2026-12-10.json`): band variance grows from Gamma 3.0;
  by 4.5 the layer is nearly flat at f\* 0.38, 0.50, 0.57, 0.65, losing its pattern fast at 0.27 to
  0.33, and carries a growing box-wide undulation at 0.44, 0.74, 0.84 (not yet looked at in the maps).
- f\* 0.74: about 3,600 CPU s a cycle at Gamma 4.6 and 4.65, then 2,750, 1,920, 1,200 at 4.7 to 4.8;
  f\* 0.84 level at 4.65 to 4.7; the others' costly cycles 1.7 to 2.9 times a hold
  (`evidence/E0274-hold-trend-2026-12-10.json`). Rest of the climb 3,100 to 53,700 CPU hours over six
  scenarios.

### L0029 (fast pass, grapenuts), the cost tops out at f* 0.74 (level one step, then falling at Gamma 4.7); the other nine still rise (ran Dec 9 05:48Z, started by this line's timer)

Session summary: `sessions/2026-12-09-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- At f\* 0.74 a cycle cost 3,617, 3,602 and 2,899 CPU s at Gamma 4.6, 4.65 and 4.7 (cheap and costly
  cycles weighted equally): flat for one step, then a fall of a fifth. f\* 0.84 still rises at 4.65
  (1.19 times 4.6, after 1.66 and 3.4); the other eight rise 1.7 to 3.8 times a step
  (`evidence/E0274-hold-trend-2026-12-09.json`).
- Of the scenarios, only the falling ones fit f\* 0.74 at 4.7 (measured 1.04 of predicted; the flat-to-4.95
  and rise-to-4.7 ones 0.81); a sixth, flat through 4.65 then falling, is added (D0300). Rest of the
  climb: about 3,100 / 6,000 / 7,400 / 16,500 / 19,200 / 51,300 CPU hours over the six
  (`evidence/E0274-climb-price-2026-12-09.json`).
- Loops continue with checkpoints inside a cycle at their Dec 10 limit (D0294).

### L0029 (fast pass, grapenuts), at one loop the cost levels off at Gamma 4.6 to 4.65 rather than falling; the others still rise (ran Dec 8 05:34Z, started by this line's timer)

Session summary: `sessions/2026-12-08-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- The ten loops (E0274) are at Gamma 4.5 to 4.65. At f* 0.74 a cycle at 4.65 costs about what it did at
  4.6 (a flat top); f* 0.84 has one cycle at 4.65; the other eight are still rising, some faster than any
  priced case (`evidence/E0274-cases-2026-12-08.json`).
- The rest of the climb is priced in five scenarios, about 2,600 to 39,600 CPU hours, with the checker's
  peak-at-4.6 cases added (`evidence/E0274-climb-price-2026-12-08.json`).
- Loops continue with checkpoints inside a cycle at their Dec 10 limit (D0294).

### L0029 (fast pass, grapenuts), the loops are still getting dearer at Gamma 4.6; checkpoints inside a cycle are ready (ran Dec 7 05:11Z, started by this line's timer)

Session summary: `sessions/2026-12-07-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- The ten loops (E0274) are at Gamma 4.45 to 4.6, about one step further in a day; a cycle costs 1 to
  2.6 CPU hours and is still rising at 4.6. The rest of the climb is priced as a range, about 1,900
  to 30,000 CPU hours by where the cost peaks (`evidence/E0274-climb-price-2026-12-07.json`).
- Checkpoints inside a cycle built on a grapenuts branch and tested exact over seven resumes
  (E0286, `evidence/E0286-results.json`); the loops are continued with them at their Dec 10 limit (D0294).
- Asked Chris whether to keep 25-cycle holds through the slow stretch (default: keep).

### L0029 (fast pass, grapenuts), all seven paper points done: the paper's period at seven, its pattern at five; the loops' slowdown is soft contacts (ran Dec 6 14:43Z, started by a finished job)

Session summary: `sessions/2026-12-06-L0029-3.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- The last paper point (Gamma 5.0 f* 0.44, E0272) gives a flat surface with the whole layer
  repeating every two cycles, as the paper. E0272 supported: period at all seven points, pattern
  at five, the two square points not clearly square; audit misses 1.6 to 5.2% by point, all losses
  (`evidence/E0272-results.json`, `evidence/E0272-patterns.png`).
- The ten loops (E0274) are at Gamma 4.45 to 4.55. The slowdown there is grapenuts' soft spring
  contacts: tens to hundreds of millions a costly cycle against 0.1 to 3 million at 4.3 to 4.4
  (`evidence/E0274-soft-contacts-2026-12-06.json`). Costliest cycle about 5.4 CPU hours, so
  checkpoints inside a cycle are due before the loops are continued at their limit, about Dec 10 (D0292).

### L0029 (fast pass, grapenuts), the loops slowed sharply near Gamma 4.5; the checker's review answered (ran Dec 6 08:09Z, started by this line's timer)

Session summary: `sessions/2026-12-06-L0029-2.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- All ten loops (E0274) are near Gamma 4.5 on the first climb, 28 to 31 holds done. There a cycle
  costs about 700 to 3,600 CPU seconds, 5 to 80 times what the price assumed, the costly cycles
  every other one and growing; a hold now takes 5 to 25 hours (`evidence/E0274-progress-2026-12-06.json`).
- The last paper point (E0272, Gamma 5.0 f* 0.44) is at cycle 152 of 200, about 9 hours left;
  worst audit residual 5.2%, all large ones in odd cycles, no gains.
- Checker answered: the flat-layer audit misses (1 to 7%, rising cycle on cycle, at Gamma 1.7 and
  2.2) are in `evidence/E0273-audit-residuals.json` and the line state; checkpoints inside a cycle
  before the loops go below Gamma 2.3, or the loops wait there (D0289); the pilot's cost ratios
  corrected (D0290); the square check now runs in the project environment.

### L0029 (fast pass, grapenuts), the cost pilot is finished: the nearly flat layer costs about twice what was priced (ran Dec 6 05:13Z, started by two finished jobs)

Session summary: `sessions/2026-12-06-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- The two Gamma 1.7 cost-pilot runs (E0273) ended at their 1-day limit: 45,000 CPU s for one cycle
  at f* 0.27, and about 27,600 s for the third (still rising) at 0.44. The pilot's prediction
  (Gamma 1.7 at least five times Gamma 4.0) holds: 54 to 680 times.
- Repriced: the ten loops at least about 15,000 CPU hours (was 8,500), about 13,000 of it below
  Gamma 2.3; a loop at f* 0.27 to 0.33 at least 113 days on one core (`evidence/E0273-results.json`).
  The holds from Gamma 2.3 up are unchanged, about 2,000 CPU hours.
- The ten loops (E0274) are 28 to 31 holds in, near Gamma 4.4 to 4.55 on the first climb. The last
  paper point (Gamma 5.0) is at cycle 134 of 200.

### L0029 (fast pass, grapenuts), two more paper points: the paper's period at both, its squares not clearly (ran Dec 5 12:41Z, started by a finished job)

Session summary: `sessions/2026-12-05-L0029-3.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- Paper points Gamma 3.0, f* 0.27 and Gamma 5.79, f* 0.47 (E0272) finished. They repeat every two and
  every four cycles, the paper's periods, but the paper's squares are not clear at either: large
  cells, and stripes with a weaker cross modulation, with two to three wavelengths in the box
  (`evidence/E0272-patterns.png`, `evidence/E0272-interim-2026-12-05-1245Z.json`). Six of seven
  points done: period matches at all six, pattern at four. Gamma 5.0 needs about two more days.
- The ten loops (E0274) are 5 to 25 holds in. The total price is a minimum (at least about 8,500 CPU hours).

### L0029 (fast pass, grapenuts), the Gamma 4.0 paper point matches the paper; the loop-order decision corrected (ran Dec 5 08:55Z, started by a finished job)

Session summary: `sessions/2026-12-05-L0029-2.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop finished yet).

- Paper point Gamma 4.0, f* 0.38 (E0272) finished: hexagons repeating every two cycles, alternating
  between raised spots and a raised network, the paper's (c) and (d). Four of seven points now
  match (`evidence/E0272-patterns.png`, `evidence/E0272-interim-2026-12-05-0900Z.json`); the
  correlations are computed by the committed `tools/l0029_paper_points.py --stats`.
- Correction to the loop order (D0282): this pass climbs from Gamma 3.0 to 7.0 from a fresh layer,
  unlike every earlier pass (the nudge pass went down first); that climb will be marked so.
- The ten loops (E0274) are one to four holds in. Low-frequency prices are minimums.

### L0029 (fast pass, grapenuts), the ten loops are priced and running, patterned range first; three paper points match the paper (ran Dec 5 07:49Z, started by finished jobs)

Session summary: `sessions/2026-12-05-L0029.json`. Pinned: `lines/L0029/pinned/the-current-phase-diagram.svg` (unchanged; no loop data yet).

- Price of the ten loops from the cost pilot and the paper-point runs
  (`evidence/E0273-price-2026-12-05.json`): about 8,500 CPU hours, about 6,500 of them in the
  holds below Gamma 2.3, where the layer is nearly flat and grapenuts costs 1,000 to 13,000 CPU
  seconds a cycle (Gamma 3 and up: 30 to 150, and about 500 at Gamma 5, f* 0.44). One loop is one
  core: 9 days (f* 0.65 to 0.84) to 55 days (0.27 to 0.33) of wall time.
- The ten loops (E0274) were submitted on Hatteras, cheapest first, each running the fast pass's
  213 holds in the order Gamma 3.0 up to 7.0, down to 1.7, up to 3.0 (D0280), so both branches
  of the patterned range arrive in 2 to 13 days and the slow flat-layer holds come last.
- Paper points (E0272): Gamma 3.0 f* 0.44 gives stripes repeating every 2 cycles; 6.0 / 0.84
  stripes every 4 cycles; 7.0 / 0.75 hexagons every 4 cycles, each as the paper's Figure 1 says
  (`evidence/E0272-patterns.png`). Four points are still running.

### L0029 (fast pass, grapenuts), first run: paper-point runs and a cost pilot submitted; the loops wait for the price (ran Dec 5 03:49Z, started by Chris)

- Line opened by Chris on Dec 4: the fast pass (ten frequencies, Gamma 1.7 to 7.0 and back in
  steps of 0.05, 25 cycles a step, 60,000 spheres) with grapenuts at L0020's final setting
  (spring stiffness 1e10, 20 kicks per contact time), and the patterns at the seven simulated
  points of the 1998 paper's Figure 1.
- New wrapper `tools/gn_field_recorder.py` lets the existing ramp tool drive grapenuts and store
  height fields (D0278); a 2,400-sphere test completed three short steps.
- Seven paper-point runs (E0272, 200 cycles each from a fresh start, D0277) are running on
  Hatteras.
- Cost pilot (E0273, 15 four-cycle runs) is running. Near the flat layer grapenuts is dear: at
  Gamma 1.7 and 2.2, f* 0.27 and 0.44, no run had finished its first cycle after about 20
  minutes; above Gamma 4 the first cycles cost 20 to 80 CPU seconds, but L0020's settled runs
  show Gamma 5 at 524 to 789, so short fresh starts understate the settled cost there.
- The ten loops are not submitted yet: they are priced from the pilot first.

### L0028 (inelastic collapse), both continued 3D runs finished 200 cycles: every slow stretch ended before lift-off under both laws; the linear law raises horizontal energy 58% there (ran Dec 8 19:34Z, started by the end of job 168263)

Session summary: `sessions/2026-12-08-L0028.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Continued 3D runs (E0275; outcome written, `evidence/E0275-results.json`, data A1043): in the one
  3D layer (Gamma 5, f* 0.44, one seed) every slow stretch ended before lift-off, eleven under the
  paper's law and eight under the linear law, the closest 0.044 of a cycle before it; one slowed by
  about 40% and still ended. They are finite stalls, not collapses, but took about three quarters
  (paper's law) and two thirds (linear law) of each run's CPU.
- Settled bulk over cycles 61-200 (D0299): the linear law gives 58% more horizontal kinetic energy
  (18 standard errors), a centre of mass 1.3% higher and a layer 2.9% thicker than the paper's law.
- No job in flight, no timer. Next: the three-ball cut-out, then a capture rule (default while the
  capture-or-plate-friction question is open).

### L0028 (inelastic collapse), the paper's-law 3D run's cycle-161 stretch also ended before lift-off; 172 of 200 cycles done (ran Dec 7 20:55Z, started by the timer)

Session summary: `sessions/2026-12-07-L0028.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Continued 3D runs (E0275, job 168263; `evidence/E0275-interim-3.json`), cycles counted from 1:
  the paper's-law stretch of cycle 161 ended at phase 0.965, before lift-off (1.032), after 20
  billion events and 18 CPU hours, at a flat rate. Cycle 169's stretch also ended. The run is at 172
  of 200 cycles, inside a stretch from phase 0.948 that is already moving fast.
- So far every slow stretch of the one 3D layer (Gamma 5, f* 0.44, one seed) ended before lift-off,
  under both laws. The job is kept until the run finishes or hits its limit (D0293); no timer set.

### L0028 (inelastic collapse), both 3D slow stretches ended before lift-off (finite stalls); the linear-law 3D run finished 200 cycles (ran Dec 6 20:37Z, started by the timer)

Session summary: `sessions/2026-12-06-L0028.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Continued 3D runs (E0275, job 168263; `evidence/E0275-interim-2.json`): the linear-law stretch
  ended at phase 0.938 after 19 billion events and 15 CPU hours, the paper's-law stretch at phase
  0.870 after 29 billion events and 26 CPU hours, both well before lift-off (1.032), and both sped
  up before ending (time per 5 CPU minutes 3.0 and 1.6 times higher in the last third than the
  first). Finite stalls, not collapses.
- The linear-law run then finished 200 cycles (Dec 6 05:09Z), energy audit clean. The paper's-law
  run is at cycle 160, in a new slow stretch from phase 0.923. The job is kept until it finishes or
  hits its limit (D0293, replacing the Dec 7 cancel condition of D0285). Timer: Dec 7 20:42Z.

### L0028 (inelastic collapse), the 3D slow stretches advance at a steady rate (finite stalls, not collapses) but too slowly to end inside the job's limit (ran Dec 5 20:24Z, started by the timer)

Session summary: `sessions/2026-12-05-L0028-2.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Continued 3D runs (E0275, job 168263), 8 CPU hours into each slow stretch: simulated time advances
  steadily. Linear law about 2e-4 time units per 5 CPU minutes, the last third 7% faster than the
  first; paper's law about 4.6e-4, the last third 4% slower. Neither crowds towards a fixed time.
- At those rates neither pile reaches the plate's lift-off phase before the 5-day limit (about 200
  more CPU hours each), and the referee saves no checkpoint inside a slow stretch. Kept running,
  re-read daily, cancelled at the Dec 7 read if the rates don't change (D0285). Timer: Dec 6 20:28Z.

### L0028 (inelastic collapse), linear-law test cases collected: the 2D test layers finish with the bulk within 2%, both 3D runs stuck in one slow stretch at the 24-hour limit and now continued (ran Dec 5 12:08Z, started by the job's end)

Session summary: `sessions/2026-12-05-L0028.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Linear-law test cases (E0268, Hatteras job 168077, ended at its 24-hour limit, 240 CPU hours):
  the linear law finishes all three 2D test layers at about 0.04 CPU s per cycle, with no collision
  slower than 1e-8; the paper's law freezes one (cycle 96) and grinds through 9.9 billion collisions
  on another. Depth 10 stops on an overlap under both laws (cycle 9 linear, 3 paper's). In 3D both
  runs were stuck in one slow stretch for the job's last 12 to 17 CPU hours (linear in cycle 163,
  paper's in cycle 53). Settled bulk where both ran: within 2% on the test layers; in 3D (30 cycles)
  centre of mass 1.6% and kinetic energy 5.3% higher under the linear law.
- The two 3D runs continue from their checkpoints (E0275, job 168263, 2 CPUs, 5-day limit) with a
  log of simulated time against events, to tell a long finite stall from a collapse. A timer starts
  the line about 20:20Z Dec 5 to read it.
- The plate-friction finding is still for two-ball cut-outs only; the three-ball calculation is next.

### L0028 (inelastic collapse), the linear law spares a test layer two five-billion-collision slow stretches; the plate-friction-off pairs all reach lift-off (ran Dec 5 00:06Z, started by the timer)

Session summary: `sessions/2026-12-04-L0028-3.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Linear-law test cases on Hatteras (E0268, job 168077, still running; second interim read): on
  the f* 0.3 seed 2 test layer the paper's law finished 200 cycles only through two slow stretches
  of about five billion collisions each (99.9% slower than 1e-8); the linear law needed four
  million collisions in all. In 3D, after 12 CPU hours each, the linear law is at cycle 162 and the
  paper's law at cycle 52, both with about 99% of collisions slower than 1e-8. The job's end
  (about 12:00Z Dec 5) starts the line.
- Plate friction off (E0271, answering the checker): the NaN in three runs was the calculation
  tool taking an infinite step once no collision was left; fixed, all four reach lift-off without
  collapse. Plate friction is needed for the two-ball collapse; how it causes it is not yet worked
  out. The question to Chris was corrected to name the plate's friction.

### L0028 (inelastic collapse), the tilted pairs' collapse is driven by friction at the plate, not between the balls; the linear law finishes the 2D test layers but not the thick layers (ran Dec 4 18:12Z, started by the timer)

Session summary: `sessions/2026-12-04-L0028-2.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Which friction (E0269, answering the checker): in the two-ball cut-outs, switching friction off
  only between the two balls leaves the collapse in place (about 1 to 4% slower per pair
  collision, ending well before lift-off); switching it off only at the plate removes it (the top
  ball slides down the bottom one). The earlier "friction at the tilted contact" was wrong.
- Linear-law test cases on Hatteras (E0268, job 168077, still running; interim): the linear law
  finishes 200 cycles on all three 2D test layers (the paper's law freezes on f* 0.3 seed 1);
  at depth 10 both laws stop on an overlap (linear in cycle 9, paper in cycle 3); the 3D runs
  and f* 0.3 seed 2 under the paper's law are still going. A timer collects them.

### L0028 (inelastic collapse), the tilted pairs collapse under either restitution law, through friction; the nudge holds a lone ball where Chris estimated, a ball under a ball 50 times lower (ran Dec 4 11:09Z, started by Chris)

Session summary: `sessions/2026-12-04-L0028.json`. Pinned: `lines/L0028/pinned/what-happens.md` (rewritten).

- Two balls, exact (E0265): a vertical stack collapses under the paper's law and reaches lift-off
  after a finite number of collisions under the linear law (1 - e = 0.3 u). The real stalled
  pairs, tilted about 30 degrees, collapse under both laws: friction at the tilted contact makes
  each pair collision come back about 4% slower and sooner, ending 0.8 to 1.4 time units before
  lift-off; with friction off there is no collapse.
- Linear law in the harder test cases (E0266, local and partial): the law acts from the first
  cycle; two test layers finish 200 cycles, three of five cases were still in slow stretches when
  stopped (2-CPU worker). The full runs are on Hatteras (E0268, job 168077).
- Nudge (E0267): a lone ball settles at the speed where the nudge's energy per hit balances the
  loss (about 4e-6, within 10% of Chris's estimate); a ball under a ball settles at about 9e-8
  with about ten million plate events per time unit, and still finishes the cycle.

### L0028 (inelastic collapse), a lone ball stalls too once slow enough; two stacked balls collapse in exact arithmetic, twice as fast as one (ran Dec 4 03:33Z, started by Chris)

Session summary: `sessions/2026-12-03-L0028-2.json`. Pinned: `lines/L0028/pinned/what-happens.md` (updated).

- Lone-ball threshold (E0256): ball 68 alone finishes the cycle from impact speeds down to 1.2e-5
  and stalls both engines from 3.8e-6 and slower, exactly where the exact model brings it to rest
  inside the run. The pile above is what gets the bottom ball there within one cycle.
- Two balls stacked vertically on the plate also come to rest in finite time in exact arithmetic,
  about twice as fast as one ball; from the squeezed states the engines froze 0.002 to 0.005 time
  units before the exact pair would have rested (vertical stack only; the oblique pair is next).
- Plate collisions in the engine are exactly elastic below about 2e-9 (the elastic floor), not
  1e-10 as said before. Main's root choices, now a committed patch, reproduce main exactly.
- The stuck-ball capture acts on the lone ball as intended (one capture, the cycle finishes); the
  test layers' engine breaks on a lone ball below about 1e-7, before a lower capture speed is met.

### L0028 (inelastic collapse), the "single ball collapsing on the plate" is the bottom ball of a pile; the paper's e still collapses in finite time (ran Dec 4 00:59Z, started by Chris)

Session summary: `sessions/2026-12-03-L0028.json`. Pinned: `lines/L0028/pinned/what-happens.md`,
`lines/L0028/pinned/sequence.svg`.

- One ball alone on the plate (E0254): in both stalled runs (method off; stationary walls f* 0.3
  seed 2, shaken box f* 0.3 seed 1) the stalled ball is the bottom of a resting pile, hit by the
  plate and the balls above until its speed is 5e-14. Time freezes while a ball still rests on it.
- Alone, from its earlier states, the ball never stalls in either engine and matches an exact
  calculation. Two balls (it and one ball on it) are the smallest simulation that stalls.
- The restitution in both engines is the paper's e = 1 - 0.3 u^0.75 below u = 1 (e goes to 1),
  measured to round-off. It still gives finite-time inelastic collapse of a ball pressed on the
  plate, in exact arithmetic too, because 1 - e falls more slowly than u.
- The final frozen instant is round-off. The method-off engine of the test layers books a plate
  touch shorter than 2e-14 at the same instant (zero-gap booking); main's engine grinds and gains
  energy instead. Patching main's choice in gives main's result exactly.
- Next: an exact calculation for two balls; the error of capturing a ball onto the plate below a
  small speed, against the exact collapse.

### L0027 (Box, not piston), stationary walls also stall at walls; "the box moves stalls to the walls" not shown (ran Dec 3 22:12Z, started by the service for its timer)

Session summary: `sessions/2026-12-03-L0027-3.json`. The timer had nothing to collect; the run answered the checker's challenge.

- Where the stationary-wall runs stopped (E0251): replaying the twelve runs of E0246 (overlap
  stops reproduced exactly), two of six stationary-wall stops and four of six box stops involve a
  side wall (one of the two borderline, 0.98 diameters). The two settings agree in two of six
  pairs, so the box is not shown to move the stalls to the walls. Pinned table updated.
- Opened blocker B0018: how to repair a schema-invalid record once the service has committed it
  (the previous run edited D0249 and D0250 in place, against Chris's ruling on B0012).

### L0027 (Box, not piston), the shaken box does not resolve the stalls (ran Dec 3 20:00Z, started by the service for repair)

Session summary: `sessions/2026-12-03-L0027-2.json`. The line's first run (Dec 3, ~19:00Z) ran out of usage before it could summarize. This run fixed its two invalid decision records (D0255) and finished the work.

- Shaken box against piston on the three 2D test layers (E0246): side walls moving with the
  plate (a switch on the rolling-contact code, branch `method/box`) stop the runs as early as
  stationary walls, or earlier. Method on: 0.84, 0.82, 0.93 of the first cycle against 0.80,
  0.92, 0.99. Method off: 0.90, 0.94, 10.98 cycles against 18.97, 4.98, 50.98.
- Four of six box stops are stacks or corner piles against a side wall moving with the plate.
  Pinned: `lines/L0027/pinned/box-vs-piston.md`. Asked Chris whether to close the line.
### L0026 (periodic sides), removing the walls doesn't help: no layer past the first cycle, stops mostly away from walls (ran Dec 3 19:54Z, repair run started by the service)

Session summary: `sessions/2026-12-03-L0026-2.json`. The line's first run stopped on the usage
limit after registering its experiments; this run finished the work.

- Periodic sides in x are in the rolling-contact engine (branch `method/roll-periodic`). A walled
  box runs exactly as before, event for event (E0247).
- Method on: periodic sides take the three L0023 test layers to 0.879, 0.961 and 0.981 cycles
  against 0.801, 0.921 and 0.993 with walls (E0249, E0248). Method off: periodic sides end earlier
  in all three (1.0 against 19.0 cycles; stalls at 4.0 and 6.1 against a stall at 5.0 and 51.0).
- Most stops are not at a wall; only the f* 0.3 seed 1 same-instant loop sits at a wall.
- The stop report's full overlap check is evaluated at the search's look-ahead time, so it can
  show overlaps that never existed (E0250): a 6e-6 "overlap" in one periodic stop was that.
- Asked Chris whether to close the line.

### L0026 (periodic sides), timer run: nothing pending (ran Dec 3 21:42Z, started by the service)

Session summary: `sessions/2026-12-03-L0026-3.json`. The timer's work had been done by the
19:54Z run; nothing was run. Still waiting on Chris about closing the line.

### L0026 (periodic sides), the overlap stops were engine bugs; four fixed, runs in flight (ran Dec 4 00:45Z, started by Chris)

Session summary: `sessions/2026-12-03-L0026-4.json`. Chris: "Overlap stop is a bug. Fix it."

- No overlap stop of the test layers was a missed collision (E0252): held contacts carried their
  rounding to the limit; searches for balls riding the plate stepped past the limit; a ball
  touching the plate in tiny steps drifted sideways by rounding (E0253); and, possibly only
  through a bug of mine since fixed, a ball rolling on a free ball was not predicted again
  when the free ball collided.
- Fixes on `method/roll-periodic` (walls and periodic sides alike): compensated advance,
  carried overlap (pairs and plate), search overshoot booked by bisection, carried balls
  predicted again (D0257, D0258). Tests unchanged.
- Interim (E0255): method off, the walled layers are at 351 to 401 cycles (before: 19, a
  stall at 5, 51); method on, periodic f* 0.4 is past its first cycle. Twelve runs still
  going; a wake timer collects them.
- The checker's 0.1 energy gain is unbooked work on balls in lasting states; the audit
  closes to 1e-13 with it (`evidence/E0248-energy-leftover.json`).

### L0019 (ride method), repair only: program check passes again (ran Dec 4 21:50Z, started by the service to repair)

Session summary: `sessions/2026-12-04-L0019.json`. No new instruction.

- The committed decision with a one-word alternative (D0246) now passes, because the
  schema accepts short alternatives; nothing was edited, and B0017 is resolved.
- The check's last failure, open blockers not listed in a Dec 4 summary, is fixed by this
  run's summary, which lists B0016 (the Mac is still not a host, so the C baselines wait).
- Next run resumes the line: find where merging riding groups on any slow touch (v2.9)
  makes energy.

### L0019 (ride method), wedged capture falsified; wide box inconclusive; merging on any touch makes energy; stopped on a failing check (ran Dec 4 03:37Z, started by the service to repair)

Session summary: `sessions/2026-12-03-L0019-5.json`. No new instruction.

- The previous run (Dec 3 18:36Z) registered the C baselines on Chris's Mac (E0245), which
  can't be submitted until the Mac is a host (B0016), and then hit its usage limit.
- Wedged capture (ride v2.6) is falsified: 2 of 5 local Gamma 5 conditions complete,
  against 3 of 5 for cluster bounce; on-top threshold 0.25 or 0.75 no better (E0237).
- Wide box: all six unmodified seeds stopped in the first landing; inconclusive (E0236).
- Merging riding groups on any slow touch (v2.9) gets past every earlier freeze point at
  Gamma 5 f* 0.3 depth 10 but makes energy in cycles with many merges (E0242).
- program check fails on a decision that run committed (D0246, one alternative written as
  'Both'); under Chris's ruling it is not edited (B0017), so the line stops after
  collecting until Chris decides.
### L0026 (periodic sides), fix holds on the cluster: no overlap stops, all stalls; the carry does the work but grew to 2.5e-12 once (ran Dec 4 05:12Z, timer run started by the service)

Session summary: `sessions/2026-12-04-L0026.json`. No new instruction; collected the twelve runs.

- The local runs left by the 00:45Z run had died unfinished, without a final record (E0255,
  abandoned), so the twelve runs were rerun on hatteras (E0258, D0267).
- With the fix, none of the twelve runs ends on an overlap stop. All stall: method on in or just
  after the first cycle; method off the walled layers at 45 to 480 cycles, the periodic ones at
  1 to 4. The checker was right that the earlier "still going" walled runs were stalls.
- Carried overlap switched off, everything else kept (E0261): all six method-on runs stop on
  round-off overlaps again within the first cycle; the method-off runs end exactly as with it.
- E0258 is falsified on its second condition: walls f* 0.4 seed 1 with the method on carried
  an overlap of 2.5e-12, at least 140 times one round-off limit. Chris's question on the
  carry stays open.

### L0026 (periodic sides), the stalls are the same contacts as the stops (method on) and a ball resting on the plate (method off) (ran Dec 4 06:44Z, started by the service for finished jobs)

Session summary: `sessions/2026-12-04-L0026-2.json`. The three finished jobs had already been
collected; the run answered the checker's review of the 05:12Z run.

- Method on: the stall of walls f* 0.3 seed 2 repeats events of balls 37, 38 and 41; without the
  carried overlap the same run stops on 37 and 38 at the same instant (E0263). The carry turns
  each stop into a stall at the same contacts.
- Method off: the stall of walls f* 0.4 seed 1 at cycle 45 is one ball resting on the plate at the
  plate's speed, its touch predicted and skipped about a million times (E0264).
- Blocker B0019 (local background jobs die with the run). Its first record has a kind the schema
  rejects, so program check fails; left unedited per Chris's ruling, blocker B0020 asks Chris.

### L0026 (periodic sides), repair run: the failing check needs an edit Chris's ruling forbids (ran Dec 4 07:49Z, started by the service for repair)

Session summary: `sessions/2026-12-04-L0026-3.json`. No instruction. program check fails only on
the first record of blocker B0019 (kind 'infrastructure'). Fixing it means editing a committed
record, which Chris's Dec 3 ruling forbids, so it was left. Blocker B0020 asks Chris to make or allow
the edit. Nothing else was done.

### L0019 (ride method), wide box can't start without the method; wedged capture and narrow group merges freeze earlier (ran Dec 3 16:52Z, started by Chris)

Session summary: `sessions/2026-12-03-L0019-3.json`. Followed Chris's Dec 3 line instruction.

- Wide box (500 diameters, 5000 spheres, Gamma 3.5 f* 0.3 depth 10; E0236): the
  unmodified engine fails on the layer's first landing. Five of six seeds stopped in
  cycle 1 or 2 (four on overlapping spheres, one on frozen time), and the sixth is still
  crawling in cycle 0. So there is no seed comparison and no wide-box baseline (items 1
  and 2 not answered). I asked Chris how to get a wide-box baseline.
- Wedged capture (ride v2.6; E0237, local): it doesn't remove the Gamma 5 freezes. It froze
  earlier than cluster bounce at f* 0.3 depth 10 (cycle 11 against 51) and f* 0.5 depth 10
  (41 against 43), and completed f* 0.3 depths 5 and 15. The on-top threshold at 0.25
  gives the same picture so far; the 0.75 runs and f* 0.5 depth 15 are still running.
- Merging riding groups that touch (E0239, E0240): each narrower rule freezes in a larger
  locked loop of groups. Merging on any slow touch (v2.9, E0242): its local trace completed 120 cycles
  with no freeze, the first version to do so there; audited Gamma 5 runs follow.
- B0012 closed per Chris's ruling. Two duplicate artifact records made by a git merge
  were removed so program check passes (D0243, disclosed).
### L0025 (collision sticker): two overlap stops were false reports from a search; cause found and repaired (ran Dec 6 00:36Z, started by the service for a timer)

Session summary: `sessions/2026-12-05-L0025-2.json`. No new instruction; the timer had
nothing left to collect, and the run answered the checker's first finding of the Dec 5 review.

- Two stops of the sticker alone on one cluster node (f* 0.4; 325 cycles at box width 20,
  1,228 at width 20.5) were reports of an overlap that was not in the layer. The search for
  the next touch of a ball stuck to the plate took a fixed step of about 1e-7 from a pair
  resting within round-off, passed its next touch and found it 2.4 times the round-off
  limit deep (E0283). A different fault from the Dec 3 one.
- Repaired on `method/sticker` (D0288): the search steps only as far as cannot reach the
  limit. Neither report occurs any more. No run gets longer: width 20 now stalls in the
  next cycle (not traced), width 20.5 ends after 886 cycles on a real overlap; the other
  four layers are unchanged (E0283).
- The stops reproduce only on node compute-6-1; locally and on compute-13-1 the same runs
  end elsewhere on real overlaps (E0281, E0282).
- The rolling-contact code of L0023 has the same two search functions, unrepaired.

### L0025 (collision sticker): group freeze built; it acts but the layers stop in the same places (ran Dec 5 21:46Z, started by Chris)

Session summary: `sessions/2026-12-05-L0025.json`. Instruction:
`lines/L0025/instruction.md` (Chris, Dec 5 16:41). Algorithm and special cases:
`lines/L0025/pinned/always-show-a-brief-version-of-the-current-algorithm.md`.

- The group freeze (a chattering group that touches the plate moves with the plate) is
  built as a switched trial rule, the group chosen at the collision as every free ball
  joined through contacts in a burst (D0286). Four meanings of "touches the plate" were
  tried (E0277, E0278, pilot of E0280).
- It acts (groups of up to 31 balls), and the stalls of the two f* 0.3 layers at box width
  20 are gone, but those layers now stop in the same cycles (18 and 11) on the round-off
  overlap check. Without a CPU cap on one cluster node (E0279, E0280) the sticker alone
  completes 18, 11, 325; 297, 49, 1,228 cycles and the group freeze 18, 11, 153; 59, 244,
  1,044: one layer gains, three lose.
- Reason: most chattering groups are not on the plate when found. The traced one is a chain
  of five free balls wedged against a side wall, its bottom ball 1e-5 diameters above the
  plate or on it with 3 plate collisions in its burst. It has no lasting state.
- Freezing any group wherever it is was rejected (thousands of groups frozen that touched
  neither the plate nor a stuck or frozen ball; overlaps 4.7 and 9.4 times the round-off limit).
- The same layer and rule on two cluster nodes differ by round-off from the first cycle
  and stop after 2 against more than 431 cycles: single-layer cycle counts cannot rank
  rules (D0287: many seeds from now on).
- The pod this run got has 2 cores, not the 40 it reports (B0022); the uncapped runs went
  to Hatteras and finished there (E0279, E0280).

### L0025 (collision sticker): overlaps traced, e = 0 for chattering free balls tried (ran Dec 4 03:40Z, started by the service)

Session summary: `sessions/2026-12-03-L0025-4.json`. Instruction:
`lines/L0025/instruction.md` (Chris, Dec 3 13:22 and 13:23). An earlier run on
the same entries was cut off by a usage limit; this one finished its two
experiments.

- The deep overlaps at stops were not in the layer (E0243,
  `evidence/E0243-results.json`): a search against a stuck ball ran past the
  moment that ball stops dead and reported an overlap on a path the ball does
  not take; the stored scan was made at that later time. Repaired with the
  rolling-contact line's own fix; every overlap stop is now 0.63 to 1.14
  times the round-off limit deep at the layer's present time. The rest-speed
  setting on this branch then reproduces the rolling-contact line's figures.
- Making the last collision of two chattering free balls e = 0 does not help
  (E0244, `evidence/E0244-results.json`): no layer gets further, three get
  much less far (50, 82, 50 cycles against 509, 678, 435). Every ball in the
  jammed row has two chattering neighbours, so each e = 0 collision hands
  half its approach to the other contact. The floor collision Chris asked
  about is predicted for each ball and never reached.
- N-body chatter: the jam is one group of 20 balls touching both walls and
  the plate. Resolving the group at one instant with e = 0 ends the cascade
  but gives no lasting state; with the propped-ball freeze added one layer of
  six runs longer than the sticker alone (910 cycles against 435) and three
  shorter (E0257, `evidence/E0257-results.json`).

### L0025 (collision sticker), first run (ran Dec 3 16:55Z, started by the service for Start)

Session summary: `sessions/2026-12-03-L0025-2.json`. Instruction:
`lines/L0025/instruction.md` (Chris, Dec 3 09:15). Algorithm and special cases:
`lines/L0025/pinned/always-show-a-brief-version-of-the-current-algorithm.md`.

- The collision sticker is on branch `method/sticker`, made from the
  rolling-contact code. A contact is lasting when a collision is number 8 or
  more of its burst (collisions of one contact, each within 1e-7 of a drive
  period of the one before); what the ball then does is the rolling-contact
  code unchanged.
- Collision rate separates at that setting and not at long gaps (E0234,
  `evidence/E0234-results.json`): no contact reaches burst number 8 in any
  complete cycle with no contact method; thousands do where a layer stops.
- The three 2D test layers complete 18, 12 and 509 cycles (rest-speed rule
  on the same code: none; no method: 18, 4, 50) and all still stop (E0235,
  `evidence/E0235-results.json`).
- Every stop is the bottom row jammed from wall to wall, its contacts
  chattering between free balls, for which the method has no rule
  (`lines/L0025/pinned/wall-to-wall-row.svg`). At box width 20.5 the layers
  run 678, 49 and 435 cycles and stop on a row of 16 balls the same way
  (E0238, `evidence/E0238-results.json`).
- A probe that freezes a free ball propped between two chattering contacts
  looped and once overlapped by 2.4e-10; it is switched off (E0241,
  `evidence/E0241-results.json`).

### L0019 (ride method), fallback timer, nothing to collect; Wave-4 wording narrowed (ran Dec 3 10:05Z, started by the service for a timer)

Session summary: `sessions/2026-12-03-L0019-2.json`. No new instruction.

- The fallback timer was for collecting the cluster-bounce grid jobs on
  Hatteras (E0223) and the local Gamma 5 runs (E0222); both were collected
  on Dec 2. No jobs in flight, no timers left.
- Correction to the section below: the unmodified run restarted from cycle
  10 (E0225) settles at the Wave-4 state's energy level (horizontal kinetic
  energy 1.25 to 1.32); its number of waves was not counted, so it is not
  shown to be the Wave-4 state. The same holds for version 2's long-lasting
  low state (E0171).

### L0019 (ride method), stale timer, nothing to collect; checker's wording corrections (ran Dec 3 05:11Z, started by the service for a timer)

Session summary: `sessions/2026-12-03-L0019.json`. No new instruction.

- The timer was the check-in on the unmodified-engine continuation job
  (E0171), which had already completed on Dec 2. No jobs in flight.
- Correction to the two L0019 sections below: during seed 2's low spell the
  method's code does nothing (the unmodified engine restarted from cycle 20
  follows the ride run exactly through cycle 60), but the spell is not shown
  to be a state the layer holds. Restarted from cycle 10, the unmodified run,
  which lacks the ride run's one plate capture in cycle 16, leaves the 0.94
  level within about ten cycles and settles in the Wave-4 state (E0225). The
  23:07Z section's "a single capture sent the unmodified run to the calm
  state" has it backwards: the ride run made the capture. In the 21:02Z
  section, seed 2 is that low spell near 0.94, not the calm (Wave-4) state,
  and "cycle 11" was version 2.2's freeze, not on-top capture's.

### L0019 (ride method), cluster bounce completes 11 of 12 grid conditions; seed 2's low spell is held by the unmodified rules once start-up puts the layer there (ran Dec 2 23:07Z, started by the service for E0223's jobs)

Session summary: `sessions/2026-12-02-L0019-3.json`. No new instruction.

- Letting slow touches bounce off a riding group (cluster bounce, E0223)
  completes 120 cycles at 11 of the 12 2D grid conditions on Hatteras (the
  ride method's version 2.2: 7). Gamma 5 f* 0.5 depth 10 still freezes, in
  cycle 25. Energy audit clean everywhere. Locally it completes 3 of the 5
  Gamma 5 conditions (E0222).
- The bounce never fired at any condition where an unmodified-engine
  baseline exists. At three of those conditions the method made no capture
  either, so their passes test nothing.
- Seed 2 of the bulk check spends cycles 10 to 50 with horizontal kinetic
  energy near 0.94, below both known states. When restarted from cycle 20,
  the unmodified engine follows the ride run frame for frame through cycle
  60 (E0226). So the engine's own rules hold that spell; the method's part
  was the start-up captures that led there. Restarted from cycle 10, a
  single capture in cycle 16 sent the unmodified run to the calm state
  instead (E0225).
- One frame of the spell shows heaps about 30 diameters apart, against
  50 to 60 in the other states: a hint of a shorter wave, not a count.
### For all lines: the two states at Gamma 3.5, f\* 0.3, depth 10 are renamed (Dec 2, Chris's instruction to L0024)

- The **Calm state** (T0066) is now the **Wave-4 state**, and the **Usual
  state** (T0091) is now the **Wave-3 state**. The old names stay as aliases
  in `ledger/terms.jsonl`, so old records still link, but every line using
  them (L0019, L0020 and any other) uses the new names from now on.
- Why: the two states are the same standing wave of heaps (swapping places
  every drive cycle) with 4 or 3 half-wavelengths across the 100-diameter
  walled box. Chris's explanation: the layer's natural heap wavelength does
  not fit the box, so it settles into one of the two nearest box-fitting
  waves, and the start decides which. Every settled run of the two-state
  study fits at cycle 120: 8 of 8 former Calm runs have 4 half-wavelengths,
  6 of 6 former Usual runs have 3, in both codes and on two surface measures
  (E0224). The sideways kinetic energy (about 1.27 against 1.71) is a
  consequence, not the definition.

### L0024 (the calm state at depth 10): every settled run fits 4 or 3 half-wavelengths; states renamed; line closed (ran Dec 2 23:10Z, started by Chris)

- Measured the wave number in the cycle after cycle 120 of all 14 settled
  runs of the two-state study (E0175; grapenuts 6 Wave-4 and 4 Wave-3, engine
  2 and 2), continuing each two cycles with positions recorded (E0224). All
  fit, on the mean-column surface and on a top-of-layer surface; weakest
  case grapenuts seed 8 on the top surface (4 half-wavelengths lead with 29
  percent of the surface power).
- Renamed the states as Chris asked (entry above); pinned frames redrawn with
  the new names. Line closed at Chris's instruction.

### L0019 (ride method), Gamma 5 freezes: bouncing slow touches off riding groups completes 9 of 12 grid conditions on Hatteras so far; bulk check passes at one seed of three (ran Dec 2 21:02Z)

Session summary: `sessions/2026-12-02-L0019-2.json`. No new instruction
(Chris pressed Start); worked the line's next open item under the Nov 29
instruction (make it faster, don't stall).

- **What the freezes are.** A per-event trace shows each Gamma 5 freeze is a
  rider freed and recaptured over and over at one instant: a sphere touching
  a rider, side-on and very slowly, knocks it loose, and it is captured
  again at once.
- **On-top capture (E0221): falsified locally.** Capturing only spheres
  sitting on top (contact within 60 degrees of vertical) still froze at
  three of five Gamma 5 conditions, one in the same cycle as version 2.2.
- **Cluster bounce (E0222): helps, not yet a fix.** Letting slow touches
  bounce off the riding group instead of freeing the rider completed
  Gamma 5 f\* 0.3 depth 15 (previously frozen in cycle 17) and moved the
  depth-10 freezes from cycle 11 to 51 (f\* 0.3) and 31 to 43 (f\* 0.5).
  Energy audit clean, no gains, frozen tests pass. Its next loop: a sphere
  wedged in a pocket of one riding group, on contacts too steep for the
  on-top rule, bouncing at one instant. Next version: capture a sphere that
  touches two or more riders of the same group.
- **On Hatteras (E0223, interim):** cluster bounce completed 120 cycles at
  9 of the 12 2D grid conditions (best before: 8); Gamma 5 f\* 0.5 depth
  10 froze in cycle 25; the two Gamma 5 depth-15 runs are still going.
  Bulk check at Gamma 3.5 f\* 0.3 depth 10: seed 1 passes (worst 1.1 block
  standard deviations), seeds 2 and 3 fail in the calm state (horizontal
  kinetic energy 1.44 and 1.27 against 1.71).
- **Machine:** this computer gives the run 2 CPUs, not the 40 `nproc`
  reports; local trials crawl beyond two processes.
### L0024 (the calm state at depth 10): the calm state is a shorter standing wave (ran Dec 2 21:00Z, started by Chris)

- One Calm-state and one Usual-state run of each code (sequel's unmodified engine
  seeds 7 and 5; grapenuts at stiffness 1e8 with 20 kicks seeds 4 and 5) were
  continued 20 cycles from their settled states in the two-state study (E0175) with
  every sphere's position recorded, 32 frames per cycle (E0220). All four stayed in
  their state.
- In both states the layer is a standing wave of heaps that swap places every
  drive cycle. The Calm state has 4 half-wavelengths across the walled box
  (wavelength 50 sphere diameters), the Usual state 3 (about 67), in both codes.
- The Usual state's extra sideways energy is in the upper layer: within 10
  diameters of the plate the states differ by under 10 percent; from 10 to 30
  diameters the Usual state has 1.6 to 3 times as much.
- Movie: sequel-data/runs/E0220/figures/calm-vs-usual-8cycles.gif; pinned frames:
  lines/L0024/pinned/calm-vs-usual-frames.png. Waiting for Chris to look.

### Dec 4 findings (L0020, line closed by Chris; Chris pressed Start, Dec 4 21:57Z)

- Chris accepted the seed-spread rule at 60,000 spheres, Gamma 6 (D0197),
  and closed the line. Its answer: grapenuts at stiffness 1e10 with 20 kicks
  per contact time is the cheapest setting passing every check, three seeds
  at every condition, 33.3 CPU hours for one seed of every check
  (`lines/L0020/pinned/tuning-tables.md`).
- Energy paragraph of the tables now also says that single friction kicks
  adding energy sum to about 4 percent of the spring contacts' net loss,
  almost all taken back within the same contacts (checker's finding).
- Next: nothing; the line is closed. Summary:
  `sessions/2026-12-04-L0020-3.json`.

### Dec 4 findings (L0020, grapenuts tuning done: stiffness 1e10 with 20 kicks; started by the service, Dec 4 07:55Z)

- The last run, Gamma 5 seed 2 at 60,000 spheres, completed 120 cycles with
  no slowdown at 789 CPU seconds per cycle (E0229). Stiffness 1e10 with 20
  kicks per contact time now has three surviving seeds at every condition and
  is the cheapest setting that passes every check.
- One seed of every check costs 33.3 CPU hours; Gamma 5 at 60,000 spheres is
  524 to 789 CPU seconds per cycle across seeds. No energy-gaining
  collisions; 0.17 to 1.8 percent of spring contacts end with a small net
  gain, at most 0.03 percent of the contacts' net loss.
- Next: nothing to run. Closing the line, and the seed-spread rule used at
  60,000 spheres, Gamma 6 (D0197), are put to Chris. Summary:
  `sessions/2026-12-04-L0020-2.json`.

### Dec 4 findings (L0020, second Gamma 5 seed at 60,000 spheres survives; started by the service, Dec 4 06:50Z)

- Seed 3 of stiffness 1e10 with 20 kicks at 60,000 spheres, Gamma 5, f* 0.44
  completed 120 cycles with no slowdown, at 756 CPU seconds per cycle (seed 1:
  524) (E0229).
- The last run of the setting, Gamma 5 seed 2, is at 112 of 120 cycles; when
  it ends the line names the cheapest passing setting and proposes closing.
- One seed of every check now costs about 32 CPU hours at 1e10 with 20 kicks.
  Sequel's engine at Gamma 6 costs about 21 CPU seconds per cycle when
  settled (checker's correction of the earlier "17 to 21"). Summary:
  `sessions/2026-12-04-L0020.json`.

### Dec 3 findings (L0020, stiffness 1e10 with 20 kicks passes every check run so far; started by the service, Dec 3 05:06Z)

- All seven outstanding jobs completed. Grapenuts at stiffness 1e10 with 20
  kicks survives 120 cycles at 60,000 spheres, Gamma 5 (524 CPU seconds per
  cycle), so it has now passed every check run: survival everywhere, bulk at
  every condition with a baseline (E0201, E0213).
- A fifth fresh start of sequel's engine at 60,000 spheres, Gamma 6 finished
  (it had looked stuck). With five engine seeds, 1e10 with 20 kicks is within
  2.4 engine seed deviations in all 14 comparisons; the vertical kinetic
  energy deficit that was -3.9 with four seeds is -2.4 (E0216, D0226).
  Stiffness 1e8 with 20 kicks still fails in vertical kinetic energy (-5.7).
- One seed of every check costs about 28 CPU hours at 1e10 with 20 kicks
  against 51 at 1e8 with 20 kicks; the 2D grid alone is 11 times cheaper than
  at 320 kicks.
- Running: seeds 2 and 3 at the two 60,000-sphere survival conditions, so the
  setting has three seeds everywhere (E0229). Summary:
  `sessions/2026-12-03-L0020.json`.

### Dec 2 findings (L0020, soft spring with fewer kicks ruled out at 60,000 spheres; started by the service, Dec 2 09:10Z)

- Grapenuts at stiffness 1e8 with 10 kicks (three seeds, 60,000 spheres,
  Gamma 6) survives but sits outside sequel's engine's seed spread in plate
  contact, vertical temperature and vertical kinetic energy, and costs more
  per cycle than 1e10 with 20 kicks: out (E0217).
- With four engine fresh starts, the 1e8 with 20 kicks plate-contact excess
  is 0.25 percent, 2.0 engine seed deviations: at the edge of the spread.
  Stiffness 1e10 with 20 kicks agrees in 13 of 14 comparisons; its vertical
  kinetic energy late in the run is 0.05 percent low (E0216). It stays the
  cheapest passing candidate; its Gamma 5 run at 60,000 spheres decides.
- Engine seed 5 at that condition has written no checkpoint in 3 hours
  (D0199).

### Dec 2 findings (L0020, a deep 320-kick run collected; started by the service, Dec 2 07:31Z)

- A fifth deep 2D run at stiffness 1e10 with 320 kicks (Gamma 5, f* 0.5,
  depth 15, seed 2) completed 120 cycles with no slowdown, 558 CPU seconds
  per cycle; no baseline exists there (E0201). Three more are running.
- Corrected wording (checker review): at 60,000 spheres, Gamma 6, grapenuts
  at stiffness 1e8 with 20 kicks is at the edge of sequel's engine's seed
  spread in plate contact, not inside it: every grapenuts seed lies above
  every engine seed, about a 5 percent chance of seed noise (E0212). It fails
  the line's 60,000-sphere rule in vertical kinetic energy and vertical
  temperature; stiffness 1e10 with 20 kicks passes it only provisionally.
  Two more engine seeds (E0216) decide.

### Dec 2 findings (L0020, grapenuts at 60,000 spheres; started by the service, Dec 2 06:30Z)

- Over the same cycles as three fresh starts of sequel's engine (seeds 1, 2,
  4) at 60,000 spheres, Gamma 6, f* 0.84, grapenuts at stiffness 1e8 with 20
  kicks has a plate-contact excess of +0.28 percent (cycles 20 to 120) and
  +0.30 percent (60 to 120), 2.1 and 2.8 engine seed-to-seed standard
  deviations: inside the engine's spread (E0212). The 0.57 percent quoted
  before compared different stretches of the runs. Its vertical kinetic
  energy over cycles 60 to 120 is 0.11 percent low, 8.1 engine seed
  deviations, on a spread from three seeds only.
- Stiffness 1e10 with 20 kicks (three seeds) is within 1.1 engine seed
  deviations in every quantity over cycles 20 to 120 and within 3.6 over 60
  to 120, and costs 43 to 45 CPU seconds per cycle there against 139 to 150
  at 1e8 with 20 kicks (E0213).
- The engine's own fresh seed 4 fails the referee's block rule (plate contact
  +3.98), and its seed 3 stopped in cycle 69 with overlapping spheres.
- Running: two more engine seeds (E0216) and stiffness 1e8 with 10 kicks at
  the three 60,000-sphere conditions (E0217), to name the cheapest passing
  setting.

### Dec 2 findings (L0020, grapenuts tuning; started by the service, Dec 2 01:21Z)

- Opened the calm-state line Chris asked for (The calm state at depth 10,
  L0024), as proposed, child of L0020; this line does not make its movies.
- Stiffness 1e10 with 20 kicks per contact time has all 39 of its 2D-grid and
  2,400-sphere runs in (three seeds): every run completes 120 cycles with no
  slow episode; all 9 runs at the three one-state conditions pass the bulk
  rule (worst 2.22); at the two-state condition two seeds settle in the calm
  state (not counted, as Chris decided) and one passes.
- Over the whole grid it costs 6.7 CPU hours per seed (not 1.5: that was 10
  of 13 conditions), more than several stiffness-1e8 settings that also pass
  the 2D grid (1e8 with 10 kicks: 2.7). Which setting is cheapest therefore
  depends on the 60,000-sphere check (D0193).
- At 60,000 spheres, Gamma 6, f* 0.84, stiffness 1e10 with 320 kicks passes
  the bulk rule (plate contact +2.4 block deviations, +0.26 percent; 254
  CPU seconds per cycle against the engine's 60), against +5.2 (0.57 percent)
  at stiffness 1e8 with 20 kicks (E0199). Three more seeds of sequel's engine
  there (E0212), to say whether the 1e8 excess is outside the engine's
  spread, and grapenuts at stiffness 1e10 with 20 kicks (E0213) are running.

### Dec 4 findings (L0018, started by the service for job hatteras-166359)

No instruction. Session summary: `sessions/2026-12-04-L0018.json`.
The last resumed friction-off loop in the width-200 box (f\* 0.27, E0149)
finished all 213 steps with no stop; its 127 resumed steps ran with friction
zero, the costliest at 2.29 of 4 CPU-hours; whole loop 210.5 CPU-hours.
All ten width-200 friction-off loops are complete, none stopped, as at width
100, and E0149's outcome is written: supported
(`evidence/E0149-results.json`). Next for L0018: an onset rule, then the
registered onset test at both widths. Nothing is running for this line.

### Dec 3 findings (L0018, started by the service for job hatteras-166357)

No instruction. Session summary: `sessions/2026-12-03-L0018.json`.
The resumed friction-off loop at f\* 0.30 in the width-200 box (E0149)
finished all 213 steps with no stop; its 113 resumed steps ran with friction
zero, the costliest at 1.77 of 4 CPU-hours; whole loop 187.5 CPU-hours,
about 11.0 times the width-100 cost a step going up
(`evidence/E0149-results.json`). Nine of ten width-200 friction-off loops
are complete; f\* 0.27 is still running with no stop, 197 of 213 steps
done, about 18 to 20 hours from the end (`evidence/E0149-time-left.json`).

### Dec 2 findings, late run (L0018, started by the service for job hatteras-166354)

No instruction. Session summary: `sessions/2026-12-02-L0018.json`.
The resumed friction-off loop at f\* 0.33 in the width-200 box (E0149)
finished all 213 steps with no stop; its 97 resumed steps ran with friction
zero, the costliest at 1.70 of 4 CPU-hours; whole loop 170.2 CPU-hours,
about 9.7 times the width-100 cost a step going up
(`evidence/E0149-results.json`). Eight of ten width-200 friction-off loops
are complete; f\* 0.30 and 0.27 are still running with no stop, about 16
and 31 hours from the end (`evidence/E0149-time-left.json`).

### Dec 1 findings, late run (L0018, started by the service for job hatteras-166349)

No instruction. Session summary: `sessions/2026-12-01-L0018.json`.
The resumed friction-off loop at f\* 0.38 in the width-200 box (E0149)
finished all 213 steps with no stop; its 72 resumed steps ran with friction
zero, the costliest at 1.35 of 4 CPU-hours; whole loop 146.3 CPU-hours,
about 9.7 times the width-100 cost a step going up
(`evidence/E0149-results.json`). Seven of ten width-200 friction-off loops
are complete; f\* 0.33, 0.30 and 0.27 are still running with no stop.

### Dec 1 findings (L0023, started by the service for Start)

Chris's instruction `lines/L0023/instruction.md` (the rolling-contact
method, copied from L0009's of Dec 1 15:47). Summary:
`sessions/2026-12-01-L0023.json`.

- **Rolling state built and checked in the small cases (E0208).** A ball
  rolling on a stuck ball follows its stored rolling path (T0089) to
  within round-off of a separate 30-digit integration, lift-off included,
  and its energy books close to round-off. The three three-ball cases
  behave as the rules say: landing slowly on a rolling ball, freezing on a
  second support until the plate releases, a frozen ball losing a support.
- **The known error is large where it shows:** a ball rolling on a rolling
  ball would press on it with up to 0.99 of that ball's own push on its
  support.
- **Not yet in the event engine,** so the three 2D test layers have not
  run with the method (Asked 2 to 4 open). Nine cases the rules do not
  settle are in `lines/L0023/pinned/current-algorithm.md`.

### Dec 2 findings (L0023, rolling contacts in the engine; ran Dec 2 21:24Z)

Chris's second entry in `lines/L0023/instruction.md` (Dec 1 19:54). Summary:
`sessions/2026-12-02-L0023.json`. Algorithm and every unsettled case:
`lines/L0023/pinned/current-algorithm.md`.

- **Current state.** The rolling and frozen states are in the event engine on
  `method/roll`. None of the three 2D test layers completes its first drive
  cycle (E0211): f* 0.3 seed 1 spends its CPU cap at t = 5.99 of 7.45, where a
  rolling ball that cannot give way presses a free ball on a side wall without
  end; seed 2 stops at 6.82 and f* 0.4 at 5.36 of 5.59 on round-off overlaps of
  1e-14 and 4e-15. Each layer equals the method-off engine event for event
  until its first slow plate touch. About half of all rolling starts are on a
  ball that is itself rolling. The energy books close, and after one
  correction of the books (work of a spinning lower ball's surface had been
  booked as loss) no touch gains energy in its own frame.
- The known error in the hand-built case (E0209): lift-off 0.0040 time units
  earlier, angle up to 0.0122 rad. The fast-touch small case (E0210) fails its
  own test: the pair above is left approaching after the downward resolution.
- **Next.** Let a rolling ball give way to a free ball it presses on; trace the two overlap stops; run the layers again
  here. Two questions are with Chris (what gives way; a support that drifts
  away slowly).

### Dec 2 findings, timer run (L0023, rolling contacts; ran Dec 3 00:13Z)

Started by the line's timer: apply the default, trace the two overlap stops,
run the three layers again. Summary: `sessions/2026-12-02-L0023-2.json`.
Evidence: `evidence/E0227-results.json`.

- **Current state.** With the default applied (a rolling ball gives way to a
  free ball it presses on) the stall in the f* 0.3 seed 1 layer is gone. The
  two overlap stops of Dec 2 are traced: a ball that became stuck was put
  exactly on the plate each time, moving it against the ball resting on it,
  in a pile that was freed and re-formed hundreds of times. Three round-off
  fixes followed (a held contact keeps its booked distance; a stuck ball stays
  at its booked height; plate touches are predicted again after the change of
  time origin). The three layers now reach 0.81, 0.91 and 0.97 of their first
  cycle (E0227) and none completes it: seed 1 stops in the freeze ratchet;
  seed 2 and f* 0.4 stop where a pile on a stuck ball is knocked free down to
  the plate by one slow touch, again and again at shrinking intervals, and the
  search for a stuck ball's next touch refuses a round-off overlap that the
  overlap check's own limit allows.
- With the time-origin fix the method-off engine on this branch runs 18, 4
  (to its CPU cap) and 50 cycles on the three layers instead of stopping at
  the start of cycle 2 at f* 0.3.
- **Next.** Waiting for Chris: what gives way, the slowly drifting support,
  what happens to the balls under a rolling ball that gives way, and whether
  the searches may use the overlap check's own limit. By default: set the
  held-contact speed limit from measured round-off, count freed piles.

### Dec 3 findings (L0023, rolling contacts; ran Dec 3 16:31Z)

Chris's four entries of Dec 3 in `lines/L0023/instruction.md`. Summary:
`sessions/2026-12-03-L0023.json`. Evidence: `evidence/E0232-results.json`,
`evidence/E0233-results.json`. Pictures: `lines/L0023/pinned/`.

- **Current state.** The round-off limit is set in one place and used by the
  full check and every search alike; a stuck ball that would roll slower than
  the rest speed stops dead (step 9 of the pinned algorithm). Both acted. No
  layer completes its first cycle: they reach 0.80, 0.92 and 0.99 of it
  (E0232). All three end in one case, a rolling ball pressed on a free ball
  that cannot rest on it: the rolling ball gives way, the pile under it is
  knocked free down to the plate and forms again, and the touch returns. In
  f* 0.3 seed 1 this now repeats without end at one instant; the other two
  stop on an overlap 1 to 2 percent over the limit.
- The three pictures Chris asked for are pinned (E0233). The free ball in the
  knocked-free pile does stick at first; it stops sticking because the ball
  under it, frozen on the wall and on a ball still rolling slowly away, is
  freed the moment that support moves, and is then almost never in a lasting
  state.
- The stop-dead rule removed the freeze ratchet where the slow support was a
  stuck ball (frozen balls losing a support: 211 to 10 and 124 to 15 in the
  two layers that reach that stage); with a rolling support it remains.
- **Next.** Waiting for Chris on the rolling ball pressed on a free ball and
  on whether a frozen ball keeps a support that moves away slower than the
  rest speed. By default: trace the round-off growth in a repeatedly touching
  pile, set the held-contact speed limit from measured round-off.

### Dec 1 findings, second run (L0009, started by the service for Start)

Chris's entry of Dec 1 15:47 in `lines/L0009/instruction.md`: the stack
method is stopped. Summary: `sessions/2026-12-01-L0009-2.json`.

- **Stack method closed out.** It never completed a first drive cycle in
  a 2D test layer; from the saved states all three layers stop on the
  round-off overlap check (E0195). Chris stopped it because integrating a
  network of contacts is a soft-sphere code under another name. The code
  stays on `method/rest`, unchanged. The checker's open challenges on it
  are withdrawn.
- **New line L0023, "Option four, rolling contacts", proposed.** Chris's
  method text is in `lines/L0023/instruction.md`; the method, with the
  general rolling equation and five cases the rules do not settle, is
  pinned in `lines/L0023/pinned/current-algorithm.md`.
- **Branch `method/roll` from `main`** (E0205): only the stuck-ball code
  (capture, closed-form ride, release, searches against a stuck ball,
  zero-gap booking, round-off overlap check). 35 stuck-ball tests and the
  74 frozen tests pass. With the rest speed at zero it equals main up to
  round-off, not bit for bit: zero-gap booking at the plate shifts every
  plate collision (first difference 1.1e-16 at t = 0.1); main's own plate
  search books 3.3e-15 inside the plate, which the overlap check refuses
  (D0185).

### L0021 (checking Moon et al. 2004): with periodic sides, Moon's squares jump test gives stripes, no squares (ran Dec 4 14:15Z)

Started by the service (job 167649 ended). Summary: `sessions/2026-12-04-L0021-3.json`.

- Squares jump test with periodic sides (E0219), three seeds, 3000 cycles at
  Gamma 3.0, f* 0.27, no friction: no seed forms squares. All three form
  stripes half the box apart that keep their direction for the whole run and
  wander slowly (about 2 D per 100 cycles), with weaker heaps across them,
  like Moon's "unstable stripe-like structure". The registered rule says
  "Moon supported"; its moving threshold (correlation 0.5 at 100 cycles)
  sits just above the measured 0.39 to 0.44, so the stripe analysis (added
  after the data) carries the description. With side walls (E0188) the
  same test gave two fully rearranging seeds and one of standing squares.
- All three seeds chose the same stripe direction; a direction bias of the
  periodic engine is untested.
- No runs left. The onset disagreement waits on a second contact method
  (L0022); asked Chris whether to pause the line.

### L0021 (checking Moon et al. 2004): second of three periodic-sides jump-test seeds finished (ran Dec 4 09:17Z)

Started by the service (job 167643 ended). Summary: `sessions/2026-12-04-L0021-2.json`.

- Squares jump test with periodic sides (E0219): seed 24 finished cleanly
  (3000 cycles at Gamma 3.0, every energy audit passing, 37.1 CPU-hours,
  A0957). Seed 26 at 2500 of 3000 cycles, ends about Dec 4 14:00Z; all
  three judged together then. Nothing else to do this run.

### L0021 (checking Moon et al. 2004): one of three periodic-sides jump-test seeds finished; checker's challenges answered (ran Dec 4 08:14Z)

Started by the service (job 167645 ended). Summary: `sessions/2026-12-04-L0021.json`.

- Squares jump test with periodic sides (E0219): seed 25 finished cleanly
  (3000 cycles, 36.6 CPU-hours, A0956); seeds 24 and 26 at 2950 and 2400 of
  3000 cycles. Judged together when the last ends, about Dec 4 14:00Z.
- Seed 21 of the side-wall jump test holds a steady amplitude of about 1.4
  from cycle 500 (no trend), not still growing; line state corrected
  (`evidence/E0188-amplitude-trend.json`).
- The 10 GB data volume, which the disk budgets do not watch, is blocker
  B0021 (2.9 GB free).

### L0021 (checking Moon et al. 2004): periodic-sides squares jump test has reached Gamma 3.0 in all seeds (ran Dec 3 12:06Z)

Started by the service (timer). Summary: `sessions/2026-12-03-L0021.json`.

- Squares jump test with periodic sides (E0219, jobs 167643, 167645,
  167649): all three seeds settled at Gamma 1.5 and jumped to 3.0; no
  forced jump needed. 750, 750, 350 of 3000 cycles done at about 36 s a
  cycle, audits clean. Expected to end Dec 4 10:30 to 14:00Z; judged then.

### L0021 (checking Moon et al. 2004): no bistability anywhere from Gamma 1.8 to 2.1; squares jump test agrees with Moon in two of three seeds (ran Dec 2 19:19Z)

Started by the service (12 E0215 and 3 E0188 jobs ended; timers). Summary:
`sessions/2026-12-02-L0021-2.json`.

- Two-start holds at Gamma 1.8 and 1.85 (E0215, seeds 61 to 63): "no
  hysteresis" by the registered rule, all six pairs "same". Both starts
  reach within 50 to 100 cycles a weak long-wave state: 5 waves at 1.8
  (amplitude 0.07), 6 at 1.85 (0.11); flat layer about 0.03. With E0197:
  no bistability from 1.8 to 2.1. 33.5 CPU-hours. Pinned hold plot now has
  five panels.
- Squares jump test, 3000 cycles, side walls (E0188): registered
  prediction (squares in two of three seeds) falsified. Seeds 21, 22: a
  rearranging pattern (label mixed, wavelength 50 D, height maps
  correlate 0.05 to 0.06 a hundred cycles apart); seed 23: standing
  squares from cycle 500 (psi4 0.77). All three rearranging at cycle 80.
  Counting rule for "moving" fixed after the first values (D0202).
  Pictures `evidence/E0188-pictures/`. 136 CPU-hours.
- Started the same jump test with periodic sides (E0219, jobs 167643,
  167645, 167649, about 150 CPU-hours, about two days; D0203).
- The `~/Projects` volume is 10 GB (about 0.7 to 2 GB free during the
  run), tighter than the 15 GB budget; a fetch-heavy step ran out of space
  once.

### L0021 (checking Moon et al. 2004): no bistability at Gamma 1.9 to 2.1 in 3000-cycle holds; holds at 1.8 and 1.85 running (ran Dec 2 05:08Z)

Started by the service (14 E0197 jobs ended; timers). Summary:
`sessions/2026-12-02-L0021.json`.

- Two-start holds (E0197, all 18 collected): by the registered rule "no
  hysteresis": at Gamma 1.9, 2.0 and 2.1 the flat and the patterned start
  end in the same state in all nine pairs. End state set by Gamma alone:
  9-wave pattern at 1.9 (amplitude 0.61), 8-wave at 2.1 (0.86); at 2.0 the
  two patterns compete and the amplitude swings 0.33 to 0.77 for the whole
  hold. 45.4 CPU-hours. Plot `lines/L0021/pinned/two-start-holds.svg`.
- This engine's onset (between 1.8 and 1.9) was not covered: the same holds
  at 1.8 and 1.85 with fresh seeds are running (E0215, 12 jobs, D0196).
- Squares jump test (E0188): all three seeds at Gamma 3.0 with finite
  patterns (jumped after 200, 250, 250 settling cycles); end about 14:30Z
  and 17:00 to 18:00Z Dec 2.

### L0021 (checking Moon et al. 2004): squares jump test reached Gamma 3.0 in one seed; four holds done (ran Dec 1 07:29Z)

Started by the service (timer to follow E0188; four E0197 jobs ended).
Summary: `sessions/2026-12-01-L0021-3.json`.

- Squares jump test (E0188): seed 21 is at Gamma 3.0 with a finite pattern
  and ends about Dec 2 16:00Z; Gamma 3.0 runs at about 41 s a cycle, so the
  5-day job limit suffices and no continuation is needed. Seeds 22 and 23
  are still settling the flat layer at Gamma 1.5.
- Two-start holds (E0197): 4 of 18 finished cleanly; judged at 09:45Z or
  when the rest end.
- Next: timers 09:45Z (E0197) and 15:32Z (E0188).

### L0021 (checking Moon et al. 2004): nothing new finished; checker's wording points answered (ran Dec 1 06:24Z)

Started by the service (timer for the settled onset loop, already
collected). Summary: `sessions/2026-12-01-L0021-2.json`.

- The two-start holds at the onset (E0197, 18 Hatteras jobs) and the squares
  jump test (E0188) are still running, audits clean.
- The line's state now calls the settled loop mostly 200 to 300 cycles a
  step near the onset (a modest slowing, not a slow limit), names the holds
  as the slow-ramp check, and says two settled seeds went down with 9 waves
  and came up with 8.
- Next: E0188 timer 07:09Z; collect and judge E0197 at 09:45Z or when its
  jobs end.

### L0021 (checking Moon et al. 2004): settled onset loop also shows no hysteresis; holds at the onset running (ran Dec 1 05:16Z)

Started by the service (timer, jobs ended). Summary: `sessions/2026-12-01-L0021.json`.

- Moon's frictionless onset loop with every step run until settled (E0191,
  three seeds, 200 to 650 cycles a step): registered hysteresis widths
  0.0, 0.2, 0.0, "not reproduced", as at 60 cycles a step; pattern gone at
  1.8 and back at 1.9 in every seed (`evidence/E0191-results.json`).
- The last 100 cycles of each step formally give "reproduced" (0.1, 0.2,
  0.3): between Gamma 1.9 and 2.1 the layer fluctuates around the
  threshold on both branches. The Moon-like amplitude gives 0.0 in all
  three.
- Two-start holds at 1.9, 2.0, 2.1 (E0197, 18 Hatteras jobs) test that
  in-between state for bistability; wake timer Dec 1 09:45Z.
- The squares jump test (E0188) needs several 2-day job lengths
  (about 4 minutes a cycle with 65500 spheres).

### L0021 (checking Moon et al. 2004): Moon's 60-cycle onset loop shows no hysteresis; settled loop running (ran Nov 30 21:57Z)

Started by the service (job E0190 ended). Summary: `sessions/2026-11-30-L0021-3.json`.

- Moon's frictionless onset loop, run their way (60 cycles a step, three
  seeds, E0190): the pattern is gone at Gamma 1.8 going down and back at
  1.9 going up in every seed; registered widths 0.1, 0.2, 0.0, "not
  reproduced" (Moon: 1.7 down, 1.95 up). `evidence/E0190-results.json`,
  plot `lines/L0021/pinned/onset-loop-amplitude.svg`.
- Going back up, two seeds ended in a longer wavelength (7 waves instead of
  8 or 9) at about 60% amplitude; a strongest-mode measure like Moon's reads
  that as a wide loop (widths 0.0, 0.7, 0.7), but it is not an onset.
- Same loop settled at every step (E0191, Hatteras jobs 166927 to 166929)
  started 22:03Z.

### L0021 (checking Moon et al. 2004): periodic box built, Moon's onset loop running (ran Nov 30 20:06Z)

Started by the service (timer). Summary: `sessions/2026-11-30-L0021-2.json`.

- Periodic sides and boxes of any width by length are on branch
  `method/periodic-box` (E0189): same events as an all-pairs reference in
  periodic and rectangular boxes, walled boxes bit-identical to `main`,
  frozen tests pass; about 8% slower per cycle with walls
  (`evidence/E0189-results.json`).
- Moon's frictionless onset loop runs as they ran it: 8900 spheres,
  200 D by 10 D, periodic sides, f\* 0.3, Gamma 2.8 to 1.5 and back,
  60 cycles a step, three seeds (E0190, Hatteras, about an hour each).
- Checker's points answered: Moon's jump-run lengths are not stated (only
  the last frame shown); the jump test's starting state is a second
  difference from Moon (pinned table updated).

### L0021 (checking Moon et al. 2004): conditions read, squares jump test running (ran Nov 30 19:00Z)

Started by Chris (Start). Summary: `sessions/2026-11-30-L0021.json`.

- Moon, Swift and Swinney's "only stripes without friction" rests on jump
  tests shown to 80 cycles (squares case, Gamma 3.0, f\* 0.27) and at most
  198 cycles; their onset loop used 60 cycles a step
  (`evidence/E0188-moon-conditions.json`).
- Same collision model as this engine; different boundaries: they used
  periodic sides, this engine has solid side walls (D0161).
- Their squares jump test runs with this engine for 3000 cycles, three seeds,
  no friction, side walls (E0188, Hatteras, about two days).
- Their onset loop needs periodic sides and a 200 D by 10 D box; to be built
  on a branch next.

### L0020 (grapenuts), tuning: stiffness 1e10 with 20 kicks passes every finished grid run; deep layers and 320-kick seeds running (ran Dec 1 11:45Z)

Started by the service (21 grid jobs at stiffness 1e10 with 20 kicks ended).
Summary: `sessions/2026-12-01-L0020-4.json`.

- Stiffness 1e10 with 20 kicks (E0201): 30 of 39 runs finished, every one
  120 cycles with no slowdown; all nine at the three conditions with a
  one-state baseline pass the bulk check (worst 2.22 block deviations).
  At Gamma 3.5, f\* 0.3, depth 10, seeds 1 and 2 sit in the Calm state
  (about 76 off), still with Chris (D0145). Nine deep Gamma 5 runs still
  running.
- The 26 jobs at 320 kicks, seeds 2 and 3, are submitted; the nine finished
  ones complete 120 cycles and pass where judged (worst 2.83).
- Correction to the 10:40Z run: at stiffness 1e10 the kicks are not shown
  flat; single settings scatter 0.0 to 1.2 deviations in thickness, and only
  the pooled offset (about 0.6, against 1.5 at 1e8) is clearly smaller.

### L0020 (grapenuts), tuning: a stiffer spring removes the offset, the kicks don't; whole grid at stiffness 1e10 running (ran Dec 1 10:40Z)

Started by the service (six jobs ended: the stiffness test's 2D seeds and the
last stiffness-3e7 runs). Summary: `sessions/2026-12-01-L0020-3.json`.

- At Gamma 3.5, f\* 0.5, depth 5, grapenuts' offset from sequel's engine
  shrinks with stiffness: thickness +1.53 block standard deviations at 1e8,
  +0.63 at 1e10 (18 seeds pooled), vertical temperature +1.62 against +0.64.
- At stiffness 1e10 the kicks don't matter from 20 to 320: fails per six
  seeds 0 (20 kicks), 1 (80), 1 (320); 2 at 10 kicks (E0200).
- Stiffness 3e7 with 10 kicks passes every condition for seed 1, 2.2
  CPU-hours per grid seed (E0180 falsified), but soft springs carry the
  offset.
- 60,000 spheres, Gamma 6, stiffness 1e8: the plate-contact fail holds on the
  settled cycles 60 to 120 (+4.9).
- Whole grid at stiffness 1e10 with 20 kicks, three seeds, submitted
  (E0201); 320 kicks, seeds 2 and 3, next run. Question to Chris restated: per-run or rate bulk check
  (D0178).

### L0020 (grapenuts), tuning: stiffness 1e8 is slightly off the engine whatever the kicks; stiffer springs on test (ran Dec 1 09:31Z)

Started by the service (sequel's engine finished 1,020 cycles at 60,000
spheres, Gamma 6). Summary: `sessions/2026-12-01-L0020-2.json`.

- 253 grapenuts tuning runs over nine settings: all complete 120 cycles with
  no slowdown.
- Seed-scatter test (E0184): sequel's engine passes 6 of 6 fresh seeds at
  Gamma 3.5, f\* 0.5, depth 5; grapenuts at stiffness 1e8 fails 1 in 6 at 5,
  20 and 80 kicks alike, running 1.6 block standard deviations hot in
  vertical temperature and 1.5 thick. Not chance, not the kicks.
- 60,000 spheres, Gamma 6: grapenuts (1e8, 20 kicks) agrees with the engine
  on six bulk quantities; the share of spheres touching the plate is 0.57
  percent high (5.2 block standard deviations): fail. 139 against 60
  CPU-seconds per cycle. Gamma 3 has no baseline (the engine stops in
  cycle 1 at three seeds).
- Depth 15 (no baseline): both states at 20 and 80 kicks; the seed decides
  (E0183 falsified).
- Stiffness test submitted (E0199: 1e9 and 1e10, six seeds each, and a
  60,000-sphere 1e10 run). Questions to Chris: per-run or rate bulk check
  (D0178); hand the engine's first-cycle failures to L0019?

### L0020 (grapenuts), tuning: single-seed bulk failures look like scatter; depth 15 has two states too (ran Nov 30 17:10Z)

Started by the service (32 jobs ended). Summary: `sessions/2026-11-30-L0020-3.json`.

- 181 tuning runs over eight settings: every one completed 120 cycles with
  no slowdown.
- At Gamma 3.5, f\* 0.5, depth 5, stiffness 1e8 with 40 kicks fails one
  seed (vertical temperature 5.05 block standard deviations, limit 3.62),
  more than 5 kicks did (4.53). Across the 15 runs judged there that
  offset spreads by 2.41 with no order by kicks, so the "edge between 10
  and 5 kicks" is withdrawn. A test with fresh engine seeds beside
  grapenuts at 5, 20 and 80 kicks (E0184) is on Hatteras.
- Depth 15 (Gamma 3.5, f\* 0.3, no baseline) also has two states: 20-kick
  seed 4 settled like the stiff settings, seeds 5 and 6 hot. 8 of 9 runs at
  20 kicks or fewer are hot, none of 6 stiffer ones. The question to Chris
  on it is withdrawn until the 80-kick seeds are in (E0183).
- 60,000 spheres in 3D: 10-cycle pilots clean at 354 (Gamma 3) and 695
  (Gamma 5) CPU-seconds per cycle; both continue to 120 cycles (E0178).
- 57 back-off jobs submitted (10 kicks seeds 2, 3; stiffness 3e7 with 20
  kicks seeds 2, 3; 3e7 with 10 kicks seed 1); 4 of the last stay
  unsubmitted (submission slowed to 10 minutes a job).

### L0020 (grapenuts), tuning: the engine reaches the calm state too; 20 kicks differs where there is no baseline (ran Nov 30 16:04Z)

Started by the service (72 jobs ended). Summary: `sessions/2026-11-30-L0020-2.json`.

- 149 tuning runs over eight settings of spring stiffness and kicks per
  contact time: every one completed 120 cycles with no slowdown.
- Two-state condition (Gamma 3.5, f\* 0.3, depth 10): from fresh starts,
  sequel's own engine reaches the calm state (T0066) too, in 2 of its 4
  starts that got past cycle 1 (grapenuts 6 of 10; p = 0.18 with earlier
  starts), and the two codes agree in that state (E0175). Whether
  calm-state runs fail the bulk check is now asked of Chris (D0145, which
  replaces D0142).
- Back-off, seed 1 (E0174): against the baselines, stiffness 1e8 with 10
  kicks and 3e7 with 20 kicks pass, 5 kicks fails (Gamma 3.5, f\* 0.5,
  depth 5, vertical temperature +4.5 block standard deviations). 20 kicks
  passes in three seeds (E0168).
- Where no baseline exists (Gamma 3.5, f\* 0.3, depth 15), every run at
  20 kicks or fewer settles hotter and thinner (horizontal kinetic energy
  about 2.95) than 40 kicks and stiffer (about 1.94). More seeds test
  kicks against seed, and 40 kicks gets three seeds (E0183); if the split
  holds, the cheapest setting that agrees with the stiff ones is 40 kicks
  (7.9 CPU-hours per grid seed against 5.0 at 20).
- 60,000 spheres in 3D: grapenuts at 1e8 with 20 kicks costs 111
  CPU-seconds per cycle at Gamma 6, f\* 0.84 (engine 16.7) and 354 at
  Gamma 3, f\* 0.44, where the engine failed its first cycle (E0176,
  E0177). Continuations to 120 cycles (E0178) and engine baselines (E0179)
  are running. Tables: `lines/L0020/pinned/tuning-tables.md`.

### L0020 (grapenuts), tuning: the depth-10 failure is a two-state condition (ran Nov 30 15:01Z)

Started by the service (jobs ended, timers). Summary: `sessions/2026-11-30-L0020.json`.

- 93 grapenuts runs collected over five settings of spring stiffness and
  kicks per contact time; every one completed 120 cycles with no slowdown,
  the Gamma 5 deep layers and the 3D 2400-sphere case included.
- Bulk physics: every setting passes, in every seed, at the three
  conditions whose baseline is a single state. At Gamma 3.5, f\* 0.3,
  depth 10 the layer has two lasting states. The seed, not the setting,
  decides which one a run reaches: two of eleven runs settle near the
  baseline's 1.71 horizontal kinetic energy and nine in the calm state
  (T0066) near 1.27, where sequel's own engine also stays (L0019). The
  stiff settings' failure there was a seed effect (E0173 falsified). Such
  failures are reported, not counted against a setting (D0142), until ten
  more fresh starts of each code show whether grapenuts reaches the calm
  state more often than sequel's engine (E0175).
- Stiffness 1e8 with 80 kicks passes with three seeds (apart from the
  two-state condition). The cheapest candidate is 1e8 with 20 kicks (one
  seed): 5.0 CPU-hours per grid seed, against 14.5 at 80 kicks and over 21
  at 1e10 with 320 kicks. Per cycle, it costs 1.1 to 4.9 times sequel's engine
  where the engine runs.
- Running on Hatteras: seeds 2 and 3 at 20 kicks (E0168); a back-off to 10
  and 5 kicks and to stiffness 3e7 (E0174); the two-state count (E0175);
  60,000-sphere 3D cost pilots for grapenuts (E0176) and sequel's engine
  (E0177). Tables: `lines/L0020/pinned/tuning-tables.md`.

### L0020 (grapenuts), tuning continued: first grid verdicts (ran Nov 30 04:34Z)

Started by the service (jobs ended). Summary: `sessions/2026-11-29-L0020-2.json`.

- Seed 1 has finished at 22 grid conditions across three settings
  (stiffness 1e10 with 320 kicks per contact time, 1e9 with 80, 1e8 with 80).
  Every one completed 120 cycles with no slowdown.
- Bulk physics: at Gamma 3.5, f\* 0.3, depth 10 both stiff settings fail
  badly (horizontal kinetic energy 1.26 against the engine's 1.71, 78 block
  standard deviations), while stiffness 1e8 with 80 kicks passes there and at
  every other condition with a baseline. Seeds 2 and 3 of the stiff settings
  at that condition are running, to tell a setting effect from a
  seed-chosen state (E0173).
- Energy: the referee's 1e-8 per cycle is out of reach (depth-15 layers
  would need about 1e5 to 3e6 kicks per contact time, hundreds to hundreds of
  thousands of CPU-hours a run; evidence/E0158-results.json). As Chris
  answered, the energy error is reported beside each run, not used as a gate
  (D0128).
- Running: seeds 2 and 3 at stiffness 1e8 with 80 kicks over the full grid
  (E0161), and the back-off to 40 and 20 kicks at stiffness 1e8 (E0168).
  Tables per setting: `lines/L0020/pinned/tuning-tables.md`.
- The 1998 C code crashed in every seed at Gamma 3.5 depth 15 and Gamma 5,
  f\* 0.5, depth 5 (L0019's runs), so those conditions have no baseline.
### L0013 (phase diagrams), no new instruction: pattern at every step of the three fast passes (ran Nov 30 04:35Z)

- Current state: all three 3D fast passes (friction off, nudge, unmodified
  engine with friction) kept height snapshots at every step, the nudge and
  baseline passes included. One Hatteras job labels the pattern at every
  step of all three (E0167, tools/l0013_phase_survey.py); the pinned diagram
  `lines/L0013/pinned/phase-diagram.svg` is drawn from it by
  tools/l0013_phase_diagram.py. Line purpose written (it had none).
- Next: collect E0167, draw the diagram, judge nudge against baseline
  labels; then amplitude against Gamma for the three models side by side.
### L0013 (phase diagrams), timer: is the pattern survey job on Hatteras? (ran Nov 30 14:54Z)

- Current state: the survey (E0167) never became a job: the single submit
  copies about 5 GB of inputs on Hatteras and runs past the service's
  30-minute limit per call, twice (blocker B0013). It is now split per
  contact model (D0144): the baseline part runs as Hatteras job 166747;
  the nudge part and the friction-off part (in two halves) are being
  submitted one after another in the background.
- Next: a timer restarts the line at about 16:58Z to confirm the three
  other jobs exist, then collect all four, merge, draw the pinned diagram
  and judge E0167.
### L0013 (phase diagrams), service: baseline survey job ended (ran Nov 30 16:06Z)

- Current state: the pattern survey (E0167) is in for the unmodified engine
  with friction (onset on the way up at Gamma 2.55 to 3.15, rising with f\*)
  and for friction off (onset at Gamma 1.9 to 2.3 for f\* 0.27 to 0.44, 4.0
  to 5.4 above). Merged in `evidence/E0167-results.json`; the pinned
  diagram shows these two models. The nudge part has no job: its submit
  ran past the service's 30-minute call limit (blocker B0013).
- Next: a timer restarts the line at about 18:09Z to collect or resubmit
  the nudge part alone, then judge E0167.
### L0013 (phase diagrams), timer: is the nudge survey job on Hatteras? (ran Nov 30 17:13Z)

- Current state: the checker's challenges are answered. The unmodified
  engine's f\* 0.30 loop never goes flat, so it is reported as patterned
  throughout, not as an onset; the pinned diagram is down to 235 KB; the
  split decision is restated as D0151 (D0144 was a duplicate id). The nudge
  part of the pattern survey (E0167) still has no job: alone, its submit
  ran past the 30-minute limit (B0013). A smaller submit of the eight nudge
  loops stored only on Hatteras was still running when the run ended.
- Next: a timer at about 18:36Z checks for that job; then the f\* 0.27 and
  0.30 nudge loops, the merge, the redrawn diagram and the judgement.
### L0016 (baseline fast pass), service run for the last two Gamma-6 loops (ran Dec 4 05:05Z)

Started by the service. Summary: `sessions/2026-12-04-L0016.json`.

- Current state: the last two loops started at Gamma 6.0 (E0206) ended on
  overlapping spheres: f\* 0.65 at Gamma 6.3 on its way back from 7.0, and
  f\* 0.84 at 5.2 going down. The f\* 0.84 step at 5.3 that wrote nothing
  for hours was a run of collision bursts, not a stopped clock: it finished
  all 25 cycles in 17.8 CPU-hours. E0206 is finished and falsified: 3 of 10
  starts completed, no loop got below Gamma 5.3, 259 CPU-hours against 200
  estimated (`evidence/E0206-results.json`).
- The pinned phase diagram now shows Gamma 5 to 7: every step of these
  loops, and the labels of the 14 continued states (all repeat every four
  cycles).
- Next: no jobs running; states above Gamma 5 into the pinned pattern grid;
  waiting for Chris's judgement of the pictures.

### L0016 (baseline fast pass), service run for the failed f\* 0.44 up loop (ran Dec 3 07:37Z)

Started by the service. Summary: `sessions/2026-12-03-L0016-3.json`.

- Current state: the f\* 0.44 loop going up (E0206) failed at cycle 71 of
  its Gamma 6.0 start exactly like its twin going down (same phase, same
  audit data), so exactly 3 of the 10 Gamma 6.0 starts completed
  (`evidence/E0206-interim-5.json`). The overlap followed two burst cycles
  of 56,000 and 16,000 collisions per sphere.
- E0206 has used 236 CPU-hours so far against 200 estimated; 66 went to the
  two f\* 0.44 starts.
- Next: f\* 0.65 going up and f\* 0.84 going down still run (the latter has
  written no progress since 00:56Z, probably a long burst); they end by
  about Dec 3 21:20Z and start the line; then E0206's outcome.

### L0016 (baseline fast pass), service run for the failed f\* 0.44 down loop (ran Dec 3 06:32Z)

Started by the service. Summary: `sessions/2026-12-03-L0016-2.json`.

- Current state: the f\* 0.44 loop going down from Gamma 6.0 (E0206) failed
  at cycle 71 of its 100-cycle start, on overlapping spheres, after 33
  CPU-hours (`evidence/E0206-interim-4.json`). Its twin going up matches it
  exactly for 70 cycles and is left to run (D0228).
- So at most 4 of the 10 Gamma 6.0 starts can complete, against 7
  expected: E0206's first expectation is falsified.
- Next: the three E0206 loops still running end by about Dec 3 21:20Z;
  then E0206's outcome and the high-Gamma rows in the pinned figures.

### L0016 (baseline fast pass), service run for the last label job and the patterned-start loops (ran Dec 3 05:09Z)

Started by the service. Summary: `sessions/2026-12-03-L0016.json`.

- Current state: all fifteen continuations of the stored high-Gamma states
  have ended (E0218, supported, `evidence/E0218-results.json`): every one
  of the fourteen that could be labelled, f\* 0.65 to 0.84 and Gamma 5.5
  to 7.0, has a pattern repeating every four cycles. The last, f\* 0.74 at
  Gamma 5.5, stopped with the clock stuck after 13 cycles and was
  labelled over those cycles (D0224).
- Started from their own patterned layer near Gamma 4, f\* 0.30, 0.33 and
  0.38 all failed in the 100-cycle Gamma 6.0 start (E0214, falsified):
  0.33 on overlapping spheres at cycle 95, the others with the clock
  stuck at cycles 59 and 23.
- f\* 0.44 (E0206) is not stuck as reported before: it is at cycle 65 of
  its start.
- Next: the four E0206 loops still running end by about Dec 3 21:20Z;
  then E0206's outcome and the high-Gamma rows in the pinned figures.

### L0016 (baseline fast pass), service run for two more ended label jobs (ran Dec 2 23:12Z)

Started by the service. Summary: `sessions/2026-12-02-L0016-4.json`.

- Current state: thirteen stored high-Gamma states (f\* 0.65 to 0.84,
  Gamma 5.6 to 7.0) continued with height fields kept and labelled all
  have patterns repeating every four cycles
  (`evidence/E0218-interim-3.json`). New: f\* 0.74 at Gamma 7.0, near the
  1998 paper's hexagon point, repeats every four cycles (a network of
  polygonal cells alternating with spots by eye, labelled mixed); f\* 0.65
  at Gamma 6.0 completed and repeats every four cycles too.
- Twelve of fifteen continuations completed, so E0218's "12 of 15
  complete" holds; the previous run's "needs all three" was wrong (it
  needed two).
- Next: the last continuation (f\* 0.74, Gamma 5.5) is still running; then
  E0218's results and outcome.

### L0016 (baseline fast pass), service run for two ended label jobs (ran Dec 2 21:27Z)

Started by the service. Summary: `sessions/2026-12-02-L0016-3.json`.

- Current state: eleven stored high-Gamma states (f\* 0.65 to 0.84, Gamma
  5.6 to 7.0) continued with height fields kept all have patterns
  repeating every four cycles (`evidence/E0218-interim-2.json`). At f\*
  0.84, Gamma 7.0 the pattern is hexagonal cells with a band of stripes, and
  the layer's flight there itself has a four-cycle part. f\* 0.65 at Gamma
  5.9 stopped with the clock stuck after 13 cycles; it was labelled from
  those (D0207).
- Pictures of all eleven are in `evidence/E0218-states.png`, for Chris to
  judge stripes at the 1998 paper's stripe point (Gamma 6.0, f\* 0.84).
- Next: three continuations still running; if any fails, E0218's "12 of 15
  complete" is falsified.

### L0016 (baseline fast pass), service run for ten ended label jobs (ran Dec 2 20:25Z)

Started by the service. Summary: `sessions/2026-12-02-L0016-2.json`.

- Current state: nine stored high-Gamma states (f\* 0.74 and 0.84, Gamma
  5.6 to 6.5) continued 25 cycles with height fields kept all have
  patterns repeating every four cycles (share 0.92 to 0.96), as in the
  1998 paper; at its stripe point (Gamma 6.0, f\* 0.84) they are labelled
  mixed, not stripes. f\* 0.84 at Gamma 5.6 stopped with the clock stuck
  after 2 cycles (`evidence/E0218-interim-1.json`).
- The centre-of-mass motion cannot stand in for the loops' missing pattern
  labels: its four-cycle part is at most 4% of its two-cycle part even
  where the pattern repeats every four cycles (D0204).
- Next: five continuations still running (Gamma 7.0 at f\* 0.74 and 0.84;
  f\* 0.74 at 5.5; f\* 0.65 at 6.0 and 5.9); then judge E0218 and draw the
  states next to the paper's points.

### L0016 (baseline fast pass), service run for thirteen failed Gamma-6 jobs (ran Dec 2 19:17Z)

Started by the service. Summary: `sessions/2026-12-02-L0016.json`.

- Current state: of the Gamma 6.0 starts of the unmodified engine, only
  f\* 0.65, 0.74 and 0.84 completed. f\* 0.27 to 0.38, 0.50 and 0.57 failed
  (frozen time or overlapping spheres), and f\* 0.44 is stuck. Restarting
  f\* 0.30 and 0.38 from their own patterned layer also failed (E0214).
  The f\* 0.74 and 0.84 up loops reached 7.0 and came back to about 5.5
  (`evidence/E0206-interim-3.json`).
- None of these jobs kept height fields: the loop scripts did not set
  SEQUEL_FIELD_FRAMES. The scripts are fixed. Fifteen Hatteras jobs
  continue the stored states between Gamma 5.5 and 7.0 with fields kept,
  to get period and shape labels (E0218, D0200).
- Next: label those states as they end; pictures next to the 1998
  paper's high-Gamma points.

### L0016 (baseline fast pass), service run for a failed Gamma-6 job (ran Dec 2 02:28Z)

Started by the service (the f\* 0.74 down loop of E0206 ended FAILED).
Summary: `sessions/2026-12-01-L0016-4.json`.

- Current state: going down from its Gamma 6 start, f\* 0.74 completed
  Gamma 5.9 to 5.6 and then stopped on overlapping spheres in the first
  cycle at 5.5, after three CPU-hours in that one cycle
  (`evidence/E0206-interim-2.json`). Starts at f\* 0.27, 0.44, 0.50 and
  0.65 have written no checkpoint for about five hours, 0.57 for one; only
  0.74 and 0.84 have finished theirs.
- f\* 0.30, 0.33 and 0.38 restarted at Gamma 6 from their own patterned
  layer of the baseline loops near Gamma 4 (D0195, E0214, six Hatteras
  jobs), instead of waiting for a neighbouring frequency.
- Next: a timer at about 08:40Z checks the stalls and the first restarted
  holds; finished loops get period and shape labels and pictures.

### L0016 (baseline fast pass), service run for failed Gamma-6 jobs (ran Dec 1 23:18Z)

Started by the service (six E0206 jobs ended FAILED). Summary:
`sessions/2026-12-01-L0016-3.json`.

- Started at Gamma 6, the unmodified engine stopped on two overlapping
  spheres within its first 13 cycles at f\* 0.30, 0.33 and 0.38, on both the
  down and up loops (`evidence/E0206-interim.json`). Not resubmitted as is;
  these frequencies will start from a patterned Gamma-6 layer of a
  neighbouring frequency once one exists (D0192).
- Fourteen loops still running; f\* 0.74 is past its 100-cycle start.
- Line state corrected after the checker's review: at the paper's hexagon
  point (f\* 0.38, Gamma 4.0) the baseline is only partly hexagonal; its
  onset (2.6 to 2.8) is above the paper's 2.3 to 2.45 at f\* 0.4 and up.

### L0016 (baseline fast pass), Chris's instructions of Nov 30 and Dec 1: comparison with the 1998 paper, pictures, high Gamma (ran Dec 1 21:11Z)

Started by Chris (service start). Summary: `sessions/2026-12-01-L0016.json`.

- Pictures pinned: `lines/L0016/pinned/pattern-grid.png` (every 0.2 in
  Gamma, both branches, nine frequencies, each with the automatic label) and
  `lines/L0016/pinned/near-paper-points.png` (two consecutive cycles near
  the paper's Fig. 1 points (a) to (d)). Evidence `evidence/E0207-results.json`.
- By eye against the 1998 paper (one seed, 25-cycle steps): squares at
  f\* 0.30 to 0.33 near Gamma 3, stripes at 0.38 to 0.50 (its Fig. 1(b)),
  and hexagonal cells at Gamma about 4.0 at f\* 0.44 to 0.84 match. At
  f\* 0.30 to 0.33 the layer makes stripes from Gamma 3.2 to 4.2 where the
  paper has squares then hexagons; at f\* 0.57 to 0.84 short cells or
  labyrinths, not ordered stripes.
- The automatic label's 0.5 D^2 strength threshold hides visible patterns at
  f\* 0.5 and above; the pinned phase diagram understates them.
- Twenty baseline loops started at Gamma 6.0 (down to 4.0; up to 7.0 and back
  to 5.0) at all ten f\* are running on Hatteras (E0206) for the
  every-four-cycle patterns; a timer restarts the line to collect them.

### L0016 (baseline fast pass), Chris's instruction of Nov 29: the phase diagram (ran Nov 30 05:44Z)

Started by Chris. Summary: `sessions/2026-11-30-L0016.json`.

- The pinned phase diagram is drawn: `lines/L0016/pinned/phase-diagram.svg`
  (script `tools/l0016_phase_diagram.py`). It covers all 462 completed steps
  of the ten baseline loops (E0073) plus the 19 steps that did not finish.
  Each step's pattern was labelled by script on Hatteras (E0170).
- One seed, 25 unsettled cycles a step. Strong patterns only at f\* 0.30 to
  0.38: squares low on the way down, stripes above them and on the way up.
  At f\* 0.44 to 0.84 the layer is at most weakly patterned between Gamma 2.2
  and about 4.1. Patterns shorter than 12.5 D are not measured.
- Next: waiting for Chris on whether the figure is right and whether to
  close the line.
### L0014 (fast pass, friction off), Chris's instruction of Nov 29: generate the pinned artifacts (ran Nov 30 05:43Z)

Started by Chris (service start). Summary: `sessions/2026-11-30-L0014.json`.

- Both pinned figures drawn from recorded data by `tools/l0014_pinned.py`:
  `lines/L0014/pinned/phase-diagram.svg` (Gamma against f*, every one of
  the 2130 steps marked by its pattern shape label) and
  `lines/L0014/pinned/hysteresis-diagrams.svg` (amplitude going up and
  down in Gamma, one panel per frequency).
- For the phase diagram, every step of the ten loops was labelled with the
  fixed shape classifier (E0169, `evidence/E0169-results.json`); it agrees
  step for step with the earlier onset survey (E0144). Without friction, in
  25-cycle steps, no pattern forms below Gamma about 4 at f* 0.50 and
  above, so no high-frequency stripes; higher up there are squares at
  f* 0.57, and what this label called stripes at 0.74 is a kink (corrected
  in the next run, E0186). Most patterned steps are labelled 'mixed'.
- Near onset the way down stays patterned 0.1 to 0.15 in Gamma below the
  way up at f* 0.30 to 0.38 and to the bottom of the loop at 0.27; one seed
  at the fast rate, so possibly ramp lag (L0017 tests it).

### L0014 (fast pass, friction off), Chris's answers of Nov 30: one-panel diagram, close the line (ran Dec 1 00:08Z)

Started by Chris (service start). Summary: `sessions/2026-11-30-L0014-3.json`. Line closed.

- The pinned phase diagram is now one panel: the mark shows what the layer
  does (pattern shape, kink, flat), its colour how often the pattern
  repeats (every cycle, every two, every four, unsteady). Flat layers that
  land every other cycle (the subharmonic flat layer) are drawn as blue
  rings.
- Correction to the run before: the friction comparison does not go
  against Chris's dissipation idea. Below Gamma about 3.75 friction gives
  stronger patterns (about 1.2 to 1.8 times the height variation, 1.4 to 3.2
  times the variance, at f* 0.30 to 0.44). Above it, once the layer lands
  every other cycle, the pattern with friction fades by 2.3 to 4.5 times in
  variance at f* 0.44 to 0.65 before the run stops, while without friction
  it does not (E0193). The run stops before the layer is flat, and the last
  step before each stop is 13 to 21 times as costly, so this is a trend,
  not a flat layer.

### L0014 (fast pass, friction off), Chris's answer of Nov 30: f/2 and f/4 on the diagram, images, kinks, the missing subharmonic flat (ran Nov 30 17:42Z)

Started by Chris (service start). Summary: `sessions/2026-11-30-L0014-2.json`.

- Every stored step now has a period label (repeats every cycle, every two
  (f/2), every four (f/4), or unsteady) for the pattern and for the
  box-scale structure, plus a kink label (E0186). The pinned phase diagram
  shows them in three panels, and a new pinned figure shows eight
  representative height maps over four cycles.
- Without friction, patterns repeat every two cycles below Gamma about 4.5,
  and every four cycles from Gamma 4.3 to 5.15 at f* 0.57 to 0.84; at
  f* 0.27 to 0.44 above Gamma 4.5 they are unsteady.
- A subharmonic flat layer exists at f* 0.50 to 0.84 between Gamma about
  3.8 and 5.15 (uniform at 0.65 and 0.84, split by a kink at 0.74; the
  earlier 'stripes at 0.74' were that kink). At f* 0.27 to 0.44 patterns
  persist through that range, so there is no flat stage.
- Matched with the friction baseline where both run (to Gamma 4.05 to 4.4),
  friction makes patterns stronger, not weaker (E0187), so missing
  dissipation does not explain the missing flat stage there. One seed,
  25-cycle steps.

### L0020 (grapenuts), Chris's instruction of Nov 29: tune stiffness and kick step until every check passes (ran Nov 30 03:11Z)

Started by Chris (service start). Summary: `sessions/2026-11-29-L0020.json`.

- One isolated spring collision always gains a little energy against the
  books once the springs' dissipation is counted: about 2e-3 of throughput at
  grapenuts' default 20 kicks per contact time, falling roughly as the square
  of the step, and the same at every stiffness for head-on collisions
  (E0156). At 1280 kicks it is still 3e-7 to 7e-6, so meeting the referee's
  1e-8 per collision would need about 10,000 kicks.
- In 2D depth-5 layers the error falls with both settings, since stiffer
  springs also make fewer touches into springs (E0157, E0159). Gamma 3.5,
  f\* 0.5 meets 1e-8 in every cycle at stiffness 1e10 with 1280 kicks.
  Gamma 5, f\* 0.3 does not: its worst cycle there is -1e-7. First deep-layer
  results (depth 15, 80 kicks) are about 100 times worse and cost 31 to 78
  CPU-seconds per cycle (E0158, running).
- On Hatteras: the deep scaling runs (E0158), the full grid at stiffness 1e10
  with 320 kicks, seed 1 (E0160), and two backed-off settings, stiffness 1e9
  and 1e8 at 80 kicks, seed 1 (E0161). Next run: collect them, decide the
  energy check (1e-8 or the fallback Chris gave), judge bulk with
  `tools/tune_judge.py`, add seeds 2 and 3 where seed 1 passes.

### L0018 (wider box), Chris's answer of Nov 29: resume the cancelled friction-off loops (ran Nov 30 02:17Z)

Started by Chris. Summary: `sessions/2026-11-29-L0018.json`.

- The seven width-200 friction-off loops cancelled on Nov 26 at about 101
  CPU-hours each (f\* 0.57 to 0.27, D0094) were resumed on Hatteras as E0149
  (jobs 166343, 166344, 166345, 166349, 166354, 166357, 166359), each from
  its cancelled run folder (A0204 to A0210), with no total CPU cap (Chris:
  ignore the caps) and the loop's own 4 CPU-hour per-step cap unchanged
  (D0117). About 400 more CPU-hours in all (checker's pricing of the
  remaining steps). B0009 resolved.
- The frictionless engine branch (method/mu0-unmodified) is gone from the
  repository, so the resumed loops run main's engine with friction set to
  zero at run time (D0118, as L0017's D0115): same model, trajectories not
  bit-identical.

### L0018 (wider box), first resumed friction-off loop collected (ran Nov 30 11:27Z)

Started by the service (job 166343 of E0149 ended). Summary:
`sessions/2026-11-30-L0018.json`.

- Current state: the f\* 0.57 friction-off loop at width 200 is complete:
  all 213 steps with no stop, as at width 100; its 13 resumed steps ran with
  friction zero, the costliest at 0.95 CPU-hours (cap 4); 110.1 CPU-hours for
  the loop (evidence/E0149-results.json, artifact A0459). Four of ten
  friction-off loops are now complete; six are running with no stop so far.
- Correction (D0136): steps in these loops have used up to 3.2 CPU-hours,
  not "about 1" as D0117 said; a step stopped by its 4 CPU-hour cap will be
  resumed with a larger cap.
- Next: collect the other six with `tools/collect_e0149.py` as they end
  (f\* 0.50 in about 9 hours, f\* 0.27 in about six days), regenerate the
  pinned table, then write the friction-off outcomes and measure pattern
  onset at both widths.

### L0018 (wider box), two more resumed friction-off loops collected (ran Dec 1 04:54Z)

Started by the service (job 166345 of E0149 ended). Summary:
`sessions/2026-11-30-L0018-3.json`.

- Current state: the f\* 0.50 and 0.44 friction-off loops at width 200 are
  complete: all 213 steps each with no stop, as at width 100; every resumed
  step ran with friction zero, the costliest at 1.36 CPU-hours (cap 4);
  117.3 and 127.5 CPU-hours a loop (evidence/E0149-results.json, artifacts
  A0657 and A0677). Six of ten friction-off loops are complete; four (f\*
  0.38 to 0.27) are running with no stop so far.
- Next: collect those four with `tools/collect_e0149.py` as they end (f\*
  0.38 in about half a day, f\* 0.27 in about three days), then write the
  friction-off outcomes and measure pattern onset at both widths.

### L0017 (slow loops), f\* 0.27: both window edges hold from three starting states; the nudge without friction is not a second method (ran Dec 6 09:01Z)

Started by the service (jobs 168269 and 168271 of E0276 ended). Summary: `sessions/2026-12-06-L0017.json`.

- Current state: squares of quench seeds 16 and 17, stepped from 1.85 to 1.8
  and then to 1.775 (f\* 0.27, no friction), held intact for 1000 cycles
  (last-100 amplitude 1.29 D, as seed 1); with the from-below runs, both
  states persist from 1.775 to 1.825 from three starting states each. E0276
  supported (`evidence/E0276-results.json`). A 4-cycle local pilot of the
  default second method, the nudge with friction off, found it moves spheres
  after 80% of plate collisions but only by round-off (never over 1e-12 D),
  so its run is another chaotic sample of the same engine, not a second way
  of handling contacts (E0284, E0285).
- Next: waiting for Chris's choice of second contact method (question of
  Dec 4); no jobs in flight.

### L0017 (slow loops), f\* 0.27: the window's upper edge holds for two more starting states (ran Dec 6 03:30Z)

Started by the service (jobs 168267 and 168268 of E0276 ended). Summary: `sessions/2026-12-05-L0017-3.json`.

- Current state: the flat layers of seeds 2 and 3 at Gamma 1.8 (f\* 0.27, no
  friction), stepped to 1.825, stayed flat for 1000 cycles (last-100
  amplitude 0.055 and 0.051 D, band variance 0.12 and 0.11), like seed 1; so
  no squares from below at 1.825 in three of three runs. Engine checks clean,
  continuity exact, copied files match. Evidence `evidence/E0276-results.json`
  (interim, 2 of 4 jobs). Pinned amplitude plot has the two new points.
- Next: the two from-above runs (quench seeds 16, 17: squares at 1.775, jobs
  168269 and 168271) end about Dec 6 09:30Z; then E0276's outcome, then the
  second contact-method check.

### L0017 (slow loops), f\* 0.27: the 1.75 patches decay, layer flat after 2000 cycles; edge repeats submitted (ran Dec 5 12:49Z)

Started by the service (job 168136, E0270, ended). Summary: `sessions/2026-12-05-L0017-2.json`.

- Current state: coming down from the Gamma 1.8 squares to 1.75 (f\* 0.27,
  no friction), the raised and sunken patches left after the squares broke
  up lasted about 1000 cycles more, wandered, and vanished; after 2000
  cycles the layer is flat (last-100 amplitude 0.045 D, band variance 0.047),
  as E0270 predicted. Not lasting oscillons. Window for seed 1: at least
  1.775 to 1.825 (about 3 percent of Gamma), at most from above 1.75 to below
  1.85 (about 6 percent). Pinned amplitude plot's 1.75 point now the
  2000-cycle value.
- Next: E0276 (four Hatteras jobs, about a day) repeats the inner edges from
  other starting states: seeds 2 and 3 flat at 1.8 taken to 1.825; quench
  seeds 16 and 17 squares at 1.85 taken to 1.8 then 1.775. Then the second
  contact-method check.

### L0017 (slow loops), f\* 0.27 window measured: squares die at 1.725, window 1.775-1.825 at least (ran Dec 5 07:46Z)

Started by the service (job 168008, E0260, ended). Summary: `sessions/2026-12-05-L0017.json`.

- Current state: the squares brought down from Gamma 1.8 to 1.725 (f\* 0.27,
  no friction) are gone within 200 cycles (last-100 amplitude 0.043 D, band
  variance 0.042: flat), as predicted. E0260 is complete: falsified by its
  way-up prediction only (no squares at 1.825 within 1000 cycles). The
  window where flat and squares both persist is at least 1.775 to 1.825
  (about 3 percent of Gamma) and at most 1.725 to 1.85 (about 7 percent),
  one run per Gamma. `tools/l0017_localized.py` read drive phase 0 instead
  of the documented phase 3; fixed, and all four runs' patch counts redone
  (1.75: 4-8 raised and 3-4 sunken patches, 5-23 D across, sign flip -0.67,
  same as the intact squares). Mode strengths now from the committed
  `tools/l0017_mode_amplitudes.py` (D0281). Pinned amplitude plot: new
  point, legend fixed (open triangles = seed 1 at a new Gamma).
- Next: collect 168136 (E0270, 1.75 continued, about Dec 5 13:00Z); then
  two more initial conditions at the window edges and the second contact
  method check.

### L0017 (slow loops), f\* 0.27 window from below: no squares at 1.825 either (ran Dec 4 21:53Z)

Started by the service (job 168009, E0260, ended). Summary: `sessions/2026-12-04-L0017-4.json`.

- Current state: coming up from the flat layer at Gamma 1.8 (f\* 0.27, no
  friction), the layer stays flat at 1.825 through 1000 cycles (last-100
  amplitude 0.052 D, band variance 0.107), so squares first form coming
  from below between 1.825 and 1.85; the prediction that they form at 1.825
  is falsified. A weak undulation half the box wide (50 D) grew to about
  0.37 D by cycle 500 and held; the squares' 33 D wavelength stayed at the
  flat level. The window where flat and squares both persist is about 1.775
  to 1.825 (about 3 percent of Gamma) so far. Evidence
  `evidence/E0260-results.json`, snapshots `evidence/E0260-snapshots-up.svg`;
  filled triangle added to the pinned amplitude plot. The 1.75 patches are
  now described as a chain of alternating peaks and craters left from the
  squares (checker's Dec 4 finding).
- Next: collect 168008 (way down 1.725) and 168136 (E0270, 1.75 continued)
  when they end, then write E0260's outcome.

### L0017 (slow loops), f\* 0.27 window, first two runs from above: squares hold at 1.775, break up at 1.75 (ran Dec 4 20:48Z)

Started by the service (job 168003, E0260, ended; 168005 had also ended). Summary: `sessions/2026-12-04-L0017-3.json`.

- Current state: coming down from squares at Gamma 1.8 (f\* 0.27, no
  friction), squares hold at 1.775 through 1000 cycles (1.29 D, steady). At
  1.75 they break up between about cycles 200 and 500, and two or three
  isolated patches remain to cycle 1000 that flip between peak and crater
  every cycle, like oscillons (term T0125); amplitude 0.487 D, unresolved by
  the registered rule. Evidence `evidence/E0260-results.json`, snapshots
  `evidence/E0260-snapshots.svg`; open triangles added to the pinned
  amplitude plot. The way-down 1.725 and way-up 1.825 runs are still running.
- Next: 1000 more cycles at 1.75 (E0270, Hatteras job 168136, about 16
  CPU-hours) decide whether the patches last; collect 168008 and 168009 when
  they end (they restart the line).

### L0017 (slow loops), f\* 0.33 loop finished: no gap anywhere (ran Dec 4 12:48Z)

Started by the service (job 167998, E0259, ended). Summary: `sessions/2026-12-04-L0017-2.json`.

- Current state: the f\* 0.33 loop's last two way-down steps (Gamma 1.65 and
  1.6) settled flat in 200 cycles, gaps +0.005 and +0.003 D over the last 100
  cycles (E0259, 7.4 CPU-hours). The whole 25-step loop has no gap above
  0.053 D; copied steps unchanged (46 checksums match). Evidence
  `evidence/E0259-results.json`, `evidence/E0259-shape.json`; both pinned
  figures redrawn with the whole loop. The rest of the line's state is as in
  the run below.
- Next: the four runs measuring the f\* 0.27 hysteresis window (E0260) are
  still running on Hatteras and restart the line when they end.

### L0017 (slow loops), long runs at the square frequencies collected: the gaps hold (ran Dec 4 05:08Z)

Started by the service (six job ends). Summary: `sessions/2026-12-04-L0017.json`.

- Current state: without friction this engine shows hysteresis where squares
  form and none where stripes form. At f\* 0.27, Gamma 1.8, three runs coming
  from below form no squares within 1000 cycles (last 100 cycles 0.048 to
  0.057 D, band variance about 0.05, late slopes 0.001 to 0.003 D per 100
  cycles; E0231), while squares hold there coming from above (1.38 D). At
  f\* 0.30, Gamma 1.85 the gap held after 1000 more cycles on each branch
  (0.054 up, 0.882 down; E0230, one seed). The f\* 0.33 loop (E0146, 23 of
  25 steps; stopped by its CPU cap) has no gap above 0.053 D, onset 1.85 to
  1.9 both ways. Evidence `evidence/E0231-results.json`,
  `evidence/E0230-results.json`, `evidence/E0146-results.json`; both pinned
  figures redrawn (the pattern figure now from the settled loops).
- One way of handling contacts and, at f\* 0.30, one seed: not yet a
  physical-result claim.
- Next: four runs measure the width of the hysteresis window at f\* 0.27
  (way down to 1.775, 1.75, 1.725 and way up to 1.825, 1000 cycles each;
  E0260, ending about Dec 5); the f\* 0.33 loop's last two steps finish
  without the cap (E0259). Then more initial conditions at the window edges
  and a second way of handling contacts (asked of Chris).

### L0017 (slow loops), f* 0.38 Gamma 2.0 continuation collected: the gap closed (ran Dec 3 09:22Z)

Started by the service (job 167706 ended). Summary: `sessions/2026-12-03-L0017-3.json`.

- Current state: the way-down Gamma 2.0 step of the f\* 0.38 loop, run
  1000 cycles longer (E0228), lost its stripes in about 500 cycles: last
  100 cycles 0.1005 D against 0.110 on the way up (registered 'decayed'
  limit 0.17), cycles 600-800 and 800-1000 at 0.101 and 0.103. Continuation
  exact; copied steps match the loop's checksums. So f\* 0.38 (stripes), like
  0.44, shows no hysteresis without friction (one seed). Evidence
  `evidence/E0228-results.json`, `-snapshots.png`. Pinned amplitude plot
  redrawn with the continuation's point.
- Checker's point on the 1000-cycle 'flat' rule answered by D0231: each
  E0231 run's late slope is reported beside its verdict, and 'flat' is
  worded as 'no squares within 1000 cycles'.
- Next: collect E0230 (f\* 0.30, Gamma 1.85, both branches, today about
  15:00 to 17:00Z) and E0231 (f\* 0.27, Gamma 1.8, Dec 4).

### L0017 (slow loops), f* 0.27 loop collected: squares, a gap at Gamma 1.8 only (ran Dec 3 07:55Z)

Started by the service (job 166325 ended). Summary: `sessions/2026-12-03-L0017-2.json`.

- Current state: the settle-then-step loop at f\* 0.27 without friction
  (E0147, one seed) finished all 17 steps, every one settled (200 to 500
  cycles), no slow episodes, clean energy audits. Every patterned step is
  squares (13 of 13, wavelength 33 D). The way up and way down agree within
  0.005 D over the last 100 cycles everywhere except Gamma 1.8: way up flat
  (0.055 D, 300 cycles), way down squares (1.381, steady). The quench test
  (E0162) agrees: the dropped square pattern holds at 1.8 (1.380) and dies at
  1.7. Both are inconclusive by their registered rules (gap at one Gamma
  only; the predictions fail at 1.8 as worded). Evidence
  `evidence/E0147-results.json`, `-shape.json`, `-shape-strip.png`,
  `evidence/E0162-results.json`.
- The way up at 1.85 stayed flat for 200 cycles before squares formed, so
  the flat way up at 1.8 may be too short: three runs of 1000 cycles at 1.8
  test it (E0231, D0230; Hatteras jobs 167743 continuing the way up, 167744
  and 167745 new seeds 2 and 3; about 65 CPU-hours).
- Next: judge E0231 when it ends (about Dec 4 01:00 to 09:00Z); collect
  E0228 and E0230 as they end today.

### L0017 (slow loops), f* 0.30 loop collected: a gap at Gamma 1.85 to 1.95 (ran Dec 3 05:28Z)

Started by the service (job 166481 ended). Summary: `sessions/2026-12-03-L0017.json`.

- Current state: the settle-then-step loop at f* 0.30 without friction
  (E0163, one seed) finished all 25 steps, every one settled (200 to 450
  cycles), no slow episodes, clean energy audits. It makes squares (11 of 14
  patterned steps, wavelength 33 D). Unlike f* 0.44 and 0.38, the way down
  sits above the way up at three neighbouring Gammas over the last 100
  cycles: 1.85 (0.07 up, flat; 0.90 down, squares), 1.9 (0.95 against 1.10)
  and 1.95 (1.03 against 1.11). The pattern appears at 1.9 on the way up and
  vanishes between 1.85 and 1.8 on the way down. By the registered rule the
  no-hysteresis prediction is falsified; one seed, one contact method, so no
  claim. Evidence `evidence/E0163-results.json`, `-shape.json`,
  `-shape-strip.png`, `-onset-detail.json`.
- Both 1.85 steps were still drifting toward each other, so each is run a
  fixed 1000 cycles more (E0230, D0227; Hatteras jobs 167727 way up, 167728
  way down, about 20 CPU-hours together).
- Pinned amplitude plot gains an f* 0.30 panel; quench legend reworded to
  "pattern from Gamma 2.2" (checker, Dec 2).
- Next: collect E0228 (f* 0.38, ~11:30Z) and E0230; judge both gaps.

### L0017 (slow loops), f* 0.38 loop and the Gamma 1.85 repeat seeds collected (ran Dec 3 02:04Z)

Started by the service (job 166323 ended). Summary: `sessions/2026-12-02-L0017-2.json`.

- Current state: the settle-then-step loop at f* 0.38 without friction (E0145,
  one seed) finished all 25 steps, every one settled (200 to 600 cycles), no
  slow episodes, clean energy audits. It makes stripes (11 of 12 patterned
  steps, wavelength 25 D). Way up and way down agree within 0.03 D over the
  last 100 cycles everywhere except Gamma 2.0: way up 0.11 D (nearly flat),
  way down 0.45 D (stripes). That way-down step was still fading (about
  0.016 D per 100 cycles) when the stopping rule ended it. By the registered
  rule (a gap at two neighbouring Gammas) the no-hysteresis prediction holds;
  the single gap is under test (D0222). Evidence `evidence/E0145-results.json`,
  shapes `evidence/E0145-shape.json` and `evidence/E0145-shape-strip.png`.
- Two more seeds of the quench test to Gamma 1.85 at f* 0.27 (E0202) both end
  as a locked square lattice, 1.52 D, the same as the first seed. In one seed
  the 2.2 start was a mixed pattern, so by its registration it is not judged;
  squares formed after the drop anyway. Evidence `evidence/E0202-results.json`.
- Started: 1000 more cycles of the f* 0.38 way-down Gamma 2.0 step (E0228,
  Hatteras job 167706, about 9 CPU-hours, ends about 11:30Z Dec 3; D0223).
- Pinned amplitude plot redrawn with the f* 0.38 loop and the new seeds.
- Next: collect E0228; the f* 0.27 and 0.30 loops (E0147, E0163) are on their
  last step, so the settled way up for the quench comparison comes soon.

### L0017 (slow loops), Gamma 1.95 quench continuation collected: patterned but not locked (ran Dec 1 16:56Z)

Started by the service (job 167125 ended). Summary: `sessions/2026-12-01-L0017-3.json`.

- The square pattern dropped from Gamma 2.2 to 1.95 at f* 0.27 (no friction,
  one seed), continued to 800 cycles after the drop (E0203), did not lock
  into a lattice as at 1.8 to 1.9: amplitude 1.16 D over the last 100 cycles,
  varying by 0.16 D between 25-cycle blocks (registered limit 0.05), shape
  between squares and short stripes, cells with defects still moving. It is
  far from flat. Registered hypothesis ("locks") falsified. Evidence
  `evidence/E0203-results.json`, snapshots `evidence/E0203-snapshots.png`.
- The pinned amplitude plot now uses the continuation's 1.95 value, and its
  quench legend says how long each run went after the drop instead of "held"
  (checker's finding).
- Still waiting: the two new 1.85 seeds (E0202, ends restart the line) and
  the f* 0.27 loop's way up (E0147, about Dec 4).

### L0017 (slow loops), Gamma 1.8 quench continuation collected: the pattern held (ran Dec 1 11:47Z)

Started by the service (job 166967 ended). Summary: `sessions/2026-12-01-L0017-2.json`.

- The square pattern dropped from Gamma 2.2 to 1.8 at f* 0.27 (no friction,
  one seed), continued 400 cycles (E0196), did not fade: its patches of
  squares healed into a clean, steady square lattice, amplitude 1.38 D over
  the last 100 cycles (wander 0.006 D). The dip to 0.74 D at the end of the
  first 300 cycles was a transient. Evidence `evidence/E0196-results.json`,
  snapshots `evidence/E0196-snapshots.png`.
- So the dropped square pattern survives at 1.8, 1.85, 1.9 and 1.95 and dies
  only at 1.7. Still one seed per Gamma; not yet compared with the settled
  way up (E0147, about Dec 4), so not called hysteresis.
- Started on Hatteras, as the checker asked: the 1.85 drop with two new seeds
  (E0202, jobs 167121 and 167123) and 400 more cycles of the 1.95 run (E0203,
  job 167125), which was weaker than 1.85 and 1.9. Pinned amplitude plot
  redrawn with the new 1.8 value.

### L0017 (slow loops), last quench run collected, Gamma 1.8 run continued (ran Dec 1 05:08Z)

Started by the service (quench job 166480 ended, and this line's timer).
Summary: `sessions/2026-12-01-L0017.json`.

- Quench-from-pattern test at f* 0.27 (E0162), all five runs finished: the
  square pattern dropped from Gamma 2.2 to 1.95 stays a disordered, moving
  square pattern (amplitude over the last 100 cycles 1.11 D, between 1.03
  and 1.27 from one 25-cycle block to the next), weaker than the clean,
  unchanging lattices at 1.85 and 1.9. Evidence `evidence/E0162-interim.json`,
  snapshots `evidence/E0162-snapshots.png`.
- Checker's challenge answered: the 1.8 run, still fading when it stopped,
  is continued 400 more cycles from its last checkpoint (E0196, Hatteras job
  166967, about 8 CPU-hours); the line state now calls 1.8 unresolved and
  says correctly that 1.7, 1.8 and 1.85 were below the patterned threshold
  on the fast pass's way up.
- Not judged: the settled way up of the f* 0.27 loop (E0147, now on Gamma
  1.9) is readable only when that job ends, about Dec 4.

### L0017 (slow loops), two more quench runs collected (ran Nov 30 10:16Z)

Started by the service (quench jobs 166476 and 166477 ended). Summary:
`sessions/2026-11-30-L0017-3.json`.

- Quench-from-pattern test at f* 0.27 (E0162), four of five runs: a square
  pattern settled at Gamma 2.2 and dropped straight to a lower Gamma goes
  flat within 25 cycles at 1.7 (amplitude over the last 100 cycles 0.03 D),
  keeps patches of squares with defects at 1.8 (0.93), and survives intact at
  1.85 and 1.9 (1.52, 1.63). Evidence `evidence/E0162-interim.json`,
  snapshots `evidence/E0162-snapshots.png`. Not judged: the settled way up
  of the f* 0.27 loop (E0147) is readable only when that job ends (about
  Dec 4); the 1.95 run is still going.
- Pinned amplitude plot now shows the quench runs on the f* 0.27 panel.

### L0017 (slow loops), two quench runs collected (ran Nov 30 09:10Z)

Started by the service (quench jobs 166478 and 166479 ended). Summary:
`sessions/2026-11-30-L0017-2.json`.

- Quench-from-pattern test at f* 0.27 (E0162), two of five runs: a square
  pattern settled at Gamma 2.2 and dropped to 1.85 or 1.9 stays square
  (wavelength 33 D) and nearly as strong (amplitude over the last 100 cycles
  1.52 and 1.63, against 1.63 and 1.62 at 2.2). On the fast pass's way up
  those Gammas were flat or barely patterned. Not yet a hysteresis result:
  the registered comparison is the settled way up of the f* 0.27 loop
  (E0147), which has not reached those Gammas. Evidence:
  `evidence/E0162-interim.json`.
- Checker's challenges answered: per-step CPU cap of the running loops
  recorded, with the rule that a step cut by it is reported as unsettled and
  continued (D0134); time stamps corrected (D0135); Moon protocol table in
  `lines/L0021/pinned/moon-protocols.md` corrected.

### L0017 (slow loops), timer check of the three lower-frequency loops (ran Nov 30 08:08Z)

Started by the service (this line's timer). Summary: `sessions/2026-11-30-L0017.json`.

- All three loops (f* 0.38, 0.33, 0.27) are running and storing height
  snapshots: four kept per cycle plus the first, at every finished step
  (1001 after 250 cycles at f* 0.38). Energy audits clean (worst 1.7e-13).
- Progress after 6.4 hours: each loop has finished its first step and is
  on its second (of 25, 25 and 17). Measured cost: 50 to 58, 79 to 88, and
  111 CPU-seconds a cycle. The two lower-frequency loops will still hit
  their old cap and need continuing. Evidence:
  `evidence/E0145-E0147-check-20261130.json`.
- The quench test and the f* 0.30 loop are running too. Nothing else to do.

### L0017 (slow loops), Chris's answers of Nov 29: Moon check, nudge for friction, no CPU stops (ran Nov 30 04:09Z)

Started by Chris (service start). Summary: `sessions/2026-11-29-L0017-2.json`.

- Two lines opened as proposed (they run once Chris activates them):
  checking Moon et al. 2004 (L0021) and friction and hysteresis, starting
  with the nudge (L0022).
- No CPU stop for this line's loops any more (D0125). The f* 0.30 loop left
  out for cost is running (E0163), and so is a quench test at f* 0.27:
  squares made at Gamma 2.2, then dropped straight to 1.7, 1.8, 1.85, 1.9
  or 1.95 (E0162, five jobs, about a day; D0126).
- The loops at f* 0.33 and 0.27 run at 95 and 120 CPU-seconds a cycle (80
  was assumed). They will stop at their old 95 CPU-hour cap partway down and
  will be continued from their output.
- Moon et al. (2004): their onset loop is in a nearly two-dimensional box,
  with 50 cycles a step, and is weakly hysteretic both with and without
  friction. Their "stripes only without friction" comes from 3D jumps with
  65500 spheres in a box 100 D wide. Table:
  `lines/L0021/pinned/moon-protocols.md`.

### L0017 (slow loops), Chris's instruction of Nov 29: lower frequencies and the pattern that forms (ran Nov 30 01:27Z)

Started by Chris. Summary: `sessions/2026-11-29-L0017.json`.

- Current state: three settle-then-step loops without friction are running on Hatteras, at
  f* 0.38, 0.33 and 0.27 (E0145, E0146, E0147; 60 to 95 CPU-hours each, 2 to 4 days). They
  store height snapshots so the pattern can be read. They run the engine on main with friction
  set to zero at run time, because the old frictionless branch is gone from the repository
  (D0115). A pilot matched the old branch to round-off.
- Pattern, from the existing 25-cycle fast pass (E0144): without friction the layer forms
  squares at f* 0.27 and 0.30, squares and stripes competing at 0.33, and stripes at 0.38 and
  0.44. The wavelength grows from 20 D to 33 D as f* falls. This differs from Moon, Swift and
  Swinney (2004), who found only stripes without friction. The registered labels were
  stricter than the pictures and the prediction was falsified on the way up. Pinned:
  `lines/L0017/pinned/pattern-by-frequency.svg`.
- f* 0.44 re-read over the last 100 cycles of each step (the checker's point): the gap at
  Gamma 2.2 is 0.039 D at 400 cycles a step against 0.021 settled, and at 2.25 it is 0.069
  against 0.048. Both differences are within the wandering. Pinned:
  `lines/L0017/pinned/amplitude-vs-gamma.svg`.
- Next: collect the loops. The friction line Chris described opens once they show no
  hysteresis at the square-pattern frequencies.

### L0015 (nudge fast pass): f\* 0.57 loop complete and labelled; overlap stops counted next to freezes (ran Dec 20 06:25Z)

Started by the end of job 176507. The f\* 0.57 nudge loop finished: down from Gamma 3.0 to 2.2, up
to 7.0, back down to 2.25, every step completed with a clean energy audit
(`evidence/E0291/f057-complete-20261220.json`). Its pattern survey (E0297) reproduced all 64
earlier labels and added 53 on the way down: the pattern goes at 2.85 going down, the step where
it came going up, as for f\* 0.84; stripes last a few steps lower going down (one seed,
provisional; `evidence/E0297-labels.json`). Pinned diagram redrawn. For the checker, overlap stops
are counted next to freezes (`evidence/L0015-stop-kinds-20261220.json`): at 60,000 spheres and
Gamma 4.5 and above the nudge stopped 3 times in 418 steps, the unmodified engine's sudden Gamma
6 starts up to 29 times in 124. f\* 0.38's long Gamma 4.6 cycle is at 297.9 CPU-hours of its own;
a timer reads at 09:35Z whether it passed 300 unfinished. Summary: `sessions/2026-12-20-L0015.json`.

### L0015 (nudge fast pass): f\* 0.44's Gamma 4.6 cycle ended on an overlap after 291 CPU-hours; loop continued from 4.55 to 4.65 (ran Dec 19 13:51Z)

Started by the end of job 176504. The f\* 0.44 loop's long restarted Gamma 4.6 cycle (going up)
stopped at phase 0.900 on a non-physical state: the nudge engine found a sphere pair
overlapping by more than its tolerance, during a slow stretch. That is the first such stop in
the nudge loops; the energy audit was clean to the last finished cycle. The cycle had used
291.3 CPU-hours of its own, so it neither finished nor passed the 300 CPU-hour mark
(`evidence/E0291/f044-step084-20261219.json`). As for the three freezes (D0304), the loop goes
on from 4.55 straight to 4.65 (E0296, job 179296; acted, first cycle audit passes,
`evidence/E0296/start-check-20261219.json`); the last save before the stop is kept (A1097) for
a replay. Pinned diagram marks the step as stopped. f\* 0.38's restarted cycle is at 281.3
CPU-hours own, phase at least 0.875. For the checker: f\* 0.27's 14th Gamma 4.55 cycle finished
at about 495,000 collisions per sphere, an ordinary dear cycle; the summary's per-cycle event
figure carries earlier steps' events, which made it look four times larger
(`evidence/E0291/f027-cycles-20261219.json`). 19 of 25 cycles are done; whether the step ends
before the Dec 22 limit is close. Summary: `sessions/2026-12-19-L0015.json`.

### L0015 (nudge fast pass): fallback timer, nothing to continue; f\* 0.27 pace and Gamma 4.6 phase read (ran Dec 15 21:28Z)

Started by this line's fallback timer for f\* 0.27's 7-day limit; the limit had already started
the line and the loop was continued then (job 176872, running). For the checker, f\* 0.27's
pace is now in evidence (`evidence/E0291/f027-pace-20261215.json`, new
`tools/l0015_f027_pace.py`): 17.84 CPU-hours a cycle on average over its 13 Gamma 4.55 cycles,
about 213 more CPU-hours for the 12 left, so at that pace it ends about Dec 24, after the job's
Dec 22 20:22Z limit; a rough estimate, more likely low than high. Gamma 4.6 restarted cycles
(`evidence/E0291/pace-20261215b.json`): f\* 0.38 193.4 CPU-hours own, phase at least 0.858;
f\* 0.44 203.5 h, at least 0.879; at their last 18 CPU-hours' pace both need more than the
96-107 h left before the 300 CPU-hour mark. f\* 0.30's third 4.6 cycle at least 0.879.
Summary: `sessions/2026-12-15-L0015-2.json`.

### L0015 (nudge fast pass): f\* 0.27 continued past its 7-day limit at Gamma 4.55 up; freeze rates counted per distinct step (ran Dec 15 20:20Z)

Started by the service when the f\* 0.27 job hit its 7-day limit. It stood in its Gamma 4.55
step on the way up, 13 of 25 cycles done and 232 CPU-hours on that step, with no slow stretch
open and no energy gain or audit failure; its last save was 18 minutes old
(`evidence/E0291/limit-20261215-027.json`, summary copied beside it). Continued from that save
on Hatteras (job 176872, limit about Dec 22 20:22Z). For the checker: the freeze survey now
counts each finished step once, since every continuation's folder carries all earlier steps;
the nudge froze in 4 of 1,629 distinct steps (about 2.5 per thousand), the unmodified engine
with friction on main in 1 of 785 (about 1.3, one freeze), and the engine with friction off
in none of about 1,790 (`evidence/L0015-frozen-steps-20261215b.json`). Summary:
`sessions/2026-12-15-L0015.json`.

### L0015 (nudge fast pass): all seven continuations resumed from their saves; Gamma 4.6 restarted cycles still crawling; freeze count corrected to twelve (ran Dec 15 02:55Z)

Started by this line's timer. All seven loops continued on Dec 14 resumed from their own
saves: each is in the same step with CPU, saves and finished cycles counting on from the
limit values (`evidence/E0291/resume-check-20261215.json`). The restarted Gamma 4.6 cycles
now stand at 175 CPU-hours of their own (f\* 0.38, phase at least 0.850) and 185
(f\* 0.44, at least 0.875); over the last six and a half CPU-hours each moved about 0.002
of a cycle, a pace that would need 350 to 410 more CPU-hours against 115 to 125 of headroom
before the 300-hour mark (`evidence/E0291/pace-20261215.json`; the pace has varied about
threefold between readings). For the checker: the frozen-step search now covers every
summary in the mirror and local runs; the 3D record has twelve distinct freezes, eight in
the unmodified engine and four in the nudge, near the turn of the cycle (phase 0.88 to
0.98, and one at 0.04) (`evidence/L0015-frozen-steps-20261215.json`). Next: f\* 0.27 at
its limit about Dec 15 20:07Z (fallback timer 20:40Z). Summary:
`sessions/2026-12-14-L0015-3.json`.

### L0015 (nudge fast pass): seven loops continued past the cluster's 7-day limit; freezes are not specific to the nudge (ran Dec 14 20:14Z)

Started by the service when the f\* 0.44 job reached Hatteras's 7-day limit. All seven
loops that reached it that evening (f\* 0.30 to 0.74) were continued from their own last
save with height snapshots on (Hatteras jobs 176504 to 176510); the saves were 1 to 19
minutes old and no slow stretch was open (`evidence/E0291/limit-20261214.json`). f\* 0.65
has finished Gamma 4.6 going up; the restarted 4.6 cycles at f\* 0.38 and 0.44 stand at
168 and 178 CPU-hours of their own, phase 0.847 and 0.872. For the checker: of ten
freezes on record, all came abruptly late in the cycle and seven are in the unchanged
engine (line L0016), so they are not specific to the nudge
(`evidence/L0015-frozen-steps-20261214.json`). Summary: `sessions/2026-12-14-L0015-2.json`.

### L0015 (nudge fast pass): f\* 0.50 froze at Gamma 4.6 going up; loop continued from 4.55 to 4.65 (ran Dec 14 07:28Z)

Started by the service when the f\* 0.50 job ended FAILED. Its Gamma 4.6 step on the
way up froze (frozen time) in the restarted second cycle, at phase 0.95, after 166
CPU-hours of its own; no energy gain or audit failure
(`evidence/E0291/f050-step084-20261214/result.json`, files copied there). As for the
two earlier freezes, it went on from 4.55 straight to 4.65 (D0303, E0295, Hatteras
job 175397); the first new step started and its first cycle passed the audit
(`evidence/E0295/start-check-20261214.json`). The pinned diagram marks the freeze.
The restarted 4.6 cycles at f\* 0.38 and 0.44 moved about 0.002 and 0.009 of a
cycle in the last 22 CPU-hours (now 156 and 166 hours in); at that pace neither
finishes under 300 CPU-hours unless the slow part ends first
(`evidence/E0291/rerun-phase-20261214.json`). Summary: `sessions/2026-12-14-L0015.json`.

### L0015 (nudge fast pass): Gamma 4.6 reruns still unfinished at 134 to 144 CPU-hours, past phase 0.83 to 0.93; slow stretches now a tenth of their time (ran Dec 13 09:38Z)

Started by this line's 48-hour timer. The restarted Gamma 4.6 cycles at f\* 0.38,
0.44 and 0.50 were 134.2, 143.9 and 143.9 CPU-hours in, none finished
(`evidence/E0291/rerun-cost-20261213.json`). They had reached at least phase 0.83,
0.86 and 0.93 of the cycle. The third 4.6 cycle at f\* 0.30 was about 132 hours in,
at least at phase 0.85. Over the two days, slow stretches took 10 to 14 percent of
the CPU at f\* 0.30, 0.38 and 0.44, against under 1 percent before. At 0.50 they
still took 0.1 percent. Their tiny collisions are at least 99.7 percent between
spheres (`evidence/E0291/rerun-phase-20261213.json`, new
`tools/l0015_rerun_phase.py`). The f\* 0.27 Gamma 4.55 step has 11 of 25 cycles
done, and its costly cycles keep alternating with cheap ones
(`evidence/E0291/f027-20261213.json`). It won't finish before its job limit on
Dec 15. All 181 steps finished since snapshots were turned on kept them. Only two
steps finished in these two days. The checker's two Dec 11 findings are answered.
The state's slow-stretch wording is corrected, and the way-down band-variance
table drops the opening-descent Gamma 2.0 row
(`evidence/E0293/f084-band-variance-20261213.json`; edges unchanged). No timer is
set: the 7-day limits on Dec 14 and 15 start the line. Summary:
`sessions/2026-12-13-L0015.json`.

### L0015 (nudge fast pass): Gamma 4.6 reruns still unfinished, now crawling at phase 0.80 to 0.83; f\* 0.27 sixth cycle at 4.55 done (ran Dec 11 09:21Z)

Started by this line's 48-hour timer. The restarted Gamma 4.6 cycles at f\* 0.38,
0.44 and 0.50 were 85.8, 96.1 and 95.9 CPU-hours in, none finished
(`evidence/E0291/rerun-cost-20261211.json`). At 0.38 and 0.44 they now crawl in
slow stretches at phase 0.805 and 0.832, when the plate is below its middle and
accelerating upward (`evidence/E0291/rerun-phase-20261211.json`). The third 4.6
cycle at f\* 0.30 has run 84 hours. The f\* 0.27 loop's rerun sixth cycle at
4.55 finished, with 560 thousand collisions per sphere, close to the earlier
costly cycles. Cycle 7 was cheap, and the step goes on
(`evidence/E0291/f027-20261211.json`). All 179 steps finished since snapshots
were turned on kept them. No loop has reached its 7-day limit yet (Dec 14 to 15).
Answering the checker: the f\* 0.84 "no gap at the lower edge" depended on the
cut-off. It is now stated as what the band variance shows at any cut-off: the
way down is 7 to 30 percent weaker from 3.15 to 3.95, with no jump
(`evidence/E0293/f084-band-variance-20261211.json`). The 4.45 to 4.0 way-down
description is corrected. Timer Dec 13. Summary: `sessions/2026-12-11-L0015.json`.

### L0015 (nudge fast pass): f\* 0.84 loop complete and labelled; no up/down gap at its lower pattern edge (ran Dec 10 05:23Z)

Started by the service: the f\* 0.84 continuation past its frozen step (E0292,
job 168804) ended COMPLETED after 16.7 CPU-hours. All 50 steps from Gamma 4.5
down to 2.05 finished with height snapshots and clean energy audits; the loop
now runs 2.05 up to 7.0 and back to 2.05, with only 4.55 down missing (frozen)
(`evidence/E0292/check-20261210.json`). Labelled at once (E0293,
`evidence/E0293-labels.json`): coming down, the pattern ends at 3.15, the same
step where it began going up; 4.45 to 4.0 is unpatterned going down but
patterned going up (a weak box-wide undulation both ways). The pinned phase
diagram is redrawn with these labels. Next: the other loops' 7-day limits
(Dec 14 to 15), timer Dec 11 for the 4.6 reruns. Per the checker, the state now
says the two directions cost about the same at 4.6 (the way-down step alone ran
with saves inside a cycle; `evidence/E0292/f084-updown-20261210.json`), and
decision D0302 corrects the reason the frozen step was skipped. Summary:
`sessions/2026-12-10-L0015.json`.

### L0015 (nudge fast pass): f\* 0.84 froze at Gamma 4.55 on the way down; continued from 4.6 to 4.5 (ran Dec 9 12:15Z)

Started by the service: the f\* 0.84 loop's job ended FAILED because its
Gamma 4.55 step on the way down from 7.0 froze (frozen time) in its sixteenth
cycle, after 11.4 CPU-hours (`evidence/E0291/f084-frozen-20261209.json`). As
for the f\* 0.27 freeze, the loop goes on from the finished 4.6 step straight
to 4.5 (decision D0301, experiment E0292, Hatteras job 168804); its first
cycle at 4.5 passed the energy check. Per the checker, going down f\* 0.84 is
cheaper than going up from Gamma 5.1 to 4.65 but dearer at 4.6 (47.9 against
37.5 CPU-hours; `evidence/E0291/f084-updown-20261209.json`). Summary:
`sessions/2026-12-09-L0015-2.json`.

### L0015 (nudge fast pass): rerun Gamma 4.6 cycles 38 to 48 CPU-hours in, nothing slow; 172 steps with snapshots (ran Dec 9 09:07Z)

Started by this line's 24-hour timer. All ten jobs are running and no loop
was waiting to be continued. The restarted Gamma 4.6 second cycles have cost,
of their own, 47.8 CPU-hours (f\* 0.44), 47.9 (0.50) and 37.9 (0.38), with no
slow stretch; none is finished, and each is far from the 300 CPU-hour mark
(`evidence/E0291/rerun-cost-20261209.json`). All 172 steps finished since the
switch kept height snapshots (`evidence/E0291/check-20261209.json`); f\* 0.33
and 0.74 have been up to Gamma 7.0 and are coming back down. The f\* 0.27
loop's rerun sixth cycle at Gamma 4.55 is 12.8 CPU-hours in, with 38 saves
(`evidence/E0291/f027-20261209.json`). Next check by timer Dec 11 about 09:10Z.
Summary: `sessions/2026-12-09-L0015.json`.

### L0015 (nudge fast pass): rerun Gamma 4.6 cycles 14 to 24 CPU-hours in, nothing slow; 37 steps with snapshots (ran Dec 8 08:51Z)

Started by this line's 24-hour timer. All ten jobs are running and no loop
was waiting to be continued. The three restarted Gamma 4.6 second cycles have
cost, of their own, 23.7 CPU-hours (f* 0.44), 23.7 (0.50) and 13.9 (0.38), with
70, 70 and 41 saves inside the cycle and no slow stretch; none is finished,
and each is far from the 300 CPU-hour mark that would falsify E0288's
expectation. Each figure is the step's CPU minus the CPU of the summary the
restart resumed from: the engine carries that on at a resume, and the file
and its checksum are now recorded (`evidence/E0291/rerun-cost-20261208.json`).
Since the switch, 37 steps have finished, all with height snapshots
(`evidence/E0291/check-20261208b.json`).
Summary: `sessions/2026-12-08-L0015-2.json`.

### L0015 (nudge fast pass): snapshots confirmed kept on the cluster; all nine continuations resumed from their saves (ran Dec 8 05:07Z)

Started by the timer set for the switch to height snapshots, which the
previous run had already made. All nine continued loops carried on from their
saves inside a cycle, including the four not yet seen doing so, and all 19
steps finished since the switch kept snapshots at frames 0, 8, 16 and 24
(three of them were part-way at the switch and kept 4, 10 and 18 cycles' worth)
(`evidence/E0291/check-20261208.json`). The line's state now says what the 204
steps run without snapshots can still get (a pattern type for about one in
ten, from stored checkpoints; patterned or not for the rest), and gives the
save-cost margin as a bound on the average only (D0298).
Summary: `sessions/2026-12-08-L0015.json`.

### L0015 (nudge fast pass): loops switched to keep height snapshots (ran Dec 7 19:50Z)

Started for jobs the previous run had already collected. The run did the
planned switch (D0297): a small local test showed height snapshots are kept
from a resume that turns them on (`evidence/E0291/pilot.json`). Then the nine
running loops were cancelled and continued from their own artifacts with
snapshots on (E0291). Each loop's last save was 2 to 17 minutes old, with no
slow stretch open. Five continuations were seen carrying on from their saves;
the other four had not saved yet (`evidence/E0291/resume-check-20261207.json`).
Next run (20:41Z timer): confirm that snapshots are kept on the cluster, and
the four resumes. The f\* 0.27 loop switches at its limit, about Dec 8 19:50Z.
Summary: `sessions/2026-12-07-L0015-3.json`.

### L0015 (nudge fast pass): all loops continued past the 7-day limit with checkpoints inside a cycle; new steps kept no height snapshots (ran Dec 7 18:08Z)

Started by the seven uncapped loops ending on the 7-day cluster limit. Each
was continued from its own artifact with checkpoints every 20 CPU minutes
inside a cycle (E0288). The old whole-cycle saves cost f\* 0.38 about 93
CPU-hours of its unfinished Gamma 4.6 cycle, 0.65 about 19 and 0.30 about 16
(`evidence/E0185/limit-20261207.json`). On the checker's challenge, ten small
seeds show no sign that those saves change a cycle's cost (0.92 of the
unchanged cost on average, 95% interval 0.78 to 1.08; medians equal), but
about 20% is not excluded (E0289, inconclusive; D0296). The pattern survey of
the new steps (E0290) is reproducible on the 458 old steps, but none of the
204 steps run since Nov 30 kept height snapshots (the recorder's frame
setting was never set), so they are not yet on the diagram; the loops are to
be switched to keep them at the next run (D0297, timer about 20:41Z).
Summary: `sessions/2026-12-07-L0015-2.json`.

### L0015 (nudge fast pass): checkpoints inside a cycle added and tested exact; f\* 0.44 and 0.50 restarted with them (ran Dec 7 08:18Z)

The checker's point: the loops saved only at cycle ends, so the long second
Gamma 4.6 cycles would be lost at the 7-day limit (about Dec 7 17:45Z), and at
f\* 0.44 (lately 0.0003 of a cycle per CPU-hour) could never finish in one job.
New `tools/lc_subcycle.py` (the referee's loop plus a checkpoint every 20 CPU
minutes between event chunks; `field_recorder.py` uses it when given
`--checkpoint-cpu-minutes`): a small run killed six times and resumed equals
the uninterrupted run bit for bit, and with the option off it equals the
referee (E0287). The f\* 0.44 and 0.50 jobs, which would have lost the same
cycle at the limit anyway, were cancelled and restarted from their first
cycle's end with it (E0288, D0295). The other loops continue the same way when
their jobs end this evening. f\* 0.84 coming down is cheaper than going up at
every step from 5.05 (4.65: 19.0 against 26.2 CPU-hours); f\* 0.57 is past
7.0 and coming down. No energy gains or audit failures. Summary:
`sessions/2026-12-07-L0015.json`.

### L0015 (nudge fast pass): long second cycle now at f* 0.27 (finished, ~31 CPU-h), 0.38, 0.44, 0.50; f* 0.84 back down at 4.65 (ran Dec 6 08:02Z)

No job has ended, so there is no artifact and nothing new is labelled. A cheap
first cycle followed by a day-long second one now shows at four frequencies:
at f\* 0.27 (E0204, Gamma 4.55) the second cycle finished after about 31
CPU-hours; at Gamma 4.6, f\* 0.38 has been in it about 59 hours, 0.44 133.8
CPU-hours, 0.50 103.0 when its file was last written 31 hours earlier (so about
134 now); none frozen (`evidence/E0185/slow-cycle-20261206.json`, new tool
`tools/l0015_slow_cycle.py`, which gives each file's write time). f\* 0.84 is
back down at 4.65; near 4.7 the way down cost under half the way up (8.7 against
18.7 CPU-hours at 4.7). No energy gains or audit failures. The jobs reach the
7-day limit about Dec 7 17:45Z; timer for Dec 7 08:07Z. Summary:
`sessions/2026-12-06-L0015.json`.

### L0015 (nudge fast pass): f* 0.84 up to Gamma 7.0 and back to 5.6, cost peak at 4.6; slow 4.6 cycle at f* 0.44/0.50 neither finished nor frozen (ran Dec 5 07:51Z)

No job has ended, so there is no artifact and nothing new is labelled. f\* 0.84
went up through Gamma 7.0 and is coming down (at 5.6): its step cost fell from
37.5 CPU-hours at 4.6 to 0.6 at 5.0 and about 0.1 above 6 (one loop, one seed;
`evidence/E0185/f084-steps-20261205.json`). f\* 0.27 (E0204) finished 4.5
(44.9 CPU-hours) and is in 4.55. At f\* 0.44 and 0.50 the expensive second
cycle of Gamma 4.6 has run about 101 and 103 CPU-hours (drive phase 0.857 and
0.920); not frozen; its slow stretches (15 s to 11 min each) are about 1% and
0.1% of that CPU. No energy gains or audit failures. Next check in 24 hours
(timer). Summary: `sessions/2026-12-05-L0015.json`.

### L0015 (nudge fast pass): f* 0.84 past 4.7 with falling cost; slow 4.6 cycle at f* 0.44/0.50 still unfinished (ran Dec 4 07:33Z)

No job has ended, so nothing new is labelled. f\* 0.84 finished Gamma 4.65 and
4.7 (26.2 and 18.7 CPU-hours, down from 37.5 at 4.6); f\* 0.38 finished 4.55
and is in 4.6; f\* 0.27 (E0204) is 16 cycles into 4.5. At f\* 0.44 and 0.50 the
expensive second cycle of Gamma 4.6 has run about 85 CPU-hours in the uncapped
run (after about 48 in the capped one), has reached 0.85 and 0.91 of the cycle,
and now logs brief stretches where simulated time barely advances. No energy
gains or audit failures. Next check in 24 hours (timer). Summary:
`sessions/2026-12-04-L0015.json`.

### L0015 (nudge fast pass): four loops past Gamma 4.6; f* 0.27 up to 4.45 cleanly (ran Dec 3 07:22Z)

Timer check; all ten cluster jobs still running, none ended, so no new artifact
to label from. f\* 0.33, 0.57, 0.74 and 0.84 finished Gamma 4.6 (37.5 to 55.3
CPU-hours for the step) and are inside 4.65; f\* 0.65 is 14 cycles into 4.6,
f\* 0.38 20 cycles into 4.55, f\* 0.30 7 cycles into 4.55. The expensive
cycles at f\* 0.44 and 0.50 (second cycle of 4.6) are still running, about 62
hours after it began. The f\* 0.27 loop (E0204) completed every step from 2.35
to 4.45 going up and is in 4.5. No energy gains or audit failures anywhere
(`evidence/E0185/progress-20261203.json`, `evidence/E0204/progress-20261203.json`).
Next check in 24 hours (timer). Summary: `sessions/2026-12-03-L0015.json`.

### L0015 (nudge fast pass): no loop past Gamma 4.6 yet; f* 0.27 climbing cleanly (ran Dec 2 07:15Z)

Timer check. No nudge loop has finished its Gamma 4.6 step yet (f\* 0.30 and
0.38 are inside 4.55), so there are no new steps above 4.6 to label. The
expensive cycles at f\* 0.44 and 0.50 have still not finished after about 37
hours. The f\* 0.27 loop, restarted from Gamma 2.0 straight to 2.1 (E0204), has
completed 2.1 to 2.3, with no energy gains or audit failures
(`evidence/E0185/progress-20261202.json`, `evidence/E0204/progress-20261202.json`).
The uncapped loops' prediction that no step freezes has already failed at
f\* 0.27. Next check in 24 hours (timer). Summary: `sessions/2026-12-02-L0015-2.json`.

### L0015 (nudge fast pass): f* 0.27 loop froze at Gamma 2.05 going up; continued past it (ran Dec 1 19:46Z)

The f\* 0.27 nudge loop (E0185) came down cleanly from Gamma 3.0 to 2.0, then
froze (frozen time) on its first step back up, at 2.05, in its 19th cycle. This is the first
frozen step in this line's loops (`evidence/E0185-f027-ended.json`).
Restarted from its Gamma 2.0 state straight to 2.1 and on up to 7.0 and
back (E0204, job 167224; D0183). The other nine loops are still running.
Summary: `sessions/2026-12-01-L0015-3.json`.

### L0015 (nudge fast pass): nothing new to collect; label count corrected (ran Dec 1 07:37Z)

Started by the service for six pattern-labelling jobs (E0198) that the
06:35Z run had already collected and drawn. Label count corrected as the
checker asked: of 589 nudge steps, 251 unpatterned, 20 unreadable, 318
patterned; among those, mixed 207, stripes 76, squares 35. The ten uncapped
loops (E0185) are still on the same steps as at 06:40Z
(`evidence/E0185/progress-20261201b.json`). Summary:
`sessions/2026-12-01-L0015-2.json`.

### L0015 (nudge fast pass): pattern-type diagram drawn; loops running cleanly (ran Dec 1 06:35Z)

L0013's nudge survey (E0167) still had no job (B0013), so this line ran the
same survey script itself, one Hatteras job per loop (E0198, artifacts
A0679 to A0687): 589 nudge steps labelled. The pinned
`lines/L0015/pinned/phase-diagram.svg` now shows pattern type at every
step with ticks where it changes. On the way up the pattern appears at
Gamma 2.55 (f\* 0.30, 0.33) rising steadily to 3.15 (f\* 0.84); 'mixed' is
the commonest strict label. Uncapped loops (E0185), 13 hours in: no energy
gains or audit failures; f\* 0.30 finished Gamma 4.35 to 4.45, f\* 0.27 is
down at 2.1; the others are inside the Gamma 4.55/4.6 step, averaging 1.2 to
2.1 CPU-hours a cycle so far, while f\* 0.44 and 0.50 are still in their second
(expensive) cycle. Summary: `sessions/2026-12-01-L0015.json`.

### L0015 (nudge fast pass): all ten loops resubmitted without a CPU cap (ran Nov 30 17:39Z)

Chris (Nov 29, Nov 30): show pattern type and transitions on the diagram,
treat hysteresis as provisional, complete the runs ignoring the CPU cap.
E0185 continues all ten nudge loops on Hatteras with no cap and a
checkpoint after every cycle (jobs 166869 to 166896, table in
`lines/L0015/progress.md`; D0152, D0153 for f\* 0.27 from scratch). At
f\* 0.44 the rerun Gamma 4.6 step's first cycle is identical to E0089's
(`evidence/E0185/start-check.json`). `tools/ramp.py` can now resume a step
left running by a killed job. `tools/l0015_pattern_diagram.py` draws the
pattern label of every step with ticks where it changes; it waits for the
nudge part of L0013's survey (E0167). Summary:
`sessions/2026-11-30-L0015-2.json`.

### L0015 (nudge fast pass): budget-guard timer moot; checker's Nov 26 wording points fixed (ran Nov 26 09:01Z)

Started by the service for the D0072 budget-guard timers (cancel any E0089
loop before 100 CPU-hours). No E0089 job runs (all eight ended and were
collected by Nov 26 07:42Z), so nothing was cancelled and no CPU was spent.
The run answered the checker's Nov 26 review: collision rises at f\* 0.44
and 0.50 at Gamma 4.6 are now compared per pair of cycles
(`evidence/E0089-pair-ratios.json`, `tools/e0089_pair_ratios.py`): at least
16 and 24 times for sphere-pair collisions, 231 and 279 times for
near-zero-speed sphere-pair collisions, and near-zero-speed plate
collisions 1.2 and 4.2 times (not flat at f\* 0.50). The line's state is
corrected to match; the cycle-table tool's docstring now says cycles are
split by parity. Summary: `sessions/2026-11-26-L0015-2.json`.

### L0015 (nudge fast pass): last loop (f\* 0.44) ended at Gamma 4.6; costs per cycle, not per step (ran Nov 26 07:42Z)

Started by the service for job hatteras-164657 (f\* 0.44, A0200, 97.82
CPU-hours: under the 100 per run, past 80%). Session summary:
`sessions/2026-11-26-L0015.json`. Evidence `evidence/E0089-cycle-table.json`
(new) and `evidence/E0089-step-table.json` (eight loops).

- **E0089 is over and falsified:** all eight continued loops stopped on the
  48 CPU-hour step cap, f\* 0.38 at Gamma 4.55, the rest at 4.6. 537.6
  CPU-hours in all. Energy audit clean throughout.
- **Cheap and expensive cycles (T0049, D0090 supersedes D0086):** at every
  stopping step the cost alternates cycle by cycle. Expensive cycles cost
  55,120 to 118,314 events per particle, cheap ones 1,269 to 7,114.
- **f\* 0.44 and 0.50:** one cheap cycle at 4.6 (636, 456), then an
  unfinished cycle of at least 697,738 and 725,554 events per particle,
  three times any other loop's costliest cycle; near-zero-speed sphere-pair
  collisions per cycle up about 255 and 299 times, though still only 0.02 to
  0.03% of pair collisions. The Nov 25 figure "389,000 per cycle" is
  withdrawn. One seed; physics or method untested.
- **Pinned phase diagram** drawn: `lines/L0015/pinned/phase-diagram.svg`.

### L0015 (nudge fast pass): f\* 0.50 loop ended at Gamma 4.6 after one cycle (ran Nov 25 15:59Z)

Started by the service for job hatteras-164658 (f\* 0.50, A0194, 82.38
CPU-hours, including a redo of the unfinished Gamma 4.5 step). FAILED is the
loop's exit on the 48 CPU-hour step cap; the energy audit was clean in every
step. Session summary: `sessions/2026-11-25-L0015-2.json`. Added to
`evidence/E0089-step-table.json`, which now holds seven loops.

- **Stop:** Gamma 4.6 after 1 completed cycle (1.86 covered). There it cost
  about 389,000 events per particle per cycle and 92,700 CPU-seconds per
  cycle: six times any other frequency, and 23 times its own 4.55 level
  (others 4.4 to 8.3 times). CPU per event stayed flat. One seed; the ball
  model predicts no frequency dependence.
- **Covered cycles (D0086, T0047):** stopped steps also ran part of an
  unfinished cycle, so per-cycle figures are now divided by completed plus
  partial cycles. This lowers the other loops' stopping-step figures by 3 to
  8 percent.
- **Budget:** this job used 82.38 of the 100 CPU-hours per run (over 80%).
  The f\* 0.44 loop (164657) is still in 4.6, projected at up to 97.6; the
  Nov 26 08:00Z timer (D0072) is the backstop.
- **Next:** collect f\* 0.44, then the D0071 question to Chris and the E0089
  outcome.

### L0015 (nudge fast pass): f\* 0.65 and 0.74 loops ended at Gamma 4.6 (ran Nov 25 05:40Z)

Started by the service for jobs hatteras-164660 (f\* 0.65, A0184, 65.29
CPU-hours) and hatteras-164661 (f\* 0.74, A0183, 63.49 CPU-hours), both
FAILED (exit 1 by design on the 48 CPU-hour step cap; clean energy audit in
every step). Session summary: `sessions/2026-11-25-L0015.json`. Both added
to `evidence/E0089-step-table.json`, which now holds six loops.

- **Stops:** both at Gamma 4.6. f\* 0.65 completed only 10 of 25 cycles
  there, at about 17,300 CPU-seconds per cycle, the dearest step of any
  loop; f\* 0.74 completed 21, at about 8,200. Six of eight loops have now
  ended on the cap; none got above Gamma 4.6.
- In the stopping step, events per particle per cycle were 8.9 times (f\*
  0.65, about 71,200) and 4.6 times (f\* 0.74, about 33,300) the step
  before. CPU per event on Hatteras changed by 0.98 and 1.03 times.
- **Corrections asked for by the checker (Nov 24, third review):** "CPU per
  event stays the same" holds only for the last step on Hatteras; on the
  Mac it moved 0.54 to 1.48 times between neighbouring steps. The "Mac to
  Hatteras 1.6 to 2.0 times" figure above mixes the machine with a change
  of Gamma step and is not a machine speed; withdrawn as such. Whether the
  extra collisions near 4.6 are physics or come from the nudge method is
  untested (a comparison with plain-engine loops at the same Gamma would
  settle it).
- f\* 0.44 and 0.50 are still in Gamma 4.6; D0072 wake on Nov 26 08:00Z
  stands.

### L0015 (nudge fast pass): f\* 0.38 and 0.84 loops ended; per-step counters corrected (ran Nov 24 16:06Z)

Started by the service for jobs hatteras-164656 (f\* 0.38, A0180) and
hatteras-164662 (f\* 0.84, A0181), both FAILED (exit 1 by design on the CPU
cap). Session summary: `sessions/2026-11-24-L0015-3.json`. Evidence
`evidence/E0089-step-table.json` (all four ended loops, Gamma 4.3 up).

- **Stops:** f\* 0.84 stopped at Gamma 4.6 after 24 of 25 cycles, like
  f\* 0.33 and 0.57. f\* 0.38 stopped one step earlier, at Gamma 4.55,
  after 14 of 25 cycles (about 12,300 CPU-seconds per cycle). Four of eight
  loops have now ended, all on the 48 CPU-hour cap, none above 4.6.
- **Correction (checker, Nov 24, second review):** the counter columns of
  the earlier E0089 tables were loop running totals, because checkpoints
  carry the counters from step to step. Recomputed from step-to-step
  differences: from the step before the stop to the stop, events per cycle
  rose 4.9 to 8.9 times, while CPU per event stayed within 3% on the same
  machine. **The wall is more events, not slower events.** The earlier
  "1.34 times" (below) is wrong; it is 3.2 to 3.5 times from 4.5 to 4.55.
  Plate collisions per cycle at the last step are 6 to 14 times their 4.5
  level, not 5.5 times. The Mac to Hatteras step costs 1.6 to 2.0 times
  more CPU per event.
- The referee's `events_per_particle_cycle` is a loop running total
  whenever `tools/ramp.py` starts a step from a copied checkpoint (put to
  Chris; the referee is Chris's). `evidence/E0085-nudge-wall-fields.json`
  carried the same error in one table; noted in the file.
- **Budget guard (D0072):** wake re-set for Nov 26 08:00Z. Four loops
  (f\* 0.44, 0.50, 0.65, 0.74) are still in Gamma 4.6.

### L0015 (nudge fast pass): second continued loop ended at Gamma 4.6; per-run budget guard (ran Nov 24 15:03Z)

Started by the service for job hatteras-164655 (FAILED, artifact A0177).
Session summary: `sessions/2026-11-24-L0015-2.json`. Evidence
`evidence/E0089-interim-f0.33.json`, `evidence/E0089-budget-check.json`.

- **f\* 0.33 loop (E0089):** same as f\* 0.57. Finished Gamma 4.55 (1,332
  CPU-seconds per cycle on Hatteras), then stopped at 4.6 on the 48
  CPU-hour CPU cap after 21 of 25 cycles (8,229 CPU-seconds per cycle).
  Energy audit clean. The job used 57.5 CPU-hours.
- **E0089's "loops complete above Gamma 5.0" clause has failed** at f\*
  0.33 and 0.57 under the registered 48-hour cap. The cost-drop
  prediction of the inelastic ball model is still untested.
- **Correction (checker, Nov 24):** the "five times" rise in cost from 4.5
  to 4.55 at f\* 0.57 compared the Mac with Hatteras. In events, which do
  not depend on the machine, the rise is 1.34 times (1.44 at f\* 0.33).
  (Wrong, running totals: 3.2 and 3.5 times; see the Nov 24 16:06Z run.)
- **Budget guard (D0072):** the six loops still running should stop at
  58 to 98 CPU-hours each. A loop that finishes its current step could go
  past the 100 CPU-hour per-run limit, but not before Nov 26 09:27Z. A
  timer wakes L0015 at 08:00Z that day to cancel any such loop. The
  question of whether "per run" means a job or a step is put to Chris.

### L0015 (nudge fast pass): first continued loop ended at Gamma 4.6 (ran Nov 24 12:37Z)

Started by the service for job hatteras-164659 (FAILED, artifact A0176).
Session summary: `sessions/2026-11-24-L0015.json`. Evidence
`evidence/E0089-interim-f0.57.json`.

- **f\* 0.57 loop (E0089):** finished Gamma 4.55 (980 CPU-seconds per
  cycle on Hatteras) and stopped at 4.6 on its 48 CPU-hour step cap after
  23 of 25 cycles (7,514 CPU-seconds per cycle). The loop is built to end
  at the first step on the way up that does not finish; the energy audit
  stayed clean. Nothing above 4.6 has run, so the inelastic ball model's
  prediction (cost drops again by 5.0) is still untested.
- Plate collisions per particle per cycle: 1,319 at Gamma 4.5, 2,297 at
  4.55, 7,720 at 4.6. CPU per event also rose 2.5 times from 4.55 to 4.6
  on the same machine.
- The other seven loops are still running, all in their 4.55 or 4.6 step.
  D0071: no resubmission until all eight have ended; raising the cap again
  goes to Chris.

### Nov 23 instruction to L0009: option four from the paper (ran Nov 24 05:05Z)

Session summary: `sessions/2026-11-24-L0009.json`. A design on paper only,
with no code and no runs: `lines/L0009/design.md`.

- **Clusterlifter against the paper:** of the paper's seven elements, it
  kept one fully (a fast hit wakes the sphere), two partly, and four not
  at all. D0049 replaced the resting state with periodic pushes solved
  jointly. It cost a time step and five more numerical constants, energy
  removed at every step, overlaps under friction, and the paper's speed-up.
- **The resting-contact design:**
  - three states: free; riding (a lasting contact that keeps rolling or
    sliding, on the plate in closed form, on a still sphere integrated
    until the contact force reaches zero); still (the paper's frozen state
    carried with the plate, not integrated);
  - a sphere becomes still only if the balance test passes, so unstable
    stacks last until the upper sphere rolls off;
  - capture is the base collision with normal restitution zero;
  - the paper's restitution of 0.4 on frozen spheres, its periodic check
    and its energy return are dropped.
- Five choices for Chris end the design.

### L0009, leftover timer, nothing to collect; two explanations corrected (ran Dec 1 06:33Z)

Started by the service: a fallback timer for overlap-depth jobs collected on Nov 30. Summary: `sessions/2026-12-01-L0009.json`.

- Current state: seed 1's stop is rounding error in a contact held through 498 short pieces of a stack's motion (the contact equations predict a change of about 1e-19, the positions moved 3.7e-14), not drift from the equations. The opening rule's velocity test runs only on contacts that would pull, narrower than Chris's words (D0177); that is what lets the risen spheres behind the hand-back snap stay on their plate contacts. f* 0.4 stops on the snap, seed 1 on the rounding error, seed 2 untraced.
- Next: Chris to say whether the velocity test applies to every contact at a stack start. The line's own work: measure the rounding error per piece and choose a fix, trace seed 2's stop, replace the failing test.

### L0009, Chris's instruction of Nov 30 23:20: the hand-off bug, every handler checked (ran Dec 1 04:30Z)

Started by the service (timers) and Chris. Summary: `sessions/2026-11-30-L0009-5.json`.

- Current state: the wall and plate hits a moving stack finds are now carried out by the handler at once; before, they were left to the engine and a same-instant rebuild could get ahead (the seed 1 wall cycle). No other handler had this. A second search bug (a plate crossing beating an earlier sphere-sphere touch inside a stack) is fixed too. Seed 1 reaches 5.936, seed 2 6.616, f* 0.4 5.332 from their saved states, all stopping on small overlaps; most come from setting a sphere that rose inside its stack back onto the plate (E0194, E0195).
- Next: Chris to answer whether such a rising plate contact should open, and whether stacks should correct drifting contact gaps. No Hatteras runs from time zero before that.

### L0009, Chris's instruction of Nov 30 18:10: side-by-side riders, one opening rule, contacts at a stack's start (ran Nov 30 23:20Z)

Started by Chris. Summary: `sessions/2026-11-30-L0009-4.json`.

- Current state: built on the method branch: two riders touching side by side become one moving
  stack; one opening rule decides every contact opening (a contact comes apart only if its gap
  already grows, or would accelerate open with it removed; otherwise it stays with zero push);
  every pair already at zero gap is offered as a contact at every stack start. From the saved
  states (E0192), seed 2 passes both its old stops (6.3648 and 6.5885), and seed 1 passes its wall
  cycle but stops at 5.9107 on a new 5e-8 overlap after a join's touch. f* 0.4 is still running.
  The rule kept no contact at zero push so far: every tested contact opened. Traces: plate
  friction turns seed 2's riders back together; seed 1's wall break came from a speed into the
  wall above the rest speed; f* 0.4's upward lift comes from the sideways impulse that keeps a
  rolling contact rolling.
- Next: collect the two running replays (timer set); trace seed 1's new overlap. No from-zero
  Hatteras runs until Chris has seen the results.

### L0009, service run for the last of the three layers from time zero (ran Nov 30 19:02Z)

Started by the service: seed 2's Hatteras job ended. Summary: `sessions/2026-11-30-L0009-3.json`.

- Current state: the three-layer run from time zero (E0182) is complete. No layer crashed or looped,
  and none finished a drive cycle. Seed 1 stops at t = 5.904 (a wall-cut cycle grows an overlap),
  f* 0.4 at t = 5.332, and seed 2 stalls at t = 6.3648. At f* 0.4, a rebuilt 8-sphere stack set a
  sphere it counts as resting on the plate moving upward at 1.1e-5, and a later hand-back pushed it
  into its neighbour. At seed 2, two side-by-side plate riders are never joined into a stack, so
  they collide ever faster.
- Next: Chris to say how the moving-stack code should treat each of the three configurations; no
  engine change and no jobs until then.

### L0009, service run for the first two finished jobs of the three layers from time zero (ran Nov 30 17:12Z)

Started by the service: two Hatteras jobs ended. Summary: `sessions/2026-11-30-L0009-2.json`.

- Current state: from time zero (E0182), seed 1 stops at t = 5.904 and f* 0.4 at t = 5.332 on the
  round-off overlap check (T0069), before the old loop instants and without a crash. Seed 1: a sphere
  pinned between the right wall and a neighbour is rebuilt into a stack and cut at the wall 57 times,
  and the pair's overlap grows about 1e-15 per cycle until it passes the threshold. f* 0.4: a stack
  break puts a sphere that was 4e-9 above the plate onto it, pushing it 3e-11 into its neighbour.
  Seed 2 is still running, repeating one collision of two side-by-side plate riders.
- Next: collect seed 2 (job 166786) and write E0182's outcome; Chris to say how to treat the three
  mechanisms.

### L0009, Chris's instruction of Nov 30 08:53: zero-gap booking and a round-off overlap check (ran Nov 30 16:03Z)

Started by Chris and three finished cluster jobs. Summary: `sessions/2026-11-30-L0009.json`.

- Current state: built on the method branch. Every touch is booked at zero gap or just before
  it (zero-gap booking, T0064), no check is measured from a negative start gap, and any overlap
  beyond round-off stops the run with a report (round-off overlap check, T0069). The three saved
  loop states are each stopped at once (E0181). The old booking let single overlaps grow over
  successive restarts to about 1e-12 (E0165). Locally from time zero, after three fixes the runs
  found, seed 2 reaches t = 6.5 with no stop, and seed 1 and f* 0.4 pass their earlier stops
  before their CPU caps. One method test fails: it pins the old trajectory's first stack event.
- Next: collect the three layers from time zero on Hatteras (E0182, jobs 166783, 166786, 166788).

### L0009, Chris's instruction of Nov 29 23:09: overlaps at the join loops, and a zero-gap booking trial (ran Nov 30 04:33Z)

Started by Chris. Summary: `sessions/2026-11-29-L0009-6.json`.

- Current state: at seed 1 and f* 0.4 the pull is right. Without the join the touching pair
  separates and stays apart for 1e-5 (E0164). Touches are booked near -1e-13 in the squared-gap
  measure, about 5e-14 inside contact. A switched-off trial that books touches at zero gap
  (T0064, E0166) removes the seed 1 and f* 0.4 loops from the saved states. Seed 2 still loops
  (a rider sliding on a leftover slip, the Nov 28 failure). At f* 0.4 an overlap doubled to
  1.2e-13 over four restarts of one stack. Answers and proposal:
  `lines/L0009/pinned/join-loop-sequences.md`.
- Next: waiting for Chris. Overlap depth over the three runs is running on the cluster (E0165).

### L0009, Chris's instruction of Nov 29 20:03: the exact event sequence at the three join loops (ran Nov 30 01:05Z)

Started by four finished cluster jobs and Chris. Summary: `sessions/2026-11-29-L0009-5.json`.

- Current state: the sequences are written in `lines/L0009/pinned/join-loop-sequences.md`, from
  cluster states that replay each loop here (E0142, E0143). At seed 1 (5.9228) and f* 0.4
  (5.3708) the new contact really slides and pulls, and the touching pair really separates. The
  loop is the pair search booking a touch at once, because the pair restarts overlapped at the
  search floor and closing at a round-off rate. At seed 2 (6.5885) a contact sliding at 4.2e-9
  makes the new contact pull until it rolls 1.09e-9 later. The re-touch comes at once because
  the sphere handed back to ride the plate slides on a 1e-10 leftover slip. No fix was built.
- Next: waiting for Chris. Default: build two fixes, then run the three layers on. Fix 1 measures
  the dropped pair's next touch from its restart gap. Fix 2 starts a handed-back rider rolling
  when its slip is below the slip floor.

### L0009, Chris's instruction of Nov 29: is seed 2's plate loop fatal? Stacks grow as needed (ran Nov 29 23:42Z)

Started by a finished job and Chris's instruction. Summary: `sessions/2026-11-29-L0009-4.json`.

- Current state: seed 2's plate loop at 6.3463 was not fatal. The plate check lacked the
  round-off allowance that the wall and pair checks have (the start-gap rule, D0113), and with
  it seed 2 runs on to 6.58 on Hatteras (E0138, E0139). Stacks now grow without limit, as Chris
  asked (D0114; widening the store mid-run is bit-identical). All three 2D test layers now stop
  in one kind of same-instant loop: a slow touch joins two groups, the new contact would have
  to pull and is dropped, and the touch comes back at the same instant. This happens for seed 1
  at 5.9228, f* 0.4 at 5.3708 (after 5.31 to 5.37 at about 25,000 CPU s per unit time), and
  seed 2 at 6.5885 (E0137, E0139, E0140). The friction-work probe now agrees with the engine;
  rolling contacts add at most about 1e-13 (E0141).
- Next: replay the three loops here from Hatteras pickles (E0142, running). Then choose all of
  a stack's contacts at once at its start (a complementarity solve), unless Chris prefers
  treating such touches as ordinary collisions.

### L0009, timer run: run on with the slip floor; f* 0.4 stops on the stack store size, seeds 1 and 2 hit same-instant loops (ran Nov 29 07:55Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-29-L0009-3.json`.

- Current state: the three 2D test layers ran on with the slip floor on Hatteras
  (E0135, `scripts/rest_plate/run_on.py`). None completes cycle 0. f* 0.4 passes 5.30
  (138 CPU s, as locally) and 5.31, then stops on the stack store's limit of 8 spheres at
  5.3146; the limit is now 16 (D0112) and it runs on from 5.31 as E0137 (Hatteras job
  166153). Seed 2 reaches 6.34 at 17 CPU s per unit time, then loops at 6.3462809871: a
  two-sphere stack at the plate (54 on 60) is cut by the plate at its own start, broken,
  rebuilt (replays locally from A0240 cur.pkl in 9 CPU s). Seed 1 on Hatteras departs from
  the local path at round-off and loops at 5.92284941 (stack hit 93-94, join refused).
- Checker points: rolling-contact friction work measured at most ~1e-13 per step (E0136),
  but the probe's check misses the booked friction by 1-2.5%: inconclusive. E0132's
  changed file re-recorded (A0234-3) with `evidence/E0132-addendum.json`. Coulomb-time test
  tolerance restored to 1e-9 (D0111); stale D0108 comment fixed.
- Next: collect E0137; fix seed 2's plate-cut-at-start loop; then seed 1's loop; fix the
  friction-work probe.

### L0009, timer run: a slip floor ends the stalls inside stack integrations; both stuck layers complete their steps (ran Nov 29 06:14Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-29-L0009-2.json`.

- Current state: the checker showed that near zero slip a sliding contact's slip circles at
  about 5e-12 and never crosses zero, so the integrator could not stop it. A slip floor
  (D0107: a sliding contact rolls once its slip falls to 1e-10) and a rolling tolerance ten
  times higher (D0108, D0109: a rolling contact counts as slipping only above 1e-9) end both
  stalls. Seed 1 completes 5.92 to 5.93 in 106 CPU s and f* 0.4 completes 5.29 to 5.30 in
  134 CPU s (E0134, method/rest 604866a); E0132 and E0133 were the two intermediate steps.
  No energy gain beyond round-off (1.4e-15).
- Next: run the layers on from these steps (keep step pickles) and see how far cycle 0 gets.

### L0009, timer run: side-wall refusals traced and removed; stacks now stall where a sliding contact comes to rest (ran Nov 29 05:07Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-29-L0009.json`.

- Current state: seed 1's refused starts at the side wall came from the touch itself. Its
  push-only impulses made contacts that were rolling in the old stack slip by about 2e-8 (E0130).
  Removing that slip in the same touch (D0106, method/rest 20a39a8) ends the refusals in both
  layers with no energy gain. But each layer now spends its CPU cap inside one stack
  integration: in seed 1 a sliding contact's slip shrinks toward zero and the integrator's steps
  collapse to about 1e-12 (E0131, falsified; f* 0.4's stall not yet probed). Correction to the
  Nov 28 08:44Z section below: joining two stacks (D0105) was not shown to end the 1e-14
  cascade, because seed 1 passed it before any two stacks joined (checker, Nov 28).
- Next: make the stack integrator locate a sliding contact coming to rest instead of shrinking
  its step; test from runs/E0130/snap.pkl and runs/E0129/f04_step.pkl.

### L0009, timer run: stack-to-stack touches traced and joined; seed 1 now crawls at a side-wall touch (ran Nov 28 08:44Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-28-L0009-3.json`.

- Current state: the 93-94 touches in seed 1 are real slow touches of two stacks pressed
  together (E0128), not round-off. Joining two stacks on a touch below the rest speed (D0105,
  method/rest 828dc7b) ends the 1e-14 break-and-rebuild cascade, but seed 1 then crawls from
  5.9215974: a five-sphere stack is refused at its start at a side-wall touch and rebuilt every
  ~1e-7 (E0129, falsified on seed 1). f* 0.4 reaches 5.294985 (was 5.292022).
- Next: trace a refused start (rolling contacts carried over that slip or need more than the
  friction limit) and stop it; then f* 0.4 from runs/E0129/f04_step.pkl.

### L0009, timer run: D0103 makes both layers crawl; round-off chatter fixed, a stack-to-stack break-and-rebuild cascade left (ran Nov 28 07:02Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-28-L0009-2.json`.

Current state: method/rest dbc0f59. With D0103 (detached spheres kept as members) seed 1
f* 0.3 does not finish the step 5.92 to 5.93: a per-call log (E0123) shows chatter (the kept
sphere 86 rejoined beside 84 every 4.45e-10), then a cascade where stacks [84, 93] and
[92, 94] are broken by a 93-94 touch and rebuilt every 1e-14 time units. The chatter came
from the inner-pair check being cut by gap round-off (E0125); D0104 adds the touch search's
round-off floor there and removes it (E0126), but seed 1 then sits in the cascade to the
900 s cap. f* 0.4 completes 5.29 and crawls near 5.292 (E0124, E0126). E0116's outcome
corrected by E0127 (inner check acted before 5.92).

Next: why a touch between spheres of two separating stacks breaks both, at 1e-14 intervals
(checker's Nov 27 point; trace the 93-94 approach at those touches; apply the round-off
rule to stack-stack pairs, or let such a touch join the stacks); then f* 0.4 near 5.292.

### L0009, timer run: undone-join loops traced to sliding at the start instant; f* 0.4 passes its loop (ran Nov 28 05:03Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-28-L0009.json`.

- **Current state.** Branch method/rest 39e28e3. The same-instant loops (seed 1 f* 0.3 at
  5.9205, f* 0.4 at 5.2816) are not round-off approaches and not singular force matrices
  (E0119, condition 30). When a sphere joins a moving stack, another contact of the stack is
  still sliding with a tiny slip (1.5e-7, 3.4e-5); under it the new contact would pull (push
  -0.41, -0.079), with that contact rolling it would push (+0.43, +0.37) (E0121). It sticks a
  moment later, but the sphere has been handed back and touches again at once. D0101 (drifted
  rolling contacts keep rolling at a new stack's start; start-instant modes bug fixed) and
  D0102 (touch reported at the real crossing) acted but did not stop either loop (E0120,
  E0121). D0103 keeps the detached sphere in the stack as a member with no contact until its
  gap really closes: from the snapshot at 5.2816 the f* 0.4 layer completes 5.29 (E0122, 31
  members kept, 27 joined later). Seed 1 with D0103 had not finished its step 5.92 to 5.93
  after 19.5 minutes (before: 1.5 to 5 minutes). Undone joins are now counted as
  join_dropped, not joined.
- **Next.** Rerun seed 1's step with a CPU cap and a per-call log to see whether D0103 makes
  it crawl; run f* 0.4 on from 5.29; then singular force matrices by condition, and timing
  the cheaper solve in a layer.

### L0009, timer run: overlap traced and fixed, same-instant loop traced, force solve made cheap (ran Nov 27 09:53Z)

Started by the line's timer; no instruction. Summary: `sessions/2026-11-27-L0009-3.json`.

- **Current state.** Branch method/rest a10d930. The seed 1 f* 0.3 overlap (E0113) came from
  two spheres of one stack with no contact between them, which the stack integration never
  checked (E0115). D0100 now watches such pairs like a side wall: it acted once in seed 1
  (E0116) and that overlap is gone. But seed 1 then stops in a same-instant loop at
  5.9205. Both that loop and the f* 0.4 loop at 5.2816 (E0118, E0114) are a join undone
  over and over: the new contact is found pulling and dropped (D0091), and the sphere goes
  back free still closing at round-off speed (about 1e-16 to 1e-18), so the search reports
  the touch again. The joined and pull_dropped counters count every repeat, which confirms
  the checker's reading of E0110's "43". The contact-force matrix is now filled directly:
  the same forces to 2e-15, each solve 6 to 10 times cheaper (E0117), not yet timed in a
  layer. Seed 2 f* 0.3 is unchanged (CPU cap at 6.59). E0117 also found that singular force
  matrices are not flagged by numpy's solve, so the least-squares fallback added for them
  never runs.
- **Next.** Stop a dropped join contact from being reported again as a touch at the same
  instant (start from the E0118 and E0114 snapshots), and count only joins that hold. Handle
  singular force matrices by condition, not by numpy raising. Time the cheaper solve in the
  f* 0.4 layer.

### L0009, timer run: side walls as stack contacts, stack cost traced (ran Nov 27 08:01Z)

Session summary: `sessions/2026-11-27-L0009-2.json`; numbers in
`evidence/E0110-results.json` to `evidence/E0113-results.json`; branch `method/rest` at
0cd6a2b (D0098, D0099; method tests 57 pass, frozen tests 74 pass on main).

- Side walls are now contacts of a moving stack, and a sphere reaching a wall is stopped
  exactly at it (D0098). Seed 1, f* 0.3 gets past the side-wall loop at 5.918 and
  completes 5.92 (E0111).
- A stack paused at the end of a run step had no handling when restarted; it now gets the
  same handling as any restart (D0099). Seed 1 then stops in the step to 5.93 on a rider
  overlapping a free sphere (E0113, not traced yet).
- Why f* 0.4 is slow (E0112): 99% of a stack's CPU goes to its force solves, about nine
  per integrator step and about fourteen integrator steps per stored piece, each solve
  slowed by Python overhead on 3-vectors. This is cost, not a loop.
- Seed 1, f* 0.4 now gets past its pulling contacts and completes 5.28, then loops at one
  instant at 5.2816 on a touch at a round-off approach speed (E0110).
- No stall layer completes its first cycle; no touch has gained energy.
- Next: trace the overlap at 5.92 and the loop at 5.2816; make the force solve and the event location cheap.

### L0009, timer run: plate check tested, pull rule at restarts, side-wall loop found (ran Nov 27 05:05Z)

Session summary: `sessions/2026-11-27-L0009.json`; numbers in
`evidence/E0108-results.json`, `evidence/E0109-results.json`; branch `method/rest` at
975a4d7 (D0093, D0095, D0096; method tests 55 pass, frozen tests 74 pass on main).

- The plate check (D0093) works: the sphere that sank into the plate is now cut off at
  the plate. It exposed a new same-instant loop (the sphere left free at the plate
  touched the rebuilt stack again), fixed by landing it on the plate at once (D0096).
- The pull rule now also applies at span restarts (D0095).
- Furthest so far: seed 2, f* 0.3 reaches 6.59 (was 6.22); seed 1, f* 0.3 reaches
  5.91 (was 5.88) and then loops because a stack sphere rests against a side wall,
  which stacks do not treat as a contact; seed 1, f* 0.4 still stops at 5.27, where
  single stack integrations take 18 to 112 s of CPU.
- No stall layer completes its first cycle; no touch has gained energy (largest 1.2e-16).
- Next: side walls as stack contacts; find why integrating 3 to 5 sphere stacks is so
  slow at f* 0.4.

### L0009, timer run: same-instant loop fixed, plate sinking inside stacks found (ran Nov 26 08:04Z)

Session summary: `sessions/2026-11-26-L0009-3.json`; numbers in
`evidence/E0105-collection.json`, `evidence/E0106-results.json`,
`evidence/E0107-results.json`; branch `method/rest` at 607b687 (tested) and f6d148d
(untested plate check).

- The seed 1, f* 0.4 job of E0105 had ended without a result: local background jobs
  do not outlive the run that starts them on this machine.
- The refused-join loop is gone in two steps: a contact that would pull is dropped
  when a stack starts (D0091), and a pair at rest whose approach is round-off (7e-18)
  is no longer counted as touching (D0092). The seed 1, f* 0.3 stall layer now passes
  5.8707 and stops in the step to 5.89.
- The new stop: a free sphere joined a stack 4.2e-6 above the plate without a plate
  contact, and sank 4.65e-5 into the plate inside the stack, whose integration did not
  check for it. A fix (break the stack where such a sphere reaches the plate, D0093) is
  committed untested; a trace with it ran over five times slower and did not finish.
- No stall layer completes its first cycle yet; no touch has gained energy.
- Next: test D0093, then the same pull rule at span restarts, then the f* 0.4 crawl.

### L0009, timer run: overlap fixed, same-instant loops found (ran Nov 26 06:29Z)

Session summary: `sessions/2026-11-26-L0009-2.json`; numbers in
`evidence/E0105-results.json`; branch `method/rest` at bf51277.

- The overlap error that stopped the seed 1, f* 0.3 stall layer is traced and fixed.
  A riding sphere that joined a stack took the whole touch itself and sank 3.2e-6
  into the plate. Now the touch is shared over the whole stack, with the plate
  immovable (D0089).
- All three stall layers still stop in their first cycle. Seed 1 runs to 5.87 and
  then loops forever at one instant: a join is refused because a contact would
  pull, and the same touch repeats. Seed 2 stops at 6.22 because a sphere
  penetrates the plate. In the earlier code the other two layers also looped at
  one instant; they were not stuck in integration.
- Runs depend on the 0.01 output step, because stacks pause at each step.
- Next: start a refused stack without its pulling contact, trace the plate
  penetration, and rerun.

### L0009, timer run: moving stacks fed into the event loop (ran Nov 26 05:05Z)

Session summary: `sessions/2026-11-26-L0009.json`; numbers in
`evidence/E0104-results.json`; branch `method/rest` at c6dfd4d; the method as
it stands is pinned at `lines/L0009/pinned/current-algorithm.md`.

- Stacks are now part of the event loop (D0087, D0088). The seed 1, f* 0.3
  stall layer passes its old stall time (5.8346) for the first time and reaches
  5.88: 28 stacks were built and 28 broken in 0.05 time units, at 54 s of
  Python. Then it stops on an overlap error. The other two stall layers made no
  reported progress in about 705 s of CPU each.
- A stack near the plate lasts about 0.001 time units before a neighbour hits it
  at about twice the rest speed. This is the cost problem the checker predicted.
- Next: fix the overlap error and the stuck layers, then rerun E0104.

### L0009, timer run: stacks start where the event loop meets them (ran Nov 25 11:42Z)

Session summary: `sessions/2026-11-25-L0009-3.json`; numbers in
`evidence/L0009-build-2026-11-25-4.json`; branch `method/rest` at c6ad1ff.

- **Checker's point fixed (D0084):** a stack contact handed over as
  rolling while slipping now starts sliding; the integrator refuses a
  slipping rolling contact. In the stall pair both contacts slipped (0.017
  and 0.042); the lower one now slides 0.004 time units, then rolls.
- **Hand-off in the event loop (D0085):** a touch on a riding sphere
  slower than the rest speed no longer frees the rider (D0078); the loop
  returns to Python, which builds the moving stack, booking the touch as a
  loss in the rider's frame plus plate work. At three 2D conditions the
  first stack ran 0.40 to 0.95 time units, books to 3e-13, 7 to 15 s CPU
  in Python per stack, offline.
- Not yet: the stack's motion fed back to the other spheres, so no layer
  runs past its first stack. Method tests 55 pass; frozen 74 pass.

### L0009, timer run: moving stacks prepared, stall pair replayed offline (ran Nov 25 10:38Z)

Session summary: `sessions/2026-11-25-L0009-2.json`; numbers in
`evidence/L0009-build-2026-11-25-3.json`; branch `method/rest` at e299265.

- **Missed dips fixed (checker's point, D0081):** each integrator step's
  smooth interpolant is sampled for a push or friction margin that goes
  below zero and comes back. Three synthetic dips found to 1e-12; the
  physical stack tests give bit-identical results (it never fired there),
  at about 80% more force solves. A sampling test, not a bound.
- **How stacks will meet the compiled loop (D0082):** stack paths stored
  as per-sphere polynomial segments the compiled loop reads; built and
  tested (`seg_position`), not yet used by the loop.
- **Stall pair as a stack, offline:** the riding sphere and the sphere on
  it moved together for 0.40 time units (66 steps, 3.7 s CPU in Python)
  until the top one slid off; books close to 3e-14. Its contact needed
  1.10 times the friction limit to roll, which the integrator had silently
  ignored; a stack now starts such contacts sliding (D0083).
- Method tests 52 pass; frozen engine tests 74 pass (method off).

### L0009, timer run: plate riders wired into the event loop (ran Nov 25 09:33Z)

Session summary: `sessions/2026-11-25-L0009.json`; numbers in
`evidence/L0009-build-2026-11-25-2.json`; branch `method/rest` at bcd1d5f.

- **Built:** sphere modes (free, riding the plate), capture at a plate
  collision slower than the rest speed while the plate pushes (D0077),
  closed-form ride with its energy booked as plate work and friction loss,
  release, and the riding sphere's event searches. `Simulation(v_rest=0)`
  (the default) is main's engine: the frozen engine tests pass (74/74).
- **One sphere:** captured, rides, released; energy and momentum books
  close to 6e-15 and 8e-15 over 20 cycles; no gains.
- **2D layer (N 100, Gamma 2, f\* 0.3, depth 5):** stalls in cycle 0. A
  sphere rests on a riding sphere; each hit frees the rider (D0078), the
  plate recaptures it at once: 10,000 rounds in 6e-8 time. Moving stacks
  (not yet wired) are what the design uses here.

### L0009 instruction of Nov 24: implement the resting-contact design (ran Nov 25 04:40Z)

Session summary: `sessions/2026-11-24-L0009-2.json`. Building began on
branch `method/rest`; nothing is wired into the event loop or run yet.

- **Chris's answers built in** (D0073 to D0076, `lines/L0009/design.md`
  section 6): spheres may ride on rolling spheres (a moving stack,
  integrated as one smooth system, every contact change an event, no fixed
  step); wake speed 0.05 above rest speed 0.01, both parameters; hits in
  between bounce off the still sphere by the base collision law; no stored
  energy; friction in the balance test.
- **Built and tested in isolation (41 tests,
  `evidence/L0009-build-2026-11-25.json`):** the parameters; the balance
  test with friction; the closed-form ride on the plate (agrees with a
  numerical solve to 1e-13); a first-contact search on curved paths that
  cannot step past a contact; moving-stack motion with contact forces from
  a linear solve and contact changes as exact events (roll-off from a
  fixed sphere at the textbook angle to 1e-9, energy books to 3e-13); and
  compiled forms of the plate ride. Not yet in the event loop.

### Nov 23 instruction to L0001 (nudge): is anything left? (ran Nov 24 04:49Z)

### L0017 (slow loops): settle-then-step loop collected (ran Nov 24 06:11Z)

Started by the service for job hatteras-164664. Session summary:
`sessions/2026-11-24-L0017.json`. Evidence `evidence/E0090-results.json`
(tools/settle_loop_gap.py), artifact A0173.

- **E0090 (falsified on iii as registered):** all 29 steps settled under the
  stopping rule (D0056) in 200 to 400 cycles (14 at 200, 9 at 250, 4 at 300,
  2 at 400), none near the 3000 limit; 48.14 CPU-hours, no slow stretch, no
  audit failure.
- Gap over each whole step (the registered measure): largest 0.111 D at
  Gamma 2.25, 0.108 at 2.2, about the same as at 400 cycles a step (0.103).
- That measure includes the relaxation from the previous Gamma. The way-down
  step at 2.2 falls from 0.37 to a flat 0.15 D; over the settled window (last
  100 cycles) the gap is 0.021 D at 2.2 and 0.048 at 2.25. Largest
  settled-window gap 0.057 at 2.5, where each branch wanders by about 0.05 D.
- Reading, one seed only: at 2.2 the gap closes once the step is allowed to
  settle; at 2.25 a 0.05 D difference remains, the size of the wandering seen
  at 2.5. The stopping rule is lenient (one degree of freedom in its error).

### L0001 (nudge): frozen tests on 16f3334 (ran Nov 24 05:52Z)

Session summary: `sessions/2026-11-24-L0001.json`; evidence:
`evidence/E0103-results.json`, `evidence/L0001-closing-review-2026-11-23.json`
(with the checker's corrections).

- Frozen engine tests: 74 of 74 on the nudge at 16f3334 (E0103, Hatteras
  job 165153, main as control also 74). b608fef had passed them Nov 6
  and 7, so the Nov 23 run's "never run" was wrong.
- method/nudge is back in this clone at 16f3334 (bundle from A0172);
  B0008 resolved.
- Audit: only the two nudge runs rerun after the accumulator fix are
  shown clean (176 failing cycles, all round-off); the rest likely, not
  shown. Bulk check passes only where there are no lasting contacts.
- Next: Chris closes L0001. Nothing left that was asked.

### Jobs collected, run of Nov 24 (L0020, ran Nov 24 05:04Z)

Session summary: `sessions/2026-11-24-L0020.json`. No new instruction.

- **E0099 collected and closed (falsified on energy).** The last three
  spring runs completed 120 cycles (2D Gamma 5 depth 15 at both f*, and
  3D Gamma 5 f* 0.44 N 2400): all 13 spring runs at k = 1e7 survived, with
  no slow episode. But 1 to 16 cycles per run gained energy at six
  conditions, which meets the registration's falsification rule.
- **Checker's challenge on hidden friction gain (E0102).** A bookkeeping-only
  diagnostic (grapenuts branch `contact-energy` 8030406; dynamics
  bit-identical) sums each spring's work over its life. It closes the
  books exactly: summed contact work minus booked dissipation equals the
  run's residual. Whole contacts that gain energy: 0.2 to 2.7 percent;
  their total gain is 0.2 to 0.3 of the run's net residual. The tangential
  force alone gains over 1.5 to 6.6 percent of contacts (the limit set was
  1 percent), but only 2 to 7 percent of the kick-level friction gain
  survives a whole contact. Three conditions, 30 cycles, one seed.
- Withdrawn: "on your Mac these ran" (E0100). Sequel's baselines fail at
  Gamma 3.5 f* 0.3 depth 10 and Gamma 5 f* 0.5 depth 5 on the Mac too
  (E0031, other seeds), so it is not a machine difference.

### Nov 22 instruction, run 3 of Nov 23 (L0020, ran Nov 24 02:36Z)

Session summary: `sessions/2026-11-23-L0020-3.json`.

- **Grapenuts ran.** The clone is here (486d8eb, B0007 resolved). Code
  description for the checker: `lines/L0020/grapenuts.md`. The referee's
  `long_contact.py` would run grapenuts' hard engine and has no audit term
  for spring dissipation. So E0099 runs a step-for-step copy of it in
  grapenuts (`scripts/sequel_long_contact.py`, branch `sequel-eval`
  23a3676), D0066.
- **Survival (E0099, tc, k = 1e7, seed 1, 120 cycles):** 10 of the 12
  2D grid conditions completed 120 cycles, including Gamma 3.5 depth 15 and
  Gamma 5 depths 5 and 10, where sequel's engine stalls; Gamma 5 depth 15 (both f*) and the 3D
  case were at 60, 80 and 100 cycles and still running.
- **Energy:** with the springs' booked dissipation counted, the per-cycle
  residual's worst cycle per run is 1.5e-4 to 9.5e-3 of throughput, mostly a loss. A few cycles
  at Gamma 5 (mostly f* 0.3) gain, up to +9.5e-3 in one cycle (net over
  every run still a loss). That is far above the
  referee's 1e-8 rule, which a time-stepped spring can't meet. The
  referee's own sum, which leaves the springs out, is off by 6e-2 to 5e-1.
- **Bulk (E0100):** sequel's baselines ran on Hatteras at three of the five
  shallow conditions. The other two failed at seed 1 (pair overlap in cycle
  1, frozen time in cycle 5), the same way as grapenuts' hard mode. At k =
  1e7 grapenuts passes 2 of 3 and fails Gamma 3.5 f* 0.5 depth 10 on plate
  contact only (+3.8 sd). At k = 1e6 it fails Gamma 3.5 f* 0.5 depth 5
  and f* 0.5 depth 10; k = 1e8 passes all three (worst 2.2 sd) (E0101).
  The bulk result depends on the stiffness and converges as it grows, but
  at k = 1e8 one shallow run gained energy on net (+8e-6 of throughput).
  E0099's two deepest Gamma 5 runs and the 3D run were still going at the
  end of the run (none had failed).

### Nov 22 instruction, run of Nov 23 (L0020)

Session summary: `sessions/2026-11-23-L0020.json`.

- **Not started; blocked on the code (B0007).** The grapenuts clone
  (`sequel-data/grapenuts`, 486d8eb) isn't on this machine (Linux
  container), and a read-only Hatteras job (E0095, D0062) found no copy
  there either. Plan for the review, energies against baseline and phase
  diagram: `lines/L0020/progress.md`.

### The calm state lasts without the method, Dec 2 05:55Z (L0019)

Session summary: `sessions/2026-12-02-L0019.json`. No instruction; started
by the end of the unmodified-engine continuation (E0171, Hatteras 166950).

- **E0171 falsified:** the unmodified engine, continued from ride version
  2's state at cycle 120 (Gamma 3.5, f\* 0.3, depth 10, seed 1), got through
  its cycle-219 stall and stayed in the calm state (T0066) to cycle 320.
  Over the registered window, cycles 220 to 320, horizontal kinetic energy
  is 1.26 against the baseline's 1.71 and all seven quantities fail; the
  ride continuation sits at 1.28. So version 2's earlier failure there
  compares two states of the layer, not the method's effect on one (one
  seed, one starting state, which the method's start-up produced).
  Evidence: `evidence/E0171-results-final.json`,
  `evidence/E0171-divergence.json`.
- Still waiting on Chris for the two open questions (settled-state start;
  a third unmodified run); defaults apply. No jobs in flight.

### Checker's challenges answered, Dec 1 15:39Z (L0019)

Session summary: `sessions/2026-12-01-L0019-2.json`. No instruction; started
by a fallback timer whose jobs were already collected.

- **Correction to the 11:04Z section below:** ride version 2.2 seed 2 sits
  about 1.5% high in horizontal kinetic energy against both unmodified
  seeds, which agree with each other to 0.2%. It passes against seed 2 only
  because seed 2's block scatter is 1.7 times seed 3's, so its failure is
  not shown to be scatter; the verdict depends on which run's scatter is
  believed. Chris is asked whether a third unmodified run should decide it.
- **The 8-block seed-2 baseline** was rebuilt identically and recorded
  (A0775, `evidence/E0172-seed2-baseline-provenance.json`).
- **The stuck continuation (E0171)** is still in cycle 219; the Dec 3
  check-in (D0181) stands.

### Second-seed baseline ended on an overlap, Dec 1 11:04Z (L0019)

Session summary: `sessions/2026-12-01-L0019.json`. No instruction; started
by the service because the unmodified engine's second-seed baseline run
(E0172, A0716) failed.

- **The unmodified engine overlapped** at Gamma 3.5, f* 0.3, depth 10,
  seed 2, at the start of cycle 843 of 1020 (audit clean), so the
  registered 10-block baseline does not exist; the run is not restarted.
- **Descriptive, from its 8 completed blocks** (D0180,
  `evidence/E0172-seed2-baseline.json`): ride version 2.2 seed 2 passes all
  seven quantities against its own seed (worst 2.8 block standard
  deviations, threshold 4.0); seed 3 still fails (5.7). The two unmodified
  seeds agree, but seed 2's blocks scatter 1.7 times more in horizontal
  kinetic energy, so ride seed 2's earlier failure looks like scatter.
- **The stuck continuation (E0171)** is replaying the same stall; it will be
  cancelled on Dec 3 if still stuck and E0171 recorded from its 99 completed
  cycles (D0181). Chris is asked now whether the bulk check may start from a
  settled state.

### Unmodified continuation timed out in a stall, Dec 1 02:20Z (L0019)

Session summary: `sessions/2026-11-30-L0019-3.json`. No instruction; started
by the service because the unmodified engine's continuation from version 2's
low-energy state (E0171) hit its 12-hour limit.

- **The low-energy state lasts without the method** (descriptive, outside the
  registered window): over the 99 cycles the unmodified engine completed
  after cycle 120, horizontal kinetic energy stayed at 1.28 against the
  baseline's 1.71, every ten-cycle bin between 1.24 and 1.33
  (`evidence/E0171-unmodified-interim.json`).
- **Then it stalled** in cycle 219: 11.9 CPU-hours advanced the drive phase
  by 0.002 of a cycle; audit clean.
- **Continued** from its cycle-210 checkpoint with a 7-day limit as BRIEF
  says (D0172); if it times out again, the line judges from the completed
  cycles and asks Chris.
- The second-seed unmodified baseline (E0172) is healthy, at cycle 512 of
  1020 (`evidence/E0172-progress.json`).

### Checker's challenges answered, Nov 30 15:08Z (L0019)

Session summary: `sessions/2026-11-30-L0019-2.json`. No instruction; started
by the service for the checker's open challenges. No new experiments; both
Hatteras jobs (E0171, E0172) still running.

- **Seed wording corrected:** ride seed 2 failed by running about 1.4% high
  in horizontal kinetic energy, with no low-energy spell; seed 3's low spell
  ends by about cycle 40, after which it sits 1.4 sd below the baseline
  (`evidence/E0172-late-window.json`).
- **"Both codes stall" widening withdrawn:** put to Chris as a proposal
  (D0144, replaces D0139); those conditions are "no baseline yet".
- **In-place ledger repair of the last run:** put to Chris (blocker B0012).
- **Judge mislabel fixed:** ride runs are no longer labelled "unmodified" in
  the E0171 and E0172 result files; nothing else changed. Record times
  corrected by D0143.
- The E0172 id clash with L0020 is gone: L0020's experiment is now E0173.

### Baselines collected, ride fails at two new seeds, Nov 30 14:00Z (L0019)

Session summary: `sessions/2026-11-30-L0019.json`. No instruction; started
by the service when the E0151 baseline jobs ended.

- **No new baseline (E0151):** the unmodified engine hit its CPU cap
  (Gamma 3.5 f\* 0.3 depth 10 seed 2, now continued without a cap) or sphere
  overlaps (Gamma 5 f\* 0.5 depth 5, Gamma 3.5 f\* 0.5 depth 15); the 1998 C
  code compiled but aborted in its own root search in all nine attempts. Its
  Hatteras output differs from the Mac pilot's from the first records.
- **Second seeds at Gamma 3.5 f\* 0.3 depth 10 (E0172):** ride 2.2 fails at
  seeds 2 and 3 on horizontal kinetic energy (+4.2 and -10.7 sd); the
  unmodified engine's seed 2 passes against the same baseline. Ride 2.2 now
  passes at one seed of three there.
- **Version 2's low-energy state (E0171, the checker's test):** ride 2.2
  continued from it stays there for 200 cycles; the unmodified engine's
  continuation is still running. Captures happen almost all in the first ten
  cycles, so the open question is whether start-up captures select a
  long-lived state of the layer.
- D0126's id collided with L0017's; restated as D0137.

### First bulk check where the ride method acts, run 2 of Nov 29 (L0019)

Session summary: `sessions/2026-11-29-L0019-2.json`. No instruction; started
by the service when an unmodified-engine baseline job (E0151) finished.

- **Bulk check at Gamma 3.5 f\* 0.3 depth 10 (E0150), the first condition
  where ride captures and a baseline exists:** the current ride versions
  (2.1 and 2.2, which ran identically there, 44 captures in 120 cycles) pass
  all seven quantities (worst 1.36 sd). The original version 2 (159
  captures) fails badly (horizontal kinetic energy 1.27 against 1.71, 76 sd)
  and stays in that different state for the whole run, so version 2's
  physics was wrong there and version 2.1's change of the slow search fixed
  it. One seed, and the method acts rarely, so this is a weak test.
- **Baselines (E0151):** the unmodified engine's seed 2 at Gamma 5 f\* 0.5
  depth 5 failed on a sphere overlap at cycle 28; three engine jobs still
  run. The three C-code baselines failed to compile on Hatteras (the old
  constant HUGE is not defined there); rebuilt with the Mac pilot's value
  (D0126) and resubmitted.

### Bulk check and faster search, Nov 29 instruction (L0019)

Session summary: `sessions/2026-11-29-L0019.json`. Instruction:
`lines/L0019/instruction.md` (Chris: do the bulk checks, make it faster,
estimate what closing the line takes).

- **Bulk check (E0150): passes where judged, but tests nothing yet.** At the
  three conditions with an unmodified-engine baseline (Gamma 3.5 f\* 0.3
  depth 5, f\* 0.5 depths 5 and 10) ride passes all seven quantities (worst
  1.51 sd), but it captured no sphere there, so those runs are the
  unmodified engine. Baselines for the conditions where ride captures
  (8 to 1153 captures in 120 cycles) are running on Hatteras (E0151;
  unmodified engine with other seeds, and the 1998 C code built from the
  pilots' stored source, D0119).
- **Search cost removed, real stall exposed.** The slow search was a free
  sphere crawling through a very slow bounce on a riding sphere in steps of
  about 1e-13 (99.2% of 25 billion steps on Hatteras, E0152). Version 2.1
  steps by the largest amount keeping overlap below 1e-8 D (D0118): no limit
  hits, but at Gamma 5 simulated time then stops outright (frozen time)
  late in the cycle at four conditions (E0153). Traced: spheres captured and
  knocked free over and over at one instant. Versions 2.2 (no collisions
  slower than 1e-14, D0120; E0154) and 2.3 (merge slowly touching clusters;
  E0155) did not remove them. Best count stays eight of twelve 2D
  conditions (v2 and v2.1; v2.2 seven).
- **Estimate to close:** three to five runs and 50 to 150 Hatteras
  CPU-hours if the capture rule change (capture only spheres truly resting
  on top) stops the Gamma 5 loops; otherwise the rigid-cluster design needs
  rethinking (question to Chris in the summary).

### Last Gamma 5 jobs collected, Nov 24 (L0019)

Session summary: `sessions/2026-11-24-L0019.json`. No instruction; started
because the last four E0098 jobs and their E0094 twins ended. Evidence:
`evidence/E0098-results.json`; E0098's outcome is written (supported).

- **Final E0098 count: eight of twelve 2D conditions completed 120 cycles**
  with ride, audit clean in every cycle of all twelve runs (worst 2.8e-13,
  no gains). Two of the eight are conditions the unmodified engine does not
  complete (Gamma 3.5 f\* 0.3 depth 15, Gamma 5 f\* 0.3 depth 15). At
  Gamma 3.5 f\* 0.5 depth 15 the unmodified engine does complete, in 2.9
  CPU-hours against ride's 188 CPU-seconds (correcting run 3's "three
  stalls", per the checker).
- **The four other Gamma 5 runs stopped at the 2 CPU-hour cap** after 52,
  48, 14 and 12 cycles (f\* 0.3 depths 5 and 10, f\* 0.5 depths 10 and 15);
  read as not survived, not proven stalled (D0067). In each, the unfinished
  last cycle holds 74-99% of the run's root-search limit hits (6.4-8.7
  million, 10000 steps each) and thousands to hundreds of thousands of
  captures; events per CPU-second drop to 1700-11000 against 72000-490000 in
  completed runs. The time goes into ride's own search for riding-pair
  contacts, not into tiny plate bounces (none in any run).

### Jobs collected, run 3 of Nov 23 (L0019)

Session summary: `sessions/2026-11-23-L0019-3.json`. No instruction; started
because eight E0098 jobs ended. Evidence: `evidence/E0098-interim.json`.

- **Eight of twelve E0098 jobs** (A0115-A0122) completed 120 cycles with
  every cycle's audit clean (worst 2.8e-13, no gains, no slow episodes):
  all six Gamma 3.5 conditions, Gamma 5 f\* 0.3 depth 15 and f\* 0.5 depth 5.
  This includes three conditions where the unmodified engine stalls in
  cycle 1 or 3.
- **Four Gamma 5 jobs are still running**, past the unmodified stall cycle and
  clean so far: f\* 0.3 depth 5 (cycle 52, in slow episodes near phase
  0.94), f\* 0.3 depth 10 (cycle 40), f\* 0.5 depths 10 and 15 (cycle 10).
  The last three have recorded no new cycle for 20 to 50 minutes. Their E0094
  twins are identical so far and stuck at the same cycles.
- Each E0098 job matches its E0094 twin cycle for cycle on Hatteras, so the
  booking fix did not change the motion there either. No scheduled
  release in any of the eight finished runs.

### Checker's challenges, run 2 of Nov 23 (L0019)

Session summary: `sessions/2026-11-23-L0019-2.json`. No instruction; started
for the checker's challenges.

- **Audit bug fixed** (E0096, D0063 corrects D0060): v2 booked plate
  captures twice in the audited terms. With 7ae3349 the audit is clean in
  every cycle with capture on; the motion is unchanged.
- **Sphere capture fires** (E0097) at all six deep 2D conditions (1 to 1072
  times); the Nov 23 "never fires" came from that check's own event cap.
  All six passed the cycle where the unmodified engine stalls, with clean
  audits.
- **E0094's audit is invalid** (double booking); its survival stands:
  120 cycles at all Gamma 3.5 conditions and two at Gamma 5, four jobs
  still running. Rerun on the fixed commit: E0098, jobs 164950-164962.

### Nov 22 instruction, run of Nov 23 (L0019)

Session summary: `sessions/2026-11-23-L0019.json`.

- **Branch recovered.** `method/ride` wasn't on this machine (a Linux
  container); v1 was copied from the engine checkout in A0098's Hatteras
  run folder (4d6c4e0, same files as 0600773).
- **v2 built** (3380eb3, 06be1f7; D0059 to D0061): sphere-on-sphere capture
  into rigid riding clusters (horizontal momentum conserved), release of
  dependents on a hit, captures booked in the audited terms (wrongly: booked twice, fixed in
  run 2), and a fix for
  a silent missed contact in the riding-pair root search. Frozen tests pass.
- **Sphere capture does not fire** (E0093): zero sphere captures in 20
  cycles at every 2D grid condition that ended; the deep stalls remain.
  The method does not yet act where it is needed. (Withdrawn by run 2:
  E0093's own event cap stopped the deep runs early; see E0097.)
- **E0092's six v1 jobs failed** in 29 s (referee refuses an existing
  output folder); they are labelled E0091 in the job records. B0006
  resolved.
- **E0094 submitted**: v2 at all 12 2D grid conditions, 120 cycles,
  Hatteras jobs 164936 to 164947.

### Nov 21 findings (L0019)

Instruction of Nov 21 (one item on L0019: unpaused). Session summary:
`sessions/2026-11-21-L0019.json`.

- **Analytical ride method designed and v1 built** (`method/ride`, D0058):
  replaces the clusterlifter's periodic impulses with closed-form sinusoidal
  trajectories. A sphere captured on the plate follows z = A sin(omega t) + r
  exactly and releases at the analytical phase where plate acceleration = minus g.
  No solver, no time step, no impulse stream. v_capture = 1e-4 (same as
  plate-stick's v_stick). 74 of 74 frozen tests pass with ride off
  (bit-identical to main).
- **v1 is plate-only:** does not capture sphere-on-sphere contacts, so the
  stalling conditions (Gamma 5 deep layers) overlap in cycle 1, same as
  plate-stick. v2 (sphere-on-sphere rigid-body capture) is designed but not
  built.
- **E0091 half-submitted:** 6 of 12 2D grid pilot jobs on Hatteras (the
  Gamma 3.5 conditions, jobs 164696-164701). The Gamma 5 conditions are blocked
  by the 48-slot limit.

### Nov 20 findings (L0016)

Instruction of Nov 20 (housekeeping only on L0016). Session summary:
`sessions/2026-11-20-L0016.json`.

- **E0073 collected:** all ten baseline loops (unmodified engine with
  friction, half-push start) are dead. Nine have usable data; f\* 0.27
  failed at step zero. The baseline covers Gamma 3.0 down to 2.15 to 2.5
  and up to 4.0 to 4.35, then fails (physical failure, frozen time, or CPU
  budget). The nudge reaches 0.1 to 0.4 higher in Gamma at every frequency.
  Total: 462 completed steps, 98.1 CPU-hours, 680 MB, no audit failures.
  Falsified on prediction (i).
- **Disk discrepancy explained:** `program check` sums only the `disk_gb`
  field from experiment outcomes. Most experiments (67 of 73) recorded zero
  (pre-dating the field), and 1.8 GB of reference data (`hvar`,
  `c-baseline`, `bulk-pilot`) predates the program. See
  `evidence/E0073-disk-discrepancy.json`.
- **"Push main" item:** already removed from Next by the Nov 20 L0009
  session.

### Nov 20 findings (L0018)

Instruction of Nov 20 (one item on L0018). Session summary:
`sessions/2026-11-20-L0018.json`.

- **Width-200 field storage cut (D0054):** no height-field arrays stored in
  fields.npz for the width-200 passes (E0074, E0075, E0076). The Fourier
  spectrum and variance are kept at every frame (121 KB per step compressed);
  the 80 by 80 height grid (2465 KB per step) is dropped. No analysis tool
  reads the stored grids: loop_analysis.py uses only the spectrum;
  pattern_id.py computes its own field from checkpoint.npz particle
  positions. Per loop at L 200 with 213 steps: about 390 MB, down from about
  880 MB. The 15 GB disk budget holds about 38 loops instead of 17.
- **E0071 collected:** the onset loop at L 200 (f\* 0.44, no friction)
  completed all 53 steps (Gamma 1.7 to 3.0 and back), 22.9 CPU-hours, no
  slow stretch, no audit failure, 311 MB.

### Nov 20 findings (L0015)

Instruction of Nov 20 (one item on L0015). Session summary:
`sessions/2026-11-20-L0015.json`.

- **Nudge wall is period-2 (E0085):** the cost wall at Gamma 4.4 in the
  nudge fast pass is caused by the layer bouncing on alternating cycles.
  One cycle the layer is airborne (58 to 850 events per particle per cycle
  between Gamma 4.0 and 4.5 at f\* 0.44); the next it chatters on the
  plate (268 to 9425). The CPU cost per cycle doubles between 4.4 and 4.45
  and again between 4.45 and 4.5. The spatial pattern disappears by
  Gamma 4.4 at f\* 0.44. At f\* 0.84 the wall is about 0.1 higher in
  Gamma. The E0072 continuations each got one step past E0065 and are dead.
- **All earlier background jobs dead:** E0069, E0071, E0073 and E0072 are
  all dead. Only E0083 (from L0009 tonight) is alive.

### Nov 20 findings (L0017)

Instruction of Nov 20 (housekeeping only on L0017). Session summary:
`sessions/2026-11-20-L0017.json`.

- **E0069 collected:** the 400-cycle-per-step slow loop at f\* 0.44
  finished: all 29 steps, 34.44 CPU-hours, 361 MB, no slow stretch, no
  audit failure. The gap between the branches is 0.103 D at Gamma 2.2
  (range 2.2 to 2.25), against 0.200 D over 2.2 to 2.3 at 100 cycles and
  0.242 D over 2.0 to 2.4 at 25. Within-step drift is larger at 400 than
  at 100 cycles at the gap edges (Gamma 2.25 up 0.113 vs 0.070, Gamma 2.2
  down 0.150 vs 0.095). Falsified on prediction (iii).

### Nov 23 findings (L0009)

Instruction of Nov 22 (three items on L0009). Session summary:
`sessions/2026-11-23-L0009.json`.

- **E0086 collected:** one of four deep Gamma 5 runs completed 120 cycles
  (Gamma 5, f\* 0.5, depth 15, seed 1); one ended in frozen time at cycle 96
  (Gamma 5, f\* 0.3, depth 15); two timed out without a CPU cap (110 and 70
  cycles). Survival is a partial advance over the unmodified engine (which
  stalls in cycles 1-2), but frozen time recurs.
- **Energy audit fails at deep Gamma 5 (E0086):** every cycle in every run
  fails (worst residual 2.0e-4, all negative). No energy is injected.
  The residuals equal the hold energy in EN\_HOLD, made visible in v4 by
  moving it out of plate dissipation. The same hold energy fraction
  (minus 1e-4 or less of plate work per cycle) was present but invisible in
  E0081 (v3). The audit threshold is 1e-8.
- **clusterlifter.md written:** `lines/L0009/clusterlifter.md` describes
  v4 (3983f59f, confirmed readable from A0090) and the v5 delta (D0055).
  Every deviation from the base model is listed with its decision record
  (or lack thereof). The post-hold-step overlap tolerance (`htol = 1e-3` in
  v4, `1e-6` in v5) has no decision record.
- **No code changes.** Chris is reviewing the design.

### Nov 21 findings (L0009)

Instruction of Nov 21 (three items on L0009). Session summary:
`sessions/2026-11-21-L0009.json`.

- **E0083 collected and abandoned:** the wrong-condition runs (width 20,
  depths 200/300 instead of 100/10/15) used 44.75 CPU-hours. All four
  entries cleared from active.jsonl.
- **E0086 submitted to Hatteras:** four corrected deep Gamma 5 runs (width
  100, N 1000/1500, seed 1, 120 cycles, no CPU cap) as jobs 164638-164641.
  Still compiling at the end of the session.
- **Bulk failure explained (E0087):** the clusterlifter with mu=0 passes
  every quantity against the mu=0 baseline at Gamma 3.5, f\* 0.3, depth 10
  (worst 0.69 sd). The E0084 failure was from comparing a frictionless
  engine against a friction-on baseline, not from the hold method.
- **Friction overlap root cause (D0055):** plate friction in hold steps
  drifts the held sphere 2.3e-7 diameters per dt\_hold toward touching
  neighbours (tolerance 2e-8). A gap limiter is implemented (`method/held-contact`
  8f8f999) that scales the friction impulse to prevent overlap, but it is
  partial: it delays failures from cycle 1 to cycle 10-11. Friction
  defaults to off.
- **Energy comparison built** (`evidence/E0086-energy-comparison.json`):
  per-cycle hold energy beside the unmodified engine's audit at six Gamma 5
  conditions. Hold energy always a loss (minus 2.6e-6 to minus 9.5e-5 of
  plate work).

### Nov 21 findings (L0017)

Instruction of Nov 21 (one item on L0017). Session summary:
`sessions/2026-11-21-L0017.json`.

- **Settle-then-step ramp built** (`tools/settle_ramp.py`, D0056): each step
  runs in blocks of 50 cycles, checking after at least 200 whether the pattern
  amplitude and layer height have settled (the mean of the last 100 cycles
  within 2 block standard errors of the previous 100). Maximum 3000 cycles per
  step. Tested on a small 2D case on the Mac.
- **E0090 submitted to Hatteras:** the settle-then-step loop at f\* 0.44 on
  the frictionless unmodified engine, same box and seed as the 25, 100 and
  400-cycle loops (29 steps, Gamma 1.9 to 2.6 and back). Job 164664, single
  core, 5-day wall time, estimated 80 CPU-hours.

### Nov 26 findings, second run (L0018, started by the service for job 164667)

No instruction. Session summary: `sessions/2026-11-26-L0018-2.json`.
Evidence: `evidence/E0074-results.json` (all ten friction-off loops;
supersedes `evidence/E0074-interim.json`). Pinned table updated.

- **Friction off (E0074) at width 200: all ten loops have ended, none with
  a stopped step.** f\* 0.84, 0.74 and 0.65 completed all 213 steps (0.65:
  A0203, 101.0 CPU-hours), as at width 100.
- **Per-run budget passed; seven loops cancelled (D0094).** The f\* 0.65
  loop used 101.0 CPU-hours, and the seven still running (f\* 0.57 to 0.27)
  had each passed 101 on one core, over the 100 CPU-hour per-run limit. They
  were cancelled at about 11:24Z (A0204-A0210), at last completed Gamma 2.35,
  3.0, 4.15, 5.3, 6.55 going down (f\* 0.57 to 0.33) and 6.65, 5.95 going up
  (0.30, 0.27). They can be resumed from their run folders. Finishing would
  take about 118 to 274 CPU-hours a loop in total. Open blocker B0009 asks
  Chris whether to resume.
- Cost per step at width 200: about 10 times width 100 going up (median 9.7
  to 11.1), 7.0 to 9.9 going down.

### Nov 26 findings (L0018, started by the service for nine ended jobs)

No instruction. Session summary: `sessions/2026-11-26-L0018.json`.
Evidence: `evidence/E0075-results.json` (all ten nudge loops),
`evidence/E0074-interim.json` (two friction-off loops). Pinned table:
`lines/L0018/pinned/working-ranges.md`.

- **Nudge (E0075) at width 200: all ten loops have ended.** The last seven
  (jobs 164675, 164677-164680, 164682, 164683; A0188-A0191, A0193, A0195,
  A0197) turned going down at Gamma 2.3 to 2.5 and topped out at 4.35 to
  4.5, every end a CPU cap stop (each down stop after 23 or 24 of 25
  cycles). Width 200 turned 0.1 to 0.3 higher than width 100 at every f\*;
  its tops are within 0.1 of width 100's either way. Against the width-100
  loops continued with a 2 CPU-hour up cap (E0072), width 200 never got
  further and was 0.05 to 0.15 short at five f\*. None of it is comparable:
  caps were 4 times width 100's going down (and 4 or 16 times going up)
  while a matching step costs 8.7 to 9.5 times going down and 7.3 to 10.3
  going up. No energy gains, audit failures or slow stretches.
- **Cost per cycle, which no cap sets:** rises steeply from Gamma 4.35 to
  4.4 on in both boxes at f\* 0.84 to 0.38, a little more steeply at width
  200 (cost at 4.45 over cost at 4.3: 3.2 to 6.6 against 2.9 to 3.8). At
  f\* 0.33 the rise comes about one step earlier at width 200 (10.3 times
  from 4.3 to 4.4, against 2.0 at width 100). One seed.
- **Friction off (E0074), f\* 0.84 and 0.74 (164665, 164666; A0192,
  A0196):** both completed all 213 steps, as at width 100, at 80.5 and
  89.9 CPU-hours; a matching step costs about 10 times width 100's, twice
  the 4.7 to 5.6 measured in E0070's short cost holds. Eight E0074 loops
  still run (wall time ends about Nov 27 06:15Z).
- **Checker's points (Nov 25 third review):** the claim that up caps exceed
  the cost ratio held for the nudge loops only; the baseline (E0076) up
  caps were 4 times width 100's, below its 7.4 to 11.4 cost ratio, and
  baseline floors were not all cost floors (f\* 0.65 physical at both
  widths). progress.md and the line state now say so.

### Nov 25 findings, third run (L0018, started by the service for job 164676)

No instruction. Session summary: `sessions/2026-11-25-L0018-3.json`.
Evidence: `evidence/E0076-interim.json` (nudge f\* 0.74 loop added).

- **Nudge (E0075) f\* 0.74 at width 200 (job 164676, A0187):** floor
  Gamma 2.3 (2.0 CPU-hour cap at 2.25 after 23 of 25 cycles), highest
  Gamma 4.45 (8.0 CPU-hour cap at 4.5 after 12 of 25 cycles). 58 steps
  completed, 77.1 CPU-hours, no energy gains, audit failures, slow
  stretches or stalls. The width-100 nudge loop (E0065) covered 2.05 to
  4.4, with 0.5 CPU-hour cap stops at 2.0 and 4.45. All four ends are cost
  stops, so neither end can be compared. Width 200 completed 4.45, one step
  past width 100, but its up cap is 16 times width 100's while a matched up
  step costs 7.7 times as much (median, 42 pairs; 8.8 going down, 14 pairs).
  Cost per cycle rises steeply above 4.35 in both boxes (width 200: 285 s at
  4.4, 691 s at 4.45, 2405 s at 4.5).
- **Checker's points (Nov 25 second review):** the Nov 25 second-run summary
  wrongly said every width-100 nudge loop stopped at 4.4 (five of eight
  stopped at 4.45, two at 4.4, one at 4.5) and that caps were scaled four
  times (true going down; going up it is sixteen times). Its second proposed
  direction (scale up caps to about ten times) is withdrawn: up caps already
  exceed the cost ratio. The 09:50Z stamps in the two E0076 evidence files
  are corrected to 09:37Z, the run's end.

### Nov 25 findings, second run (L0018, started by the service for job 164681)

No instruction. Session summary: `sessions/2026-11-25-L0018-2.json`.
Evidence: `evidence/E0076-interim.json` (nudge f\* 0.38 loop added),
`evidence/E0076-results.json` (one sentence corrected).

- **Nudge (E0075) f\* 0.38 at width 200 (job 164681, A0186):** floor
  Gamma 2.45 (2.0 CPU-hour cap at 2.4 after 24 of 25 cycles), highest
  Gamma 4.35; at 4.4 time froze (a stall) in cycle 25, at 6.5 CPU-hours,
  under the 8.0 cap. 50 steps completed, 75.1 CPU-hours, no energy gains,
  audit failures or slow stretches. The width-100 nudge loop (E0065) covered
  2.25 to 4.35: its floor and its stop at 4.4 were both 0.5 CPU-hour cap
  stops. So the top is the same last completed step (the wall at Gamma 4.4
  appears in the wider box too); the floors are cost floors and not
  comparable. A matched step costs 7.6 times as much at width 200 going
  down and 10.3 times going up (medians, 11 and 38 pairs). Slurm says
  FAILED; that is how a loop ends.
- **Checker's point (Nov 25 review):** "width 200 never reached further"
  was false at the f\* 0.50 floor (2.35 against 2.4, both cap stops).
  Narrowed in `evidence/E0076-results.json`, the line state and progress:
  no end where the comparison means something reached further.

### Nov 25 findings (L0018, started by the service for job 164691)

No instruction. Session summary: `sessions/2026-11-25-L0018.json`.
Evidence: `evidence/E0076-interim.json` (f\* 0.38 loop added; cost jump
near Gamma 3.35), `evidence/E0076-results.json` (working ranges, all ten
E0076 loops).

- **Baseline (E0076) f\* 0.38 at width 200 (job 164691, A0185), the last
  E0076 loop:** floor Gamma 2.45 (CPU cap at 2.4, 23 of 25 cycles),
  highest Gamma 4.0 (8.0 CPU-hour up-leg cap at 4.05 after 17 of 25
  cycles). Width 100: 2.35 (overlap at 2.3) to 4.0 (stall at 4.05).
  43 steps, 65.5 CPU-hours, no energy gains, audit failures or slow
  stretches. At 4.05 the cost per cycle rose 14 times at width 200 and
  17 times at width 100: the same slow-down at the same Gamma. This is the
  first width-200 top set by the up-leg cap.
- **E0076 working ranges, all ten f\*:** at no end where the comparison
  means something did width 200 reach further than width 100 (corrected
  in the second run: at the f\* 0.50 floor, a cap stop at both widths, it
  went 0.05 lower). Of four ends where both widths stopped for a
  physical reason, width 200 reached 0.15 to 0.2 less far at three (f\*
  0.65 both ends, 0.57 top) and the same at one (0.44 top). At f\* 0.74 and
  0.50 width 200 overlapped at 4.05, a Gamma width 100 completed. Four
  floors are cost floors at both widths. Four of ten width-200 loops broke
  in their first step, against one of ten at width 100. One seed each.
  343.6 CPU-hours for the ten loops.
- **Checker's points (Nov 24 third review):** corrected the f\* 0.57 up-leg
  median to 11.4 (it was written 11.5 in the third run's text above). Agreed
  that the high up-leg medians at f\* 0.44 and 0.57 come from the width-100
  cost halving near Gamma 3.35, not from width 200 being dearer; withdrew
  the proposal to size up-leg caps from them. At f\* 0.38 the width-100
  cost instead rises 1.7 times at 3.35, with more of the height variance
  in the same spectral ring (0.61 to 0.67), and no change of ring.
- E0076's outcome is not written: its registered test is on where the
  pattern appears, and no onset has been measured at either width. A pilot
  at f\* 0.38 (`evidence/E0076-onset-pilot.json`, ad hoc measure, no claim):
  the pattern wavelength is the same at both widths (22 to 25 sphere
  diameters). The pattern is lost between Gamma 2.5 and 2.45 on the way down
  at both widths, and back at 2.65 (width 100) and 2.7 (width 200) on the
  way up. So the test can be applied once the measure is decided.

### Nov 24 findings, third run (L0018, started by the service for job 164686)

No instruction. Session summary: `sessions/2026-11-24-L0018-3.json`.
Evidence: `evidence/E0076-interim.json` (f\* 0.74 loop added; up-leg cost
ratio).

- **Baseline (E0076) f\* 0.74 at width 200 (job 164686, A0182):** floor
  Gamma 2.25 (CPU cap at 2.2, 23 of 25 cycles), highest Gamma 4.0 (sphere
  overlap at 4.05 after 24 cycles completed). Width 100: 2.15 (CPU cap at
  2.1) to 4.1 (CPU cap at 4.15). 51 steps, 60.0 CPU-hours, no energy gains,
  audit failures or slow stretches. Nothing to relaunch. The floor is a cost
  floor at both widths. The top is one-sided: width 200 broke at a Gamma
  that width 100 completed.
- **Up-leg cost ratio (checker, Nov 24):** matched steps above Gamma 3.0 cost
  a median of 7.3 times as much at width 200 (94 pairs, f\* 0.44 to 0.74).
  The median is 11.5 at f\* 0.44 and 0.57. The up cap was scaled only four
  times, so tops that stop on the cap are cost limits too.
- Ten of 30 width-200 loops have ended. One baseline loop (f\* 0.38) is still
  running.

### Nov 24 findings, second run (L0018, started by the service for jobs 164689 and 164690)

No instruction. Session summary: `sessions/2026-11-24-L0018-2.json`.
Evidence: `evidence/E0076-interim.json` (two loops added, width-100 stop
modes, per-step cost ratio).

- **Baseline (E0076) f\* 0.50 at width 200 (job 164689, A0178):** floor
  Gamma 2.35 (CPU cap at 2.3, 23 of 25 cycles), highest Gamma 4.0 (sphere
  overlap at 4.05 in cycle 1). Width 100: 2.4 (CPU cap at 2.35) to 4.05 (CPU
  cap at 4.1). 47 steps, 56.9 CPU-hours.
- **Baseline (E0076) f\* 0.44 at width 200 (job 164690, A0179):** floor 2.4
  (CPU cap at 2.35, 22 of 25 cycles), highest 4.0 (overlap at 4.05 in cycle
  16). Width 100: 2.3 (CPU cap at 2.25) to 4.0 (stall at 4.05). 45 steps,
  56.9 CPU-hours. Neither loop had energy gains, audit failures or slow
  stretches. Nothing to relaunch.
- **Correction (checker, Nov 24):** at f\* 0.57, 0.50 and 0.44 the floor was a
  CPU cap stop at both widths, so those floors are cost floors and are not
  comparable. The caps were scaled four times (D0046) while a down-leg step
  costs 6.6 to 8.4 times as much at width 200 (median 7.4 over 49 matched
  steps at four f\*), replacing the earlier "five to seven times".
  Comparable ends so far: f\* 0.65 (overlaps at both widths at both ends:
  2.4 to 3.9 against 2.25 to 4.1) and the upper end at f\* 0.57 (3.8 against
  4.0) and 0.44 (4.0 at both).

### Nov 24 findings (L0018, started by the service for job 164688)

No instruction. Session summary: `sessions/2026-11-24-L0018.json`.
Evidence: `evidence/E0076-interim.json` (loop added).

- **Baseline (E0076) f\* 0.57 at width 200 (job 164688, A0175) ended
  under its own rules.** Down to a floor at Gamma 2.35: the step at 2.3
  reached its 2 CPU-hour cap after 23 of 25 cycles (a cost stop, not an
  overlap). Up to 3.8; at 3.85 it stalled in cycle 11. Width 100 at the
  same f\*: 2.2 to 4.0. 43 steps completed, 53.0 CPU-hours, median 1.02
  CPU-hours per 25-cycle step. No energy gains, no audit failures, no slow
  stretches. Nothing to relaunch.
- **Corrections to the Nov 23 section (from the checker's review):** the
  E0075 caps were not "kept by Chris on Nov 22". The Nov 21 question about
  them went unanswered, so its default applied (let the loops run and
  stop). The width-200/width-100 cost ratio is about five to seven times,
  not measured like-for-like, and is not shown to agree with E0070's 4.7
  to 5.6.

### Nov 23 findings (L0018, started by the service for job 164687)

No instruction. Session summary: `sessions/2026-11-23-L0018.json`.
Evidence: `evidence/E0076-interim.json`.

- **Six of the 30 width-200 loops have ended** (all FAILED in Slurm terms;
  each stopped under its own rules, none needs relaunching):
  - Baseline (E0076) f\* 0.84, 0.33, 0.30, 0.27: sphere overlap in the
    first step at Gamma 3.0 (0 or 1 of 50 cycles). At width 100 (E0073)
    only f\* 0.27 failed there.
  - Baseline f\* 0.65 (job 164687, A0171): down to a floor at Gamma 2.4
    (overlap at 2.35), up to 3.9, overlap at 3.95. Width 100 at the same
    f\*: floor 2.25, ceiling 4.1. 46.1 CPU-hours; median 0.91 CPU-hours
    per 25-cycle step, about 5.5 times width 100 (E0070 measured 4.7 to 5.6).
    No energy gains, no audit failures.
  - Nudge (E0075) f\* 0.27 (job 164684): hit its 4 CPU-hour first-step
    cap after 49 of 50 cycles at Gamma 3.0. No data past the first step.
- One seed. A larger box has four times the particles, so more chances per
  cycle for the unmodified engine's overlap; a narrower working range at
  width 200 is what that predicts, not yet a measured size effect.

### Nov 21 findings (L0018)

Instruction of Nov 21 (two items on L0018). Session summary:
`sessions/2026-11-21-L0018.json`.

- **Width-200 passes launched on Hatteras (E0074, E0075, E0076):** 30 jobs
  total, ten frequencies each. E0074 (no friction, jobs 164665-164674,
  5-day wall time), E0075 (nudge, 164675-164684, 7 days), E0076 (baseline
  with friction, 164685-164694, 7 days). No longer blocked by the Mac's
  disk floor.
- **Storage rule applied (D0057):** checkpoints at Gamma multiples of 0.5
  (changed from 1.0 in D0054), no height grids, spectrum kept. E0074 about
  640 MB per loop on Hatteras (36 MB fetched); E0075/E0076 about 690 MB
  (41 MB fetched). Hatteras checkpoints excluded from fetch.
- **caseb\_start.py committed** to `tools/` with relative paths for
  Hatteras (the baseline loops need the half-push start).

### Nov 20 findings (L0009)

Instruction of Nov 20 (four items on L0009). Session summary:
`sessions/2026-11-20-L0009.json`.

- **Clusterlifter v4** (`method/held-contact` 3983f59): hold energy booked
  in EN_HOLD only, not in plate dissipation. The referee's energy audit now
  shows hold energy as a residual per cycle. EN_HOLD_GAINS tracks per-cycle
  sum of positive hold-step net values.
- **Friction code** (D0053): written for plate, wall and sphere-sphere
  contacts (mu times each step's normal impulse, up to rolling limit, spin
  updated). Defaults to off: the velocity change from friction exposes
  pre-existing position-space overlaps in dense layers, triggering the
  engine's fail-fast overlap check.
- **Bulk check (E0084):** clusterlifter passes at Gamma 3.5 at both
  depth-5 conditions (worst 1.29 standard deviations) and at depth-10
  with f\* 0.5 (worst 0.80). Fails at depth-10 with f\* 0.3: horizontal
  energy 36% higher, every quantity off by many standard deviations.
- **Deep Gamma 5 uncapped runs (E0083):** launched at wrong conditions;
  collected and abandoned on Nov 21.

### Nov 18 findings

Instruction of Nov 18 (five items). One seed everywhere; nothing below is a
physical result. Session summary: `sessions/2026-11-18.json`.

- **CPU limits advisory** (item 1, D0046): the half-hour step cap is the
  floor rule going down only; going up a step gets a 2 CPU-hour guard
  (8 at L 200). Big costs are listed in the summary, not cut.
- **Nudge pass (E0065, falsified on (ii)):** every loop that started hit a
  wall going up at Gamma 4.35 to 4.45 (cost per cycle up 3 to 10 times
  between 4.3 and 4.45, at every f\*), clean audit, no slow stretch; f\* 0.27
  never finished its first step. Floors 2.0 (f\* 0.84) to 2.35 (0.33, 0.30).
  Continuation above the wall (E0072) is queued after the baselines (D0047):
  its cost is unknown, at least 0.5 to 1 CPU-hour a step.
- **No-friction pass (E0060) complete:** 2130 steps clean, 150 CPU-hours. At
  f\* 0.33 to 0.27 the way down is still patterned at the bottom of the loop
  (1.10 D at Gamma 1.8, f\* 0.27): the gap extends below 1.7 there.
- **Slow loops (E0064 done, E0069 running):** at 100 cycles a step the gap is
  0.20 D at most (2.25) and spans 2.2 to 2.3, against 0.24 D over 2.0 to 2.4
  at 25; edge steps still drift (up to 0.11 D). 400 cycles a step running,
  about 43 CPU-hours, 1.8 days; the next rate (1600) about 172, 7 days.
  Table: `evidence/E0069-results.json` (tools/rates_table.py).
- **Bigger box (E0070, E0071):** L 200 costs 4.7 to 5.6 times the paper's box
  per cycle (same events per sphere, 1.2 to 1.4 times the CPU per sphere);
  twice as deep costs 12 to 18 times (4 to 6 times the events per sphere),
  not the 3.8 scaled from 2D. Onset loop at L 200 running.
- **Baselines (E0073, supersedes E0068):** started by hand, running.
- **Width-200 passes (E0074 to E0076):** queued after the nudge
  continuations. No friction about 43 to 129 CPU-hours a loop (1.8 to 5.4
  days on one core), 765 for ten; nudge and baseline unknown above Gamma
  4.45. About 1 GB each: the 15 GB disk budget holds only a few; the queue
  holds at 14 GB.
- **Held contacts (item 5, option four; E0081 inconclusive, E0082
  falsified):** 2D grid and the settled-layer stall runs, 17 runs each
  variant, seed as the stall runs. Nothing stalled with motion on the
  sphere; 13 of 17 completed, including all Gamma 3.5 and 6 runs and all
  seven stall replays (to 20 cycles past the unmodified engine's stall);
  four deep Gamma 5 runs reached their 1 CPU-hour cap at 12 to 88 cycles
  with no slow stretch (the unmodified engine: 2 to 4 cycles there). Fixed
  angle: 14 of 17, one run with slow stretches. Audit clean in every cycle;
  hold energy a net loss in every run (up to 1e-4 of the plate's work). Most
  holds last one step and are captured again, which makes deep Gamma 5
  layers cost 30 to 300 CPU-seconds a cycle. Not checked yet: bulk physics,
  3D, Figure 1.
- **Queue:** `runs/q-1118.spec` via `tools/qx7.sh` (hard disk floor 25 GB,
  data cap 14 GB, live limit in `runs/q-1118.maxlive`). Tools on
  `tools/phase-diagram` (80782cd).

### Nov 17 findings

Instruction of Nov 17 (six items). One seed everywhere; nothing below is a
physical result. Session summary: `sessions/2026-11-17.json`.

- **CPU-hours are no longer a reason to trim** (Chris, Nov 17: 2000 a week,
  100 per run). Limits that hold: ten cores, disk, memory.
- **No-friction fast pass (E0060):** 8 of 10 loops complete; f\* 0.30 and
  0.27 on the way down. No slow stretch or audit failure in 1980 steps. At
  the first onset the way down stays above the way up over a range that
  widens as f\* falls (none from 0.50 up; 2.15 to 2.3 at 0.44; 1.9 to 2.1
  at 0.38). Every figure redrawn with the half-box and whole-box rings
  (D0043); structure the size of the box dominates at many Gamma above 4.
  At f\* 0.84, Gamma 4.5 (way up only) and f\* 0.50, Gamma 4.0 it is part of
  the layer bouncing on alternate cycles, with a front.
- **Slow loop (E0064, running):** f\* 0.44, 1.9 to 2.6 and back, 100 cycles
  a step. 10 of 29 steps at the summary; way up above the fast one from
  2.15. Rebuild with `tools/e0064_evidence.py`.
- **Nudge pass (E0065, running):** Chris's friction loop (3.0 down to the
  half-hour floor, up to 7.0, back). Queue `runs/q-1117.spec` via
  `tools/qx6.sh`, 95 CPU-hours per loop. Six running at the summary.
- **Baseline pass (E0068, queued):** behind the nudge loops
  (`runs/q-1117b.spec`, started by a waiter on `q-1117.log`), half-push
  start (`tools/baseline_loop.sh`). Priced at most 301 CPU-hours.
- **Wider versus deeper:** `evidence/wider-vs-deeper.md`. Wider is the
  cheaper step and opens low f\*; deeper in the same box closes them.
- **Settled-layer stalls (E0066):** same picture as first-landing stalls;
  balancing neighbour within 0.01 D at 2 of 7.
- **One stall pictured (E0067):** `evidence/E0067-figures/`. 7.8 million
  collisions in 7.5e-5 of a period; the contact lasts 0.016 of a period,
  shorter than some ordinary contacts; the extreme is the collision rate.
- **Tools:** branch `tools/phase-diagram` (bf6176d and after).

### Nov 16 findings

Instruction of Nov 16 (seven items). One seed everywhere; nothing below is
a physical result.

- **Fast pass, no friction (E0060, running).** Ten loops in the paper's 3D
  layer (N 60000, L 100), f\* 0.27 to 0.84 (D0039), Gamma 1.7 to 7.0 and
  back, steps of 0.05, 25 cycles per step.
  - Eight run at a time; f\* 0.30 and 0.27 are queued
    (`runs/fastpass-1116b.spec`, `tools/qx5.sh`). Each loop stops itself at
    38 CPU-hours and keeps checkpoints at Gamma multiples of 0.5.
  - Progress, figures and per-step amplitudes: rebuild with
    `tools/fastpass_evidence.py` (writes `evidence/E0060-results.json` and
    `evidence/fastpass-figures/`). The session summary has the count at
    the time it was written.
  - No slow stretch, audit failure or incomplete step so far.
  - Cost: about 154 CPU-hours for the ten, not the 80 registered
    (`evidence/phase-diagram-plan-costs-v3.json`; the first hour suggested
    190).
  - On the way up (680 of 2130 steps): f\* 0.33 to 0.44 have a strong
    pattern from the first onset (A 0.6 to 1.4 D). f\* 0.50 to 0.84 have a
    weak first pattern (A at most 0.09 to 0.15 D) that fades by Gamma 3.0
    to 4.0, then a sharp second rise to 0.65 to 1.1 D starting at Gamma
    4.1 (f\* 0.50) to 5.3 (f\* 0.84). Two loops have turned at 7.0. The
    fields have not been looked at; the patterns are not named.
- **No transition point** is computed. Deliverable: amplitude against
  Gamma, both branches, per frequency and model (`tools/loop_figure.py`,
  SVG).
- **Pilots collected.**
  - E0058 (no friction, f\* 0.44, Gamma 1.7 to 2.7 and back): supported.
    Flat level 0.025 D; branches apart between Gamma 2.05 and 2.4 at the
    fast rate (0.10 D up against 0.34 D down at 2.2). 3.1 CPU-hours.
  - E0059 (nudge descent from 3.0 at f\* 0.44): supported. Floor 2.25 at
    half a CPU-hour per step; cost 15 s per cycle at 3.0, 55 at 2.25;
    pattern gone from 2.4 down.
- **Nudge and baseline loops: none run.** Nudge loops priced at 16 to 49
  CPU-hours each, about 300 for ten; f\* 0.33, 0.30, 0.27 are at or over
  the per-run limit. Two were queued and withdrawn before starting
  (E0061 abandoned, D0041) when the no-friction pass looked like taking
  the week to 89% of the CPU budget; on the later price it is about 80%.
- **Freezing with friction off (E0062, falsified on one prediction).**
  Region-freezing build pinned as `method/persistent-contact-mu0`
  (8372586), 2D grid, seed 1, 120 cycles, four thresholds.
  - v_sleep 1e-4: one rest in 12 runs; 11 runs identical to the baseline.
  - 1e-3: 134 rests. 1e-2: 124,741. 3e-2 (v_wakeup also 3e-2): 180,250.
  - At most 5 (1e-2) and 17 (3e-2) of 1500 spheres resting at a recorded
    frame; largest region 3 and 6; only while the plate pushes up. 97%
    and 94% of rests end at the next hit.
  - No audit failure. Bulk passes except one run at 3e-2.
  - Runs fail as the threshold rises: 1 of 12 at 1e-2, 5 of 12 at 3e-2.
- **Stalls against the multi-contact criterion (E0063, falsified on one
  prediction).** Seven E0043 stalls replayed and read
  (`tools/stall_neighbours.py`).
  - Six are a sphere on the plate with one pressed on it. The lower one
    touches the plate and the presser only; those never balance the push.
  - A balancing neighbour is within 1e-3 D at 1 of 6, 1e-2 D at 4, 1e-1 D
    at 6; due in 0.003 to 0.18 time units at 4, not approaching at 2.
  - The spheres are not slow (0.03 to 1.3); only the contact closing
    speeds are (1e-11 to 1e-10). A contact that has just bounced has no
    scheduled collision.
  - The seventh is one slow sphere held by two above it: three touching,
    balanced contacts.
- **Plan** revised (section 0b): fast pass, prices, deeper layers next
  with their cost.
- **Budget:** see the session summary. Past 50% once the loops' CPU is
  counted; about 80% when they finish.
- **Tools:** `ramp.py` (total CPU cap, checkpoint pruning), `qx5.sh`,
  `loop_figure.py`, `fastpass_evidence.py`, `freeze_recorder.py`,
  `e0062_evidence.py`, `stall_neighbours.py`, `e0063_evidence.py`,
  `plan_costs_v3.py`, `session_1116.py`. Branch `tools/phase-diagram`
  (c738269 and after).

### Nov 15 findings

No instruction; fallback, default applied (D0037). The sweep is not started.

- **Lid closed at 23:26 (B0005).** The session and both pilots ran only in
  maintenance wakes after that. Records were written at the first wake.
- **Checker's points on the amplitude (E0057, falsified narrowly;
  `evidence/E0057-results.json`; plan section 0a):**
  - The noise-corrected amplitude A is no steadier than a snapshot: up and
    down branches differ by 7.2% of its range on the 100-cycle loop
    (snapshots 7.0%, the dropped plain amplitude 3.6%).
  - With a wider band, a narrower band, and the floor at 0.05 D or 0.2 D,
    45 of 48 frictionless f* 0.3 transition points move by one step or
    less, 3 by two steps (one loop). None appears or disappears.
  - A single loop at 25 cycles per step cannot show a width under about
    0.15 in Gamma. At 100 cycles per step this is not measured.
  - A baseline started from the nudge's state is not used for engine
    comparisons (plan, section 0a).
- **3D pilots, running** (`runs/active.jsonl`; evidence files are interim):
  - E0058: frictionless loop, N 60000, f* 0.44, Gamma 1.7 to 2.7 and back.
    2 of 41 steps. Flat-layer A is 0.025 D at Gamma 1.7 and 1.75 (the
    floor is 0.1 D). Cost there 18 to 21 CPU-seconds per cycle.
  - E0059: nudge down-ramp from its 1000-cycle Gamma 3.0 state, cap 0.5
    CPU-hours per step, ends at the first step that fails. 3 steps done
    (3.0, 2.95), 14.6 and 15.0 CPU-seconds per cycle.
  - Rebuild the evidence with `tools/e0058_59_evidence.py` when they end,
    then record the outcomes.
- **Tools:** `loop_analysis.py` takes the band's upper edge as a parameter;
  `e0057_variants.py`, `e0058_59_evidence.py`, `e0059_run.sh`. Branch
  `tools/phase-diagram` (36be34e and after). Queue spec `all-1115.spec`.

### Nov 14 findings

No instruction for the night; the fallback applies. The sweep was not
started (D0033). Everything below is from one seed per condition unless
said, and none of it is a physical result.

- **Plan revised** (`evidence/phase-diagram-plan.md`, section 0; D0034) for
  the checker's four points:
  - the nudge's 3D diagram is spelled out and a nudge scan above onset is
    added (stage I, 74 CPU-hours, upper estimate);
  - stage A (2D, depths 5 and 10) is repriced from measured ramps with the
    baseline included: 64 CPU-hours, not 22; the whole plan about 525;
  - the budget is 400 CPU-hours per seven days (`budgets.yaml`);
  - the transition point is redefined so it applies to an engine that
    turns with few flat holds.
- **Field recorder built** (`tools/field_recorder.py`, E0053). It saves the
  height field's spectrum at every referee frame. All 147 steps of the
  three Nov 13 frictionless ramps, rerun with it, end bit-identical.
- **Order parameter** (D0035): the band amplitude A with the white part of
  the spectrum removed.
  - The plain band amplitude I registered separates flat from patterned by
    a factor of 7.9, but is only about twice as smooth as a snapshot (0.509
    against the 0.5 I required: E0053 recorded falsified).
  - It also rises with Gamma from shot noise where there is no pattern, so
    it was replaced (E0055).
- **Transition rule as code** (`tools/loop_analysis.py`): flat level from
  the lowest five holds (median, robust scatter); patterned if above it by
  max(5 scatter, 0.1 D), three steps running.
- **Rule tested on a seed it was not set on** (E0056, seed 11): 4 of 5
  predictions held; recorded falsified.
  - Frictionless: transitions within 0.05 of seed 1 at depth 5 and depth
    10, f* 0.3; none at depth 5, f* 0.5.
  - Nudge, depth 10, f* 0.3: 2.43 on the way down at both seeds.
  - Missed: nudge, depth 5, f* 0.3. Predicted 2.15 to 2.40 from the Nov 13
    snapshot amplitude; the rule gives 2.53. The snapshot amplitude tracks
    the layer thinning between 2.5 and 2.3, with no spectral peak.
- **Temporal-period rule** (E0054): 16 of 16 on our own case-b and case-g
  runs, which it was not chosen on. Two conditions, both patterned.
- **Engines with friction on a down ramp** (E0055, E0056; 2D, 25 cycles
  per step):
  - Nudge floors: 2.05 to 2.30. Its pattern ends 0.13 to 0.43 above the
    floor (least at depth 10, f* 0.3), so its loops have 6 to 17 flat
    holds. Cost per cycle rises 8 to 110 times toward the floor.
  - Baseline floors: 2.2 to 2.35, and 2.85 at depth 10, f* 0.3, where it
    cannot start from rest at Gamma 3 and stops while still patterned.
  - A step that just completes going down may not complete going up;
    `ramp.py` now turns at the first step above half its CPU cap.
- **2D at f* 0.5**: no pattern between Gamma 1.8 and 3.0 at depth 5 with
  any engine; a weak, gradual one at depth 10.
- **Tools on a branch**: `tools/phase-diagram` (worktree
  `sequel-data/worktrees/tools-phase-diagram`), with tests.
- **Budget:** 5.1 CPU-hours tonight (E0053 0.11, E0054 0.52, E0055 2.78,
  E0056 1.71). See the session summary for the weekly count.
- **Disk:** 46 GB free at the start, program data 3.5 of 15 GB.

### Nov 13 findings

- **Phase-diagram plan written** (`evidence/phase-diagram-plan.md`). Its
  main points:
  - 3D at L 100, N 60000, six f* values, Gamma covered by ramps and by
    holds at the seven Figure 1 conditions; 2D on the referee's grid in
    wider boxes.
  - Hysteresis by stepwise ramps (`tools/ramp.py`), at the experimental
    rate (0.002 in Gamma per cycle) and slower, with four checks against
    a ramp that is too fast; the decisive one is two long holds at one
    Gamma from the two branches.
  - Cost about 410 CPU-hours for everything; 22 for the first stage (2D,
    depths 5 and 10).
- **No-friction baseline runs (E0046, E0049).**
  - 38 of 39 runs completed with no slow stretch: every 1020-cycle run
    (12 grid points, seed 1), the 3D Gamma 5 case at three seeds (300
    cycles, 90 CPU-seconds each), and the five grid points not run
    before.
  - One stalled: 2D Gamma 5, f* 0.3, depth 15, seed 3, in cycle 10 at
    phase 0.902, with 8.5e8 collisions slower than 1e-10 before its CPU
    cap. Not yet examined event by event.
  - The frictionless engine now has three seeds and a ten-block
    1020-cycle baseline at all 12 points of the 2D grid
    (`evidence/E0046-E0049-grid.json`).
- **Cost and feasibility pilot (E0050), Gamma 2 to 7, one seed, 30 to 60
  cycles.**
  - Frictionless: 29 of 29 runs complete, no slow stretch.
  - Nudge: 25 of 28. It stops at its CPU cap at 2D Gamma 2.0 and 2.5
    (f* 0.3, depth 10) and at 3D Gamma 2.2 (45 s per cycle at N 15000,
    against 7 at Gamma 3).
  - Baseline: 15 of 28. Nothing at Gamma 2.0 to 2.2.
  - 3D cost per particle per cycle at Gamma 3, f* 0.44: frictionless
    0.11 ms, nudge and baseline 0.32 ms. The same at L 50 and L 100.
- **Ramp pilot (E0052), 2D, f* 0.3, depth 5, L 200, one seed.**
  - `tools/ramp.py` drives the referee step by step; an unchanged-Gamma
    step is bit-identical to a continuous run; no audit failure.
  - Frictionless: three complete loops over Gamma 1.8 to 3.0. Amplitude
    rises from about Gamma 2.0. No loop at 25 or 100 cycles per step.
  - With friction, down from 3.0: the nudge reaches 2.15 and stops at
    2.1 (CPU cap); the baseline reaches 2.25 and overlaps at 2.2. The
    pattern has died away by about 2.25 to 2.3, so both stop in the flat
    state just below it. Their layer thickness agrees within 0.075 at all
    16 common steps.
  - Not a result: one seed, snapshot amplitudes.
- **Pattern identifier (E0051), `tools/pattern_id.py`.**
  - On the seven labelled Figure 1 reference runs: planform right 7 of 7,
    temporal period 6 of 7 (thresholds set beforehand).
  - On our own 1000-cycle case-b runs: 4 of 8 called stripes. Contrast
    and wavelength are the same in all eight; the stripes still have
    defects. Registered rule failed; planform needs Chris's eye or
    longer runs.
- **Budget:** 242 of 400 CPU-hours by the runs' own records
  (`evidence/budget-2026-11-13.json`), 61%. Past 50%, below 80%.
- **Disk:** 47 GB free at the start, 46 at the end; B0004 resolved.

### Nov 12 findings

Narrowed on Nov 13 (D0030): read the first item below with the RQ1 status
note. Friction is not required for the stall; the tangential-law mechanism
is a hypothesis.

- **The stall needs friction to form (E0041, E0043).**
  - With mu = 0 the unmodified engine completed 120 cycles at all seven
    stalled 2D conditions (seed 1) with no slow stretch and not one
    collision slower than 1e-10 (`evidence/E0041-results.json`).
  - With friction, at the first stall of each condition the picture is the
    same: a sphere on the plate, normal speed relative to the plate about
    1e-11, rolling without slip, with a second sphere pressed on it 22 to
    61 degrees from vertical. The Nov 11 "speed relative to plate" was
    wrong, as Chris suspected: the tool took velocities at the last frame
    time, not the event time. `tools/mu_switch.py` replaces it.
  - On the way in, the stalling sphere's collision speed falls from 1e-2
    to 1e-10 in 306 to 2097 collisions (four conditions traced), a factor
    of 0.95 to 0.995 per collision. The paper's normal restitution alone
    would take about 1.4e8.
  - Friction switched off five chunks (500 N events) before the stall: no
    stall in that cycle, 4 of 4. Friction switched off after the stall has
    formed: still stalled at 5 of 7 (one clears, one partly).
  - Reading: the paper's e(v) goes to 1 at low speed, which protects the
    normal direction from inelastic collapse; the tangential law has no
    such limit, so a pressed, oblique pair collapses through it. The
    collapsed contact then needs no friction to stay stalled.
  - Not yet done because free disk was under the floor (B0004): the last
    three traces, seeds 2 and 3, 1020 cycles, the 3D case (E0046), the
    friction scan (E0047), and which part of the tangential law does it
    (E0048). All queued in `runs/all-1112c.spec`.
- **Normal rest rule, frictionless pilots (E0042, E0045).** Built as the
  Nov 12 instruction asked (see Option 4).
  - Because the frictionless engine does not stall, these pilots cannot
    test survival. They test whether the rule acts and what it changes.
  - `normal_hit = wake`, v_sleep 1e-4: completes all seven conditions;
    0 to 686 sleeps per run, every one ended by a hit, none by release.
    No slow hits by construction.
  - Same rule at v_sleep 1e-3 and above: collapses. Six sweep runs done:
    one completed, one overlapped in cycle 6 after 1.04e8 sleep/wake
    pairs, four stopped at their CPU cap in cycle 0 to 2 with 3e8 to 5e8
    (`evidence/E0042-results.json`). The rule creates a stall where the
    unmodified engine has none: each wake-and-recapture is a collision
    with zero restitution.
  - `normal_hit = held` ran the failing condition for 12 cycles at v_sleep
    1e-3, 1e-2 and 3e-2 with ordinary event counts (trial, in the branch
    tests). Its pilot (E0045) is queued.
- **Accumulator fix merged and checked (D0021, D0025, E0044).** Reruns of
  three runs with the fix are bit-identical to the originals in every
  recorded sample, and every audit-failing cycle goes away: nudge 46 of
  46 (Gamma 5, f* 0.5, depth 15, seed 2), unmodified 2 of 2 (Gamma 3.5,
  f* 0.3, depth 10, seed 1; both were +1e-6 in cycles with about a
  million events per particle), and nudge 130 of 130 (Gamma 5, f* 0.3, depth 10, seed 3). Worst
  residual after the fix: 1.7e-11. So the audit failures of both engines were bookkeeping
  round-off, of either sign. This also bears on the note of Nov 6 in
  `notes/contact-options.md` that resting contact simulated as many
  collisions drifts energy: that drift has the same source.
- **Numba cache hazard.** A test that loads `main`'s engine under a
  second module name (`granular_main`) writes cache entries that break
  the next plain import of `granular` if it is the first to compile
  after a source change. It made a frozen test fail after the merge;
  clearing `granular/__pycache__/*.nb*` fixes it. The branch tests on
  `method/persistent-contact*` still load `main` that way.
- **Engine comparison, final (E0031, E0034).** 2D, L 100, Gamma 5, seeds 1
  to 3: unmodified 0 of 18 runs completed 1000 cycles, nudge 17 of 18.
  E0031 is recorded falsified on its second clause (positive residuals
  per 1000 cycles, at conditions where the unmodified engine ran almost
  no cycles); E0044 shows those residuals were round-off.
- **Nudge at case b (E0037, E0036).** Passes the bulk rule at all four
  seeds from the half-push start (largest deviation 2.69 block SDs,
  threshold 4.24 for 7 blocks) and from the C state (1.06, threshold
  3.62). Both engines ran 1000 cycles with no slow stretch.
- **Budget:** 238 CPU-hours spent by the runs' own records
  (`tools/budget.py`, D0026; `evidence/budget-2026-11-12.json`), 60% of
  400. Past the 50% mark, below 80%.
- **Disk (B0004):** free disk was 26 GB at the start and 21 GB from
  23:38 on, from swap used by other jobs on the Mac. Launches held.

### Nov 11 findings

- **Option four built (v1 to v3) and piloted.** See the RQ1 section and
  Option 4. Main result: the remaining stall is a rolling sphere on the
  plate with a sphere pressed on it (E0039, E0040, D0020).
- **Nudge positive-residual cycles (E0031, checker item):** all four
  replay bit for bit. The nudge's own lift is at most 3.1e-13 of
  throughput, and no collision gains energy. Cause found: round-off in
  the engine's run-long energy totals. In one collision-heavy window,
  the residual is 2.1e-6 as run and 1.4e-11 with the totals started
  from zero, on the same trajectory
  (`evidence/E0031-positive-residuals.json`). Fix on
  `fix/energy-accumulators` (901a971): terms summed per call from zero,
  trajectories unchanged. Merge proposed (D0021). Until it is merged,
  audit failures in chatter cycles may be bookkeeping, for either engine.
- **Engine comparison, interim (E0031-interim-3):** in 2D at Gamma 5,
  L 100, the unmodified engine completed 0 of 15 ended 1000-cycle runs
  and the nudge 16 of 17. Still running: E0031's last unmodified runs,
  E0034 and the 3D nudge runs.
- **Case-b main baseline (E0037) registered and queued**, from the
  half-push start, seeds 1 to 4, both engines, 1000 cycles, 8 CPU-hour
  cap, burn-in fixed at 300 cycles (D0018). E0036 (C state) is kept as
  a cross-check.
- **Pass rule:** kept for 100-cycle windows. Whole runs are compared
  only across several starts. The noise study's estimate (effective
  threshold 3.43 rather than 3.61) is a point estimate, not a bound.
- **Queue (D0018):** `tools/qx4.sh`, 10 live in total, holds below
  25.5 GB free (hard floor 25 GB, Nov 11 instruction). Main queue spec:
  `runs/all-1111.rest.spec`.

### Nov 10 findings

- **Noise study, final (E0030, inconclusive):** all 48 runs done. The Nov 9
  interim reading is withdrawn, as the checker asked.
  - Using every 100-cycle block (ANOVA), starts differ by more than blocks
    predict only in horizontal kinetic energy and temperature at f* 0.3:
    between-start variance about twice the prediction at L 100 and L 400,
    not at L 200. Nothing at f* 0.5 (no pattern there).
  - No trend with width. Wavelength counts wander but agree between starts
    (7 at L 200 and 14 at L 400 over each start's last 1000 cycles).
  - Pass rule: the extra variance widens a judged 100-cycle deviation by at
    most 5.1%, so 3.61 acts as no less than 3.43. Recommendation: keep it;
    compare whole runs only across several starts.
- **Case-b pilot, final (E0032, supported):** an upward push of 1/2 or 3/4
  of the plate's peak speed gets the unmodified engine through 30 cycles at
  4 of 4 seeds (1 of 4 with 1/4). From the C state both engines ran 120
  cycles cleanly. Evidence file written, with the converter check
  recomputed (mean height within 0.38%, not the 0.2% stated Nov 9).
- **Engine comparison, interim (E0031):** 42 of 57 runs launched.
  - Unmodified engine at Gamma 5 (2D, L 100): no run has completed 1000
    cycles at any depth or frequency.
  - Nudge: every 1000-cycle run completed except the known overlap.
  - Audit failures: unmodified nearly all gains (13 of 15 failing cycles),
    nudge nearly all losses (664 of 668), counted over all run folders.
  - Every slow stretch of the unmodified engine starts in phase 0.825 to
    0.997, or just after phase 0 (31 of 1028 episodes): while the plate
    pushes upward, before release. Table: `evidence/E0031-interim-2.json`.
- **Disk (B0003):** free disk fell from 43 GB to below the 40 GB floor by
  23:11, from swap by another job on the Mac (not the program: sequel-data
  is 2.6 GB). No launches since. Held: 15 E0031 runs, 5 E0034 runs, 2 E0036
  runs.
- **Queue (D0017):** `tools/qx3.sh` caps live jobs across all experiments
  (8) and holds launches while free disk is under 40.5 GB.

### Nov 9 findings

- **Case-g baseline (E0029):** the unmodified engine completed 1020 cycles
  at seed 4 (1 of 5 seeds), with 3 positive residuals and 1 momentum-only
  audit failure. Seeds 3 and 5 overlapped.
- **Nudge vs case-g baseline (E0033):** all 3 seeds pass, but close to the
  threshold in height and horizontal energy. The baseline drifts for about
  300 cycles, and over the same window (cycles 20 to 120) the engines
  agree. The referee's 20-cycle settling is too short at case g.
- **Case b from the C state (E0032):** `tools/caseb_start.py` converts the
  C restart (cycle 2700).
- **E0027 superseded by E0035 (inconclusive):** registration departures stated; some
  slow within-run trends at L 400.
- Terminology from the Nov 9 instruction: "positive residual" for a
  failing cycle whose energy residual is positive. The audit's
  energy_gains counter counts collisions that gain energy.

### The engine on `main`

- It is the hardened import described in `README.md`. It fails loudly on
  physical violations, matches an all-pairs reference, and restarts bit for
  bit.
- Since Nov 12 it includes the accumulator fix (merge 997eb49, D0021,
  D0025): energy terms are summed per call from zero. Trajectories are
  unchanged. Not pushed.
- It stalls or overlaps in lasting contact:
  - at 3D Figure 1 case b, at the first landing, at all 4 seeds tried with
    the default start;
  - at case g: overlap at cycle 567 at seed 2; seed 1 ran 586 cycles to its
    CPU cap with 5 audit-failing cycles, all energy gains.
- Running (E0029): seeds 3 to 5 at case g, toward a 1020-cycle baseline.

### Branches and tests

- Contact methods are on branches with worktrees under
  `sequel-data/worktrees/`; merging needs Chris.
- The frozen referee tests pass on every branch (74 each), run with the
  branch's engine imported (Nov 7). They pass on `main` (Nov 8).

### Nov 8 findings

- **Plate-stick's overlap is a stall plus rounding (E0026).** In five
  replayed failures, every pressed-contact step belonged to the failing
  pair, and the grazing step never fired.
- **Wide 2D boxes (E0027, existing L = 400 baselines):**
  - Layers decorrelate within 5 to 13 cycles, and block standard deviations
    don't grow with block length.
  - The referee's drift test flags about a fifth of quantities even in
    cycles 520 to 1020, at both widths. The frequent flags come from
    autocorrelated per-period means, not unsettled layers.
  - At Gamma 3.5, f* 0.3, depth 5, the five seeds' 1000-cycle means differ
    by about twice what within-run blocks predict. This is not explained by
    the final wavelength count. It makes the pass rule stricter than
    intended there (effectively about 3.1 rather than 3.61 standard
    deviations).
- **Nudge depth-ten continuations (E0025):** both seeds completed 1000
  cycles, with long slow stretches.

### Nov 7 findings

- **Wider 2D boxes (L = 400):**
  - They hold 13 to 15 pattern wavelengths.
  - Over the judged window, run-to-run spread matches block spread, but so
    it did at L = 100 in the same pilot.
  - The unmodified engine fails more first landings at L = 400.
  - The C code aborts at two L = 400 conditions, so those have no baseline
    at this width.
- **Case-b baseline:** no start (default, hot, hot-dilute, cold-dilute) gets
  the unmodified engine through case b. Every failure is at phase 0.87 to
  0.95 (E0019).
- **Audit census:** E0023 (the nudge's counts there are now superseded by
  E0025).

### Tools (not in git, under `sequel-data/runs/tools/`)

- Launching: `launch.sh`, `q.sh` (queue under the core limit),
  `soft_start.py`.
- Replaying failures: `overlap_repro.py`, `stuck_overlap_replay.py`,
  `replay_pair.py`.
- Instrumented plate-stick replays: `e0026_replay_watch*.py` and
  `e0026_counters.patch`.
- Analysis: `spread.py`, `e0027_blocks.py`, `e0027_flags.py`,
  `judge_set.py`, `audit_census.py`, `ev_runs.py`.
- Status: `st.sh`, `watch.py`.

### Referee findings to bring to Chris

These are findings, not edits; the referee is his.

- `long_contact.py` has no way to set the initial condition. Soft starts go
  through a cycle-0 checkpoint and `--resume` (D0011). An option would be
  cleaner.
- Checkpoints are skipped during slow episodes, so hours of work can be
  lost to a kill. In E0008 at depth ten, the last checkpoint was four hours
  before the overlap. A mid-cycle checkpoint can't fix this without
  breaking bit-for-bit replay, because `save_checkpoint` rebuilds and
  re-sorts the state.
- The 1998 C code does not give 1020-cycle baselines at several 2D
  conditions (E0009), and none at two L = 400 conditions (E0024).
- `bulk.py`'s drift test treats per-period means as independent. With
  correlation times of 5 to 13 cycles, it flags about 20% of quantities in
  settled layers instead of 5% (E0027).

## Next

- **Fast pass, grapenuts (L0029), from the Dec 31 09:36Z run:** timer Jan 2 about 10:00Z: reprice f\* 0.74 from its finished 1.8 step and f\* 0.84 from its 1.9 step; the jobs ending about Jan 4 09:07-09:14Z start the limit run (continue, survey, redraw) (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 30 10:07Z run:** as the 09:05Z run's plan below; judge lower-end hysteresis only once each loop's way back up from Gamma 1.7 reaches 3.0, never against the way up's first steps from rest (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 30 09:05Z run:** ten loops (sixth round) run to about Jan 4 09:07-09:14Z, whose end starts the next run (continue, survey, redraw). Daily mirror report from Dec 31 (timer about 09:26Z): reprice f\* 0.74 from its finished 1.8 step (about Jan 2) and f\* 0.84 from its first finished 1.9 cycles; judge f\* 0.30, 0.33 and 0.38 against the pattern cut-off when their 4.6 steps finish (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 28 09:49Z run:** daily timer Dec 29 about 09:50Z (check whether f\* 0.74's 1.8 cycles stay at twice the cost per kick); the jobs ending about Dec 30 08:50-08:58Z start the limit run: continue each loop, survey, redraw, tilt-or-swap check and pattern-ratio fit on f\* 0.84's 4.55 and 4.5 down steps, and follow f\* 0.84 into the flat layer below Gamma 2.3 (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 26 09:23Z run:** daily mirror report (timer Dec 27); reprice f\* 0.74 when its 1.85 step finishes (about Dec 28); at the Dec 30 limit continue, survey, redraw, and run the tilt-or-swap check and the pattern-ratio fit on f\* 0.84's 4.55 and 4.5 down steps (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 25 11:08Z run:** as the two earlier Dec 25 runs say; the fit of f\* 0.84's down-over-up pattern ratio against step number also marks where the down branch crossed the pattern cut-off (Gamma 4.6), and f\* 0.74's reprice from its 1.85 step quotes each range with the ratio it was computed at (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 25 09:55Z run:** as the 08:49Z run says, plus: fit f\* 0.84's down-over-up pattern ratio against step number once its 4.55 and 4.5 down steps finish, check that f\* 0.30 and 0.33 stay above the pattern cut-off when their 4.6 steps finish, and reprice f\* 0.74 from its 1.85 step including that step's ratio (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 25 08:49Z run:** ten loops (fifth round) run to about Dec 30 08:50-08:58Z; a daily timer (next Dec 26 about 09:12Z) reads the mirror: f\* 0.84's Gamma 4.55 step coming down, and f\* 0.74's 1.85 step (finishing about Dec 27, then reprice). At the Dec 30 limit continue, survey, redraw the pinned plots, and check f\* 0.84's down steps for a steady tilt or a side-swapping wave against the way up (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 24 09:14Z run:** the jobs ending at the Dec 25 limit (about 08:36-08:46Z) start the next run: continue each loop (f\* 0.74 down to 1.7 unless Chris decides otherwise), survey next to the data, redraw the pinned plots, compare f\* 0.84's band variance and contacts cycle by cycle at Gamma 4.7, 4.65 and 4.6 coming down against the way up, and reprice f\* 0.74 from its finished 1.9 step (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 22 09:10Z run:** daily mirror report on the timer (Dec 23 about 09:00Z): f\* 0.84's cost and contacts coming down at Gamma 4.6, f\* 0.74's cost against its flat-layer price, gaps between saves. At the Dec 25 limit continue each loop (f\* 0.74 as Chris decides), survey, redraw the pinned plots (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 21 09:10Z run:** daily mirror report on the timer (Dec 22 about 09:00Z): f\* 0.84's contacts coming down against the way up's, f\* 0.74's cost below Gamma 1.95, gaps between saves. At the Dec 25 limit continue each loop, survey, redraw the pinned plots (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 20 11:11Z run:** daily mirror report on the timer (Dec 21 about 09:00Z), checking that f\* 0.30, 0.33, 0.38 and 0.50 have saved; then as from the Dec 20 10:04Z run (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 20 10:04Z run:** daily mirror report on the timer (Dec 21 about 09:00Z); at f\* 0.84 below Gamma 4.65 compare the swapping and tilt parts of the box-long wave with the way up's, within each step and step to step (`lines/L0029/progress.md`).
- **Nudge fast pass (L0015), from the Dec 29 20:41Z run:** no timer; the next job ends (f\* 0.44 Jan 2 14:14Z, f\* 0.50 Jan 4 08:05Z,
  four loops about Jan 4 20:50Z, f\* 0.27 Jan 5 20:44Z) start the line, which continues each loop, reads the long cycles at Gamma 4.6
  and 4.65, labels finished loops and compares band variance up and down (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 28 20:47Z run:** no timer; the next job ends (f\* 0.27 Dec 29 20:29Z, f\* 0.44 Jan 2
  14:14Z, f\* 0.50 Jan 4 08:05Z, the four continued tonight about Jan 4 20:50Z) start the line, which continues each loop, reads the
  long cycles at Gamma 4.6 and 4.65, labels finished loops and compares band variance up and down (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 26 14:10Z run:** no timer; the next 7-day limits (Dec 28 07:53Z for f\* 0.50, Dec 28
  20:35-20:45Z for four, Dec 29 20:29Z for f\* 0.27, Jan 2 14:14Z for f\* 0.44) start the line, which continues each loop, reads the
  long cycles at Gamma 4.6 and 4.65, labels finished loops and compares band variance up and down (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 20 09:43Z run:** no timer; the loops' 7-day limits (Dec 21 07:35Z for f\* 0.50, Dec 21
  20:16-20:41Z for five, Dec 22 for f\* 0.27, Dec 26 for f\* 0.44) start the line, which continues each loop, labels finished ones and
  compares band variance up and down as for f\* 0.57 and 0.84 (`lines/L0015/progress.md`).

- **Fast pass, grapenuts (L0029), from the Dec 20 08:34Z run:** daily mirror report on the timer (Dec 21 about 09:00Z): f\* 0.84's
  regrowth below Gamma 4.7 against the way up, f\* 0.74's cost and audit miss below 2.1. At the Dec 25 limit continue each loop,
  survey next to the data, redraw the pinned plots (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 19 09:29Z run:** at the Dec 20 limit (the jobs' end starts the run) continue each
  loop, survey next to the data, and set pattern strength beside the cost, springs and collisions ratios coming down at f\* 0.84
  (Gamma 5.3 to 4.7) and f\* 0.74 (4.85 to 2.5) (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 18 09:28Z run:** timer Dec 19 09:15Z for the last daily report (is f\* 0.84
  coming down dearer than the way up at Gamma 4.7?); at the Dec 20 limit continue, survey, and set pattern strength beside the
  cost, springs and collisions ratios coming down (`lines/L0029/progress.md`).
- **Nudge fast pass (L0015), from the Dec 11 09:21Z run:** follow the restarted Gamma 4.6 cycles
  (f\* 0.30, 0.38, 0.44, 0.50; timer Dec 13 about 09:30Z); continue every loop from its own artifact
  at its 7-day limit (Dec 14 19:56 to 20:30Z, f\* 0.27 Dec 15 20:07Z); label each loop when complete,
  relabel the steps run without snapshots and redraw the pinned diagram (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 14 07:28Z run:** continue the seven E0291 loops at their
  7-day limits (Dec 14 19:56 to 20:30Z) and f\* 0.27 (Dec 15 20:07Z), each from its own artifact; follow
  the f\* 0.50 continuation (E0295, Gamma 4.65 up) and the restarted 4.6 cycles against the 300
  CPU-hour mark (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 15 20:20Z run:** f\* 0.27 continues at Gamma 4.55 up
  (job 176872, limit about Dec 22 20:22Z); continue the seven E0291 loops and f\* 0.50 (E0295) at their
  limits about Dec 21, each from its own artifact; label loops as they complete and redraw the
  pinned diagram (`lines/L0015/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 15 09:27Z run:** timer Dec 16 ~08:55Z checks the ten resumes; at the
  Dec 20 limit continue, survey, and report whether f\* 0.84 coming down stays above the pattern cut-off at Gamma 5.3
  to 5.05 (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 14 09:37Z run:** at the ten loops' 5-day limit (about
  Dec 15 08:10-08:25Z; a job ending starts the line) continue each from its artifact under E0294, then
  survey the outputs next to the data (band variance down vs up at f\* 0.74, Gamma 4.65 to 5.3), relabel
  0.27/0.30 at Gamma 4.5 and 0.33 at 4.55 (partial), redraw the pinned plots (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 11 08:45Z run:** follow the ten loops (E0294) daily
  (timer Dec 12 ~09:15Z): f\* 0.74 descends from Gamma 7.0 toward the costly stretch; at the 5-day
  limit about Dec 15 08:10Z run the pattern survey on the outputs, relabel, redraw the pinned plots,
  and continue each loop again (`lines/L0029/progress.md`).
- **Nudge fast pass (L0015), from the Dec 8 20:04Z run:** the f\* 0.27 loop (E0204) ended at its
  7-day limit mid-way through its sixth cycle at Gamma 4.55 (about 26 CPU-hours lost) and now runs
  under E0291 with snapshots and saves inside a cycle; confirm its resume at the Dec 9 timer, keep
  following the rerun Gamma 4.6 cycles, continue the loops at their limits (Dec 14 19:56 to 20:30Z,
  f\* 0.27 Dec 15 20:07Z), relabel the steps run without snapshots and redraw the pinned diagram
  (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 8 08:51Z run:** at the f\* 0.27 loop's 7-day limit
  (about Dec 8 19:51Z; its end starts the line) continue it under E0291 with snapshots on and
  checkpoints inside a cycle, then relabel the steps run without snapshots and redraw the pinned
  diagram; keep following the rerun Gamma 4.6 cycles (`lines/L0015/progress.md`).
- **Nudge fast pass (L0015), from the Dec 8 05:07Z run:** continue the f\* 0.27 loop (E0204) at
  its 7-day limit about Dec 8 19:50Z with snapshots on, under E0291; continue the other nine at
  their limits about Dec 14 20:00Z; relabel the steps run without snapshots and redraw the pinned
  diagram (`lines/L0015/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 10 08:02Z run:** follow the ten continued loops (E0294;
  timer Dec 11 ~08:30Z): check each resumed and saves inside a cycle, keep the cost trend, look at the
  box-wide undulation's height maps, relabel and redraw at each collection; continue again at the next
  5-day limit about Dec 15 08:10Z (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 9 05:48Z run:** at the loops' 5-day limit (about
  Dec 10 08:00Z; their ends start the line) continue each from its artifact with checkpoints inside a
  cycle every 20 CPU minutes (D0294); keep checking the cost trend at f\* 0.84 and 0.74 past Gamma 4.7
  (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 6 14:43Z run:** follow the ten loops (E0274); build
  and test checkpoints inside a cycle before their 5-day limit about Dec 10, then continue them from
  their artifacts (D0292); reprice the climb past Gamma 4.5 (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 6 08:09Z run:** collect the last paper point (E0272,
  about 9 hours more) and write E0272's outcome; follow the ten loops (E0274), reprice the climb
  once past Gamma 4.5, build sub-cycle checkpoints before any loop reaches Gamma 2.3 going down
  (D0289) (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 6 05:13Z run:** follow the ten loops (E0274) and
  continue each from its artifact at the 5-day limit; collect the last paper-point run (E0272,
  Gamma 5.0, about 12 hours more) and write E0272's outcome (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 5 12:41Z run:** follow the ten loops (E0274);
  collect the last paper-point run (E0272, Gamma 5.0) and write E0272's outcome; collect the two
  Gamma 1.7 pilot runs (E0273) and rerun the price (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 5 08:55Z run:** follow the ten loops (E0274);
  collect the three remaining paper-point runs (E0272) and the two Gamma 1.7 pilot runs (E0273)
  (`lines/L0029/progress.md`).
- **Fast pass, grapenuts (L0029), from the Dec 5 07:49Z run:** follow the ten loops (E0274;
  continue each from its artifact when it hits the 5-day Slurm limit), label their holds and
  redraw the pinned hysteresis plots as loops end; collect the four remaining paper-point runs
  (E0272) and add them to the pictures (`lines/L0029/progress.md`).
- **Inelastic collapse (L0028), from the Dec 7 20:55Z run:** collect E0275 (job 168263) when the
  paper's-law 3D run finishes 200 cycles or the job ends (about 12:17Z Dec 10); compare the 3D bulk
  under both laws over 200 cycles; then the three-ball cut-out, the impulse balance, and a capture
  rule for collapsing piles (`lines/L0028/progress.md`).
- **Inelastic collapse (L0028), from the Dec 6 20:37Z run:** collect E0275 (job 168263) when the
  paper's-law 3D run finishes or the job ends (about 12:17Z Dec 10): does its cycle-160 stretch end
  before lift-off, and the 3D bulk under both laws over 200 cycles; then the three-ball cut-out, the
  impulse balance, and a capture rule for collapsing piles (`lines/L0028/progress.md`).
- **Inelastic collapse (L0028), from the Dec 5 12:08Z run:** read the continuation of the two 3D
  runs (E0275, job 168263) when the timer starts the line: does the stretch still advance in time;
  then the three-ball cut-out in the exact calculation, the impulse balance, and a capture rule for
  collapsing piles (`lines/L0028/progress.md`).
- **Inelastic collapse (L0028), from the Dec 4 11:09Z run:** collect the Hatteras job of E0268
  (linear-law test cases) and finish Chris's item 2; then the tilted pair with its second support
  in the exact calculation and a capture rule for collapsing piles (`lines/L0028/progress.md`).
- **Inelastic collapse (L0028), from the Dec 4 03:33Z run:** exact calculation for the real oblique
  pair (with friction and spin); then the error of capturing the bottom ball and the ball on it,
  as a capture rule for the contact-method lines (`lines/L0028/progress.md`).
- **Box, not piston (L0027), from the Dec 3 22:12Z run:** nothing planned; waiting for Chris on
  closing the line and on blocker B0018 (repairing a committed invalid record).
- **Box, not piston (L0027), from the Dec 3 20:00Z run:** nothing planned; the line's
  question is answered (the box does not resolve the stalls). Waiting for Chris on closing it.
- **Periodic sides (L0026), from the Dec 4 00:45Z run:** collect the twelve test-layer runs
  with the overlap-stop fix (E0255, local jobs, wake timer), finish the pinned table, trace any
  run still ending on an overlap (`lines/L0026/progress.md`).
- **Periodic sides (L0026), from the Dec 4 05:12Z run:** no jobs in flight. Waiting on Chris about
  the carried overlap; by default it stays and the next run traces which pair builds the 2.5e-12
  carry in walls f* 0.4 seed 1, method on (`lines/L0026/progress.md`).
- **Periodic sides (L0026), from the Dec 4 06:44Z run:** no jobs in flight. Waiting on Chris
  about the carried overlap and about repairing B0019's first record (B0020); by default the
  next run traces the 2.5e-12 carry on hatteras (`lines/L0026/progress.md`).

- **Collision sticker (L0025), from the Dec 3 16:55Z run:** give a chattering
  contact between two free balls a rule (question to Chris in the summary;
  default: repair the propped-ball probe), then remove the two inherited
  speed tests; both box widths, 20 and 20.5, as test layers
  (`lines/L0025/progress.md`).

- **Collision sticker (L0025), from the Dec 4 03:40Z run:** give a connected
  group of chattering balls a lasting state (default: freeze the whole group
  with the plate; one question to Chris in the summary), and replace the
  inherited rule for a free ball against a frozen ball it cannot rest on
  (`lines/L0025/progress.md`).

- **Collision sticker (L0025), from the Dec 6 00:36Z run:** trace the stall the
  repaired search leaves on the f* 0.4 layer at width 20, then rerun the group-freeze
  comparison on the repaired code (`lines/L0025/progress.md`). No jobs in flight.

- **Collision sticker (L0025), from the Dec 5 21:46Z run:** trace the two layers
  where the run stops in the cycle of its first group freeze, then give a chattering
  group that is not on the plate a lasting state of its own (one question to Chris
  in the summary; default: build it), comparing over at least ten seeds
  (`lines/L0025/progress.md`). No jobs in flight.

- L0024 (calm state): closed Dec 2 at Chris's instruction. The states are now the Wave-4 state and the Wave-3 state (see Current state).

- **Grapenuts (L0020), from the Dec 2 06:30Z run:** when two more engine
  seeds at 60,000 spheres end (E0216), recompute the engine's spread from
  five seeds and judge both grapenuts settings again; when stiffness 1e8 with
  10 kicks ends at 60,000 spheres (E0217), name the cheapest passing setting;
  collect Gamma 5 at 1e10 with 20 kicks (E0213) and the deep 320-kick runs
  (E0201); then the final tables and cost statement
  (`lines/L0020/progress.md`).
- **Grapenuts (L0020), from the Dec 2 01:21Z run:** when the engine seeds at
  60,000 spheres end (E0212), measure the engine's seed-to-seed spread and
  place grapenuts' plate-contact excess against it (Asked 2 of Dec 1); judge
  grapenuts at stiffness 1e10 with 20 kicks there (E0213); collect the last
  four deep 320-kick runs (E0201) and the Gamma 5 run (E0178); then the
  final tables and cost statement (`lines/L0020/progress.md`).
- **Rolling contacts (L0023, Dec 1 run):** put the rolling and frozen
  states into the event engine on `method/roll`, then run the three 2D
  test layers locally with a CPU cap (Asked 2 to 4). No Hatteras runs
  until Chris has seen the small cases.
- **Moon check (L0021, Dec 2 19:19Z run):** check Dec 3 12:00Z that the
  periodic jump-test seeds (E0219) have reached Gamma 3.0; collect and
  judge them with `tools/l0021_e0188_shapes.py` when they end (about Dec 4).
- **Moon check (L0021, Dec 2 05:08Z run):** judge the holds at Gamma 1.8
  and 1.85 (E0215, timer about 08:56Z Dec 2); collect the squares jump test
  (E0188, timer 18:26Z Dec 2), label its last 500 cycles and draw pictures.
- **Moon check (L0021, Dec 1 05:16Z run):** collect the two-start holds
  (E0197, wake timer 09:45Z) and judge them; continue the jump test (E0188)
  from its checkpoints at the 2-day limit (timer 07:09Z).
- **Moon check (L0021, Nov 30 21:57Z run):** collect the settled onset
  loop (E0191; wake timer Dec 1 06:10Z) and judge it like the 60-cycle one;
  jump test (E0188) still settling its flat start, timer Dec 1 07:09Z.
- **Moon check (L0021, Nov 30 20:06Z run):** onset loop at 60 cycles a
  step running (E0190); wake timer 22:30Z to collect it and start the
  settle-then-step loop. Jump test (E0188) still running.
- **Moon check (L0021, Nov 30 19:00Z run):** squares jump test running
  (E0188, three Hatteras jobs, about two days). Next: periodic sides and a
  long narrow box on a branch, then Moon's onset loop as they ran it and
  settled.
- **Fast pass, friction off (L0014, Nov 30 05:43Z run):** nothing
  running; both pinned figures drawn. Waiting for Chris: close the line, or
  keep it for redrawing with a better pattern measure.
- **Nudge fast pass (L0015, Dec 2 07:15Z run):** nine loops (E0185) and
  the f\* 0.27 continuation (E0204) running on Hatteras. Next: follow them
  (timer Dec 3 ~07:18Z), continue any at the 7-day limit (~Dec 7 17:50Z),
  then label their new steps and redraw the diagram.
- **Nudge fast pass (L0015, Nov 30 17:39Z run):** all ten loops running
  on Hatteras without a cap (E0185). Next: follow them, continue any that
  reach the 7-day limit, draw the pattern-type diagram once L0013's survey
  has labelled the nudge steps.
- **Fast pass, friction off (L0014, Dec 1 00:08Z run):** closed on
  Chris's instruction; nothing running. Whether friction's fading pattern
  becomes a flat layer needs a friction run past Gamma 4.4 (contact-method
  lines).
- **Fast pass, friction off (L0014, Nov 30 17:42Z run):** nothing
  running; phase diagram redrawn with period and kink labels, images
  pinned. Waiting for Chris: are the figures what was wanted, and close the
  line? Remaining physics needs new runs in other lines (a slow loop through
  the flat window, L0017; friction above Gamma 4.4).
- **Nudge fast pass (L0015, Nov 26 09:01Z run):** nothing running. Waiting
  for Chris: a bigger step cap from Gamma 4.6 to 5.0, or a short cost probe
  from the saved 4.6 state (new experiment); what "per run" means; whether
  amplitude without pattern type is enough on the phase diagram.
- **Nudge (L0001):** waiting for Chris: close now, or after a frozen-test
  run on 16f3334 (needs the nudge branch on this machine, B0008).
- **Grapenuts (L0020):** collect the rest of E0099 (deep 2D, 3D) and
  E0101 (stiffness); write their outcomes. Then a k = 1e8 pass over the
  grid with more seeds where the judge is close, and the phase-diagram fast
  pass with grapenuts (`lines/L0020/progress.md`).
- **Option four from the paper (L0009):** the stack method is stopped
  (Chris, Dec 1); nothing more in this line, which Chris will pause. The
  rolling-contact method goes on in L0023 once Chris makes it active:
  small cases first (`lines/L0023/instruction.md`), on `method/roll`.
  Clusterlifter (`method/held-contact`) is stopped as built: no fixes,
  no runs.

- **Grapenuts (L0020):** all of E0099 to E0102 collected. Next: bulk
  judge at the conditions where sequel's engine fails, against the 1998 C
  code (`referee/c_baseline.py`); k = 1e8 over the grid with three seeds;
  the phase-diagram fast pass with grapenuts (`lines/L0020/progress.md`).
  Waiting on Chris for the overlap and energy-tolerance questions.
- **Clusterlifter design review (L0009):** `lines/L0009/clusterlifter.md`
  describes the current code (v4/v5). E0086 collected: energy audit fails
  every cycle at Gamma 5 deep conditions (hold energy ~1e-4 of plate work,
  all negative, no injection). Frozen time recurred at Gamma 5 depth 15
  f\* 0.3. No code changes pending — waiting for Chris's design direction.
- **Overlap tolerance (L0009):** the post-hold-step prediction uses
  `htol = 1e-3` (v4) or `1e-6` (v5) when friction is on. No decision
  record. No friction-on run completed.
- **Complete the friction gap limiter**: extend to cluster members and wall
  friction z-components. Test at the full 2D grid with friction on.
- **With friction working**: rerun the E0084 bulk check at Gamma 3.5,
  f\* 0.3, depth 10 with friction on (the mu=0 test shows the hold method
  passes).
- **Width-200 friction-off loops resumed** (E0149, L0018, Nov 30): seven
  Hatteras jobs finishing the loops cancelled Nov 26; four done (f\* 0.57
  to 0.38), f\* 0.33 to 0.27 should end within about two days. Then the
  E0074 results over all ten loops.
- **Width-200 passes running** (E0074-E0076, L0018): 30 loops on Hatteras
  (jobs 164665-164694), submitted Nov 21. As of Nov 26, all ten E0076
  (baseline) and all ten E0075 (nudge) loops and two E0074 (friction off)
  loops have ended; eight E0074 loops still run (wall time ends about Nov
  27 06:15Z). Working ranges are tabled (`evidence/E0076-results.json`,
  `evidence/E0075-results.json`, `lines/L0018/pinned/working-ranges.md`).
  The registered judgement of all three (where the pattern appears, within
  0.1 in Gamma of width 100) still needs an onset measurement at both
  widths, then the outcomes.
- **Nudge loops above the wall** (E0089): eight continuations on Hatteras
  (jobs 164655-164662), f\* 0.33 to 0.84, 48 CPU-hour per step guard.
  The inelastic ball model (E0088) predicts cost peaks near Gamma 4.6
  and drops by 5.0.
- **Slow loops (L0017):** collect the four runs measuring the hysteresis
  window at f\* 0.27 (E0260, about Dec 5) and the last two steps of the
  f\* 0.33 loop (E0259); then more initial conditions at the window's edges
  and a second way of handling contacts. Proposed lines L0021 (Moon check)
  and L0022 (friction and hysteresis) wait for Chris.
- **Ride v2 (L0019)**: E0098 is collected (eight of twelve completed; four
  Gamma 5 runs at the CPU cap, time in the riding-pair root search). Next,
  if Chris agrees: count root-search steps from the A0129 checkpoint on
  Hatteras and make the search cheaper, then rerun the four; or the bulk
  check at the eight completed conditions first. No jobs running.
- **Disk:** free disk 14 GB, program data 10 GB of 15 GB.
- Option-four earlier branches (`method/persistent-contact*`) are superseded
  by `method/held-contact`; kept, not deleted.

Earlier items (before Nov 18) are in the git history of this file.
- **Grapenuts (L0020), from the Nov 30 03:11Z run:** collect the deep
  scaling runs (E0158), the last shallow runs (E0159), and the grid runs at
  stiffness 1e10 with 320 kicks (E0160) and at stiffness 1e9 and 1e8 with 80
  kicks (E0161). Decide the energy check (1e-8 looks out of reach, so
  probably Chris's fallback), judge bulk physics with `tools/tune_judge.py`,
  add seeds 2 and 3 where seed 1 passes, and back off toward the cheapest
  passing setting (`lines/L0020/progress.md`).
- **Grapenuts (L0020), from the Nov 30 04:34Z run:** collect seed 1 at the
  Gamma 5 deep conditions and 3D (E0160, E0161), the seed check at Gamma 3.5,
  f\* 0.3, depth 10 (E0173), seeds 2 and 3 at stiffness 1e8 with 80 kicks
  (E0161) and the back-off to 40 and 20 kicks (E0168); rejudge and rebuild
  `lines/L0020/pinned/tuning-tables.md`; then the 3D 60,000-sphere
  conditions Chris asked for after the survival case
  (`lines/L0020/progress.md`).
- **Grapenuts (L0020), from the Nov 30 15:01Z run:** collect seeds 2 and 3
  at stiffness 1e8 with 20 kicks (E0168), the back-off to 10 and 5 kicks and
  to stiffness 3e7 (E0174), the two-state count at Gamma 3.5, f\* 0.3, depth
  10 (E0175) and the 60,000-sphere 3D cost pilots (E0176, E0177); rejudge,
  rebuild `lines/L0020/pinned/tuning-tables.md`, then seeds 2 and 3 of the
  lowest passing setting and the full 60,000-sphere runs
  (`lines/L0020/progress.md`).
- **Grapenuts (L0020), from the Dec 1 11:45Z run:** collect the nine deep
  Gamma 5 runs at stiffness 1e10 with 20 kicks and the 26 at 320 kicks
  (E0201), the 60,000-sphere stiffness-1e10 run (E0199) and Gamma 5 run
  (E0178); judge, rebuild `lines/L0020/pinned/tuning-tables.md`, write the
  outcomes and the final physics and cost tables (`lines/L0020/progress.md`).
- **Grapenuts (L0020), from the Dec 3 07:39Z service run:** seeds 2 and 3 of
  stiffness 1e10 with 20 kicks at 60,000 spheres, Gamma 3 completed (E0229);
  collect the two Gamma 5 seeds (about 23:30Z Dec 3), write the outcome, then
  the final cost statement and the proposal to close, with the seed-spread
  rule's use at Gamma 6 put to Chris (`lines/L0020/progress.md`).
