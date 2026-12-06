# L0015: Fast pass, nudge

## Instruction (lines/L0015/instruction.md)

- Nov 29: the diagram should show pattern type and transitions; hysteresis is
  provisional (possibly a ramp-speed artifact); complete the phase diagram.
- Nov 30: show the patterns on the phase diagrams and complete the runs,
  ignore the CPU cap.

## What's done

- **E0065 (fast pass, ten frequencies, Mac):** start Gamma 3.0, down to a
  floor (2.0 to 2.35, set by the old half-hour cap), up to the wall. f* 0.27
  never finished step 0 (49 of 50 cycles at the half-hour cap, no
  checkpoint); f* 0.30 stopped at 4.35 (half-hour cap, after 4.3 completed).
  Data on Hatteras as artifact A0061.
- **E0089 (continuations, f* 0.33 to 0.84):** all eight stopped on the
  48 CPU-hour step cap at Gamma 4.55 (f* 0.38) or 4.6; period-2 (cheap and
  expensive cycles alternate); f* 0.44 and 0.50 one unfinished cycle of
  at least ~700,000 events per particle. Outcome: falsified. Artifacts
  A0177 (0.33), A0180 (0.38), A0200 (0.44), A0194 (0.50), A0176 (0.57),
  A0184 (0.65), A0183 (0.74), A0181 (0.84); each holds the whole loop
  history in `out/loop`.
- **E0088:** inelastic ball model predicts cost peak near 4.6, falling by 5.0.
- **Nov 30 17:39Z run:** registered **E0185** (finish all ten loops, no CPU
  cap, checkpoint every cycle; D0152) and D0153 (f* 0.27 from scratch:
  3.0 -> 2.0 -> 7.0 -> 2.0). `tools/ramp.py --checkpoint-every` added
  (only adds a file write at a cycle end; trajectory unchanged).
  `tools/l0015_pattern_diagram.py` written (pattern type per step, ticks
  where the kind changes; reads L0013's E0167 survey JSON format; tested on
  the baseline survey with `--model baseline`). Frozen tests: 74 passed.

## Jobs in flight (E0185, Hatteras, 7-day Slurm limit each, 1 CPU, 4G)

| f* | job | input | starts at |
|---|---|---|---|
| 0.27 | ~~166896~~ ENDED Dec 1 19:41Z (A0781): frozen time at step 21 (Gamma 2.05 going up). Now **E0204, job 167224** (input A0781:out/loop; Gamma list sequel-data/logs/E0204-gammas-027.txt = E0185's minus index 21; script logs/E0204-submit.sh) | from step 20's state (Gamma 2.0), new step 21 = Gamma 2.1 |
| 0.30 | 166895 | A0061:nudge-3d-f0.30 | step 79, Gamma 4.35 |
| 0.33 | 166882 | A0177:out/loop | step 84, Gamma 4.6 |
| 0.38 | 166884 | A0180:out/loop | step 83, Gamma 4.55 |
| 0.44 | 166869 | A0200:out/loop | step 84, Gamma 4.6 (first cycle checked identical to E0089) |
| 0.50 | 166879 | A0194:out/loop | step 84, Gamma 4.6 |
| 0.57 | 166888 | A0176:out/loop | step 84 |
| 0.65 | 166889 | A0184:out/loop | step 84 |
| 0.74 | 166891 | A0183:out/loop | step 84 |
| 0.84 | 166894 | A0181:out/loop | step 84 |

Submitted with `~/Projects/experiments/sequel-data/logs/E0185-submit.sh` (commands
there; Gamma lists in `logs/E0185-gammas-*.txt`). 166869, 166879 ran commit
61e6457, 166882 584d6f1, the rest cc58ee7 (same ramp.py logic for running
jobs; cc58ee7 adds the resume of a "running" step). Each job's
outputs: `$ROBOROBO_OUT/loop` (ramp.jsonl, step folders with fields.npz).
If a job hits the 7-day limit: continue it from its own artifact
(`--input <its artifact>:out/loop`, same command), never from scratch.
A job killed inside a step leaves that step "running" with no ramp.jsonl
row: continue_loop.sh keeps it (it only removes steps with a non-completed
ramp.jsonl row), and ramp.py (commit cc58ee7 on) resumes it from its last
whole-cycle checkpoint. Tested on a tiny 2D ramp only.

## Dec 6 08:02Z run (service timer) -- LATEST

- All ten jobs RUNNING (program jobs 08:03Z); none ended, no artifact, nothing
  labelled. Snapshots: `evidence/E0185/progress-20261206.json`,
  `evidence/E0204/progress-20261206.json`, `evidence/E0185/f084-steps-20261206.json`,
  `evidence/E0185/slow-cycle-20261206.json` (NEW tool
  `tools/l0015_slow_cycle.py OUT NOTE LABEL=summary.json...`: gives write
  time, hours since write; stretch "open" only if file < 15 min old -- the
  checker's Dec 5 point. Always quote hours-since-write with stale files).
- Long second cycle after a cheap first one, four frequencies:
  0.27 (E0204, 4.55): cycle 1 0.086 h, cycle 2 FINISHED ~31.4 CPU-h (file
  08:03Z, 2 cycles done, now in cycle 3). 0.38 (4.6): cycle 1 170 s, cycle 2
  since Dec 3 21:16Z, ~59 h, no slow stretches. 0.44: 133.8 CPU-h at 08:03Z,
  84 slow stretches (2.2% of CPU), one open, phase 0.8756. 0.50: 103.0 at
  Dec 5 01:20Z write (30.7 h stale -> ~134), phase 0.920.
- 0.84 down branch: 5.0 0.40, 4.75 3.34, 4.7 8.66 CPU-h (up: 0.62, 8.47,
  18.68); in 4.65 down cycle 9 (4.8 h). Next 4.6 down (up cost 37.5).
- Others: 0.33 4.9 cycle 16 (4.85 = 8.5); 0.57 4.75 cycle 24 (4.7 = 25.1);
  0.74 4.7 cycle 15 (4.65 = 58.3); 0.65 4.6 cycle 22 (127.5 CPU-h, file
  02:16Z); 0.30 4.55 cycle 21 (98.9, file 01:29Z).
- Zero energy gains / audit failures anywhere.
- Checker Dec 5 review: (1) 0.38 named in the expensive-cycle statement; (2)
  stale-file times reported; (3) state shortened, positions moved here. Done.
- Timer set for Dec 7 08:07Z. 7-day limit for E0185 jobs ~Dec 7 17:45Z (each
  end starts the line): continue each from its own artifact
  (`--input <artifact>:out/loop`, same command as logs/E0185-submit.sh), one
  submit at a time; E0204 (167224) limit ~Dec 8 19:50Z.

## Dec 5 07:51Z run (service timer)

- All ten jobs RUNNING (program jobs 07:52Z); none ended, no artifact, nothing
  labelled. Snapshots: `evidence/E0185/progress-20261205.json`,
  `evidence/E0204/progress-20261205.json`, slow cycle
  `evidence/E0185/slow-cycle-20261205.json`, f* 0.84 per-step table
  `evidence/E0185/f084-steps-20261205.json` (new tool
  `tools/l0015_step_costs.py OUT LOOP_DIR --from-step N`).
- f* 0.84: up 4.6 (37.5 CPU-h) -> 4.75 (8.5) -> 5.0 (0.62) -> ~0.1 above 6,
  reached 7.0 (step 132), coming down, at 5.6 (step 160). Will hit 4.6 again
  on the way down (~step 168): watch that cost. Step totals only; E0185's
  judgement (ii) needs per-cycle costs from audit.json.
- 0.33 in 4.75 (4.7 = 13.9), 0.57 in 4.7 (4.65 = 41.9), 0.74 4.65 cycle 24,
  0.65 4.6 cycle 20 (108 CPU-h), 0.38 4.6 cycle 2 running since Dec 3 21:16Z,
  0.30 4.55 cycle 17. E0204 (0.27) 4.5 done (44.9 CPU-h), in 4.55.
- 0.44/0.50 Gamma 4.6 cycle 2: summaries at 101.1 / 103.0 CPU-h (last written
  Dec 4 23:13Z / Dec 5 01:20Z), phase 0.857 / 0.920. Not frozen (frozen_time =
  zero advance; these advance ~8e-13 per event). Slow stretches 51 / 9, each
  15.5-667 s / 20-165 s CPU, total 1.2% / 0.1% of step CPU (checker's Dec 4
  point answered in note: stretches are not the cost; say "drive phase").
- Zero energy gains / audit failures anywhere.
- Timer set for Dec 6 ~08:00Z (24 h).

## Dec 4 07:33Z run (service timer)

- All ten jobs RUNNING (program jobs 07:34Z); none ended, no artifact, nothing
  labelled. Snapshots: `evidence/E0185/progress-20261204.json`,
  `evidence/E0204/progress-20261204.json`; slow-cycle detail
  `evidence/E0185/slow-cycle-20261204.json`.
- Above 4.6: 0.84 completed 4.65 (26.2 CPU-h) and 4.7 (18.7), in 4.75 cycle 5
  (falling cost after 37.5 at 4.6, as the ball model expects). 0.33 4.65 cycle
  16, 0.57 4.65 cycle 18, 0.74 4.65 cycle 14.
- 0.38 completed 4.55 (74.9 CPU-h, Dec 3 21:13Z), 4.6 cycle 1 done (cheap),
  cycle 2 running since 21:16Z. 0.65 4.6 cycle 16 (last written Dec 3 17:43Z).
  0.30 4.55 cycle 11 (last written Dec 3 23:54Z).
- 0.44/0.50 Gamma 4.6, second cycle: still unfinished; this job alone 85.5 / 84.0
  CPU-h (cpu_seconds counts from the Nov 30 restart; plus ~48 h in E0089).
  Summary now carries `slow_episodes` (13 at 0.44 from phase 0.849 to 0.8504,
  5 at 0.50 at phase 0.9098; time advance ~7e-13 per event; each a few s to
  ~30 s CPU; last one open). Watch: finishes, or ends as frozen_time?
- E0204 (f* 0.27): 4.5 cycle 16, 27.3 CPU-h so far (expensive, like others at 4.5).
- Zero energy gains / audit failures anywhere.
- Checker (Dec 3 review): reword the 0.44/0.50 cost statement -- done (state
  statement 6; old "at least ~59" figure dropped). State cut to six statements.
- Timer set for Dec 5 ~07:35Z (24 h).

## Dec 3 07:22Z run (service timer)

- All ten jobs RUNNING (program jobs 07:23Z); none ended, so no artifact, nothing
  labelled. Snapshots: `evidence/E0185/progress-20261203.json`,
  `evidence/E0204/progress-20261203.json`.
- Past 4.6 (completed 4.6, now in 4.65): 0.33 (4.6 = 55.3 CPU-h, 4.65 cycle 2),
  0.57 (53.6, cycle 2), 0.74 (51.3, cycle 3), 0.84 (37.5, cycle 22).
  Still in step: 0.65 4.6 cycle 14 (summary last written Dec 2 22:46Z), 0.38
  4.55 cycle 20, 0.30 4.55 cycle 7, 0.44/0.50 4.6 cycle 1 done, second cycle
  running since Nov 30 17:47Z/17:58Z (~62 h).
- E0204 (f* 0.27): completed every step 2.1 -> 4.45 (69 completed steps in
  the loop folder), in 4.5 cycle 2 (summary last written 04:02Z: an expensive
  cycle, as at other f* near 4.5).
- Zero energy gains / audit failures anywhere.
- Checker (Dec 2 review) asked: correct the counts (7 inside 4.6, 2 inside
  4.55, 6 at 10-24 cycles) in the next note -- done in the Dec 3 note; and
  write `ended` after the last record commit, then commit the summary alone
  last -- done this run.
- Timer set for Dec 4 ~07:24Z (24 h).

## Dec 2 07:15Z run (service timer)

- Snapshot: `evidence/E0185/progress-20261202.json`,
  `evidence/E0204/progress-20261202.json` (script `tools/l0015_loop_progress.py
  OUT EXP NOTE <mirror job dirs>`; reads each step's summary.json, which is
  rewritten at every cycle end, so `cycles_completed` gives in-step progress).
- No loop past 4.6. In-step cycles (of 25): 0.33 20, 0.38 (4.55) 12, 0.57 19,
  0.65 10, 0.74 18, 0.84 24; 0.44/0.50 still in cycle 2 of 4.6 (summary last
  written Nov 30 17:47Z/17:58Z, ~37 h); 0.30 in cycle 2 of 4.55 since Dec 1 22:12Z.
  Zero gains/audit failures anywhere.
- E0204 (f* 0.27): 2.1 COMPLETED (E0204 expectation (i) holds), then 2.15,
  2.2, 2.25, 2.3; in 2.35. Per-step cost falling (3.4 h at 2.1 -> 1.4 h at 2.3).
- Line state now has the checker's statement: E0185's 'no step freezes'
  prediction already failed (f* 0.27, 2.05 up). When writing E0185's outcome:
  falsified on frozen time, cite step-021-g2.05 of A0781.
- When redrawing: f* 0.27 up-branch 2.1 is marked as following a double step
  (checker, Dec 1 review).
- Timer set for Dec 3 ~07:18Z.

## Dec 1 19:46Z run (service: 166896 ended FAILED)

- f* 0.27 (E0185, job 166896, A0781): way down 3.0 -> 2.0 clean (21 steps,
  no gains/audit failures/slow stretches); step 21 = 2.05 going UP froze
  (frozen_time, 18 whole cycles, phase 0.978, 2.6 CPU-h). "FAILED" = ramp.py
  exits 1 when an up-branch step does not complete. Table:
  `evidence/E0185-f027-ended.json`. E0185 expectation (i) fails at f* 0.27.
- D0183: continue from step 20 (Gamma 2.0) straight to 2.1 (deterministic
  engine: 2.05 would freeze again). E0204 registered, job 167224 submitted
  19:51Z; slurm log confirms "removed failed step 21". Timer set for +300 min
  (tool printed "19:53 EST on Dec 2"; may be a day off).
- NEXT for f* 0.27: check step-021-g2.1 summary in the mirror
  (`mirror/E0204/hatteras-167224/out/loop/step-021-g2.1/summary.json`): its
  `ramp.previous_gamma` should be 2.0. If it completed, E0204's expectation (i) holds.
  If it froze, record it in an E0204 outcome; the loop ends there.
- Diagram: when redrawn, draw f* 0.27's 2.05-up as a frozen (stopped) step
  (survey on A0781 for 0.27's steps 0-21; later E0204's artifact).

## Patterns on the diagram (DONE for steps up to 4.55/4.6, Dec 1)

- Dec 1 06:35Z run: L0013's E0167 nudge part still had no job (B0013), so
  this line ran the survey itself: **E0198**, nine jobs 166988 to 166997,
  one per loop, input `<artifact>:out/loop` (A0061 sub-folders together for
  0.27/0.30); each submit ~2.5 min, each job 7 s. Script:
  `sequel-data/logs/E0198-submit.sh`. Outputs: artifacts A0679 (0.33),
  A0680 (0.38), A0681 (0.44), A0682 (0.50), A0683 (0.57), A0684 (0.65),
  A0685 (0.74), A0686 (0.84), A0687 (0.27, 0.30); small JSON in
  `sequel-data/mirror/E0198/hatteras-*/out/`. Tally in
  `evidence/E0198-labels.json`. 589 steps. Pinned diagram redrawn from them.
- Label totals (checked Dec 1 07:37Z run, as the checker asked): 589 steps =
  251 unpatterned + 20 unreadable + 318 patterned (207 mixed, 76 stripes,
  35 squares). Say 'mixed is the commonest shape among patterned steps',
  never 'of 589'. Cite all job records (the evidence/E0198/ folder) in outcomes.
- Dec 1 07:37Z run: started by the service for six E0198 jobs already
  collected; nothing to do but the count fix. E0185 unchanged since 06:40Z
  (`evidence/E0185/progress-20261201b.json`; 610 audit files in the mirror).
- NOTE: the service itself records ended jobs on main; merge main into the
  line branch to see all. A 'job ended' start for jobs already collected
  needs nothing but a check.
- Old notes below kept for the method.

- Labels for the existing nudge steps (everything up to Gamma 4.55/4.6, and
  f* 0.27/0.30 from A0061) come from L0013's survey E0167, nudge part
  (L0013's to run; it had no job at 17:39Z Nov 30, L0013 timer ~18:09Z).
  Its output: `~/Projects/experiments/sequel-data/mirror/E0167/hatteras-<job>/out/E0167-survey-nudge*.json`.
- When it lands: `python3 tools/l0015_pattern_diagram.py
  lines/L0015/pinned/phase-diagram.svg <nudge survey json> --date <d>
  --source "E0167 nudge part (E0065, E0089)"`, commit, and update the line's
  `pinned` description (the old amplitude tool, tools/l0015_phase_diagram.py,
  is then superseded).
- New steps from E0185 need labels too: run tools/l0013_phase_survey.py on
  E0185's loop folders as an L0015 experiment on Hatteras (inputs = E0185
  artifacts), once loops have advanced; the last survey file given to the
  drawing tool wins per f*.

## What's next

1. `program jobs`, then `tools/l0015_loop_progress.py` on the mirror dirs
   (E0185 and E0204); compare with the Dec 2 snapshot above.
2. Label new E0185 steps (above 4.6 and f* 0.27/0.30's new steps) once
   several exist: running jobs have no artifact yet, so wait for an end
   (7-day limit ~Dec 7 17:50Z) or a continuation, then run
   tools/l0013_phase_survey.py on it (inputs `<artifact>:out/loop`), and
   redraw with all survey files, newest last (last one wins per f*).
   At ~25-50 h a step above 4.6, few new steps before the 7-day limit.
3. Judge E0185 when the loops finish: (i) no non-physical/frozen steps,
   (ii) expensive-cycle cost at 5.0 below 4.6 (ball model), (iii) no
   energy gains. Per-cycle costs from audit.json (D0090), per pair of cycles.

## Rules learned

- sequel-data/tmp is shared and other lines empty it mid-run: keep anything
  a running script needs in sequel-data/logs.
- program submit refuses (in seconds) while the tree has uncommitted
  changes: commit first, and don't edit tracked files while a chain of
  submits runs.

- Per-cycle costs from each cycle's audit.json count, never step averages;
  counters are running totals: difference steps.
- Tests: pytest with `--basetemp ~/Projects/experiments/sequel-data/tmp/pytest/...`.
- Record timestamps from the clock.
- `program submit` takes ~2 min (more when the input is a big folder);
  run them one after another, never in parallel.
- `--input A0123:sub/path` lands at `$ROBOROBO_IN/<basename of sub/path>`.

## Key evidence files

- `evidence/E0198-labels.json`, `evidence/E0185/progress-20261201.json`

- `evidence/E0089-cycle-table.json`, `evidence/E0089-step-table.json`,
  `evidence/E0089-pair-ratios.json`
- `evidence/E0065-results.json`, `evidence/E0085-nudge-wall-fields.json`,
  `evidence/E0088-comparison.json`

## Tools

- `tools/ramp.py`, `tools/continue_loop.sh`, `tools/field_recorder.py`,
  `tools/lc_counters.py`, `tools/inelastic_ball.py`
- `tools/e0089_step_table.py`, `tools/e0089_cycle_table.py`, `tools/e0089_pair_ratios.py`
- `tools/l0015_phase_diagram.py` (old amplitude diagram, superseded)
- `tools/l0015_pattern_diagram.py` (pattern-type diagram, the pinned file since Dec 1)
- `tools/l0013_phase_survey.py` (L0013's survey; used by E0198)
- Hand-written ledger timestamps drift from the clock: take every `at` from `date -u` when writing the record (E0198's registration says 06:41Z, committed 06:38:39Z).
