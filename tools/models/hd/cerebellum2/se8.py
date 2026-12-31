import sys;sys.path.insert(0,'/tmp/w99');import numpy as np,trimesh,fast_simplification as fs,json;from scipy.spatial import cKDTree;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components,minimum_spanning_tree,dijkstra;from scipy.ndimage import gaussian_filter1d
import scipy.ndimage as nd;from skimage.measure import marching_cubes;from pk import *
z=np.load('ser/s2.npz');V,F,n,A,lab,B=[z[k] for k in ('V','F','n','A','lab','B')]
v,f=fs.simplify(V.astype('f4'),F.astype('i8'),1-900000/len(F),agg=7);print('s1',len(f));v,f=fs.simplify(v,f,1-520000/len(f),agg=7);T=cKDTree(V);d,i=T.query(v,workers=2);Nn=n[i];Av=A[i];print(len(v),len(f),d.mean())
fc=v[f].mean(1);fl=lab[T.query(fc,workers=2)[1]]
CL={'f_pri':((1,2),(3,)),'f_psu':((3,),(4,)),'f_hor':((4,),(5,)),'f_pre':((5,6),(7,8)),'f_sec':((7,8),(9,)),'f_pla':((4,5,6,7,8,9),(10,))}
cr=np.where(A>.35)[0];C=cKDTree(V[cr]);X=[]
for k,(a_,b_) in CL.items():
    q1=np.where(np.isin(B,a_)&(A>.3))[0];q2=np.where(np.isin(B,b_)&(A>.3))[0];d_,j_=cKDTree(V[q2]).query(V[q1],distance_upper_bound=3.2 if k=='f_hor' else 2.4,workers=2);ok=j_<len(q2);p=(V[q1[ok]]+V[q2[j_[ok]]])/2;d2=cKDTree(V[q1]).query(V[q2[j_[ok]]])[0];p=p[d_[ok]<d2+.35]
    kk=np.unique(np.round(p/.5).astype(int),axis=0,return_index=True)[1];p=p[kk];out=[]
    for x in p:
        j=cr[C.query_ball_point(x,3.4)]
        if len(j)<12: continue
        nh=n[j].mean(0);l=np.linalg.norm(nh)
        if l<.35: continue
        nh/=l;w=V[j]-x;h=w@nh;s=np.linalg.norm(w-h[:,None]*nh,axis=1)<1.7
        if s.sum()<5: continue
        t=np.percentile(h[s],70);out.append(np.r_[x+nh*min(max(t-.25,-1),4),nh])
    P=np.array(out);D=cKDTree(P[:,:3]);pr=D.query_pairs(2.4,output_type='ndarray');w=np.linalg.norm(P[pr[:,0],:3]-P[pr[:,1],:3],axis=1)**2+1e-3;G=coo_matrix((w,(pr[:,0],pr[:,1])),shape=(len(P),)*2).tocsr();nc,cl=connected_components(G,directed=False);tv=[];tf=[];o=0;ln=0
    for c in range(nc):
        ii=np.where(cl==c)[0]
        if len(ii)<14: continue
        g=G[ii][:,ii];d0=dijkstra(g,directed=False,indices=0);s=d0.argmax();d1,pp=dijkstra(g,directed=False,indices=s,return_predecessors=True);e=d1.argmax();path=[e]
        while path[-1]!=s: path.append(pp[path[-1]])
        c_=P[ii][path];
        L=np.linalg.norm(np.diff(c_[:,:3],axis=0),axis=1).sum()
        if L<9: continue
        t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c_[:,:3],axis=0),axis=1))];u=np.arange(0,t[-1],.6);c_=np.c_[[np.interp(u,t,c_[:,j]) for j in range(6)]].T;c_=gaussian_filter1d(c_,2.2,axis=0,mode='nearest');ln+=L
        tg=np.gradient(c_[:,:3],axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-9;up=c_[:,3:]-tg*(c_[:,3:]*tg).sum(1)[:,None];up/=np.linalg.norm(up,axis=1)[:,None]+1e-9;sd=np.cross(tg,up);an=np.arange(8)*np.pi/4;R=.36
        ring=(c_[:,None,:3]+R*(np.cos(an)[None,:,None]*sd[:,None]+np.sin(an)[None,:,None]*up[:,None])).reshape(-1,3);m_=len(c_);J=np.arange(8);ff=np.concatenate([np.r_[np.c_[i*8+J,i*8+(J+1)%8,i*8+8+J],np.c_[i*8+(J+1)%8,i*8+8+(J+1)%8,i*8+8+J]] for i in range(m_-1)]);tv.append(ring);tf.append(ff+o);o+=len(ring)
    vv=np.vstack(tv);ff=np.vstack(tf);mm=trimesh.Trimesh(vv,ff,process=False);X.append((k,vv,ff,np.array(mm.vertex_normals),None));print(k,round(ln),len(ff))
# a dark core closes the bottoms of the grooves
h=.6;lo=V.min(0)-3;g=np.ceil((np.ptp(V,0)+6)/h).astype(int);im=np.zeros(g,bool);q=((V-lo)/h).astype(int);im[q[:,0],q[:,1],q[:,2]]=1;im=nd.binary_closing(np.pad(im,8),iterations=6);im=nd.binary_fill_holes(im);dt=nd.distance_transform_edt(im)*h;cv,cf,_,_=marching_cubes(nd.gaussian_filter(dt,1.),3.4);cv=cv*h+lo-8*h;cv,cf=fs.simplify(cv.astype('f4'),cf.astype('i8'),1-9000/len(cf));cm=trimesh.Trimesh(cv,cf,process=False)
if cm.volume<0: cm.invert()
P=[]
for k in ['ling','cen','culm','l14','l5','decl','l6','cr1','fotu','cr2','l7b','l8a','l8b','pyr','ton','uvu','nod','floc','ped']:
    ff=f[fl==k];u,ix=np.unique(ff,return_inverse=True);P.append((k,v[u],ix.reshape(-1,3),Nn[u],Av[u]))
P=X+P+[('core',np.array(cm.vertices),np.array(cm.faces),np.array(cm.vertex_normals),np.zeros(len(cm.vertices))+.1)]
al=np.vstack([p[1] for p in P[6:-1]]);lo,hi=al.min(0),al.max(0);c=(lo+hi)/2;s=28/(hi-lo).max();rot=lambda q:np.c_[-q[:,0],q[:,2],q[:,1]]
P=[(k,rot((vv-c)*s),ff,rot(nn),aa) for k,vv,ff,nn,aa in P]
t=trimesh.Trimesh(P[12][1],P[12][2],process=False);print('orient',(t.face_normals*P[12][3][P[12][2][:,0]]).sum(1).mean())
VW=[(180,12),(180,84),(0,2),(0,-80),(90,8),(-90,8),(180,-30),(180,45)]
at=anchors(P[:-1],VW);print({k:len(a) for k,a in at.items()})
pack('/home/claude/n1/ana/data-les/model-cbreal.bin.gz',P,at)
