# L0025 Collision sticker — progress

## Where the line stands (after its first run, Dec 3 16:55Z to about 18:00Z; summary `sessions/2026-12-03-L0025-2.json`)

- Instruction: `lines/L0025/instruction.md`, one entry (Chris, Dec 3 09:15), dealt with in this run.
  There is no earlier summary of this line; the service numbered this run 2.
- **How the definition was read** (also in the summary): a touch is no longer judged by its speed.
  Every collision is booked against its contact (pair, ball and plate, ball and wall); a contact
  that collides in a long enough burst is a lasting contact; what the ball then does is the
  rolling-contact code of L0023 unchanged (stuck, rolling, frozen). No ball is moved, no overlap
  beyond round-off is accepted, no time step. Deviations are listed in the pinned page.
- Code: branch `method/sticker`, worktree `sequel-data/worktrees/sticker`, made from `method/roll`
  at 2138719 (L0023's head on Dec 3 about 17:00Z; L0023 keeps working on its own branch, do not
  touch `worktrees/roll`). Switches, all off by default so the parent's behaviour is unchanged:
  `P_THOT` (burst gap; > 0 turns the collision-rate memory on), `P_NHOT` (collisions in a burst that
  make a contact lasting; 0 = the rest-speed rule), `P_HPROP` (probe: propped free ball freezes).
- Chosen setting (decision D0235): 8 collisions, burst gap 1e-7 drive period.

## What was found

- **Collision rate does separate** (E0234, `evidence/E0234-results.json`): engine with no method,
  burst gap 1e-7 period: no contact reaches burst number 8 in any complete cycle of f* 0.3 seed 1
  (18 cycles) or f* 0.4 seed 1 (50 cycles); in the stretch where each stops, single bursts pass
  256 to 1,024 collisions. At gaps of 1e-4 and 1e-3 period (the ones registered) it does not
  separate: ordinary bouncing makes long bursts. The memory changes no event (same stop, same
  event count with it off).
- **First sticker** (E0235, `evidence/E0235-results.json`): new lasting contacts by burst number
  in the four places a new touch is judged. Against the rest-speed rule on the same code (stops
  inside cycle 1 on all three layers) it gets much further; against no method: f* 0.4 goes 509
  cycles (no method: 50), f* 0.3 seed 2 12 cycles (no method: 4, then stalls), f* 0.3 seed 1
  stalls in cycle 19 exactly where no method stops. It acts in very few cycles (6 of 509 at
  f* 0.4).
- **What stops every layer: the bottom row.** At each stop 22 contacts are in bursts at once,
  17 to 19 of them between two free balls, in one chain along the bottom row from wall to wall,
  with one more ball wedging in at a wall (picture: `evidence/E0235-wall-to-wall-row.svg`). The
  sticker has no rule for a chattering contact between two free balls (special case 1).
- **Box width** (E0238, `evidence/E0238-results.json`): at width 20.5 the sticker runs 678, 49
  and 435 cycles (width 20: 18, 12, 509); no method 0 (stalls in cycle 1), 137 and 274 (width
  20: 18, 4, 50); the rest-speed rule still stops inside cycle 1. The one stop looked at (seed 2)
  is again a chain along the bottom row, 16 balls long, ending at a frozen ball instead of a
  wall. So the wall-to-wall fit makes it worse but the row chain is the thing. Width 21 not run.
- **Probe, propped free ball freezes** (E0241, `evidence/E0241-results.json`): timeboxed, one
  version, switch `--prop`. f* 0.3 seed 1: still in cycle 19 at a 150 s cap, 74,882 balls frozen
  this way (a freeze-and-release loop). f* 0.3 seed 2: 13 cycles (first sticker 12), then a real
  overlap, balls 0 and 7 2.4e-10 into each other (the search reports balls 73 and 90). f* 0.4:
  cycle 51 at a 150 s cap with 1,764,536 freezes; cap too short to judge. Not traced. Switch off.
- Deviations to keep in front of Chris: approach speeds removed at rate-made contacts are not
  small (0.19 to 0.47 at the chosen setting, 1.1 at width 20.5, 5.1 with 4 collisions); the
  inherited rule "free ball that cannot rest on a stuck or frozen ball loses its approach and
  stays free" ran 1.36 million times in one cycle of one layer; work put in through given paths
  reached 4.8 percent of plate work in one run (seed 2, 16 collisions); held contacts are still
  judged by the rest speed; two set constants.

## How to run

From `~/Projects/experiments/sequel-data/worktrees/sticker` (branch `method/sticker`):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0025/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    # first sticker; add --prop for the probe, --width 20.5 for the wider box
    $PY tools/roll_layer.py --fstar 0.3 --seed 2 --vrest 0.01 --nhot 8 --tauhot-periods 1e-7 --max-cpu-s 600 --cycles 100000 --out X.json
    # measure bursts only, no method:   --vrest 0 --tauhot-periods 1e-7
    # rest-speed rule on the same code: --vrest 0.01            (no --nhot)
    $PY tools/sticker_hot_contacts.py --fstar 0.3 --seed 2 --out hot.json     # contacts in a burst where it slows or stops
    $PY tools/sticker_row_picture.py hot1.json hot2.json OUT.svg
    $PY tools/sticker_evidence.py measure|pilot RUNDIR OUT.json

A first start compiles for about 90 CPU seconds. On Dec 3 this machine gave each run about a
quarter of a core (other lines running): a 600 CPU-second cap took over 30 minutes of wall time.
`t_stop` in a layer file is the last phase boundary reached; the exact stop time is in the
overlap report. Unit tests of the parent pass as on `method/roll` (16 pass, the same 2 fail).
Empty only `tmp/L0025/` at the end, never all of `tmp/`.

## Next (default if Chris does not answer the question in the summary)

1. Give a chattering contact between two free balls a rule. Default: trace the probe's overlap
   (which ball was frozen where, and what moved into it), fix it inside the rules, and run the
   three layers at both widths with the probe on.
2. Convert the two inherited speed tests (held contacts judged again, stuck ball stopping dead)
   to the collision-rate reading, or show they never decide anything at the chosen setting.
3. Count, per layer, approach speed removed at each rate-made contact (a histogram, not only
   the largest), and the energy the method puts in through given paths, cycle by cycle.
4. Only when a 2D layer runs a few hundred cycles at every seed: the 2D grid, then 3D.

## Open question with Chris (asked Dec 3; do not ask again)

What a chattering contact between two free balls should do: (a) each ball solved alone, a free
ball propped by two chattering contacts becomes frozen; or (b) the two balls are joined and move
as one body along their line of centres. Default applied until answered: (a).

Decided without asking: both box widths, 20 and 20.5, are test layers from now on.

## Jobs in flight

- None left running at the end of the run (see the summary's run conditions for runs stopped by
  hand). A wake timer is set for Dec 3 21:52Z (16:52 EST) to carry on with the default.
