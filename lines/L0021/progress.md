# L0021: Checking Moon et al. 2004

Opened Nov 30 (proposed) at Chris's request (lines/L0017/instruction.md,
Nov 29 22:30): "Start a new line checking Moon results - I'm not sure I
believe them. I think that there might be some insufficiently slow loops
and things like that." Runs once Chris makes it active.

## What is known

- Paper: Moon, Swift, Swinney, PRE 69, 031301 (2004), arXiv cond-mat/0308541.
  Side-by-side protocols: `pinned/moon-protocols.md`.
- Their onset loop: quasi-2D, 8900 spheres, 200 D long, f* 0.3, Gamma steps
  0.1, 40 cycles to saturate + 10 averaged; weakly hysteretic with AND
  without friction; onset about 30% lower without friction.
- Their 3D frictionless test: 65500 spheres, box 100 D, restitution 0.7
  (0.5 also tried), flat start then jump to conditions giving squares with
  friction: "unstable stripe-like structure slowly forms". Run length not
  found in the text.
- This engine without friction (L0017): squares at f* 0.27 and 0.30.

## First steps when active

1. Read the exact Gamma, f* and restitution of their Figs. 1, 3, 4 (symbols
   lost in the text extraction; render the PDF or ask Chris for the paper).
2. 3D jump test at their square conditions without friction, thousands of
   cycles, snapshots stored (Hatteras).
3. Quasi-2D onset loop as they ran it (50 cycles a step), then settle-then-step,
   without friction and with friction (nudge engine).
