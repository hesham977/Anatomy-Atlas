# axis of the vertebral canal and position of every exit foramen, both bodies -> spine.pkl
import pickle,numpy as np,cv2,trimesh,re
from scipy import ndimage as nd
from canal import load,mesh,level
tr=pickle.load(open('track.pkl','rb')); out={}
def resample(P,ds=.001):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.arange(0,d[-1],ds); return np.c_[[np.interp(s,d,P[:,i]) for i in range(3)]].T
for body in('male','female'):
    ys,P,VB=tr[body]; C=np.c_[P[:,0],ys,P[:,1]][::-1]          # from above downwards
    if body=='male':
        C=C[C[:,1]>.9955]; low=np.array([[-.0008,.9925,-.0545],[-.0008,.9745,-.069],[-.0008,.952,-.086],[-.0008,.931,-.0975],[-.0008,.912,-.1015],[-.0008,.893,-.099],[-.0008,.878,-.0945]]); C=np.vstack([C,low])
    C=resample(C); C=nd.gaussian_filter1d(C,7,axis=0,mode='nearest'); C=resample(C)
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; A=np.cross(T,[1,0,0]); A/=np.linalg.norm(A,axis=1)[:,None]; A*=np.sign(A[:,2:3]) ; s=np.arange(len(C))*.001
    M,buf=load(body,'skeletal'); B=[]
    for p in M['parts']:
        if p['s']=='skeletal' and (level(p['n']) or re.search('^Intervertebral disc|^Coccyx',p['n'])): v,f=mesh(p,buf); B.append((level(p['n']),trimesh.Trimesh(v,f)))
    ctr={L:(VB[L][1]+VB[L][2])/2 for L in VB}; lev=sorted(L for L in VB if L<25)
    def body_s(L):    # level of the middle of the vertebral body along the canal
        t=[t for l,t in B if l==L][0]; v=t.vertices; c=C[np.abs(C[:,1]-ctr[L][1]).argmin()]; q=v[(np.abs(v[:,0]-c[0])<.004)&(v[:,2]>c[2]+.006)]; m=(q.min(0)+q.max(0))/2
        return s[np.linalg.norm(C[:,1:]-m[1:]-0,axis=1).argmin()] if len(q) else s[np.abs(C[:,1]-ctr[L][1]).argmin()]
    # project the body centre on the canal along the normal
    def proj(L):
        t=[t for l,t in B if l==L][0]; v=t.vertices; c=C[np.abs(C[:,1]-ctr[L][1]).argmin()]; q=v[(np.abs(v[:,0]-c[0])<.004)&(v[:,2]>c[2]+.006)]; m=(q.min(0)+q.max(0))/2 if len(q) else ctr[L]
        d=((m-C)*T).sum(1); r=np.linalg.norm(m-C,axis=1); r[np.abs(d)>.002]=9; return s[r.argmin()]
    vs={L:proj(L) for L in lev}
    R=4000
    def exit_(a,b,name):
        s0=(vs[a]+vs[b])/2; i=int(round(s0*1000)); c=C[i]; res=[]
        for sg in(-1,1):
            best=None
            for off in (.012,.014,.016,.018):
                H=np.zeros((200,200),np.uint8); X=c[0]+sg*off
                for l,t in B:
                    if not(t.bounds[0][0]<X<t.bounds[1][0]) or t.bounds[1][1]<c[1]-.03 or t.bounds[0][1]>c[1]+.03: continue
                    sec=t.section(plane_origin=[X,0,0],plane_normal=[1,0,0])
                    if sec is None: continue
                    q=np.zeros_like(H); cv2.fillPoly(q,[np.round(np.c_[(e[:,2]-c[2])*R+100,(e[:,1]-c[1])*R+100]).astype(np.int32) for e in sec.discrete if len(e)>3],1); H|=q
                d=nd.distance_transform_edt(H==0)/R; yy,xx=np.mgrid[0:200,0:200]; dy=(yy-100)/R; dz=(xx-100)/R; aa=dy*A[i][1]+dz*A[i][2]; tt=dy*T[i][1]+dz*T[i][2]
                sc=np.minimum(d,.0045)-.12*np.abs(tt)-.10*np.abs(aa-.004); sc[(np.abs(tt)>.013)|(aa<-.006)|(aa>.013)]=-9; j=np.unravel_index(sc.argmax(),sc.shape)
                k=(sc[j],off,np.array([X,c[1]+dy[j],c[2]+dz[j]]),d[j]); best=k if best is None or k[0]>best[0]+.0004 else best
            res.append(best)
        print(body,name,'free radius mm',[round(r[3]*1000,1) for r in res],'x',[round(r[1]*1000) for r in res],'dT mm',[round(float((r[2]-c)@T[i])*1000,1) for r in res],'dA',[round(float((r[2]-c)@A[i])*1000,1) for r in res]); return [r[2] for r in res]
    ex={}; nm=['C%d'%k for k in range(1,9)]+['T%d'%k for k in range(1,13)]+['L%d'%k for k in range(1,6)]
    i=int(round((vs[1]-.009)*1000)); i=max(i,2); ex['C1']=[C[i]+[sg*.014,0,0]+A[i]*-.001 for sg in(-1,1)]
    for k in range(2,25): ex[nm[k-1]]=exit_(k-1,k,nm[k-1])
    if 24.5 in vs: ex['L5']=exit_(24,24.5,'L5')
    # sacrum: holes seen from in front
    sac=[t for l,t in B if l==25][0]; v=sac.vertices; top=s[np.abs(C-np.array([C[0][0],v[:,1].max()-.012,0])).argmin(0)[1]]
    sa=[k for k in range(len(C)) if C[k][1]<VB[25][2][1]-(.010 if body=='male' else .004)]; out[body]=dict(C=C,T=T,A=A,s=s,vs=vs,ex=ex,VB=VB); 
    # frontal projection for a look at the sacral foramina
    a=A[sa[len(sa)//3]]; u=np.cross(a,[1,0,0]); c=C[sa[len(sa)//3]]; Q=np.c_[(v[:,0]-c[0])*R+320,((v-c)@u)*R*np.sign(u[1])*-1+300].astype(np.int32)
    im=np.zeros((640,640),np.uint8); nn=sac.face_normals@a
    for f in sac.faces: cv2.fillConvexPoly(im,Q[f],110)
    n2=np.abs(nn)
    for k in sa[::10]: q=C[k]; p=(int((q[0]-c[0])*R+320),int(((q-c)@u)*R*np.sign(u[1])*-1+300)); cv2.circle(im,p,3,255,-1); cv2.putText(im,str(k),(p[0]+6,p[1]),0,.5,255,1)
    cv2.imwrite(f'sac_{body}.png',im); out[body]['sac']=(c,u*np.sign(u[1])*-1,a)
pickle.dump(out,open('spine.pkl','wb'))
