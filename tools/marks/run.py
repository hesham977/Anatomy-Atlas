import sys;sys.path.insert(0,'/home/claude/lm')
from lm import *; from lm import D as DIR; import defs
OUT={}
def snap(rx,P):
    V,F,N,B=mesh(rx); m=trimesh.Trimesh(V,F,process=False); c,d,t=trimesh.proximity.closest_point(m,P[None]); return c[0],np.array(m.face_normals[t[0]]),float(d[0])
for rx,L in defs.D.items():
    base=rx[:-2] if rx.endswith('#h') else rx; V,F,N,B=mesh(base); nm=B[0]; O=dict((t,p) for t,p in old(nm))
    for q in L:
        n,a=q[0],q[1]
        if isinstance(a,tuple) and a[0]=='@': P,u,d=contact(base,a[1],**a[2]); note=f'gap {d:.1f}' if d>3 else ''
        elif isinstance(a,tuple) and a[0]=='~': P,u,d=snap(base,(O[a[1]]+O[a[2]])/2); note=f'snap {d:.1f}'
        elif a=='P':
            ref=O[['Sagittal border','Mastoid angle'][q[2]]]; V_=V; P=ref+np.array([[ -4.,-6,0],[-6,4,4]][q[2]]); P,u,d=snap(base,P+np.array([12.,-8,0])); note='P'
        else:
            r=pick(rx,a,q[2],q[3],*(q[4:5])); 
            if r is None: print('MISS',nm,n); continue
            P,u=r; note=''
        i=np.linalg.norm(V-P,axis=1).argmin(); OUT.setdefault(base,[]).append((n,P,u,B[i])); 
        if note: print(B[i],'|',n,note)
pickle.dump(OUT,open('/home/claude/lm/new.pkl','wb')); print(sum(map(len,OUT.values())),len({x[0] for v in OUT.values() for x in v}))
