from parts import *
import fast_simplification as fs, sys, pickle
def pack(id,P,budget,hide=()):
    V=np.vstack([m.vertices for m in P.values()]); lo,hi=V.min(0),V.max(0); c0=(lo+hi)/2; k=17/np.linalg.norm((hi-lo)/2); w={q:m.area**.5 for q,m in P.items()}; W=sum(w.values()); out=[]
    for q,m in P.items():
        z=trimesh.Trimesh(m.vertices,m.faces,process=True); n=len(z.faces); t=max(700,int(budget*w[q]/W))
        if n>t: a,b=fs.simplify(z.vertices.astype(np.float32),z.faces.astype(np.int64),1-t/n,agg=4); z=trimesh.Trimesh(a,b,process=True)
        z.vertices=(z.vertices-c0)*k; out.append([q,z,None])
    # places of the names: points that can be seen from outside, with the direction in which they are seen
    rng=np.random.default_rng(4); vis=[o for o in out if o[0] not in hide]; big=trimesh.util.concatenate([o[1] for o in vis])
    for o in out:
        z=o[1]; me=o[0] not in hide; p,fi=trimesh.sample.sample_surface(z,900,seed=4); n=z.face_normals[fi]; scene=big if me else trimesh.util.concatenate([big,z]); free=~scene.ray.intersects_any(p+n*.06,n); D=[np.array(d,float)/np.linalg.norm(d) for d in((0,.14,-1),(0,.1,1),(-1,.07,0),(1,.07,0),(-.5,.2,-.8),(.5,.2,-.8),(0,1,.1),(0,-1,.1),(.5,.1,.8),(-.5,.1,.8))]; A_=[]
        for d in D:
            w=np.flatnonzero(n@d>.55)
            if len(w)<6: continue
            w=w[~scene.ray.intersects_any(p[w]+n[w]*.06,np.tile(d,(len(w),1)))]
            if len(w)<(32 if id=='cvj' else 6): continue
            g=[w] if id!='vtype' else [w[(np.abs(p[w]-p[w[np.argmin(np.linalg.norm(p[w]-c,axis=1))]])<2.2).all(1)] for c in [m_.vertices.mean(0) for m_ in z.split(only_watertight=False) if len(m_.faces)>60]]
            for w_ in g:
                if len(w_)<3: continue
                t=cKDTree(p[w_]); r=.9 if id!='cvj' else .8; dens=np.array([len(x) for x in t.query_ball_point(p[w_],r)]); j=w_[np.argmax(dens-.02*np.linalg.norm(p[w_]-np.median(p[w_],axis=0),axis=1))]; A_.append(np.r_[p[j]+n[j]*.03,d])
        if not A_: A_=[np.r_[z.vertices[np.argmin(np.linalg.norm(z.vertices-z.vertices.mean(0),axis=1))],0,.14,-1]]
        o[2]=np.array(A_); print(o[0],len(z.faces),len(A_),end=' | ')
    print('scale',k); sdf.pack(id,out,A+'data-les')
if __name__=='__main__':
    import sys; w=sys.argv[1:]
    if not w or 'v' in w:
        import m1,m2,m3
        pack('cvj',m1.build(),110000,('occp','c1p','c2p','pao','tec')); pack('vlig',m2.build(),120000,('cap',)); pack('vtype',m3.build(),130000)
    if not w or 'b' in w:
        import m4,m5
        pack('carpm',m5.carp(),110000); pack('carpl',m4.wrist(),110000,('fr',)); pack('tarsm',m5.tars(),120000); pack('tarsl',m4.foot(),120000)
