# Collision sticker: the current algorithm, and every special case met so far

As it stands on 2026-12-03, in code on branch `method/sticker` (made from the
rolling-contact code of line L0023). Two dimensions only so far: balls move in the
x–z plane (z up). Units: ball diameter D, gravity g, ball mass; one drive period is T.
Source of the numbers: `evidence/E0234-results.json`, `evidence/E0235-results.json`,
`evidence/E0238-results.json`.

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

## Where it departs from the rules of the line, said plainly

- **Two set constants** (8 collisions, 1e-7 period). They sit in a measured empty band,
  but they are constants.
- **Speed is still used in two inherited places** (the rest speed row above). The line's
  idea is that speed should not decide; these two are not yet converted.
- **Energy is removed when a contact is made lasting**: the approach and slip at that
  instant, booked as a loss. A contact in a burst is not always slow: the largest
  approach speed removed so far was 0.19 to 0.47 √(gD) in the runs at the chosen
  setting and 5.1 √(gD) in one run at 4 collisions, in cycles where the bottom row
  is jammed (special case 2).
- **A rolling ball does not press on the ball under it, and a stuck or frozen ball is
  not moved by a ball that hits it slowly** (inherited known error of the
  rolling-contact method). The work this puts in is booked on its own: 2,787 against
  359,789 of plate work over 509 cycles in one layer, and 10,734 against 223,510
  (4.8 percent) over 185 cycles in another run with 16 collisions.
- **No overlaps**: none accepted; every stop so far is the round-off overlap check or
  the CPU cap. **No time steps**: none.

## Special cases met so far

Each with what the code does now. Cases 1 to 3 are what stops the test layers.

1. **A contact between two free balls reaches burst number 8.** Neither ball is in a
   lasting state, so there is nothing for either to stick to. The collision stays an
   ordinary one and the burst goes on. This is the commonest lasting contact by far,
   and every stop so far is made of them.
2. **Wall-to-wall row.** In the 2D test layers (100 balls of diameter 0.99 to 1.01 in
   a box 20 diameters wide) the bottom row reaches from wall to wall and one more ball
   wedges in at a wall. All 20-odd contacts along the row are in bursts of hundreds of
   collisions at once, almost all of them case 1. The engine with no contact method
   stops at the same moment in two of the three layers. In a box 20.5 diameters wide
   the layers run longer but stop the same way: a row of 16 touching balls, wedged
   apart, with a frozen ball at its end in place of a wall. Picture:
   `lines/L0025/pinned/wall-to-wall-row.svg`.
3. **A free ball chattering against a side wall.** A wall alone cannot hold a free
   ball in this method (it needs a support under it), so the collision stays ordinary.
   The wedging ball of case 2 is in this case and case 4 together: two contacts that
   would prop it between them, neither of which can hold it alone.
4. **A free ball chattering against a stuck or frozen ball that it cannot rest on**
   (it is beside or below it, so there would be no push). Inherited rule: the free
   ball's approach and slip at that contact are removed and booked as a loss, the
   other ball is not moved, and the free ball stays free. The burst goes on, so this
   repeats: in one layer it ran 1.36 million times, by far the sticker's most frequent
   action, without ending anything. Against a rolling ball the collision stays
   ordinary and the rolling ball leaves its state.
5. **The plate contact reaches burst number 8 while the plate is not pushing** (its
   downward acceleration exceeds g). Ordinary collision; counted.
6. **Collisions resolved at the same instant down a pile** (a hit ball against its
   supports) are not booked in the bursts.
7. **Freezing a free ball that two chattering contacts prop between them** (tried as a
   probe, switched off): it froze and released the same balls up to 1.76 million times
   in one cycle and once left two balls 2.4e-10 into each other. Not a rule of the
   method.
8. **A ball with more than six chattering contacts** forgets the oldest. Not seen to
   matter yet; a ball in a 2D pile can have up to eight (six balls, plate, wall).
