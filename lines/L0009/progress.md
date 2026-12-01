# L0009 Option four — progress

## Current state (after the Dec 1 20:53Z service run, summary sessions/2026-12-01-L0009-2.json)

THE STACK METHOD IS STOPPED (Chris, Dec 1 15:47, lines/L0009/instruction.md, last entry). Do not fix or
extend it. Its code stays on method/rest (tip 6c2750c, worktree sequel-data/worktrees/rest) as it is.
Chris will pause this line. Everything below this section is history of the stopped method.

Done in this run (all three items of the Dec 1 15:47 entry):
1. Close-out: line state rewritten (ledger/lines.jsonl); every open checker challenge withdrawn in the
   summary, none worked on. Chris: the opening-rule question no longer matters.
2. New line L0023 "Option four, rolling contacts" opened as PROPOSED (child of L0009). Files:
   lines/L0023/instruction.md (Chris's section, word for word), lines/L0023/pinned/current-algorithm.md
   (rules in order, general rolling equation, parameters, five cases the rules do not settle with
   proposed choices), lines/L0023/progress.md. Terms T0084 to T0087.
3. Branch method/roll from main, commit 00df6d6, worktree sequel-data/worktrees/roll. E0205, artifact
   A0783, evidence/E0205-results.json (lists what was copied and what was left). D0184 (what counts as
   stuck-ball code; a touch on a stuck ball frees it), D0185 (zero-gap plate booking on at any rest speed).
   - 35 stuck-ball tests pass, 74 frozen tests pass (rest speed zero), main's other tests 103 pass 1 skip.
   - Rest speed zero is NOT bit-identical to main (1.1e-16 at t = 0.1): zero-gap booking in the plate
     search. With main's plate search the overlap check stops at t = 0.41 (3.3e-15 inside the plate).
   - How to run tests there (the worktree's own `uv run` fails: its pyproject points at
     ../research-programs): cd <worktree> && NUMBA_CACHE_DIR=<sequel-data>/tmp/<dir> PYTHONPATH=.:tests
     <this line's worktree>/.venv/bin/python -m pytest -q -p no:cacheprovider --basetemp=<sequel-data>/tmp/pytest/x
     tests/test_rest_engine.py tests/test_rest.py tests/test_rest_kernel.py ; frozen: PYTHONPATH=. ... referee/tests

## What's next

- Nothing in this line. If started again without an instruction: check lines/L0009/instruction.md for a
  newer entry; otherwise write a short summary and stop. Do not work on the stack method.
- Questions waiting for Chris (in the summary): bit-identity with main at rest speed zero; three of the
  unsettled cases of the rolling-contact rules. They concern L0023's build.

## Jobs in flight

- None. No timers set by this run.

## Current state (after the Dec 1 06:33Z service run, summary sessions/2026-12-01-L0009.json)

Started by the leftover E0165 fallback timer (jobs 166498/166501/166503 were collected on Nov 30): nothing
to collect, no jobs, no code change (method/rest tip 6c2750c). Answered the checker's review
reviews/2026-11-30-L0009-5.json in part:
- Seed 1 stop = ROUND-OFF build-up, not equation drift: lines/L0009/scripts/s1_drift_decompose.py ->
  evidence/E0195/s1_drift_decomposition.json: 498 pieces, predicted change -1.3e-19, inside pieces -1.53e-14,
  joins -2.15e-14, max/piece 5.1e-15, max/join 6.4e-15, deepest -3.77e-14 vs threshold 1.65e-14.
- D0177: opening rule's velocity test runs only on pulling contacts (_settle/_settle_keep/_stack_span call
  _opens only on a negative push). Question to Chris restated: apply the rule as written or keep on plate.
- Line state updated: f* 0.4 stops on snap, seed 1 on round-off, seed 2 untraced; snap also in two side runs.

## What's next (checker challenges still open, do them at the next run)

1. Round-off per piece in held contact gaps, all three layers, growth with piece count; then a recorded
   decision: threshold scaling with pieces vs reset held gaps to zero at joins (numerics, not for Chris).
2. Trace seed 2's 6.6158 25-36 stop with TRACE_DT stepping like run_on (diag/pair_span_trace.py).
3. Count, at stack starts, listed contacts with positive push and gap velocity above _vtol, all three layers.
4. Start candidates: report counts from E0195 logs (s1 wall-off: 5 sphere-sphere + 1 plate offered, 4 touches;
   s1 both on: 1 sphere-sphere, 7 touches) and show one sphere-sphere offer's effect.
5. Replace the failing pinned-trajectory test (decision); report counts from the full test folder (159+1+1).
6. f* 0.4 replay near 5.30 with SEQ_HANDOFF_FIX=0 + audit: plate hand-off in past runs, old 41-42 overlap.
7. Chris's answer on the rule question. No Hatteras runs from time zero until Chris has seen results.

## Jobs in flight

- None. No timers set by this run.

## Current state (after the Dec 1 04:30Z service run, summary sessions/2026-11-30-L0009-5.json)

Chris's Nov 30 23:20 instruction (hand-off bug: check every handler, fix, test seed 1 two ways).
method/rest tip bbd8c23. Worktree ~/Projects/experiments/sequel-data/worktrees/rest.

BUILT:
- 7aef48e: _boundary_collision(k,t,'wall'|'plate'): _on_wall (fast) and _on_span_end 'plate' (not landed)
  carry out the hit at once with edmd.collide_wall (engine restitution/friction), counters
  handoff_done_wall/plate + handoff_log. Switches (attributes, run_on env): handoff_fix
  (SEQ_HANDOFF_FIX=0 -> old path with audit _handoff_note/_handoff_check: handoff_left_*,
  handoff_preempted_*), start_wall_candidates (SEQ_WALL_CAND=0). D0173.
- bbd8c23: _stack_span inner-pair vs plate/wall crossing in the same sample interval: both bisected,
  earlier wins (counters inner_ties, inner_ties_won). diag/pair_span_trace.py in.pkl t_end a b out.json
  [fix wallcand]: per span holding both spheres, per segment gap/rate/watch/min, + hand-back snaps.
- Method tests: 134 pass, 1 fails (the old pinned-trajectory test, unchanged).

AUDIT (evidence/E0194-results.json, evidence/E0194/past_runs_scan.json):
- hand-offs existed only at the wall (fast) and plate (not landed) span ends; all other handlers carry
  out their hit/touch at once (stack hit, inner pair, two stacks, rider build/fallback, side-by-side).
- seed 1 old path (E0194 s1_off): 32 wall hits left to the queue, 17 confirmed pre-empted by 92-94 builds.

RESULTS:
- E0194 (7aef48e): s1 fix on + wall contact off: wall cycle gone, then 93-94 3.07e-7 at 5.9074385 =
  the tie bug -> fixed. s1 both on, s2, f4: identical to E0192 (new path never ran).
- E0195 (bbd8c23): s1 fix on + wall off: stop 5.9074385252 83-93 4.6e-14 = HAND-BACK SNAP (93 had a plate
  contact but was 1.69e-11 above the plate; snapped down into 83). s1 both on: passed 5.9107 (old stop),
  see evidence/E0195-results.json for its end. s2: same stop 6.6157820 25-36 6.0e-12 (not traced; a tracer
  replay to 6.62 in one run_to stopped at 6.36598 on 54-60 4.3e-13, snap of 54 by -3.4e-10 after a fast
  54-61 hit). f4: same stop 5.3324387 20-29 3.1e-11 (snap 4.1e-9).
- Trajectories depend on run_to step boundaries (stack pause/restart at step ends): one-shot replay
  differs from run_on's 0.01 steps.

## What's next

1. Chris's answer on the lift (question in the summary): a contact with positive push whose gap
   grows with velocity beyond round-off at a stack start (left by the touch's tangential impulses).
   Default: nothing built; the snap stops all three layers.
2. No Hatteras runs until Chris has seen these results.

## Jobs in flight

- None (E0195 runs collected in this run). No Hatteras jobs.

## Current state (after the Nov 30 23:20Z service run, summary sessions/2026-11-30-L0009-4.json)

Chris's Nov 30 18:10 instruction (items 1-5). method/rest tip b24e6d7 (engine b2025b9 = ab878b3 + segment-start
pulls through the rule). Worktree ~/Projects/experiments/sequel-data/worktrees/rest.

BUILT (items 1-3):
- stack.py: contact label 'zero' (kept with zero push: no column/row; event value -gap_acc so it 'opens'
  when its gap acceleration reaches 0 from below); gap_acc, gap_rate, open_test(t,y,k) -> (vn, acc without k).
- sim.py: _vtol, _opens (rule: vn > 4eps*(speeds) or acc_without > 0 -> opens), _settle (stack starts;
  resets 'zero' to roll first), _settle_keep (in span, after roll events), open events in _stack_span go
  through the rule, integrate's start-check pulls too. _start_candidates (plate / wall / sphere pairs with
  |gap| <= overlap threshold, added rolling, touch if closing), _mark_opened (an opened contact is not
  re-added at the same instant). build_stack: two riders -> stack (2 plate contacts + side), touch over the
  stack; refused -> both handed back as riders (D0170). Decisions D0168-D0170. Terms T0079, T0080.
- Counters in stack_stats: open_tests, open_by_rule, zero_kept, zero_kept_span, start_candidates(_p/_w/_s),
  start_candidate_touches, side_built, open_rule_log (list, first 200). run_on's per-call 'moved' uses a
  fixed STATS list, so these only show in step/end 'stats' (or via diag/calls_probe.py).
- Method tests 134 pass, 1 fails (the old pinned-trajectory test, unchanged).

TRACES (unchanged engine, evidence/E0192/traces.json):
- item 1: 54/60 turned back by plate friction (60 slides on back-spin, -1.05; 54 +0.62 mean), not capture.
- item 3: seed 1 wall break: 92 into the wall at 0.01085 > v_rest (0.00985 from ordinary collisions after the
  80-83 break + 0.001 from 93's join touch); same-instant 92-94 rebuild pre-empts the wall collision.
- item 4: sphere 20 lift = tangential impulse at held rolling 20-14 (+3.81e-5) + normal 20-14 (-2.75e-5)
  + 20-29 (+3.0e-7); plate row no impulse.

E0192 (local, from E0182 checkpoints; evidence/E0192-results.json, interim; artifact A0670):
- acting: seed 1 first differs at the 92-94 build 5.904301844813112 (wall candidate + touch: 92's vx
  0.00985 -> 0); seed 2 at 54-60 6.364645596012374 (side_built); f* 0.4 identical over 55 calls.
- seed 1: overlap stop 5.910714750721651, 92-94 depth 5.0e-8 (35 CPU s). Join touch at 5.910619961800993
  (inner 93-94) set 94 so 92-94 closes at -5.3e-4 from ~zero gap; 92-94 had opened 1e-5 earlier by the rule
  (acc +4.99e-5); not a start candidate, not cut by the pair check in the span to the plate cut. OPEN: why.
- seed 2: to 6.5 completed (47 CPU s). Continuation s2b 6.50 -> 7.4535 RUNNING (pid 1853, cap 1200 s), past
  6.5885 at 6.59.
- f* 0.4: RUNNING (pid 1342, cap 1500 s, to 5.40).
- zero-push branch never ran (every tested contact opened). No sliding contact stopped within 1e-9 of any
  opened contact (pull lines).

## What's next

0. Collect E0192 (timer set, 35 min; program said "19:15 EST on Dec 1", check `program wake` if it did not
   fire): runs/E0192/f4 and s2b run_on.log end lines; record A0670 again (`program record`), remove
   active.jsonl entries, write the E0192 outcome (judged_by: how far / what stops / first difference / path
   counts / sliding within 1e-9).
1. Trace the seed 1 5.9107 overlap: from runs/E0192/s1/cur.pkl (t 5.91; replay to 5.92 reproduces exactly,
   35 CPU s): why the zero-gap closing 92-94 pair is not a start candidate (gap vs _gap_tol?) and why the
   span's pair check (_watch_from) does not cut it.
2. Chris must see results before any from-zero Hatteras runs.

## Jobs in flight

- Local pid 1342 (E0192 f* 0.4, runs/E0192/f4) and pid 1853 (E0192 seed 2 continuation, runs/E0192/s2b),
  started 23:35Z / 23:37Z, nice 10, CPU caps 1500 / 1200 s. Both in active.jsonl.
- No Hatteras jobs.


## Current state (after the Nov 30 19:02Z service run, summary sessions/2026-11-30-L0009-3.json)

Started by the service: E0182 seed 2 (hatteras 166786, A0616) ended. E0182 now has its OUTCOME
(supported by the registered test; stop kind as expected for 1 layer of 3). Engine unchanged (f9f31cf).
method/rest tip c3bf1e3: run_on.py stop label fix (54993f1), diag/runlog_bursts.py, diag/fallback_probe.py
and diag/plategap_probe.py (tip now the plategap commit).

- f* 0.4 (answers the checker): sphere 20's 4.135e-9 plate gap opened ALL AT ONCE in velocity at
  t 5.3320607055097, when sphere 8 hit 14 and the 7-sphere stack was rebuilt as 8: old stack had 20 at
  gap 3.9e-15, rel. vz 1.1e-15; new stack's start state gives it vz +1.094e-5 above the plate while its
  plate contact stays in the list ('slide'); integration holds acceleration, not velocity, so the gap
  grows linearly (1.094e-5 x 3.78e-4 = 4.134e-9 at the break). The hand-back only exposed it.
  evidence/E0182/trace/f4_plategap.json. Before that, gap at round-off whenever 20 has a plate contact.

- Seed 2: STALL (not cpu cap; log label wrong, fixed) at t 6.3648483: step 6.36->6.37 used the 3600 s
  step limit. Burst 2 = 1177468 fallback collisions of riders 54-60 from 6.3646456 (burst 1 407437,
  ended by itself). Replay (evidence/E0182/trace/s2_fallback.json): build_stack raises "both spheres
  riding: side-by-side stacks not built yet" every time; fallback collision restitution 0.9998, frees
  both; each recaptured by the plate (1 plate event + 1 capture each); closing speed x0.726 per cycle
  -> geometric collapse to round-off by call ~83-100, then ~1.1e-14 time per call.
- Seed 1 wall cycle: 32 cycles (57 stack pieces), overlap +1.0e-15 per cycle (corrected from "57").
- Ledger corrections made for the checker: E0181 correction in evidence/E0181-results.json (a second
  outcome record is refused by program check; final code only ran short
  continuations from older-build states), D0162 supersedes D0147 (per-gap threshold), E0182 outcome
  says engine f9f31cf (registration says ba96391).
- Still open from the checker (deferred): f* 0.4 41-42 overlap (E0181, old build) untraced; store-
  widening script and E0137 cost-rate correction.

## What's next

1. Chris to answer (questions in sessions/2026-11-30-L0009-3.json): side-by-side riders (build a
   two-rider stack vs keep fallback), wall-cut cycle, plate gap / hand-back at f* 0.4.
   No engine change before that. No jobs running.
2. Older: base-engine free-free/wall booking; the pinned-trajectory test (1 method test fails).

## Jobs in flight

- None (hatteras or local). No timers set.

## Earlier: state after the Nov 30 17:12Z run, summary sessions/2026-11-30-L0009-2.json)

Started by the service: E0182 jobs 166783 (seed 1, A0565) and 166788 (f* 0.4, A0575) ended.
Engine unchanged (method/rest f9f31cf); diag probes added on method/rest at 58d5a22:
scripts/rest_plate/diag/finish_probe.py, handback_probe.py. Evidence: evidence/E0182-results.json,
traces in evidence/E0182/trace/. E0182 has NO outcome yet (seed 2 still running).

- Seed 1: overlap stop t 5.904301844777537, pair 92-94 depth 1.7319e-14 (threshold 1.7317e-14),
  168 CPU s. Creeping wall cycle: 92 at the right wall (gap 2.8e-15), stack 92-94(+93) built, span
  cut at the wall 1.63e-13 later, broken, rebuilt; 57 spans, 90 calls; overlap rises ~1.1e-15/cycle
  from -1.47e-14. Not caught by the same-instant loop detector (time advances).
- f* 0.4: overlap stop t 5.33243872337518, pair 20-29 depth 3.097e-11, 581 CPU s. Last call
  _on_stack_hit 30-37 broke the 8-sphere stack. Stack state at te has 20-29 apart (2.79e-14);
  _stack_break -> _hand_back(20, on_plate=True) snaps z down 4.135e-9 (20 was ABOVE the plate
  although it has a plate contact in the stack) -> 3.1e-11 into 29. Open: why 20 is 4e-9 off the
  plate inside the stack (contact about to open? plate constraint drift?).
- Seed 2 (166786, RUNNING): 54-60 side-by-side riders -> _on_stack_event ValueError -> ordinary
  collision fallback, repeated every ~1.1e-14 in time. Burst 1 t 6.33055-6.33103, 407437 calls,
  ended by itself after ~403 CPU s; burst 2 from 6.364646, 487144 calls at mirror 17:08Z (1823 CPU s).
  Left running (Chris set the 24 h cap).
- Pull lines: 6 (seed 1) + 112 (f* 0.4), none with a sliding contact stopping within 1e-9.
- Book counts seed 1: 1402 / 0 / 163 / 11; f* 0.4: 4390 / 1 / 202 / 13 (before / at contact by
  velocity / by acceleration / opening stepped).

## What's next

0. Collect seed 2 (job end restarts the line; fallback timer 480 min set at 16:43Z). Then write
   E0182 outcome (judged_by items all in evidence/E0182-results.json).
1. Chris to answer (questions in sessions/2026-11-30-L0009-2.json): wall-cut cycle, hand-back
   snap, rider-rider repeated collisions. No engine change before that.
2. Older: trace f* 0.4 41-42 (E0181, maybe the same hand-back snap); Chris's answers on base-engine
   free-free/wall booking and the pinned-trajectory test.

## Jobs in flight

- Hatteras 166786 (seed 2, E0182), submitted 16:35Z, Slurm 30 h, run_on.py new:2:0.3 200 0.01 86400
  out/run 3600 300. Mirror: sequel-data/mirror/E0182/hatteras-166786/out/run/run_on.log (large, 160 MB).
- No local jobs.


## Earlier: state after the Nov 30 16:03Z run, summary sessions/2026-11-30-L0009.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip f9f31cf.**
Chris's Nov 30 08:53 instruction (zero-gap booking everywhere, no negative start gaps, round-off
overlap check, local t=1 runs, then three layers from zero on Hatteras, 24 h CPU cap) is BUILT:
- edmd.py: P layout NP_FLOAT=28: P_OVL=18 (= 4 eps; threshold per gap = P_OVL x max magnitude:
  coords, contact distance, speed*t, plate A om t, ballistic step terms), P_BK=19..22 booking-path
  counters (before contact / at contact by velocity / by acceleration / opening stepped on),
  P_OVR=23..27 overlap report (kind 1 pair 2 plate 3 wall, i, j, depth, t). first_contact_any:
  book at 0 <= hv <= 1e-13 closing; at contact (hv < 0, or hv within floor with |dd| <= 1e-13)
  judged by dd, then acceleration (dd 1e-10 later). Rider searches (rest_kernel) same, statuses
  0/5/6 and 3 = overlap; edmd.rider_status maps/counts. plate_gap_root returns a time with gap >= 0
  (plate_nonneg). Free-free and free-wall booking of the base engine UNCHANGED (question to Chris).
- sim.py: OverlapStop(report); Simulation._set_ovl() (also widens old pickles' P),
  book_counts(), overlap_scan(t), _overlap_stop(t); run_to scans after EVERY handler call and
  sets self.last_call. Span checks: no poff / wall off / pair off / D0104 floor; _watch_from
  judges a gap <= 0 at a piece start by rate (closing -> cut at once; opening -> watched from first
  sample >= 0, or from first sample where it closes again while < 0). Wall vs plate crossing in
  the same sample interval: earlier bisected crossing wins (stat wall_plate_ties).
  _note_pull/_note_roll: every pulling contact dropped at a stack start logged with labels/slips,
  and sliding contacts stopping within 1e-9 after it (run_on writes {"kind":"pull"} lines).
- Scripts: run_on.py logs 'book', 'pull' lines, stops 'overlap' with report; diag/overlap_load.py
  (saved state -> scan + run); diag/span_trace.py (spans holding given spheres). book0_probe.py
  removed (trial is now the code).
- Method tests: 134 pass, 1 fails: test_a_slow_touch_on_a_rider_hands_a_stack_to_python pins the
  old first stack event (92-94 near 5.83; now 75-79). Left unchanged (question to Chris).
  Command: PYTHONPATH=. python -m pytest -q -p no:cacheprovider --basetemp=$D/tmp/pytest
  tests/test_rest.py tests/test_rest_engine.py tests/test_rest_kernel.py tests/test_stack.py
  tests/test_plate_root.py tests/test_edmd.py tests/test_planar.py  (~60 s)
- No caffeinate on this machine: launch local jobs with setsid nohup nice -n 10.
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`; ALWAYS a CPU cap.

Results this run:
- E0165 collected (falsified): old booking let single overlaps grow over restarts to ~1e-12
  (f* 0.4 pair 80-83 5e-14 -> 1.16e-12 over 123; saved stretch pair 30-34 -> 1.78e-13; seed 2
  54-60 9.5e-12). evidence/E0165-results.json.
- E0181 (supported): saved states stopped at once (86-94 4.95e-14, 30-34 5.17e-14, 22-26 5.08e-14).
  To t=1 nothing happens (no stacks before 4.9). To 6.5 found: seed 1 wall 92 8.1e-7 at 5.935976
  (wall/plate tie, fixed), seed 1 loop 79-80 at 5.9476019 (zero-gap re-booking, fixed), seed 2 wall
  4.2e-15 (threshold term, fixed), f* 0.4 pair 41-42 2.1e-12 at 5.302676 (UNTRACED, gone after
  fixes; first local run's checkpoint: runs/E0181/far_f04/prev.pkl at 5.29, built with ba96391).
  Final code: seed 2 completes 6.5; seed 1 5.9544, f* 0.4 5.3031 at local caps, no stop.

## What's next

0. Collect E0182 (job ends restart the line; fallback timer set 480 min): per layer how far,
   stopped_by, 'book' counters and stats (span_at_contact_*, wall_plate_ties), overlap report
   traced (diag/span_trace.py from the job's cur.pkl via program fetch), loop sequence, 'pull'
   lines (sliding_stopped_within_1e9). Write E0182 outcome + evidence.
1. Trace the f* 0.4 41-42 overlap (above). Compare crossing times between inner-pair, wall,
   plate and cell checks generally (only wall vs plate fixed).
2. Chris's answers: base-engine free-free/wall booking; the pinned-trajectory test.

## Jobs in flight

- Hatteras 166783 (seed 1), 166786 (seed 2), 166788 (f* 0.4), E0182, submitted 16:33-16:36Z,
  Slurm 30 h, run_on.py new:SEED:FSTAR 200 0.01 86400 out/run 3600 300; outputs out/run/run_on.log,
  cur.pkl, prev.pkl. Mirror: sequel-data/mirror/E0182/hatteras-<job>/out/run/run_on.log.
- No local jobs (active.jsonl empty).


## Current state (after the Nov 30 04:33Z run, summary sessions/2026-11-29-L0009-6.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`.** Engine
physics unchanged for every existing run; new this run:
- `granular/edmd.py`: E0166 trial "zero-gap booking" (T0064, D0129) in `first_contact_any`, OFF unless
  the parameter vector is extended past NP_FLOAT=18 and `P[P_BOOK0=18] > 0`; P[19..22] count paths
  (booked before contact / overlapped closing by velocity / by acceleration / stepped past opening).
- `diag/join_collide.py snap.pkl out.json cap [skip]` (E0164): pair as an ordinary collision
  (collide_pp + each part's touch projection, repeated until no approach) and code state, to 1e-5.
- `diag/overlap_watch.py <run_on args>` (E0165): run_on.py with class hooks; writes out/overlap.json.
- `diag/book0_probe.py snap.pkl out.json cap flag max_calls [loop_n]` (E0166): trial on/off from a
  pickle; stops cleanly at the CPU cap (SIGXCPU caught).
- Method tests 57 pass (130 s, machine loaded); referee tests 74 pass.
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`; ALWAYS a CPU cap.
- `program` commands (fetch, record) EMPTY tmp/fetch: copy a fetched pickle to tmp/pk/ before
  starting background jobs on it (lost one f* 0.4 run to this).
- Do not run `program jobs` while other lines' jobs are ending if avoidable (blocker B0010).

Results this run (Chris's Nov 29 23:09 instruction, six items):
1. E0164: at seed 1 / f* 0.4 the pull is right; without the join the pair separates, stays
   apart to 1e-5 (seed 1 needs 26 rounds of collision + stack correction to settle).
2. Touches booked at hv in (-1e-13, -0.5e-13], in practice near -1e-13 (steps land at the full floor).
3. E0165 on Hatteras, NOT YET COLLECTED: jobs 166498 (seed 1), 166501 (f* 0.4), 166503 (seed 2):
   part seg (last saved state to the loop, cap 1 h) then part zero (from t=0 with today's engine,
   cap 24 h). Outputs out/seg/overlap.json, out/zero/overlap.json (+ run_on.log).
4. Rules table in the pinned file (from code + decisions).
5. E0166: seed 1 loop gone (reaches 5.93), seed 2 still loops (closing by acceleration: the rider
   slides on its 1e-10 slip), f* 0.4: see evidence/E0166-results.json.
6. Proposal written in the pinned file; nothing built beyond the switched-off trial.

## What's next

0. Read Chris's reply to items 1-6 (pinned file). Default if none: wait (Chris said do not build).
1. Collect E0165 (job ends restart the line; timer set as fallback): per layer and part, deepest
   pair/plate/wall overlap, booking histogram, negative start gaps and per-pair series; write
   evidence/E0165-results.json, add the numbers to the pinned file's item 3.

## Jobs in flight

- Hatteras 166498, 166501, 166503 (E0165), submitted 04:42-04:44Z, Slurm limit 30 h.
- No local jobs (active.jsonl has no L0009 entries).

## Current state (after the Nov 30 01:05Z run, summary sessions/2026-11-29-L0009-5.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip 44cc876
(engine code unchanged since 74624b3; 44cc876 adds `diag/join_seq.py`).**
- Chris's line instruction of Nov 29 20:03 (exact sequence at the three join loops, NO fix before
  the sequences) is answered: `lines/L0009/pinned/join-loop-sequences.md`. No fix built.
- `diag/join_seq.py snap.pkl out.json cpu_cap [skip]`: at the first stack start whose
  consistent_modes finds a pulling contact (skip passes over earlier ones): touch, contacts with
  slip / label / rule, N under chosen labels and other labellings, pair motion after the drop
  (evolve of the kept set), and the kernel's own view (body_state hv, dd at 0, 1e-14, 1e-12;
  first_contact_any). ~10-60 CPU s per loop. f* 0.4 needs skip 1 (first start is the 22-25 join).
- Loop pickles (local copies were in tmp/fetch, removed): `program fetch A0246:out/loop.pkl`
  (seed 1), `A0247:out/loop.pkl` (f* 0.4), `A0248:out/loop.pkl` (seed 2). All three loop locally.
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`; ALWAYS a CPU cap.
- Method tests: only the rest files, basetemp in sequel-data (see older state below), 57 pass.

Results this run:
- E0140 (supported): job 166302, f* 0.4 run on from A0241 looped at 5.370815348342263 (14-20,
  330 calls, 1550 CPU s).
- E0142 (supported): pickles at all three loop instants; local replay loops 12/12 calls. Seed 1's
  run on (166304) looped again at 5.92284941094384. Correction: seed 2's rider is 25, 27 in stack.
- E0143 (falsified as registered: Nov 28 sequence only for seed 2):
  - seed 1 / f* 0.4: new contact slides on a REAL slip (0.0425 / 0.0178), N -0.111 / -0.143; pair
    opens (acc +0.114 / +0.062, no label change to 1e-6). Kernel: hv -9.5e-14 / -8.8e-14 (< -5e-14)
    and dd -1.2e-17 / -4.4e-16 at the restart (round-off left by the touch projection) ->
    first_contact_any returns (0, contact). dd > 0 already 1e-14 later.
  - seed 2: 27-on-22 sliding at 4.2e-9 (> SLIP_HOLD) -> new contact N -0.069; with 27-22 rolling
    +0.76. Pair opens (+0.099) until 27-22 rolls at 6.588484910409646 (+1.09e-9), then -0.73.
    25 is handed back as RIDER; ride_setup slides on its 1.0e-10 plate slip (un > 0 -> sliding
    until RP_TROLL): kernel dd -2.3e-16, -1.25e-14 (1e-14), -1.0e-12 (1e-12) -> touch at once.

## What's next

0. Read Chris's reply. Default (asked in the summary): build on method/rest
   - fix 1: after a pull-drop split, the dropped pair's touch is measured from its restart gap
     (offset as D0100/D0113, applied between the two parts / part and rider / part and free), or
     at least no zero-delay touch for a round-off approach. Where in code: first_contact_any's
     `hv <= -0.5*RIDER_GAP_TOL and dd < 0` return, or an offset table for cross-stack pairs.
   - fix 2: `_hand_back` to a rider with plate slip <= SLIP_ROLL starts the ride rolling (slip
     zeroed, as the stack's slip floor), so rider and stack agree.
   - Show each acts on the three pickles (where the first call differs; how often the path ran),
     method tests, then rerun the three layers on Hatteras from the pickles / last states.
1. Open to Chris: cost (25,000 CPU s/unit at f* 0.4); D0105-D0109.

## Jobs in flight

None. No local jobs (active.jsonl has no L0009 entries). No timer set (waiting for Chris).

## Current state (after the Nov 29 23:42Z run, summary sessions/2026-11-29-L0009-4.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip 115b903
(engine code 74624b3).**
- 74624b3 = D0113: plate check of a stack span measured from a negative start gap
  (`poff` in `_stack_span`), as walls (D0098) and inner pairs (D0100). Fixed seed 2's plate loop.
- 74624b3 = D0114: `_ensure_store(nb)` widens SEGF (copy, width doubles), `_free_slot` doubles
  slots when full; the two-stack join no longer checks size. STACK_MAXB 16 / STACK_SLOTS 8 are
  only starting sizes. Counter `store_grown`.
- 98c8896: `diag/roll_work.py` fixed (segment modes while rebuilding states; per-segment check
  `max_seg_err`). Now agrees with the booked column to 1e-10 rel.
- e600a70: `diag/loop_probe.py snap.pkl n_calls cpu_cap` (per handler call: counters, refused
  starts with reason, contact set given to `_start_kept`).
- 115b903: run_on.py widens an old store via `_ensure_store` (safe mid-span); `snap_at.py`
  takes optional dt (steps as run_on.py does; NEEDED to reach a loop many steps in).
- Method tests: run ONLY the rest files with a basetemp inside sequel-data (full suite hangs in
  main's slow reference tests and writes pytest temp outside the program):
  `PYTHONPATH=. python -m pytest -q -p no:cacheprovider --basetemp=$D/tmp/pytest tests/test_rest.py
  tests/test_rest_engine.py tests/test_rest_kernel.py tests/test_stack.py` -> 57 pass, 19 s.
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`; ALWAYS a CPU cap.
- No pkill/ps here: find pids through /proc/*/cmdline, and don't match your own shell.

Results this run:
- E0137 (falsified): f* 0.4 5.31 -> 5.37 on Hatteras (mean 24,950 CPU s / unit time; the ledger
  outcome text says ~22,000, wrong, corrected in evidence), loop at 5.370815348342263 (14-20 stack
  touch, join dropped). Largest stack 15.
- E0138 (supported): seed 2 replay from A0240 passes 6.3462809871 (call 12 after 6.34 differs:
  no plate cut), reaches 6.40 in 23 CPU s. Store widening mid-run bit-identical.
- E0139 (falsified): seed 2 Hatteras 6.34 -> 6.58 (285 CPU s / unit), then loop at
  6.588484909318842: free 27 joins stack with 25, contact pulls, join_dropped, 300 calls.
- E0140 (partial): Hatteras loop probes. Seed 1 at 5.92284941094384: 5-sphere two-stack join
  [84,93,92,94,86], contact 6 (93-94) pulls N=-0.110757, start_kept -> parts 2 + 3 restart, same
  touch again (9 identical calls). f* 0.4 at 5.370815348342263: 8-sphere join, contact 7/8 pulls
  N=-0.14256, parts 5 + 3. Locally (A0241 -> 5.3708153554960525) the same refusal and N, but the
  next event is later: round-off decides the re-touch. Seed 1's run_on part failed (store check;
  fixed in 115b903). Job 166302 (f* 0.4 run_on) still running -> outcome next run.
- E0141 (supported): probe fixed; rolling friction work <= ~1e-13 per booking (E0136's
  "ten thousand times below" withdrawn). Rolling slip 3.7e-9 at f* 0.4 (> SLIP_HOLD 1e-9).

- Commits of this run on line/L0009 were rewritten (filter-branch) to fix six ledger records'
  fields; job records cite old code commits: E0139 26ac10e = e2477cd, E0140 b5cb527 = 77041f4,
  E0142 3431182 = 48159dc (same content but ledger fields). AVOID: write records to schema first
  (decisions: 'rationale', no line_id; outcomes: no 'artifacts' field, cite A-ids in text).

## What's next

0. Collect E0140 job 166302 (f* 0.4 run_on; expect a loop stop at 5.3708) and E0142 jobs
   166304 (seed 1: snap + probe + run_on, cap 20 h), 166305 (f* 0.4 snap), 166306 (seed 2 snap,
   dt 0.01 from 6.34). Each leaves out/loop.pkl (Hatteras state just before the loop):
   `program fetch A0xxx:out/loop.pkl`, then locally
   `diag/loop_probe.py loop.pkl 6 300` — does it loop here? Write E0142's outcome.
1. At the loop: after the pulling contact is dropped and parts restart, what is the pair's gap
   (overlap vs the search floor 1e-13 squared distance) and relative normal velocity and
   acceleration of the separate parts? If the separate parts accelerate INTO each other while the
   joined stack says the contact pulls -> inconsistent contact choice (sliding friction) ->
   complementarity solve over all contacts at a start (asked Chris; default build it). If overlap
   below the floor -> start-gap rule for the pair after the split.
2. Then rerun all three layers on Hatteras from their last states (A0241 5.37, A0244 seed 2,
   seed 1 from E0142's run).
3. Open to Chris: fix choice for the join loop; cost (25,000 CPU s/unit at f* 0.4); D0105-D0109.

## Jobs in flight

- Hatteras 166302 (E0140, f* 0.4: probe done, run_on from A0241 5.37, cap 90000 s).
- Hatteras 166304, 166305, 166306 (E0142: pickles at the three join loops; 166304 then runs seed 1
  on, cap 72000 s). Job ends restart this line; a fallback timer is set (240 min).
- No local jobs (active.jsonl has no L0009 entries).

## Older state (after the Nov 29 07:55Z timer run, summary sessions/2026-11-29-L0009-3.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip f52dada.**
- 54f6b10 = D0112: `sim.STACK_MAXB = 16` (was 8; segment store 32 MB). Also D0111 (Coulomb-time
  test back to rel 1e-9) and the D0108 comment fix (names SLIP_HOLD). Engine physics unchanged
  from 604866a.
- `scripts/rest_plate/run_on.py in.pkl|new:SEED:FSTAR t_abs_end dt cap out_dir [step_cap [loop_n]]`:
  cycle-aware (end_cycle at T), log `out_dir/run_on.log` (JSON lines; .log so the Hatteras mirror
  fetches it), keeps `cur.pkl` (last step end) and `prev.pkl`, stops on CPU cap, per-step cap
  ('stall'), or > loop_n calls at one event time ('same-instant loop', f52dada; acted on seed 2's
  replay). Resizes an old pickle's store at load (D0112).
- `scripts/rest_plate/diag/roll_work.py`: rolling/sliding friction work per stack booking
  (wraps _stack_finish, Simpson per segment). ITS CHECK FAILS: total misses the booked friction
  column by 1-2.5%, one sign, concentrated in some bookings. Fix before trusting: compare per
  recorded segment (yk[-1] differences) to find which segments disagree.
- Method tests: the full suite did not finish inside a 600 s timeout this run (machine slow; 44%
  passed, no failure seen); the changed Coulomb-time test passes. Run the suite with a longer
  timeout next time (background).
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`; ALWAYS a CPU cap.
- f* 0.4's cycle ends at T = 5.5902 (not 7.4536, which is f* 0.3's).

Results this run:
- E0135 (falsified), Hatteras, engine 4e7559d: f* 0.4 (job 166150, A0238) 5.30 at 137.9 CPU s,
  5.31 at 160.7 s, error 'stack of 9 spheres (store holds 8)' at 5.3145689 (hit 60-61). Seed 1
  (166149, A0239): no step; same-instant loop at 5.92284941094384 (hit 93-94,
  stacks_join_dropped + pull_dropped each call, ~1 CPU s per call); local runs passed this instant
  (Hatteras round-off path). Seed 2 (166151, A0240), fresh from t=0: 6.34 at 108.8 CPU s, then
  same-instant loop at 6.3462809870677: _on_stack_event 54-60 builds a 2-stack, plate cut at the
  span's start (sim.py ~l.645: cut = tk, qb 0), _on_span_end breaks it, repeat. Both cancelled.
- Local test of D0112 from A0238 cur.pkl (5.31): 9-sphere stack at 5.3164 (60-61), 5.32 completed at
  109 CPU s. Local path differs from Hatteras's at call 4 (event time 5e-14 apart).
- Local replay of seed 2's loop from A0240 out/run/cur.pkl (6.34): same instant, 9.4 CPU s, loop
  detector stops it at 312 calls. Fetch with `program fetch A0240:out/run/cur.pkl`.
- E0136 (inconclusive): rolling friction work net +4.6e-14 (seed 1) / -8.8e-14 (f* 0.4), positive
  part 1.2e-13 / 8.2e-14, largest booking +7.7e-14; probe check fails (see above).
- Checker point 2 answered: A0234 re-recorded (manifest A0234-3), evidence/E0132-addendum.json.
- Registration timestamps: D0110, D0111, E0135, E0136 carry "at" 08:12-08:15Z written by hand; the
  true time is their commit, 661577f at 08:05:00Z (before any of their data).

## What's next

0. Collect E0137 (Hatteras job 166153, f* 0.4 from 5.31 with the 16-sphere store, run_on.py
   f52dada, caps 28 h / step 3600 s / loop 300): did it pass 5.5902? CPU per unit time.
1. Seed 2's loop at 6.3462809871 (replay from A0240 cur.pkl, 9 s): why is the plate cut at the
   new span's first instant (the non-plate sphere 54 is already at the plate?) -> count it as a
   plate contact at the build, or apply the round-off rule (D0092/D0102) to a plate cut at t0.
2. Seed 1's loop at 5.92284941 on Hatteras (stack hit 93-94, join refused, pull dropped): needs a
   Hatteras state (rerun with snap at 5.9228 there) or a local path that reaches it.
3. Fix roll_work.py's check, then answer the checker's energy question (sign of integrated
   rolling friction work per stack).
4. Open to Chris: D0105, D0106, slip floor D0107-D0109, store size D0112.

## Jobs in flight

- Hatteras job 166153, E0137 (f* 0.4 from A0238 out/run/cur.pkl at 5.31, engine f52dada), submitted
  08:17Z, Slurm limit 30 h, CPU cap 28 h. Expected: ~8,000 CPU s per unit time, so 5.59 in ~40-60
  min unless it stalls. Mirror: sequel-data/mirror/E0137/hatteras-166153/out/run/run_on.log.
- No local jobs (active.jsonl has no L0009 entries). Timer set to restart L0009 in ~120 min.

## Older state (after the Nov 29 06:14Z timer run, summary sessions/2026-11-29-L0009-2.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip 604866a.**
- dddac61 = D0107: `stack.SLIP_ROLL = 1e-10`. A sliding contact's event value is
  min(slip . sref, |slip| - SLIP_ROLL), so its 'roll' event fires when the slip falls to the
  floor; below SLIP_ROLL a sliding contact's friction follows its hint (was SLIP0 1e-13).
  `consistent_modes(t, y, rolled=k)` skips the slip test for the just-rolled contact (sim.py
  `_stack_span` and `evolve` pass it). Counters `floor_rolled`, `floor_slip_max` (roll events
  that leave slip > SLIP0). Coulomb-time test loosened to the 1e-10 residual.
- 12b4023 = D0108: consistent_modes slip test at SLIP_ROLL (was SLIP0).
- 604866a = D0109: `SLIP_HOLD = 1e-9` (integrate's start tolerance, named): consistent_modes
  slip test and held-drift count use it. Hysteresis: stop at 1e-10, slip again above 1e-9.
- Scripts (e01c2f1): `diag/collapse_probe.py snap.pkl out.jsonl cap t_stop [h_small n_log t_from]`
  (every trial step below h_small after t_from: modes, slips, N, friction ratio, event
  values); `diag/steps_probe.py` takes an optional t_stop (f04_step.pkl has none).
- Method tests 57 pass at 604866a. RUN PYTHON WITH
  `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`; ALWAYS give a CPU cap.
- No `ps` here: read /proc/<pid>/stat (fields 14+15 = CPU ticks); finished jobs stay zombies.

Results this run:
- Checker (Nov 29 05:07Z review): the slip circles at ~5e-12, never crosses zero, so the
  planned 'sign change on rejected steps' fix would not fire. Taken: D0107 floor instead.
  The checker's out-of-plane point: the layer is planar (all y = 0.5263, vy = 0 at start), but
  inside the stack vy, wx, wz grow from 1e-24 to ~1e-13 near zero slip (round-off amplified).
- E0132 (D0107, falsified on completion): acted (roll event at 5.928664226077734, the E0131
  collapse instant); seed 1 reached 5.9249018811 then stuck; f* 0.4 stuck at 5.2948472555
  (a floor-rolled contact re-slipped by the 1e-13 slip test -> D0108).
- E0133 (D0108, falsified on f* 0.4): seed 1 completes 5.93 (143 s); f* 0.4 stuck at
  5.2951862987 (two contacts at 1.0e-10 + round-off sent each other sliding -> D0109).
- E0134 (D0109, supported): seed 1 completes 5.92 -> 5.93 in 105.6 CPU s; f* 0.4 completes
  5.29 -> 5.30 in 134.3 CPU s. floor_rolled 48 / 91; touch_max_gain 7.1e-17 / 1.4e-15.

## What's next

0. Run on: seed 1 from 5.92 (A0232 snap.pkl, t_stop 5.93) on to 6.0 and beyond; f* 0.4 from
   runs/E0129/f04_step.pkl (5.29) on; seed 2 from its last state (E0116, older code; may need
   regenerating). Pass an out.pkl to trace_live so step-end pickles are kept (this run kept
   none: the 5.93 / 5.30 states must be regenerated, ~2 min CPU each). Record CPU per unit of
   simulated time; trace the first new stall with collapse_probe.py.
1. Is D0103 still needed? Singular force matrices (E0117). Residual-slip removal by impulse at
   the floor roll (exact rolling) if the 1e-10 residual ever matters.
2. Open to Chris: D0105 (join stacks), D0106 (held contacts stick through a touch), the slip
   floor (D0107-D0109); immovable bounce between v_rest and v_wake.

## Jobs in flight

None (all E0132-E0134 processes ended; active.jsonl has no L0009 entries). Snapshots kept:
runs/E0130 (A0232), runs/E0129 (A0231), E0128, E0125, E0121, E0119, E0118, E0114.
Data this run: runs/E0132 (A0234), E0133 (A0235), E0134 (A0236): logs only.

## Older state (after the Nov 29 05:07Z timer run, summary sessions/2026-11-29-L0009.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip 0081a6d
(code 20a39a8).**
- 20a39a8 = D0106: `Simulation._touch_projection(st, x, v, t, w=None)`; when w is given and st
  has held rolling contacts (st.held, D0101) it calls `_touch_projection_held`: normal rows
  (inequalities, active set) plus two tangential rows per held rolling contact (equalities, no
  Coulomb bound), over velocities AND spins, kinetic-energy metric (I = K m r^2). All four
  callers (free-sphere join, two-stack join D0105, `_on_wall`, `_on_inner`) pass spins, book
  rotational KE in the touch (`Simulation._ke`) and write `self.W`. Counter `held_projected`.
  Without held rolling contacts the old projection runs unchanged. Method tests 57 pass.
- Scripts: `diag/diag7.py` (instrumented stack starts: slips before/after the projection, held,
  modes, pushes, friction ratios, refusal), `diag/steps_probe.py` (every 500th DP step's t, h;
  each integrate call; contact state at steps 300-303, 600; SIGPROF cap). trace_live logs
  `held_projected`.
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python`.
- ALWAYS give diagnostics a CPU cap (SIGPROF): a diag7 rerun without one hung 10 min and was
  killed by the tool limit.

Results this run:
- E0130 (supported): seed 1's refused side-wall start (5.921597447285, E0129 call 37): refused
  entries [1, 3, 9] = contacts 0, 1, 4 = exactly the held rolling ones; slip 1e-16 before the
  touch projection, 1.78e-8 / 1.77e-8 / 3.60e-8 after (normal impulses, max dv 3.6e-8).
- E0131 (D0106, falsified): acted (seed 1 call accepted, held_projected 1; f* 0.4 differs from
  E0129 at its call 1, held_projected 8, no new refusals) but both stall in ONE handler call:
  seed 1 the whole 700 s cap (event time stays 5.921597447), f* 0.4 reaches 5.293388 at 43 s
  then 656 s in one stack-hit call (58-69). Probe on seed 1: first integrate 5.9215974 ->
  5.9272922 (179 steps, 5.1 s, ends contact 5 'roll'), second integrate collapses near
  5.928664226: contact 3 (body 3 on body 2, sliding at the friction limit) slip 4.7e-8 -> 4.3e-12
  while h falls to 1.3e-12..1.6e-12, >6000 steps; its event value (slip along sref) never
  reaches zero. Classic step collapse at a friction discontinuity (zero slip).
- Checker (Nov 28 review) acknowledged: E0128 should have been 'falsified' by its registered
  1e-12 approach threshold (the pair sits at a fixed 7e-14 overlap, pressed); D0105 is not shown
  to end the cascade (seed 1 passed it before any two-stack join). Neither outcome can be
  re-recorded (program check refuses a second outcome); stated in the summary and line note.

## What's next

0. Step collapse at a sliding contact coming to rest (E0131): in `stack.integrate`, when a trial
   step is rejected, check the event values at its end (or the dense output) for a sign change
   of a sliding contact's slip; if found, locate it by bisection on the step length (as for an
   accepted step's event) and return the 'roll' event there. No new constants. Test from
   runs/E0130/snap.pkl (to 5.93; collapse near 5.928664) with trace_live and a cap.
1. Probe f* 0.4's 656 s call (runs/E0129/f04_step.pkl, 17th call at 5.293388, 58-69) with
   steps_probe.py: same collapse?
2. Is D0103 still needed? Complementarity solve at starts. Singular force matrices (E0117).
3. Open to Chris: joining stacks (D0105) acceptable; immovable bounce between v_rest and v_wake.

## Jobs in flight

None (both E0131 processes ended at their 700 s caps; no step pickles written since neither
finished a step). Snapshots kept: runs/E0130 (A0232: snap.pkl just before the first refused wall
join, 5.921597447285378, made at 828dc7b; the start state for the next test), runs/E0129 (A0231:
f04_step.pkl at 5.29), runs/E0128 (A0230), runs/E0125, E0121, E0119, E0118, E0114.

## Older state (after the Nov 28 08:44Z timer run, summary sessions/2026-11-28-L0009-3.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip 828dc7b.**
- 828dc7b = D0105: `_on_stack_hit` -> `Simulation._join_stacks` when two stacks touch below
  v_rest and together fit the store (8 spheres): all contacts of both (second stack's body
  indices offset), held rolling (D0101), plus a rolling contact between the touching spheres;
  `_touch_projection` as in a free sphere's join; refused start -> every sphere handed back
  (counted `broken`). Counters `stacks_joined`, `stacks_join_dropped`. Method tests 57 pass.
- New script `scripts/rest_plate/diag/diag6.py` (pair gap / approach / post-collision speed and
  rebuilt-stack sampling for a named pair; optional t_from). trace_live.py logs the new counters.
- RUN PYTHON WITH `/Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python` (the
  worktree .venv lacks numpy; `uv run` in the worktree fails on the ../research-programs path).

Results this run:
- E0128 (supported): the 93-94 touches are real: overlap 7e-14 (hv -1.4e-13, past floor
  -5e-14), approach 4.5e-14, Walton sends apart at 4.5e-14, rebuilt stacks start the pair at
  -3.8e-15 and accelerate it together at ~4.9, so it touches again every 9.8e-15. Repro of
  E0126 call-for-call (225 calls). snap_at.py run_to(5.95) in one go passes the stuck point in
  41.5 CPU s: entering the cascade depends on t_stop (where spans end).
- E0129 (D0105, falsified on seed 1): acted (s1 differs at call 4; 13 two-stack joins; f* 0.4
  identical to E0126 through call 297, differs at 298 = 5.292022, 8 joins). Seed 1 passes
  5.9205242 but from 5.9215974 crawls: 5-sphere stack (84, 86, 92, 93, 94) built by joins,
  span ends at a side-wall touch (wall_joined), new stack start refused ("conditions violated"
  mostly odd entries [1, 3, ...] = rolling contacts slipping > 1e-9 or needing > mu N;
  held_kept 144), all handed back, rebuilt. 33 rounds, median 1.04e-7 apart, ~20 CPU s each;
  5.9216013 at 900 s. f* 0.4: 5.29 at 418 s (same path as E0126, time = machine load), 5.294985
  at 900 s. touch_max_gain 1.4e-15. members_released still 0.

## What's next

0. Seed 1 wall-touch crawl at 5.9215974: trace one refused start (which contacts, slip values,
   friction ratios; are they the held ones from D0101?). Likely fix: at a stack start, a
   carried-over rolling contact that slips beyond 1e-9 (or needs > mu N) starts sliding instead
   of the whole start being refused. Run with trace_live from runs/E0118 pickle, dt 0.01 (the
   crawl starts ~90 CPU s in); or snap_at.py with t_end 5.93 (NOT 5.95: t_stop changes the path).
1. f* 0.4 on from runs/E0129/f04_step.pkl (5.29, made at 828dc7b).
2. Is D0103 still needed? (members_released 0 everywhere.) Complementarity solve at starts.
3. Singular force matrices by condition number (E0117); seed 2 at 6.59.
4. Open to Chris: is joining stacks (D0105) acceptable; immovable bounce between v_rest and v_wake.

## Jobs in flight

None (both E0129 processes ended at their caps; active.jsonl has no L0009 entries). Timer set:
L0009 restarts ~09:31Z Nov 28. Snapshots kept: runs/E0114 (A0217), runs/E0118 (A0221:
s1_f0.3_t5.92.pkl), runs/E0119 (A0222), runs/E0121 (A0224), runs/E0125 (A0228), runs/E0128
(A0230: snap.pkl at 5.920524285, past the old stuck point, dbc0f59), runs/E0129 (A0231:
f04_step.pkl at 5.29, 828dc7b).

## Older state (after the Nov 28 07:02Z timer run, summary sessions/2026-11-28-L0009-2.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`, tip dbc0f59.**
- dbc0f59 = D0104: `Simulation._pair_list` offsets each inner pair by -RIDER_GAP_TOL/(4 (Ra+Rb))
  (the D0102 floor in gap terms). Method tests 57 pass.
- Scripts: `trace_live.py` (per-call JSON-lines log, flushed; SIGPROF CPU cap that fires inside
  handlers; `kill -PROF <pid>` stops it cleanly with a cap line; step-end pickle, resumable);
  `live_summary.py` (steps, counters over CPU, bursts); `diag/diag5.py` (stack starts: modes,
  switches, pushes, friction ratios, with and without the joining contact).

Results this run:
- E0123 (39e28e3, supported): seed 1 5.92->5.93 crawls. Phase 1: 86 kept beside 84, rejoined
  every 4.45e-10 (inner_joined 97 by 180 s). Phase 2 from 5.920524234706: stacks [84, 93] and
  [92, 94] broken by a 93-94 stack_hit and rebuilt (wall cut on [92, 94]) every 9.8e-15; 1076
  calls; got out at ~600 s; 5.920524449586 at 801 s.
- E0124 (falsified): f* 0.4 completes 5.29 (240 s), then crawls: 5.291911 at 801 s, kept 121,
  released 0.
- E0125: inside the chatter the joining contact 84-86 itself slides (slip 0.0102) and pulls
  (-0.0786, identical each round); the inner check was cut by gap noise -> D0104.
- E0126 (D0104, falsified): chatter gone (inner_joined 3), seed 1 stays in phase 2 from
  5.920524237 for 1380 calls to the 900 s cap. f* 0.4: 5.29 at 500 s, 5.292022 at 900 s, last
  burst 216 calls of joins/builds/breaks on 58, 69, 54, 60.
- E0127 (re-analysis superseding E0116): the inner check acted before 5.92. A second E0116 outcome is refused by program check; removed by rewriting this run's own commits (disclosed).
- Machine was loaded: ~0.6 CPU-s per wall-s; plan caps in CPU accordingly (a 900 s cap took
  ~25 min wall).

## What was next then

0. Seed 1 phase 2: trace the 93-94 stack_hit (approach speed, gap, are [84, 93] and [92, 94]
   separating?). `_on_stack_hit` breaks both stacks on a touch between stacks. If round-off:
   apply the D0092/D0102 rule to stack-stack pairs in `edmd.first_contact_any`. If real slow
   touches: join the stacks below v_rest (asked Chris; record a decision). Start from
   runs/E0125/snap.pkl (39e28e3 state inside phase 1, 5.92052378) or regenerate a state at
   5.9205242372 with snap_at.py (from runs/E0118 pickle, ~3 min CPU with D0104).
1. f* 0.4 crawl near 5.292 (E0124 keep-rejoin bursts on 54; E0126 join/build/break on 58, 69).
   The 5.29 pickle was not kept (rm at the end; disclosed): regenerate with trace_live (240 s).
2. Is D0103 still needed with D0104? Test handing detached spheres back free with the floor.
3. Singular force matrices by condition number (E0117); time the force build in a layer;
   join all touches at one instant at once; `n_indeterminate` in feed_run; seed 2 at 6.59.
4. Still open to Chris: immovable bounce between v_rest and v_wake for stack spheres; join
   stacks on a slow stack-stack touch?

## Jobs then

None (all local processes ended; active.jsonl has no L0009 entries). Snapshots kept:
runs/E0114 (A0217), runs/E0118 (A0221: s1_f0.3_t5.92.pkl), runs/E0119 (A0222: f04_loop.pkl),
runs/E0121 (A0224), runs/E0125 (A0228: snap.pkl inside seed 1's chatter, made at 39e28e3).

## Older state (after the Nov 28 05:03Z timer run, summary sessions/2026-11-28-L0009.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip 39e28e3 (code) + later script commits.** New this run:
- 98fe790 = D0101: contacts carried over rolling from a live stack keep rolling at a new
  stack's start (`Stack.held`, `Simulation._hold`, counter `held_kept`); `_stack_finish` at
  the span's start instant restores the first segment's modes (it left the span's END modes:
  real bug); undone joins count as `join_dropped`, not `joined`.
- fde8612 = D0102: `edmd.first_contact_any` round-off rule walks on and reports the touch
  where hv reaches -RIDER_GAP_TOL/2 (the real crossing), not at the zone's start.
- 39e28e3 = D0103: a pulling contact dropped at a stack's start that leaves one plate-held
  part and detached off-plate parts -> the stack keeps ALL spheres; detached ones are
  members with no contact (`_start_kept`), joined again by the inner-pair check (D0100)
  when their gap closes past its start value; released at the next span restart
  (`_restart_span`, counter `members_released`). Counter `kept_members`.
- Scripts: `snap_at.py` (pickle at the first handler call at/after a time: replay a loop in
  seconds), `scripts/rest_plate/diag/diag*.py` (probe copy, force matrix at a refused start,
  stack starts with pushes under alternative modes).
Method tests 57 pass; frozen 74 pass on main and against the branch engine (39e28e3).

Results this run:
- E0119 (supported): the undone join is NOT a round-off approach or a singular matrix
  (condition 30). Start modes disagree with the modes a moment later: a contact sliding
  with tiny slip at the start makes the joining contact pull; it sticks soon after, then
  the free sphere closes. Also a10d930 passes the 22e1f09 seed-1 loop instant and loops
  3.6e-11 later (same pair).
- E0120 (D0101, falsified): seed 1 loop moved to 5.920524091; f* 0.4 unchanged (hold did
  not act there).
- E0121 (D0101+D0102, falsified): loops at 5.281595188 (f* 0.4) and 5.920506155 (seed 1,
  EARLIER than D0101 alone); same mechanism (sliding contact slip 1.5e-7 / 3.4e-5; with it
  rolling the joining contact pushes +0.43 / +0.37).
- E0122 (D0103): f* 0.4 from runs/E0119/f04_loop.pkl COMPLETES 5.29 (148 calls, 240 s;
  kept_members 31, inner_joined 27, max 8 calls at one instant, touch_max_gain 1.5e-15).
  Seed 1 (5.92 -> 5.93 from runs/E0118 pickle): still running after 19.5 min with no output
  when the run ended (earlier traces of that step: 92-281 s). Unknown: crawl or slow progress.

## What's next

0. FIRST: rerun seed 1 5.92 -> 5.93 at 39e28e3 with a CPU cap and a handler log written as
   it goes (trace_step.py only writes at the end; add a per-call flush and faulthandler
   dump_traceback_later) to see whether D0103 makes it crawl (a member kept in a stack for a
   whole span? many restarts?). Then run f* 0.4 from 5.29 on; register first. Watch kept_members/members_released,
   touch_max_gain (1.5e-15 now, was 8e-17), start_refused (19 in E0122 f* 0.4).
1. Singular force matrices: count condition numbers in real stacks; lstsq or a rank check
   when singular (np.linalg.solve does not flag them, E0117).
2. Time the direct force build in a layer; locate contact changes from the dense output;
   join all touches at one instant at once.
3. Report `n_indeterminate` in feed_run; CPU cap inside a handler; seed 2 at 6.59.
4. Checker (Nov 27): a separating touch between two stacks breaks both (negative-approach
   93-94 hits in seed 1): decide whether it should.
5. Still open to Chris: immovable bounce between v_rest and v_wake for stack spheres.

## Jobs in flight

None collected. The E0122 seed 1 trace (writing runs/E0122/trace_s1.json) was still running at
the end; if that file appears, run `program record` on runs/E0122 again and read it.
Snapshots kept: runs/E0114 (A0217), runs/E0118
(A0221), runs/E0119 (A0222: f04_loop.pkl at 5.281594649757622, s1_loop.pkl), runs/E0121
(A0224: f04_loop2.pkl, s1_loop2.pkl).

## Older state (after the Nov 27 09:53Z timer run, summary sessions/2026-11-27-L0009-3.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip a10d930.** 22e1f09 = D0100: pairs of stack spheres with no contact between them are
watched like a side wall (`Simulation._pair_list`, span cut by bisection, end kind 'inner',
`_on_inner`: approach < v_rest -> rolling contact added with the join projection, else break
+ ordinary collision; counters `inner_cuts`, `inner_joined`, `inner_broken`). a10d930 =
`Stack.forces` builds the matrix directly (M = H G, `_cx` cross product); the old build is
`Stack.forces_loop` (reference). Scripts: `snap_run.py` (run to a step end, pickle the
Simulation: pickling works, ~16 MB), `trace_step.py` (one step from a pickle with handler
logging), `force_bench.py`. Method tests 57 pass at a10d930; frozen 74 pass on main.
Second checkout for tracing at a fixed commit: `~/Projects/experiments/sequel-data/worktrees/rest-trace`
(detached; left at 915363e).

Results this run:
- E0115 (supported): the "rider and free sphere overlap" (E0113) came from spheres 84 and 93
  of one 5-sphere stack with no contact between them overlapping by 4.6e-5, handed back when
  86 was hit at 5.92284 -> D0100.
- E0116 (D0100 at 22e1f09, falsified): seed 1 path acted (inner_cuts 1, joined 1), overlap
  gone, but a same-instant loop at 5.920523784634156 (84-86, approach 1e-18). Seed 2 identical
  to E0111 (CPU cap at 6.59, no inner cut).
- E0118 (supported): that loop = free 86 joins [84, 93], the new contact pulls, dropped
  (D0091), 86 back free at gap 4.3e-14 still closing at 7.8e-19, touch reported again.
  36 of 41 calls move pull_dropped AND joined (both counters count repeats).
- E0117 (supported): direct force build = same system to 2.1e-15 where well conditioned;
  6.3-10.5x cheaper per solve; replay 2.21 vs 6.70 s. 38 of 300 random rolling stacks have
  singular force matrices (condition > 1e12) that `np.linalg.solve` does NOT flag, so the
  D0098 lstsq fallback never runs for them. Check how often real stacks hit this.
- E0114 (supported): f* 0.4 loop at 5.2816 is the same: 54-59 opens (split), 59 rejoins at 1.5e-16,
  pulls, dropped, back free still closing; 40 of 41 calls move pull_dropped and joined.

## What's next

0. Fix the dropped-join loop (E0118, and very likely E0110's 5.2816): when a join's new
   contact is dropped as pulling, the pair separates by its accelerations; the round-off
   approach left must not count as a touch. Look first at why D0092's probe in
   `edmd.first_contact_any` does not reject it (gap 4.3e-14 > 0 so maybe not "at contact";
   or the joiner is free and the probe uses the wrong acceleration bound). Also stop
   counting undone joins in `joined`. Test from runs/E0118/s1_f0.3_t5.92.pkl (made at
   22e1f09; trace_step.py, 320 s) and from runs/E0114/s1_f0.4_t5.28.pkl (made at b1702ad).
1. Singular force matrices: count condition numbers in real stacks; use lstsq (or a rank
   check) when the matrix is singular, not only when solve raises.
2. Time the direct force build in a layer (seed 1 f* 0.4 to 5.28 took 1350 s with the old
   build); then locate contact changes from the dense output; join all touches at one
   instant at once (checker: ~300 of 494 s in E0112 were sequential joins at 5.251078).
3. Report `n_indeterminate` in feed_run; CPU cap inside a handler; seed 2 at 6.59.
4. Still open to Chris: immovable bounce between v_rest and v_wake for stack spheres.

## Jobs in flight

None kept (local jobs do not survive the run). Snapshots kept: runs/E0114 (A0217),
runs/E0118 (A0221).

## Older state (after the Nov 27 08:01Z timer run, summary sessions/2026-11-27-L0009-2.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip 0cd6a2b.** f397ada = D0098: side walls as stack contacts. `stack.Wall(axis, sign, pos)`
partner (still plane, normal push, roll/slide with mu; no plate power); `_stack_span` finds
a side-wall crossing by bisection (`_wall_list`: walls a sphere has no contact with, gap
offset by a negative start gap), cut kind 'wall'; `_on_span_end` -> `_on_wall`: approach
below v_rest -> wall contact added, approach removed by `_touch_projection` (now has wall
rows), `_stack_new`; else break (ordinary wall bounce). Side walls are no longer cell exits.
Singular force matrix -> lstsq (counter `Stack.n_indeterminate`, not yet reported by
feed_run). Counters `wall_cuts`, `wall_joined`, `wall_broken`. 1c2b35b adds
`scripts/rest_plate/cost_trace.py`. 0cd6a2b = D0099: `_restart_span` used for both span-end
restarts and pause restarts at the start of `run_to` (pause restarts had no handling);
`_pull_index` also reads integrate's "conditions violated [2k, ...]" as contact k pulling.
Method tests 57 pass; frozen 74 pass on main.

Results this run:
- E0111 (f397ada, supported): seed 1 f* 0.3 passes the wall loop at 5.918, completes 5.92
  (5 wall cuts, 2 joins), then stopped on the pause-restart error (-> D0099). Seed 2
  unchanged from E0109 (6.59 at 900 s cap; no wall cuts).
- E0112 (supported): f* 0.4 stack cost = force solves (99.1% of handler CPU; 9.1 solves per
  Dormand-Prince step; ~14 steps per stored piece; ~18 ms/solve under cProfile; numpy
  `cross` on 3-vectors and axis handling top the profile).
- E0113 (0cd6a2b, falsified): D0099 acted (2 splits); seed 1 stops in the step to 5.93 with
  "rider and free sphere overlap" (not traced).
- E0110 (975a4d7, f* 0.4, cap 2100 s, supported): D0095 acted (35 dropped, 8 opened, 0 refused);
  completes 5.28 (1360 s), then a same-instant loop at 5.281594649757622: sphere 54 touches
  stack sphere 59 again and again at approach 1.5e-16 .. 1.5e-17, each a join (joined 79).
- Rider snaps up to 3.3e-10 now (max_snap; was 3e-14 before the plate landing D0096):
  check where (hand_back of a sphere slightly off the plate?).
- Local jobs: finished processes stay as zombies (/proc/<pid> exists, state Z); wait on the
  result json, not on the pid.

## What's next

0. f* 0.4 loop at 5.2816 (E0110): a touch on a stack sphere at round-off approach rejoins at
   the same instant; find what undoes the join (split/pull right after?) and apply the D0092
   round-off rule to free-to-stack touches.
1. Trace the "rider and free sphere overlap" in seed 1 f* 0.3, step 5.92 -> 5.93 (E0113).
   Suspects: a wall join or pull split handing a sphere back as a rider next to a free
   sphere; the 3.3e-10 snaps.
2. Make force solves cheap (E0112): write the 3-vector cross products and the matrix build
   without numpy small-array calls (or in numba), and locate contact changes with fewer
   full steps (the bisection takes up to 200 full Dormand-Prince steps per event; use the
   dense output instead). Same results to round-off; a performance change: time both on
   the same inputs.
3. Report `n_indeterminate` in feed_run; check seed 2 at 6.59 (where its time goes).
4. CPU cap inside a handler (cost_trace's SIGPROF timer works; use it in feed_run).
5. Still open to Chris: immovable bounce between v_rest and v_wake for stack spheres.

## Jobs in flight

None at the end of this run (see the summary for E0110).

## Older state (after the Nov 27 05:05Z timer run, summary sessions/2026-11-27-L0009.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip 975a4d7** = D0095 (pull found at a span restart or after an in-span mode change:
span ends as 'open' at that contact, or `_Pull` before the first piece -> `_start_parts`
without it; counters `pull_opened`, `pull_dropped`) + D0096 (plate cut records
`rec['plate_body']`; `_on_span_end` kind 'plate' breaks, then hands that sphere back as a
rider if |vz - vp| < v_rest and plate accel > -g; counter `plate_landed`). Method tests 55
pass; frozen 74 pass on main (start of this run).

Results (evidence/E0108-results.json A0211, E0109-results.json A0212):
- E0108 (f6d148d, D0093 alone, falsified): plate cut acted (2 cuts, first 5.88242 sphere
  92); seed 1 looped at 5.886136 (92 left free at plate, rejoined rebuilt [93, 94]).
  Seed 2 stuck in one handler call in step 6.23, killed at 1307 s CPU (no json).
- E0109 (975a4d7, falsified on f* 0.4 clause): seed 2 f* 0.3 reaches 6.59 (cap 900 s;
  pull_opened 7, pull_dropped 8, plate_landed 1, fallback collisions 4); seed 1 f* 0.3
  reaches 5.91 then loops at 5.918301642464967: sphere 92 rests against the right side
  wall (x + r = 20.0000) in stacks [93, 94, 92]/[92, 94]; every span is cut at start as
  'cell' at a wall -> break -> rebuild. f* 0.4 stops at 5.27 (cap): handler calls of 112 s
  (69 joins 4-stack at 5.2508) and 18 s; integration cost, not a loop.
- The 579 s of the Nov 26 D0093 trace was not reproduced (steps to 5.88 as in E0107).
- Local jobs: run them inside the run (they do not survive it). The CPU cap in
  feed_run.py is checked only between handler calls; a single long call overruns it.

## What's next

1. Side walls as stack contacts (like the plate contact): a stack sphere at a wall gets a
   wall contact (normal push, friction), so spans are not cut at once. Design note first
   (decision), then build and rerun seed 1 f* 0.3.
2. f* 0.4 cost: instrument `stack.integrate` (steps, rejected steps, mode switches, force
   solves per call) on the 5.2508 join; find what makes 3-5 sphere stacks cost 18-112 s.
3. Seed 2: check the near-same-instant loop on 54/60 (checker Nov 26) is gone (E0109 had
   4 fallback collisions, E0107 19,779) and where it is spending time at 6.59.
4. Make the CPU cap interrupt inside a handler (check in the integrator loop) so runs stop
   on time.
5. Counter for the D0092 probe; seed 2 side-by-side rider collisions (D0078).
6. Still open to Chris: immovable bounce between v_rest and v_wake for stack spheres.

## Jobs in flight

None (all E0108/E0109 processes ended or were stopped; active.jsonl unchanged).

## Older state (after the Nov 26 08:04Z timer run, summary sessions/2026-11-26-L0009-3.json)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip f6d148d.** 3895370 = D0091 (drop a pulling contact at a stack start, helper
`_start_parts` shared with `_on_span_end`; feed_run.py CPU cap also checked at every stack
handler call); 607b687 = D0092 (in `edmd.first_contact_any`, a closing pair at contact is a
touch only if the gap could go below -RIDER_GAP_TOL before it opens; probe step from M).
Method tests 55 pass on 607b687; frozen 74 pass on main. **f6d148d = D0093, UNTESTED**:
`_stack_span` samples the plate gap of stack spheres with no plate contact, cuts the span at
the crossing (bisection), end_kind 'plate' -> `_on_span_end` breaks the stack. Counter
`stack_stats['plate_cuts']`.

Found this run (evidence/E0105-collection.json, E0106-results.json, E0107-results.json):
- **E0105 s1_f0.4 has no result**: pid 1080 gone, log stopped at 5.25 (07:03). Local
  background jobs do NOT outlive the run here (each run gets a fresh process-id space, its
  own pids start near 80; no `ps`, `uptime`, `caffeinate`). Run local jobs only within the
  run, or on Hatteras.
- **E0106 (D0091, falsified)**: path ran 30 times, but pair 93-94 re-touched at an approach
  of 7e-18 at the same instant -> loop at 5.870650988602072. In-step CPU cap works (f* 0.4
  stopped at 5.276 after 1205 s).
- **E0107 (D0091+D0092, supported)**: seed 1 f* 0.3 passes 5.8707, completes step 5.88,
  stops in step to 5.89: "sphere penetrates the bottom plate". Traced: free sphere 92 joined
  stack [93, 94] at 5.8821867 with plate gap 4.16e-6 and no plate contact; the stack
  integration has no plate check for it; at the break (86 hits 94, 5.8845922) 92 is handed
  back with gap -4.65e-5. Seed 2 identical in all three experiments (penetration after
  6.22; its two pulling contacts come at span restarts in `_stack_span`, which still
  refuse; probably the same sinking cause, not traced). Seed 1 f* 0.4 crawls from 5.25.
- With D0093 the trace (`run to 5.88 in 0.01 steps, then run_to(5.89)`) used 579 s CPU
  without finishing (about 110 s before). Unknown why: a crawl, or many plate cuts.

## What's next

1. Test D0093: rerun the trace with per-handler logging (pattern: wrap `s._on_stack_event`,
   `_on_stack_hit`, `_on_span_end`, log t, i, j, stacks before/after and plate gaps; plus
   `plate_cuts`) and faulthandler; find where the 579 s goes. Register an experiment first,
   with `at` taken from `date -u` (this run's E0106/E0107 `at` were estimates 20-30 s after
   the commits; disclosed in the summary).
2. Span restarts (`_stack_span` -> `consistent_modes` raising "pulls") still refuse and
   break the whole stack: apply D0091 there too.
3. Add a counter for the D0092 probe (how often a contact touch was skipped as round-off).
4. f* 0.4 crawl from 5.25: where the stack integration spends its time (largest stack,
   steps per span).
5. Seed 2's 19,779 side-by-side rider collisions (D0078 rule).
6. Still open to Chris: immovable bounce between v_rest and v_wake for stack spheres. E0105
   numbers without the loop repeats: seed 1, 23 real touches, 18 at or above v_rest, 1 at or
   above v_wake, median approach 0.017; seed 2, 13 touches, 9 at or above v_rest, 5 at or
   above v_wake.

## Jobs in flight

None (E0107 s1_f0.4 collected or stopped at the end of this run; see the summary).

## Older state (after the Nov 26 05:05Z timer run)

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip c6dfd4d.** Numbers: `evidence/E0104-results.json` (artifact A0198). Pinned page (Chris
asked Nov 25): `lines/L0009/pinned/current-algorithm.md`. Keep it current at every change.

Stage 4 is built (D0087, D0088):
- `edmd`: MODE_STACK (2), EV_STACK (7); stack store SB (N+1,2: slot, body), SEGF (8 slots x
  2048 pieces x (2 + 15*8)), SINFO (t_end, accel bound, nseg); `rest_kernel.seg_state`
  (position plus velocity from the quartic); `body_state`, `first_contact_any`
  (conservative advancement, any pair with a stack sphere, horizon cut at span end),
  `predict_stack`, `invalidate`. run_events returns 3 (touch on a stack sphere) and 4 (span
  end). Stack spheres' S stays at span start until Python finishes the span.
- `sim`: `run_to` handles statuses 2 to 4 when `feed_stacks` (default True; tests and
  stack_event.py set False to get the old return 2). `_stack_span` integrates lazily (0.01,
  doubling) and cuts the span at a cell exit or side wall (sampled every 2e-4 of motion).
  `_stack_finish` books plate work, friction loss and plate impulse. `_on_stack_hit`: below
  v_rest join, else break plus an immediate ordinary collision (left to the queue, it looped
  at one instant). `_on_span_end`: split at an open contact, break at a wall, otherwise
  continue. Checkpoints with live stacks raise NotImplementedError; spans are paused at each
  run_to end.
- Tests: 55 method, 74 frozen pass.

E0104 (falsified): seed 1 f* 0.3 passes the old stall (5.8346) and reaches 5.88: 28 built,
7 joined, 28 broken, 661 pieces, 54 s Python. It then raises "rider and free sphere overlap"
in the step to 5.89. Seed 2 f* 0.3 and seed 1 f* 0.4 each spent about 705 s CPU inside one
0.01 step with no report, and I killed them. The CPU cap in feed_capped.py is only checked
between steps.

## What's next

1. Trace the overlap at 5.88 (seed 1, f* 0.3). Suspects: `_hand_back` of a broken stack
   sphere to rider (ride_setup from a state slightly off the plate), or a contact search
   against a stack sphere missing a touch because the span was cut or restarted. Debug
   harness pattern: wrap `s._on_stack_event/_on_stack_hit/_on_span_end` and print (see the
   session's tmp scripts; not kept). Start from `s.run_to(5.83)`, then `s.run_to(5.9)`.
2. Find where seed 2 and the f* 0.4 layer spend CPU (same harness, with faulthandler
   `dump_traceback_later`).
3. Rerun E0104 as a new experiment. Record the stack lifetime and the approach speed of
   each breaking hit, to answer the cost question and the question to Chris (immovable
   bounce between v_rest and v_wake for stack spheres?).
4. Still spheres (balance test): later.

## Jobs in flight

None (E0104 runs were killed; active.jsonl unchanged).

## Older state (after the Nov 25 10:38Z timer run)


Chris's instruction (lines/L0009/instruction.md, Nov 24): implement the resting-contact
design, no time-stepped code in disguise. Answers are D0073 to D0076 and
`lines/L0009/design.md` section 6. No new instruction entries since then.
Open question to Chris (asked three times, last Nov 25 10:38Z run): does the moving-stack integration count as
time-stepping? Default: build it (D0076) and measure the share of sphere-time in stacks.

**Branch `method/rest`, worktree `~/Projects/experiments/sequel-data/worktrees/rest`,
tip e299265.**

Nov 25 10:38Z run (evidence/L0009-build-2026-11-25-3.json):
- `granular/stack.py`: dense output (`_P`, `dense`), dip search `_sample_dip` in every
  accepted step (D0081; counters `n_dip_samples`, `n_dips`); `integrate(..., record=list)`
  appends `(t, h, position_poly)` per step, covering [t0, t_end] without gaps;
  `position_poly` = per-sphere quartic in the step fraction (D0082); sliding friction at zero
  slip uses the hint `contacts[k][3]` (`_fric_dir`, `start_sliding`, SLIP0 1e-13);
  `consistent_modes(t, y)` switches over-limit rolling contacts to sliding at a stack's start
  (D0083); `integrate` raises ValueError on a violated start condition. Contacts may now be
  4-element lists `[a, b, mode, hint]`.
- `granular/rest_kernel.py`: `seg_position(SEG_T, SEG_H, SEG_C, nseg, b, t, out)` (numba).
- `scripts/rest_plate/stack_replay.py [out.json]`: the stall pair (92 rider, 94 on it) as a
  two-sphere stack, offline: 94-on-92 needs 1.10 mu N to roll -> slides; stack lasts 0.396
  time units (66 steps, 840 force solves, 3.7 s CPU), ends with 94 leaving 92; books 2.6e-14.
- Tests: 52 method tests pass, 74 frozen pass. Use `--basetemp ~/Projects/experiments/sequel-data/tmp/<x>`
  with pytest (the checker flagged scratch in ~/.tmp twice). The plate part is now in the event loop (commit 4221e36):
- `granular/edmd.py`: `P_VREST`, `P_VWAKE` (NP_FLOAT 18; v_rest 0 = main's engine);
  `mode` array (MODE_FREE 0, MODE_RIDER 1) and rider rows `RP` (rest_kernel layout) passed
  to `run_events`/`schedule`/`predict`; `advance_rider` books each ride segment (vertical
  energy change -> EN_PLATE_WORK, horizontal+spin change -> EN_PLATE_DISS with gain check,
  m(dvz + g dt) -> EN_PLATE_JZ); `advance_any` dispatches; `capture_on_plate` (Walton, e = 0)
  in EV_PLATE when |vp - vz| < v_rest and G > 0 (D0077), centre snapped to the plate with
  EN_MAX_SNAP (D0080); `EV_REL` release; `predict_rider` (release, x/y/z faces and walls by
  `first_cross` monotone pieces + bisection, rider-free and rider-rider conservative
  advancement); free spheres' `predict` calls the rider-free search for rider neighbours;
  EV_PP and EV_WALL free a rider (D0078, temporary); counters C_CAPTURE, C_RELEASE,
  C_RIDERHIT, C_RIDERSEARCH, C_REPREDICT; `project_rest`, `synchronize_rest`, `rebase_rest`.
- `granular/sim.py`: `Simulation(..., v_rest=0.0, v_wake=0.0)`, `mode`/`RP` permuted at sort,
  saved in checkpoints, rebased per cycle; `snapshot` uses `project_rest`.
- `granular/rest_kernel.py`: `first_cross`, `first_contact_rider_rider`; overlap refusal at
  the engine's 2e-8 (D0079).
- Tests: 45 pass (tests/test_rest_engine.py 4 new). Frozen tests with method off: 74 pass.
  Run: `cd <worktree> && PYTHONPATH=.:tests /Users/bizon/Projects/experiments/sequel.L0009/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_rest_engine.py tests/test_rest.py tests/test_stack.py tests/test_rest_kernel.py`
  and `PYTHONPATH=. ... -m pytest -q -p no:cacheprovider <main>/referee/tests`.
- **Numba cache trap:** after editing `rest_kernel.py`, delete `granular/__pycache__/*.nbi
  *.nbc` in the worktree, or `edmd` keeps the old compiled version (cost one false failure).
- Reproducers: `scripts/rest_plate/{one.py,layer.py,stall.py}` on the branch (run with
  `PYTHONPATH=.` from the worktree). Numbers: `evidence/L0009-build-2026-11-25-2.json`.

**Result:** one sphere captured/ridden/released, books close to 1e-14. A 2D layer (N 100,
L 20, Gamma 2, f* 0.3, depth 5, seed 1) stalls in cycle 0 at t = 5.8346320: sphere 94 rests
on rider 92; the plate carries 92 into 94, the hit frees 92 (D0078), plate recaptures it at
once; 10,000 rounds in 6e-8 time units. This is the stage-3 case.

### (older) What was next: sphere-on-sphere rest in the event loop

Done: (1) missed-dip fix (D0081); (2) decision on the compiled loop (D0082) and its segment
storage/evaluator; stack start modes (D0083); offline replay of the stall pair.

3. In `edmd.py`: MODE_STACK; arrays for stack segments (SEG_T, SEG_H, SEG_C per stack, plus
   sphere -> (stack, body) map); a new `run_events` return status at a stack event (internal
   contact change at the segment span's end, horizon end, or a free sphere / rider hitting a
   stack sphere below v_rest). In EV_PP with a rider partner below v_rest: return to Python
   instead of freeing the rider (replaces D0078). Python: build `Stack` from the rider's plate
   contact + hitter (remove residual approach, book it), `consistent_modes`, integrate with
   `record`, write segments, set modes; at the stack's end hand spheres back as free/rider.
4. Free spheres' contact searches against stack spheres via `seg_position` (conservative
   advancement needs a speed bound per segment: derive from the polynomial's derivative).
   Stack spheres' cell faces and walls likewise. Hits between v_rest and v_wake bounce off the
   stack sphere as if immovable (D0074); above v_wake the stack is broken.
5. Still spheres (balance test, no slip) as rigid plate followers: later, after a layer runs.
6. Replay the stall (stall.py), then the 2D grid (register experiments first), counting the
   share of sphere-time in stacks. The Python stack cost (about 9 ms per step) is the number
   to watch.

## Jobs in flight

None.

## Background (older results, still valid)

- Clusterlifter (`method/held-contact`, 8f8f999) is stopped as built; description in
  `lines/L0009/clusterlifter.md`.
- E0086 (clusterlifter v4, deep Gamma 5): audit failed nearly every cycle (worst 2.0e-4).
- E0087: clusterlifter with friction zero passed the bulk check at Gamma 3.5, f* 0.3, depth 10.
- The overlap tolerance in clusterlifter v4/v5 is rejected by Chris; the new design keeps
  the engine's 2e-8 check unchanged.
