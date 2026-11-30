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

`method/ride`, worktree at `sequel-data/worktrees/ride`. Current head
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

## How to test locally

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

## Status (Nov 30 run)

Chris (Nov 29): do the bulk checks, make the code faster, explain any
physics tradeoff, estimate what closing the line takes.

Bulk check (E0150, tools/ride_bulk_judge.py, evidence/E0150-results.json):
- Judged so far only where a baseline existed (E0100's unmodified 1020-cycle
  runs): Gamma 3.5 f* 0.3 d5, f* 0.5 d5, f* 0.5 d10. All pass (worst 0.95,
  1.51, 0.96 sd) but the ride runs there had ZERO captures, so they are the
  unmodified engine: these passes test nothing about the method.
- Where v2 captured at all (120 cycles, Hatteras): G3.5 f0.3 d10 159,
  G3.5 f0.3 d15 510, G3.5 f0.5 d15 19, G5 f0.5 d5 8, G5 f0.3 d15 1153
  (plate + sphere captures). With v_capture 1e-4 the method acts rarely at
  Gamma 3.5.
- Baselines for those (E0151, Hatteras): unmodified engine seeds 2, 3 at
  G3.5 f0.3 d10 (166346, 166348) and G5 f0.5 d5 (166347, 166350); unmodified
  seed 1 at G3.5 f0.5 d15 (166351, 8 h cap); C code from the pilot's stored
  source (tools/c_baseline_src.py, D0119) at G3.5 f0.3 d15 (166372), G3.5
  f0.5 d15 (166373), G5 f0.5 d5 (166374). First C attempt (166352/53/55)
  failed in configure (stored main.h already had DENSIFY commented; fixed).
  Each job writes baseline.json next to the data. G5 f0.3 d15: no baseline
  from either code.

Speed (E0152, E0153):
- Diagnosis (local, G3.5 f0.3 d15, 3 cycles): 99.5% of 185M root steps and
  all limit hits in the pressed-contact branch (free sphere after a very slow
  bounce on a rider never leaves the 1e-10 band; 1e-13 steps). No rider-rider
  limit hits. Hatteras confirmation job 166356 (v2 diagnostics, resume A0129
  at cycle 10, cap 0.5 h new) still running at the end of the run.
- v2.1 (E0153, Hatteras, evidence/E0153-grid.json): search cost gone (0 limit
  hits). Completed 8/12: all G3.5 (20-220 CPU-s), G5 f0.5 d5 and G5 f0.5 d15
  (816 CPU-s; v2 capped at 12). FROZE (time exactly stops) at G5 f0.3 d5
  (cycle 38), d10 (16), d15 (54; v2 completed it), G5 f0.5 d10 (12); resume
  from A0129 got cycle 10 -> 30 in 95 CPU-s then froze. Phases 0.92-0.99.
- Freeze type 1 (v2.1, traced): two free spheres that left one riding
  cluster together, relative normal speed -3e-22, collide forever at one
  instant. v2.2 fixes that (floor 1e-14).
- Freeze type 2 (v2.2, traced locally at G5 f0.3 d10 cycle 8): three-event
  cycle at one instant: free sphere LEVEL with a rider (dz 0.0045) is
  captured (rule only asks dz > 0), then two riders of different clusters
  collide side by side and free each other, a freed sphere lands on another
  rider and is captured, repeat. v2.3 (merge slowly touching clusters) did
  not remove the freezes (E0155).
- v2.2 grid on Hatteras (E0154): 13 jobs 166379-166392 submitted, running.
  Locally v2.2 still freezes at G5 f0.3 d10 (cycle 10), f0.5 d10 (30),
  f0.5 d15 (6); completes G5 f0.3 d5.

Bulk check where the method acts (run 2 of Nov 29, E0150 continued):
- G3.5 f0.3 d10, baseline = unmodified engine seed 3, 1020 cycles (166348,
  A0302). v2.1 and v2.2 (byte-identical quantities there; v2.2's floor never
  fired; 44 captures) PASS, worst 1.36 sd (zcm). v2 (7ae3349, 159 captures)
  FAILS, worst 76 sd: ke_horizontal 1.27 vs 1.71, thickness 8.7 vs 8.0. Time
  series (evidence/E0150-g3.5-f0.3-d10-timeseries.json, tools/ride_timeseries.py):
  v2 sits in that different state from ~cycle 20 to 120, not a slow drift.
  So v2's slow-search handling (root-search limit re-predicts) changed the
  physics; v2.1's pressed-contact step fixed it. One seed; method acts rarely.
- E0151 failures: 166347 (unmodified seed 2, G5 f0.5 d5) died on sphere pair
  overlap at cycle 28 (no baseline). C jobs 166372/73/74 failed to COMPILE on
  Hatteras: `HUGE` undeclared (glibc C++). tools/c_baseline_src.py now builds
  with -DHUGE=0x1.fffffep+127f (Apple MAXFLOAT, the pilot's value; D0126;
  its "at" stamp says 04:30Z, actually written ~04:15Z). Resubmitted as
  166473 (G3.5 f0.3 d15), 166474 (G3.5 f0.5 d15), 166475 (G5 f0.5 d5).
  Not compiled locally (no C compiler here): if they fail again, read the
  Slurm log first.

## Next

1. Collect E0151: engine 166346 (G3.5 f0.3 d10 seed 2), 166350 (G5 f0.5 d5
   seed 3), 166351 (G3.5 f0.5 d15 seed 1); C 166473-166475. Judge with
   `uv run python tools/ride_bulk_judge.py E0098 E0153 E0154`. Then outcomes
   for E0151 and E0150, and consider a claim for the conditions that pass
   with captures (referee decides).
2. Fix freeze type 2: capture onto a riding sphere only when the free sphere
   is really on top (contact normal within some angle of vertical, or the
   contact can carry the free sphere's weight: its normal has an upward
   component that, with friction, holds it), and decide what a slow
   collision between two riders of different clusters does. This is a
   change of the capture rule: record a decision; rerun the 12 conditions.
3. Then 3D Gamma 5 f* 0.44 survival (not run yet).

## Jobs in flight

- E0151 (Hatteras): 166346, 166350, 166351 (unmodified engine baselines),
  166473, 166474, 166475 (C baselines, resubmitted with the HUGE fix).
- E0152 and E0154 collected (outcomes recorded in the Nov 30 02:18Z run).
- Wake timer: 300 minutes from 04:16Z Nov 30 (collect E0151).
