# Moon, Swift and Swinney (2004) and this program: protocols side by side

As of 30 November 2026. Sources: S. J. Moon, J. B. Swift and H. L. Swinney,
"Role of friction in pattern formation in oscillated granular layers",
Phys. Rev. E 69, 031301 (2004), arXiv cond-mat/0308541, text read from the
arXiv PDF (Greek symbols were lost in extraction; the loop ranges, the
measurement window and the run lengths were checked against the paper by
the program's checker on 30 November); this program's settings from the
settle-then-step loop runs of line L0017 and `referee/c_baseline.py`.

**Terms.** *f\**: the drive frequency made dimensionless with the layer depth
H and gravity g, f·sqrt(H/g). *Gamma*: peak plate acceleration divided by g.
*Quasi-2D layer*: a box long in one direction and too narrow in the other
for a pattern to form across it. *Settle-then-step loop*: each Gamma step
runs in 50-cycle blocks until the pattern amplitude and layer thickness stop
drifting (at least 200 cycles), then Gamma moves on. *D*: sphere diameter.

## Test 1: is the onset hysteretic? (loop in Gamma)

| | Moon et al. (2004), their Fig. 1 | This program (L0017) |
| --- | --- | --- |
| Geometry | quasi-2D: 8900 spheres, box 200 D long, periodic sides | 3D: 60000 spheres, box 100 D by 100 D, periodic sides |
| Frequency | f* 0.3 | f* 0.44 (done); 0.38, 0.33, 0.30, 0.27 (running) |
| Gamma path | down from 3.5 to 2.1 in steps of 0.1, then back up to 3.5 with friction; 2.8 down to 1.5 and back without friction | up from below onset to above it and back, steps of 0.05 (0.1 away from onset at f* 0.27) |
| Time per step | 40 cycles to let the amplitude saturate, then the average of ten frames strobed at f/2 (20 cycles): about 60 cycles a step | until settled: at least 200 cycles, up to 3000; amplitude read over the last 100 |
| Friction | with (friction coefficient 0.5) and without | without (friction set to zero); with friction in the proposed line L0022 |
| Found | "weakly hysteretic" onset **both with and without friction**; onset about 30% lower without friction | f* 0.44, without friction: gap between way down and way up within the amplitude's wandering (no hysteresis); lower frequencies pending |

## Test 2: which pattern forms without friction? (3D)

| | Moon et al. (2004), their Fig. 4 | This program |
| --- | --- | --- |
| Layer | 65500 frictionless spheres, box 100 D by 100 D, periodic sides | 60000 spheres, box 100 D by 100 D, periodic sides, friction set to zero |
| Restitution | 0.7 for frictionless runs (also tried 0.5 to match the frictional dissipation, and as low as 0.3, without getting a stable pattern) | 0.7 (`BALLREST`, `WALLREST` in the baseline settings) |
| Protocol | flat layer, then a jump to Gamma and f* that give squares (or stripes, or hexagons) within 20 cycles with friction; the states shown run to at least about 200 cycles (frames at 160 and 198 cycles) | Gamma stepped up from a flat layer (25 cycles a step in the fast pass; settled steps in the running loops) |
| Found | "an unstable stripe-like structure slowly forms" where friction gives squares; the paper concludes stripes are the only stable pattern without friction | squares at f* 0.27 and 0.30, squares and stripes competing at 0.33, stripes at 0.38 and 0.44 (fast pass) |

Also in the paper (their Fig. 3, 181390 spheres in a box 200 D wide, f* 0.27):
a square pattern made with friction loses its order within about 20 cycles
once friction is switched off, even with the restitution lowered.

## Differences that could explain the disagreement

1. **Run length.** Their onset loop used about 60 cycles a step; this program's
   f* 0.44 loop showed the gap shrinking from 0.04 D at 400 cycles a step
   to 0.02 D when settled. Their weak hysteresis may be too-fast stepping,
   as Chris suspects. Their 3D jump runs are shown to about 200 cycles.
2. **Jump versus ramp.** Their frictionless squares test jumps from flat to
   the target; this program's squares formed while Gamma was stepped up.
3. **Exact conditions.** Their square conditions (Gamma, f*) must be
   confirmed from the figures; the symbols were lost in extraction.
4. **Collision model.** Moon et al. use Walton's three-parameter collision
   rule (normal restitution, friction coefficient, tangential restitution).
   This program's baseline settings (restitution 0.7, friction 0.5,
   tangential restitution 0.35) look like the same rule with the same
   values; whether the velocity dependence of the restitution matches is
   to confirm. With friction off, rotation drops out, so the two
   frictionless models should then behave the same.
