"""L0020 E0156: fit of the isolated spring collision energy residual (results.json -> analysis.json).

    <grapenuts venv python> tools/tune_iso_fit.py results.json analysis.json
"""
import json, collections, sys
import numpy as np
rows=json.load(open(sys.argv[1]))['rows']
by=collections.defaultdict(dict)
for r in rows:
    by[(r['kind'],r['vn'],r['vt'])][(r['stiffness'],r['steps_per_contact'])]=r
out={}
for case,d in by.items():
    ks=sorted({k for k,n in d}); ns=sorted({n for k,n in d})
    ok=all(r['springs']==1 and r['hard']==0 and r['springs_left']==0 for r in d.values())
    spread=max(max(abs(d[(k,n)]['residual_rel_throughput']) for k in ks)/min(abs(d[(k,n)]['residual_rel_throughput']) for k in ks) for n in ns)
    x=np.log(ns); y=np.log([abs(d[(1e8,n)]['residual_rel_throughput']) for n in ns])
    s_all=np.polyfit(x,y,1)[0]; s_lo=np.polyfit(x[:5],y[:5],1)[0]; s_hi=np.polyfit(x[4:],y[4:],1)[0]
    signs=sorted({np.sign(r['residual']) for r in d.values()})
    print(case, 'one spring, no hard:',ok,'max spread over k', round(spread,3),'slope 10-160',round(s_lo,2),'slope 160-1280',round(s_hi,2),'signs',signs)
    print('   rel throughput at n=20,80,320,1280:', ['%.2e'%d[(1e8,n)]['residual_rel_throughput'] for n in (20,80,320,1280)])
    out['%s vn=%g vt=%g'%case]=dict(single_spring_no_hard=ok,max_ratio_across_stiffness=spread,slope_10_160=s_lo,slope_160_1280=s_hi,
        rel_throughput={str(n):d[(1e8,n)]['residual_rel_throughput'] for n in ns},rel_ke={str(n):d[(1e8,n)]['residual_rel_ke'] for n in ns},
        max_overlap_k1e8_n20=d[(1e8,20)]['max_overlap'], max_overlap_by_k_n20={('%g'%k):d[(k,20)]['max_overlap'] for k in ks})
json.dump(out,open(sys.argv[2],'w'),indent=1)
print('cpu s', sum(r['cpu_seconds'] for r in rows))
