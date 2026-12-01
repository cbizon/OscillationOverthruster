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

## 2026-11-30 18:10, Chris, from a discussion

Build items 1 and 2 on the method branch. Item 3 is a trace only.

1. **Side-by-side riders.** Two plate riders that touch slower than the rest speed are built into one moving stack: both plate contacts plus the contact between them, started with the same restitution-0 touch over the whole stack used at joins. The side contact's friction is what matters here: it moves weight between the two riders and brakes their rolling. Three or more riders in a row follow the same rule. Before building, confirm from the seed 2 trace what turns spheres 54 and 60 back towards each other after each fallback collision.

2. **When a contact opens, everywhere.** A contact opens only if its gap would grow with a positive velocity beyond round-off. When its push reaches zero, work out the gap's acceleration with that contact removed. If it is positive, the contact opens and the stack splits. If it is zero or negative, the contact stays with zero push and the stack goes on. The same rule applies at every stack start (build, join, split, rebuild). It replaces dropping any contact that would pull.

3. **Contacts at a stack's start.** At every stack start, every pair already at zero gap is a candidate contact: sphere and plate, sphere and side wall, two spheres in the stack. Each is kept or dropped by the rule in 2. At seed 1, the 92-94 stack is built without sphere 92's wall contact although 92 is pressed against the wall. Before changing the wall handler, trace why the wall touch there broke the stack instead of joining it, and report it.

4. **Trace the f* 0.4 lift; do not fix it.** At the 8-14 rebuild (t = 5.3320607), split sphere 20's velocity change into its parts: the normal impulse at each contact, the tangential impulses that keep rolling contacts rolling, and the plate. Say which part gave it the 1.09e-5 upward velocity. I can imagine it being physical, so change nothing in the touch.

5. **Housekeeping.** Correct the pinned algorithm file: there is no limit on stack size (D0114), so remove "at most 8 spheres".

For each change, show that it acted: where the first call differs from the current code, and how often the new path ran. Test from the E0182 saved states just before each stop (seed 1, seed 2, f* 0.4). Report how far each gets and what stops it, with the same overlap and loop reporting as before. Do not run the layers from time zero on Hatteras until I have seen those results. Method tests must pass. Where a test relied on old behaviour, say which test and why, and don't loosen it.

## 2026-11-30 23:20, Chris, from a discussion

**Diagnosis of the seed 1 wall cycle.** This is a bug in event handling, not a question about the rules.

- At t = 5.9043018448131 the 92-94 stack is built. Its motion is stopped 1.6e-13 later because sphere 92 reaches the right wall, and the wall handler is called. The search found the right event.
- 92 is moving into the wall at 0.01085, above the rest speed of 0.01. So the handler breaks the stack and leaves 92's wall collision for the ordinary engine to do.
- The slow 92-94 touch is due at the same instant, and the engine handles it first. That rebuilds the stack with 92 still moving into the wall, and the cycle repeats. 92's collision with the wall never happens.
- An event that has been found must be carried out by the handler that found it. It must not be handed on to something that another event at the same instant can get ahead of.
- Offering the wall as a contact when a stack starts got past this particular case only because 92 was already at the wall when the stack was built. It does not fix the bug.

Finding and fixing bugs like this is your job, not mine. When an event the search found is not carried out, or a handler loops or stops, trace it to the line of code and fix it as a bug in the same run. Report what you found and fixed. Bring me only questions about the physics or the rules: what should happen, not why the code didn't do it.

**Asked:**

1. **Check every handler for the same hand-off.** That means stack hits sphere, stack hits plate, stack hits wall, and any other place where the code breaks a stack, frees spheres, or returns them to the ordinary engine. For each one, report:
   - whether a collision or touch it has found can be left undone;
   - what can get ahead of it at the same instant;
   - whether that has happened in any run so far.
2. **Fix each case you find, as a bug.** The handler carries out the collision itself, at the instant it was found, with the right restitution. Only after that does anything else get handled. Show that each fix acted: where the first call differs from the current code, and how often the new path ran.
3. **Test the fix on seed 1 in two ways.** First, rerun seed 1 from its saved state at t = 5.90 with the stack-start wall contact turned off. Show that the wall cycle is gone because of the fix, not because of the stack-start contact. Then rerun with both in place, and report how far seed 1, seed 2 and f* 0.4 get from their saved states and what stops them, with the same overlap and loop reporting as before.

Do not run the layers from time zero on Hatteras until I have seen these results. Method tests must pass.

## 2026-12-01 15:47, Chris, from a discussion

The stack method is stopped. Integrating a network of contacts is a soft-sphere code under another name, and most of its rules exist to deal with slip left over when a slow touch is made to stick. Do not fix or extend it. The code stays on its branch as it is.

A different method replaces it, in a new line. This run closes out the stack work, opens that line, and prepares its branch. It builds none of the new method.

**Asked:**

1. **Close out the stack work.** Update this line's state to say, in a few plain statements, how far the stack method got and that I stopped it and why. For each of the checker's open challenges, say in one line that it is withdrawn because the method is stopped; do not work on them. My answer to the opening-rule question is that it no longer matters. I will pause this line after this run.

2. **Open a new line, a child of this one, for the method below.** Name it "Option four, rolling contacts". Write its purpose from the section below. Copy the section "The rolling-contact method" below, word for word, into the new line's instruction file as its first entry, saying it is my text from this entry. Write the method as that line's pinned algorithm. The line starts as proposed; I will make it active.

3. **Prepare its branch.** Make `method/roll` from `main`. Bring over from the stack branch only the part for a ball stuck to the plate: capture, the closed-form ride with plate friction, release, the collision search against a stuck ball, zero-gap booking and the round-off overlap check. Bring no stack code. List what you copied and what you left. Its own tests must pass, and the frozen tests must pass with the rest speed at zero.

### The rolling-contact method

2D only for now.

**The idea.** A slow touch ends the approach and the slip at once. What is left is rolling, which is slow: a ball goes over the ball under it on about the time scale of the plate. So a ball in lasting contact is in one of three states.

- **Stuck to the plate.** As built: it follows the plate, and slides against plate friction until it rolls.
- **Rolling on one ball.** It keeps its distance from the ball under it and moves on an arc around it. Its spin follows from rolling.
- **Frozen.** It moves rigidly with the plate.

**Rules.**

1. Every touch is judged by its approach speed, whatever state the two balls are in. The rest speed stays 0.01.
2. A fast touch is an ordinary collision between the two balls, by the engine's own law. If a ball in it has supports, its new velocity is then resolved against each support at the same instant, by this same speed rule, before anything else is handled.
3. A slow touch removes the approach and the slip at that contact, and the contact holds. The energy removed is booked. A free ball that slowly touches the plate is stuck. A free ball that slowly touches a stuck, rolling or frozen ball rolls on it.
4. A rolling ball does not move the ball under it. The lower ball's path is taken as given, the way a ball stuck to the plate does not move the plate. Then the rolling ball has one unknown, its angle, and one equation: a pendulum upside down, driven by the lower ball's acceleration. For a lower ball that only follows the plate it is θ'' = (5 / 7D) · (g + plate acceleration) · sin θ. Write the general form, with the lower ball's own acceleration and spin, in the pinned file.
5. That equation is integrated once, when the contact forms, to round-off tolerance, and stored as a path for the collision search. It is integrated again only when the lower ball's path changes. Nothing is solved jointly, however many balls are piled up: each is solved alone, from the bottom up.
6. Rolling ends when the push between the two balls reaches zero (the ball is free), at a fast touch (rule 2), or when the ball freezes (rule 7). The friction limit is not applied to a rolling contact; count how often rolling would have needed more than 0.5 × the push.
7. A ball freezes when it holds two slow contacts that prop it up: straight down lies between the two contact directions, and it is not moving away from either. The plate and a side wall count as contacts.
8. A frozen ball is released with the plate, when the plate's downward acceleration reaches g. If one of its supports leaves, it is looked at again: with one support left it rolls on it, with none it is free.
9. If a ball's second support is itself still rolling, nothing special is done. That support running into the frozen ball is a touch like any other. That support rolling away is a support leaving.

**Not allowed.** No joint solve over several balls. No sliding state between balls. No tolerance beyond round-off; the overlap check stays as it is. Where the rules above do not say what happens, write the case down in the pinned file with the choice you made, and tell me; do not add a rule quietly. A handler that loops or leaves a found event undone is a bug for you to trace and fix in the same run.

**Asked:**

1. **Small cases first.** One ball rolling on a ball stuck to the plate: compare its angle against time, and its lift-off, with a separate integration of the equation, and report how well the energy books close. Then three balls: a ball landing slowly on a rolling ball; a rolling ball reaching a second support and freezing; a frozen ball losing a support.
2. **Then the three 2D test layers** (seed 1 and seed 2 at f* 0.3, seed 1 at f* 0.4) from time zero, on this computer, with a CPU cap. For each: how far it gets and what stops it; the CPU cost per cycle against the unmodified engine; the share of balls free, stuck, rolling and frozen through a cycle.
3. **Does freezing climb from the plate?** Count how often a ball lands slowly on a ball that is still rolling, how often a frozen ball's support is still rolling, and how often a frozen ball loses a support.
4. **Where does the known error show?** A rolling ball does not press on the ball under it. Say where that shows up in what you measured.

No Hatteras runs until I have seen the small cases. For each rule, show that it acted: how often its path ran, and the first place a layer differs from the unmodified engine.
