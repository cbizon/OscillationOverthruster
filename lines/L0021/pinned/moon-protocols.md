# Moon, Swift and Swinney (2004) and this program: protocols side by side

As of 4 December 2026, 14:40 UTC. Sources: S. J. Moon, J. B. Swift and H. L. Swinney,
"Role of friction in pattern formation in oscillated granular layers",
Phys. Rev. E 69, 031301 (2004), arXiv cond-mat/0308541, read from the
rendered pages including the figures (`evidence/E0188-moon-conditions.json`);
this program's settings from `granular/sim.py`, `granular/edmd.py`,
`referee/long_contact.py` and the settle-then-step loops of line L0017.

**Terms.** *f\**: the drive frequency made dimensionless with the layer depth
H and gravity g, f·sqrt(H/g). *Gamma*: peak plate acceleration divided by g.
*D* or *σ*: sphere diameter. *Quasi-2D layer*: a box long in one direction
and too narrow in the other for a pattern to form across it.
*Settle-then-step loop*: each Gamma step runs in 50-cycle blocks until the
pattern amplitude and layer thickness stop drifting (at least 200 cycles),
then Gamma moves on. *Jump test*: a flat layer has Gamma switched in one
step to a value where a pattern forms, and the pattern that grows is watched.
*Periodic sides*: a sphere leaving the box through one side re-enters
through the opposite one, so there are no side walls.

## Collision model: the same

Both use Walton's rule with restitution e = max[e0, 1 − (1 − e0)(vn/√(gD))^¾],
e0 = 0.7, sliding friction 0.5, rolling-limit tangential restitution 0.35.
"Without friction" is friction 0 for every collision, in both.

## Boundaries: different

| | Moon et al. (2004) | This engine |
| --- | --- | --- |
| Sides | periodic in both horizontal directions | solid side walls on all four sides by default, same collision rule as the plate (frictionless when friction is set to zero); periodic sides available in the engine version on branch `method/periodic-box` (checked against an all-pairs reference, E0189), used only for this line's runs |
| Box shapes | square, and long-and-narrow (200 D by 10 D) | square by default; any width by length on the same branch |

Moon et al. also reran one case (their Fig. 3) with rigid side walls and saw
no qualitative change. Walls in a square box only three wavelengths across
could still favour a square pattern.

## Test 1: is the onset hysteretic? (loop in Gamma, their Fig. 1)

| | Moon et al. (2004) | Line L0017 | This line (L0021), without friction |
| --- | --- | --- | --- |
| Geometry | quasi-2D: 8900 spheres, 200 D by 10 D, periodic sides, H about 4 D | 3D: 60000 spheres, 100 D by 100 D, side walls, H 5.42 D | as Moon: 8900 spheres, 200 D by 10 D, periodic sides, depth 4.02 D |
| Frequency | f* 0.3 | f* 0.44 (done); 0.38, 0.33, 0.30, 0.27 | f* 0.3 |
| Gamma path | without friction 2.8 down to 1.5 and back up; with friction 3.5 down to 2.1 and back; steps of 0.1 | up from below onset to above it and back, steps of 0.05 (0.1 away from onset at f* 0.27) | as Moon without friction |
| Time per step | 40 cycles for the amplitude to saturate, then the mean of ten frames strobed at f/2 (20 cycles): 60 cycles a step | until settled: at least 200 cycles, up to 3000; amplitude over the last 100 | as Moon (60 cycles, amplitude over the last 20), three seeds; and every step run until settled (mostly 200 to 300 cycles near the onset), three seeds; and 3000-cycle holds at Gamma 1.8 to 2.1 from a flat and from a patterned start, three seeds each |
| Amplitude | largest Fourier mode of the layer's upper surface | noise-corrected power of the height field's modes | noise-corrected power of the height profile along the box (bins 2 D long across the 10 D width), modes 3 and up |
| Found | onset hysteretic both with and without friction; read from their figure, without friction the pattern appears near Gamma 1.95 going up and disappears near 1.7 going down; with friction near 2.6 and 2.5; onset about 30% lower without friction | f* 0.44 without friction: no gap beyond the amplitude's wandering | no hysteresis: onset between Gamma 1.85 and 1.9 on both branches at either step speed, and the flat and patterned starts end alike in every hold from 1.8 to 2.1 |

## Test 2: which pattern forms without friction? (jump tests, their Fig. 4)

| | Moon et al. (2004) | This program (L0021) |
| --- | --- | --- |
| Layer | 65500 spheres, 100 D by 100 D, periodic sides, H about 6 D | 65500 spheres, 100 D by 100 D, depth 5.92 D; with side walls, and again with periodic sides |
| Squares case | jump from flat to Gamma 3.0, f* 0.27: with friction squares in 20 cycles; without, "an unstable stripe-like structure slowly forms"; last frame shown at **80 cycles** | flat at Gamma 1.5, then jump to Gamma 3.0, f* 0.27, run for **3000 cycles**, three seeds |
| Stripes case | Gamma 3.0, f* 0.44: stripes form slowly without friction (last frame 132 cycles) | not repeated (this engine also makes stripes there) |
| Hexagons case | Gamma 4.0, f* 0.40: moving peaks, sometimes stripes, sometimes cells (last frame 198 cycles) | not repeated yet |
| Found | "only stripe patterns are stable" without friction; the squares case gives "an unstable stripe-like structure", which "in larger containers" becomes like the disordered pattern of their Fig. 3 | squares near onset at f* 0.27 and 0.30 in L0017's runs (Gamma 1.85 to 2.6); squares jump test with side walls, after 3000 cycles: two of three seeds a rearranging pattern (heaps half the box apart that keep moving, no squares), one seed standing squares from cycle 500 on; at cycle 80 all three rearranging. With periodic sides, after 3000 cycles: no squares in any of three seeds; all three form stripes half the box apart (about 40% of the height variation in the stripe mode, about 10% in the crossing one), which keep their direction for the whole run and wander slowly (about 2 D per 100 cycles), with weaker heaps across them; height maps 100 cycles apart correlate about 0.4 |

Their Fig. 3 (181390 spheres, 200 D by 200 D, Gamma 3.0, f* 0.27): a square
pattern made with friction loses order within about 20 cycles once the
friction with the plate is removed, even with the plate's restitution lowered
to 0.5; last frame at 90 cycles.

## Differences that could explain the disagreement

1. **Run length.** Moon's jump-test frames are shown up to 80, 132 and 198
   cycles; how long the runs lasted is not stated. Their onset loop used 60
   cycles a step.
2. **Where in Gamma.** Their square test is at Gamma 3.0, far above onset;
   this engine's squares were seen near onset (Gamma 1.85 to 2.6).
3. **Side walls versus periodic sides** (above). In the squares jump test they change the pattern: with periodic sides all three seeds formed slowly wandering stripes, close to Moon's "unstable stripe-like structure", and a pattern amplitude (the noise-corrected size of the surface height pattern, in D) of about 1.05; with walls two seeds formed a pattern that rearranged completely (amplitude about 1.4) and one formed standing squares (about 1.95). Three seeds each, so one squares seed against none is not by itself a difference.
4. **Jump versus ramp.** Their test jumps from flat; this program's squares
   formed while Gamma was stepped.
5. **Starting state of the jump test.** Moon shook the layer flat at a
   condition they do not state, then switched both Gamma and f*. This line's
   jump test settles the layer flat at Gamma 1.5 with f* already 0.27 and
   switches Gamma only; its depth is 5.92 D against Moon's "about 6".
