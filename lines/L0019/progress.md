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
Trial branches of Dec 3 (17:00Z run), each a worktree under sequel-data/worktrees/ of the
same name, each from the one before; frozen tests pass on all (74):
- `method/ride-wedge` 2a01ae1 (v2.6 = v2.5 + wedged capture): a free sphere in a slow
  contact with a rider that is not an on-top capture is captured if it also touches
  (gap <= PAIR_PENETRATION_TOL 2e-8) another rider of that group, onto the touched rider
  with the most vertical normal (> 0). SEQUEL_WEDGE_CAPTURE=0 = v2.5 bit for bit (E0237
  trace reproduces v2.5's freeze instant). Counter C_WEDGE slot 26, NP_FLOAT 20.
- `method/ride-pinch` 1ee2320 (v2.7 = v2.6 + merge two riding groups in a slow contact when
  one sphere touches >= 2 riders of the other group; v2.3's merge_clusters). Switch
  SEQUEL_PINCH_MERGE (0 = v2.6 bit for bit, E0239). Counter C_PINCH slot 27, NP_FLOAT 21.
- `method/ride-groupmerge` c6fcafb (v2.8: merge when the two groups touch at >= 2 contacts
  in total; function group_contacts).
- `method/ride-anymerge` 354ea08 (v2.9: merge two riding groups on ANY slow contact, i.e.
  v2.3's rule on top of bounce + wedge capture).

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

## Status (Dec 4, 21:50Z run: service repair, no science)

program check passes again. B0017 is RESOLVED by events: the research-programs decision
schema now accepts short alternatives, so D0246 ('Both') validates; nothing was edited.
The question about editing D0246 is closed (sessions/2026-12-04-L0019.json). The only
failure left was that no Dec 4 summary listed open blockers; this run's summary lists
B0016 (still open: program.toml has no mac host). No jobs in flight, nothing collected.

## Status (Dec 4, 03:37Z run: service repair after the Dec 3 18:36Z worker hit its usage limit)

STOPPED AFTER COLLECTING: program check fails on ledger/decisions.jsonl:249 (D0246,
alternative 'Both' too short), committed by the 18:36Z run. Chris's B0012 ruling forbids
editing committed records, so it is left as is (B0017; D0248 restates it validly; same
situation as L0027's B0018). Question asked in sessions/2026-12-03-L0019-5.json. Until
answered: collect jobs, write summary, stop; start nothing new.

The 18:36Z run (no summary written; it died) did: registered E0245 (C baselines on Chris's
Mac, three 2D conditions, tools/c_baseline_mac.py, D0246/D0248 reading of Chris's 13:35
answer); submit refused, Mac not a host (B0016); D0247 timestamp correction; wrote
tools/e0242_collect.py (saved by the service, committed 282d57f).

Collected this run (evidence + outcomes):
- E0236 INCONCLUSIVE (evidence/E0236-results.json): seed 4 (167876, A0933) overlapped in
  cycle 1 after 9.998 CPU-h in cycle 0. All six seeds stopped in cycles 1-2. 11.7 CPU-h.
- E0237 FALSIFIED (evidence/E0237-results.json, A0904): threshold 0.5 completes 2 of 5
  (f0.3 d5, d15); f0.3 d10 froze after 10 cycles, f0.5 d10 after 40, f0.5 d15 after 99
  (v2.5 completed it). 0.25: 3 of 5. 0.75: 2 of 4 finished; f0.5 d15 cut at 2 cycles by the
  worker's end, NOT rerun. No gains. Trace at f0.5 d10 froze after 28 cycles (682 vs 674, 692).
- E0242 INCONCLUSIVE (evidence/E0242-lc.json, A0913): only lc run f0.3 d10 (cut at cycle
  57, no freeze) has 8181 ENERGY GAINS (C_EGAIN), in cycles 11, 12, 15, 55-57, all heavy
  merge (C_PINCH) cycles; EN_MAX_GAIN 3.61e-08. v2.5/v2.6 zero. Other four never started.
  NEXT: find the first gain event (cycle 11) - likely merge_clusters' velocity matching or
  a pair collision with a member whose group velocity was just changed; check together
  with E0239's supporter-in-another-group bookkeeping.
- runs/active.jsonl: L0019 entries removed (all processes gone).

## Status (Dec 3, 16:52Z run: Chris pressed Start; new instruction of Dec 3 11:48Z)

Instruction (lines/L0019/instruction.md, Dec 3): items 1-2 wide box (500 D, N 5000) at
G3.5 f0.3 d10; item 3 v2.6 + on-top 0.25/0.75. Chris closed: settled-state start (no),
third 100-wide unmodified seed (no), B0012 (ruling: fix before commit allowed + disclosed;
after commit append only, never rewrite history, not even unmerged branches), and the
Nov 21-29 questions. D0144 stays open (Chris is adding his Mac as a host for the C code;
keep defaults: no baseline / no bulk statement at G3.5 f0.3 d15, G3.5 f0.5 d15, G5 f0.5 d5).

ITEM 1, E0236 (Hatteras, unmodified engine, wide box, seeds 1-6, 120 cycles, 7-day limit,
no cap, tools/ride_wide_record.py: surface in 250 columns every frame + (x,z) of all spheres
4x per cycle, chunks in out/run/surface/ every 10 cycles). Jobs 167873-167878 = seeds 1-6.
- By 18:05Z FIVE OF SIX STOPPED: seeds 2, 3, 6 also overlapped (cycles 2, 1, 1). At 17:25Z: seed 1 (167873) STOPPED, sphere pair overlap in cycle 1 after 38 CPU-s;
  seed 5 (167877) STOPPED, frozen time in cycle 1 (phase 0.971) after 186 CPU-s.
  Seeds 2, 3, 4, 6 all still in cycle 0's resting-contact crawl at phase 0.935-0.947
  (14-36 slow episodes, 15 CPU-min each). Local pilot (seed 1, Linux): same crawl at
  phase 0.958, 730 CPU-s without finishing cycle 0. In the 100-wide box the unmodified
  engine passes cycle 0 at this condition; 5x the spheres on the plate stalls it.
- Not restarted (BRIEF: non-physical stops are not retried). Not added seeds.
- Judge with tools/ride_wide_waves.py OUT NARROW_BASELINE LABEL=RUNDIR... (needs the
  surface chunks: `program fetch A....:out/run` per job; quantities.npz and surface/ are
  not mirrored). Narrow baseline: mirror/E0151/hatteras-166348/out/run/baseline.json.
  Threshold from roborobo.judge.threshold(10,7) = 3.62 (registration wrote 3.61,
  DIRECTION's rounded figure; say so when judging). D0238 scatter rule (stricter of two).
- Outcome rule: needs >= 4 seeds at cycle 120; 2 of 6 already lost, so all four
  survivors must finish. If fewer than 4 reach 120: inconclusive; ask Chris (C code on
  his Mac in the wide box, or ride v2.2 runs to count waves, see summary question).
- Item 2 waits for item 1 (only if seeds agree).

ITEM 3, E0237 (local v2.6, tools/e0237_run.sh, runs/E0237):
- Trace G5 f0.3 d10: wedge off = v2.5's freeze to the instant (cycle 46, t 9.757004093072705);
  wedge on: path departs (wedged capture fired), FREEZES EARLIER, cycle 38, t 9.789140794654505:
  plate rider 641 (its own group) pinched by riders 653 (beside) and 623 (above, nz 0.89)
  of group 653, bouncing at ~1e-6. v2.6 only captures FREE spheres.
- lc runs threshold 0.5 (vs v2.5 E0222): f0.3 d5 completes (no wedge capture: identical
  to v2.5, tests nothing); f0.3 d10 FROZE in cycle 11 (identical to v2.5 through cycle 10,
  then 1403 wedge captures, 210050 bounces, 71841 sphere captures in cycle 11; v2.5: 51);
  f0.5 d10 FROZE cycle 41 (v2.5 43; counters differ from cycle 17); f0.3 d15 completes
  (0 wedge captures, 3115 bounces); f0.5 d15 RUNNING at 17:48Z.
  Threshold 0.25: f0.3 d10 identical to 0.5 (froze cycle 11, same counters); f0.3 d5
  completes; f0.5 d10 froze cycle 35; f0.3 d15 completes (508 bounces: threshold acts);
  f0.5 d15 running. Threshold 0.75: queued (runs/E0237/queue_nz0.75.sh, after pid 1060).
  No energy gain anywhere so far. evidence/E0237-interim.json; final with
  `uv run python tools/e0237_collect.py evidence/E0237-results.json` when all 15 are done.
Pilots of next versions (local traces, G5 f0.3 d10; each control clean or same path):
- E0239 v2.7 (pinch merge): FALSIFIED, froze cycle 26 (t 9.8798): two groups held by two
  single contacts (623 on 643, 631 against 633). Also: rider 623 has supporter 643 but
  root 633 (supporter in another group) -- bookkeeping bug? NOT YET EXPLAINED; check
  release_dependents / merge_clusters / wedge capture for how a supporter can leave its
  dependent's group.
- E0240 v2.8 (merge on >= 2 contacts between groups): FALSIFIED, froze cycle 26
  (t 9.9620): three groups in a ring, each pair touching once.
- E0242 v2.9 (merge on any slow contact between groups): TRACE COMPLETED 120 CYCLES, NO FREEZE
  (18:13Z, evidence/E0242-trace.json). Was: RUNNING at 18:05Z (pid 2250, 18 CPU-min, no freeze yet; earlier
  versions froze within 2-5 min). runs/E0242/queue_lc.sh (pid 2774) then runs the five lc
  runs with tools/ride_g5_run.sh if it passed cycle 46. Outcome next run.

## Status (Dec 3, 10:05Z run: started by the E0223/E0222 fallback timer)

Nothing to collect (all collected Dec 2); no jobs, no timers left.
Answered the checker's review of the 05:11Z run (reviews/2026-12-03-L0019.json):
- Never say a run "is in" / "settles in" the Wave-4 (or Wave-3) state unless
  its waves were counted (L0024's 32 frames per cycle). Energy alone: write
  "at the Wave-4 state's energy level". Fixed for E0225 and for version 2's
  low state (E0171) in the line state.
- Take the summary's 'ended' after the final commit and program check.

Older status sections (Nov 30 to Dec 3 05:11Z) are in this file's git history.

## Next

0. Check is clean as of Dec 4 21:50Z; B0017 resolved. Start at item 1.
1. E0242: trace the first energy gain of v2.9 (Gamma 5 f0.3 d10, cycle 11) and the
   supporter-in-another-group state (E0239); fix on a new branch; then the five local
   Gamma 5 lc runs with audit (tools/ride_g5_run.sh). If >= 4 of 5 complete clean:
   Hatteras grid run.
2. E0245: submit the three C baseline jobs once the Mac is a host (B0016; commands in B0016).
3. Seed 2's 0.94 spell test (proposed only). Then 3D Gamma 5 f* 0.44.

## Jobs in flight

None. No local processes, no Hatteras jobs of this line, no wake timers set this run
(older timers are stale: nothing to do if they fire).
