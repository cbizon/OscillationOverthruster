# L0025 Collision sticker — progress

## Where the line stands (after the run of Dec 5 21:46Z to about 23:05Z; summary `sessions/2026-12-05-L0025.json`)

- Instruction: `lines/L0025/instruction.md`. Four entries, all dealt with. The last (Dec 5
  16:41, Chris): freezing a connected chattering group that touches the plate "makes sense",
  not per row but chosen dynamically from the balls in a chatter, rule left to the agent.
- Code: branch `method/sticker`, worktree `sequel-data/worktrees/sticker`, head ed2e1fd (or
  later, tools only). Engine with all four group-freeze settings: 4a4116f. Do not touch
  `worktrees/roll` (L0023).
- Switches, all off by default: `P_THOT` (burst gap), `P_NHOT` (collisions that make a contact
  lasting; 8 at gap 1e-7 period, D0235), `P_HPROP` (`--prop`), `P_EZERO` (`--ezero 1|2|3`),
  `P_GFREEZE` (`--gfreeze 1|2|3|4`, the group freeze, D0286).

## What was found this run

- **Group freeze built** (E0277). At a burst collision (number 8 or more) of a free ball that
  would stay ordinary, the group is every free ball reached from it through contacts in a
  burst now. If the group touches the plate and the plate pushes up, all its balls become
  frozen. "Touches the plate": setting 1 a plate contact in a burst or a burst contact with a
  stuck or frozen ball; 2 no test; 3 also a plate collision of any number within the burst
  gap; 4 also a ball on the plate now within the round-off limit. Released like any frozen
  ball (plate lets go; an ordinary collision frees the ball it hits).
- **It acts but does not help.** Local, 240 s cap (cycles at width 20; 20.5): setting 1: 18,
  11, 50; 167, 431+, 431+. Setting 2: 18, 42, 59; 341+, 457, 479. Setting 3: 18, 11, 80
  (stall); 59, 408, 862. Setting 3 with group solve: 18, 11, 50; 82, 622+, 152. The f* 0.3
  layers at width 20 no longer stall; they stop in the same cycles on the round-off overlap
  check (1.01 to 1.52 times the limit).
- **Why**: groups found not touching the plate, 3,027 to 39,932 a run with setting 1 (4,406
  and 4,545 with setting 4) against at most 209 frozen. Traces
  (`runs/E0277/trace_stop_g1_w20_f0.3_s2.txt`, `runs/E0280/trace_stop_g4_w20_f0.3_s2.txt`):
  a chain of free balls 96, 99, 94, 87, 90 and the far wall; ball 87 on the plate with only
  3 plate collisions in its burst (setting 1), or 1.07e-5 above it falling at 0.25
  (setting 4). 400 collisions in 4.8e-9 time units, then a round-off overlap.
- **Setting 2 rejected**: 1,032 to 18,884 groups a run frozen that touched neither the plate
  nor a stuck or frozen ball; overlaps 4.67 and 9.42 times the limit. (The recorded height
  of a frozen group's lowest ball does not separate these from groups resting on frozen
  balls, which reach 1.7 diameters under the other settings; record it separately next time.)
- **New stalls seen**: free ball under a rolling ball (105,997 times in a cycle; setting 3,
  f* 0.4, width 20, local); inherited rules of special case 4 (3.2 million; setting 1, f*
  0.3 seed 1, width 20.5, on node compute-13-1, after 134 cycles).
- **Machines differ.** Hatteras node compute-13-1 gives runs that differ from this machine
  and from compute-6-1 in event counts from cycle 0 (g1, width 20.5: 2, 134, 854 cycles
  against 431+, 167, 431+ here). compute-6-1 and this machine agree for 11 to 18 cycles and
  can differ later (65 against 50; 153 against 80). Same node twice is exactly reproducible.
  So: D0287, compare rules over at least ten seeds on one node type.
- **Energy**: single-cycle audit residuals up to 0.41 come in opposite pairs in neighbouring
  cycles (a rolling ball's work booked when it is next brought up to date); joined, at most
  1.1e-9. The evidence builder reports both.
- **Uncapped runs on Hatteras** (E0279, E0280; node compute-6-1; cycles at width 20; 20.5).
  Sticker alone: 18 (stall), 11 (stall), 325; 297, 49, 1,228. Setting 1: 18, 11, 65.
  Setting 3: 18, 11, 153; 59, 244, 1,044. Setting 4: 18, 11, 66; 59, 175, 217 (stalled, 9.3
  million groups found not touching the plate). One layer gains, three lose. In two layers
  (f* 0.4 width 20 with setting 1; f* 0.3 seed 1 width 20.5 with settings 3 and 4) the run is
  identical to the sticker alone until the first cycle with a group freeze and stops in that
  cycle (65 against 325; 59 against 297): the freeze brings the stop on there. Not yet traced.
  Setting 1 at width 20.5 ran only on compute-13-1: 134 (stall), 2, 854.
- **To look at**: two stops of the sticker alone on Hatteras (1,228 cycles at width 20.5 and
  325 at width 20, f* 0.4) are overlap reports whose scan of the layer at its present time
  shows nothing deeper than 0.18 and 0.01 of the round-off limit. Read their records before
  calling them overlap stops.
- Checker's points from the last review: special case 11 reworded (3 of 19 have the plate
  booked); "every stall examined is at width 20" said; state says four of six, level in
  one, behind in one; each new rule got its own registration (E0277, E0278, E0280). The
  repair of the overlap search turned the 12-cycle overlap stop on f* 0.3 seed 2 (E0235)
  into a stall in cycle 12 (11 whole cycles). Still open: the two set constants at a
  driving condition they were not chosen on.

## How to run

From `~/Projects/experiments/sequel-data/worktrees/sticker` (branch `method/sticker`):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0025/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 2 --vrest 0.01 --nhot 8 --tauhot-periods 1e-7 \
        [--width 20.5] [--prop] [--ezero 1|2|3] [--gfreeze 1|2|3|4] \
        [--stall-cpu-s 600 --keep-phases 2] --max-cpu-s 240 --cycles 100000 --out X.json
    $PY tools/sticker_group_trace.py FSTAR SEED WIDTH GFREEZE T_NEAR BALLS [LINES]   # events near a stop
    python tools/sticker_group_freeze_evidence.py EID OUT.json RUNDIR [FOLDER_WITH_g0_RUNS]
    bash tools/sticker_batch.sh OUTDIR PYTHON "gfreeze width fstar seed" ...   # runs side by side, no cap

- **This pod has 2 cores** (cgroup cpu.max 200000 100000), whatever nproc says (B0022). Run
  at most two things at a time locally; a first start compiles for about 90 CPU seconds. A
  background shell command is killed at its time limit with everything it started.
- Hatteras: one job with several runs is far quicker to submit than one job per run
  (a submission takes 1 to 4 minutes):
  `program submit --host hatteras --experiment E.. --tree engine=method/sticker --cpus N
  --mem ..G --time 8:00:00 -- bash -c 'export NUMBA_CACHE_DIR=$(mktemp -d); cd ../engine &&
  uv sync -q && bash tools/sticker_batch.sh "$ROBOROBO_OUT" "$PWD/.venv/bin/python" "1 20 0.3 1" ...'`
  The job record (`sequel-data/jobs/hatteras-<id>.json`) names the node; note it.
- Copying a numba cache folder to another path does not avoid the compile.
- Empty only `tmp/L0025/`.

## Next

1. Nothing to collect: E0277, E0278, E0279 and E0280 all have outcomes. The timer set for
   about 23:45Z Dec 5 starts a run with no job waiting: begin with items 1a and 2.
1a. Trace the two layers where the run stops in the cycle of its first group freeze
   (`tools/sticker_group_trace.py`, f* 0.4 seed 1 width 20 setting 1 near cycle 66; f* 0.3
   seed 1 width 20.5 setting 3 near cycle 60), and read the two sticker-alone overlap
   reports below.
2. A lasting state for a chattering group that is not on the plate: common velocity, no
   collisions among its balls, until something outside hits it; then the group freeze can
   take it if it is on the plate (question to Chris in the summary; default: build it as a
   trial rule).
3. The loop of a free ball under a rolling ball (special case 16).
4. The checker's open point: the empty band of the two constants at a driving condition
   they were not chosen on; cycles against count (4, 8, 16) and gap (1e-7, 1e-6 period).
5. All comparisons over at least ten seeds per width, uncapped, one node type (D0287).
6. Convert the two inherited speed tests. Only when 2D layers run to the end: the 2D grid, 3D.

## Open question with Chris (asked Dec 5 in this run's summary; do not ask again)

Whether a chattering group that is not on the plate should be joined into one body that
moves together until something outside it hits it. Default applied until answered: yes,
build it as a switched trial rule (item 2).

## Jobs in flight

- None. Hatteras jobs 168295, 168297, 168298, 168300, 168301 (E0279) and 168299 (E0280) have
  ended and are recorded as artifacts. One wake timer is set for about 23:45Z Dec 5.
