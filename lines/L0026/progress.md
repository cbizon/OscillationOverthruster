# L0026 Does period boundaries help — progress

## Current state (after the run of Dec 4, 05:12Z to about 06:40Z; summary `sessions/2026-12-04-L0026.json`)

- Instruction: `lines/L0026/instruction.md`, two entries, both dealt with. Dec 3 19:40 (Chris: "No.
  Overlap stop is a bug. Fix it. Everything else is a stall, there's only one real stop and it's in
  the non-periodic side."): fixed; with the fix no test-layer run ends on an overlap stop.
- **Fix on the cluster (E0258, `evidence/E0258-results.json`, artifacts A0938 to A0950 except A0949;
  one one-core job per run, method/roll-periodic 413796d):** all twelve runs end in stalls (CPU cap
  1200 s with 6 million to 384 million events since the last completed cycle). Method on: 0.80 to
  1.01 cycles. Method off: walls 162.0 (f* 0.3 s1), 480.0 (s2), 45.05 (f* 0.4); periodic 0.99,
  2.96, 4.00. No search overshoot needed the step back in any run.
- **E0258 falsified on its second condition:** walls f* 0.4 seed 1, method on, carried 2.52e-12
  (limit of one pair here 3.6e-15 to 1.8e-14). Other method-on runs 1.4e-14 to 1.6e-13; method off
  at most 8.4e-15.
- **Carry off (E0261, `evidence/E0261-results.json`, A0949, one six-core job; code a1df3bf with
  SEQUEL_NO_CARRY=1):** all six method-on runs end on round-off overlap stops at 0.80 to 1.0
  cycles (pairs 49-50, 68-67, 37-38, 14-21; plate balls 93, 84). Method-off runs identical to
  E0258 (same cycles reached to 1e-5, same largest overlaps): the carry never acts with the method
  off. Pilot (`evidence/E0261-pilot.json`): the switch first changes the periodic f* 0.3 s1
  method-on event log at event 18,950.
- **E0255 abandoned:** the local runs of the 00:45Z run were all gone by 05:12Z without final
  records (most likely ended with that run). Local background jobs do not survive the run on this
  worker: use hatteras for anything that must outlive a run (D0267).
- The checker's Dec 3 review findings answered: the "still going" walled runs were stalls
  (confirmed on hatteras); carried overlaps reported per run; carry-off rerun done; state says three
  causes traced and a fourth found while fixing; CPU taken from job records.
- Open question to Chris (asked Dec 4 00:45Z run, still unanswered): carried overlap acceptable as
  round-off, or rely on the compensated advance alone? Default: keep the carry. E0261 shows the
  compensated advance alone is not enough with the method on; E0258 shows the carry can grow to
  2.5e-12.

## Jobs in flight

None. No wake timer set.

## Next

1. If Chris answers the carry question: apply it. If not (default, carry stays): trace the 2.5e-12
   carry in walls f* 0.4 seed 1 method on (cluster artifact A0946 has the record; re-run the layer
   locally with `tools/l0026_contact_watch.py` around the time the carry jumps, which needs a
   small tool change to log when P_CMAX grows). Question to settle: is a contact that should be
   lasting being booked again and again as collisions, letting the allowance ratchet?
2. Possible repair if so: reset a ball's carry when the pair separates beyond round-off, or keep
   the carry per pair instead of per ball. Needs a decision record.
3. The stalls themselves (method on in the first cycle) are the rolling-contact method's problem,
   not this line's; propose to the lines on that method.

## How to run

From `<sequel-data>/worktrees/roll-periodic` (branch method/roll-periodic, head c2a3e0d):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0026/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.4 --seed 1 --vrest 0.01 --periodic --max-cpu-s 600 --out X.json
    SEQUEL_NO_CARRY=1 $PY tools/roll_layer.py ...        (carried overlaps kept at zero)
    $PY tools/roll_event_log.py [--periodic] --fstar 0.3 --seed 1 [--max-events N] --out a.npy ; --compare a.npy b.npy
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
