# L0020 Grapenuts evaluation: progress

Question (Chris, Nov 19 debrief): "Evaluation of the code in
~/Projects/experiments/grapenuts which is another solution to this problem.
Evaluation means both having the checker look at it, but also building a
phase diagram, comparing energies to baseline, etc."

**Current instruction: `lines/L0020/instruction.md`, entry of 2026-11-29
21:56 (Chris).** Tune only the spring stiffness and the kicks per contact time
until grapenuts passes all checks at every grid condition (survival 120
cycles, bulk vs baseline, energy), then back off to the cheapest passing
setting; report physics and cost tables per setting. Don't check in between
steps; keep going across runs. Three seeds for any setting reported as
passing.

## State (Nov 30, 03:11Z run, started by the service; summary sessions/2026-11-29-L0020.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5 = contact-energy + `scripts/isolated_collision.py`; engine 486d8eb
unchanged). Local worktree `sequel-data/worktrees/grapenuts-ce` is on branch
tune. The audit already counts springs' dissipation
(`scripts/sequel_long_contact.py`, `energy_residual_rel`), so the
instruction's first energy step was already in place (D0121).

Tools (sequel repo, this branch): `tools/tune_collect.py` (survival, net and
single-cycle residual, overlap, CPU/cycle from run folders),
`tools/tune_judge.py` (bulk judge of Hatteras jobs against baselines; baseline
map inside; checked: reproduces E0100's verdicts), `tools/tune_submit_grid.sh
E K N "SEEDS" MAXH` (13-condition grid), `tools/tune_plot.py` (pinned plot),
`tools/tune_iso_fit.py`.

Results so far:
- **E0156 (done)**: isolated spring collision always gains energy against
  the books; ~1/n^2 in kicks n; stiffness-independent head-on; at n = 1280
  still 3e-7 to 7e-6 (slow pair flattens above 160). 1e-8 for one collision
  needs ~1e4 kicks.
- **E0157 (done)**: 2D depth-5 layers, k 1e7-1e9 x n 20-320: error falls with
  both knobs (stiffer = fewer springs). Net is a loss at k = 1e7, a small gain
  at Gamma 3.5 f* 0.5 for k >= 1e8 at coarse steps.
- **E0159 (local, partly done)**: Gamma 3.5 f* 0.5 d5 meets 1e-8 per cycle at
  k = 1e10, n >= 1280 (range -7.6e-9..+2.1e-9). Gamma 5 f* 0.3 d5 doesn't:
  k 1e10 n 1280 worst -9.8e-8; k 1e9 n 1280 a cycle at -3.7e-7. Still running:
  Gamma 5 f* 0.3 at k1e10 n1280/2560, k1e9 n1280/n2560.
- **E0158 (Hatteras, running)**: deep (depth 15, f* 0.3, Gamma 3.5 and 5),
  k 1e8/1e9/1e10 x n 80/320/1280, 15 cycles. First: at n = 80 net -2.5e-5
  to -1.4e-4 (100x shallow), 31-78 CPU s/cycle. k = 1e10 survives 15 cycles
  at Gamma 3.5 d15.
- **E0160 (Hatteras, running)**: full grid at k = 1e10, n = 320, seed 1, 120
  cycles, max 12 CPU-h each. Seeds 2, 3 to submit once seed-1 costs known
  (keep each run's spending < 100 CPU-h).

Baselines: sequel engine on Hatteras at Gamma 3.5 f* 0.3 d5 (A0142), f* 0.5 d5
(A0143), f* 0.5 d10 (A0146), f* 0.3 d10 (A0302, L0019's E0151 seed 3).
L0019 (E0151) is building the others (Gamma 5 f* 0.5 d5 other seeds, Gamma
3.5 f* 0.5 d15 engine, C code at Gamma 3.5 d15 and Gamma 5 f* 0.5 d5; its C
jobs failed so far). Use theirs; don't duplicate. Baseline CPU s/cycle on
Hatteras (sequel engine): 0.059, 0.045, 0.318, 2.29 at those four.

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0158/E0159. Fit single-cycle and net error vs n at each k, deep
   and shallow; cost vs n. If 1e-8 per cycle is out of reach at Gamma 5 f* 0.3
   and deep layers at affordable cost (expected), the energy check becomes the
   fallback: no net gain over a run at any condition, error shrinking with
   step. Write that scaling in the summary (what n, k and CPU 1e-8 would need).
2. E0160 seed 1: survival + bulk (tune_judge) + energy. If it passes where
   judged, submit seeds 2, 3. If survival fails at k = 1e10 (stiff springs
   approach the hard engine), step k down.
3. Back off: grid at lower n and k (e.g. k 1e9 n 80, k 1e8 n 80, k 1e8 n 20)
   until a check fails; cheapest passing = last passing. Note the fallback
   energy check may fail at stiff k on the shallow Gamma 3.5 f* 0.5 condition
   (net gain), while bulk needs k >= 1e8 (k 1e7 fails at Gamma 3.5 f* 0.5 d10;
   k 1e6 fails badly at Gamma 3.5 f* 0.3 d10).
4. Tables per setting (condition x check, bulk vs baseline, energy net and
   range, max overlap, CPU s/cycle vs baseline), then the cost statement.

## Notes

- `uv run` in the sequel worktree rewrites `uv.lock`; `git checkout uv.lock`
  before commits.
- Local timings are on a shared container with up to 9 runs at once (nice
  10): planning only. Cost comparisons use Hatteras CPU from summaries.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` on this Linux container;
  local jobs started with `nohup nice -n 10`; pids from /proc.
- E0159 runner: `runs/E0159/run_one.sh` skips runs whose folder exists unless
  RESUME=1 is set.

## Jobs

- Local: E0159 (xargs pid 1658; three Gamma 5 runs left) in
  `sequel-data/runs/E0159/`; entry in `runs/active.jsonl`. Remove it when
  collected.
- Hatteras E0158 (deep scaling, 15 cycles): 166393-166410; three done
  (Gamma 3.5, 80 kicks, k 1e8/1e9/1e10).
- Hatteras E0160 (k 1e10, n 320, seed 1): done 166411 (G3.5 f0.3 d5) and
  166414 (G3.5 f0.5 d5), both pass bulk. Running 166412, 166413, 166415,
  166416, 166417, 166420 (12 CPU-h cap); 166435 (G5 f0.3 d15), 166441 (G5
  f0.5 d15), 166431 (G5 f0.3 d10) with 60 h cap; 166455 (G5 f0.5 d10) and
  166457 (3D) resubmitted single-threaded (D0124). 166418/19/21/22/23
  cancelled (D0123); 166439, 166443 failed at start-up (D0124).
- Hatteras E0161 seed 1: k 1e9 n 80 = 166424-166438 range in grid order
  (166424, 166427, 166434 done; the rest running); k 1e8 n 80 = 166442 (G3.5
  f0.3 d10, original, running) + resubmitted 166458, 166460-166470;
  166459 cancelled as a duplicate of 166442; originals 166440, 166444-166454
  failed at start-up (OpenBLAS, D0124).
- Early judge of the finished runs: `evidence/E0160-E0161-early-judge.json`.
- Timer: `program wake` set for 07:40Z Nov 30.
