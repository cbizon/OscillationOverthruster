# L0015: Fast pass, nudge

## Instruction (lines/L0015/instruction.md)

- Nov 29: the diagram should show pattern type and transitions; hysteresis is
  provisional (possibly a ramp-speed artifact); complete the phase diagram.
- Nov 30: show the patterns on the phase diagrams and complete the runs,
  ignore the CPU cap.

## What's done

- **E0065 (fast pass, ten frequencies, Mac):** start Gamma 3.0, down to a
  floor (2.0 to 2.35, set by the old half-hour cap), up to the wall. Data on
  Hatteras as artifact A0061.
- **E0089 (continuations, f* 0.33 to 0.84):** all eight stopped on the old
  48 CPU-hour step cap at Gamma 4.55/4.6. Outcome: falsified.
- **E0088:** inelastic ball model predicts cost peak near 4.6, falling by 5.0.
- **E0185 (Nov 30):** finish all loops, no CPU cap, checkpoint every cycle.
  Seven jobs ran to their 7-day limit and ended Dec 7 18:02-18:25Z (TIMEOUT);
  artifacts A1018 (0.33), A1019 (0.38), A1020 (0.57), A1021 (0.65), A1022
  (0.74), A1023 (0.84), A1024 (0.30). Where each stood and what it lost
  (only whole-cycle checkpoints): `evidence/E0185/limit-20261207.json`:
  0.38 lost ~93 h (its unfinished second Gamma 4.6 cycle, since Dec 3 21:16Z),
  0.65 ~19 h (4.6 cycle 25), 0.30 ~16 h (4.6 cycle 3), 0.84 ~2 h (4.6 down,
  cycle 15), others < 0.3 h. f* 0.27 froze at 2.05 up (A0781, step-021-g2.05):
  E0185's 'no step freezes' failed. Outcome NOT yet written (when loops finish).
- **E0204:** f* 0.27 continued from 2.0 straight to 2.1 (D0183).
- **E0198:** pattern labels for every step up to 4.55/4.6 (589 steps:
  251 unpatterned, 20 unreadable, 318 patterned = 207 mixed, 76 stripes,
  35 squares; say 'mixed is commonest among patterned', never 'of 589').
  Pinned diagram drawn from it.
- **E0287:** checkpoints inside a cycle resume exactly (six kills, bit for
  bit). DEPARTURE (checker Dec 7): registered for 3 cycles, ran 12 so that
  saves and resumes fell inside cycles; pass condition unchanged.
- **E0288:** loops continued with checkpoints inside a cycle (every 20 CPU min);
  cancelled Dec 7 19:54Z for E0291 (same + snapshots).
- **E0289 (Dec 7 18:40Z, checker's challenge):** do those saves change cycle
  cost? 10 seeds, small system (2,400 spheres, Gamma 4.6, f* 0.44, 12 cycles).
  Save after every chunk vs unchanged: geometric-mean ratio 0.92 (95% 0.78 to
  1.08), cheaper in 6/10; medians equal (5,518 vs 5,469 collisions per
  particle, cycles 3-12). Big drops only at the two seeds whose unchanged runs
  were unusually expensive. Scaled arm (0.2 CPU min) hardly saved (0-2 per
  run). INCONCLUSIVE: no sign of bias, up to ~20% either way not excluded.
  D0296: keep the saves; read restarted cycle cost as a second sample only
  within that margin. Evidence `evidence/E0289-results.json`, data A1025.

## E0291: snapshots ON since Dec 7 20:03-20:34Z — CONFIRMED (Dec 8 05:07Z run)

D0297 done Dec 7: all nine E0288 jobs cancelled 19:54Z (A1034-A1042, state in
evidence/E0291/at-cancel-20261207.json) and continued with logs/E0291-submit.sh
(= E0288-submit.sh + `export SEQUEL_FIELD_FRAMES=0,8,16,24`). Dec 8 check
(evidence/E0291/check-20261208.json, tools/l0015_snapshot_check.py): all nine
resumed from their saves (CPU and inside-cycle saves counted on from the cancel
values), and all 19 steps completed since the switch have fields_kept > 0 and
kept_frames [0,8,16,24]. Part-way steps at the switch: 0.33 step-093 g5.05
(4 cycles kept), 0.57 step-175 g4.85 (18), 0.74 step-088 g4.8 (10); 0.30, 0.38,
0.44, 0.50, 0.65, 0.84 are still in their switch step (0.65's g4.6 will keep 1
cycle). When labelling, record the cycle count behind each part-way label.
continue_loop.sh only removes steps with a ramp.jsonl row that isn't
'completed'; a killed/cancelled step has no row, so ramp.py resumes it from
checkpoint.npz (--resume). So cancel == timeout for resuming.
D0298 (Dec 8): E0289 bounds the AVERAGE save effect at 22% cheaper to 8%
dearer; a single rerun cycle is one draw (can differ x2+ from path alone).

## Restarted Gamma 4.6 cycles (Dec 8 08:51Z run)

evidence/E0291/rerun-cost-20261208.json (tools/l0015_rerun_cost.py OUT CHECK,
CHECK from tools/l0015_snapshot_check.py, here evidence/E0291/check-20261208b.json; latest Dec 9: check-20261209.json):
own CPU = step CPU now minus the CPU in the summary the restart resumed from
(long_contact.py carries cpu_seconds from summary.json on --resume). Offsets,
read from those summaries, checksums matching their citing evidence:
0.44 155.744 h, 0.50 151.835 h, 0.38 89.180 h (NOT 89.2 + 170 s: cycle 1 is
already inside 89.18). Wall-clock cross-check 155.69 / 151.78 / 89.19.
At Dec 8 08:40-08:48Z: 0.44 23.67 h own (70 saves), 0.50 23.66 h (70),
0.38 13.87 h (41); none finished; no slow stretch, so no drive phase is
written and the pace through the cycle cannot be read from the summary.
37 steps finished since the switch, all with snapshots.

## Jobs in flight (Hatteras, 7-day limit, 1 CPU, 4G; all E0291 unless said)

Four E0291 loops (0.30, 0.33, 0.38, 0.65) continued again Dec 28 20:50-20:53Z (logs/E0291-submit-20261228.log; their limits ~Jan 4 20:50Z; see the Dec 28 20:47Z section); before that Dec 21 20:35-20:45Z (0.74's batch-mate ended COMPLETED Dec 22) from their 7-day-limit artifacts (where each stood:
evidence/E0291/limit-20261221.json (0.33, 0.38) and limit-20261221b.json (0.65, 0.74, 0.30), tools/l0015_limit_check.py;
summaries/audits/slurm logs copied to evidence/E0291/limit-20261221/). Limits ~Dec 28 20:35-20:45Z.

| f* | job | input | started | where it starts |
|---|---|---|---|---|
| 0.27 | **199839** | A1155 | Dec 29 20:44Z | 4.6 up, third cycle (2 done: 313k, 22k), running cycle 2.43M collisions/sphere, step 178.92 h, 521 saves, save 5.3 min old at limit, 103 stretches (none open), phase >= 0.8036; limit ~Jan 5 20:44Z; continue with `bash ~/Projects/experiments/sequel-data/logs/E0291-submit-027.sh AXXXX` |
| 0.30 | **198869** | A1154 | Dec 28 20:52Z | 4.6 up, third cycle (index 2), step 508.96 h, phase >= 0.95346, 1,419 stretches (none open at limit), 8.14M collisions/sphere in that cycle so far; limit ~Jan 4 20:53Z |
| 0.33 | **198863** | A1151 | Dec 28 20:50Z | 4.85 down, cycle 15 (14 done; dear 262k-586k, cheap 12k-31k), step 247.31 h, running cycle 364k (dear parity); 213-287 h left: one job after this one; limit ~Jan 4 20:50Z |
| 0.38 | **198865** | A1152 | Dec 28 20:51Z | 4.6 up restarted cycle 2, step 592.04 h = 502.86 h own (offset 89.18), phase >= 0.94203, stretch OPEN at limit, 8.39M collisions/sphere in the cycle so far; limit ~Jan 4 20:51Z |
| 0.44 | **192888 (E0296)** | A1149 | Dec 26 14:14Z | 4.65 up second cycle (1 done), step 166.9 h, 484 saves, phase >= 0.92693, 2.63M collisions/sphere in the cycle; limit ~Jan 2 14:14Z; continue with `bash ~/Projects/experiments/sequel-data/logs/E0296-submit-044.sh AXXXX` |
| 0.50 | **197147 (E0295)** | A1150 | Dec 28 08:05Z | 4.65 up, running cycle 8 (7 done), step 334.18 h, 986 saves, save 20.1 min old at limit, running cycle 1.80M collisions/sphere; limit ~Jan 4 08:05Z; continue with `bash ~/Projects/experiments/sequel-data/logs/E0295-submit-050.sh AXXXX` |
| 0.57 | (176507 COMPLETED Dec 20, A1098) | | | LOOP COMPLETE, labelled (E0297) |
| 0.65 | **198867** | A1153 | Dec 28 20:52Z | reached 7.0 (step 132) and is coming DOWN: 4.65 down (step 179), 11 of 25 done (dear 107k-173k), step 57.30 h, running cycle 137k; 61-73 h left in the step, then 4.6 down; limit ~Jan 4 20:52Z |
| 0.74 | (183505 COMPLETED Dec 22, A1126) | | | LOOP COMPLETE, labelled (E0298) |
| 0.84 | (COMPLETE Dec 10) | | | labelled (E0293) |

Running-cycle collisions: tools/l0015_running_cycle.py OUT LABEL=SUMMARY,AUDIT,PREV_SUMMARY (subtracts the
previous step's summary product: the counters carry over; carry checked exact, evidence/L0015-running-cycle-carry-20261221.json).
Dec 21 readings: evidence/L0015-running-cycle-20261221.json (0.50, 0.33, 0.38), -20261221b.json (0.65, 0.74, 0.30).
f* 0.50 4.65 running cycle 6: 451,768 at limit, 631,042 at 20:28Z (+12.5 CPU-h) -- below the finished dear
cycles (968k, 1,013k). The checker's Dec 21 '1.28M' left out the carried 826,360 of step 83.

At the Dec 21 limits: saves 2.6-19.6 min old, a slow stretch open only in f* 0.38, no energy gain or
audit failure. Resume of the five: evidence/E0291/resume-check-20261221.json (see the Dec 21 20:32Z section).

Restarted cycle own cost = step CPU minus 155.744 (0.44) / 151.835 (0.50) /
89.180 (0.38) h; see the section above. E0288 (i) (carried into E0291) falsified for a loop if a
restarted cycle passes 300 CPU-h unfinished.

**At each 7-day limit (0.27 ~Jan 5 20:44Z; the four E0291 above ~Jan 4 20:50Z; 0.50 (E0295, job 197147) ~Jan 4 08:05Z; 0.44 (E0296, own script) ~Jan 2 14:14Z; each end starts the line):**
continue from ITS OWN new artifact with
`bash ~/Projects/experiments/sequel-data/logs/E0291-submit.sh F=AXXXX ...`
(NOT E0288-submit.sh: it has no snapshots), one submit after another (2.5-7
min each; run it in the background with a long timeout, don't touch the tree
while it runs). Report the age of the checkpoint it resumes from, and
whether a slow stretch was open at the limit.
f* 0.27 (limit ~Dec 22 20:22Z): `bash ~/Projects/experiments/sequel-data/logs/E0291-submit-027.sh AXXXX`
(its own Gamma list from logs/E0204-gammas-027.txt, --first-hold 50, inside-cycle saves, snapshots).

## f* 0.27 at its 7-day limit (Dec 29 20:41Z run, service, job 185166 TIMEOUT, A1155)

evidence/E0291/limit-20261229-027.json (tools/l0015_limit_check.py OUT MIRROR/E0291 185166=0.27=A1155), copies in
evidence/E0291/limit-20261229-027/ (step 71 summary+audit, step 70 summary, slurm log): cancelled 20:29:47Z, step 71 (4.6 up),
2 of 25 cycles, step 178.92 CPU-h, 521 saves, save 5.3 min old, 103 slow stretches, none open, no energy gain or audit failure.
Running third cycle 2,433,476 collisions/sphere (1,853,076 on Dec 28 at 142.64 h; cycles 1-2: 313,036 and 22,294)
(evidence/E0291/f027-running-cycle-20261229.json). Phase (max end/reached phase of slow_episodes in cycle index 2; NOTE the
summary field is `slow_episodes`) 0.7910 -> 0.8036 in 36.3 CPU-h = 0.058/week; 565 h (3.4 weeks) to phase 1 at that pace
(evidence/E0291/f027-pace-20261229.json, inline script). Continued as job 199839 (logs/E0291-submit-20261229-027.log, 20:44Z).
RESUMED: first save 21:06:11Z, 522 saves, 179.261 h (+0.343 h), same step and cycle (evidence/E0291/resume-check-20261229-027.json).
Checker Dec 28 (second) answered: (1) f* 0.50 time left now a range: ~3.8 weeks (flat, 637 h), ~6.5 (running-ends-now,
1,086 h), more if growing; never "at least". (2) run_conditions 'ended' recorded after the final commit.
Disk: 54,514,688,000 bytes free at 20:45Z, above the floor; B0023 resolved (reopen if it falls again).
No timer set: next job end (0.44 E0296, ~Jan 2 14:14Z) starts the line.

## Four loops at their 7-day limits (Dec 28 20:47Z run, service, jobs 183492/183493/183503/183508 TIMEOUT, A1151-A1154)

evidence/E0291/limit-20261228.json (tools/l0015_limit_check.py), copies in evidence/E0291/limit-20261228/ (summary,
audit, previous step's summary, slurm log per loop). Saves 3.2-12.5 min old; slow stretch open only in 0.38; no
energy gain or audit failure. Continued with E0291-submit.sh as 198863 (0.33), 198865 (0.38), 198867 (0.65), 198869
(0.30). Resume check: evidence/E0291/resume-check-20261228.json: all four resumed at 21:18Z (same step, saves +1, ~0.34 CPU-h on).
- 0.38 restarted 4.6 cycle: 502.86 h own, phase 0.88885 -> >= 0.94203 in the week (0.053/week), 8,394,929
  collisions/sphere (5.52M Dec 21) (evidence/E0291/running-cycle-20261228b.json).
- 0.30 third 4.6 cycle: phase 0.9127 -> 0.95346 (0.041/week), 8,142,795 collisions/sphere (5.31M Dec 21).
  At these paces each needs about 1.1 more weeks (0.058 and 0.047 of a cycle left), if the pace holds to phase 1.
- 0.33 4.85 down: dear cycles 262k, 442k, 517k, 499k, 470k, 516k, 586k (13th the highest); cheap 12k-31k;
  running 15th 364k at step 247.31 h. Left 213 h (flat) to 287 h (linear): one job after the current
  (evidence/E0291/cycles-left-20261228.json).
- 0.65: went from 4.8 up to the top (7.0, step 132) and down to 4.65 (step 179) in the week; step cost rises
  steeply toward 4.6 down (4.85 2.3 h, 4.8 5.6, 4.75 15.8, 4.7 53.6). 4.65 down alternates (dear 107k-173k,
  cheap 2k-3k); 61-73 h left in the step.
- 0.50 4.65 (job 197147 running): running cycle 8 at 1,981,463 at 346.72 h (20:43Z). Checker Dec 28 finding 1:
  cycle 8 began about 217 h into the step (~Dec 23), so at the limit it had run ~117 CPU-h (~5 days), not
  "~2 days"; now ~130 h, against ~64-75 h for each finished dear cycle. Left: 637 h flat, 879 h linear, 1,086 h if
  cycle 8 ended now and later dear ones equal it (6.5 weeks; 6 jobs after 197147, which has ~155 h left)
  (evidence/E0295/cycles-left-20261228b.json, from evidence/E0295/running-cycle-20261228b.json).
- Checker finding 2: tools/l0015_cycles_left.py now makes the 'running ends now' estimate and the
  jobs-after-current counts itself (LABEL=CYCLES[:JOB_H_LEFT]); it reproduces the morning's hand-made 988.2 h from
  evidence/E0295/running-cycle-20261228.json. Finding 3: state's crawl statement cut to its finding; per-cycle
  numbers live here.
No timer set: next job end (0.27, 185166, ~Dec 29 20:29Z) started the line (done, see above).

## f* 0.50 at its 7-day limit at Gamma 4.65 up (Dec 28 08:02Z run, service, job 182441 TIMEOUT, A1150)

evidence/E0295/limit-20261228.json (tools/l0015_limit_check.py OUT MIRROR/E0295 182441=0.50=A1150; experiment_id set to
E0295 by hand; copies step-084-g4.65-summary/audit-20261228.json, slurm-182441-20261228.out): cancelled 07:53:19Z, step 84
(4.65 up) 7 of 25 cycles, step 334.18 CPU-h, 986 saves, save 20.1 min old, NO slow stretch in the step, no energy gain or
audit failure. Cycles (collisions/sphere): 188, 968k, 24.6k, 1,013k, 48.7k, 1,134k, 59.0k; running cycle 8 (dear parity)
1,799,285 (evidence/E0295/running-cycle-20261228.json, PREV = step 83 summary). It was at 1,144,033 on Dec 26 14:15Z
(41.4 CPU-h earlier): cycle 8 had run ~117 CPU-h (~5 days; corrected Dec 28 evening, checker) and is already 59% above cycle 6. Cycles left
(evidence/E0295/cycles-left-20261228.json): flat 636 h, linear 878 h (both understate: built from finished cycles); if the
running cycle ended now and later dear ones equal it, 988 h = 5.9 weeks, 5 jobs after 197147. Give weeks from now.
Continued as job 197147 (logs/E0295-submit-20261228.log, 08:05Z); RESUMED: first save seen 08:30Z, 987 saves, +20.1 CPU-min (evidence/E0295/resume-check-20261228.json). No timer set: next job ends (four E0291 loops ~Dec 28 20:35Z) start the line.
f* 0.27 read from its running mirror (checker Dec 26 finding 2): evidence/E0291/f027-running-cycle-20261228.json, copies in
evidence/E0291/f027-20261228/: 4.6 up, 2 done (313k, 22k), third cycle 1,853,076 so far, step 142.64 h, 60 slow stretches
(1.16 h) from phase 0.776 to >= 0.791, 418 saves. Added to the state's crawl list.

## f* 0.44 at its 7-day limit at Gamma 4.65 up (Dec 26 14:10Z run, service, job 179296 TIMEOUT, A1149)

evidence/E0296/limit-20261226.json (tools/l0015_limit_check.py with MIRROR = mirror/E0296; experiment_id set to E0296
by hand), copies in evidence/E0296/limit-20261226/: cancelled 13:58:13Z, step 84 (4.65 up, skipping the overlapped 4.6)
cycle 1 done (214 collisions/sphere), second cycle unfinished at step 166.9 CPU-h (the whole job; no offset: this step
started fresh from 4.55 on Dec 19), 484 saves, save 19.3 min old, 83 slow stretches, none open, last reached phase
0.92693; no energy gain or audit failure. Running cycle 2,629,156 collisions/sphere (evidence/E0296/running-cycle-20261226.json,
PREV = step 83 summary). So 4.65 crawls like the 4.6 restarted cycles (0.38, 0.30). Continued as job 192888
(logs/E0296-submit-20261226.log); RESUMED: first save 14:36:30Z, 167.248 h (+0.35 h), 485 saves
(evidence/E0296/resume-check-20261226.json). No timer set: next job end (0.50 E0295, ~Dec 28 07:53Z) starts the line.

Checker Dec 22 answered (evidence/L0015-running-cycle-20261226.json, L0015-cycles-left-20261226.json, new
tools/l0015_cycles_left.py OUT RUNNING.json LABEL=25 ...): (1) f* 0.74 lower range ends THREE steps lower coming down
(3.9 vs 4.05), state fixed; (2) estimates now given as weeks from now and jobs after the current one; (3) f* 0.50's
sixth cycle ended at 1,134,492 (> 1,013k): expensive cycles 968k, 1,013k, 1,134k GROW at 0.50; running cycle 8 at
1,144,033 already; 7 of 25 done, step 292.7 h; left 640 h (flat) to 889 h (growing): 3.8-5.3 weeks, i.e. about 3 to 5
jobs after the current one (ends ~Dec 28 07:53Z). f* 0.33 4.85 down: expensive 262k, 442k, 517k, 499k, 470k, 516k:
LEVELLED near 500k after the third; 12 of 25 done, step 193.2 h, running cycle 13 at 134k; left 234 h (flat) to 327 h:
1.4-1.9 weeks, i.e. about one job after the current (ends ~Dec 28 20:35Z). (4) state's dated step counts cut.

## Five loops at their 7-day limits (Dec 21 20:32Z run, service, jobs 176505/176506 TIMEOUT; 176508-176510 ended during the run)

All five continued with E0291-submit.sh (logs/E0291-submit-20261221.log, -20261221b.log) and seen resuming: first save
20:57-21:08Z, same step and cycles, saves +1, ~0.34 CPU-h on (evidence/E0291/resume-check-20261221.json, -b.json).
Gamma 4.6 crawl: 0.38 phase 0.878055 (Dec 20 09:32Z) -> 0.88885 (Dec 21 20:16Z); 0.30 0.9054 (Dec 20 06:30Z) -> 0.9127.
Running-cycle collisions (new tool): 0.38 cycle 2 5,521,465 /sphere; 0.30 cycle 3 5,309,960; 0.33 4.85 cycle 5 487,125
(finished dear 262,128 and 441,614: growing); 0.74 15,513; 0.65 0.
Checker Dec 21 answered: (1) carry correction (0.50 running cycle 451,768 at limit, 631,042 at 20:28Z; finished-cycle
estimate 27.4 CPU-h/cycle, ~548 h, ~3.3 jobs left; assumes CPU follows collisions); (2) state says dear cycles are where
the layer gives back the energy gained the cycle before; (3) next says eight loops; ledger times from date -u.
Disk: 36,811 MiB free (35.9 GiB, 38.6 GB), under the floor in both units; B0023 carried; default applied (carry on).
No timer set: next job end (0.27, ~Dec 22 20:22Z) starts the line.

## f* 0.74 loop COMPLETE; f* 0.27 continued (Dec 22 20:25Z run, service, jobs 183505 COMPLETED A1126, 176872 TIMEOUT A1127)

f* 0.74: evidence/E0291/f074-complete-20261222.json (tools/l0015_e0292_check.py LOOP 180 JOBREC; experiment_id set
to E0291 by hand): steps 180 (4.6 down, 164.9 CPU-h, even cycles dear: 204,909 vs odd 4,094 events/sphere) to 230
(2.1 down) all completed 25 cycles, 101 fields, frames 0,8,16,24, no energy gain or audit failure; 238.0 CPU-h for the 51.
'steps_before_first_all_completed False' is step 20 (2.0, cpu_budget, opening descent); steps 21-33 do not exist; way up
began at 2.1 (step 34), way down ends at 2.1 -> loop closed. Snapshot switch came at 4.8 UP (step 88, 40 fields), so
only 4.5-4.75 up (steps 82-87) lack snapshots.
E0298 supported (job 185175, A1128, 35 s): survey mirror/E0298/hatteras-185175/out/E0298-survey-nudge-0.74.json;
compare evidence/E0298-labels.json vs E0198 166995 and E0290 168540 0.74 surveys: 69/69 reproduced, 143 new
(54 flat, 57 mixed, 19 stripes, 13 squares). Up: flat 2.1-2.95, mixed 3.0-3.8, squares 3.85-3.9, mixed 3.95-4.05,
flat 4.1-4.45, missing 4.5-4.75, flat 4.8-5.4, mixed/stripes 5.45-7.0. Down: mixed/stripes/squares 6.95-5.35, flat
5.3-4.75, squares 4.7-4.5, flat 4.45-3.95, mixed 3.9-3.0, flat 2.95-2.1. Up-down variance
evidence/L0015-updown-variance-074-20261222.json: lower edge 3.0 both ways; down below up by 0.015-0.034 from 3.0 to
3.3 (systematic, small), by up to 0.152 at 3.85-4.05 (runs >= 0.15: up [3.0,4.05], down [3.0,3.9]); down above up
0.03-0.09 at 5.2-5.45 (up [5.45,7.0], down [5.35,6.95]); down [4.5,4.7] squares (up has no snapshots); above 5.5
|diff| <= 0.034. Pinned diagram redrawn with E0298 added (redraw command: as Dec 20 + 
MIRROR/E0298/hatteras-185175/out/E0298-survey-nudge-0.74.json after E0297's, same three --stopped).
Not yet done for 0.74 (nor 0.57): up-vs-down cost table (tools/l0015_updown_costs.py).

f* 0.27: evidence/E0291/limit-20261222-027.json, copies in evidence/E0291/limit-20261222-027/ (step 70 4.55 summary+audit,
step 71 summary, slurm log): cancelled 20:23:21Z, 4.55 up COMPLETED, 4.6 up running cycle 1 (0 done), step 11.80 h,
35 saves, save 9.3 min old, no slow stretch, no energy gain or audit failure. Continued as job 185166 (logs/E0291-submit-20261222-027.log); RESUMED: first save 20:49:56Z, 43,702 s (+20 min), 36 saves (evidence/E0291/resume-check-20261222-027.json). No timer set: next job end (0.44 E0296, ~Dec 26 13:57Z) starts the line.

Checker Dec 21-2 (f* 0.33 expensive cycles growing) answered: evidence/L0015-running-cycle-20261222.json (summaries and
audits COPIED to evidence/L0015-running-cycle-20261222/). 0.33 4.85 down: 6 cycles done (262,128 / 12,392 / 441,614 /
17,090 / 516,885 / 26,837), running cycle 7 (expensive parity) at 305,503, step 103.72 h. Fifth ended ABOVE 442k: growing
(cheap ones too). Estimate (CPU follows collisions, 15,257 collisions/sphere per CPU-h): 330 h left if flat, 789 h if
growth goes on linearly (+127k per expensive cycle): 2.0 to 4.7 more 7-day jobs. Energy: expensive cycles -40k to -59k,
pair loss -0.83M to -1.0M; cheap +40k. 0.50 4.65: running cycle 6 at 987,672 (step 203.43 h), level with 968k and 1,013k.
State now says expensive cycles grow at 0.33 but not, so far, at 0.50.

## f* 0.84 froze at Gamma 4.55 down (Dec 9 12:15Z run, service, job 168552 FAILED)

Step 181 (4.55 down) ended frozen_time in its 16th cycle (frozen_cycle 15, phase 0.879,
15 whole cycles, 11.44 CPU-h, no slow episode, no audit failure); ramp.py had used its one
turn (step 21, 1.95, old cpu_budget), so it exited 1. Evidence
evidence/E0291/f084-frozen-20261209.json (A1045). D0301 (as D0183): continue from step 180
(4.6 down) straight to 4.5; E0292 registered, job 168804 submitted 12:20Z. Acted: log says
"removed failed step 181", new folder step-181-g4.5, cycle 1 audit passes (37 events/sphere;
4.55 down also started with a cheap cycle: cost alternates cycle to cycle near 4.6).
Checked Dec 10: 4.5 completed with snapshots (see below). The frozen step's last whole-cycle
checkpoint (after cycle 15) is in A1045 if ever wanted. Freeze should go on the diagram as stopped.
Re-asked Chris (Dec 1 question, asked before Dec 2 so not shown): keep skipping frozen steps?
Default: yes. Summary's events_per_particle_cycle carries the previous step's events at the
start of a step (4.1M at 4.5 cycle 1 = 25 x 166k of step 180); use audit.json per cycle.

Up vs down cost f* 0.84 (checker Dec 9): evidence/E0291/f084-updown-20261209.json
(tools/l0015_updown_costs.py): down cheaper 5.1-4.65 (x0.39-0.72), dearer at 4.6 (47.89 vs
37.54 CPU-h, x1.28; events/sphere x1.12); at 4.6 nearly all events are in every other cycle
both ways; going down those expensive cycles grow 35k->82k over the step, going up 43k-77k,
so the excess is in the later cycles, not one or two. 4.55: up 9.87 h (25 cycles), down
11.44 h in 15 cycles before freezing.

## f* 0.84 loop COMPLETE (Dec 10 05:23Z run, service, job 168804 COMPLETED, A1046)

E0292 supported (evidence/E0292/check-20261210.json, tools/l0015_e0292_check.py): steps
181 (4.5 down) to 230 (2.05 down) all completed, 25 cycles, snapshots (101 fields, frames
0,8,16,24), no energy gain or audit failure; 16.7 CPU-h. Ended at 2.05, not 1.7: ramp.py's
floor (set by the old cpu_budget stop at step 21, Gamma 1.95) skips Gamma <= 2.0; the way up
began at 2.05 too, so the loop is closed. Every other cycle much dearer from 4.5 down to ~3.7
(ratio 18 at 4.5, ~1 from 3.65), and the dear parity swaps each step (25 cycles is odd): use
step MEANS, not medians, of audit events per sphere.
E0293 supported (job 168912, A1047, 23 s): survey of A1046:out/loop
(mirror/E0293/hatteras-168912/out/E0293-survey-nudge-0.84.json); compare with
tools/l0015_survey_compare.py -> evidence/E0293-labels.json: 72/72 earlier labels reproduced,
51 new (4.6 down from its last 11 cycles, 4.5-2.05 down). Down: squares 4.6-4.5, flat
4.45-4.0 (box-wide wavelength 100, band variance 0.05-0.15 vs up 0.29-0.74), mixed
3.95-3.15, flat 3.1-2.05. Up onset 3.15 -> no gap at the lower edge for f* 0.84. 6.95-4.65
down: no snapshots. Pinned diagram redrawn (all E0198 + E0290 survey files, then E0293's;
`--stopped 0.84:180:4.55:down:frozen_time` draws the removed frozen step; since Dec 14 also
`--stopped 0.50:83:4.6:up:frozen_time`).
Redraw command: `uv run python tools/l0015_pattern_diagram.py lines/L0015/pinned/phase-diagram.svg
MIRROR/E0198/*/out/*.json MIRROR/E0290/*/out/*.json MIRROR/E0293/hatteras-168912/out/E0293-survey-nudge-0.84.json
<later surveys> --stopped 0.84:180:4.55:down:frozen_time --date D --source "..."` (mirror files
are not in git; their sha256 are in evidence/E0198-labels.json, E0290-labels.json, E0293-labels.json).
Do the same survey for each loop as it completes (cheap: seconds).
Checker's Dec 9 review answered this run: (1) the 4.6 down step alone ran with saves inside a
cycle (82), so 'dearer at 4.6 going down' is within save scatter; table rebuilt as
evidence/E0292/f084-updown-20261210.json (saves, events per sphere, engine path per step;
way up <= 4.5 ran on the Mac, so compare collisions there, not CPU-h). (2) D0302 corrects
D0301: skip is for consistency with f* 0.27; a rerun from 4.6 is not a replay and might
complete. (3) weekly CPU: report program check's figure.

## 48-hour check (Dec 13 09:38Z run, timer; Dec 11 figures in its evidence files)

evidence/E0291/check-20261213.json, rerun-cost-20261213.json, rerun-phase-20261213.json
(NEW committed tool tools/l0015_rerun_phase.py OUT MIRROR/E0291 PREV.json; PREV = the last
rerun-phase file, gives the share of CPU in slow stretches since then), f027-20261213.json.
Restarted 4.6 cycles, own CPU (none finished): 0.38 134.18 h, 0.44 143.92 h, 0.50 143.86 h;
headroom to 300 h 156-166 h, so still after the 7-day limit. Furthest phase reached (lower
bound; the summary has no current-phase field; open stretches have no end_phase, use
reached_phase): 0.38 >= 0.8319, 0.44 >= 0.8598, 0.50 >= 0.9274 (2 stretches), 0.30 third
cycle (index 2) >= 0.8536. Pace since Dec 11 about 0.03 of a cycle per 48 h at 0.38/0.44.
Stretches since Dec 11: 0.38 118 new, 6.13 h of 48.4 (12.7%); 0.44 179, 6.58 of 47.9 (13.7%);
0.30 81, 5.00 of 47.9 (10.4%); 0.50 2, 0.04 h (0.1%). Tiny collisions in stretches >= 99.7%
sphere-sphere (0.44: 18,316 plate vs 13.8M pair). 0.30 third 4.6 cycle: step CPU 140.27 h
vs 8.09 at cancel (~132 h on that cycle).
f* 0.27 4.55 up: 11 of 25 cycles, step 173.71 h, +47.85 h for cycles 8-11 (dear 617,301 and
460,929 collisions/sphere; cheap 30,354 and 38,641); audit clean; will NOT finish before its
limit (~167 h more at this pace); resumes from an in-cycle save then.
181 steps finished since the switch, all with snapshots; only 2 new since Dec 11
(0.57 and 0.74 each 4.65 -> 4.6 down). 0.33 at 4.9 down cycle 9, 0.65 4.65 up cycle 15.
Checker Dec 11 review answered: (1) state reworded (stretches mark where the cycle has got
to; most cost is elsewhere; collisions sphere-sphere), current phases read as asked; note
the stretch share has since risen to 10-14%. (2) tools/l0015_branch_variance.py now takes the
way down only from steps after the loop's top; f* 0.84 table rerun as
evidence/E0293/f084-band-variance-20261213.json: only change is the Gamma 2.0 'down' row
(step 20, opening descent) gone; edges and ratios unchanged.
No timer set: the job ends at the 7-day limits (Dec 14-15) start the line.

## f* 0.50 froze at Gamma 4.6 up (Dec 14 07:28Z run, service, job 168545 FAILED, A1068)

Step 84 (4.6 up) ended frozen_time in its restarted second cycle (frozen_cycle 1) at phase
0.9518, step CPU 317.48 h = 165.64 h own (offset 151.835); 480 saves inside the cycle, 2 slow
stretches (both ~0.9274, 0.04 h), no audit failure or energy gain, fields_kept 0 (fields only
written when a step completes). Dec 13 it was at >= 0.9274 with 143.86 h own: +0.024 of a
cycle in 21.8 h, then froze. Evidence (files COPIED, per checker Dec 13 finding 3):
evidence/E0291/f050-step084-20261214/ (result.json, summary, audit, counters, log, ramp.jsonl).
D0303 (as D0183/D0301/D0302, open-question default): continue from step 83 (4.55 up) straight
to 4.65: E0295, logs/E0295-gammas-050.txt (E0291 0.50 list minus index 84),
logs/E0295-submit-050.sh, job 175397 submitted 07:34Z. ACTED (evidence/E0295/start-check-20261214.json):
log "removed failed step 84", 66 folders (65 completed + step-084-g4.65), 4.65 cycle 1 done in
54 CPU-s (188 events/sphere, audit passes). The frozen step's in-cycle saves stay in A1068.
Pinned diagram: `--stopped 0.50:83:4.6:up:frozen_time` added (redraw command below needs it too).

Dec 14 readings (evidence/E0291/check-20261214.json, rerun-cost-20261214.json,
rerun-phase-20261214.json; summaries read COPIED to evidence/E0291/summaries-20261214/):
own CPU 0.38 155.70 h, 0.44 165.86 h. Furthest phase 0.38 0.8334 (+0.0015 in 21.5 h),
0.44 0.8686 (+0.009 in 21.9 h), 0.30 third cycle 0.8585 (+0.005). Stretch share since Dec 13:
14.4% (0.38), 6.1% (0.44), 4.3% (0.30). At these paces neither 0.38 nor 0.44 finishes under
300 h own unless the crawl ends before the cycle does (checker Dec 13 finding 2; state says so).

## f* 0.44 Gamma 4.6 up ended NON-PHYSICAL (Dec 19 13:51Z run, service, job 176504 FAILED, A1097)

First non-physical stop in the nudge loops. Step 84 (4.6 up), restarted second cycle (index 1),
phase 0.90035, error 'sphere pair overlaps' (ValueError from method/nudge granular/edmd.py
pair prediction: squared gap below -2*sig*PAIR_PENETRATION_TOL, tol 2e-8, i.e. a real overlap,
far beyond round-off), raised inside an OPEN slow stretch (694 stretches in the cycle, the last
from phase 0.9003464, 12M events, 42 CPU s). Step CPU 447.07 h, own 291.33 h (offset 155.744):
did NOT pass 300 h, did not finish, so E0288 (i) is neither confirmed nor falsified for 0.44.
Since Dec 15b: +0.0216 phase in 87.84 CPU-h, 317 new stretches, 39% of CPU in stretches.
No audit failure, no energy gain (energy residual 1.3e-11 at cycle 1; the running cycle has no
audit), 762 saves inside the cycle; fields_kept 0. Evidence evidence/E0291/f044-step084-20261219.json
(tools/l0015_failed_step.py OUT COPYDIR STEPDIR OFFSET_H [PREV_PHASE F]); files COPIED to
evidence/E0291/f044-step084-20261219/. The last save inside the cycle (step-084-g4.6/checkpoint.npz,
sha256 3a4c146f...) is in A1097: a replay to find the pair is possible (L0025 did such replays for
the sticker: node type matters, compute-13-1 vs compute-6-1; this job ran on compute-13-1).
D0304 (as D0303): continue from step 83 (4.55 up) straight to 4.65: E0296, logs/E0296-gammas-044.txt
(238 values), logs/E0296-submit-044.sh, job 179296 submitted 13:57Z. ACTED
(evidence/E0296/start-check-20261219.json): log "removed failed step 84 (Gamma 4.6, outcome
physical_failure)", step-084-g4.65 from step 83's checkpoint, cycle 1 done in 60 CPU s, 214
events/sphere, audit passes. Pinned diagram: `--stopped 0.44:83:4.6:up:physical_failure` added.

Other readings this run (evidence/E0291/rerun-phase-20261219.json, own-cpu-20261219.json,
tools/l0015_own_cpu.py OUT PHASE.json F=OFFSET...): 0.38 own 281.33 h, phase >= 0.8747
(+0.016 since Dec 15b), 46% of CPU since then in stretches (so the phase reading is fresher
than at Dec 15, checker finding 2), 18.67 h to 300 h, i.e. ~Dec 20 08:30Z if it doesn't finish:
its job end (limit ~Dec 21 20:18Z) will show. 0.30 third 4.6 cycle: step 287.36 h, >= 0.9019.
f* 0.27 (checker Dec 15 finding 1): evidence/E0291/f027-cycles-20261219.json
(tools/l0015_f027_cycles.py). The summary's events_per_particle_cycle x cycles is CUMULATIVE
over the loop's earlier steps (carry check: step 69 total - own audit = step 68 total, exact),
so the checker's '2.1M collisions in cycle 14' was mostly earlier steps. Cycle 14 finished at
495,087 /sphere, an ordinary dear cycle (9 dear: 395,892-617,301). 19 of 25 done, running
cycle (index 19, dear parity) at 408,150 so far; 89.1 CPU-h since the limit for ~6 cycles
(<= 14.85 h/cycle); <= 89.1 h left vs 78.4 h to the Dec 22 20:22Z limit: close; may miss by
a cycle or two. Next PREV for tools/l0015_rerun_phase.py = evidence/E0291/rerun-phase-20261219.json
(its LOOPS still include 176504; 0.44 now runs a different step, drop it next time).

## f* 0.57 loop COMPLETE (Dec 20 06:25Z run, service, job 176507 COMPLETED, A1098)

evidence/E0291/f057-complete-20261220.json (tools/l0015_e0292_check.py, reused; experiment_id field
corrected to E0291): steps 180 (4.6 down, 158.1 CPU-h, every other cycle dear: odd mean 182,795 vs
even 12,227 events/sphere) to 227 (2.25 down) all completed 25 cycles, snapshots (101 fields, frames
0,8,16,24), no energy gain or audit failure; 183.0 CPU-h for the 48. Ends at 2.25: the opening descent
stopped at 2.15 (old cpu_budget, step 17), floor 2.2, way up began at 2.25 -> loop closed.
E0297 supported (job 180417, A1099, 35 s; survey mirror/E0297/hatteras-180417/out/E0297-survey-nudge-0.57.json;
compare evidence/E0297-labels.json vs E0198 166993 and E0290 168538 0.57 surveys): 64/64 earlier labels
reproduced, 53 new (27 stripes, 14 mixed, 12 flat). Up: flat 2.25-2.8, mixed 2.85-3.7, stripes 3.75-4.5,
no snapshots 4.55-7.0. Down: no snapshots 6.95-4.9, stripes 4.85-3.65, mixed 3.6-3.5, stripes 3.45-3.4,
mixed 3.35-2.85, flat 2.8-2.25. Lower edge same both ways (2.85). Pinned diagram redrawn with
`... MIRROR/E0293/hatteras-168912/out/E0293-survey-nudge-0.84.json MIRROR/E0297/hatteras-180417/out/E0297-survey-nudge-0.57.json
--stopped 0.84:180:4.55:down:frozen_time --stopped 0.50:83:4.6:up:frozen_time --stopped 0.44:83:4.6:up:physical_failure`.
Not yet done for 0.57: up-vs-down cost table (tools/l0015_updown_costs.py), as for 0.84.

Checker Dec 19 review answered: (1) overlap stops counted next to freezes: NEW tool
tools/l0015_stop_kinds.py OUT COPYDIR ROOT... -> evidence/L0015-stop-kinds-20261220.json (summaries
copied to evidence/L0015-stop-kinds-20261220/), D0305. 3D, N 60000, W 100, Gamma >= 4.5: nudge 418
steps, 2 frozen, 1 overlap; L0016 (unmodified, Gamma 6 starts) 124 steps, 11 frozen, 18 overlap (E0206
up/down pairs share step 0 -> counted twice, ~12 distinct); L0020 7 steps, 1 overlap; main (N 240000,
W 200) 9 overlaps + 1 freeze in 600 steps below 4.5, 0 in 185 above; mu0-unmodified 0 in 1,662. All 3D
overlaps at phase 0.87-1.0 or just after 0; only 2 of 32 3D overlap rows had any slow stretch (the
nudge's 694, L0020 E0179 one). 606 3D N60000 summaries have no engine field ('None'): 0 stops.
Replay of the 0.44 overlap NOT done (proposed). (2) f* 0.27 '89 h' is an estimate from recent cycles,
not a bound: say so in its next reading. (3) state's 4th statement shortened, clause fixed.
(4) disk: 40,447 MiB free = 39.5 GiB (42.4 GB) vs floor 40; question asked once (Dec 20 summary).

f* 0.38 restarted 4.6 cycle (evidence/E0291/rerun-phase-20261220.json, own-cpu-20261220.json):
297.94 h own (step 387.12 - 89.18), phase >= 0.8781, 2.06 h to 300; 28% of CPU since Dec 19 in
stretches. Timer read Dec 20 09:43Z run: PASSED (see section below). 0.30 third 4.6 cycle: step 304.22 h, phase >= 0.9054, 42% in stretches.
tools/l0015_rerun_phase.py LOOPS now 0.38 (176506) and 0.30 (176510) only; NEXT PREV =
evidence/E0291/rerun-phase-20261220.json.

## f* 0.38 passed 300 h; checker Dec 20 answered (Dec 20 09:43Z run, timer)

f* 0.38 restarted 4.6 cycle: summary written 09:31:58Z, step 390.302 h - 89.18 = 301.122 h own, cycles_completed 1
(of 25), outcome running, phase >= 0.878055 (no new stretch since 06:30Z, so bound unchanged), no energy gain/audit
failure. evidence/E0291/f038-300h-20261220b.json (+ summary/audit copies f038-step084-*-20261220b.json, readings
rerun-phase-20261220b.json, own-cpu-20261220b.json). E0288 (i) AS CARRIED TO 0.38: failed. As REGISTERED (0.44, 0.50
only) it stays undecided (0.44 overlap, 0.50 froze). Write this into E0288/E0291 outcomes when the loops finish.
NEXT PREV for tools/l0015_rerun_phase.py = evidence/E0291/rerun-phase-20261220b.json (0.30 stretch share since 06:30Z 79%).

Checker Dec 20 review (reviews/2026-12-20-L0015.json) answered, D0306:
(1) tools/l0015_main_split.py OUT MIRROR -> evidence/L0015-main-split-20261220.json. 'main' 3D = E0076 (friction on)
288 steps Gamma 2.2-4.05: 272 completed, 9 overlap, 1 frozen, 6 cpu_budget; E0149 (friction off) 312 < 4.5 + 185 >= 4.5,
0 stops. No slow-ramp unmodified-with-friction run above 4.5 at any size. Previous summary's 'main 9 in 600, none above'
was wrong (corrected in this run's summary).
(2) tools/l0015_updown_variance.py OUT SURVEY... [-- T...] -> evidence/L0015-updown-variance-057-20261220.json (surveys
E0198 166993, E0290 168538, E0297 180417) and -084- (E0198 166996, E0290 168541, E0293 168912). Below 3.3: |down-up| <=
0.016 (0.57), 0.025 (0.84). 0.57: down higher 3.55-3.75 (3.65 0.403 vs 0.269, 3.7 0.548 vs 0.369), 0.5 runs up
[3.75,4.5] down [3.7,4.85]; down LOWER 3.8-4.5 by up to 0.76 (~10%); 3.4/3.45 stripes-down = same variance (label flip).
0.84: down lower from 2.8 up; 4.0-4.45 down 0.05-0.15 (squares) vs up 0.29-0.74 (mixed); 0.5: up [4.15,4.5], down none.
Seven-step stripes extension dropped. Use this tool for each loop as it completes.
(3) State's stop statement now distinct: L0016 Gamma 6 starts 12 distinct overlaps (18 rows) + 7 distinct freezes
(11 rows) = 19 in at most 124 steps; nudge 3 in 418.
No timer set: next job end (0.50 E0295, ~Dec 21 07:35Z) starts the line.

## f* 0.50 (E0295) 7-day limit (Dec 21 07:49Z run, service, job 175397 TIMEOUT, A1120)

evidence/E0295/limit-20261221.json (tools/l0015_limit_check.py OUT MIRROR/E0295 175397=0.50=A1120; its
experiment_id field set to E0295 by hand; copies summary/audit/slurm *-20261221.* beside it). Cancelled
07:35:47Z at 4.65 up, 5 of 25 cycles, 167.26 CPU-h, 494 saves inside cycles, save 1.9 min old, no slow
stretch at all in the step, no energy gain or audit failure. Per cycle (collisions per sphere): 188,
968,355, 24,644, 1,012,752, 48,726: every other cycle dear (~1M), running cycle 6 dear parity. At ~33
CPU-h a cycle, ~20 cycles left is ~4 more 7-day jobs. Continued as job 182441 (E0295-submit-050.sh A1120)
07:52Z. RESUMED (evidence/E0295/resume-check-20261221.json): first save 08:17Z, same step, cycles 5, saves
495, CPU 20.3 min on from 602,137 s.
Checker Dec 20-2 review answered in the state (D-none, wording only): (1) f* 0.84's weak way down
4.0-4.45 follows the skipped frozen 4.55 step; neither way has snapshots above 4.5, so where the ways
part is unknown; 4.0-4.1 down are 'mixed', squares from 4.15. A fixed-Gamma test should start from
step 180 (4.6 down, the checkpoint E0292 started from, in A1045) as well as 4.2: proposed direction.
(2) E0073 (L0016, 60,000 spheres, friction): nine of ten loops stopped going up between 4.0 and 4.4
(overlap, freeze or old CPU cap), f* 0.27 on its first step at 3.0 (the checker's 'all ten between 4.0
and 4.4' is narrowed to that).

## Frozen steps are abrupt and not specific to the nudge (Dec 14 20:14Z run, checker Dec 14)

evidence/L0015-frozen-steps-20261214.json (tools/l0015_frozen_steps.py OUT COPYDIR MIRROR; the
14 frozen summaries copied to evidence/L0015-frozen-steps-20261214/): 14 files = 10 distinct
freezes (E0206/E0214 pairs are down and up loops sharing their first step at 6.0, identical
freeze). 7 of 10 in L0016's unchanged engine, 3 in method/nudge. Phases 0.879-0.978, Gamma
2.05-6.0; 11 of 14 files had no slow stretch at all; 0.30 E0214 one 14-s stretch at the
freeze phase; 0.50 two at 0.927 then 22 h clean. Checker finding 2: the frozen cycle has no
audit (audits only at cycle end); only the energy-gain counter (0) covers it. Partial-cycle
energy balance from the counters NOT done. Which collision repeats in the frozen chunk NOT
done (needs an engine diagnostic; propose with the L0018 plain-engine comparison).

## Dec 15 20:20Z run (service, job 168682 TIMEOUT)

Checker Dec 14 (third) review answered: (1) tools/l0015_frozen_steps.py now adds
distinct_finished_steps_by_dim_engine_branch_friction (finished outcomes only; a step = one
(Gamma, f*, cycles, CPU s, outcome, frozen phase), so copies in continuation folders count once).
evidence/L0015-frozen-steps-20261215b.json: nudge 4/1,629 (2.46 per 1000), main 1/785 (1.27),
friction off (method/mu0-unmodified 0/1,662 + L0017 0/129), L0016 high-Gamma starts 124 steps,
7 distinct freezes (its 11 'frozen' rows are re-runs of shared first steps with different CPU).
Summaries carry no friction field (mu=? in the keys): friction is told by branch. (2) Running
summaries cited from now on are COPIED into evidence with their checksum (done for 0.27's).

## Relabelling (D0297 step 4, still to do)

Asked Chris Dec 8 (question, default if unanswered): does the way down from
Gamma 7.0 (f* 0.57, 0.84) need pattern types? Default: no new runs; mark those
steps patterned or not from the band variance, types only where a stored
checkpoint exists (about one step in ten, read as a state held 25 more cycles).

Steps without snapshots: 204 from E0185/E0288 (all loops, Nov 30 - Dec 7) and
the E0204 0.27 steps. Either a 25-cycle rerun with snapshots from kept
checkpoints (only every 0.5 in Gamma, --keep-checkpoints-every 0.5; as
tools/l0016_relabel_run.sh), or patterned/unpatterned from 'var'/'spec'.
Redraw: `uv run python tools/l0015_pattern_diagram.py lines/L0015/pinned/phase-diagram.svg
<E0198 survey files> <new survey files> --date <d> --source "..."` (last
file per f* wins). 0.27's 2.05-up drawn as stopped, 2.1 follows a double step.
E0290 survey (evidence/E0290-labels.json): 457/458 old steps agree with E0198.

## What's next

0. (done Dec 15 02:55Z) all seven continuations resumed from their saves
   (evidence/E0291/resume-check-20261215.json, tools/l0015_resume_check.py OUT LIMIT.json
   MIRROR/E0291 OLDJOB=NEWJOB...). Gamma 4.6 restarted cycles: 0.38 175.09 h own, phase
   >= 0.8498; 0.44 184.92 h, >= 0.8747; 0.30 third cycle >= 0.8736 (step 180.86 h)
   (rerun-phase-20261215.json; LOOPS in tools/l0015_rerun_phase.py now point at
   176504/176506/176510; next PREV = evidence/E0291/rerun-phase-20261215.json). Pace over
   ~6.5 CPU-h: 0.00036 phase/h for both, i.e. 348 h (0.44) / 411 h (0.38) to phase 1
   vs headroom 115 / 125 h (pace-20261215.json; varied ~3x between readings).
   (done Dec 15 20:20Z run) f* 0.27 hit its limit (job 168682, A1096) at 4.55 up, 13 of 25
   cycles, 231.96 h step CPU, save 18.2 min old, no slow stretch, audit clean
   (evidence/E0291/limit-20261215-027.json, summary copied to evidence/E0291/f027-limit-20261215/).
   Continued as job 176872 (E0291-submit-027.sh A1096). Resumed from its save (evidence/E0291/resume-check-20261215-027.json, 493 saves, 232.29 h at 20:43Z).
   (done Dec 15 21:28Z run, fallback timer: nothing to continue) f* 0.27 pace written
   (checker Dec 15): evidence/E0291/f027-pace-20261215.json (tools/l0015_f027_pace.py OUT
   LIMIT.json SUMMARY AUDIT JOB_START): 17.84 h/cycle, ~213 h left, at that pace ends ~Dec 24
   18:28Z, after the Dec 22 20:22Z limit (rough estimate, likely low). Gamma 4.6 restarted
   cycles (rerun-phase-20261215b.json, pace-20261215b.json): 0.38 193.40 h own, phase >= 0.8584,
   301 h to phase 1 at pace vs 106.6 h headroom; 0.44 203.48 h, >= 0.8788, 555 h vs 96.5 h;
   0.30 third cycle >= 0.8788. Stretch share 1.4% (0.38), 26% (0.44), 20% (0.30).
   NEXT PREV for tools/l0015_rerun_phase.py = evidence/E0291/rerun-phase-20261215b.json.
   No timer set: the job ends (Dec 21-22) start the line.
1. (done Dec 8) snapshots and resumes confirmed.
2. (done Dec 8 20:07Z) f* 0.27 continued under E0291 as job 168682 from A1044
   (evidence/E0204/limit-20261208.json); resume confirmed Dec 8 20:33Z (cycle 5,
   65.26 h, 1 save inside cycle 6). Cycle 6 finished by Dec 11 (see above). Still to
   check: the step's snapshots are kept when it completes.
3. Relabel the steps without snapshots; redraw the pinned diagram.
4. Follow 0.38/0.44/0.50 restarted Gamma 4.6 cycles: rerun
   tools/l0015_snapshot_check.py then tools/l0015_rerun_cost.py, and the slow-stretch
   phase (as evidence/E0291/rerun-phase-20261211.json); also f* 0.30's third 4.6 cycle.
   Dec 13 figures in the section above (no timer: the limits start the line). Dec 9 09:09Z (evidence/E0291/check-20261209.json,
   rerun-cost-20261209.json): own CPU 0.38 37.94 h, 0.44 47.82 h, 0.50 47.93 h;
   none finished, no slow stretch. 172 steps finished since the switch, all with
   snapshots. 0.33 (5.05 down) and 0.74 (4.75 down) have been to 7.0 and back down;
   0.57 at 4.7 down, 0.84 4.55 down, 0.65 4.65 up, 0.30 4.6 up cycle 3.
6. (done Dec 10) f* 0.84 loop complete and labelled (E0292, E0293); diagram redrawn.
5. Judge E0185 when loops finish (falsified on frozen time at f* 0.27 2.05
   up, A0781 step-021-g2.05; per-cycle costs from audit.json). E0288's
   outcome likewise (its loops now continue under E0291).

## Rules learned

- sequel-data/tmp is shared and other lines empty it mid-run: keep anything
  a running script needs in sequel-data/logs.
- program submit refuses while the tree has uncommitted changes: commit
  first, and don't edit tracked files while a chain of submits runs.
- The service records ended jobs on main itself: merge main into the line
  branch to see them (Dec 7: three of seven were recorded only there).
- A run started for already-collected jobs: check progress.md; do planned work.
- The system python3 has no numpy: run tools with `uv run python`.
- Per-cycle costs from each cycle's audit.json count, never step averages.
- Tests: pytest with `--basetemp ~/Projects/experiments/sequel-data/tmp/pytest/...`.
- Take every ledger `at` from `date -u` when writing the record.
- `--input A0123:sub/path` lands at `$ROBOROBO_IN/<basename of sub/path>`.

## Key evidence files

- `evidence/E0291/pilot.json`, `evidence/E0291/resume-check-20261207.json`,
  `evidence/E0291/at-cancel-20261207.json`
- `evidence/E0185/limit-20261207.json`, `evidence/E0288/progress-20261207b.json`,
  `evidence/E0289-results.json`, `evidence/E0287-results.json`
- `evidence/E0198-labels.json`, `evidence/E0185/progress-2026120*.json`,
  `evidence/E0185/slow-cycle-2026120*.json`, `evidence/E0185/f084-steps-2026120*.json`
- `evidence/E0089-cycle-table.json`, `evidence/E0089-step-table.json`,
  `evidence/E0065-results.json`, `evidence/E0088-comparison.json`

## Tools

- `tools/ramp.py`, `tools/continue_loop.sh`, `tools/field_recorder.py`,
  `tools/lc_counters.py`, `tools/inelastic_ball.py`, `tools/lc_subcycle.py`
- `tools/l0015_loop_progress.py OUT EXP NOTE <mirror job dirs>`
- `tools/l0015_slow_cycle.py OUT NOTE [PREV=old.json] LABEL=summary...`
- `tools/l0015_step_costs.py OUT LOOP_DIR --from-step N`
- `tools/l0015_snapshot_check.py OUT evidence/E0291/resume-check-20261207.json MIRROR/E0291`
- `tools/l0015_rerun_cost.py OUT CHECK.json` (own CPU of restarted cycles)
- `tools/l0015_updown_costs.py OUT RAMP GAMMAS LOOP_DIR G,G` (up vs down step cost, per-cycle events)
- `tools/l0015_branch_variance.py OUT SURVEY [GMIN GMAX]` (band variance up vs down, edges by cut-off)
- `tools/l0015_rerun_phase.py OUT MIRROR/E0291 [PREV.json]` (slow stretches, furthest phase, stretch CPU share)
- `tools/l0015_resume_check.py OUT LIMIT.json MIRROR/E0291 OLDJOB=NEWJOB ...` (continuation resumed from save?)
- `tools/l0015_frozen_steps.py OUT COPY_DIR ROOT...` (every frozen summary under mirror and runs/, with
  per dim/engine denominators; Dec 15: 12 distinct 3D freezes, 8 unmodified engine (1 main of 785
  summaries, 7 L0016 of 124 high-Gamma starts), 4 nudge of 5,326; evidence/L0015-frozen-steps-20261215.json)
- `tools/l0015_stop_kinds.py OUT COPYDIR ROOT...` (freezes AND overlap stops per distinct step by branch, size, Gamma band)
- `tools/l0015_failed_step.py`, `tools/l0015_own_cpu.py`, `tools/l0015_f027_cycles.py` (Dec 19: failed step record, own CPU of restarted cycles, f* 0.27 per-cycle with carry check)
- `tools/l0015_pattern_diagram.py` (the pinned file), `tools/l0013_phase_survey.py`
- `tools/l0015_subcycle_test.py` (E0287), `tools/l0015_save_cost_test.py` (E0289)
