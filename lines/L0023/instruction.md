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
