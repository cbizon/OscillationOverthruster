"""E0205: one 2D layer (N 100, L 20, Gamma 2.0, f* 0.3, depth 5, seed 1) run
to t = 5.8 with the engine found on PYTHONPATH, snapshots every 0.1.

  python roll_branch_layer.py <v_rest> <out.npz> <out.json>

v_rest = 0 never passes the argument, so it also runs on main's engine.
"""
import json
import sys
import time

import numpy as np

from granular import edmd as K
from granular.sim import Simulation

v_rest = float(sys.argv[1])
kw = dict(v_rest=v_rest) if v_rest > 0 else {}
s = Simulation(100, 20, 2.0, 0.3, 5, 1, dim=2, **kw)
c0 = time.process_time()
snaps = []
times = [round(0.1 * k, 10) for k in range(1, 59)]
for t in times:
    s.run_to(t)
    r, v, w = s.snapshot(original_order=True)
    snaps.append(np.concatenate([r, v, w], axis=1))
out = dict(v_rest=v_rest, t_end=times[-1], cpu_s=time.process_time() - c0,
           events=int(s.cnt[K.C_EVENTS]), pair_collisions=int(s.cnt[K.C_PP]),
           plate_collisions=int(s.cnt[K.C_PLATE]))
if hasattr(K, 'C_CAPTURE'):
    out.update(captures=int(s.cnt[K.C_CAPTURE]), releases=int(s.cnt[K.C_RELEASE]),
               hits_on_stuck_balls=int(s.cnt[K.C_RIDERHIT]),
               searches_against_stuck_balls=int(s.cnt[K.C_RIDERSEARCH]),
               stuck_at_end=int((s.mode[:s.N] == K.MODE_RIDER).sum()))
if hasattr(s, 'book_counts'):
    out['booking_paths'] = s.book_counts()
    pair, plate, wall = s.overlap_scan(s.t_local)
    out['overlap_scan_at_end'] = dict(
        pair=dict(depth=pair[0], threshold=pair[2]),
        plate=dict(depth=plate[0], threshold=plate[2]),
        wall=dict(depth=wall[0], threshold=wall[2]))
np.savez(sys.argv[2], t=np.array(times), snaps=np.array(snaps))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
print(out)
