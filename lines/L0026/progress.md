# L0026 Does period boundaries help — progress

## Current state (after the run of Dec 4, 06:44Z; summary `sessions/2026-12-04-L0026-2.json`)

- Instruction: `lines/L0026/instruction.md`, two entries, both dealt with (Chris Dec 3 19:40: "Overlap
  stop is a bug. Fix it."). With the fix no test-layer run ends on an overlap stop; all twelve stall
  (E0258, `evidence/E0258-results.json`; table in `lines/L0026/pinned/walls-against-periodic.md`).
- Carry off (E0261): all six method-on runs stop on round-off overlaps again; method off unchanged.
  Engine-check overlaps of those six stops: 1.1e-15 to 1.82e-14, each 1.006 to 1.23 times its limit
  (two were recorded with depth 0.0 by the rider search; `evidence/E0263-results.json`).
- **Stall censuses (this run, checker's review of Dec 4):** tool `tools/l0026_stall_census.py`
  (method/roll-periodic e86883f).
  - Method on, walls f* 0.3 s2 (E0263, hatteras): stall repeats 37-41, 37-38 and 41's plate
    event (about 64k each of 200k); carry off stops on 37-38 at 6.858799, the same instant. The
    carry turns the stop into a stall at the same contacts.
  - Method off, walls f* 0.4 s1, cycle 45 (E0264, hatteras): 968,908 of 1e6 events are ball 98's
    plate event, skipped (C_PLSKIP); 98 sits on the plate at plate speed; time crawls 1.2e-5 per
    million events. A ball at rest on the plate. Run-up (E0263 b): pair collisions of ~8 balls.
  - Locally (E0262) the runs diverge by round-off: method-on stall at 6.7909 on pair 37-41, and
    carry off stops on 37-41 too. Method-off doesn't stall at cycle 45 locally. Use hatteras.
- Carry grows: walls f* 0.4 s1 method on carried 2.52e-12 (E0258). Question to Chris (asked Dec 4
  00:45Z) still open; default: keep the carry.
- **Blockers:** B0019 local background jobs die (even '&' inside one shell call dies when the call
  ends): run locally only in the foreground, anything longer on hatteras. B0019's first record
  (ledger/blockers.jsonl line 37) has kind 'infrastructure', rejected by the schema, so program
  check fails; left unedited per Chris's B0012 ruling, corrected by an appended record, and
  B0020 asks Chris to repair it (change only the kind to 'technical').

- **Dec 4 07:49Z repair run** (`sessions/2026-12-04-L0026-3.json`): started by the service because
  check fails on line 37. Left unedited again (Chris's B0012 ruling: no in-place edits even on an
  unmerged branch). If Chris answers B0020 with an allowance, change only line 37's kind to
  'technical', run check, and merge.

## Jobs in flight

None. No wake timer set.

## Next

1. If Chris answers the carry question: apply it. If not (default, carry stays): find which pair
   builds the 2.5e-12 carry in walls f* 0.4 seed 1 method on, on hatteras (stall census at the
   times its carry jumps; needs a small change to log P_CMAX growth). Is a contact that should be
   lasting booked again and again as collisions?
2. Possible repair: carry per pair, reset when the pair separates beyond round-off. Needs a
   decision record.
3. Method-on stalls (ball on a ball on the plate, touching a third) and the method-off stall (ball
   resting on the plate) are proposed to the rolling-contact method lines and the plain-engine line.

## How to run


From `<sequel-data>/worktrees/roll-periodic` (branch method/roll-periodic, head e86883f):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0026/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.4 --seed 1 --vrest 0.01 --periodic --max-cpu-s 600 --out X.json
    SEQUEL_NO_CARRY=1 $PY tools/roll_layer.py ...        (carried overlaps kept at zero)
    $PY tools/roll_event_log.py [--periodic] --fstar 0.3 --seed 1 [--max-events N] --out a.npy ; --compare a.npy b.npy
    $PY tools/l0026_stall_census.py --fstar 0.4 --seed 1 --vrest 0 --cycle 45 --t0 0.29804 --n 1000000 --reach-cpu-s 1500 --out c.json
    $PY tools/l0026_contact_watch.py --fstar 0.3 --seed 2 --periodic [--cycle 1] --t0 6.95 --t1 7.0 --a 32 --b 27 --out w.json
    python3 tools/l0026_e0255_table.py <folder of run JSONs> <sequel-data>/runs/E0248 <sequel-data>/runs/E0249 out.json

On hatteras (what E0258 and E0261 ran, from the line worktree):

    program submit --host hatteras --experiment EXXXX --tree engine=<commit> --time 1:30:00 --cpus 6 --mem 8G -- \
      bash -c 'export OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR=$(mktemp -d); cd ../engine && uv sync -q && \
               bash tools/l0026_e0248.sh "$ROBOROBO_OUT" "$PWD/.venv/bin/python" > "$ROBOROBO_OUT/driver.log" 2>&1'

One submission takes 30 s to 8 minutes; pack runs into one job. Fetch with `program fetch A0123:out`
(lands in tmp/fetch/A0123/out/out/), not the whole artifact (2 GB of checkouts). Jobs of this line
may be recorded by another line's `program jobs` (blocker B0010): merge main to see them.
This worker has no ps: use /proc/<pid>/cmdline and /proc/<pid>/stat.
