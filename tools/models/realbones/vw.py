from nr import *
import numba as nb,cv2
@nb.njit(fastmath=True)
def ras(P,F,N,W,H):
    Z=np.full((H,W),1e9);I=np.full((H,W),255.);
    for t in range(len(F)):
        a,b,c=F[t];ax,ay,az=P[a];bx,by,bz=P[b];cx,cy,cz=P[c];A=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax)
        if abs(A)<1e-9: continue
        for y in range(max(0,int(min(ay,by,cy))),min(H-1,int(max(ay,by,cy))+1)+1):
            for x in range(max(0,int(min(ax,bx,cx))),min(W-1,int(max(ax,bx,cx))+1)+1):
                u=((bx-x)*(cy-y)-(by-y)*(cx-x))/A;v=((cx-x)*(ay-y)-(cy-y)*(ax-x))/A;w=1-u-v
                if u<-1e-6 or v<-1e-6 or w<-1e-6: continue
                z=u*az+v*bz+w*cz
                if z<Z[y,x]: Z[y,x]=z;I[y,x]=u*N[a]+v*N[b]+w*N[c]
    return Z,I
DIR={'front':(0,0,1),'back':(0,0,-1),'xneg':(-1,0,0),'xpos':(1,0,0),'top':(0,1,0),'below':(0,-1,0),'obl':(.5646,0,.8253)}
def cell(V,F,VN,v,W,H,P=None,sc=None):
    d=np.array(DIR[v],float);up=np.array((0,1,0) if abs(d[1])<.5 else ((0,0,-1) if d[1]>0 else (0,0,1)),float);r=np.cross(up,d)
    x,y,z=V@r,-(V@up),-(V@d);lo=np.array([x.min(),y.min()]);hi=np.array([x.max(),y.max()]);s=sc or min((W-30)/(hi[0]-lo[0]),(H-30)/(hi[1]-lo[1]));c=(lo+hi)/2
    p=np.stack([(x-c[0])*s+W/2,(y-c[1])*s+H/2,z],1);L=d*.75+up*.45-r*.5;L/=np.linalg.norm(L);sh=np.clip(VN@L,0,1)*.8*255+30
    Z,I=ras(p,F.astype(np.int64),sh,W,H);M=cv2.cvtColor(np.clip(I,0,255).astype('u1'),cv2.COLOR_GRAY2BGR);M[Z<1e8]=(M[Z<1e8]*[.82,.94,1.]).astype('u1')
    if P is not None:
        for i,q,n in P:
            a=np.array([q@r,-(q@up)]);a=(a-c)*s+[W/2,H/2];zz=-(q@d);X_,Y_=int(a[0]),int(a[1])
            if not(0<=X_<W and 0<=Y_<H): continue
            vis=Z[max(0,Y_-1):Y_+2,max(0,X_-1):X_+2].min()>zz-2.5
            if vis: cv2.circle(M,(X_,Y_),3,(0,0,230),-1);cv2.putText(M,str(i),(X_+4,Y_-3),0,.42,(200,40,0),1,cv2.LINE_AA)
    cv2.putText(M,v,(4,14),0,.45,(0,0,0),1);return M
def shot(items,views,out,size=(420,560)):
    R=[]
    for V,F,P in items:
        VN=np.array(trimesh.Trimesh(V,F,process=False).vertex_normals);R.append(np.hstack([cell(V,F,VN,v,*size,P) for v in views]))
    cv2.imwrite(out,np.vstack(R))
def scan(k,mir):
    D=pickle.load(open(f'{k}.pkl','rb'));_,_,R,s,t=[x for x in D['out'] if x[1]==mir][0];V,F=D['comp'];X=s*(V*[mir,1,1])@R.T+t;return X,(F if mir==1 else F[:,::-1])
if __name__=='__main__':
    for k,z in(('fibula',(230,620)),('clavicle',(460,240))):
        _,Mb=base(S[k][0]);it=[(np.array(Mb.vertices),np.array(Mb.faces),None)]+[scan(k,m)+(None,) for m in(1,-1)]
        shot(it,['front','back','xneg','xpos','top','below'][:4 if k=='fibula' else 6],f'{k}_c.png',z)
