# Collision sticker: the current algorithm, and every special case met so far

As it stands on 2026-12-06, in code on branch `method/sticker` (made from the
rolling-contact code of line L0023). Two dimensions only so far: balls move in the
x–z plane (z up). Units: ball diameter D, gravity g, ball mass; one drive period is T.
Source of the numbers: `evidence/E0234-results.json`, `evidence/E0235-results.json`,
`evidence/E0238-results.json`, `evidence/E0243-results.json`,
`evidence/E0244-results.json`, `evidence/E0257-results.json`,
`evidence/E0277-results.json`, `evidence/E0278-results.json`, `evidence/E0280-pilot.json`,
`evidence/E0279-results.json`, `evidence/E0279-machines-and-shares.json`,
`evidence/E0280-results.json`, `evidence/E0281-results.json`, `evidence/E0283-results.json`.

## What problem it solves

The base engine is the event-driven hard-sphere code of Bizon et al. (1998): balls fly
under gravity between instantaneous collisions, and the plate moves as A sin(ωt). A
ball that is pressed against the plate, a wall or another ball collides with it again
and again at shrinking intervals, and the run stalls. The collision sticker reads that
high collision rate itself as the sign that the contact is a lasting one, and gives the
ball a lasting state. It does not ask how slow the touch is.

## What happens, in order

1. **Every collision is booked against its contact.** A contact is one pair of balls,
   one ball and the plate, or one ball and one side wall. Per ball the engine keeps,
   for up to six contacts, the time of the contact's last collision and the
   collision's number in its *burst*: a burst is a run of collisions of one contact,
   each within the burst gap of the one before. A collision whose contact last
   collided longer ago than the burst gap is number 1.
2. **A contact is lasting when a collision is number 8 or more of its burst.** Until
   then every collision is an ordinary one, by the paper's collision law, whatever its
   speed.
3. **What a lasting contact does to the ball** is taken unchanged from the
   rolling-contact method. The approach speed and the slip at that contact are removed
   at that instant and booked as a loss, and:
   - a free ball on the plate, while the plate pushes up on it, becomes **stuck**: it
     follows the plate, sliding against plate friction until it rolls;
   - a free ball on a ball that is stuck, rolling or frozen **rolls** on it: it keeps
     its distance and moves on an arc around the lower ball, which is not moved by it;
   - a ball that already has a lasting contact and gets a second one that props it up
     (straight down lies between the two contact directions) becomes **frozen**: it
     moves rigidly with the plate.
4. **Lasting states end** as in the rolling-contact method: a stuck or frozen ball is
   released when the plate's downward acceleration reaches g; a rolling ball when the
   push on it reaches zero; any of them when an ordinary collision hits it.
5. **Nothing else is changed.** No ball is moved to make or keep a contact, no overlap
   is accepted beyond floating-point round-off (a deeper one stops the run with a
   report), and there is no time step: the stuck, rolling and frozen paths are closed
   forms or stored series, searched for their next touch like a flight.

## Parameters

| Name | Value | What it controls |
|---|---|---|
| collisions in a burst that make a contact lasting | 8 | how long a contact must chatter before it is held; tried beside it: 4 and 16 |
| burst gap | 1e-7 of a drive period (7.5e-7 time units at f* 0.3) | how close in time two collisions of one contact must be to count as one burst |
| rest speed | 0.01 √(gD) | inherited, and no longer decides new contacts: a contact already held is judged by it when something hits the ball, and a stuck ball rolling slower than it along the plate stops dead |
| contacts remembered per ball | 6 | the oldest is forgotten when a seventh collides |

Why 8 and 1e-7: measured in the engine with no contact method. At a burst gap of 1e-7
period no contact reached number 8 in any complete cycle of two test layers (18 and 50
cycles, 615,000 and 1,019,000 collisions; 14 and 6 of them were number 4 to 7), while
in the stretch where each layer stops single bursts run to at least 1,024 and 256 collisions (and past 8 million in the third layer, which stalls). At burst
gaps of 1e-4 period and longer, ordinary bouncing in the dense layer already makes long
bursts, so those gaps cannot tell the two apart.

## Trial rules, each on its own switch and off by default

None of these is part of the method: none gets the test layers further overall.

| Rule | What it does | Whole cycles, three layers at box width 20, then 20.5 |
|---|---|---|
| none (the algorithm above) | | 18, 11, 509; 678, 49, 435 |
| e = 0 on free pairs | a collision between two free balls that is number 8 or more of its burst is resolved with normal restitution zero | 18, 11, 50; 82, 13, 50 |
| e = 0 also at a side wall | the same for a free ball's burst collision with a side wall | 18, 11, 50; 82, 13, 50 |
| group solve | after such a collision, all touching burst contacts among the free balls joined to it are resolved at that instant by repeated e = 0 collisions, down to round-off | 18, 11, 50; 54, 13, 50 |
| propped-ball freeze | a free ball propped between two contacts in a burst becomes frozen | 18, 11, 50; 85, 15, 50 |
| propped-ball freeze with group solve | both | 18, 11, 50; 324, 46, 910 |
| group freeze, burst test (setting 1) | see below | 18, 11, 50; 167, more than 431, more than 431 |
| group freeze, any group (setting 2) | see below | 18, 42, 59; more than 341, 457, 479 |
| group freeze, plate collision within the burst gap (setting 3) | see below | 18, 11, 80; 59, 408, 862 |
| setting 3 with the group solve | both | 18, 11, 50; 82, more than 622, 152 |
| group freeze, on the plate now (setting 4) | see below | 18, 11, 66; 59, 175, 217 (on the cluster, no cap) |

"More than" marks a run that was still advancing when its CPU cap of 240 seconds (or
the batch's time limit) ended it. The runs of the first row had a cap of 300 seconds
and a quicker start, so a count above about 400 in the group-freeze rows is not
comparable with the first row.

The same layers without a CPU cap, all on one cluster node (E0279, E0280), a run ending
on the overlap check, a stall, or 5,000 cycles:

| Rule | Whole cycles, width 20, then 20.5 | What ended the runs |
|---|---|---|
| none (the sticker alone) | 18, 11, 325; 297, 49, 1,228 | two stalls (18 and 11), four overlap reports |
| group freeze, setting 1 | 18, 11, 65; not run on this node | overlap check |
| group freeze, setting 3 | 18, 11, 153; 59, 244, 1,044 | overlap check |
| group freeze, setting 4 | 18, 11, 66; 59, 175, 217 | overlap check; the 217 stalled |

One layer gains (49 to 244 or 175 cycles) and three lose. In two layers the run is
identical to the sticker alone until the first cycle in which a group is frozen, and
stops in that cycle (after 65 cycles where the sticker alone reaches 325; after 59
where it reaches 297).

The engine with no contact method: 18, 4, 50 at width 20; 0, 137, 274
at width 20.5. The rest-speed rule of the rolling-contact method on the same code
completes no cycle in any of the six.

### The group freeze

What it is for: a jam is many balls chattering against each other at once, and no rule
that treats them one or two at a time ends it. The group freeze gives the whole
chattering group a lasting state in one step.

1. **When it is tried.** At a collision that involves a free ball, is number 8 or more
   of its burst, and would otherwise stay an ordinary collision: two free balls; a free
   ball and a side wall; a free ball against a stuck, rolling or frozen ball where the
   rules of step 3 above hold nothing (special case 4).
2. **Which balls.** Start from the free ball that collided. Follow each of its contacts
   that is in a burst now (number 8 or more, last collision within the burst gap) to
   the ball at the other end; if that ball is free it joins the group, and its burst
   contacts are followed in turn. The group is whatever this reaches: no row, no shape,
   no size limit below 128 balls. Balls already stuck, rolling or frozen are not taken.
3. **Does the group touch the plate.** Four meanings were tried, each a setting:
   - setting 1: a ball of the group has its plate contact in a burst (number 8 or
     more), or a burst contact with a ball that is already stuck or frozen;
   - setting 2: no test at all;
   - setting 3: setting 1, or a ball of the group collided with the plate, any number,
     within the last burst gap;
   - setting 4: setting 3, or a ball of the group is on the plate at this moment within
     the round-off limit.
4. **Freeze.** If the group touches the plate and the plate is pushing up (its downward
   acceleration is below g), every ball of the group becomes frozen where it is: its
   velocity is set to the plate's, its spin to zero, and the kinetic energy it had in
   the plate's frame is booked as a loss. The collision that triggered it is not done.
   Nothing is moved.
5. **Release.** As for any frozen ball: all at the moment the plate's downward
   acceleration reaches g; one ball at a time when an ordinary collision (not in a
   burst) hits it. A group therefore comes apart as a disturbance passes through it.

It adds no constant: it uses the 8 collisions and the burst gap, and setting 4 the
round-off limit.

What it does (E0277, E0278, pilot of E0280; six layers, capped runs):

- It acts. Groups of up to 31 balls are frozen; with setting 1 up to 209 group freezes
  a run (none in one layer, where no chattering group touched the plate), sizes spread
  from one ball to more than 16.
- At box width 20 the two f* 0.3 layers no longer stall in cycles 19 and 12; they stop
  there on the round-off overlap check instead (1.01 to 1.52 times the limit), with
  every setting. The stall has become an overlap stop, not a longer run.
- Most chattering groups are found not touching the plate: 3,027 to 39,932 a run with
  setting 1 against at most 209 frozen; 4,406 and 4,545 with setting 4. See special case 13.
- Setting 2 is not physics: it froze 1,032 to 18,884 groups a run that touched neither
  the plate nor a stuck or frozen ball, and two of its runs ended with balls 4.7 and 9.4
  times the round-off limit into each other.
- Speed relative to the plate removed from a ball when it is frozen (the plate's own
  speed is about 2.4), and energy removed at group freezes as a share of plate work,
  over every run made, local and cluster: setting 1 up to 1.64 and 9e-6 to 6e-4 (8e-3
  in one run that stopped after 2 cycles); setting 2 up to 2.07 and 1e-4 to 6e-3;
  setting 3 up to 1.72 and 8e-5 to 1.1e-3 (with the group solve 1.46 and 2e-4 to
  1.5e-3); setting 4 up to 1.49 and 8e-5 to 7e-4.
- "Touches the plate" is wider than it sounds: a group in burst contact with a ball
  already stuck or frozen counts, and nothing checks that that ball is itself on the
  plate. The lowest ball of a frozen group was up to 1.66 diameters above the plate
  with setting 1, 1.60 with setting 3 and 1.74 with setting 4.
- Energy books of completed cycles close to 1.1e-9 once a cycle is joined with its
  neighbour (work on a ball in a lasting state is booked when the ball is next brought
  up to date, which can fall in the next cycle).
- Where the same layer and setting were run on two different machines, the runs differ
  by round-off from the first cycle and stop at very different cycles (special case 17).
  A cycle count of one layer cannot rank two rules.

## Where it departs from the rules of the line, said plainly

- **Two set constants** (8 collisions, 1e-7 period). They sit in a measured empty band,
  but they are constants.
- **Speed is still used in two inherited places** (the rest speed row above). The line's
  idea is that speed should not decide; these two are not yet converted.
- **Energy is removed when a contact is made lasting**: the approach and slip at that
  instant, booked as a loss. A contact in a burst is not always slow: the largest
  approach speed removed was 0.19 to 0.47 √(gD) in the runs at the chosen setting,
  up to 1.23 √(gD) with the trial rules, and 5.1 √(gD) in one run at 4 collisions.
  A group freeze removes a ball's whole velocity relative to the plate, up to 1.72 √(gD).
- **A rolling ball does not press on the ball under it, and a stuck or frozen ball is
  not moved by a ball that hits it slowly** (inherited known error of the
  rolling-contact method). The work this puts in is booked on its own: 2,787 against
  359,789 of plate work over 509 cycles in one layer, and 10,734 against 223,510
  (4.8 percent) over 185 cycles in another run with 16 collisions.
- **No overlaps**: none accepted. Every run ends on the round-off overlap check or on
  its CPU cap while stalled. At each overlap stop the deepest overlap anywhere in the
  layer, at the layer's present time, is 0.63 to 1.52 times the round-off limit
  (about 1e-14 D) in every run of the method and of the trial rules except group
  freeze setting 2 (4.7 and 9.4 times, which rules that setting out). **No time
  steps**: none.

## Special cases met so far

Each with what the code does now. Cases 1, 2, 4 and 13 are what stops the test layers.

1. **A contact between two free balls reaches burst number 8.** Neither ball is in a
   lasting state, so there is nothing for either to stick to. The collision stays an
   ordinary one and the burst goes on. This is the commonest lasting contact by far.
   Making that collision e = 0 does leave the two balls with no approach, but it does
   not end the chatter: see case 9.
2. **Wall-to-wall row.** In the 2D test layers (100 balls of diameter 0.99 to 1.01 in
   a box 20 diameters wide) the bottom row reaches from wall to wall and one more ball
   wedges in at a wall. At every such stall recorded, the contacts in a burst form one
   connected group: 20 balls, touching both side walls and the plate, 22 contacts, 17
   to 19 of them case 1. The engine with no contact method stops at the same moment in
   two of the three layers. In a box 20.5 diameters wide the layers run longer; the one
   stop looked at is a row of 16 touching balls with a frozen ball at its end in place
   of a wall. Every stall examined in full is at width 20. Picture:
   `lines/L0025/pinned/wall-to-wall-row.svg`.
3. **A free ball chattering against a side wall.** A wall alone cannot hold a free
   ball in this method (it needs a support under it), so the collision stays ordinary.
   The wedging ball of case 2 is in this case and case 4 together: two contacts that
   would prop it between them, neither of which can hold it alone.
4. **A free ball chattering against a stuck or frozen ball that it cannot rest on**
   (it is beside or below it, so there would be no push). Inherited rule: the free
   ball's approach and slip at that contact are removed and booked as a loss, the
   other ball is not moved, and the free ball stays free. The burst goes on, so this
   repeats without ending anything: 1.36 million times in one cycle of one layer. With
   the trial rules on, this rule is what the stalled runs are doing (78,303 to 195,439
   times in the stalled cycle). Paired with an e = 0 wall collision of the same ball it
   loops at one instant, the wall collision taking energy out and this rule putting it
   back in through the frozen ball's given path. Against a rolling ball the collision
   stays ordinary and the rolling ball leaves its state.
5. **The plate contact reaches burst number 8 while the plate is not pushing** (its
   downward acceleration exceeds g). Ordinary collision; counted.
6. **Collisions resolved at the same instant down a pile** (a hit ball against its
   supports) are not booked in the bursts.
7. **A free ball that two chattering contacts prop between them.** Nothing by default.
   The trial rule that freezes it freezes and releases the same balls up to 2.66
   million times in one cycle. It leaves no overlap beyond round-off.
8. **A ball with more than six chattering contacts** forgets the oldest. Not seen to
   matter yet; a ball in a 2D pile can have up to eight (six balls, plate, wall).
9. **A ball with two chattering neighbours (N-body chatter).** With e = 0 on pairs, each
   collision ends that pair's approach and hands about half of it to the ball's other
   contact; the two contacts then collide in turn at one instant, the approach halving
   each time from 1e-2 down to 1e-12 √(gD), and the cascade starts again from further
   along the row. Time does not advance (1.2e-13 over 60,000 events). The group solve
   does this sum inside one event (125 to 3,911 collisions per solve, groups of up to
   21 balls) and so gets past it, but the balls are left touching with no lasting
   state, so they collide again as soon as gravity or the plate presses on them.
10. **Balls left touching with no approach** (after an e = 0 collision or group solve)
   fly side by side and can drift a round-off into each other; three group-solve runs
   end on the overlap check this way, 1.02 to 1.14 times the limit deep.
11. **The floor collision of a ball in the jammed row is mostly not even booked.** At
   the stall examined, 3 of the 19 free balls in the jam have the plate as their booked
   next event; 12 have a neighbouring ball, 2 a side wall, 2 a cell crossing. Worked out
   afterwards, each would touch the plate 3.7e-6 to 7.1 time units ahead (median
   6.1e-3) if nothing else hit it, but 6 of the 19 are moving up, away from the plate,
   and each ball's next neighbour collision is a median 3.2e-8 ahead. The plate is
   never reached either way.
12. **A search for the next touch against a stuck ball that will stop dead** ends at
   the moment it stops, where its velocity jumps to the plate's; the ball is predicted
   again from there. A search that runs across that moment follows a path the ball
   does not take and reports an overlap that is not in the layer.
13. **A chattering group that is not on the plate by the test used.** The commonest
   outcome of the group freeze: the group is found and left alone. Traced once
   (f* 0.3, seed 2, width 20, cycle 12): a chain of five free balls ending at a side
   wall, pair contacts 310 to 859 collisions into their bursts. With setting 1 its
   bottom ball is on the plate within round-off (gap -1e-16) while the plate pushes up,
   but that ball's plate contact is only 3 collisions into its burst, so the burst test
   says the group does not touch. With setting 4 the same chain is caught 1.1e-5
   diameters above the plate, falling towards it at 0.25; it would land in 4e-5 time
   units if nothing hit it (its booked next event was not recorded). 400 collisions
   pass in 5e-9 time units, and the run stops on a round-off overlap. Nothing is done for such a group now; it has no lasting state.
14. **A chattering group with nothing under it** (setting 2 only). Frozen with the plate
   wherever it is, though it touches neither the plate nor a stuck or frozen ball. Not
   physics; the setting is rejected. (Under the other settings a frozen group can also
   sit well above the plate, up to 1.7 diameters; it is then in burst contact with a
   stuck or frozen ball, and whether that ball is itself on the plate is not checked.)
15. **A frozen group that is hit.** Only the ball that is hit is released; its frozen
   neighbours are released one by one as it collides with them. If the chatter resumes
   within the burst gap the next collision is still in the burst and the group is
   frozen again at once.
16. **A free ball under a rolling ball, chattering.** Inherited rule: the rolling ball
   leaves its state and the collision is an ordinary one. In one run (setting 3, f*
   0.4, width 20) this repeats 105,997 times in one cycle, the upper ball being stuck,
   rolling and released again each time, and the run stalls there. A second run on
   another machine (setting 1, f* 0.3, seed 1, width 20.5) stalls in the rules of
   special case 4 after 134 cycles, 3.2 million times, where the group freeze declined.
17. **The same layer on another machine.** One cluster node (compute-13-1) gives runs
   that differ in their event counts from the first cycle on, with identical settings
   and code, before any rule has acted (f* 0.3 seed 2, width 20.5: 70,367 events in
   the first cycle there, 77,530 on the other cluster node and on the local machine).
   The other node (compute-6-1) and the local machine agree for the first 11 to 18
   cycles and can differ later. Whole cycles for the same layer and setting, cluster
   node against local machine: 2 against more than 431; 134 against 167; 854 against
   more than 431; 65 against 50; 153 against 80. For the sticker alone, f* 0.4: 325
   (compute-6-1) against 509 (local) at width 20; 1,228 (compute-6-1), 1,363
   (compute-13-1) and 435 (local) at width 20.5.
18. **A pair resting within round-off, opening very slowly while pressed together.**
   A free ball lies on a ball stuck to the plate at a gap inside the round-off limit,
   opening at a rate near 1e-8 while gravity and the plate press the two together, so
   it touches again within about 1e-8 time units. The search for the stuck ball's
   next touch steps forward from such a pair only as far as cannot reach the
   round-off limit, then books the touch when it finds the pair closing. (With a
   fixed step of about 1e-7 here the search passed the touch, found the pair 2.4
   times the limit deep at a time later than the layer's present time, and reported
   an overlap that no scan of the layer showed; seen twice on cluster node
   compute-6-1, sticker alone, f* 0.4, after 325 cycles at width 20 and 1,228 at
   width 20.5, and gone with the present rule.) With the present rule the width 20
   layer stalls in the next cycle, which is not yet traced, and the width 20.5 layer
   ends after 886 cycles on an overlap the scan confirms.
