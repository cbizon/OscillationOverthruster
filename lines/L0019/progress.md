# L0019: Option four, analytical motion

## Question

A different option 4 which doesn't do this lifting thing but directly uses
the analytical solution of the ball's motion. (Chris, Nov 19 debrief.)

Parent: L0009 (option four, clusterlifter / held contact).

## Design

The clusterlifter (L0009, `method/held-contact`) handles lasting contacts by
periodic impulses: every dt_hold = 5e-4 time units, a projected
Gauss-Seidel solver pushes held pairs apart just enough to keep their normal
gap non-negative. This works (no stalls on the 2D grid, clean audit) but
introduces a time step (dt_hold), an iterative solver, and many small
impulse events per contact per cycle.

The analytical-motion method replaces all of that with closed-form
trajectories. A sphere in lasting contact with the plate follows
z(t) = A sin(omega t) + r, vz(t) = A omega cos(omega t) exactly, with no
impulse stream. It releases at the closed-form phase where the plate's
acceleration drops to minus g: sin(omega t) = 1/Gamma, computed once at
capture. For sphere-on-sphere contacts, the riding sphere is locked to a
fixed displacement from its supporter, so the whole cluster moves as a rigid
body with the plate and every sphere's trajectory is sinusoidal plus an
offset.

This is a direct extension of the plate-stick method (option 2,
`method/plate-stick`) to sphere-on-sphere contacts. Plate-stick failed
because it had no sphere-on-sphere handling: a free sphere pressed on a stuck
one would chatter indefinitely. The analytical method adds sphere capture.

### States

Each sphere is FREE (0), RIDING_PLATE (1), RIDING_SPHERE (2), or
RECENTLY_RELEASED (3).

A riding sphere has:
- Supporter: PLATE or a sphere index
- Offset: the 3D displacement from the supporter's center to this sphere's
  center, fixed at capture time (rigid-body coupling)
- Release time: the scheduled EV_RELEASE event time

### Capture

**On the plate** (at EV_PLATE): same conditions as plate-stick. Relative
approach speed below v_capture and the plate can support (a_plate > minus g).
Perfectly inelastic in z: vz set to v_plate, z snapped to z_plate + r.
Horizontal velocity and spin preserved.

**On a riding sphere** (at EV_PP): a collision with a RIDING sphere at
closing speed below v_capture, where the free sphere is approaching. The
capture is rigid: the free sphere's velocity is set to match the supporter's
velocity plus any tangential component along the contact surface that the
rigid offset allows. For v1, the simplest version: all three velocity
components matched to the supporter's (fully inelastic). The 3D offset from
supporter center to rider center is recorded and fixed.

Energy removed at capture is booked in EN_CAPTURE (always a loss).

### Analytical motion

- RIDING_PLATE: z(t) = A sin(omega t) + r, vz = A omega cos(omega t).
  Horizontal position and velocity evolve ballistically. Spin preserved.
- RIDING_SPHERE: position = supporter_position(t) + offset. The supporter
  chain resolves to the plate, so every riding sphere has a sinusoidal
  vertical trajectory plus a constant offset. Horizontal position is also
  locked to the supporter (rigid body).

Cell crossings for riding spheres are computed from the sinusoidal trajectory
(sin_cross, as in plate-stick).

### Release

**From plate**: at the closed-form time where sin(omega t) = 1/Gamma on an
upward crossing (a_plate drops to minus g). Scheduled as EV_RELEASE.

**From sphere**: same phase. In a rigid cluster on the plate, every sphere's
vertical constraint comes through the chain to the plate, and the contact
force on each pair has a vertical component proportional to (g + a_plate).
All contacts release at the same instant.

**Cascade**: on release, every sphere in the cluster becomes FREE with its
current velocity (which is the cluster's velocity at that moment). The
recently-released state (SK=3) and a post-release exclusion window (from
the jerk, as in plate-stick) prevent immediate recapture.

### Pair prediction for riding spheres

Pairs involving a riding sphere use a conservative stepping integrator
(like plate-stick's stuck_pair_root) because the trajectory is sinusoidal,
not quadratic. The relative horizontal motion within a rigid cluster is zero,
so pairs within the cluster are skipped.

### Differences from clusterlifter

| Aspect | Clusterlifter | Analytical ride |
| --- | --- | --- |
| Contact mechanism | Impulse every dt_hold (5e-4) | Exact trajectory, no impulse stream |
| Solver | PGS per cluster per step | None; positions are closed-form |
| Release detection | Impulse goes to zero | Scheduled at closed-form time |
| Accuracy | Approximate (dt_hold discretisation) | Exact (analytical) |
| Event types | EV_HOLD (periodic) | EV_RELEASE (one per capture) |
| Cluster coupling | Normal-only constraint, tangential free | Rigid body (v1) |
| Energy accounting | EN_HOLD residual per step | EN_CAPTURE at capture only |

### Implementation plan

- v1: plate ride only (rewrite of plate-stick with clean energy accounting).
  Tests: frozen referee tests pass, capture/ride/release on a single sphere,
  energy audit.
- v2: add sphere-on-sphere ride (rigid-body clusters). The pressed-pair
  stall case. Tests: v1 tests plus cluster capture/release, the 2D grid.
- v3 (if needed): sliding instead of rigid coupling, for cases where
  tangential motion matters.

### Parameters

- v_capture: closing speed threshold for capture. Same role as v_hold in the
  clusterlifter and v_stick in plate-stick. Default: 0.01 (same as
  clusterlifter's v_hold).
- No dt_hold, no PGS iterations, no gap constant, no over-relaxation. Fewer
  knobs than the clusterlifter.

## Branch

`method/ride`, worktree at `sequel-data/worktrees/ride`. Adopted head
f1c7ff1 (v2.2). Commits on this machine:
- 4d6c4e0 v1 recovered; 3380eb3 v2 sphere capture; 06be1f7 root-search
  limit re-predicts; 7ae3349 capture booking fixed (the v2 that E0098 ran).
- 9426c8a diagnostic counters only (C_ROOTIT, C_ROOTIT_PRESS,
  C_ROOTLIM_PRESS, C_ROOTLIM_RR, C_ROOTLIM_SAMECL, C_ROOTCALL_RR; NCOUNT 26;
  checkpoints with fewer counters load). Motion identical to 7ae3349
  (E0152 local).
- 3b09560 v2.1: pressed-contact step (D0118, PRESS_MARGIN 1e-8).
- f1c7ff1 v2.2: ordinary pair search ignores approaches slower than
  STUCK_VN_MIN 1e-14 (D0120).
- Side branch `method/ride-merge-trial` e7067c5 (v2.3 trial, merging slowly
  touching clusters): did not help (E0155), not adopted.
Trial branches of Dec 2 (not adopted, nothing merged into method/ride):
- `method/ride-ontop` a54e79a (v2.4, on-top capture): capture onto a rider
  only if the contact normal's vertical component > P_CAPNZ
  (SEQUEL_CAPTURE_NZ, default 0.5; 0 = v2.2 bit for bit). NP_FLOAT 18.
  Checked out in `worktrees/ride` (left there; switch back to method/ride
  before using that worktree for v2.2).
- `method/ride-bounce` 9609e66 (v2.5 = v2.4 + cluster bounce), worktree
  `worktrees/ride-bounce`: a non-capture contact closing slower than
  v_capture with a rider (free beside a rider, or riders of two clusters)
  calls bounce_off_cluster: normal-only collision, cluster vertically
  immovable (plate takes the impulse, booked), horizontally cluster mass,
  paper's restitution (D0209). SEQUEL_CLUSTER_BOUNCE=0 = v2.4 bit for bit.
  Counter C_BOUNCE in slot 25 (in older engines that slot shows as "c25" in
  counters files). NP_FLOAT 19. Frozen tests pass (74).

## How to test locally

Freeze loops event by event: `tools/ride_loop_trace.py` (same args as
ride_freeze_trace, adds riding state/supporter/root before and after each
event, contact-normal vertical component, closing speed and per-event counter
changes; writes loop_trace.json). Its driver differs from long_contact's, so
it freezes at different cycles than lc runs; compare like with like.
THIS MACHINE GIVES THE CONTAINER 2 CPUs (cgroup cpu.max 200000/100000) even
though nproc says 40: never run more than 2-3 local processes; long local
runs crawl. Use Hatteras for anything over a few CPU-minutes.
No `ps`, `pgrep`, `free`, `uptime`, `caffeinate` here: use /proc.

Frozen tests from inside the worktree with main's env:
`cd worktrees/ride && uv run --project ~/Projects/experiments/sequel python -c
"import sys; sys.path.insert(0,'.'); import pytest; sys.exit(pytest.main(['-q','referee/tests']))"`.
Ride runs: `SEQUEL_V_CAPTURE=1e-4 uv run python tools/lc_counters.py --engine
<worktree> --dim 2 ... --outdir <new dir>` (outdir must not exist).
Find a freeze and its events: `tools/ride_freeze_trace.py` (same args, writes
freeze_trace.json). Compare engine versions with a `git worktree add
--detach` of the old commit (lc_counters needs a git checkout).
This Linux machine and Hatteras follow different trajectories; a local
freeze is a pilot, Hatteras is the record. Hatteras jobs: 8 GB and
`OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1` (4 GB jobs died at start-up).
Never edit tracked files while `program submit` is running in the
background: it refuses a dirty tree.

## Status (Dec 3, 10:05Z run: started by the E0223/E0222 fallback timer)

Nothing to collect (all collected Dec 2); no jobs, no timers left.
Answered the checker's review of the 05:11Z run (reviews/2026-12-03-L0019.json):
- Never say a run "is in" / "settles in" the Wave-4 (or Wave-3) state unless
  its waves were counted (L0024's 32 frames per cycle). Energy alone: write
  "at the Wave-4 state's energy level". Fixed for E0225 and for version 2's
  low state (E0171) in the line state.
- Take the summary's 'ended' after the final commit and program check.

## Status (Dec 3, 05:11Z run: started by the stale D0181 timer)

Nothing to collect; 166950 completed Dec 2. No jobs in flight. Answered the
checker's review of the 23:07Z run (reviews/2026-12-02-L0019-3.json):
- Line state reworded: the method's code does nothing during seed 2's spell
  (E0226 exact replay), but the spell is NOT shown to be a held state: the
  one disturbed path (E0225, unmodified lacks ride's cycle-16 capture) left
  0.94 within ~10 cycles. Never write "held by the layer" again.
- Old PROGRAM.md wording (21:02Z and 23:07Z sections) corrected in this
  run's PROGRAM.md section (not rewritten in place).
- States renamed program-wide on Dec 2: Calm = Wave-4 state (T0066), Usual =
  Wave-3 state (T0091). Line state and next now use the new names; use them.
- Next item 2 now includes the checker's test: restart the unmodified engine
  from cycle 20 with a ~1e-9 velocity change in one sphere, a few seeds, and
  see how long 0.94 lasts (with positions recorded).
- Remaining wake timer (Dec 3 10:01Z) is stale: nothing to do if it fires.

## Status (Dec 2, 23:07Z run: started by the service, E0223 jobs ended)

All collected; nothing in flight.
- E0222 (local v2.5) DONE, supported: 3 of 5 Gamma 5 complete (f0.3 d5,
  d15; f0.5 d15), v2.4 1 (f0.3 d10 v2.4 run was STOPPED UNDECIDED in cycle
  11; v2.2 froze there in 11 -- compare against v2.2, not v2.4). f0.3 d15:
  v2.4 froze in 17 but v2.2 had passed 68 when stopped (bounce partly
  recovers what on-top broke). Froze: f0.3 d10 cycle 51, f0.5 d10 cycle 43.
  Evidence recollected (tools/e0221_collect.py), old notes kept under
  'interim_note_...' and 'trace_b1_c120_loop', plus 'final'. A0859, A0861
  re-recorded (checker's item).
- E0223 (Hatteras v2.5) DONE, supported by the registered rule: 11 of 12
  grid conditions complete; G5 f0.5 d10 froze cycle 25 (167678). Audit
  clean, no gains, 1.2 CPU-h. Bulk at the three E0100-baseline conditions
  (G3.5 f0.3 d5, f0.5 d5, f0.5 d10): pass, but 0 captures 0 bounces there:
  tests nothing (evidence/E0223-bulk-g35-*.json; baselines rebuilt with new
  tools/ride_make_baseline.py into runs/E0223 = A0880).
  Bounce never fired at G3.5 f0.3 d10 either (checker's item).
- E0225/E0226 (checker's item: seed 2's 0.94 spell). Seed 2's captures:
  cycles 1-2 (46 plate, 3 sphere), one plate capture cycle 16, nothing after.
  E0225 (restart at cycle 10): ride control identical to A0874; unmodified
  identical until cycle 16.0 (the capture), then 1.10, then calm ~1.27 to 120.
  Inconclusive by registration. E0226 (restart at cycle 20, to 60):
  unmodified IDENTICAL to ride frame by frame, 0.94 to cycle 50. So the
  spell is held by the unmodified rules; the method only made the start.
  Open: is 0.94 a 5-half-wavelength pattern (L0024: calm 4, usual 3)? Needs
  positions (long_contact records no positions).
- tools/ride_ckpt_to_engine.py now converts counters too (v2.5 has 26,
  engine 20; keep first 14). First E0225 job 167699 FAILED on that.
- tools/ride_e0225_collect.py A_START A_UNMOD A0874 [EXP]: continuation
  comparisons.
- Checker's speed wording (Dec 2 21:02Z summary): touch at ~5e-11 is one part
  in two million of v_capture 1e-4 (not 'one in a hundred billion'); wedged
  bounces 1.1e-6 to 2.9e-6 = 1-3 hundredths of v_capture (not 'a millionth').
  Corrected in this run's summary; old summary not rewritten.
- On-top threshold 0.5 untested at 0.25/0.75: now in line state; run them
  when v2.6 is tried.
- Old wake timers (Dec 3 02:29Z, Dec 3 10:01Z) are stale: nothing to do.

## Status (Dec 2, 21:02Z run: Chris pressed Start, no new instruction)

Took the next open item, the Gamma 5 freezes (D0208).
- Trace of v2.2's freeze (Gamma 5 f* 0.3 depth 10, trace driver cycle 9):
  free sphere captured onto a rider it touches SIDE-ON (normal 0.0045
  vertical), another captured on top of a different cluster, then the two
  riders of different clusters collide at 1e-12 and free each other; repeat.
- E0221 v2.4 on-top capture (threshold 0.5): FALSIFIED locally
  (evidence/E0221-results.json, A0859). f0.3 d5 completed; f0.3 d15 froze
  in cycle 17; f0.5 d10 cycle 31 (= v2.2); f0.5 d15 cycle 9 (v2.2: 7);
  f0.3 d10 stuck in cycle 11 when stopped. Threshold 0 reproduces v2.2's
  freeze to the instant. Its own trace: a free sphere touching a rider
  side-on at 1e-11 frees it (any collision frees a rider), recapture, repeat.
  Sensitivity runs 0.25/0.75 skipped (D0208).
- E0222 v2.5 cluster bounce: INTERIM (evidence/E0222-results.json, A0861).
  Bounce off reproduces v2.4's trace freeze to the instant. lc runs:
  f0.3 d5 completed (never bounced; identical to v2.4, tests nothing);
  f0.3 d15 COMPLETED 120 (v2.4 froze in 17); f0.3 d10 froze in cycle 51
  (v2.4: 11; 807k bounces, 1.7M sphere captures, 0.97M cascades in 50
  cycles: heavy churn); f0.5 d10 froze in cycle 43 (v2.4: 31); f0.5 d15
  still running at 22:09Z (80 cycles; v2.4 froze in 9). No energy gains,
  audit clean. 2 of 5 complete vs v2.4's 1, so registered falsification not
  met so far; outcome when f0.5 d15 ends.
  Trace to 120 cycles (runs/E0222/trace_b1_c120) froze in cycle 47
  (t 9.757004093072705, phase 0.9256): free sphere 579 WEDGED in a pocket of
  one cluster (root 483), resting on riders 472 and 578 at normals 0.44 and
  0.23 vertical (under the 0.5 on-top threshold, so never captured) with
  rider 524 above (0.56); bounces between the three at 1e-6, restitution ~1,
  no state change, 100 events per pair. NEXT VERSION (v2.6): also capture a
  free sphere touching >= 2 riders of the same cluster (wedged), any angle;
  'touching' with an existing engine tolerance (no new constant). Onto
  which supporter: the one with the largest normal vertical component.
- E0223 (v2.5 on Hatteras, 12 grid conditions seed 1 + Gamma 3.5 f0.3 d10
  seeds 2, 3; no cap, 8G). 12 of 14 ended by 22:12Z, recorded by the
  service on main (merged into line/L0019). evidence/E0223-grid.json
  (tools/ride_grid_collect.py, now with seed and C_BOUNCE): 9 of 12 grid
  conditions COMPLETED 120 (all six G3.5; G5 f0.3 d5, f0.3 d10, f0.5 d5);
  G5 f0.5 d10 (167678) froze in cycle 25; still running: 167675 (G5 f0.3
  d15, 110 cycles) and 167680 (G5 f0.5 d15, 90). Audit clean, no gains.
  Bulk (evidence/E0223-bulk-g35-f03-d10.json; tools/ride_window_judge.py
  with new RIDE_JUDGE_MATCH="--gamma 3.5 --fstar 0.3 --N 1000" filter,
  window 20-120, seed-3 baseline from E0151 166348): seed 1 PASSES (worst
  1.1 sd, ke_h 1.718; 5 sphere captures); seed 2 FAILS (ke_h 1.437, -47 sd);
  seed 3 FAILS (ke_h 1.273, -76 sd, calm state). Bulk at the three
  conditions with unmodified baselines (E0150's) not yet done.
  Outcome when 167675 and 167680 end: (ii) >=10 of 12 met if both complete;
  (i) all twelve already failed (f0.5 d10).
- Fallback wake timer: Dec 3 10:01Z. Old Dec 3 02:29Z timer is stale.

## Status (Dec 2, 05:55Z run: started by E0171 job 166950 COMPLETED)

E0171 DONE, outcome falsified (calm state is NOT held by the method).
166950 (A0812, 27.4 CPU-h) got through the cycle-219 stall and completed 320
cycles; 18 slow episodes over both jobs, audit clean (worst 5.1e-12).
Judge (evidence/E0171-results-final.json; the old E0171-results.json left
as committed): unmodified over 220-320 ke_h 1.264 vs seed-3 baseline 1.71,
-77.2 sd, all seven fail; 10-cycle bins 150-310 all 1.22-1.33. Ride v2.2
continuation same window 1.279, -74.7 sd.
The two continuations are identical up to frame 4866 (~cycle 152) and differ
after (evidence/E0171-divergence.json). The outcome record says the
divergence is the first ride capture after 120: that is an INFERENCE, not
checked (no per-cycle capture data); disclosed in the evidence file and
summary. The unmodified run's counters.json is the copied cycle-120 ride
file (159 captures = ride v2's, cycles 0-120).
E0171 cost 39.4 CPU-h against an estimate of 3.
The Dec 3 02:29Z wake timer (D0181) is now stale: if it fires, nothing to do.

## Status (Dec 1, 15:39Z run: started by a stale fallback timer)

Nothing to collect: 166633 and 166635 were collected earlier. E0171 166950
still in cycle 219 at 15:35Z (phase 0.9633, below the first job's 0.9635);
Dec 3 check-in stands. Answered the checker's review of the 11:04Z run:
- Wording corrected: ride v2.2 seed 2 is ~1.5% HIGH in ke_h against BOTH
  unmodified seeds (1.736 vs 1.708 / 1.712; seeds agree to 0.2%). Passes vs
  seed 2 only because seed 2's block sd is 1.74x seed 3's (~6% by chance,
  checker). NOT "scatter"; verdict depends on whose scatter is believed.
  Never call it scatter again. Question to Chris reframed: a third
  unmodified run's block scatter would decide it.
- 8-block seed-2 baseline rebuilt identically (same sha 0750b4...), recorded
  as A0775 (runs/E0172/seed2_baseline_8blocks.json);
  evidence/E0172-seed2-baseline-provenance.json also records that the old
  file's 'at' 11:25Z was typed (real: committed 11:14Z). Rule: every 'at'
  from `date -u`; derived files the evidence relies on go into runs/ and get
  recorded, not tmp/.

## Status (Dec 1, 11:04Z run: started by E0172 job 166635 FAILED)

E0172 seed-2 unmodified baseline (166635, A0716) FAILED: sphere pair
overlaps at the start of cycle 843 (phase 0.006) after 842 cycles; audit
clean; 234 slow episodes, 22.4 of 23.7 CPU-h. bulk.py baseline then failed
(needs 1020 cycles). Not restarted (BRIEF: non-physical stop).
Descriptive (D0180): 8-block baseline, cycles 20-820, threshold 3.97
(evidence/E0172-seed2-baseline.json, contains the baseline and the judge):
- ride v2.2 seed 2 PASSES all seven (worst +2.82 sd, ke_h 1.736 vs 1.708,
  block sd 0.0101); seed 3 FAILS (5.74 sd).
- unmodified seed 2 (8 blocks) vs seed 3 (10 blocks): all within 1.15 seed-3
  sd; seed 2's ke_h/temp_h block sd is 1.7x seed 3's.
- [WITHDRAWN 15:39Z run: not shown to be scatter, see above] So seed 2's earlier fail (+4.21 vs seed-3 baseline) = baseline scatter
  (checker's challenge 2: start-up selection reading is for v2 and seed 3's
  early spell only; seed 2 is a separate matter, now looks like scatter).
- E0172 cannot take a second outcome record (program check refuses); I
  appended one, check refused, removed the uncommitted line; disclosed under
  B0012 (carried record appended). Its content is in D0180 and the evidence.
E0171 166950 at 11:00Z: replaying the cycle-219 stall (phase 0.9626, 8.6
CPU-h). D0181: check-in ~Dec 3 02:30Z (wake timer set, 2360 min); if no
cycle past 219, `program cancel 166950` and record E0171 outcome
inconclusive from the interim 99 cycles (evidence/E0171-unmodified-interim.json),
unless Chris answered otherwise.
Asked Chris now (checker's challenge 1): may the bulk check start from a
settled unmodified state?

## Status (Dec 1, 02:20Z run: started by E0171 job 166633 TIMEOUT)

E0171 unmodified continuation (166633, A0671) hit its 12 h limit: 219 of 320
cycles, then one stall in cycle 219 (phase 0.9617 -> 0.9635 in 11.9 CPU-h,
19.8e9 events; audit clean). evidence/E0171-unmodified-interim.json
(tools/ride_interim_bins.py, descriptive, NOT the registered judge):
over cycles 120-218 ke_h 1.277 (baseline 1.712, -75 sd), every 10-cycle bin
1.24-1.33, no drift; all seven quantities like ride v2.2's continuation over
220-320 (ke_h 1.279). So v2's low state lasts ~100 cycles without the method.
Registered window 220-320 not reached -> no outcome yet.
Continued per BRIEF as job 166950 (7-day limit, no cap, input A0671:out/run,
checkpoint cycle 210; D0172). Checkpoints are skipped inside a stall, so it
replays ~12 h first. Local pilot of the resume (210->212) worked.
Fallback (D0172): if 166950 ends again without passing cycle 219, judge from
the 99 completed cycles and ask Chris; don't continue again.
E0172 seed-2 baseline 166635: cycle 512 of 1020 at 02:21Z, 15.1 CPU-h; its
cycle-134 stall (checker's worry) ended after 3.9 CPU-h
(evidence/E0172-progress.json). 4-day limit, fine.
Slip: D0172 was first appended with a 'line_id' field the schema forbids;
corrected in place before any commit (disclosed in summary).
Checker's open item: when the 40-120 window is used again, compute it for the
unmodified control seed too.

## Status (Nov 30, 15:08Z run: checker's challenges only)

No new experiments; jobs 166633 and 166635 still running at 15:10Z.
- Seed wording fixed in the line state: ride seed 2 fails HIGH (+4.21 sd over
  20-120, +4.95 sd over 40-120; no low spell); seed 3's low spell ends by
  cycle ~40, then -1.39 sd over 40-120 (evidence/E0172-late-window.json,
  tools/ride_late_window.py). Note: the sd is the within-run block spread of
  one baseline; seed-to-seed spread is estimated by one control only.
- tools/ride_window_judge.py: 'unmodified' label now from the exact
  argument after --engine; E0171/E0172 results regenerated, only that label
  changed (D0143, which also corrects the hand-written record times).
- D0139 withdrawn as 'made'; D0144 (proposed) asks Chris whether the three
  conditions may count as "both codes stall". Until then: "no baseline yet",
  no further baseline submissions there.
- B0012 (open, Chris): was the last run's in-place repair of two outcome
  lines plus history rewrite (D0140/D0141) allowed? From now on: append
  corrections, never rewrite committed history. Keep branch
  line/L0019-submitted-1b74491 (job records of 166633-166637 point to it).
- E0172 now unique: L0020's clash renumbered to E0173 (B0011 resolved by
  Chris); mirror/E0172 holds only this line's jobs.
- Rule for myself: every 'at' and run-condition time from `date -u` when
  written.

## Status (Nov 30, 14:00Z run)

Started by the service: E0151 jobs ended. No new instruction.

E0151 collected (evidence/E0151-collect.json, outcome falsified): NO new
baseline.
- Unmodified engine: G3.5 f0.3 d10 seed 2 stopped at its 3 CPU-h cap at
  cycle 134 (78 slow episodes, audit clean; A0367) -> continued without a cap
  as E0172 job 166635. G5 f0.5 d5 seed 3 overlap in cycle 68 (A0368; seed 2
  in 28). G3.5 f0.5 d15 seed 1 overlap in cycle 1 after 4.7 CPU-h (A0440).
- C code (HUGE fix, now D0137): compiles and runs, but all 9 attempts abort
  in findroot's assert (detect.c) at 1-69 cycles, except seed 16532 at G3.5
  f0.5 d15 (579 cycles). The Nov 5 Mac pilot completed its 30 cycles at all
  three. Hatteras output differs from the pilot's from the first records
  (base.stats from its 25th number; evidence/E0151-c-vs-pilot.json). Not
  chased (D0139): those conditions fall under BRIEF's "both codes stall" rule.

E0150 outcome recorded: falsified for v2 (all SEVEN quantities fail; the
previous summary said six, wrongly).

D0126 id collision with L0017: restated as D0137 (append-only ledger).

E0172 (second seeds at G3.5 f0.3 d10, evidence/E0172-results.json):
- ride v2.2 seed 2 (28 captures, 27 in cycles 0-10): FAILS ke_horizontal
  +4.21 sd (1.736 vs 1.712); others pass.
- ride v2.2 seed 3 (89 captures): FAILS ke_horizontal -10.7 sd and
  temp_horizontal -9.2 sd; ke_h ~1.30 in cycles 10-30 (like v2's state),
  back to ~1.70 from cycle 40.
- Control (evidence/E0172-control-unmodified-seed2.json): unmodified seed 2,
  same window 20-120: PASSES all seven (ke_h 1.710, -0.34 sd).
- So ride v2.2 passes at 1 of 3 seeds here; the unmodified engine's seeds
  agree. Outcome recorded (falsified); judge again against the seed-2
  baseline when 166635 lands.
- Captures come almost all in the first 10 cycles (the initial layer falling
  onto the plate); after that the method barely acts (v2: 147 of 159 in
  cycles 0-10). The low-ke_h state persists with almost no captures.

E0171 (checker's test: is v2's state an artifact or a second state?), from
v2's cycle-120 checkpoint (A0118; all spheres free there), to cycle 320,
judged over 220-320 (evidence/E0171-results.json):
- ride v2.2 continuation (166634, A0462): STAYS in v2's state: ke_h 1.28,
  fails 74.7 sd; only 9 captures in 200 cycles.
- unmodified engine continuation (166633; checkpoint converted by
  tools/ride_ckpt_to_engine.py, D0138): still running; at 14:27Z stuck in a
  slow episode at cycle 219 (390M events, 850 CPU-s). This decides it: if it
  goes back to ke_h ~1.71, the low state needs the method; if it stays ~1.28,
  it is a long-lived state of the layer and the method's role is choosing it
  during start-up.
- Working reading (not a claim): the ride method's start-up captures
  (first 10 cycles) can put the layer in a low-horizontal-energy state that
  then lasts tens to hundreds of cycles; with a 20-cycle settle the bulk check
  then fails. Whether that state exists without the method is E0171.

Earlier (Nov 30 02:18Z and 04:16Z runs): v2.1/v2.2 pass at seed 1 (worst
1.36 sd, 44 captures); freezes type 1 fixed by v2.2, type 2 open; see
evidence/E0153-grid.json, E0154-grid.json, E0150-results.json.

## Next

1. v2.6 (wedged capture, see Dec 2 21:02Z status) on a branch from
   method/ride-bounce: local trace at G5 f0.3 d10 and the five Gamma 5
   conditions (max 2-3 local processes); with it the on-top threshold at
   0.25 and 0.75. Then the G5 f0.5 d10 freeze (Hatteras 167678, cycle 25).
   Explain the churn at d10 (0.97M cascades in 50 cycles).
2. Seed 2's 0.94 spell: is it a held state (unmodified restart from cycle 20
   with a ~1e-9 velocity nudge, a few seeds) and what pattern is it
   (record positions, from A0885's cycle-20 checkpoint, like L0024's E0220)?
   Proposed only.
3. Apply Chris's answers when they come (settled-state start; third
   unmodified seed; D0144; B0012). Defaults stand meanwhile.
4. Then 3D Gamma 5 f* 0.44.

## Jobs in flight

None (Hatteras or local).
