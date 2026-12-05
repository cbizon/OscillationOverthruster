"""Localized structures in one loop step (E0260): count separate raised and
sunken patches of the layer at the same drive phase (quarter 3) at chosen
cycles, and test whether the height pattern flips sign from one cycle to the
next, as an oscillon (a localized bump that is a peak one cycle and a crater
the next) would.

usage: l0017_localized.py STEPDIR/fields.npz OUT_JSON

A patch is a 4-connected region (periodic box) of at least 3 bins (bin 2.5 D)
where the height differs from the median by more than 1 D.  corr gives, at a
cycle c, the correlation of the height deviation at c with c+1 and with c+2.
"""
import numpy as np, sys, json
def label(mask):
    # 4-connected components on a periodic grid
    n,m=mask.shape; lab=np.zeros(mask.shape,int); k=0; sizes=[]
    for i in range(n):
        for j in range(m):
            if mask[i,j] and not lab[i,j]:
                k+=1; st=[(i,j)]; lab[i,j]=k; s=0
                while st:
                    a,b=st.pop(); s+=1
                    for da,db in ((1,0),(-1,0),(0,1),(0,-1)):
                        x,y=(a+da)%n,(b+db)%m
                        if mask[x,y] and not lab[x,y]: lab[x,y]=k; st.append((x,y))
                sizes.append(s)
    return sizes
f=np.load(sys.argv[1]); F=f['field'].astype(float); n=F.shape[0]; q=3
T=float(f['T']); ft=f['field_time']
# frame at phase quarter q of cycle c, from the recorded frame times
# (until Dec 5 this read index 4c+q+1, which is phase 0 of cycle c+1)
idx={int(round(t/T-q/4)):i for i,t in enumerate(ft) if int(round((t%T)/T*4))%4==q}
out={'counts':{}, 'corr':{}, 'phase_quarter':q}
def dev(c): x=F[idx[min(c,max(idx))]]; return x-np.median(x)
for c in [250,500,700,900,990,995,998,999]:
    h=dev(c); up=[s for s in label(h>1.0) if s>=3]; dn=[s for s in label(h<-1.0) if s>=3]
    out['counts'][c]=dict(std=round(float(h.std()),3), peaks=len(up), peak_bins=up, dips=len(dn), dip_bins=dn)
    print(c, out['counts'][c])
for c in [900,950,996]:
    a,b,d=dev(c).ravel(),dev(c+1).ravel(),dev(c+2).ravel() if c+2<1000 else dev(c).ravel()
    out['corr'][c]=[round(float(np.corrcoef(a,b)[0,1]),2), round(float(np.corrcoef(a,d)[0,1]),2)]
    print(c,'corr next cycle, cycle after', out['corr'][c])
json.dump(out,open(sys.argv[2],'w'))
