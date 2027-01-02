# L0029: Fast pass, grapenuts

Opened by Chris on Dec 4 (lines/L0029/instruction.md), branching from L0013
(the phase diagrams). Two asks:
1. Run the fast pass with grapenuts at L0020's final setting (spring
   stiffness 1e10, 20 kicks per contact time). Closes on a completed phase
   diagram; the pinned item is the current phase diagram (hysteresis plots).
2. Generate the patterns at the points of Bizon et al. 1998 (its Figure 1:
   seven simulated points, listed in evidence/E0207-results.json).

How I read "fast pass": the protocol of the earlier passes (L0014 friction
off, L0015 nudge, L0016 baseline; evidence/phase-diagram-plan.md section
0b): N 60000, L 100, depth 5.42, seed 1, ten f* (0.27 0.30 0.33 0.38 0.44
0.50 0.57 0.65 0.74 0.84), the holds of Gamma 1.7 to 7.0 and back by 0.05,
25 cycles a hold (213 holds), one loop per f*, height fields stored, labelled
with tools/l0013_phase_survey.py, drawn as band variance against Gamma.
Since Dec 5 the holds run in the order 3.0 -> 7.0 -> 1.7 -> 3.0 (D0280).

## Done

- Dec 5 03:49Z run: tools/gn_field_recorder.py (wrapper for tools/ramp.py
  running grapenuts' scripts/sequel_long_contact.py with the height-field
  recorder; contact settings via env GN_CONTACT, D0278). Paper-point runs
  E0272 and cost pilot E0273 submitted. Pinned diagram drawn empty.
- Dec 5 07:49Z run (started by finished jobs; summary sessions/2026-12-05-L0029.json):
  - Price: tools/l0029_price.py -> evidence/E0273-price-2026-12-05.json.
    Ten loops about 8,500 CPU-h; 6,500 of it below Gamma 2.3. Per loop on
    one core 9 days (f* 0.65-0.84), 40 (0.38-0.57), 55 (0.27-0.33); from
    Gamma 2.3 up only 2 to 13 days. Anchors: pilot last-cycle events x the
    run's s per event, and E0272's 200-cycle means. Rough (three f* only).
  - E0274 registered and ten loops submitted (D0280 order), 5-day limit,
    8 GB, checkpoint every cycle, keep checkpoints at multiples of 0.5.
  - E0272 three points drawn: tools/l0029_paper_points.py ->
    evidence/E0272-patterns.png, numbers in
    evidence/E0272-interim-2026-12-05.json. All three match the paper by
    eye and by cycle-to-cycle correlation (b: f/2 stripes; g: f/4
    stripes; h: f/4 hexagons). All cycles fail the strict energy audit
    (worst referee residual 2-3.4%, no gains): grapenuts' springs, L0020's
    ruling (reported, not judged).

- Dec 5 08:55Z run (started by E0272's Gamma 4.0 job ending; summary
  sessions/2026-12-05-L0029-2.json): Gamma 4.0 f* 0.38 (A0986) drawn:
  hexagons at f/2 in two alternating phases, as the paper's (c)/(d).
  Correlations now computed by `tools/l0029_paper_points.py --stats`
  (starts c = n-11..n-4, lags 1, 2, 4); evidence in
  evidence/E0272-interim-2026-12-05-0900Z.json (g and h values differ
  slightly from the first file's uncommitted ones; readings unchanged).
  D0282 corrects D0280: the nudge pass went down first; here the climb
  3.0 -> 7.0 starts fresh, unlike every earlier pass. Mark it so on the
  hysteresis plots.
- Dec 5 12:41Z run (started by E0272's Gamma 5.79 job ending; summary
  sessions/2026-12-05-L0029-3.json): Gamma 3.0 f* 0.27 (A0990) and 5.79
  f* 0.47 (A0989) drawn; evidence/E0272-patterns.png now has six points;
  numbers in evidence/E0272-interim-2026-12-05-1245Z.json. Periods match
  (f/2: corr -0.73, +0.94; f/4: -0.03, -0.65, +0.89). Paper's squares not
  clear at either (rough Fourier check: no equal perpendicular pair at
  0.27; stripes plus weaker cross mode at 0.47); only 2-3 wavelengths in
  the box. Residual range over six points 1.6-3.4%; at 5.79 one cycle has
  a positive total residual, no gaining collision. State now says the
  price is a minimum (checker).
- Checker notes to carry into E0274's outcome: jobs asked 8 GB, the
  registration said 4 GB (no effect). Low-f* prices are minimums.
  Timestamps: write them from `date -u` at the moment, never ahead; if
  one is wrong after a commit, append a correction, never edit.

- Dec 6 05:13Z run (started by E0273's two Gamma 1.7 jobs ending TIMEOUT
  at the 1-day limit; summary sessions/2026-12-06-L0029.json): E0273
  outcome written (supported; ratios 54-680). 0.27: 1 cycle 45,008 s
  (15,803 ev/sphere), cycle 2 unfinished; 0.44: 3 cycles 59,707 s, ev/sphere
  7,200 / 9,866 / 14,644, cycle 4 unfinished. Price anchors in
  tools/l0029_price.py raised; new price evidence/E0273-price-2026-12-06.json:
  ten loops >= ~15,000 CPU-h (13,000 below Gamma 2.3); per loop >= 113 days
  (0.27-0.33), 65 (0.38-0.57), 9 (0.65-0.84). Evidence
  evidence/E0273-results.json. Pilot cost 56 CPU-h (estimated 30).
  Checker review of Dec 5 12:41Z answered: `--fourier` added to
  tools/l0029_paper_points.py; Gamma 3.0 = lopsided square pair ((1,-3)
  10.4%, partner (3,1) 4.8%, rank 5); 5.79 stripes ((0,2) 26%, partner
  1.3%). Gamma 5.0 residual so far: 58 of 134 cycles above 3.4%, all odd,
  worst 4.9%, no gains (evidence/E0272-interim-2026-12-06.json). State's
  doubled 'at' and timestamped hold counts fixed.
- Dec 6 08:09Z run (started by this line's timer; summary
  sessions/2026-12-06-L0029-2.json): loops slowed sharply near Gamma 4.5
  (700-3,600 CPU s a cycle, 5-80x the price's assumption; costly cycles
  every other one, growing within the hold); evidence
  evidence/E0274-progress-2026-12-06.json from new tool
  tools/l0029_mirror_report.py (`loops` / `pilot` modes; also compares to
  the price). Checker review of Dec 6 05:13Z answered: pilot residuals
  cycle by cycle in evidence/E0273-audit-residuals.json (Gamma 1.7 and
  2.2: 1-7%, rising; Gamma 4-7: 0-2.5%); D0289 (sub-cycle checkpoints
  before Gamma 2.3 going down, or hold the loops there); D0290 + 
  evidence/E0273-ratio-correction.json (ratios vs the price's own Gamma 4.0
  anchors: 464; 286-396; 53-132); paper_points.py imports matplotlib only
  for drawing (--fourier reproduced A0990 in `uv run`). Gamma 5.0 point:
  evidence/E0272-interim-2026-12-06-0815Z.json.

- Dec 6 14:43Z run (started by E0272's last job, Gamma 5.0, ending; summary
  sessions/2026-12-06-L0029-3.json): Gamma 5.0 f* 0.44 (A1013) drawn;
  evidence/E0272-patterns.png now has all seven. (e) is flat (strongest
  wave 4.4% of power; side-wall rims in alternate cycles) and the whole
  layer repeats every 2 cycles (mean-height peaks 15.3 / 10.4). E0272
  outcome written: supported (period 7/7, shape 5/7, squares undecided;
  residual 1.6-5.2%, worst at 5.0, 91 odd cycles above 3.4%; 62.9 CPU-h).
  Evidence evidence/E0272-results.json. Checker review of Dec 6 08:09Z
  answered: tools/l0029_mirror_report.py now reports springs made, hard
  collisions and residual per cycle (evidence/E0274-progress-2026-12-06-1448Z.json);
  slowdown is soft spring contacts (term T0127), costly cycles tens to
  hundreds of millions of springs vs 0.1-3 M at Gamma 4.3-4.4, hard 5-10x
  (evidence/E0274-soft-contacts-2026-12-06.json); spent 292 vs priced 167
  CPU-h by f* there; audit statement in state now covers all runs at
  Gamma >= 4 (0-5.2%). Costliest cycle ~19,400 CPU s (f* 0.27, 4.5) > 4 h:
  D0292 moves the sub-cycle checkpoint deadline to before the Dec 10
  continuations.

- Dec 7 05:11Z run (started by this line's timer; summary
  sessions/2026-12-07-L0029.json; the timer's "collect the last paper point"
  was already done on Dec 6): loops at Gamma 4.45-4.6, one hold further in
  a day; cost per cycle still rising at 4.6 (x1.56 at 0.84, x1.64 at 0.74 vs
  4.55), running-hold means 3,500-9,450 CPU s a cycle; spent 434 vs priced
  170 CPU-h (evidence/E0274-progress-2026-12-07.json; mirror report now
  reads a hold's stub summary). Climb repriced as a range with
  tools/l0029_climb_price.py (scenarios low/mid/high: peak now / rise to 4.7
  / stay to 4.95; paper points as anchors above 5.0): 1,943 / 12,258 /
  30,497 CPU-h, slowest loop 12 / 115 / 305 days
  (evidence/E0274-climb-price-2026-12-07.json). Checkpoints inside a cycle
  built: grapenuts branch l0029-subcycle (worktree
  ~/Projects/experiments/sequel-data/worktrees/grapenuts-l0029-subcycle, commit 6424052;
  `--checkpoint-cpu-minutes`; also saves the per-contact work scratch cscr),
  ramp.py passes `--checkpoint-cpu-minutes`, gn_field_recorder.py cuts fields
  at cycle*T + t_local. E0286 resume test passed (7 resumes inside a cycle,
  bitwise equal; evidence/E0286-results.json, A1014). D0294: continue the
  loops at Dec 10 with 20 CPU minutes. Checker review of Dec 6 14:43Z
  answered (summary's checker_review_answered). Correction to the Dec 6
  14:43Z summary: at Gamma 5.0 it is the layer's mean height (centre of
  mass), not its highest point, whose peaks alternate 15.3 / 10.4 sphere
  diameters; the period of two at that flat point is read from the mean
  height. New question to Chris: hold length through the slow stretch
  (default: keep 25 cycles).

- Dec 8 05:34Z run (started by this line's timer; summary
  sessions/2026-12-08-L0029.json): progress
  evidence/E0274-progress-2026-12-08.json. Climb price now five scenarios
  (low; peak46 = rise to 4.6 then fall; plateau46 = rise to 4.6, stay to
  4.95; mid; high), called scenarios not bounds (checker Dec 7):
  evidence/E0274-climb-price-2026-12-08.json (2,559 / 5,096 / 13,101 /
  15,332 / 39,556 CPU-h; slowest loop f* 0.33 24 / 45 / 132 / 154 / 424
  days); Dec 7 data rerun: evidence/E0274-climb-price-2026-12-07-five-cases.json
  (checker's 4,233 / 9,985 reproduced). New tools/l0029_case_check.py
  (old price vs new progress) -> evidence/E0274-cases-2026-12-08.json:
  f* 0.74 at 4.65 (13 cycles) = 0.98 x plateau46, 1.22 x peak46, 0.6 x mid;
  0.84 one cycle at 4.65 (cheap-parity, 146 ev/sphere vs ~250 at 4.6);
  0.50 1.57 x all rising cases; 0.33 8.4 x (into 4.55, ~7 CPU-h a cycle);
  0.30 0.83 x. Spent ~674 vs priced ~174 CPU-h. Note: climb_price places a
  just-started hold (<2 cycles) at the previous hold's cost, which
  underpriced 0.33's 4.55.

- Dec 9 05:48Z run (started by this line's timer; summary
  sessions/2026-12-09-L0029.json): progress
  evidence/E0274-progress-2026-12-09.json. D0300: climb_price and case_check
  now weight cheap and costly cycles equally (CPU s per collision-per-sphere x
  mean of even- and odd-cycle means), sixth scenario flat465 (rise to 4.6,
  level through 4.65, then fall), just-started hold priced with the rise
  factor. New tools/l0029_hold_trend.py (step-to-step ratios) ->
  evidence/E0274-hold-trend-2026-12-09.json. f* 0.74: 3,617 / 3,602 / 2,899
  CPU s a cycle at 4.6 / 4.65 / 4.7 = flat one step then fall (x0.80).
  f* 0.84: 4.65 = 1.19 x 4.6 (after 3.4, 1.66), slowing. Others 1.7-3.8 x a
  step. Case check vs Dec 8 data repriced with the new tool
  (evidence/E0274-climb-price-2026-12-08-six-cases.json):
  evidence/E0274-cases-2026-12-09.json (0.74 at 4.7: 1.04 x falling cases,
  0.81 x plateau/mid/high). New price evidence/E0274-climb-price-2026-12-09.json:
  3,128 / 5,958 / 7,380 / 16,450 / 19,206 / 51,271 CPU-h (low, peak46,
  flat465, plateau46, mid, high); slowest loop 25-484 days. Spent ~905 vs
  priced ~177 CPU-h. Checker Dec 8 review answered in the summary.

- Dec 10 08:02Z run (started by the service: E0274's jobs ended TIMEOUT at the
  5-day limit, 120 CPU h each, artifacts A1048-A1057; summary
  sessions/2026-12-10-L0029.json): progress
  evidence/E0274-progress-2026-12-10.json, hold trend
  evidence/E0274-hold-trend-2026-12-10.json, price
  evidence/E0274-climb-price-2026-12-10.json (3,144 / 5,967 / 7,472 / 16,989 /
  19,890 / 53,741 CPU-h), cases vs Dec 9 price evidence/E0274-cases-2026-12-10.json.
  f* 0.74 falling three holds (3,617 / 3,602 / 2,746 / 1,924 / 1,198 CPU s a
  cycle at 4.6-4.8; at 4.8 0.69 x the falling scenarios); 0.84 level (5,621 /
  5,476 at 4.65 / 4.7; 0.97 x plateau46); others costly-cycle ratio 1.7-2.9
  (0.30-0.65), 3.6 (0.33), 0.27 one costly hold. Worst residual 5.2% (0.84, 4.7),
  no gains.
  - E0294 registered and ten continuations submitted (D0294; command in
    ../sequel-data/tmp was a helper, the command is in each job record): copy
    $ROBOROBO_IN/loop, same ramp.py command + --checkpoint-cpu-minutes 20,
    grapenuts tree sequel-data/grapenuts:6424052. Resume points in
    evidence/E0294-submitted-2026-12-10.json. 0.84 checked at 08:30Z: resumed
    hold 4.7 at cycle 8, first save inside a cycle after 21 CPU min.
  - Pattern survey of the E0274 artifacts run on Hatteras (ten jobs under
    E0274, 168926-168935, A1058-A1067; nine recorded on main by the service,
    merged). Combined: evidence/E0274-survey-2026-12-10.json; per-loop
    summary evidence/E0274-climb-patterns-2026-12-10.json. Pinned plots drawn
    with data (log y, rings for k_peak = 1, real hold order in the title).
    By 4.5: flat (band var ~0.04) at 0.38 0.50 0.57 0.65; falling at
    0.27-0.33; box-wide k=1 growing at 0.44 (23 D^2), 0.74 (3.6), 0.84 (0.7).
  - Checker Dec 9: state now quotes costly-cycle ratios only where both holds
    fully costly; no engine tests run this run (no pytest scratch written; the
    old ~/.tmp/pytest-of-roborobo folders are outside my folders, left alone).

- Dec 10 09:06Z run (started by the service: the pattern-survey jobs
  168927-168935 ended, already recorded and used in the 08:02Z run; summary
  sessions/2026-12-10-L0029-2.json): all ten E0294 jobs RUNNING. Resume
  check evidence/E0294-resume-check-2026-12-10-0910Z.json (progress
  evidence/E0294-progress-2026-12-10-0910Z.json): 8 of 10 saved inside a
  cycle (CPU grew, cycles unchanged; 0.74 also finished 2 cycles). f* 0.27
  and 0.33 had no save mirrored ~45 min after start: saves are tested only at
  the 31 inner phase points of a cycle (PHASES=32 in
  sequel_long_contact.py), so one 1/32 slice of a costly cycle can exceed 20
  CPU min. A limit can lose 20 min + one slice, not just 20 min (term T0128
  revised). One-time loss at the E0274 limit: 46.8 CPU h over ten loops
  (0.7 at 0.74 to 10.2 at 0.57). f* 0.33 costly cycles 19.7 / 19.3 / 22.5 CPU h
  at 4.55 (first 8.3, turning costly), cheap 0.8-2.0; 9.5 is the balanced mean.
  Checker Dec 10 answered: state statement 2 rewritten (box-wide growing at
  0.44, 0.74; 0.84 falling since 4.5; 0.33 box-wide 11-14; 0.27/0.33 collapses
  from unfinished steps); range 1.7-2.9 only for 0.30-0.65; new term T0129
  "Gamma step" -- use "step", not "hold", in state/notes (T0026 Clusterlifter
  has alias "hold"); question to Chris about that alias.

- Dec 11 08:45Z run (started by this line's timer; summary
  sessions/2026-12-11-L0029.json): all ten E0294 jobs RUNNING (~1 day in).
  New tools/l0029_save_snapshot.py (newest step summary per loop: cycles,
  CPU s, file time, engine commit; snapshots 08:47Z and 09:13Z) and
  tools/l0029_save_excess.py (newest save's CPU vs its completed cycles'
  cost at the previous step's rate), both in
  evidence/E0294-save-check-2026-12-11.json. All ten run grapenuts 6424052.
  Saved inside a cycle between snapshots: 0.65, 0.84. Newest save far past
  its completed cycles: 0.27 (44 x), 0.30 (87 x). 0.33-0.57 excess 0.26-0.86 x
  (not proof alone; they had saved inside a cycle on Dec 10). 0.74 now in
  ~40 s cycles, saves at cycle ends. 0.27's newest save was 06:18Z, ~3 h old.
  f* 0.74 ran from Gamma 4.8 up to 6.35 in a day: mean CPU s a cycle
  1,211 (4.8), 564 (4.85), 211 (5.0), 62 (5.5), 44 (6.0), 41 (6.25); above
  5.9 within 0.85-1.04 x every price scenario. f* 0.84 at 4.7: 0.97 x 4.65
  (level two steps). 0.44, 0.57, 0.65 at 4.6: 2.5-3.0 x 4.55 (balanced);
  0.38 at 4.55 3.5 x; 0.33 at 4.55 11 x (4.5 only partly costly); 0.50 at
  4.6 1.5 x from 2 cycles; 0.27 and 0.30 entered 4.55 (1 cycle each).
  Progress evidence/E0294-progress-2026-12-11.json, trend
  evidence/E0294-hold-trend-2026-12-11.json, price
  evidence/E0294-climb-price-2026-12-11.json (3,442 / 5,996 / 7,590 /
  17,653 / 20,391 / 55,548 CPU-h), cases vs Dec 10 price
  evidence/E0294-cases-2026-12-11.json. Worst residual 5.2% (0.84), no gains.
  Relabel/redraw not possible: the finished 4.5 steps at 0.27/0.30 live in
  running E0294 jobs, whose fields can't be fetched until the jobs end (no
  artifact yet); pinned plot unchanged. Checker Dec 10 09:06Z answered:
  T0128 re-defined generally (grapenuts: 31 inner points of 32 slices;
  nudge loops: any chunk of events outside a slow episode; nudge resumes
  are a different valid path, not bitwise), T0129 aliases now only
  "Gamma steps", "hold of a loop"; state's save clause dropped.
  Note for L0015: T0128 (shared with L0015) was rewritten generally on
  Dec 11; its L0015 wording should still fit.

- Dec 12 09:26Z run (started by this line's timer; summary
  sessions/2026-12-12-L0029.json): all ten E0294 jobs RUNNING (2 days in).
  New tools/l0029_up_down.py (same Gamma up vs down, balanced CPU s, costly
  ev/sphere, springs) -> evidence/E0294-up-down-2026-12-12.json: f* 0.74
  down/up 0.97-1.06 from 6.95 to 5.35 and 5.05-4.9 (4.9: 334.9 up, 334.6
  down), 0.59-0.82 at 5.1-5.3. 0.84 at 4.75 0.78 x 4.7 (21 cycles). Others:
  0.65 2.66, 0.57 3.35, 0.50 2.5 (4 cycles), 0.44 2.95 at 4.6; 0.38 3.51 at
  4.55; 0.33 43,769 CPU s a cycle at 4.55 (13.3 x 4.5); 0.27 57,059 and 0.30
  61,360 from 3 cycles. Progress evidence/E0294-progress-2026-12-12.json,
  trend evidence/E0294-hold-trend-2026-12-12.json, price
  evidence/E0294-climb-price-2026-12-12.json (4,982 / 8,400 / 10,953 /
  26,970 / 30,945 / 87,936 CPU-h; climb_price now skips loops with >= 81
  steps finished, i.e. turned at 7.0), cases vs Dec 11 price
  evidence/E0294-cases-2026-12-12.json. Worst residual now 6.1% (0.84, 4.75,
  costly cycles), no gains, no positive residual. save_snapshot and
  save_excess now cope with a just-started step's stub summary.
  Checker Dec 11 answered: state now has 0.33 as dearest; `next` says which
  relabels the Dec 15 end settles (0.27, 0.30 finished 4.5 steps) and which
  not (0.33's 4.55: ~182 CPU h left, 71 h to the limit); save gaps in
  evidence/E0294-save-check-2026-12-12.json: at 09:31Z newest save 3.3 h
  old at 0.33, 2.1 h at 0.57, 1.75 h at 0.27, 1.65 h at 0.50 (lower bounds
  on the gap; Dec 11 0.27 >= 3.1 h). So a limit can lose 3+ hours in each
  of the slowest loops; once per 5-day job. 0.74 now "was growing up to 4.8".

- Dec 13 09:24Z run (started by this line's timer; summary
  sessions/2026-12-13-L0029.json): all ten E0294 jobs RUNNING (3 days in).
  Checker Dec 12: running steps now priced two ways in hold_trend, up_down,
  climb_price: newest save (high; `upper_bound`, `few_cycles` < 6) and finished
  cycles' collisions at the previous finished step's CPU per collision-per-sphere
  (`..._prev_rate`; low while that rate rises, 1.2-1.6 x a step in rising loops;
  high in a falling loop like 0.84). up_down writes `contrast` counts. case_check
  skips loops absent from the old price (0.74 turned). f* 0.74 down/up: 4.85
  0.82, 4.8 0.79, 4.75 0.86, 4.7 (3 cycles) 0.79-1.31; contrast over 45 finished
  down steps: cheap fewer at 43, costly >=5% more at 29; springs down/up
  0.73-0.86 at 4.75-4.85. 0.84 4.85 0.51-0.65 x 4.8. 0.44 into 4.65 at 1.07-1.53
  x (2 cycles). Brackets (CPU s a cycle): 0.65 16,400-19,600 (4.6, 20 cyc); 0.57
  21,400-32,200; 0.50 27,600-35,000; 0.44 16,800-24,000; 0.38 17,500-21,700; 0.33
  27,900-44,400; 0.30 24,600-34,900; 0.27 38,900-96,700. Climb price
  3,710-54,787 (prev rate) / 5,236-93,318 CPU-h (newest save); Dec 12 data with
  prev rate 3,646-54,159. Evidence: E0294-progress/hold-trend/up-down/
  climb-price/cases/save-snapshot-2026-12-13.json. Newest save 0.27 06:54Z
  (2.5 h old at 09:27Z). Wake timer set for Dec 14 ~09:30Z.

- Dec 14 09:37Z run (started by this line's timer; summary
  sessions/2026-12-14-L0029.json): all ten E0294 jobs RUNNING (4 days in).
  Frozen engine tests 74 passed (basetemp in tmp/l0029). Evidence:
  E0294-progress/hold-trend/up-down/climb-price/cases/save-snapshot/
  limit-outlook-2026-12-14.json. f* 0.74 down: 4.7 finished at 1.21 x up
  (3,311 vs 2,746 CPU s a cycle; costly cycles 2,664 vs 1,866 ev/sphere,
  springs 1.18 x); 4.65 (2 cycles) 1.09-1.87 x up. Contrast: 46 finished down
  steps, cheap fewer at 43 (all 43 of 45 above 4.7), costly >=5% more at 30.
  0.44 at 4.65 1.06-1.07 x 4.6 (8 cycles): levelled. 0.84 at 5.25 (9 cyc),
  0.64-0.94 x a step at 4.95-5.25. Others 2.3-3.6 x a step (0.30, 0.38, 0.50,
  0.57, 0.65); 0.27 38,700-72,000, 0.33 28,900-43,700 CPU s a cycle at 4.55.
  Finishing current step before the limit: 0.38, 0.65, 0.84 only. Climb
  price 3,597-55,690 (prev rate) / 4,625-83,672 (newest save) CPU-h.
  Checker Dec 13 answered: mirror_report now writes
  worst_referee_residual_all_steps (with Gamma, direction), gains and
  positive-residual counts over every step: worst 7.42% at 0.84 Gamma 4.9 up
  (4.7 5.2, 4.75 6.1, 4.8 7.3, 4.9 7.4, then down to 5.3 at 5.25), 0.74 4.75%,
  others <= 3.8%; zero gains and zero positive-residual cycles. hold_trend
  writes prev_rate_is_floor / last_rate_change / quote (["at most", x] where
  CPU per collision fell: 0.84 now). State: "2.3-3.6 at 0.30-0.65" (0.44,
  0.33, 0.27 named apart); springs claim kept to 4.75-4.85 above 4.7.

- Dec 15 08:22Z run (started by the service: E0294's ten jobs ended TIMEOUT at
  the 5-day limit, artifacts A1076-A1085; summary sessions/2026-12-15-L0029.json):
  - Third round of continuations submitted (same command, input
    <artifact>:out/loop, code c74e87a): evidence/E0294-submitted-2026-12-15.json.
    0.84's new job had already done 9 cycles of Gamma 5.3 at 08:42Z.
  - Survey jobs next to the data (176638-176647, A1086-A1095) combined into
    evidence/E0294-survey-2026-12-15.json; pinned plot redrawn. 0.27: 4.45 13.9,
    4.5 1.54, 4.55 (7 cyc) 0.10 D^2; 0.30: 4.45 0.23, 4.5 0.054; 0.33: 4.5 10.6,
    4.55 (16 cyc) 0.37; 0.44: 4.6 24.1, 4.65 (12 cyc) 25.4; 0.38/0.50/0.57/0.65
    0.04-0.10.
  - New tools/l0029_band_up_down.py -> evidence/E0294-band-up-down-2026-12-15.json:
    0.74 down/up 0.815-1.019 over 47 finished down steps (0.97-1.02 at 5.5-4.65;
    0.87-0.93 at 6.85-6.95); 0.84 0.80-1.48 (>1.1 from 5.6 to 5.35, all below
    the 0.15 threshold).
  - Reports: progress / hold-trend / up-down / climb-price / cases (vs Dec 14
    price; 0.84 rows compare descent steps to climb prices) / save-snapshot
    2026-12-15. 0.74 down 4.7 3,311 vs up 2,746 (1.21); 4.65 (19 cyc)
    4,349-4,904 vs up 3,602 (1.21-1.36). 0.84 down 6.95-5.4 0.93-1.04 x up, 5.35
    0.79. Climb price 3,706-51,136 (prev rate) / 4,746-75,781 (newest save) CPU-h.
  - Checker Dec 14 answered: mirror_report writes cost_vs_miss (every step:
    Gamma, direction, cycles, CPU s a cycle, worst miss %): at 0.84 worst
    7.2-7.4% at 4.8-5.0 vs costliest 4.65-4.7 (3.7, 5.2%); 0.74 up 4.85 4.75%,
    down 4.85 4.73%, 4.7 3.13 up / 3.14 down though cost differs. New
    tools/l0029_limit_outlook.py (remaining cycles priced by kind): on Dec 14
    data gives 0.65 "uncertain" (17.9-23.3 h vs 22.7) as the checker said; in
    fact 0.65 finished 4.6 and 1 cycle of 4.65. 0.38 and 0.84 finished as
    forecast. Outlook to Dec 20 (120 h): yes 0.74, 0.57, 0.44, 0.33; uncertain
    0.38, 0.30; no 0.50, 0.27; 0.65 and 0.84 not priced (<2 cycles).
  - Loss at this limit (tools/l0029_limit_loss.py): 11.2 CPU h over ten loops;
    0.33 3.9 h, 0.50 2.7, 0.57 1.4, 0.65 1.1, 0.30 1.0, rest < 0.6.
  - Wake timer set for Dec 16 ~08:55Z.

- Dec 15 09:27Z run (started by the service for 168944 and 176638, both
  already collected at 08:22Z; summary sessions/2026-12-15-L0029-2.json): no
  new data. Checker Dec 15 08:22Z answered. tools/l0029_band_up_down.py now
  prints each step (bv up/down, ratio, k_peak up/down) and writes
  gammas_k_peak_differs and patterned-one-way lists (cut 0.15) ->
  evidence/E0294-band-up-down-2026-12-15-wavelength.json. 0.84 down/up 1.10-1.48
  at 5.75-5.35; k down 5 vs up 4 at 5.5-5.7, 4 vs 3 at 5.35-5.4 (5.45: 4/4);
  ~1.0 at 6.4-5.8. After the turn: 0.74 0.815-0.93 at 6.95-6.3, 0.84 0.80-0.94
  at 6.95-6.65 (likely lag). No step patterned in one direction only. New term
  T0131 "Pattern cut-off" (0.15; 'unpatterned'; 'flat' only < 0.002): Gamma 4.5
  layers are "unpatterned, weak squares", never "flat". Budget: program check's
  week sums only outcome records (none yet for E0274/E0294); loop jobs ended in
  the last 7 days 2,400 CPU h (evidence/E0294-cpu-week-2026-12-15.json). State
  rewritten, 378 words, job logistics moved to next.

- Dec 16 09:08Z run (started by this line's timer; summary
  sessions/2026-12-16-L0029.json): all ten E0294 third-round jobs RUNNING
  (~1 day in), all saved past their resume point (oldest newest save 0.33
  05:52Z). Evidence: E0294-save-snapshot/progress/hold-trend/up-down/
  climb-price/cases/limit-outlook/cpu-week-2026-12-16.json. f* 0.84 down ran
  5.3 -> 4.85 in a day: down/up balanced CPU 0.56 (5.3), 0.40, 0.45, 0.46,
  0.58, 0.73 (5.05), then 0.90-0.94 (5.0-4.85, 4.9 0.86); costly ev/sphere also
  lower at 5.05-5.3. 0.74 down: 4.65 finished 1.38 x up (4,985 vs 3,602), 4.6
  (9 cyc) 1.56-1.80; contrast 47 finished down steps, costly >=5% more at 31.
  Climb: 0.27/0.30/0.50/0.57 2.4-3.7 x a step; 0.44 4.65 1.08-1.13 x, 0.65 4.65
  1.18-1.38 x 4.6; 0.38's 3rd cycle at 4.6 >= 82,082 CPU s unfinished. Price
  3,649-49,373 (prev rate) / 5,129-82,055 (newest save) CPU-h. Outlook (95 h
  left): yes 0.74 0.57 0.44 0.33; uncertain 0.30; no 0.65 0.50 0.38 0.27.
  Worst miss 7.42% (0.84 4.9 up); 0.84 down 7.15% at 4.85; no gains.
  Checker Dec 15 09:27Z answered: state stmt 2 (both drop below cut-off at
  5.6; wave fits one more time at 5.5-5.7, 5.35-5.4, same at 5.45); new
  tools/l0029_cpu_window.py: CPU inside the last 7 days 1,675 h (16.8%).
  State now 411 words (over the 400 target; trim next update).

- Dec 17 09:20Z run (started by this line's timer; summary
  sessions/2026-12-17-L0029.json): all ten E0294 jobs RUNNING (~2 days in),
  all saved past their resume point (oldest newest save 0.38 06:15Z).
  Evidence: E0294-save-snapshot/progress/hold-trend/up-down/climb-price/
  cases/limit-outlook/cpu-week-2026-12-17.json. Only 0.84 finished a step
  (down 4.8: 0.86 x up); 0.84 down 4.75 (11 cyc) 0.72-0.96 x up, not yet
  dearer. 0.74 down 4.6 (22 cyc) 1.74-1.80 x up. Checker Dec 16: up_down now
  writes down_over_up_springs and down_over_up_events_balanced; cost follows
  springs (0.84 5.25: cost 0.40, springs 0.30, collisions 0.69; 0.74 4.6: 1.74-1.80,
  1.73, 1.54). 0.74 coming down: cheaper 5.1-5.3 (0.59-0.82) and 4.75-4.85
  (0.79-0.86), equal 4.9-5.05 (1.00-1.05), dearer 4.7 1.21, 4.65 1.38, 4.6.
  Climb ratios a step (hold_trend quote): 0.65 4.65 1.18-1.63 (7 cyc), 0.57
  4.6 2.88-3.83, 0.50 4.6 2.78-3.67, 0.44 4.65 1.10-1.14, 0.38 4.6 1.82-2.62
  (4 cyc), 0.33 4.55 9.3-13.0 (4.5 only partly costly), 0.30 4.55 2.36-3.37,
  0.27 4.55 2.48-4.26. CPU s a cycle: 0.27 39,061-67,185; 0.33 30,617-42,736;
  0.38 38,382-55,125; 0.50 34,057-44,890. case_check vs Dec 16 price: no
  climbing step new since, empty. Price 3,843-54,881 (prev rate) /
  4,938-82,928 (newest save) CPU-h. Outlook (71 h left): yes 0.84 0.74 0.57
  0.44 0.33; uncertain 0.30; no 0.65 0.50 0.38 0.27. Worst miss 7.42% (0.84
  4.9 up), no gains. CPU last 7 days 1,678 h (16.8%). State rewritten to 337
  words (Dec 16 per-step ratios moved here). Fixed before commit: the first
  draft of the state called 0.27 unpatterned at 4.5 (it was 1.54, above the
  cut-off; 0.10 in its running 4.55 step).

- Dec 18 09:28Z run (started by this line's timer; summary
  sessions/2026-12-18-L0029.json): all ten E0294 jobs RUNNING (~3 days in),
  all saved past their resume point (oldest newest save 0.27 06:48Z).
  Evidence: E0294-save-snapshot/progress/hold-trend/up-down/spring-gap/
  climb-price/cases/limit-outlook/cpu-week-2026-12-18.json. Finished since
  Dec 17: 0.84 down 4.75 (0.87 x up; springs 0.84, collisions 0.88), 0.74
  down 4.6 (1.79; springs 1.72, coll 1.55), 0.44 up 4.65 (18,050 s/cycle,
  1.15 x 4.6). Running: 0.84 down 4.7 (8 cyc) cost 0.79-1.00 x up, springs
  0.77, coll 0.84 -> not dearer so far (newest-save cost inflated by the
  mid-cycle save; counts are not). 0.74 down 4.55 (20 cyc) 1.61-1.76 x up
  (springs 1.59, coll 1.35); 0.74 down 4.55 is 0.55 x its 4.6 (way up also
  fell 4.6 -> 4.55: 3,617 -> 2,198). 0.38 still 4 cycles at 4.6, CPU
  220,498 -> 317,184 s (its 5th, costly cycle > 26.9 CPU h so far).
  New tools/l0029_spring_gap.py (checker Dec 17): |springs - collisions|
  ratio gap 0.02-0.39 at 5.05-5.5, 0.00-0.12 at 4.7-5.0, 0.16-0.24 at
  4.55-4.65 -> state says springs lead above 5.05 and below 4.7, move
  together 5.0-4.7. State stmt 4 fixed (0.74 cheaper 5.1-5.3, not 5.05).
  Climb price 3,829-55,166 (prev rate) / 5,064-85,234 (newest save) CPU-h.
  Outlook (47 h left): yes 0.84 0.74 0.57 0.33; uncertain 0.30; no 0.65
  0.50 0.38 0.27; 0.44 not priced (1 cycle of 4.7, 23,001 s; 24 more would
  not fit). case_check: nothing to compare (0.44's 4.7 has 1 cycle). Worst
  miss 7.42% (0.84 4.9 up), no gains. CPU last 7 days 1,678 h (16.8%).
  State 378 words. Timer set Dec 19 09:15Z.

- Dec 19 09:29Z run (started by this line's timer; summary
  sessions/2026-12-19-L0029.json): all ten E0294 jobs RUNNING (~4 days in),
  all saved past their resume point (oldest newest save 0.38 07:30Z).
  Evidence: E0294-save-snapshot/progress/hold-trend/up-down/spring-gap/
  climb-price/cases/limit-outlook/cpu-week-2026-12-19.json and
  E0294-cycle-cpu-038-2026-12-19.json. 0.84 down 4.7 (24 cyc): cost 0.90-1.02
  x up (prev rate / newest save), springs 0.91, coll 0.96 balanced (costly-cycle
  ev/sphere 1.08) -> not dearer, unlike 0.74 (1.21 at 4.7). 0.74 down finished
  4.55 at 1.58 (springs 1.58, coll 1.33), then 4.5 0.80, 4.45 0.75, 4.4 0.87,
  4.35-3.8 1.0-1.18 (cheap steps, 26-40 CPU s a cycle), 3.75-3.0 1.00-1.08;
  below 3.0 no way-up partner; reached step-170 Gamma 2.5 (cost rising as
  Gamma falls: 51 s at 2.85 -> 140 s at 2.55). Contrast 0.74: 80 finished down
  steps, costly >=5% more at 44, cheap fewer at 57. Spring gap: 5.05-5.5
  0.02-0.39, 4.7-5.0 0.00-0.12, 4.4-4.65 0.10-0.25. Climb quote (x a step):
  0.65 4.65 1.16-1.31, 0.57 4.6 2.96-4.0, 0.50 4.6 2.89-4.2, 0.44 4.7
  0.90-1.01, 0.38 4.6 2.29-3.15, 0.33 4.55 9.5-13.1, 0.30 4.55 2.37-3.5, 0.27
  4.55 2.47-3.73. Newest-save CPU s a cycle 18,251 (0.44) to 66,179 (0.38).
  New tools/l0029_cycle_share.py (checker Dec 18: costly cycle apart from the
  mean): bounds on single cycles from the daily save snapshots: 0.38 cycle 5
  at 4.6 took 26.9-71.8 CPU h. Price 3,780-57,924 (prev rate) / 4,720-82,599
  (newest save) CPU-h. Outlook (23 h left): yes 0.84 0.57 0.33; no 0.65 0.50
  0.44 0.38 0.30 0.27; 0.74 not priced (1 cycle of 2.5). case_check vs Dec 18
  price: 0.44 4.7 1.01 x low/peak46/flat465/plateau46, 0.88 x mid/high. Worst
  miss 7.42% (0.84 4.9 up), no gains, no positive residuals. CPU last 7 days
  1,679 h (16.8%). Disk free 40.0 GiB (42.9 GB) at the 40 floor (shared disk).
  State 399 words. No daily timer: the jobs' end starts the next run;
  fallback timer Dec 20 ~10:30Z.

- Dec 20 08:34Z run (started by the service: E0294's third-round jobs ended
  TIMEOUT at the 5-day limit, artifacts A1100-A1109; summary
  sessions/2026-12-20-L0029.json):
  - Fourth round submitted 08:36-08:46Z (same command, input <artifact>:out/loop,
    --tree grapenuts=sequel-data/grapenuts:6424052; tools/ramp.py and
    gn_field_recorder.py unchanged since c74e87a): evidence/E0294-submitted-2026-12-20.json.
    Helper: tmp/l0029/resub.sh JOB (reads the job record's command[2] and
    artifact). 0.74 had finished one more cycle of 2.1 by 08:54Z.
  - Surveys 180611-180631 (A1110-A1119) -> evidence/E0294-survey-2026-12-20.json;
    band up/down evidence/E0294-band-up-down-2026-12-20.json; pinned plot redrawn.
    0.84 down 5.05-4.7 below cut (0.022-0.116; 4.65 running 0.135) where up was
    0.155-0.635 (5.0-4.7): ratio 0.10-0.18; growing back each step. 0.84
    k down 4-5 vs up 3-4 at 5.15-5.7 (k_peak differs list). 0.74 down/up
    0.948-1.059 at 6.25-4.0; 1.08-1.50 at 3.95-3.2; 3.0-3.15 "patterned down not
    up" but up 3.0 was the run's first step from rest (not fair). 0.74 down
    falls below cut at 2.95 (0.140), 0.0079 at 2.15, 0.0065 at 2.1 (running).
    Climbing (last finished / running): 0.65 4.6 0.049 / 4.65 0.069; 0.57 4.6
    0.054 / 4.65; 0.50 4.55 0.050 / 4.6 0.060; 0.44 4.65 25.5 / 4.7 26.6 (k 1);
    0.38 4.55 0.058 / 4.6 0.100; 0.33 4.55 0.160 (just above cut) / 4.6 0.201;
    0.30 4.5 0.054 / 4.55; 0.27 4.5 1.54 / 4.55 0.099.
  - New tools/l0029_kink_check.py on fetched fields (0.44 up 4.6, 4.65; 0.74 up
    and down 4.65): box-wide mode flips sign every cycle at phases 0, 2, 3
    (24/24 pairs, lag-1 correlation -1.0), amplitude 6.3-6.6 D (0.44), 2.2-2.6 D
    (0.74); boundary jump ~1 cell (2.5 D) = whole half-to-half difference ->
    kink (T0072). evidence/E0294-kink-check-2026-12-20.json. PNGs not kept.
  - New tools/l0029_residual_split.py (checker Dec 19 finding 3):
    referee miss = springs' dissipation share to within 1.4 points (the two use different denominators); with
    springs counted 1e-5 (Gamma 3-4) to 2.5e-4 (0.74, 2.1). 0.74 from 3.0 to
    2.1: miss x10 (1.19 -> 12.16%), springs-counted x16, cost per cycle x16
    (40.5 -> 647 s): not faster than the cost, so no blocker.
    evidence/E0294-residual-split-2026-12-20.json.
  - Reports: progress / up-down / spring-gap / hold-trend / save-snapshot /
    limit-loss (6.5 CPU h over ten loops; tool now skips running jobs and takes
    an end date) / climb-price (4,248-63,669 prev rate, 5,126-84,210 newest
    save) / limit-outlook (119 h: yes 0.84 0.74 0.65 0.44 0.30; uncertain 0.50
    0.27; no 0.38; 0.57 0.33 not priced) / cpu-week (1,674 h, 16.7%), all
    2026-12-20. 0.84 down 4.7 finished 0.99 x up; 4.65 (9 cyc) 1.26-1.67.
  - State cut to 336 words (checker Dec 19 findings 1-3). B0023: home disk
    42.4 GB = 39.5 GiB, under the floor if GiB is meant; this line uses no
    space there. Timer Dec 21 ~09:00Z.

- Dec 20 10:04Z run (service, for jobs already collected by the 08:34Z run;
  summary sessions/2026-12-20-L0029-2.json): save snapshot
  evidence/E0294-save-snapshot-2026-12-20-2.json: 0.84 (4.65 down c9->11),
  0.74 (2.1 c18->24), 0.44 (4.7 c11->12) saved past their resume point; the
  other seven not yet (cycles 5-22 CPU h; logs show clean start, RUNNING).
  Checker Dec 20 answered: (1) kink check on 0.84 fields 4.7/4.9 up/down
  (A1100, fetched) -> evidence/E0294-kink-check-084-2026-12-20.json; new
  tools/l0029_kink_split.py (static = mean, alternating = mean |s_i-s_i+1|/2,
  first/last 10 cycles) -> evidence/E0294-kink-split-084-2026-12-20.json.
  Up: swaps 24/24, alt 0.42 D (4.7) / 0.28 D (4.9), static ~0.0-0.25. Down:
  alt 0.04-0.06 D, static tilt 0.22-0.29 D; alt grows ~10% first10->last10.
  Jump/halves unreliable at these amplitudes (0.86-1.96 either way).
  Reference: 0.74 alt 2.41 D, 0.44 6.35-6.57 D. (2) state stmt 1 rewritten by
  frequency group (low three lose 4.35-4.55; 0.50/0.57/0.65 weak near
  3.95-4.1; 0.38 by 4.25; 0.44/0.74/0.84 box-long through 4.5); stmt 3:
  0.74 down box-long to 3.7, k 5-6 below. (3) D0307: audit leftover 1e-5 to
  2.5e-4 vs 1e-8 tolerance = known limit, no grapenuts claim. (4) 0.84 4.65
  down 11 cycles: 1.29 (prev rate) - 1.43 (newest save) x up
  (evidence/E0294-up-down-2026-12-20-2.json). State 448 words (over the 340
  aim: cut at next run).

- Dec 20 11:11Z run (service, fallback timer for the Dec 20 limit, already
  collected at 08:34Z; summary sessions/2026-12-20-L0029-3.json): all ten
  RUNNING. evidence/E0294-save-snapshot-2026-12-20-3.json and
  E0294-save-check-2026-12-20-3.json (vs round-3 final rows = resume points):
  saved past resume 0.84 (11 cyc, 10:49Z), 0.74 (now step-179 Gamma 2.05, 4
  cycles, 926 CPU s a cycle vs 647 at 2.1), 0.65 (10:12Z), 0.57 (11:01Z), 0.44
  (12 cyc), 0.27 (09:50Z, CPU up inside cycle 16). Not yet: 0.30 (35,004 CPU s
  a cycle), 0.33 (25,538), 0.38 (80,767), 0.50 (49,884), about 2.5 h in:
  none expected yet. Checker Dec 20-2 answered in the state: 0.84 down
  swapping part grows within a step at 4.7 (0.056->0.062, 0.039->0.043) but
  shrinks at 4.9 (0.037->0.032, 0.051->0.048) as up does (0.293->0.273): no
  regrowth shown; tilt down 0.22-0.28 (4.7), 0.12-0.17 (4.9), up 0.14-0.25 at
  4.9; only the tilt grows within a step at both. Wording rule: call f* 0.84's
  way-up wave "a box-long wave that swaps sides every cycle", not a kink,
  until a boundary measure that works at a third of a diameter shows a sharp
  edge. Line records stamped from the clock (11:15:05Z). State 394 words.

- Dec 21 09:10Z run (service timer, daily report; summary
  sessions/2026-12-21-L0029.json): all ten RUNNING. Reports 2026-12-21:
  progress, up-down, spring-gap, hold-trend, residual-split, save-snapshot
  (a, b-f), limit-outlook (95 h: yes 0.84 0.74 0.65 0.44; uncertain 0.50; no
  0.57 0.38 0.27; 0.33 0.30 not priced), cpu-week (1,676.6 h, 16.8%).
  - New tools/l0029_step_cycles.py -> evidence/E0294-step-cycles-084-2026-12-21.json:
    0.84 expensive-cycle springs made, first3 -> last3: up 4.65 113.0M ->
    113.4M (x1.00), up 4.7 x0.97; down 4.75 53M -> 66M (x1.24), 4.7 82M ->
    117M (x1.43), 4.65 (19 cyc) 144M -> 179M (x1.24); down 4.65 last3 / up
    4.65 = 1.58. Cost down/up at 4.65 1.6 (balanced). Pattern unknown until
    fields (Dec 25). Contacts at down 4.7's end ~ up's, yet band variance was
    0.116 vs up's higher: contacts don't track band variance one for one.
  - 0.74: 2.1 686 s/cycle, 2.05 960, 2.0 1,994, 1.95 3,913 (2 cyc). Referee
    miss 12.8 -> 14.6 -> 17.7 -> 17.5%; springs-counted 2.48e-4 -> 3.02e-4
    -> 3.96e-4 -> 3.91e-4 (x1.6 from 2.1 to 2.0 vs cost x2.9): no blocker, no gains.
  - Checker Dec 20-3 finding 1 (silent loops): all four saved past resume
    (0.30 now step 4.6, 0.33 4.6 c1 cpu 107,604, 0.38 c8, 0.50 c17). New
    tools/l0029_save_gaps.py over six syncs 09:11-10:20Z ->
    evidence/E0294-save-gaps-2026-12-21.json. CPU min between consecutive
    saves: 0.84 36-37, 0.74 15-28, 0.44 34-38, 0.65 88, 0.57 117, 0.50 138,
    0.30 139. No save by 10:20Z: 0.33 163 min, 0.27 133, 0.38 115. Mean
    expensive-cycle frame (1/32) 9-69 min; 0.33's gap = 3.5x its mean
    expensive frame (frame cost bunched). Engine saves only at frame
    boundaries (grapenuts scripts/sequel_long_contact.py save_inside_cycle),
    so lost work on a stop can be > 2.7 h. Proposed (not done): save by CPU
    time inside a frame.
  - B0023 update: home disk 41.2 GB = 38.4 GiB free.
  - Timer Dec 22 ~09:00Z.

- Dec 22 09:10Z run (service timer, daily report; summary
  sessions/2026-12-22-L0029.json): all ten RUNNING (2 days in). Reports
  2026-12-22: progress, up-down, spring-gap, hold-trend, residual-split,
  save-snapshot, save-gaps (one sync), limit-outlook (71.4 h: yes 0.84 0.74
  0.44; no 0.57 0.50 0.38 0.33 0.30 0.27; 0.65 just started 4.7), cpu-week
  (1,678.9 h, 16.8%), step-cycles-084.
  - 0.84: down 4.65 finished: cost 1.55 x up (springs 1.48, coll 1.38);
    costly springs first3 144M -> last3 181M (x1.26) but last eight 176-185M:
    levelled, 1.6 x up's 113M. Down 4.6: 4 cyc, costly 193M, 161M vs up
    ~107M; cost 1.94-2.09 x up. 4.6 down finishes in ~56-60 h.
  - 0.74: 1.95 at 22/25 cyc, 4,265 s/cycle (2.14 x 2.0). Collisions/sphere
    within the step 1,404 -> ~2,000-2,100, still rising. New
    tools/l0029_flat_price.py -> evidence/E0294-flat-price-074-2026-12-22.json:
    1.9-1.7 at ratio 2.14: 102 d (151 d with up to 2.3, up priced = down,
    assumed); ratio 2.11: 96/143 d; ratio 1.5: 25/42 d. Springs-counted
    leftover 4.31e-4 = 0.27% of spring share 15.86% (2.0: 0.26%): follows
    springs (checker Dec 21 finding 4). New question to Chris: turn 0.74 back
    up at the Dec 25 limit or continue to 1.7 (default continue).
  - 0.65 finished 4.65 (26,012 s/cycle), started 4.7 09:02Z. 0.44 4.7 flat
    vs 4.65 (0.92), ~13 h left.
  - Save gaps at 09:11:49Z: 0.38 303 min since last save (3.7 x mean costly
    frame), 0.27 274 (4.4 x), 0.30 131, 0.57 98, 0.33 73, 0.50 70.
    Second sync 09:50Z (save-snapshot-2026-12-22-b): 0.38 saved 09:24Z
    (gap 315 CPU min), 0.27 09:37Z (298), 0.57 121.
  - Checker Dec 21: (1) priced, number in state, question asked; (2) 4.65
    finished, 1.55 quoted; (3) cycle-by-cycle compare planned at Dec 25;
    (4) leftover vs spring share in state; (5) state 366 words, stmt 5 split
    (0.74 cost moved to its own), 0.74 up-vs-down 6.25-3.2 dropped.
  - B0023 update: 38.1 GB = 35.5 GiB free. Pytest basetemp now under
    sequel-data/tmp (review discrepancy). Timer Dec 23 ~09:00Z.

- Dec 23 09:11Z run (service timer, daily report; summary
  sessions/2026-12-23-L0029.json): all ten RUNNING (3 days in). Reports
  2026-12-23: progress, up-down, spring-gap, hold-trend, residual-split,
  save-snapshot (a, b), save-gaps (two syncs 09:11:47Z, 09:16:07Z),
  limit-outlook (47.4 h: yes 0.84 0.74; no the other eight), cpu-week
  (1,679.0 h, 16.8%), step-cycles-084, flat-price-074.
  - 0.84 down: 4.65 costly springs 140 146 145 155 165 169 176 180 180 185
    177 182 M: level only over the last SIX (checker Dec 22 finding 2;
    "eight" was wrong). 4.6 down (12 cyc): 193 161 184 190 200 218 M vs up
    4.6 93-114 M (first cycle 49 aside): climbing again, ~2x up. Cost 2.07
    (prev rate) - 2.2 (newest save) x up. 4.6 finishes in ~38-40 h.
  - 0.74: 1.95 finished 4,347 s/cycle (2.18 x 2.0). 1.9 at 10 cyc: 7,096
    s/cycle (1.63 x 1.95), events/sphere 2,201 -> 2,870-3,030, still rising:
    ratio provisional. Reprice: r 1.63 -> 33.6 d to 1.7 / 56.2 with up; r
    1.91 -> 53.9 / 84.4; r 1.5 (unmeasured floor, checker finding 1) 26.3 /
    45.8. Springs-counted leftover 4.11e-4 at 1.9 (spring share 15.3%).
    1.9 finishes in ~25-30 h.
  - Climbing: 0.44 at 4.75 (4.7 done; 5.7 h/cyc), 0.65 4.7 (11.6), 0.57
    4.65 (12.5), 0.50 4.6 c20 (14.5), 0.38 4.6 c10 (20.6), 0.33 4.6 c3
    (37), 0.30 4.6 c2 (28.8), 0.27 4.55 c18 (16.3).
  - Save gaps (all ten listed, checker finding 4), at the last sync
    09:30:30Z: 0.30 258 min, 0.33 165, 0.27 164, 0.57 124, 0.38 78, 0.84 28,
    0.65 16, 0.44 14, 0.74 13, 0.50 2 (saved after 200 CPU min).
  - pytest (--basetemp sequel-data/tmp/l0029, `timeout 300`) cut off at ~87%,
    no failure shown: give it 600+ s next time (2-core pod).
  - Checker finding 3: the Dec 5 question had already been closed on Dec 5;
    only the f* 0.74 question is open, so no overlap remains.
  - B0023 update: 36.9 GB = 34.4 GiB free. Timer Dec 24 ~09:00Z.
  - Correction (checker Dec 23 finding 5): the save gaps used syncs
    09:11:47Z and 09:30:30Z (snapshots 09:14:48Z, 09:30:53Z); the 09:16Z
    sync went unused. The summary's `ended` (09:31:09Z) came before the
    final commit (09:33:24Z): take `ended` after the commit.

- Dec 24 09:14Z run (service timer, daily report; summary
  sessions/2026-12-24-L0029.json): all ten RUNNING (4 days in). One sync
  at 09:14:25Z (`date -u` just before `program jobs`). Reports 2026-12-24:
  progress, up-down, spring-gap, hold-trend, residual-split,
  save-snapshot, save-gaps, limit-outlook (23.4 h: yes 0.84 0.74; no the
  other eight), cpu-week (1,678.9 h, 16.8%), step-cycles-084,
  step-cycles-074, flat-price-074 (now takes extra ratios on the command
  line), and two new ones:
  - New tools/l0029_finish_trend.py (checker Dec 23 finding 1: price a
    running step's rest from the trend of its latest cycles, not the step
    mean) -> evidence/E0294-finish-trend-084-2026-12-24.json: 0.84 4.6
    down, 20/25 cyc, CcCcC left: 18.1-19.8 h (stay-latest to trend over all
    cycles) vs 23.4 h left; at 3.0 s per event-per-sphere (checker's
    figure) ~20.6 h. Margin ~3-5 h. Costly springs at 4.6 down: 193 161
    184 190 200 218 208 207 226 216 M; last five 207-226 (level ~215),
    last3/up last3 = 216.5/106.5 = 2.03. Cost 2.16 (prev rate) - 2.22
    (newest save) x up. If it stops short: compare finished cycles, finish
    the step in round five.
  - 0.74 1.9 NOT finished (21/25 at sync; 7.3-9.6 h left, i.e. ~17-19Z
    Dec 24): evidence/E0294-ratio-074-2026-12-24.json: 1.73 x 1.95 so far,
    whole step 1.70-1.77 (checker's 1.6-1.75 range, top of it). Events
    ratio 1.49; CPU per event-per-sphere 2.22 -> 2.58. Price (flat-price
    2026-12-24): r 1.70 39.2 d to 1.7 / 64.9 with up; r 1.77 44.4 / 72.2;
    r 1.955 (mean of last two) 61.0 / 94.9; r 1.5 floor 26.9 / 47.4.
    Audit at 1.9: referee 18.4%, springs-counted 4.12e-4 (spring share
    15.5%), no gains. 1.85 will get ~3-4 cycles before the limit.
  - Climbing: 0.44 4.75 c10 (3.6 h/cyc, falling x0.78), 0.65 4.7 c6
    (8.1), 0.57 4.65 c9 (12.6), 0.50 4.6 c22 (14.4), 0.38 4.6 c10 (22.8),
    0.33 4.6 c3 (47.6), 0.30 4.6 c4 (20.1), 0.27 4.55 c19 (17.6). 0.65 worst
    referee 6.42% at 4.7 up (spring share 6.02%, springs-counted 1.25e-4).
  - Save gaps at 09:14:25Z: 0.30 293 min, 0.33 270, 0.38 180, 0.50 63,
    0.27 40, 0.44 27, 0.84 22, 0.57 12, 0.65 7, 0.74 2.
  - Checker Dec 23: (1) finish repriced from trend; (2) 0.74 ratio given
    as a range 1.70-1.77; (3) Dec 5 question closed in this summary's
    questions_closed (replaced by the f* 0.74 question); (4) state
    rewritten, 325 words; (5) corrected above.
  - pytest (--basetemp tmp/l0029, timeout 900) killed by the tool's ~10 min
    background limit at ~73%, no failure shown, stuck on one test (Dec 23:
    87%). Next time run it in the foreground with a 600 s Bash timeout and
    `-x --durations=10`, or skip if no engine code changed.
  - B0023 update: 36.8 GB = 34.2 GiB free. Fallback timer Dec 25 10:59Z
    (the jobs' end should start the run first).

- Dec 25 08:49Z run (started by the service: round-four jobs ended TIMEOUT
  at the 5-day limit, A1129-A1138; summary sessions/2026-12-25-L0029.json):
  - Fifth round submitted 08:50-08:57Z (same command, helper
    tmp/l0029/resub.sh loops over the ten job records; scratch, recreate):
    0.84 190611 (A1129), 0.74 190612 (A1130), 0.65 190613 (A1131), 0.57
    190614 (A1132), 0.50 190616 (A1133), 0.44 190619 (A1134), 0.38 190620
    (A1135), 0.33 190621 (A1136), 0.30 190624 (A1137), 0.27 190625 (A1138).
    Positions at the limit: 0.84 4.55 down c3; 0.74 1.85 down c5; 0.65 4.7
    c12; 0.57 4.65 c11; 0.50 4.6 c22; 0.44 4.75 c18; 0.38 4.6 c11; 0.33 4.6
    c5; 0.30 4.6 c4; 0.27 4.55 c21 (evidence/E0294-progress-2026-12-25.json).
    Round four: 10 x 120.0 CPU-h = 1,200 CPU-h (job records).
  - Surveys 190627-190644 (A1139-A1148) -> evidence/E0294-survey-2026-12-25.json;
    band up/down evidence/E0294-band-up-down-2026-12-25.json. 0.84 down
    4.75 0.087, 4.7 0.116, 4.65 0.142, 4.6 0.156, 4.55 (3 cyc) 0.156 vs up
    0.60-0.78: ratio 0.145-0.216, levelling. 0.74 down 2.0-1.85 0.0054-0.0058
    (flat). Climbing: 0.65 4.7 0.102, 0.57 4.65 0.072, 0.50 4.6 0.062, 0.44
    4.75 27.1, 0.38 4.6 0.102, 0.33 4.6 0.201, 0.30 4.6 0.194, 0.27 4.55 0.099.
  - Kink check/split on fetched 0.84 fields (A1129 up 4.6/4.65 = step-032/033,
    down 4.65/4.6 = step-127/128; sha256 in the evidence):
    evidence/E0294-kink-check-084-2026-12-25.json, -kink-split-. Up: swaps
    24/24, alt 0.29-0.55 D at phases 0,2,3, static <0.1. Down: 0/24 swaps,
    static tilt 0.26-0.34 D, alt 0.00-0.07, no growth first10 -> last10.
  - Contacts (evidence/E0294-step-cycles-084-2026-12-25.json, up-down):
    4.6 down costly springs 193 161 184 190 200 218 208 207 226 216 232 242
    241 M: did NOT level (Dec 24 said ~215; wrong); cost 2.30 x up, springs
    2.09 x, events 1.85 x. 4.55 down first costly cycle 113 M, 4,284
    events/sphere (4.6 last 8,175): 1.6 x up events, 1.34 x springs; one cycle.
  - 0.74 reprice (evidence/E0294-flat-price-074-2026-12-25.json): 1.9 whole
    step 7,348.3 s/cycle = 1.691 x 1.95 (projected 1.70-1.77; checker
    1.73-1.77: came in just under). Finished-step ratios 2.08, 2.18, 1.69;
    mean of last two finished 1.935. Days to 1.7 / with up to 2.3: r 1.5
    26.0/46.6, 1.69 33.4/56.6, 1.77 36.9/61.3, 1.935 45.0/71.9, 2.0
    48.6/76.5. 1.85 (5 cyc) 11,340 s/cycle = 1.54 x (provisional; within-step
    cost has risen in every earlier step), ~63 h left -> ~Dec 27 23Z.
  - Pinned plot redrawn; tools/l0029_phase_diagram.py floor now min(0.01,
    lowest completed / 2), legend given more room.
  - Checker Dec 24: (1) repriced from the finished step, range with
    two-step mean in state; (2) settled by the finished step (1.69); (3)
    engine tests: no engine or ramp code changed since c74e87a, so not run;
    from now on run only when engine/ramp code changes (then as a Hatteras
    job, `-x --durations=10`, to name any hanging test).
  - B0023 update: 37.0 GB = 34.5 GiB free. Timer Dec 26 ~09:12Z.

- Dec 25 09:55Z run (second today, started by the service for the same ended
  jobs the 08:49Z run had already collected: 180601-180610, surveys 190627-190641;
  summary sessions/2026-12-25-L0029-2.json). No new data; ten fifth-round jobs
  RUNNING (~1 h in). Answered checker Dec 25 review (all figures reproduce):
  (1) contacts down/up springs 0.83 (4.8) 0.84 (4.75) 0.96 (4.7) 1.48 (4.65)
  2.09 (4.6, ~2.2 at step end) 1.34 (4.55, 3 cyc): a surge, not the down state;
  also 0.3-0.4 at 5.2-5.25 down. (2) band down rose every step since 5.0:
  0.021 0.031 0.040 0.052 0.067 0.087 0.116 0.142 0.156 (5.0..4.6), ratio
  0.10 -> 0.22; tilt grew 0.314->0.327 (4.65), 0.335->0.343 (4.6): slow regrowth
  open. (3) f* 0.30 4.6 0.194 (5 cyc), 0.33 4.6 0.201 (6 cyc), above 0.15 cut.
  (4) 0.74 price range now 26.0-45.0 d, 46.6-71.9 with up (low end is the
  r 1.5 case; at the measured 1.54: 27.6 / 48.7; at 1.935: 45.0 / 71.9).
  State rewritten (429 words; trim toward ~340 next time).

- Dec 25 11:08Z run (third today, the Dec 24 fallback timer for the Dec 25
  limit; summary sessions/2026-12-25-L0029-3.json). Nothing to collect: ten
  fifth-round jobs RUNNING ~2 h 15 m. Answered checker review
  reviews/2026-12-25-L0029-2.json: (1) state now says 0.84's down branch
  crossed the 0.15 cut-off at 4.6 (0.156) while ~1/5 of the way up's;
  "weaker than the way up", not "weak". (2) Price ranges above relabelled
  with the ratio each was computed at (1.5 -> 26.0/46.6; 1.543 -> 27.6/48.7;
  1.617 -> 30.4/52.5; 1.935 -> 45.0/71.9). Daily timer Dec 26 ~09:12Z still set.

- Dec 26 09:23Z run (service timer, daily report; summary
  sessions/2026-12-26-L0029.json): all ten RUNNING (~1 day in). One sync at
  09:23:47Z. Reports 2026-12-26: progress, up-down, step-cycles-084 (4.55 and
  4.6 down), step-cycles-074 (1.85), hold-trend, save-snapshot, save-gaps,
  flat-price-074, cpu-week (1,676.8 h, 16.8%).
  - 0.84 4.55 down, 15 cyc: costly springs 113 118 121 117 129 126 131 M
    (last3/first3 1.10) vs 4.6 down 161-242 M: stays ~half of 4.6. But vs up
    4.55: springs 2.01 x, events 1.75 x, cost 2.48 x (prev-rate 2.45). The
    Dec 25 "1.3 x in first cycles" came from 3 cycles and did not last.
    Costly events/sphere 4,284 -> 4,791. Residual ~3.0-3.3%, no gains.
  - 0.74 1.85 down, 12/25 cyc: 11,971.5 s/cycle (newest save) = 1.63 x 1.9
    (7,348.3). Costly events/sphere 3,706 -> 4,391, still rising. Price
    (days to 1.7 / with up to 2.3): r 1.5 26.5/47.9; r 1.629 31.6/54.9; r
    1.66 32.9/56.7; r 1.935 46.6/74.7. 13 cycles left at >= 12,000 s -> 
    ~Dec 28 05Z or later.
  - Climbing: 0.44 finished 4.75 (11,620 s/cycle, 0.71 x 4.7), started 4.8;
    0.65 4.7 c16; 0.57 4.65 c13; 0.50 4.6 c24; 0.38 4.6 c12; 0.33 4.6 c5 (no
    cycle in a day); 0.30 4.6 c5; 0.27 4.55 c23.
  - Save gaps at sync: 0.33 271 min, 0.38 242, 0.50 98, 0.57 56, 0.30 51,
    0.65 45, 0.74 15, 0.27 12, 0.44 5, 0.84 0.
  - Checker Dec 25 third review: contacts statement now ends "while the
    pattern grew from about an eighth to a fifth of the way up's"; state
    382 words (still above ~340).
  - B0023 update: 36.8 GB = 34.3 GiB free. Timer Dec 27 ~09:20Z.

- Dec 27 09:32Z run (service timer, daily report; summary
  sessions/2026-12-27-L0029.json): all ten RUNNING (~2 days in). Sync
  09:33-09:34Z. Reports 2026-12-27: progress, up-down, step-cycles-084 (4.55,
  4.5 down), step-cycles-074 (1.85), hold-trend, save-snapshot + save-gaps,
  flat-price-074 (extra 1.5 1.935), climb-price, cpu-week (1,678.6 h, 16.8%),
  and new step-days (tools/l0029_step_days.py HOLD_TREND CLIMB_PRICE OUT:
  days per 25-cycle step at each loop's present cost).
  - 0.84 finished 4.55 down: costly springs 113-131 M flat (last3/first3
    1.035); vs up 4.55 springs 2.06 x, cost 2.47 x, costly events 1.68 x;
    0.65 x the 4.6 down step's cost. 4.5 down c2: first costly cycle 152 M
    springs, 5,464 events/sphere; 9.4 x up's springs (up 4.5 was cheap, 8.6
    M/cycle). ~2.1 days left in 4.5.
  - 0.74 1.85 c19, 12,121.6 s/cycle = 1.65 x 1.9; ~20 h left -> ~Dec 28 06Z.
    Price to 1.7 / with up to 2.3: r 1.5 25.8/47.5 d; r 1.65 31.9/55.7; r
    1.935 46.2/74.6.
  - 0.50 finished 4.6 (53,719 s/cycle, 4.39 x 4.55), started 4.65 (c1).
    0.65 4.7 c20; 0.57 4.65 c15; 0.44 4.8 c11; 0.38 4.6 c12; 0.33 4.6 c6;
    0.30 4.6 c6; 0.27 4.55 c23.
  - Checker Dec 26 (1): state now has a statement on the climbing loops'
    cost: days per step 12.6 (0.57), 15.5 (0.50), 25.9 (0.38), 26.3 (0.30),
    29.6 (0.33), 18.0 (0.27), 6.2 (0.65), 2.5 (0.44); prev-rate lower
    (11.2-23.5). Climb price redone: longest loop to Gamma 7.0 low 48-58 d,
    peak46 53-78, flat465 71-108, plateau46 185-293, mid 210-327 (prev-rate
    to newest-save). Asked Chris once (Dec 27): shorten steps through
    Gamma 4.5-5.0? Default: keep 25 cycles. (2) band-up-down-2026-12-25 put
    back in the artifacts.
  - B0023 update: 36.7 GB = 34.2 GiB free. Timer Dec 28 ~09:30Z.

- Dec 28 09:49Z run (service timer, daily report; summary
  sessions/2026-12-28-L0029.json): all ten RUNNING (~3 days in). Sync
  09:49:40Z. Reports 2026-12-28: progress, up-down, hold-trend,
  save-snapshot + save-gaps, climb-price, step-days, cpu-week (1,678.7 h,
  16.8%), step-cycles-074 (1.85, 1.8), step-cycles-084 (4.55, 4.5, 4.45),
  flat-price-074 (extra 1.5 1.59 1.64), and new first-cycle-074 (inline
  script, method in the file).
  - 0.84 finished 4.5 down (2,333.6 s/cycle, 2.78 x up; costly springs fell
    152 M -> 22 M within the step, last3/first3 0.51) and every step to 2.95
    in a day; running 2.9 down c23 (43 s/cycle). Down/up springs 4.45-3.9:
    1.13-2.16; 3.85 down ~1. 162 holds of 213 done. Heading into the flat
    layer (0.74's down costs: 2.15 531 s, 2.0 1,994 s, 1.85 11,711 s).
  - 0.74 finished 1.85: 11,711.3 s/cycle = 1.594 x 1.9 (7,348.3). 1.8 c1
    (step started 02:44Z, c1 saved 09:38Z): 24,687.7 s = 2.11 x; events
    1.12 x, kick forces 1.19 x, springs 1.15 x; CPU per kick 4.62 (1.9),
    4.36 (1.85), 7.75 us (1.8 c1) -> 1.78 x: likely a slower node, one cycle.
    Price (all scenarios assume 1.8 stays at 24,688): to 1.7 / with up
    r 1.5 33.6/59.9 d; 1.59 36.3/63.1; 1.64 (mean of last two finished
    ratios 1.69, 1.59) 37.8/65.0; 2.108 (1.8 c1 ratio) 53.7/84.2. 1.8 at
    that rate: ~7 days a step; ~7 cycles by the limit.
  - Climbing: 0.65 4.7 c24 (0.83 x 4.65); 0.57 4.65 c17 (1.16-1.26 x 4.6);
    0.50 4.65 c1 (88,189 s = 1.64 x 4.6); 0.44 4.8 c22 (0.71 x); 0.38 4.6 c14;
    0.33 4.6 c7; 0.30 4.6 c6; 0.27 finished 4.55 (58,898 s/cycle), 4.6 c0.
    Days/step: 0.57 12.6, 0.50 15.5, 0.38 24.1, 0.33 32.6, 0.30 30.5, 0.27
    17.0 (prev-rate 11.6-23.6). Climb, longest loop days: low 47.5-61.4,
    peak46 73.3, flat465 101.1, plateau46 275.4, mid 308.6, high 923.1.
  - Checker Dec 27: (1) all climb scenarios in the state, PROGRAM.md label
    corrected; (2) closed the Dec 7 question word for word (the prompt shows
    the Dec 27 one as open, not Dec 7's), so one stays open; (3) f* 0.27 in
    the state. State 496 words: over target; trim next update.
  - B0023 update: 36.9 GB = 34.4 GiB free. Timer Dec 29 ~09:50Z.

- Dec 29 10:03Z run (service timer, daily report; summary
  sessions/2026-12-29-L0029.json): all ten RUNNING (~4 days in). Sync
  10:04Z. Reports 2026-12-29: progress, up-down, hold-trend, save-snapshot +
  save-gaps, climb-price, step-days, cpu-week (1,678.7 h, 16.8%),
  step-cycles-074 (1.85, 1.8), step-cycles-084 (2.15, 2.1, 2.05),
  flat-price-074 (extra 1.36 1.42 1.63), flat-price-084 (new; extra 1.5 1.81
  2.0), and new cycle-bounds (tools/l0029_cycle_bounds.py OUT JOB PREV RUN ...).
  - Checker Dec 28 #1: the 24,688 s "first 1.8 cycle" was CPU to a save inside
    cycle 2. cycle_bounds: 1.8 with 6 cycles, 111,506.6 s; per-cycle 15,929 to
    18,584 (n+1 / n); CPU per kick bounds 4.146-4.856 us contain 1.85's 4.358
    -> unchanged per-kick cost; at 4.358 the remainder is 0.67 of cycle 7.
    Work: 1.42 x 1.85's mean kicks, 1.63 x 1.85's same cycles 1-6; cycles
    still rising (3.19 -> 4.28 G kicks). Step ratio bounds 1.36-1.587.
    "Slower node" dropped. Price to 1.7 / with up: r 1.36 21.3/42.4 d; 1.42
    22.6/43.9; 1.5 24.3/46.1; 1.587 (newest-save) 26.2/48.4; 1.63 27.1/49.6.
    19 cycles left in 1.8 at >= 18,665 s (newest cycle) -> >= 4.1 days.
  - Checker #2: f* 0.50's 1.64 dropped. 4.65 has 3 cycles (cheap 0.03 G
    kicks, costly 50.07 G, cheap 4.38 G); costly 50.07 = 0.882 x mean of 4.6's
    last three costly (54.95, 57.26, 58.11). No sign yet of a rise past 4.6.
    f* 0.57 4.65 c19: 1.17 (prev-rate) to 1.26 (newest save) x 4.6, balanced.
  - Checker #3, #4: contacts statement shortened (1.5-2.8 at 4.65-4.5; 1.3-2.2
    4.45-3.9; ~1.1 at 3.85, 3.8; equal from 3.75); climb as a range. State
    408 words (from 496); target ~340.
  - 0.84 down: 2.9 -> 2.05 in a day (running 2.05 c9, 516.6 s/cycle; 0.74 at
    2.05 was 962.7, so 0.54 x). Step-to-step 2.4..2.05: 1.08, 1.13, 1.2, 1.13,
    1.34, 0.96, 1.11. 179 holds done. Price to 1.7 / with up: last 1.11
    1.7/3.7 d; 1.5 7.3/12.7; 1.81 (geometric mean of 0.74's ratios 2.05->1.8)
    21.0/33.1; 2.0 38.1/57.6.
  - Climbing: 0.65 4.75 c5; 0.57 4.65 c19; 0.50 4.65 c3; 0.44 4.85 c10; 0.38
    4.6 c14; 0.33 4.6 c7; 0.30 4.6 c7; 0.27 4.6 c2. Days/step (newest
    save/prev-rate): 0.57 12.7/11.7, 0.50 24.5/16.5, 0.38 25.9/17.0, 0.33
    37.3/23.6, 0.30 26.6/21.0, 0.27 21.1/14.8. Climb, longest loop days
    (newest/prev-rate): low 68.5/47.5, flat465 99.1/66.5, plateau46
    290.4/185.1, mid 325.0/203.0, high 998.2/598.0.
  - B0023 update: 36.8 GB = 34.3 GiB free. No timer set: the jobs' end
    (Dec 30 ~08:50Z) starts the next run.

- Dec 30 09:05Z run (service: E0294 fifth round ended TIMEOUT, A1156-A1165;
  summary sessions/2026-12-30-L0029.json): continued all ten (sixth round,
  jobs below; the new mirrors show each copied loop resumed at its step), ten
  survey jobs (200455-200468, all steps labelled, none missing) combined as
  evidence/E0294-survey-2026-12-30.json; pinned plot redrawn. Reports
  2026-12-30: progress, cycle-bounds (0.74, 0.50, 0.57, 0.27, 0.38, 0.33,
  0.30), climb-price, flat-price-074 (1.369 1.5 1.603), flat-price-084 (inline:
  1.9 step had no finished cycle; r 1.5 12.0 d, 1.81 25.1, 2.0 37.8, last ratio
  2.712 140.6), band-up-down, kink-check-084 + kink-split-084 (4.55, 4.5).
  - Positions at the limit: 0.84 finished 1.95 down (2,104.8 s/cycle, 2.71 x
    2.0), 1.9 just started; 0.74 1.8 c11; 0.65 4.75 c11; 0.57 4.65 c21; 0.50
    4.65 c5; 0.44 4.9 c5; 0.38 4.6 c16; 0.33 4.6 c9; 0.30 4.6 c8; 0.27 4.6 c2.
  - Days per step from cycle bounds: 0.57 11.5-12.0, 0.50 12.5-15.0, 0.38
    22.8-24.2, 0.33 25.2-28.0, 0.30 26.3-29.6, 0.27 20.1-30.1 (2 cycles);
    0.74 1.8 4.6-5.1. Step ratios: 0.57 4.65/4.6 1.11-1.16; 0.50 0.78-0.94
    (falls); 0.74 1.8/1.85 per-cycle 1.369-1.493, same-cycles work 1.603.
    Climb, slowest loop days (prev-rate/newest): low 45.7/63.7, flat465
    64.7/88.2, plateau46 183.6/241.5, mid 202.1/271.3, high 599.8/828.9.
  - Band up/down 0.84: down/up <0.25 from 5.0 to 4.1 (min 0.076 at 4.3),
    0.81 at 3.9, ~1 from 3.85 to 3.4, 1.16 at 3.35 rising to 4.11 at 3.0;
    patterned down not up 3.3-3.2. 4.55 0.193, 4.5 0.162 (from 5.0: 0.136,
    0.114, 0.104, 0.11, 0.122, 0.145, 0.183, 0.209, 0.216, 0.193, 0.162:
    rose to 4.6 then fell; no fit done, the down side only rose then fell).
  - Kink check 0.84: up 4.55 and 4.5 swap every cycle (24 of 24 flips);
    down 4.55 and 4.5 never swap (0 of 24), tilt amplitude ~0.34 D at phase 0.
  - f* 0.30/0.33 vs cut-off at 4.6: not judged, 4.6 still unfinished.
  - Checker Dec 29: (1) 0.74 quoted 1.5-1.6 x with 1.6 the same-cycles
    ratio; 1.369 kept only in the evidence as an unseen slowdown; (2) 0.57
    quoted from cycle bounds 1.11-1.16; climb upper end described; (3) state
    343 words, 0.84 price "about three and a half weeks if it follows 0.74";
    (4) records stamped with the time written.
  - Line update appended twice (second corrects the f* 0.84 ratio wording
    and the climb scenarios). Timer Dec 31 ~09:26Z (daily report).

- Dec 30 10:07Z run (service, for jobs the 09:05Z run had already collected:
  190624/190625 A1164/A1165, surveys 200455-200468 A1166-A1175; summary
  sessions/2026-12-30-L0029-2.json). No new data; ten sixth-round jobs RUNNING
  (~1 h in). Checker Dec 30 answered: (1) WITHDRAWN: the lower-end
  "hysteresis" (0.84 patterned down to 3.2, 4x up at 3.0; 0.74 3.15-3.0)
  compared the way down with the way up's start from rest at 3.0 (D0282):
  not evidence. State stmt 2 and the PROGRAM.md Dec 30 heading rewritten.
  Judge the lower end only against the way back up from 1.7, and against
  L0015's lower edge (checker: nudge 3.0 / 3.15 both ways at 0.74 / 0.84; not
  re-checked by me). (2) 0.74 repriced with tools/l0029_reprice_074.py ->
  evidence/E0294-flat-price-074-2026-12-30-2.json: rest of 1.8 at newest cycle
  19,394.5 s = 75.4 h (or whole step 1.603 x 1.85 -> 77.0 h); to 1.7 23.3-25.8
  d, with up to 2.3 45.1-48.3 d. State: "about three and a half weeks". (3)
  Correcting note appended (0.84 down under a quarter 5.0-4.1, equal 3.85-3.4).

- Dec 31 09:36Z run (service timer, daily report; summary
  sessions/2026-12-31-L0029.json): all ten RUNNING (~1 day into round six).
  Sync 09:37Z. Reports 2026-12-31: progress, save-snapshot + save-gaps,
  hold-trend, climb-price, up-down, cycle-bounds (all but 0.44), step-days,
  flat-price-084 (extra 1.5 1.81 2.0), flat-price-074 (extra 1.405 1.493 1.5),
  cpu-week (1,676.0 h, 16.8%), and daily (derived: days/step from cycle
  bounds, parity-balanced kick ratios; caveat that cpu/(n+1) is not a sure
  lower bound when the running cycle is a costly one).
  - 0.84 1.9 c17: 4,822-5,106 s/cycle = 2.29-2.43 x 1.95 (kicks 2.6 x);
    1.4-1.5 d a step. To 1.7 / with up: r 1.5 18.5/32.0 d, 1.81 32.6/51.9,
    2.0 44.8/68.5, last 2.426 85.0/121.4.
  - 0.74 1.8 c16: 16,453-17,481 s/cycle = 1.405-1.493 x 1.85; newest cycle
    18,335 s at 1.85's per-kick rate; ~1.8 d left -> ~Jan 2 05-10Z. To 1.7 /
    with up: r 1.405 18.9/39.4 d, 1.493 20.6/41.6, 1.5 20.8/41.8 (flat_price
    prices 1.8's rest at its newest-save mean; at the newest cycle it is ~2 h
    more).
  - Climbing: 0.65 4.75 c17 (0.66-0.70 x 4.7, 4.0-4.2 d/step); 0.57 4.65 c23
    (1.12-1.17 x, 11.6-12.1 d); 0.50 4.65 c5, no new cycle (bounds 1.03-1.24,
    balanced kicks 1.11 x, newest costly 0.93 x 4.6's last three costly:
    "falls" withdrawn, about equal); 0.44 4.95 c22 (0.5 d); 0.38 4.6 c16 (4.10-
    4.36 x 4.55, costly kicks 52.9 -> 98.8 G still rising, 24.1-25.6 d); 0.33
    4.6 c9 (2.17-2.41 x, 27.3-30.3 d); 0.30 4.6 c8 (2.92-3.29 x, 28.5-32.1 d);
    0.27 4.6 c2 (27.3-41.0 d). 0.38/0.33/0.30/0.27/0.50 no new finished cycle
    since Dec 30. Climb, slowest loop days (prev-rate/newest): low 45.7/82.3,
    flat465 64.7/116.1, plateau46 183.6/327.4, mid 202.1/363.6, high
    599.8/1106.1 (newest side inflated by 0.27's two-cycle reading).
  - State statements 3 and 4 rewritten (360 words). Timer Jan 2 ~10:00Z
    (skip Jan 1: little changes in a day; 0.74's 1.8 finishes ~Jan 2).

- Jan 2 10:14Z run (service timer, reprice; summary
  sessions/2027-01-02-L0029.json): all ten RUNNING (~3 days into round six).
  Sync 10:15Z. Reports 2027-01-02: progress, save-snapshot, save-gaps,
  cycle-bounds (all ten), recent-price (NEW tool tools/l0029_recent_price.py:
  newest costly+cheap pair's kicks x step's us/kick bounds, checked by CPU
  between the Dec 29 and Jan 2 snapshots), flat-price 074 (extra 1.40 1.46
  1.5) and 084 (extra 1.5 1.58 2.0 2.467), climb-price, hold-trend,
  step-days, up-down, cpu-week (1,677.9 h, 16.8%), daily (finished ratios).
  - 0.74 finished 1.8 at 17,101.0 s/cycle: ratios 1.69 (1.9), 1.594 (1.85),
    1.460 (1.8). On 1.75 (1 cycle). To 1.7 17.3-18.0 d (r 1.40-1.5), 38 d with
    up to 2.3 -> 1.7 ~Jan 19-20.
  - 0.84 finished 1.9 at 5,192.1 s/cycle = 2.467 x 1.95. 1.85 c16: 7,742-8,226
    s/cycle = 1.49-1.58 x 1.9 (kicks still creeping up, 1.66 x mean). To 1.7 /
    with up: r 1.5 17.8/32.2, 1.58 19.9/35.1, 2.0 34.2/53.9, 2.467 57.0/82.7.
    1.85 ends in ~0.9 d.
  - Climbers, newest pair (d/step; d left in 4.6): 0.38 29.3-33.2 (8.2-9.3),
    0.33 30.3-36.5 (16.9-20.4), 0.30 34.7-43.8 (20.8-26.3), 0.27 28.8-49.7
    (24.2-41.8, 4 cycles), 0.50 4.65 14.7-18.0 (9.4-11.5). Snapshot diffs
    agree. 0.57 finished 4.65 at 1.159 x 4.6 (41,490.6 s/cycle), on 4.7 c2
    (first costly 33.7 G kicks vs ~31 G at 4.65). 0.65 4.8 c12 0.62-0.68 x 4.75.
    0.44 passed 7.0, coming down at 6.5 (~2 min a cycle).
  - Climb price (scenarios, step-mean start): slowest loop low 64.8 d,
    flat465 91.1, plateau46 255.5, mid 278.4, high 858; prev-rate low (48.3)
    dropped from prose as already passed.
  - Save gaps: 0.27 407.8 min since last save at the sync (longest yet),
    0.38 257, 0.30 248: a kill mid-frame loses hours (known engine limit).
  - Checker Dec 31 answered: (1) 0.84 state gives 20/35/57 d with multiples;
    (2) climbers priced from newest cycles; (3) earlier readings named by date.
  - State rewritten twice (second: nine-week climb labelled a scenario, f*
    0.27 added; 447 words, over the 340 target). No timer set: Jan 4 job ends
    start the next run.

## Jobs in flight (Hatteras)

- E0294 sixth round (submitted 09:07-09:14Z Dec 30, 5-day limit, 8G, 1 CPU;
  end ~Jan 4 09:07-09:14Z): f* 0.84 200441 (from A1156), 0.74 200442
  (A1157), 0.65 200443 (A1158), 0.57 200446 (A1159), 0.50 200447 (A1160),
  0.44 200448 (A1161), 0.38 200449 (A1162), 0.33 200451 (A1163), 0.30
  200452 (A1164), 0.27 200454 (A1165). Output $ROBOROBO_OUT/loop.
- At the limit: continue again the same way: for each ended job, take
  command[2] of its record evidence/E0294/hatteras-<job>.json and
  `program submit --host hatteras --experiment E0294 --time 5-00:00:00 --mem 8G
  --cpus 1 --input <artifact>:out/loop --tree
  grapenuts=/Users/bizon/Projects/experiments/sequel-data/grapenuts:6424052 -- bash -c "<command[2]>"`
  (the copy step refuses if $ROBOROBO_OUT/loop exists). Then survey jobs:
  `program submit --host hatteras --experiment E0294 --time 4:00:00 --mem 4G
  --cpus 1 --input A<art>:out/loop -- bash -c 'uv run python
  tools/l0013_phase_survey.py $ROBOROBO_OUT/E0294-survey-grapenuts-F.json
  grapenuts:F=$ROBOROBO_IN/loop'` (~10 s each, done within minutes); combine
  as evidence/E0294-survey-<date>.json (sources with sha256, as Dec 30).
- The service records ended jobs on main while the run works: merge main
  into line/L0029 after committing your own job records.
- Earlier rounds: E0274 168196-168213 ended Dec 10; E0294 168924,
  168936-168944 ended Dec 15 (A1076-A1085); 176625-176637 ended Dec 20
  (A1100-A1109); 180596-180610 ended Dec 25 (A1129-A1138); 190611-190625
  ended Dec 30 (A1156-A1165).

## Next

1. Jan 4 limit (~09:07-09:14Z; jobs' end starts the run): collect, continue
   each loop (recipe above), survey, combine, redraw pinned plot,
   band-up-down. Then the mirror reports as Jan 2 (incl. recent-price with
   the Jan 2 snapshot as OLD). A just-restarted job's mirror holds the copied
   loop, so its first step shows 0 cycles; flat_price fails on a running step
   with 0 cycles (price inline from the last finished step, as Dec 30).
   Read a running step's cost only from finished cycles (cycle_bounds) and
   the newest pair (recent_price); never one save's CPU as a per-cycle cost.
2. f* 0.84: 1.85 finishes ~Jan 3; reprice to 1.7 from its finished multiple
   (now 1.49-1.58). f* 0.74: 1.75 multiple once it has several cycles.
   Always quote every scenario with its multiple, including the steep ones.
3. Slow climbers: f* 0.38 finishes 4.6 ~Jan 10-11, 0.33/0.30 ~Jan 19-28,
   0.27 ~Jan 26-Feb 13: check each against the pattern cut-off (0.15) and
   their 4.65 cost against 4.6. f* 0.50's 4.65 about equal to 4.6 so far
   (0.92-1.03); confirm on finished step (~Jan 12-14).
4. Kink/tilt: compare with the nudge and baseline passes (L0015, L0016) at
   the same f*/Gamma (proposed, not asked). The low-Gamma side of the loop
   is NOT yet evidence of hysteresis (the way up there started from rest):
   once each loop's way back up from 1.7 reaches 3.0, compare that with the
   way down, and with L0015's lower edge.
5. Open questions to Chris: f* 0.74 at the Dec 25 limit, turn up or go on to
   1.7 (Dec 22; default go on, applied); shorten steps through the slow
   stretch (Dec 27; default keep 25 cycles). Don't re-ask either. 25 cycles a
   step; say "Gamma step"/"step" in this line.
6. Budget: quote the check's figure and the line's own job CPU (outcomes
   only count). Bring the state back near 340 words. Stamp records with the
   time they are written. Name earlier readings by date, never "this
   morning". Engine tests only when engine or ramp code changes.

## Notes

- Scratch only in ~/Projects/experiments/sequel-data/tmp/l0029/. tmp/fetch is shared and other
  lines empty it mid-run: fetch right before use.
- Submit jobs one at a time; a submit takes ~25 s.
- `program submit` refuses while tracked files are modified.
- Draw paper points: `MPLCONFIGDIR=~/Projects/experiments/sequel-data/tmp/l0029/mpl uv run -q --no-project --with matplotlib --with numpy python tools/l0029_paper_points.py evidence/E0272-patterns.png DATE "b|3.0|0.44|stripes, f/2|PATH/fields.npz" ...`
- Draw diagram: `MPLCONFIGDIR=... uv run --no-project --with matplotlib python tools/l0029_phase_diagram.py OUT.svg --date D [SURVEY_JSON]`.
- The clock runs slower than it feels: take `date -u` before writing any `at`.
