import sys,json; sys.path.insert(0,'/home/claude/lm')
from lm import *
W='/home/claude/w/Anatomy-Atlas/'
XF=json.load(open('/home/claude/att/idxf.json')); fi={x['id']:x for x in XF}; mi={x['n']:x for x in X if x['s']=='skeletal'}
rf=lambda x:(np.fromfile(f'/home/claude/att/rawf/{x["i"]}.v','<f4').reshape(-1,3).astype(float),np.fromfile(f'/home/claude/att/rawf/{x["i"]}.f','<u4').reshape(-1,3).astype(int))
MAP={'Atlas':['VH_F_cervical_vertebra_1'],'Axis':['VH_F_cervical_vertebra_2'],'Fourth cervical vertebra':['VH_F_cervical_vertebra_4'],'Seventh cervical vertebra (vertebra prominens)':['VH_F_cervical_vertebra_7'],'First thoracic vertebra':['VH_F_thoracic_vertebra_1'],'Eighth thoracic vertebra':['VH_F_thoracic_vertebra_8'],'Twelfth thoracic vertebra':['VH_F_thoracic_vertebra_12'],'Third lumbar vertebra':['VH_F_lumbar_vertebra_3'],'Sacrum and coccyx':['VH_F_sacrum','VH_F_coccyx'],'Body of sternum':['VH_F_sternum'],'Manubrium of sternum':['VH_F_manubrium'],'Right hip bone':['VH_F_ilium_compact_bone_R','VH_F_ischium_compact_bone_R','VH_F_pubis_compact_bone_R'],'Right femur':['VH_F_femur_R'],'Right tibia':['VH_F_tibia_R'],'Right patella':['VH_F_patella_R'],'Cricoid cartilage':['VH_F_cricoid_cartilage']}
_t={}
def rbf_icp(A,B):
    """A (male points) onto B (female points): similarity by ICP from several starts, then affine, then a smooth local fit"""
    ca,cb=A.mean(0),B.mean(0); s=np.sqrt(((B-cb)**2).sum()/((A-ca)**2).sum()); kt=cKDTree(B); best=None
    from scipy.spatial.transform import Rotation as Ro
    for ax in (0,-25,25):
        for az in (0,):
            M=Ro.from_euler('x',ax,degrees=True).as_matrix()*s; t=cb-M@ca
            for it in range(60):
                P=A@M.T+t; d,j=kt.query(P); Q=B[j]; k=d<np.quantile(d,.9); a,b=P[k],Q[k]; ma,mb=a.mean(0),b.mean(0); U,S,Vt=np.linalg.svd((a-ma).T@(b-mb)); R_=(Vt.T*[1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T; sc=S.sum()/((a-ma)**2).sum() if it<40 else 1; sc=np.clip(sc,.97,1.03); M=sc*R_@M; t=mb-sc*R_@(ma-t) if False else mb+sc*R_@(t-ma)
            e=np.mean(kt.query(A@M.T+t)[0])+np.mean(cKDTree(A@M.T+t).query(B)[0])
            if best is None or e<best[0]: best=(e,M,t)
    e,M,t=best; P=A@M.T+t; H=np.c_[P,np.ones(len(P))]
    for it in range(25):
        q=H@np.linalg.lstsq(H,P,rcond=None)[0] if it==0 else P; d,j=kt.query(P); k=d<np.quantile(d,.92); T=np.linalg.lstsq(np.c_[P[k],np.ones(k.sum())],B[j[k]],rcond=None)[0]; P=np.c_[P,np.ones(len(P))]@T
    # local: smoothed displacement to the nearest point (both ways)
    for sg in (12,8,5,3.5):
        for _ in range(4):
            d,j=kt.query(P); D1=B[j]-P; ta=cKDTree(P); nb_=ta.query(P,k=40); w=np.exp(-(nb_[0]/sg)**2/2); P=P+.8*(D1[nb_[1]]*w[...,None]).sum(1)/w.sum(1)[:,None]
    return P,e
def mapper(n):
    if n in _t: return _t[n]
    v,f=raw(mi[n]); m=trimesh.Trimesh(v,f,process=False)
    h=fi.get('H_'+mi[n]['id'])
    if h: 
        w,_=rf(h); _t[n]=('same',v,w,[(h['id'],trimesh.Trimesh(*rf(h),process=False))]); return _t[n]
    L=[(i,trimesh.Trimesh(*rf(fi[i]),process=False)) for i in MAP[n]]; A=m.sample(9000,seed=1); B=np.vstack([x.sample(int(9000*x.area/sum(y.area for _,y in L)),seed=2) for _,x in L])
    P,e=rbf_icp(A,B); _t[n]=('icp',A,P,L); print(n,'fit %.2f'%np.mean(cKDTree(B).query(P)[0]),'similarity %.2f'%e); return _t[n]
def fem(n,P):
    k,A,B,L=mapper(n); d,j=cKDTree(A).query(P,k=4 if k=='same' else 12); w=1/(d+.05); q=P+((B[j]-A[j])*w[:,None]).sum(0)/w.sum(); best=None
    for i,m in L:
        c,dd,t=trimesh.proximity.closest_point(m,q[None])
        if best is None or dd[0]<best[0]: best=(dd[0],i,c[0],np.array(m.face_normals[t[0]]))
    return best
if __name__=='__main__':
    f=json.load(open(W+'data-les/marks-female.json')); F={}
    for x in f: F.setdefault((x['t'],x['b']),np.array(x['p'])*1000)
    for n in MAP:
        for t,P in old(n):
            d,i,c,u=fem(n,P); r=F.get((t,i))
            if r is not None and np.linalg.norm(r-c)>6: print('  ',n,t,'%.1f'%np.linalg.norm(r-c))
