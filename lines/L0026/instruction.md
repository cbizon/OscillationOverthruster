# Instructions for L0026

Newest last. Chris writes this file.

## 2026-12-03 13:46:58, Chris, from the dashboard

This is a new line, Does period boundaries help, branching from L0023. Read L0023's progress notes and latest summary for where it starts from.

What it is for: The sticking problems are wall-bound.  What happens if we don't have walls?  Implement periodic horizontal boundary conditions.  Run at the test locations and see if it reduces stalls etc.

It closes when: Ends whether the runs stall or not.

For this first run: write the line's progress notes, say in the summary how you read the definition above and what you will do first, and begin.

## 2026-12-03 19:40:59, Chris, from the dashboard

You asked:

> Periodic sides don't get any test layer past its first cycle, and most stops are away from the walls; the runs this line asked for are done. May I close the line, leaving the periodic engine on its branch for other lines to use?

Answer:

No.  Overlap stop is a bug. Fix it.   Everything else is a stall, there's only one real stop and it's in the non-periodic side.
