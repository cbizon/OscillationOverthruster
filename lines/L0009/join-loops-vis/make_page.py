"""Build index.html: the click-through picture of the two join loops (seed 1, seed 2).

Reads sphere positions, velocities and spins at the touch instant from the loop
states saved on Hatteras (artifacts A0246 and A0248, out/loop.pkl), without the
engine code (classes are stubbed), and the contact numbers from the evidence file.

  program fetch A0246:out/loop.pkl ; program fetch A0248:out/loop.pkl
  uv run --no-project --with numpy python make_page.py \
      ../../../evidence/E0143-results.json ~/Projects/experiments/sequel-data/tmp/fetch

View: python3 -m http.server 8765 --bind 127.0.0.1 (in this folder), or open index.html.
"""
import sys, json, pickle
import numpy as np
class Stub:
    def __init__(self,*a,**k): pass
    def __setstate__(self,s): self.__dict__['_state']=s; 
    def __reduce_ex__(self,p): raise TypeError
def mk(mod,name):
    return type(name,(Stub,),{'_mod':mod})
class U(pickle.Unpickler):
    def find_class(self,mod,name):
        if mod.split('.')[0] in ('numpy','builtins','collections','_codecs','copyreg'):
            return super().find_class(mod,name)
        return mk(mod,name)
def load(p):
    return U(open(p,'rb')).load()
F=sys.argv[2].rstrip('/')+'/'
ev=json.load(open(sys.argv[1]))['loops']
def seg_eval(segs,t,n,y0):
    for j,sg in enumerate(segs):
        ti,h,c,ys=sg[0],sg[1],sg[2],sg[3]
        if ti-1e-15<=t<=ti+h+1e-15:
            s=(t-ti)/h
            x=sum(c[:,k,:]*s**k for k in range(5))
            v=sum(k*c[:,k,:]*s**(k-1) for k in range(1,5))/h
            xe=c.sum(axis=1)
            at_end=abs(ys[:3*n].reshape(n,3)-xe).max()<1e-9
            at_start=abs(ys[:3*n].reshape(n,3)-c[:,0,:]).max()<1e-12
            if at_end: ya=(y0 if j==0 else segs[j-1][3]); yb=ys
            elif at_start: ya=ys; yb=segs[j+1][3]
            else: raise SystemExit('segment state is neither start nor end')
            w=(1-s)*ya[6*n:9*n].reshape(n,3)+s*yb[6*n:9*n].reshape(n,3)
            vl=(1-s)*ya[3*n:6*n].reshape(n,3)+s*yb[3*n:6*n].reshape(n,3)
            return x,v,w,dict(seg=j,frac=s,state='end' if at_end else 'start',dv_poly_vs_lin=float(abs(v-vl).max()),dw_over_step=float(abs(yb[6*n:9*n]-ya[6*n:9*n]).max()),modes=str(sg[4]))
    raise SystemExit('no segment covers %r'%t)
def scene(art,key,focus):
    o=load(F+art+'/out/loop.pkl'); s=o['sim']._state; t=o['t']
    sph={}; checks=[]
    for sl,d in s['stacks'].items():
        st=d['st']._state; n=st['n']; y0=d['y0']; ye=d['y_end']; te=float(d['t_end']); t0=d['t0']
        if abs(te-t)<1e-13:
            x=ye[:3*n].reshape(n,3); v=ye[3*n:6*n].reshape(n,3); w=ye[6*n:9*n].reshape(n,3); src='stack state at the instant'
        else:
            x,v,w,ck=seg_eval(d['segs'],t,n,y0); checks.append((d['idx'],ck))
            src='stored motion of its stack, evaluated at the instant; spin interpolated over the span'
        for b,i in enumerate(d['idx']):
            sph[i]=dict(id=i,x=x[b,0],z=x[b,2],r=float(st['r'][b]),vx=v[b,0],vz=v[b,2],wy=w[b,1],stack=sl,src=src)
    ctx=[]
    S=s['S'];m=s['mode']
    plate=None
    return o,s,t,sph,checks
out={}
for art,key,focus in (('A0246','seed 1 at 5.92284941094384',[84,93,92,94,86]),('A0248','seed 2 at 6.588484909318842',[22,27,26,25])):
    o,s,t,sph,checks=scene(art,key,focus)
    e=ev[key]
    # plate from a plate-rolling member
    pc=[c['spheres'][0] for c in e['contacts'] if c['spheres'][1]=='plate']
    zp=[sph[i]['z']-sph[i]['r'] for i in pc]; vp=[sph[i]['vz'] for i in pc]
    print(key,'t',repr(t),'plate z',zp,'plate vz',vp); 
    for c in checks: print('  check',c)
    S=s['S'];m=s['mode'];ctx=[]
    xs=[sph[i]['x'] for i in focus]; lo,hi=min(xs)-2.2,max(xs)+2.2
    for i in range(s['N']):
        if i in focus: continue
        if i in sph: x,z,r=sph[i]['x'],sph[i]['z'],sph[i]['r']
        else:
            dt=t-S[i,6]; r=S[i,7]; x=S[i,0]+S[i,3]*dt
            z=(zp[0]+r) if m[i]==1 else S[i,2]+S[i,5]*dt-0.5*dt*dt
        if lo<x<hi and z<zp[0]+4.5: ctx.append(dict(id=i,x=float(x),z=float(z),r=float(r)))
    for i in focus:
        p=sph[i]; print('  ',i,'x %.6f z %.6f r %.5f v-rel (%.5f, %.5f) wy %.5f'%(p['x'],p['z'],p['r'],p['vx'],p['vz']-vp[0],p['wy']))
    # gap check on the touching pair
    a,b=e['touch']['spheres']; pa,pb=sph[a],sph[b]
    dd=np.hypot(pa['x']-pb['x'],pa['z']-pb['z'])-pa['r']-pb['r']; print('   pair gap from positions',dd,'evidence',e['touch']['gap'])
    out[key]=dict(t=t,L=s['L'],plate_z=zp[0],plate_vz=vp[0],spheres=[{k:(float(v) if isinstance(v,(float,np.floating)) else v) for k,v in sph[i].items()} for i in focus],context=ctx,
        touch=e['touch'],contacts=e['contacts'],push=e['push_new_contact'],after=e['after_drop'],kernel=e['search_kernel_view'])
import pathlib
here=pathlib.Path(__file__).parent
(here/'index.html').write_text((here/'template.html').read_text().replace('/*DATA*/',json.dumps(out,indent=1,default=float)))
