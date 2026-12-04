# Instructions for L0028

Newest last. Chris writes this file.

## 2026-12-03 19:53:59, Chris, from the dashboard

This is a new line, inelastic collapse, branching from L0027. Read L0027's progress notes and latest summary for where it starts from.

What it is for: L0027 has failures where a single ball collapses on the plate.  i don't buy it.  Find the problematic ball and create a single ball simulation that isolates the problem.  Then show me the sequence of events.  And confirm for me that we're using the model of e that goes to 1 at low velocities.

It closes when: Understanding what is happening and coming up with a solution

For this first run: write the line's progress notes, say in the summary how you read the definition above and what you will do first, and begin.

## 2026-12-03 22:28:57, Chris, from the dashboard

You asked:

> The paper's restitution law makes a ball pressed on the plate come to rest in a finite time through infinitely many bounces, in exact arithmetic, not only in the code (lines/L0028/pinned/what-happens.md). Do you accept that end state, lasting contact with the plate until lift-off, as what the model itself predicts, so that a fix should put the ball into it (capture), rather than look for a way to keep it bouncing?

Answer:

Three things, in this order.

1. Two-ball exact calculation. The bottom ball plus one ball resting on it, on the plate, in the plate-frame reference: first stacked vertically with normal collisions only, then in the real oblique geometry of the stalled pairs. Do it under two restitution laws: the paper's (1 - e = 0.3 u^0.75) and a linear one (1 - e = 0.3 u for u < 1, 0.7 above). For each, tell me: is it a collapse (the flight times sum to a finite time before lift-off) or a stall (a finite number of events before lift-off)? If a stall, how many events, and what is the lowest impact speed reached, compared with the speed below which round-off makes collisions elastic.

2. Run the harder test cases with the linear law (1 - e = 0.3 u), contact method off, no nudge. Cases: the three 2D test layers of L0023 (f* 0.3 seeds 1 and 2, f* 0.4 seed 1), 2D Gamma 5 f* 0.3 depth 10 seed 1 (where the nudge overlaps at cycle 163), and Gamma 5 f* 0.44. Use main's plate-search choices, not the zero-gap booking, so a freeze from the booking does not hide the answer. For each: does it finish, stall or stop; events and CPU per cycle; the lowest impact speeds reached; and how the bulk (layer height and energy per cycle) compares with the same case under the paper's law for the cycles both complete. Show first that the law acted: the first collision where the two laws differ.

3. Is the collapse why the nudge works? Put the squeezed ball alone, and the stalled two-ball pairs, in the nudge engine. My expectation to test: the nudge sets a floor on bounce duration (about sqrt(2 delta / G)) and the impact speed settles where the energy added per hit (G delta) balances the loss (0.3 u^2.75), near 5e-6. Report the speed it settles at, the events per time unit, and whether that matches.

Also fix what the checker found: restate that a lone ball does stall once it is slow enough (the ball 68 start at 9.7e-7), add that run to the evidence, and commit the plate-search patch to the branch.

A collapse and a stall are different things to me: I can wait out a stall if it is worth it, I cannot wait out a collapse. Use the words that way.
