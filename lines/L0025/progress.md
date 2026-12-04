# L0025 Collision sticker — progress

## Where the line stands (after the run of Dec 4 03:40Z to about 04:55Z; summary `sessions/2026-12-03-L0025-4.json`)

- Instruction: `lines/L0025/instruction.md`. Three entries, all dealt with: Dec 3 09:15 (first
  run), Dec 3 13:22 (make the last collision of two chattering free balls e = 0; look at N-body
  chatter), Dec 3 13:23 (the deep overlaps are a bad bug, fix first).
- Run numbering on Dec 3: run 2 was the first real run; run 3 began on the two later entries,
  registered E0243 and E0244, made the repair and part of the runs, and was cut off by a usage
  limit with nothing written up; run 4 (this one) finished both from its files and added E0257.
- Code: branch `method/sticker`, worktree `sequel-data/worktrees/sticker`, head 436c8a5. Layer
  runs of E0244 and E0257 used 9118ad7; later commits add only a counter and tools. Do not touch
  `worktrees/roll` (L0023).
- Switches, all off by default: `P_THOT` (burst gap), `P_NHOT` (collisions that make a contact
  lasting; chosen 8 at gap 1e-7 period, D0235), `P_HPROP` (`--prop`, propped-ball freeze),
  `P_EZERO` (`--ezero 1` e = 0 on free pairs, `2` also free ball and side wall, `3` group solve).

## What was found this run

- **The deep overlaps were not in the layer** (E0243, `evidence/E0243-results.json`). Four old
  stops traced event by event: at the layer's present time nothing overlaps beyond round-off. A
  search against a stuck ball had run 5.5e-5 to 2.3e-3 time units ahead, across the moment the
  ball stops dead (velocity jump), and reported an overlap on a path the ball does not take; the
  scan stored with the stop was made at that later time with every ball carried forward past
  its own collisions. Repair: the parent's commit 7a89d88 (no search against a stuck ball runs
  past its stop); stop reports now carry the scan at the present time (`layer_at_stop` in every
  run record). After it every overlap stop is 0.63 to 1.14 times the round-off limit deep.
- **The rest-speed setting on this branch is the parent's method**: after the repair it stops at
  0.921 and 0.993 of the first cycle and loops at t = 5.9685, the parent's own figures.
- **e = 0 does not help** (E0244, `evidence/E0244-results.json`). Cycles, sticker alone / e = 0
  pairs / also wall / group solve: width 20: 18/18/18/18, 11/11/11/11, 509/50/50/50; width 20.5:
  678/82/82/54, 49/13/13/13, 435/50/50/50. Reason: every ball in the row has two chattering
  neighbours; an e = 0 collision hands half the approach to the other contact; the cascade halves
  down to round-off at one instant and restarts. Chris's guess is right that the floor collision
  is predicted and never reached (plate touch a median 6.1e-3 ahead, next neighbour collision a
  median 3.2e-8 ahead).
- **N-body chatter**: at every stall the burst contacts form one group of 20 balls touching both
  walls and the plate. The group solve gets past the free-ball cascade and then (a) stops on a
  round-off overlap between balls left touching, or (b) loops between an e = 0 wall collision and
  the inherited rule for a free ball against a frozen ball it cannot rest on (energy out at the
  wall, back in through the frozen ball's given path; `runs/E0244/stall_e3_energy_w20_f03_s2.json`).
- **Propped-ball freeze on the repaired code** (E0257, `evidence/E0257-results.json`): no overlap
  beyond round-off (the 2.4e-10 of E0241 was the same scan artefact, not retraced). Alone it still
  loops (up to 2.66 million freezes). With the group solve: 18, 11, 50 at width 20 and 324, 46,
  910 at width 20.5; ahead of the sticker alone only in the last. All capped runs were stalled.
  The stalled combined runs are doing the inherited free-against-frozen rule, then a group solve,
  over and over.
- Cap note: every run that ends at its CPU cap in E0243, E0244 and E0257 was stalled at one time
  (compare `cpu_s` at the last phase with the total); no cap cut short a run that was advancing.

## How to run

From `~/Projects/experiments/sequel-data/worktrees/sticker` (branch `method/sticker`):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0025/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 2 --vrest 0.01 --nhot 8 --tauhot-periods 1e-7 \
        [--width 20.5] [--prop] [--ezero 1|2|3] --max-cpu-s 240 --cycles 100000 --out X.json
    # measure bursts only, no method:   --vrest 0 --tauhot-periods 1e-7
    # rest-speed rule on the same code: --vrest 0.01            (no --nhot)
    $PY tools/sticker_hot_contacts.py ... --out hot.json    # contacts in a burst at a stall, plate-touch times
    $PY tools/sticker_stall_events.py ... --ezero 1 --tail 60000 --out stall.json   # the events of a stall
    $PY tools/sticker_overlap_trace.py ... --t-near T --out trace.json   # present time against search time at a stop
    $PY tools/sticker_event_dump.py ... --out A.npz ; --compare A.npz B.npz   # first differing event of two code versions
    $PY tools/sticker_e0243_evidence.py RUNDIR OUT.json
    $PY tools/sticker_e0244_evidence.py RUNDIR RUNDIR_OF_COMPARISON OUT.json

To compare code versions, copy `granular/` and `tools/` of each commit into `tmp/L0025/<name>/`
with its own NUMBA_CACHE_DIR. A first start compiles for about 90 CPU seconds. Run layers in
steps of 500 events as `roll_layer.py` does: one long call ends at the event loop's own guard
(20000 events at one instant), which the layer runs pass. This machine (40 cores, Linux; no
`ps`, `uptime`, `pmset`) ran 4 at a time at full speed on Dec 4. Unit tests of the parent pass as
on `method/roll` (16 pass, the same 2 fail; not rerun this time). Empty only `tmp/L0025/`.

## Next (default if Chris does not answer the question in the summary)

1. Give a connected group of chattering balls a lasting state: when the group touches the plate
   while the plate pushes up, freeze the whole group (all move with the plate until the plate's
   downward acceleration reaches g or a collision from outside the group hits it). Pilot on the
   six layers; show it acted; watch the approach speeds removed and the energy books.
2. Replace or remove the inherited rule for a free ball against a stuck or frozen ball it cannot
   rest on (special case 4): it is what the stalled runs are doing now.
3. Still open from the checker's review of the first run: measure the empty band of the two
   constants at a driving condition they were not chosen on; cycles against collision count and
   gap as a small table; examine the other two width-20.5 stops.
4. Convert the two inherited speed tests; histogram of approach speeds removed.
5. Only when a 2D layer runs a few hundred cycles at every seed: the 2D grid, then 3D.

## Open question with Chris (asked Dec 4 in run 4's summary; do not ask again)

Whether a connected group of chattering balls that touches the plate should be frozen as a
whole. Default applied until answered: yes, try it (item 1 above).

Decided without asking: both box widths, 20 and 20.5, are test layers.

## Jobs in flight

- None. No wake timer set.
