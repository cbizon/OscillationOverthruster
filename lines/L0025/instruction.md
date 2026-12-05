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

## 2026-12-03 13:22:35, Chris, from the dashboard

You asked:

> What should a chattering contact between two free balls do? At every stop the bottom row is a chain of free balls chattering against each other from wall to wall, and the method only has rules for a ball chattering against the plate or against a ball that is already stuck, rolling or frozen. Two readings of 'these particles are actually in a long time contact': (a) each ball is still solved alone, and a free ball becomes frozen once two chattering contacts prop it, so a row is held one ball at a time; or (b) two free balls in a chattering contact are joined and move as one body along their line of centres until something pulls them apart, so a row moves as one piece.

Answer:

Try treating it this way - when we would catch two free balls chattering, then make the last collision e=0.  i.e they end up with no normal velocity and shouldn't hit again.  What this situation needs to get to is stop the horizontal ringing so that they can stick to the floor first.  I'm assuming that they have a floor collision in the books but we just never advance that far?  

The other possiblity to investigate is recognizing an N-body chatter.  maybe difficult, but worth looking at.

## 2026-12-03 13:23:28, Chris, from the dashboard

Each overlap stop records a scan of the whole layer at that moment. In five of the six rest-speed comparison runs (both box widths) that scan finds two balls overlapping by between 1.2e-6 and 1.7e-4 diameters. That is up to ten billion times the round-off limit of about 1e-14. The sticker with 4 collisions on f* 0.3 seed 2 stopped after 40 cycles with two balls 2.4e-4 into each other and a ball 1.3e-7 into the plate.

this is a bad bug and has to be fixed before anything else.

## 2026-12-05 16:41:15, Chris, from the dashboard

You asked:

> Since taking the normal velocity out of chattering contacts does not stop them, should a connected group of chattering balls that touches the plate while the plate is pushing up be frozen as a whole, all its balls moving with the plate until the plate lets go or something from outside hits the group?

Answer:

I think that this makes sense.  I don't think it should be per row, but dynamically chosen based on the collection of balls involved in a chatter.  I don't have a clear rule, that's for you to determine.
