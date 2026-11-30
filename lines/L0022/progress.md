# L0022: Friction and hysteresis

Opened Nov 30 (proposed), as Chris described (lines/L0017/instruction.md,
Nov 29 20:21; engine: "start with nudge, but we might replace it later",
22:31). Hypothesis: hysteresis at the onset of squares depends on friction.

## Status

Not started. The frictionless comparison runs in L0017: slow loop at f* 0.27
(E0147) and quench test (E0162). Chris's condition for this line (no
hysteresis without friction at the square frequencies) is not settled yet.

## First steps when active

1. Pilot: cost per cycle of the nudge engine (branch method/nudge) with
   friction at f* 0.27, Gamma 1.9, N 60000, box 100 D.
2. Register the settle-then-step loop at f* 0.27 with friction, same Gamma
   list and stopping rule as E0147, and the matching quench test as E0162.
3. Note: the nudge's onset sits 0.1 to 0.4 higher in Gamma than other
   engines in the fast pass; the Gamma window may need moving up (pilot).
4. Moon et al. found weak hysteresis in a quasi-2D layer with and without
   friction (see L0021).
