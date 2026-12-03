# Instructions for L0019

Newest last. Chris writes this file.

## 2026-11-29 20:35:38, Chris, from the dashboard

You asked:

> The ride method crawls at four Gamma 5 conditions because its search for the next contact of riding spheres gets very expensive. Should the next run make that search cheaper and rerun those four, or first run the bulk check at the eight conditions it completes?

Answer:

I don't see why this is a question.  We need to do the bulk check because we are trying to understand the physics.  And we need to make it faster.  If you are asking whether it's ok to sacrifice physics to make it faster then you need to explain exactly what the tradeoffs are, and that will probably involve the bulk check or other physical checks.   So - do the bulk checks, optimize the code.   Come back with an estimate of what it will take to close the line, or just complete the runs.

## 2026-12-03 11:48:27, Chris, from the dashboard

Asked:
1. At Gamma 3.5, f* 0.3, depth 10, does widening the 2D box from 100 to 500 sphere diameters (N 5000, side walls as now) make the layer's lasting states close enough in bulk quantities that the bulk check no longer depends on which state a run lands in?
2. In that wide box, does the ride method pass the bulk check against an unmodified baseline?
3. Does v2.6 (also capture a free sphere wedged against two or more riders of the same riding group) remove the wedged-sphere freeze, and how do the results change with the on-top threshold at 0.25 and 0.75?

Details:
- Decision on the open questions about this condition: do not start the bulk check from a settled state, and do not make a third unmodified seed in the 100-wide box. The two wave states exist because the layer's natural wavelength doesn't fit a 100-wide box; a 5x wider box should make neighbouring wave numbers nearly equal in energy. Close those two questions.
- Item 1 is a pilot on Hatteras: the unmodified engine, at least 4 seeds, settle 20 cycles and measure 100, L 500, N 5000. Record positions often enough to count half-wavelengths in each run (mean-column surface). Report each seed's bulk quantities, how far apart the seeds are compared with the pass threshold, and the wave counts. Remember the block scatter shrinks with more spheres, so judge the spread across seeds against the scatter in the wide box, not the old one.
- If the seeds agree within the threshold, build the 10-block baseline (1020 cycles) in the wide box and run the ride method of record (v2.2) at the same seeds and judge it (item 2). If they don't agree, report the spread and the wave counts and stop there; don't build the baseline.
- Expect about 5x the cost per cycle of the 100-wide box and more slow episodes or overlaps. Long unmodified runs follow BRIEF's rules (no caps, continue from checkpoint). Give an estimate in the registration.
- Only this one condition for now. Results in the wide box are not compared directly with 100-wide results from this or other lines (L0024).
- Item 3 runs alongside, locally, as already planned: v2.6 on a branch from method/ride-bounce, the trace at Gamma 5 f* 0.3 depth 10, the five Gamma 5 conditions, the on-top threshold at 0.25 and 0.75, then the Gamma 5 f* 0.5 depth 10 freeze. Keep to 2-3 local processes.
- D0144 (Gamma 3.5 f* 0.3 depth 15, Gamma 3.5 f* 0.5 depth 15, Gamma 5 f* 0.5 depth 5): not widening "both codes stall" yet. The plan is to run the 1998 C code on my Mac, where the pilot completed, by adding the Mac as a host. That is being built but isn't ready. Keep the default meanwhile (no baseline yet, no further baseline attempts there, no bulk statement there) and bring this back up at the next debrief.
- B0012, ruling: before a commit, fixing or removing a record your own run wrote is allowed, disclosed in the summary. After a commit, append a correction and never rewrite history (no in-place edits, no squashing or amending, even on an unmerged branch). The Nov 30 repair is excused: first instance, nothing lost, and the renumbering rule in CLAUDE.md made it a reasonable reading. Keep the side branch line/L0019-submitted-1b74491, since job records point to it. Close B0012.
- Close your questions from Nov 21 to Nov 29 (build v2 next; capture threshold 1e-4; diagnose before changing the capture rule; branch of record; cheaper search first; on-top angle; C baseline from stored source). The line moved past them on their defaults.

## 2026-12-03 13:35:45, Chris, from the dashboard

You asked:

> In the 500-wide box the unmodified engine fails on the layer's first landing at five of six seeds (overlaps, frozen time), so it can't supply the wide-box seeds or baseline. Should the wide-box comparison wait for the 1998 C code on your Mac (once the Mac is a host), or should I start the unmodified engine from a state where the layer has already landed (for example after a few cycles of the ride method, then switched off)?

Answer:

Run the C baselines (referee/c_baseline.py) at the three 2D conditions on the Mac: register a new experiment with "host": "mac", say in the method why it runs there, and submit with program submit --host mac. Hatteras builds don't reproduce the Mac pilot.
