# L0028 Inelastic collapse — progress

## Current state (after the tenth run, Dec 8 19:34Z, started by the end of job 168263; summary `sessions/2026-12-08-L0028.json`)

Tenth run (job end): E0275 COMPLETED (3 d 7 h, 158.07 CPU h, artifact A1043); outcome written, status
supported. Both 3D runs 200 cycles. Every slow stretch ended before lift-off: paper 11 cycles with
stretches (all > 1e8 events; 8.9e10 events, 284,286 CPU s = 77% of the referee's 369,234), linear 8
(7 > 1e8; 3.4e10 events, 100,012 CPU s = 68% of 146,314). Closest call: paper referee cycle 172 last
slow 0.98847 (0.044 before lift-off 1.03205). Referee cycle 180 (paper, 0.874 -> 0.882, 1.85e10 ev,
56,472 CPU s) SLOWED (median l/e 0.61, log fit -3.4 SE corr) and still ended.
Reader now has robust trends (log-step fit with lag-1-corrected SE, Theil-Sen, sixth medians;
method/collapse-count 9f9565c; checker Dec 7). Cycle-161 stretch reworded "rising steadily, 1.3"
on the pinned page (checker); cycle-173 stretch ended at 0.988 (rising, median l/e 2.0).
Settled bulk over 200 cycles (tools/l0028_e0275_final.py, 38e4037; D0299 adds window from referee
cycle 60 and lag-1 SE inflation): linear vs paper, cycles 60-199: horizontal KE +58% (18 SE), zcm
+1.3% (3.8), thickness +2.9% (2.6), vertical KE -3.2% (1.0), total KE +1.7% (0.5). The linear run's
horizontal KE rises 0.16 -> 0.41 over cycles 20-50. E0268's 30-cycle 3D figures are superseded.
Evidence `evidence/E0275-results.json` (inputs checksummed; per-stretch table and log trends inside).
Reproduce: `program fetch A1043:out/<run>/quantities.npz` for both runs, then on collapse-count
  python tools/l0028_e0275_stretch_ends.py MIRROR OUT1 g5_3d_f0.44_s1_a0.75=0.8438
  python tools/l0028_e0275_final.py FETCH/A1043/out OUT1 MIRROR OUT
(MIRROR = sequel-data/mirror/E0275/hatteras-168263).
No timer set, no job in flight. Chris's capture-vs-plate-friction question still open (default capture).

### Previous run (ninth, Dec 7 20:55Z, started by the timer; summary `sessions/2026-12-07-L0028.json`)

Ninth run (timer, D0293 read): the paper's-law 3D stretch of referee cycle 160 (cycle 161 counting from 1)
ENDED before lift-off: start 0.92314, last slow 0.96549 (closed on frame 0.96875), 2.047e10 events,
63,063 CPU s; flat rate (slope 0.5 corrected SE, median late/early 1.32; sixths 7.6e-4 7.8e-4 1.8e-3
8.5e-4 1.04e-3 1.04e-3). Referee cycle 168 stretch also ended (0.88871 -> 0.89582, 3.5e9 events).
At read (20:57Z Dec 7): 172 cycles done, 28 left; open stretch referee cycle 172 from 0.94843, at 0.97488,
last window jumped 0.013 in phase (breaking up). Worst energy residual 2.1e-12, 0 gains, 0 audit failures.
Mean 0.46 CPU h/cycle since resume; 63 h to the job limit. Evidence `evidence/E0275-interim-3.json`
(reader on method/collapse-count 623ab03: adds per-sixth means and median late/early ratio, which
reproduce the checker's linear-law profile 2.05...10.3e-4, median 1.14).
Checker's Dec 6 points answered: linear stretch reworded (near-constant +15%, broke up at the end) on
the pinned page; state says "one 3D layer run (Gamma 5, f* 0.44, one seed)"; state and pinned page now
both count cycles from 1 (ledger/evidence/progress keep the referee's count from 0 — say which).
No timer set: the job's end starts the line.

### Previous run (eighth, Dec 6 20:37Z, started by the timer; summary `sessions/2026-12-06-L0028.json`)

Eighth run (timer, D0285's daily read): both 3D slow stretches of E0275 ENDED before lift-off
(`evidence/E0275-interim-2.json`, reader tools/l0028_e0275_stretch_ends.py on method/collapse-count
6ca5918, args MIRROR OUT g5_3d_f0.44_s1_a0.75=0.8438). Run names: _a1 = linear law, _a0.75 = paper's.
- Linear, referee cycle 162: start 0.92509, last slow chunk 0.93772 (episode closed 0.94396);
  1.919e10 events, 53,918 CPU s; dt per window late/early third 3.0 (slope +2.0 SE lag-1 corrected).
  Run COMPLETED 200 cycles 05:09Z Dec 6 (384 slow episodes, worst energy residual 3.7e-13, 0 gains).
  Later long stretch at cycle 194 (0.8543 -> 0.8567, 2e9 events) also ended.
- Paper, referee cycle 52: start 0.83362, last slow 0.87033 (closed on frame 0.875); 2.873e10 events,
  93,099 CPU s; late/early 1.64; after phase 0.8438 (checker): 199 windows, late/early 1.337, slope
  +11.6 SE corrected -> sped up, not converging. Then stretches at 54, 86, 122 all ended < lift-off.
  Now (20:37Z Dec 6) at cycle 160 in a new stretch from 0.92314, at 0.92514 after 4,131 CPU s,
  first 14 windows slowing (late/early 0.73, slope -3.1 SE). Open.
- Bookkeeping: the referee closes an episode whenever run_to reaches a frame time (k/32), so
  end_phase often sits on k/32; frames only read positions. Use last_slow_phase (max reached_phase).
- The old reader's projection fields (phase/CPU to lift-off from the last line) are meaningless once
  the log spans cycles; don't use them.
- Decision D0293 (supersedes D0285): keep job 168263 until the paper's run finishes 200 cycles or the
  5-day limit (~12:17Z Dec 10). Checker's Dec 5 points answered: wording rewritten (state, pinned,
  closes_when), slope with SE reported, paper judged after 0.8438 only, the 99.9998 / 99.998% figures
  named per run on the pinned page.

### Previous run (seventh, Dec 5 20:24Z, Dec 5 20:24Z, timer; summary `sessions/2026-12-05-L0028-2.json`)

Seventh run (timer): read E0275's progress logs 8 CPU h in (`evidence/E0275-interim.json`, reader
tools/l0028_e0275_progress_read.py on method/collapse-count 05df43c). Both 3D stretches advance at a steady
rate: linear dt 2.0-2.26e-4 per 300 CPU s (late third / early third 1.066, ~2e-12 time per event,
3.6e5 events/CPU s, 31% pair collisions), phase 0.92517 -> 0.92911; paper 2.3-6.3e-4 per window (ratio
0.956), phase 0.8337 -> 0.8423. Lift-off phase 1.032 (plate z = A sin, Gamma 5). Projected phase at the
5-day limit: linear 0.985, paper 0.958 -> neither ends in this job; the referee skips checkpoints inside
an open slow episode, so a stretch cannot be resumed (later job replays from cycle 160/50). Decision
D0285: keep job, re-read daily, cancel at the Dec 7 read if linear rate flat and paper slowdown no larger.
Correction: counters ARE restored from the checkpoint at resume (cumulative); only process CPU restarts.
Neither run has yet passed E0268's cut point (linear 10.5e9 of 15.35e9 stretch events; paper 9.0e9 of
19.3e9 since cycle 50).

### Previous run (sixth, Dec 5 12:08Z, started by the end of job 168077; summary `sessions/2026-12-05-L0028.json`)

Instruction: `lines/L0028/instruction.md`. Chris's entry of Dec 3 22:28 (local) asked three things;
items 1 and 3 answered (Dec 4 11:09Z run); item 2 (linear-law test cases) answered by E0268's final
read (this run), except whether the two 3D slow stretches end: continued in E0275.
Words (Chris, D0273): **collapse** = flight times sum to a finite time before lift-off (cannot be
waited out); **finite stall** (term T0121) = finite number of events before lift-off. Engine
behaviour in plain words (event cap, overlap stop, frozen time, slow stretch). Term T0124
"two-ball cut-out" (the oblique pair without the top ball's other neighbours).
Question to Chris (open, asked Dec 4 18:12Z run; do not repeat): capture vs a plate-friction rule.
Default: capture rule, no model change. Say plainly to Chris that the plate-friction finding covers
two-ball cut-outs only (checker, done in this run's summary).
Wording (checker): plate friction "is needed for" the collapse, not "drives".

### Results so far
1. E0254, E0256: stalled ball = bottom of a pile; paper's e = 1 - 0.3 u^0.75 in both engines; one
   ball collapses exactly; vertical two-ball stack collapses at ~2x one ball's rate; elastic floor ~2e-9.
2. E0265 (`evidence/E0265-results.json`, A0959): linear law: lone ball and vertical stacks finite
   stall; real pairs projected onto the vertical reach lift-off under both laws; two-ball cut-outs
   (oblique, full friction/spin rule) COLLAPSE under both laws, ratio 0.959-0.964 per pair collision,
   ends 7.2743/7.2769 (5,12), 6.7045/6.7055 (68,69), lift-off 8.0747.
3. E0269 (Dec 4 18:12Z run, `evidence/E0269-results.json`, A0964; checker's challenge): friction off at ONE
   contact (new flags --mu-pair, --mu-plate in tools/l0028_oblique_ref.py; default path reproduces
   E0265 exactly). Pair friction off: still collapse (x0.958-0.986, ends 6.730/6.735 and
   7.306/7.314). Plate friction off: no collapse (pair speed falls 1-2 decades, lowest 1.5e-5, top
   disk slides down: 40 deg for 5,12, 82-84 deg for 68,69); 1 of 4 reaches lift-off, 3 go NaN after
   t 8.048-8.059 (traced and fixed in E0271: all reach lift-off). => PLATE friction is needed for the collapse (the line had said "tilted
   contact"; corrected in state and pinned page).
3b. E0271 (this run, `evidence/E0271-results.json`, A0968; checker): the NaN in 3 of 4 plate-
   friction-off runs was the oblique tool advancing by an infinite step when no plate or pair
   collision was left before lift-off (fixed, method/collapse 88732f5: stop "lift-off", flag
   no_collision_left_before_lift_off). Identical to E0269 before that step; all 4 reach lift-off,
   no collapse; median pair-speed ratio 0.999-1.010. Default path unchanged.
4. E0266 (local, partial, superseded by E0268): don't reuse its cycle numbers (checker).
5b. E0268 FINAL (this run; `evidence/E0268-results.json`, A0987; job TIMEOUT at 24 h, 240.07 CPU h;
   collector tools/l0028_e0268_final.py on method/collapse-count). Linear: 3 test layers 200 cycles
   (~16k events, 0.04 CPU s per cycle, 0 collisions < 1e-8); depth 10 overlap stop referee cycle 8.
   Paper: f*0.3 s1 frozen referee cycle 95; f*0.4 s1 done; f*0.3 s2 done via 9.86e9 events;
   depth 10 overlap referee cycle 2. 3D NOT finished: linear 162 cycles then one slow episode open
   from phase 0.92525 (15.35e9 events, 42,621 CPU s); paper 52 cycles then a train of slow
   episodes in referee cycle 52 from phase 0.834 (19.3e9 events, 16.9 CPU h since the cycle-50
   save). per_cycle.json was saved every 10 cycles and not at the kill: 3D counters are at cycles
   50/160 (answers checker's mixed-time point). Settled bulk (cycles 20+, blocks of 10, D0283):
   test layers within 2% (max zcm +1.5%, 3.1 SE, f*0.3 s2); 3D (3 blocks) zcm +1.6% (4.3 SE),
   KE +5.3% (3.4 SE) under linear.
5. E0268 (Hatteras **168077**, submitted 11:58Z Dec 4, 24 h limit, 10 CPUs) — second interim read
   at 00:07Z Dec 5, `evidence/E0268-interim-2.json` (reader tools/l0028_e0268_mirror_read.py on
   method/collapse-count, 830c6c1): paper f* 0.3 s2 DONE 200 cycles, through two slow stretches
   (referee cycle 0 and 113; 5.17e9 + 4.67e9 events, 6.75 CPU h, 99.94% of events < 1e-8); linear
   same layer 3.96e6 events, 21 CPU s, none < 1e-8. 3D linear cycle 162 (12.0 CPU h, 1.30e10 ev),
   3D paper cycle 52 (12.1 CPU h, 6.7e9 ev), both ~99% < 1e-8. Use counters "now", not last row.
   Referee cycles count from 0; the line's prose counts from 1. First read at 18:13Z,
   `evidence/E0268-interim.json`:
   - linear: all three 2D test layers 200 cycles; depth 10 overlap stop in cycle 9 (2.2e9 events);
     3D running (cycle 112 at 6.4 CPU h, billions of collisions < 1e-8).
   - paper: f* 0.4 s1 200 cycles; f* 0.3 s1 time froze in cycle 96; depth 10 overlap stop in cycle
     3 (4.4e9 events); f* 0.3 s2 running (cycle 113); 3D running (cycle 38 — will NOT finish 200
     in 24 h; ends at the Slurm limit ~11:58Z Dec 5).
   - per_cycle.json of the 3D paper run lags its summary (rows 30, cpu_now 68 s) — check why.
   - quantities.npz are not in the mirror: `program fetch` the artifact after the job ends, then
     `tools/l0028_e0266_summary.py` (collapse-count branch) on it for the bulk comparison.
6. E0267 (`evidence/E0267-results.json`, A0960): nudge. Lone ball settles at 0.93-0.99 of u* ~ 4e-6;
   stalled pairs at ~8-9e-8, ~1e7 plate events per time unit; runs stop at the cycle end 7.45,
   BEFORE lift-off 8.07 (say so; checker).

## Code

- `method/collapse` (worktree `~/Projects/experiments/sequel-data/worktrees/collapse`): tools
  `l0028_two_ref.py` (`--alpha`, lowest speeds, lift-off stop), `l0028_pair_start.py`,
  `l0028_oblique_ref.py` (--mu, --mu-pair, --mu-plate; stops at lift-off when no collision is left), `l0028_e0269_summary.py`, `l0028_e0271_summary.py`, `l0028_nudge_settle.py`, `l0028_e0265_e0267_summary.py`,
  `l0028_evidence.py`, plus the earlier tools.
- `method/collapse-count` (worktree `.../worktrees/collapse-count`, from main 5d14505): main's
  engine + counters of plate/pair collisions below 1e-4, 1e-6, 1e-8 (count only; reproduces
  main's event count); `tools/l0028_law_run.py` (referee long-contact with `--alpha`),
  `l0028_first_diff.py`, `l0028_e0266_summary.py`, `l0028_e0266_hatteras.sh`, `l0028_e0268_mirror_read.py`,
  `l0028_e0268_final.py` (final collector + settled bulk), `l0028_e0275_resume.sh` (resume from A0987),
  `l0028_e0275_progress_read.py` (first read), `l0028_e0275_stretch_ends.py` (stretch starts/ends, trends).
- `method/nudge` worktree at `.../worktrees/nudge` (16f3334), used as an engine only.

## How to run

    D=~/Projects/experiments/sequel-data; PY=~/Projects/experiments/sequel.L0028/.venv/bin/python
    cd $D/worktrees/collapse; export PYTHONPATH=. NUMBA_CACHE_DIR=$D/tmp/L0028/nc
    $PY tools/l0028_two_ref.py --alpha 1 [--single] --t0 6.67 --s1 1e-5 [--h1 .. --h2 .. --s2=..] --e-stop 1e-30 --out o.json
    $PY tools/l0028_oblique_ref.py --engine ~/Projects/experiments/sequel.L0028 --state $D/runs/E0254/state_piston_t7.237.npz --balls 5,12 --alpha 1 --out o.json
    PYTHONPATH= $PY tools/l0028_nudge_settle.py --engine $D/worktrees/nudge --hist $D/runs/E0254/hist_piston_v0_f0.3_s2_b5.json --start-index 2694 --out o.json
    cd $D/worktrees/collapse-count; $PY tools/l0028_law_run.py --alpha 1 --referee ~/Projects/experiments/sequel.L0028/referee -- --engine $PWD --dim 2 --gamma 2 --fstar 0.3 --N 100 --L 20 --seed 1 --cycles 200 --outdir X
    Always pass --max-events 3000000 to the oblique reference (default 300M = ~17 min).
    Cost: oblique reference ~3.5 us/event; nudge pair to cycle end ~2 M events.
    This worker: 2 CPUs (cgroup quota). Run at most 2-3 processes; wall time = CPU time / share.
    Never match processes by a pattern your own shell's command line also contains (killed own shell).

## Jobs in flight

- None. Hatteras 168263 (E0275) COMPLETED 19:20Z Dec 8, collected (A1043, outcome written).

## Next

- Three-ball calculation: the cut-out with the top ball's second support, does the plate-friction
  collapse persist (then say so to Chris: the finding so far is for two-ball cut-outs only).
- Impulse balance for the per-pair-collision ratio (~0.96) with plate friction.
- Then the fix: capture (lasting contact) where the model collapses.
- Commit tool changes before running them; write ledger timestamps from `date -u`.
- Run pytest with --basetemp under sequel-data/tmp/L0028.
