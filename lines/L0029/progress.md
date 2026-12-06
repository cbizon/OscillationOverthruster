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

## Jobs in flight (Hatteras)

- E0274 loops (submitted 07:53-08:01Z Dec 5, 5-day limit): f* 0.84 168196,
  0.74 168197, 0.65 168198, 0.57 168199, 0.50 168200, 0.44 168201, 0.38
  168210, 0.33 168211, 0.30 168212, 0.27 168213. Output
  $ROBOROBO_OUT/loop (ramp.jsonl, step-KKK-gG/). When one hits the limit
  (state TIMEOUT), resubmit with the same command plus
  `--input A<its artifact>:loop` and a first line that copies
  $ROBOROBO_IN/loop to $ROBOROBO_OUT/loop (ramp.py resumes from the last
  checkpoint; check that the input path layout matches before submitting).
- E0274 at 09:00Z Dec 5: holds done 4 (0.84, 0.74), 3 (0.65), 2 (0.57,
  0.50), 1 (others) (mirror step-*/summary.json minus the one running).
- E0274 at 12:45Z Dec 5: about 25 holds done at f* 0.84 (at Gamma 4.25),
  22 (0.74), 18 (0.65), 16 (0.57), 15 (0.50), 13 (0.44), 10 (0.38),
  6 (0.33), 7 (0.30), 5 (0.27) (mirror step summaries minus one).
- E0274 at 05:15Z Dec 6: 31 holds done (0.84, 0.74, at Gamma 4.55), 30
  (0.65 0.57 0.50 0.44 0.33 0.27, at 4.5), 28 (0.38, 0.30, at 4.4)
  (count of step dirs minus the running one).
- E0272 still running: 168165 (Gamma 5.0 f* 0.44): cycle 134 of 200 at
  05:15Z Dec 6, about 672 CPU s a cycle, about 12 hours more. All others done and
  drawn (A0980 A0982 A0985 A0986 A0989 A0990).
- E0274 at 08:11Z Dec 6: 31 holds done (0.84, 0.74, running 4.55), 30
  (0.65 0.57 0.50 0.44 0.33 0.27, running 4.5), 29 (0.38), 28 (0.30);
  each loop about 20-24 CPU-h so far. Jobs end at the 5-day limit about
  08:00Z Dec 10.
- E0272 168165 at 08:11Z Dec 6: cycle 152 of 200, 660 CPU s a cycle,
  about 9 h left; worst residual 5.2%, 67 cycles above 3.4%, all odd.
- Wake timer: Dec 6 17:33Z.

## Next

1. `program jobs`. Paper points: when the last one (Gamma 5.0) ends, fetch
   fields.npz (`program fetch A....:out/run/fields.npz`) and redraw
   evidence/E0272-patterns.png with all seven (command below), compute the
   correlations with `--stats` and the square check with `--fourier`, write E0272's outcome. Paper for the last point: e flat f/2. Outcome: period at all, shape
   at four, squares undecided at box 100 (state it so); residual range
   over all seven; say Gamma 5.0 is above the others and in which cycles
   (odd ones so far). Take 'ended' from the clock just before the final commit.
2. Loops: mirror shows ramp.jsonl per loop; report holds done. Fields are
   only on Hatteras; to redraw the pinned diagram before a loop ends,
   consider a small analysis job next to the data, or wait for the
   artifact at the 5-day limit. Label with tools/l0013_phase_survey.py and
   draw with tools/l0029_phase_diagram.py.
3. Sub-cycle checkpoints (D0289): build in tools/ramp.py or the recorder a
   checkpoint by CPU time (<= 30 min), and test resumed == uninterrupted,
   before any loop reaches Gamma 2.3 going down; else hold loops at 2.3.
   Reprice the climb with tools/l0029_mirror_report.py once loops are past
   Gamma 4.5 (the price's anchors there are 5-80x low).
4. Open question to Chris (Dec 5): whether the loops should go below
   Gamma 2.3 at all. Default: they do, after the patterned range. Don't
   re-ask; the Dec 6 repricing (about 13,000 of 15,000 CPU-h below 2.3)
   is reported in that run's summary. The loops reach Gamma 2.3 on the way
   down only after about 175 holds (81 up, 94 down); at the Dec 6 rate
   near Gamma 4.5 (5-25 h a hold) that is weeks away. Answer the Gamma
   1.7/2.2 audit residuals in the summary alongside this question.

## Notes

- Scratch only in ~/Projects/experiments/sequel-data/tmp/l0029/. tmp/fetch is shared and other
  lines empty it mid-run: fetch right before use.
- Submit jobs one at a time; a submit takes ~25 s.
- `program submit` refuses while tracked files are modified.
- Draw paper points: `MPLCONFIGDIR=~/Projects/experiments/sequel-data/tmp/l0029/mpl uv run -q --no-project --with matplotlib --with numpy python tools/l0029_paper_points.py evidence/E0272-patterns.png DATE "b|3.0|0.44|stripes, f/2|PATH/fields.npz" ...`
- Draw diagram: `MPLCONFIGDIR=... uv run --no-project --with matplotlib python tools/l0029_phase_diagram.py OUT.svg --date D [SURVEY_JSON]`.
- The clock runs slower than it feels: take `date -u` before writing any `at`.
