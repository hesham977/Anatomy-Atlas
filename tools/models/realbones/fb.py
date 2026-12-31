from vw import *
k='fibula';H,Mb=base('fibula');z=np.load(U+'fibula.npz');m=trimesh.Trimesh(z['v'].astype(float),z['f'],process=False);Q,NQ=samp(Mb,8000);T=cKDTree(Q)
pca=lambda P:(P.mean(0),np.linalg.svd(P-P.mean(0),full_matrices=False)[2])
cq,vq=pca(Q);it=[(np.array(Mb.vertices),np.array(Mb.faces),None)];O=[]
for mir in(1,-1):
    P,NP=samp(m,5000,1);P=P*[mir,1,1];NP=NP*[mir,1,1];cp,vp=pca(P)
    for up in(1,-1):
        best=None
        ax_q=vq[0]*np.sign(vq[0][1]);ax_p=vp[0]*up
        def fr(a): x=np.cross(a,[.3,.2,.9]);x/=np.linalg.norm(x);return np.array([a,x,np.cross(a,x)])
        FQ,FP=fr(ax_q),fr(ax_p)
        for a in np.arange(0,2*np.pi,np.pi/12):
            X=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);R=FQ.T@X@FP;r=icp(P[::4],NP[::4],Q,NQ,T,R,1.05,cq-1.05*R@cp,20)
            if best is None or r[3]<best[3]: best=r
        r=icp(P,NP,Q,NQ,T,*best[:3],60);O.append((r[3],mir)+r[:3]);V=r[1]*(np.array(m.vertices)*[mir,1,1])@r[0].T+r[2];F=np.array(m.faces);F=F if mir==1 else F[:,::-1];it.append((V,F,None));print(mir,up,round(r[3],2),(r[0]@(ax_p))[1])
pickle.dump(O,open('fib_o.pkl','wb'))
W=[]
for V,F,_ in it:
    VN=np.array(trimesh.Trimesh(V,F,process=False).vertex_normals);y=V[:,1];o=[]
    for lo,hi in((y.max()-75,y.max()+1),(y.min()-1,y.min()+75)):
        fk=F[(y[F].min(1)>lo)&(y[F].max(1)<hi)];u,ix=np.unique(fk,return_inverse=True)
        o.append(np.hstack([cell(V[u],ix.reshape(-1,3),VN[u],v,230,300,sc=3.6) for v in('front','back','xneg','xpos')]))
    W.append(np.hstack(o))
cv2.imwrite('fib.png',np.vstack(W))
