# Instructions for L0025

Newest last. Chris writes this file.

## 2026-12-03 09:15:32, Chris, from the dashboard

This is a new line, collision sticker, branching from L0023. Read L0023's progress notes and latest summary for where it starts from.

What it is for: Our failures in previous lines always take the shape of balls getting stuck in infinite collisions.
Instead of using slow velocity as a sticking condition, let's investigate using high collision rate as telling us that these particles are actually in a long time contact.
Start from the L0023 code but reorient it around the above idea. Also
* No overlaps
* No time steps
Remain as close to possible to the real physics and raise any deviations from any of these rules

It closes when: Showing that the code is able to successfully run in a flat 60,000 particle 3d layer. Or if we decide that the run is unteneble

Always keep current and show: Always show a brief version of the current algorithm (Always show a list of all special cases encountered)

For this first run: write the line's progress notes, say in the summary how you read the definition above and what you will do first, and begin.
