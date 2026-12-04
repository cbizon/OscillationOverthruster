# Instructions for L0020

Newest last. Chris writes this file.

## 2026-11-29 21:56:40, Chris, from a discussion

Asked:

1. Find a stiffness and a time step (kicks per contact time) at which grapenuts passes all of our checks at every condition of the referee's grid. These are the only two things you may change. Everything else in grapenuts stays as it is.
2. Then back those two off to the cheapest setting that still passes everything.
3. Come back with comparisons of the physics and of the computational cost: the setting that passes, the cheapest setting that passes, and what each costs against the baselines.

Details:

- You have two knobs. Work on them until you have the answer. Don't come back to me between steps with intermediate results or questions about which setting to try next; decide that yourself and keep going across runs. Come back when you have a passing setting and its backed-off version, or when you can show that no setting passes.
- My guess is that it needs a stiffer spring and shorter steps than the 1e7 and 1e8 at 20 kicks run so far, and that it can then be backed off. Start stiff and fine, confirm it passes, then relax.
- The checks:
  - Every run completes 120 cycles with no slowdown, at all twelve 2D conditions and the 3D case.
  - Bulk physics agrees with the baseline at every condition that has one: sequel's unmodified engine where it runs, the 1998 C code where it stalls, as BRIEF.md says. Where both stall, say so and show how the result moves with the two knobs.
  - Energy: first make the audit count the springs' dissipation, since the referee's sum leaves it out. Do that in your own copy of the audit loop; the referee itself stays as it is. Then measure how the error falls with each knob, and say what stiffness and step would be needed to meet the referee's 1e-8 and what that would cost. If that is in reach, that is the check. If it is not, show me the scaling that says so, and use this instead: no net gain over a run at any condition, with the error shrinking as the step shrinks. Report the size of the error as net over the run and as the range over single cycles, both signs, in the same units everywhere.
- Three seeds at any setting you report as passing.
- Before the layer runs, measure the energy error of an isolated two-ball spring collision at the settings you use, so the layer error has something to be compared against.
- What I want to see at the end is one table per setting worth showing: each condition, pass or fail on each check, the bulk quantities against the baseline, the energy error, the largest overlap, and CPU seconds per cycle next to the baseline's. Then a short statement of what the cheapest passing setting costs relative to the stiffest one and to the baseline.
- If no setting passes, say which check fails, at which conditions, and how it trends with each knob.

## 2026-11-29 23:19:52, Chris, from the dashboard

You asked:

> For the fallback energy check, 'no net gain over a run at any condition': should a net gain far smaller than the cycle-to-cycle error count as a fail? At the stiff settings, shallow Gamma 3.5 layers end runs with net gains of 2e-10 to 4e-8 of the energy flow, against single cycles of plus or minus 1e-8 to 3e-7.

Answer:

I don't understand where that rule came from.  Don't apply it literally.  If it passes bulk physics then we're good.

## 2026-11-29 23:21:16, Chris, from the dashboard

You asked:

> Is 'the 3D case' the Gamma 5, f* 0.44 survival case (2400 spheres, width 20), as I assumed, or do you also want the 3D bulk conditions with 60,000 spheres?

Answer:

first the survival case, then the 60k

## 2026-12-01 16:23:54, Chris, from the dashboard

You asked:

> The bulk check compares one run with the spread of the baseline's blocks. At Gamma 3.5, f* 0.5, depth 5, six fresh seeds of sequel's engine all pass; grapenuts at stiffness 1e10 fails 0 of 6 at 20 kicks and 1 of 6 at 80 and at 320 kicks (one of them by 0.03 over the limit), and its pooled means are within about 0.6 block standard deviations of the engine's. Should a setting fail if any one seed fails, or pass if its fail rate is no higher than the engine's?

Answer:

Don't get legalistic.   Just report what happens.  Don't fail things because of noise.

## 2026-12-01 20:16:18, Chris, from a discussion

The three items of Nov 29 still stand. Keep going on them as before. These are added.

Asked:

1. Start a new line investigating the calm state at Gamma 3.5, f* 0.3, depth 10: what the hell is it? The first thing to do is generate it and make some movies so that we can see what is happening.
2. Run two or three more seeds of sequel's engine at 60,000 spheres, Gamma 6, f* 0.84, to measure the engine's own seed-to-seed spread. Then say whether grapenuts' 0.5 percent plate-contact excess there is outside that spread or not.

Details:

- The new line:
  - Open it as a child of this line. It is its own line: this line does not make the movies.
  - Depth 10 only. Leave depth 15 out.
  - Generate the calm state with both codes, grapenuts and sequel's engine. If we can generate it at depth 10 with both, that's sufficient.
  - Movies of the calm state and of the other state at the same condition, so the difference can be seen. Draw them from recorded sphere positions.
- A grapenuts run that settles in the calm state does not count as failing the bulk check. Report each run at that condition by the state it reached. This settles your calm-state question (D0145).
- The engine's first-cycle stops (60,000 spheres at Gamma 3, f* 0.44, and the fresh starts at Gamma 3.5, f* 0.3, depth 10) stay in this line. Don't hand them to L0019. If there's not a baseline there's not a baseline: report the condition as having none.
- For the 60,000-sphere Gamma 6 result, don't call the plate-contact excess a fail or a pass until the engine seeds are in. Until then report the number as it is.

## 2026-12-04 16:04:39, Chris, from the dashboard

You asked:

> At 60,000 spheres, Gamma 6, f* 0.84, one of the three grapenuts seeds fails the referee's block rule (judged against one long run of sequel's engine), but two of four fresh starts of the engine itself fail that rule too. The line judged that condition instead by whether grapenuts' mean lies within 3.61 of the engine's seed-to-seed standard deviations over five fresh engine starts, where it is within 2.4 in every quantity; that rule was chosen after the first numbers were seen. Do you accept that rule there?

Answer:

Yeah, I accept it

## 2026-12-04 16:05:19, Chris, from the dashboard

You asked:

> Grapenuts at stiffness 1e10 with 20 kicks per contact time now passes every check with three seeds at every condition, and it is the cheapest setting that does (lines/L0020/pinned/tuning-tables.md). Can this line close with that setting as its answer?

Answer:

yes, close it
