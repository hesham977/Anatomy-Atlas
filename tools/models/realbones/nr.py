# smooth non-rigid step: the atlas bone is bent onto the scan, its named points go with it
from reg import *
import scipy.sparse as sp,scipy.sparse.linalg as sl
def fit(k,mir):
    D=pickle.load(open(f'{k}.pkl','rb'));o=[x for x in D['out'] if x[1]==mir][0];_,_,R,s,t=o;V,F=D['comp'];X=(s*(V*[mir,1,1])@R.T+t);F=F if mir==1 else F[:,::-1]
    sc=trimesh.Trimesh(X,F,process=False);H,Mb=base(S[k][0]);Q,NQ=samp(sc,60000);T=cKDTree(Q)
    import fast_simplification as fs
    v,f=fs.simplify(np.array(Mb.vertices,'f4'),np.array(Mb.faces,'i4'),target_count=9000);m=trimesh.Trimesh(v,f,process=True);v=np.array(m.vertices);f=np.array(m.faces);n=len(v);E=m.edges_unique;L=np.linalg.norm(v[E[:,0]]-v[E[:,1]],axis=1).mean()
    # deformation graph by laplacian of displacements
    W=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n));W=W+W.T;Lp=sp.diags(np.asarray(W.sum(1)).ravel())-W;Lp=sp.diags(1/np.maximum(np.asarray(W.sum(1)).ravel(),1))@Lp
    u=np.zeros((n,3))
    for w in (400,200,100,60,40,25,15,10,8,8,8):
        for _ in range(3):
            Y=v+u;NY=np.array(trimesh.Trimesh(Y,f,process=False).vertex_normals);d,j=T.query(Y+0,k=6,workers=4);c=(NQ[j]*NY[:,None]).sum(2);d2=np.where(c>.45,d,1e6);b=d2.argmin(1);dd=d2[np.arange(n),b];q=Q[j[np.arange(n),b]];lim=max(3.,np.quantile(dd[dd<1e5],.93)) if (dd<1e5).any() else 1;ok=(dd<lim).astype(float)
            A=sp.diags(ok)+w*(Lp.T@Lp)+1e-4*sp.eye(n);lu=sl.splu(A.tocsc());u=lu.solve(ok[:,None]*(q-v)+1e-4*u)
    Y=v+u;d,_=T.query(Y);return D,H,Mb,sc,v,f,u,np.sqrt((d**2).mean()),np.linalg.norm(Lp@u,axis=1).mean(),(R,s,t)
if __name__=='__main__':
    for k in S:
        r=[]
        for mir in(1,-1): x=fit(k,mir);r.append((mir,round(x[7],3),round(x[8]*100,3),round(np.linalg.norm(x[6],axis=1).mean(),2)))
        print(k,r,flush=True)
