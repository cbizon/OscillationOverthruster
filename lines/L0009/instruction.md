# Instructions for L0009

Newest last. Chris writes this file.

## 2026-11-24 23:13, Chris, from the dashboard

You asked:

> Should a sphere be able to ride on a sphere that is itself rolling, which means moving a whole rolling stack together with a small solver for its contact forces? Or should the first build let only the plate and still spheres carry a rider?

Answer:

yes a sphere is going to have to ride on a rolling sphere I think.

## 2026-11-24 23:13, Chris, from the dashboard

You asked:

> Should the wake speed equal the rest speed (one threshold), or be higher as in the paper, with hits in between bouncing off the resting sphere as if it were immovable?

Answer:

These are all parameters to tune. To start, let's make it higher, but it's something to tweak later.

## 2026-11-24 23:13, Chris, from the dashboard

You asked:

> Is a rest speed of 0.01 (the paper's deposition value) right, with bulk checks at 0.003 and 0.03 to show results don't depend on it?

Answer:

That's fine, but again, these are parameters to bake into the code.

## 2026-11-24 23:14, Chris, from the dashboard

You asked:

> Should the paper's store-and-return of the energy removed at freezing be dropped?

Answer:

Yes, I think drop it

## 2026-11-24 23:14, Chris, from the dashboard

You asked:

> Should the balance test let friction help hold a sphere still (0.5 times each contact's push), or count only frictionless contacts?

Answer:

Yes, friction is real

## 2026-11-24 23:16, Chris, from the dashboard

Implement this idea.  Make sure you stick to the plan - under no circumstances should you move to a time stepped code in sheep's clothing.

## 2026-11-29 17:44:43, Chris, from the dashboard

You asked:

> The moving-stack store now holds up to 16 spheres instead of 8 (decision D0112), because a ninth sphere joining a stack stopped the f* 0.4 layer. Is a fixed limit acceptable, or should stacks be allowed to grow as large as the layer?

Answer:

They should clearly be allowed to grow as needed.  I can't see any value to a limit- it's not physical, we're talking about 16 balls, we're not trying to run in a microprocessor.

## 2026-11-29 17:47:48, Chris, from the dashboard

Seed 2 reaches 6.34 cheaply (17 CPU seconds per unit time) and then hits a same-instant loop at 6.3463: a two-sphere stack built at the plate is cut by the plate at its own first instant, broken, and built again. 

This seems like a fatal flaw in the algorithm.  Is it?  If so, what do we need to change to make it work?

## 2026-11-29 20:03, Chris, from a discussion

I don't understand the join loop that now stops all three layers. Two things touch, the new contact "pulls" and is dropped, and then they touch again at the same instant. Something nonphysical is going on. Before building any fix (no complementarity solve, no collision fallback yet), give me the exact sequence of events at each of the three loops: seed 1 at 5.9228, f* 0.4 at 5.3708, seed 2 at 6.5885. Use the states saved just before each loop (E0142).

For each loop, in order:

1. The touch: which spheres, which stacks they belong to, the gap and the approach speed.
2. Every contact of the joined stack: which spheres, its slip speed, whether it was labelled rolling or sliding, and why (which rule and threshold put it there).
3. The push at every contact under the labels the code chose. Then the push at the new contact under other labellings: all rolling, and each sliding contact switched to rolling one at a time. Say which labellings make the new contact push.
4. After the new contact is dropped and the parts restart: the gap, relative normal velocity and relative normal acceleration of the touching pair at the restart instant, and then followed forward in time (1e-12, 1e-10, 1e-9, 1e-8, 1e-6 later, from the parts' own computed motion). Does the pair really open? If it closes again, when, and what changed at that moment (which contact changed label)?
5. Why the search reports the next touch at the same instant and not at the later time when the pair actually closes.

Then answer plainly:

- Is this the same failure as the one traced on Nov 28 (a contact with a tiny slip labelled sliding makes the new contact pull; it sticks a moment later and the pair closes; the re-touch is booked at the original instant)? Yes or no for each of the three loops, with the numbers that show it.
- If yes: why did the slip floor and the other fixes since Nov 28 not prevent it here?
- If no: what is the sequence instead?
- In each loop, what is the physically right outcome of the touch: do the two stay in contact and press, or separate?

Write the three sequences as a pinned file for this line, in plain words with the numbers, so I can read it cold. Propose a fix only after the sequences are written, and say for each proposed fix which step of the sequence it changes.
