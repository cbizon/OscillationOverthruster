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
