# Instructions for L0023

Newest last. Chris writes this file.

## 2026-12-01 15:47, Chris, copied from the instruction of the parent line L0009

This entry is Chris's text, word for word: the section "The rolling-contact method" of
Chris's entry of 2026-12-01 15:47 in `lines/L0009/instruction.md`. Chris asked there for
it to be copied here as this line's first entry; the agent copied it on 2026-12-01 and
changed nothing in it.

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

## 2026-12-01 19:54, Chris, from a discussion

I have seen the small cases. They are what I asked for.

**The unsettled cases.** All nine choices in the pinned file stand as written (cases 1 to 9 in `lines/L0023/pinned/current-algorithm.md`). That answers your three questions:

- A slow landing on a ball that is itself rolling: yes. Keep the landing ball's spin about the contact point in the frame moving with the lower ball's centre, and measure slip against the lower ball's surface.
- A frozen ball whose one remaining support is still rolling: yes. Treat it as a touch on that support, judged by its approach speed.
- The five cases from Dec 1: the proposals are right. Use them.

They are now rules, not open cases. Say so in the pinned file. A new case the rules do not settle is still written down there and told to me.

**Hatteras.** The ban is lifted. Use Hatteras where a run is too long for this computer. The three test layers still run here first, as asked.

**Time.** A run now has two hours, not one. Use it. Do not stop early while an Asked item is unstarted.

**Asked:**

1. **Items 2, 3 and 4 of my Dec 1 entry still stand, as worded there.** Put the rolling and frozen states into the event engine and run the three 2D test layers. If the layers cannot run within one run, say in the summary and the progress file how far the engine form got.
2. **How large is the known error?** Run the hand-built case of a ball landing on a rolling ball twice: once as now, once with the top ball's load added to the path of the ball under it. Report how far the middle ball's angle and lift-off move.
3. **A fast touch on a supported ball.** Add one small case for it (rule 2), with its own pass and fail test written before it runs.
4. **How does rolling end?** In the layers, count the rolling episodes that end by rolling over and those that end by the plate's release, separately.
5. **How often do two stuck balls freeze each other?** In the layers, count how often two stuck balls touching slowly side by side both become frozen (case 3), and how long a run of frozen balls along the plate gets.

In the layers, report the work by a given lower-ball path on its own, cycle by cycle, with its sign and its size against plate work. The "0.91 of energy" in the Dec 1 summary is an amount, not a share, and most of it is the plate lifting the pile: correct that wording in the line's notes.

Register each experiment before running it. Run pytest with its temporary folder under `sequel-data/tmp/`.

## 2026-12-03 09:46:24, Chris, from the dashboard

You asked:

> The layers now stop where a search refuses a pair that the overlap check itself accepts. The search for a ball's next touch takes the two balls' relative speed times the time in its round-off limit; the overlap check takes each ball's own speed times the time (5e-15 refused where the check's limit is 8e-15). May the searches use the overlap check's limit, or does 'the overlap check stays as it is' mean their smaller limit stays too?

Answer:

Yes, if we are going to have an overlap for rounding, it should be the same everywhere.  In fact it should only be set in one place in the code.

## 2026-12-03 11:21:10, Chris, from the dashboard

You asked:

> When a rolling ball gives way to a free ball, what happens to the balls under it? As coded, every ball under it that it then approaches, at any speed, is hit by the engine's law, down to the plate; a touch at 2e-8 knocks a stuck ball off the plate and the pile re-forms and is freed again at shrinking intervals. Judging those balls by the rest speed instead, so that they stay, repeats the same touch without end.

Answer:

I think what you are saying is that there is a rolling ball above a free ball and that repeated collisions go on a long time and we can't stick the free ball to the bottom of the rolling ball because that's unphysical.  My question is - the free ball must be being pushed up from somewhere so why isn't it sticking to that thing and eventually becoming a support for the top ball?  Look deeper into this case and return for me pictures showing the sequence of collisions and why the bottom ball doesn't stick.

## 2026-12-03 11:25:11, Chris, from the dashboard

You asked:

> When a rolling ball presses on a free ball that cannot move away (in the layers: a free ball against a side wall, and a free ball under two rolling balls), which one gives way? The rules keep the rolling ball on its given path, so the exchange never ends.

Answer:

I want a picture on this one too. Draw two pictures from your own recorded data (to scale, positions from the trace, nothing placed by hand), and pin them:
1. The f* 0.3 seed 1 stall at t = 5.99 (as it was before the rolling ball gave way): free ball 98, rolling ball 89, the ball 89 rolls on, and the right side wall. Label each ball's state and number each contact in the order the touches repeat.
2. The f* 0.4 pile knocked free: rolling ball 11, free ball 6, every ball 11 rests on down to the plate, and the pile of 20, 14, 25 and 22. Show it formed and knocked free, and mark which contacts get the engine's collision law when 11 touches 6.

## 2026-12-03 11:27:16, Chris, from the dashboard

You asked:

> A stuck ball that has stopped sliding still rolls along the plate at its leftover speed, often near 1e-7. A ball frozen against it loses it as a support and reaches it again about every 3e-7 time units, without end. What should a frozen ball do when a support drifts away this slowly?

Answer:

Option: a stuck ball whose rolling speed along the plate is below the rest speed stops dead on the plate. This extends the slow-touch rule (slip below the rest speed is removed) to rolling: remove the leftover rolling speed and book its energy as a loss. Record it as a rule in the pinned algorithm and say where it departs from the ideal physics (it acts like rolling resistance at very low speed). Show that it acted: how often it ran, and the first event where each layer differs from the code before. Then report whether the freeze ratchet in the f* 0.3 seed 1 layer is gone, and what stops that layer next.
