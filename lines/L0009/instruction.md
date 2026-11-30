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

## 2026-11-29 23:09, Chris, from a discussion

I read the join-loop sequences. Do not build fix 1 (measuring the dropped pair's next touch from its restart gap), and hold fix 2 for now. Fix 1 adds one more place where an overlap is allowed to get deeper, and I think the overlap itself is the problem.

My understanding now: at seed 1 and f* 0.4 the pull is probably right, and the pair should separate. The loop comes from two things together: every touch is booked slightly inside contact, so the pair restarts overlapped, and the search then decides "closing" from the sign of a velocity that is zero to round-off. At seed 2 the pull comes from a contact with a 4e-9 slip being treated as fully sliding.

I am worried about the overlap. Once two spheres overlap, nothing in the code removes it; it only goes away if the pair separates on its own. And since Nov 27 several checks measure a crossing from a start gap that is already negative, so an overlap can get deeper at each restart. The only backstop is the 2e-8 check, which stops the run.

Answer these, in order:

1. Is the pull at seed 1 and f* 0.4 right? Test it independently of the push calculation. From each saved state (E0142), treat the touching pair (93-94 at seed 1, 14-20 at f* 0.4) as an ordinary collision with no join, and follow both stacks forward for 1e-5. Does the pair separate and stay apart, or come back and press within that time? Give the gap, normal velocity and normal acceleration of the pair at 1e-8, 1e-7, 1e-6 and 1e-5. Also follow the state the code actually produces (contact dropped, parts restarted) out to 1e-5, since the last run stopped at 1e-6.

2. Where exactly is a touch booked? The pinned file says where the squared-gap measure reaches -0.5e-13, but the restarted pairs sit near -1e-13. Which is it, and why the difference?

3. How deep do overlaps get? For each of the three layers, over the whole run up to its loop: the deepest overlap of any pair of spheres, and of any sphere with the plate or a wall, with when it happened and which pair. How many times did a check measure a crossing from an already-negative start gap, and what was the deepest such start gap? Does the overlap of any one pair get deeper over successive restarts? Show the numbers.

4. Why are touches booked inside contact at all? List each rule that accepts or creates an overlap (the 1e-13 contact band, the round-off rule, reporting the touch at half the tolerance, the start-gap offsets at the wall, inside a stack and at the plate), and for each say what failure it was added to fix and whether that failure is still fixed today.

5. What happens if touches are booked at zero gap or just before it, never inside, and a pair already at contact is judged by its normal velocity, and by its normal acceleration when the velocity is at round-off? Build this as a trial on the method branch and run it from the three saved states only, not the full layers. For each: where the first call differs from the current code, how often the new path ran, whether the loop is gone, and what the deepest overlap is afterwards. Say plainly what breaks, in particular whether the Nov 28 failure (the join landing while a contact is still labelled sliding for less than 1e-9) comes back, and where.

6. Given 1 to 5: what do you now propose, and which step of each pinned sequence does it change? Do not build it; I want to read the answers first.

Update the pinned sequences file with anything this changes, including the checker's point that at seed 1 and f* 0.4 the pair stays overlapped for about 1e-6 while it opens.

## 2026-11-30 08:53, Chris, from a discussion

Overlap is a failure. If every touch is booked at zero gap or just before it, no pair should ever overlap, and nothing in the code should accept one. Build this on the method branch:

1. Book every touch at zero gap or just before it, never inside contact, in every search: pairs involving a stack sphere, rider pairs, the plate and the walls. A pair already at contact is judged by its normal velocity, and by its normal acceleration when the velocity is at round-off. Remove the 1e-13 contact band and reporting the touch at half the tolerance.

2. Remove every rule that measures a crossing from an already-negative start gap: the offsets at the walls, between spheres inside a stack, and at the plate.

3. Replace the 2e-8 stop with an overlap check at round-off. Derive the threshold from the precision of positions in the box, and say how. Any overlap beyond it stops the run with a report: which pair or which sphere and boundary, how deep, when, and what the code did just before (the last handler call and what it did to that pair).

4. Do not build fix 2 (the handed-back rider starting to roll). If seed 2 still loops, report it and say where.

The three saved states already hold overlaps from the old booking, so do not continue from them. Load each one only to show that the new check stops it at once and reports the overlapped pair.

Before using the cluster, run each of the three layers (seed 1, seed 2, f* 0.4) locally from time zero to t = 1 with the new code, with a CPU cap. Fix crashes and plain bugs found there before submitting. Report any overlap stop or loop found there as below, and do not add a tolerance to get past it.

Then run the three layers from time zero with the new code on Hatteras, with a CPU cap of 24 hours each and checkpoints so they can be continued. For each, say:
- how far it gets, and what stopped it;
- how often each new path ran;
- every stop on the overlap check, traced to the step of the code that made the overlap;
- any same-instant loop, with its sequence.

If a stall that one of the removed rules was added for comes back, report it with its sequence; do not add a tolerance to get past it. The f* 0.4 overlap that grew over four span ends of one stack came from stack span ends, not from a search. If it recurs, trace it first.

For every pulling contact dropped at a join in these runs, say whether a contact labelled sliding stops within 1e-9 of the join (the Nov 28 failure).

Method tests must pass. Where a test relied on a removed tolerance, say which test and why, and do not loosen the check to make it pass.
