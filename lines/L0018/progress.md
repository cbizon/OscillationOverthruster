# L0018: Wider or deeper box

## Status

Active. Chris answered B0009 on Nov 29 (lines/L0018/instruction.md):
resume the seven cancelled friction-off loops, ignore the caps, complete the
run. Resumed Nov 30 as E0149 (seven Hatteras jobs, table below), with no
total CPU cap and E0074's 4 CPU-hour per-step cap unchanged (D0117). The
frictionless branch method/mu0-unmodified (765c1f0) is gone from the
repository, so the jobs run main's engine with SEQUEL_MU=0 (D0118; same as
L0017's D0115). B0009 resolved. NOTE: id D0118 is also used by another line's
decision (Ride v2.1, 02:40Z); ours is the one stamped 02:20:38Z (said in D0136).

Nov 30 11:27Z run: f* 0.57 (166343, A0459) collected, COMPLETE: 213/213
steps, no stop, 13 resumed steps all mu 0 / mu_override "0", first resumed
step 0.83 times the step before the cancel, costliest resumed step 0.954
CPU-h (Gamma 1.7 down), loop 101.147 + 8.96 = 110.11 CPU-h, median cost
ratio up 10.09, down 8.2, resumed steps 11.9 (evidence/E0149-results.json).
Checker Nov 29 findings answered: D0136 corrects D0117's "about 1 CPU-hour"
(largest steps 0.87 to 3.21 CPU-h, f* 0.84 to 0.27; a cap stop gets resumed
with a larger cap); E0149 outcome must say engine main + SEQUEL_MU=0 (D0118),
not 765c1f0; count own cluster jobs' CPU up to run end in cpu_hours.

Dec 1 04:54Z run (service, 166345 ended): collected f* 0.50 (166344, A0657,
ended earlier and not yet collected) and f* 0.44 (166345, A0677). Both
COMPLETE, 213/213, no stop, checks 1-4 pass: resumed steps 26 and 49, all mu
0; first resumed step 0.93 and 0.78 times the step before the cancel;
loops 101.1+16.2 = 117.34 and 101.1+26.3 = 127.45 CPU-h; costliest resumed
step 1.207 and 1.359 CPU-h (both Gamma 1.7 down); up-leg cost ratio median
9.95 and 9.75, down 8.2 and 7.6. Pinned table regenerated.

Dec 1 23:48Z run (service, 166349 ended): collected f* 0.38 (166349, A0791).
COMPLETE, 213/213, no stop, checks 1-4 pass: 72 resumed steps, all mu 0;
first resumed step (Gamma 5.25 down) 0.82 times the step before the cancel;
loop 101.141 + 45.124 = 146.27 CPU-h; costliest step 2.196 (step 0), costliest
resumed 1.346 (Gamma 1.7 down); cost ratio median up 9.68, down 8.835.
Checker Nov 30 findings answered: pinned table header now names
evidence/E0149-results.json; running loops' progress now written to
evidence/E0149-results.json "in_progress" (collect_e0149.py, hard-coded
RUNNING map) before quoting it. In progress at 23:50Z: 0.33 189/213 (2.9
down), 0.30 170 (3.85 down), 0.27 141 (5.3 down); f* 0.27 step 130 (Gamma
5.8 down) used 2.287 of 4 CPU-h, the largest resumed step so far: watch for
a cap stop there (resume with larger cap, D0136).

Dec 2 23:44Z run (service, 166354 ended): collected f* 0.33 (166354, A0886).
COMPLETE, 213/213, no stop, checks 1-4 pass: 97 resumed steps, all mu 0;
first resumed step (Gamma 6.5 down) 0.89 times the step before the cancel;
loop 101.138 + 69.051 = 170.19 CPU-h; costliest step 2.531 (step 0),
costliest resumed 1.697 (Gamma 1.7 down, last step); cost ratio median up
9.68, down 8.685. Checker Dec 1 findings answered: time left now from the
same steps of the finished f* 0.33 loop (evidence/E0149-time-left.json:
0.30 ~16.3 h, 0.27 ~31.1 h); pinned table rows of running loops now filled
from E0149-results.json "in_progress" (steps done, time read). In progress
at 23:45Z: 0.30 199/213 (2.4 down), 0.27 178/213 (3.45 down), no stop.

Dec 3 17:02Z run (service, 166357 ended): collected f* 0.30 (166357, A0900).
COMPLETE, 213/213, no stop, checks 1-4 pass: 113 resumed steps, all mu 0;
first resumed step (Gamma 6.7 up) 0.84 times the step before the cancel;
loop 101.136 + 86.37 = 187.51 CPU-h; costliest step 2.863 (step 0), costliest
resumed 1.768 (Gamma 1.7 down, last step); cost ratio median up 10.99, down
6.92. Previous estimate (16.3 h from Dec 2 23:45Z) was a lower bound: ended
17.2 h later. Checker Dec 2 finding answered: budget now quotes program
check's weekly figure (1139.5). In progress at 17:03Z: f* 0.27 197/213
(2.5 down), no stop, ~18-20 h left (evidence/E0149-time-left.json, from the
same steps of the 0.33 and 0.30 loops).

## What is done

- Cost holds (E0070, Nov 18): twice as wide costs 4.7 to 5.6 times the
  paper's box per cycle; twice as deep costs 12 to 18 times, not the 3.8
  scaled from 2D.
- Onset loop at L 200 (E0071, completed Nov 20): f* 0.44, Gamma 1.7 to
  3.0 and back, 25 cycles per step, no friction. 53 steps, all completed.
  22.9 CPU-hours, 311 MB.
- Tradeoff written (evidence/wider-vs-deeper.md).
- Field storage (D0054, D0057): width-200 passes store no height grids, only
  ring spectra and variances (fields.npz: time, frame, var, spec), at 32
  phases a cycle; checkpoints at Gamma multiples of 0.5.
- E0076 per-loop evidence: evidence/E0076-interim.json (every step of every
  loop from the mirrored summary.json, with sha256; end_comparison per loop;
  width100_stop_modes; down_leg_cost_ratio, 75 pairs, median 7.42;
  up_leg_cost_ratio, 114 pairs, median 7.31; width100_cost_jump_near_3_35).
- E0076 working ranges (Nov 25): evidence/E0076-results.json. Table per f*
  of floor and highest Gamma at both widths with the stop type at each end
  (CPU cap, overlap, stall). At no end where the comparison means something
  (physical stop at both widths, or one-sided) did width 200 reach further
  than width 100. NOT "never": at the f* 0.50 floor (cap stop at both
  widths) width 200 went 0.05 lower (2.35 vs 2.4); checker Nov 25, fixed.
  Comparable ends (physical stop at both widths): f* 0.65 floor 2.4 vs 2.25,
  top 3.9 vs 4.1; f* 0.57 top 3.8 vs 4.0; f* 0.44 top 4.0 vs 4.0. First-step
  failures: four of ten at width 200, one at width 100. 343.6 CPU-hours.
- f* 0.38 (Nov 25): floor 2.45 (cap at 2.4), top 4.0 (8.0 CPU-hour up cap at
  4.05 after 17 cycles; cost per cycle 14 times the 4.0 step). Width 100:
  2.35 (overlap at 2.3) to 4.0 (stall at 4.05, cost per cycle 17 times).
- Checker Nov 24 third review answered: f* 0.57 up median is 11.35 (write
  11.4, not 11.5); the high up-leg medians come from width-100 cost jumps
  near Gamma 3.35 (down at 0.44 and 0.57, up 1.7 times at 0.38), so they do
  not size up-leg caps; that proposal is withdrawn. Timestamps: write the
  real time when appending to the ledger.
- E0075 nudge f* 0.27 (164684, A0094): first-step cap after 49 of 50 cycles.
- E0075 nudge f* 0.38 (164681, A0186, Nov 25): floor 2.45 (2.0 CPU-hour cap
  at 2.4, 24 of 25 cycles), top 4.35, stall (frozen_time) at 4.4 in cycle 25
  at 6.51 CPU-hours (under the 8.0 cap). 50 steps, 75.1 CPU-hours, clean.
  Width-100 nudge (E0065 loop nudge-3d-f0.38): 2.25 (0.5 cap at 2.2) to 4.35
  (0.5 cap at 4.4 after 19 cycles). Top: same last step, one-sided (wall at
  Gamma 4.4 in both boxes). Floors: cost floors, not comparable. Matched-step
  cost ratio 7.6 down (11 pairs), 10.3 up (38 pairs). In E0076-interim.json
  (loops[-1]). The up leg resumes at floor+0.05 by design (ramp.py skips
  steps at or below the floor).
- E0075 nudge f* 0.74 (164676, A0187, Nov 25 third run): floor 2.3 (2.0
  CPU-hour cap at 2.25, 23 of 25 cycles), top 4.45 (8.0 CPU-hour cap at 4.5,
  12 of 25 cycles). 58 steps, 77.1 CPU-hours, clean, no stall. Width-100
  nudge: 2.05 (0.5 cap at 2.0) to 4.4 (0.5 cap at 4.45). All four ends are
  cap stops: not comparable. Matched-step cost ratio 8.8 down (14 pairs), 7.7
  up (42 pairs). In E0076-interim.json (loops[-1]).
- Checker Nov 25 second review answered: width-100 nudge loops stopped at
  4.45 (five), 4.4 (two), 4.5 (one), not all at 4.4; up caps are 16 times
  width 100's (8.0 vs 0.5), above the cost ratio, so only down caps are too
  small; 09:50Z stamps corrected to 09:37Z.
- E0075 all ten nudge loops (Nov 26): evidence/E0075-results.json
  (summary_table, findings, per-step data of the last seven loops; the
  first three are in E0076-interim.json). Collected with
  tools/collect_width200_loops.py (reads the mirror and job records).
  Floors 2.3 to 2.5 at width 200, 0.1 to 0.3 above width 100 at every f*;
  tops 4.35 to 4.5. Every end a CPU cap stop except the f* 0.38 stall at
  4.4, so none is comparable. Against the width-100 loops continued with a
  2 CPU-hour up cap (E0072, from evidence/E0085-nudge-wall-fields.json):
  width 200 never further, 0.05 to 0.15 short at five f*, still caps.
  Cost per cycle: steep rise from 4.35-4.4 in both boxes for f* 0.84-0.38,
  a bit steeper at width 200; at f* 0.33 one step earlier at width 200
  (10.3 times from 4.3 to 4.4 vs 2.0). Matched-step cost ratio down
  8.7-9.5, up 7.3-7.9 (f* 0.84-0.44), 10.1-10.3 (0.33, 0.30).
- E0074 all ten (Nov 26 second run): evidence/E0074-results.json (summary_table,
  findings, per-step data; supersedes E0074-interim.json, whose two loops
  reproduce step for step). No step stopped in any loop. Matched-step cost
  ratio median up 9.7 to 11.1, down 7.0 to 9.9. collect_width200_loops.py now
  lists a step still running at cancel as interrupted_steps.
- E0074 f* 0.84 and 0.74 (Nov 26): evidence/E0074-interim.json. All 213
  steps, clean, 80.5 and 89.9 CPU-hours; costliest step 0.95 CPU-hours (cap
  4); matched-step cost ratio about 10 (E0070's cost holds said 4.7-5.6).
- Pinned table lines/L0018/pinned/working-ranges.md, regenerate with
  `python3 -I tools/l0018_pinned_ranges.py` after new evidence.
- Checker Nov 25 third review answered (Nov 26): "up caps exceed the cost
  ratio" holds for NUDGE loops only (16 times vs 7.3-10.3). Baseline
  (E0076) up caps were 4 times (2.0 vs 8.0), below its cost ratio 7.4-11.4;
  baseline floors include physical stops (f* 0.65 both widths; width-100
  overlap at f* 0.38). closes_when's "about seven times down" updated to
  about 9 down, 7-10 up (nudge).

## Jobs in flight

E0149 on Hatteras, submitted Nov 30 about 02:20-02:35Z. Each copies the
cancelled run folder's loop (artifact:out) to $ROBOROBO_OUT/loop and runs
tools/continue_loop.sh -> tools/ramp.py with E0074's arguments and
SEQUEL_MU=0. Remaining CPU (checker's Nov 26 pricing of the remaining
steps): about 6, 13, 27, 35, 57, 120, 144 CPU-hours.

| f* | input | job | wall time | resumes at |
| --- | --- | --- | --- | --- |
| 0.57 | A0204:out | 166343 | 1 day | DONE Nov 30 11:24Z, A0459, collected |
| 0.50 | A0205:out | 166344 | 30 h | DONE, A0657, collected Dec 1 |
| 0.44 | A0206:out | 166345 | 2 days | DONE Dec 1 ~04:40Z, A0677, collected |
| 0.38 | A0207:out | 166349 | 2.5 days | DONE Dec 1 23:42Z, A0791, collected |
| 0.33 | A0208:out | 166354 | 4 days | DONE Dec 2, A0886, collected |
| 0.30 | A0209:out | 166357 | 7 days | DONE Dec 3 16:57Z, A0900, collected |
| 0.27 | A0210:out | 166359 | 7 days (may need one more resume) | after Gamma 5.95 up |

Progress at 05:00Z Dec 1 (steps done, all completed, largest resumed step
1.0 CPU-h): 0.38 191/213 (Gamma 2.8 down); 0.33 154 (4.65 down); 0.30 138
(5.45 down); 0.27 121 (6.3 down; ~25 steps per 17 h, ~64 h left, inside 7
days). Mirror step dirs sit beside step-*.log files: glob step-*/ only.

Progress at 11:30Z Nov 30 (resumed steps done, all completed): 0.50 at
step 203 (Gamma 2.15 down, 10 left, ~9 h); 0.44 at 186 (3.0 down); 0.38 at
153 (4.65 up); 0.33 at 128 (5.9 down); 0.30 at 113 (6.65 down); 0.27 at 96
(6.5 up). Largest resumed step 0.89 CPU-h.

Collect with `program jobs`, then `python3 -I tools/collect_e0149.py
hatteras-<job>` (merges the loop into evidence/E0149-results.json, runs the
checks below plus check 4: every step's CPU against the 4 CPU-h cap), then
`python3 -I tools/l0018_pinned_ranges.py` (overlays E0149 rows). ramp.jsonl is not mirrored (not
in fetch patterns); per-step summary.json files are. Checks at collection:
(1) every resumed step's counters.json says mu 0 and mu_override "0"; (2)
the first resumed step's cost per cycle within 1.5 times the step before
the cancel; (3) cpu_hours of the E0149 job record + E0074's 101.1 = loop
total. A loop cut by its wall time is resumed the same way from its E0149
artifact (input A0xxx:out/loop).

Resume check done Nov 30 (evidence/E0149-resume-check.json): f* 0.57 step 200
(Gamma 2.3, the interrupted step) completed 25/25 cycles, mu 0.0, no audit
failures, 68.9 CPU-s a cycle vs 83.1 at step 199 (0.83 times). Checks (1) and
(2) above still to do for the other six loops at collection.

E0074 jobs 164668 to 164674 cancelled Nov 26 (artifacts A0204 to A0210);
164667 (f* 0.65) completed (A0203).

## What is next

- Collect E0149's last job (f* 0.57 to 0.30 done; f* 0.27, 166359, ~18-20 h
  from Dec 3 17:03Z, inside wall time ending ~Dec 7 02:30Z). Estimate time left from the
  same steps of a finished loop (checker Dec 1), not a guess. If a step ends on a cap stop,
  resume that step with a larger cap (D0136). Then rewrite the E0074 results
  over all ten loops and regenerate the pinned table.
- LESSON: a Hatteras job with a wall time over 100 hours on one core can pass
  the 100 CPU-hour per-run limit. Check wall time x cores against it at
  submission, and use ramp.py --max-cpu-hours-total.
- E0076's registered judgement is on onset (where the pattern appears),
  not on the working range: "fails if at 3 or more f* where both boxes have
  an onset the L 200 onset is more than 0.1 in Gamma from the paper's box".
  No onset has been measured for E0073 (width 100) or E0076. The rule named
  in E0071 (tools/loop_analysis.py, first of three rising steps above the
  flat level) is not in the repository. Next: record a decision on the
  amplitude measure and onset rule, measure at both widths, then write the
  E0076 outcome. A pilot at f* 0.38 was run Nov 25 (see the session summary):
  it says whether these loops reach a flat layer at all.
- Fetching: tmp/fetch is shared with other lines running at the same time
  and gets emptied under you. Copy each fetched file to tmp/L0018/ at once.
  One fetch takes about 3 to 7 s; a whole loop's fields.npz about 3 to 5 min.
  For all 15 loops, a Hatteras job next to the data is quicker.
- Onset rule (checker Nov 25): judge the pattern by its wavelength in sphere
  diameters, not by ring index or a variance share above one half; at width
  200 the pattern ring holds a smaller share (0.3 to 0.54 vs 0.5 to 0.76)
  because rings at larger k hold more modes, and width 100 cannot resolve
  wavelengths between 33 and 25 diameters.
- Compare the E0071 onset at L 200 with E0060 at L 100 for f* 0.44.
- If E0089 shows the nudge cost drops above Gamma 4.65, a width-200 nudge
  rerun above the wall would need far larger caps (all E0075 loops ended).
- Cap scaling: for the NUDGE loops only the width-200 down caps are short
  of the cost ratio (4 times vs 8.7 to 9.5); nudge up caps (16 times vs
  width 100's half hour) exceed it (7.3 to 10.3), but against the continued
  width-100 loops (2 CPU-hour up cap) they are only 4 times. BASELINE loops:
  down and up caps both 4 times, below the cost ratio 7.4 to 11.4.

## Key evidence

- evidence/E0074-results.json (friction off, all ten loops)
- evidence/E0076-results.json (working ranges, all ten loops)
- evidence/E0076-interim.json (per-step data, cost ratios)
- evidence/E0070-results.json (cost holds)
- evidence/wider-vs-deeper.md (tradeoff)
- evidence/D0054-width200-fields.json (field storage reduction)
- sequel-data/runs/E0071/ (onset loop data, 311 MB)
