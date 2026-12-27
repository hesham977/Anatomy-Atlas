from digit import *
OUT=[]; Ds={(ft,k):Digit(ft,k) for ft in (True,False) for k in range(5)}; pickle.dump(Ds,open('digits.pkl','wb'))
OUT=[]
def add(k,n,m,c): OUT.append((k,n,m[0],m[1],c))
CP,CX,CS,CE='#e9dcc0','#d9b98a','#9fd0e8','#e6d3a8'
if 1:
    for (foot,k),D in Ds.items():
        U=D.ushape(1.0); D.U=U; e=D.ends; j=D.j; nm=(TOE if foot else FIN)[k]; ab=('T' if foot else 'F')+str(k+1); P={}; L=lambda i,x:e[i][0]+(e[i][1]-e[i][0])*x
        if foot and k: P=dict(A1=(j[0]-3.5,j[0]+3),A2=(L(0,.34),L(0,.72)),A3=(j[1]-1.6,j[1]+1.6),A4=(L(1,.42),j[2]+.8)); CR=dict(C1=('A1','A2'),C2=('A2','A3'))
        elif foot: P=dict(A1=(j[0]-5,j[0]+3.5),A2=(L(0,.36),L(0,.68)),A3=(j[1]-2.2,j[1]+2.2)); CR=dict(C1=('A1','A2'),C2=('A2','A3'))
        elif k: P=dict(A1=(j[0]-5,j[0]+4),A2=(L(0,.16),L(0,.62)),A3=(j[1]-1.7,j[1]+1.7),A4=(L(1,.3),L(1,.68)),A5=(j[2]-1.4,j[2]+1.4)); CR=dict(C1=('A2','A3'),C2=('A3','A4'),C3=('A4','A5'))
        else: P=dict(A1=(j[0]-4,j[0]+4),A2=(j[1]-3,j[1]+3)); CR={}
        for a,(q0,q1) in P.items(): add(f'PUL_{ab}_{a}',f'{a} annular pulley of right {nm}',band(D,U,q0,q1,.5 if a in('A2','A4') else .4),CP)
        for a,(x,y) in CR.items():
            q0,q1=P[x][1],P[y][0]; q0+=.3;q1-=.3; g=max(0,(q1-q0-9)/2); q0+=g;q1-=g; add(f'PUL_{ab}_{a}',f'{a} cruciform pulley of right {nm}',join(strip(D,U,q0,q1),strip(D,U,q1,q0)),CX)
        if not foot and k==0:
            # oblique pulley: from the ulnar side proximally to the radial side distally
            i=D.at(j[0]+10); ul=Ds[False,1].C[60]-D.C[i]; s=1 if ul@D.M[i]>0 else -1; U0=U[i]; first=np.sign(U0[0,0]); q0,q1=L(0,.28),L(0,.72); 
            if first!=s: q0,q1=q1,q0
            add('PUL_F1_OB','Oblique pulley of right thumb',strip(D,U,q0,q1,4.2,.5),CP)
        if foot: add(f'SYN_T{k+1}',f'Synovial sheath of right {nm}',sheath(D,j[0]-13,min(L(len(e)-1,.12),D.q[D.ok][-1])),CS)
        if k:
            H=dorsal(D,lambda x:(lambda a:(-a,a))(105 if x<.28 else 26+79*(1-(x-.28)/.72)**1.6),j[0]-3,L(0,.6),.7,follow=.5,m=20)
            Mm=dorsal(D,lambda x:(-24+6*x,24-6*x),L(0,.57),L(1,.1),.75,follow=.8,m=10)
            Lt=[dorsal(D,lambda x,s=s:tuple(sorted((s*(np.interp(x,[0,.25,.55,1],[30,46,42,9])-10),s*(np.interp(x,[0,.25,.55,1],[30,46,42,9])+8)))),L(0,.5),L(1,.72),.55,m=7) for s in(-1,1)]
            Tt=dorsal(D,lambda x:(-19+5*x,19-5*x),L(1,.66),L(2,.12),.55,m=9)
            add(f'EXP_{ab}',f'Extensor expansion of right {nm}',join(H,Mm,*Lt,Tt),CE)
# intermetatarsal bursae: between the heads, above the deep transverse metatarsal ligament
mt=[G(f'Right {o} metatarsal bone') for o in OR]; dt=G if 0 else trimesh.Trimesh(*raw(M['Right deep transverse metatarsal ligament']),process=False)
for a in range(4):
    A,Bm=mt[a],mt[a+1]; Da,Db=Ds[True,a],Ds[True,a+1]; ha=Da.C[Da.at(Da.d[1]-3.5)]; hb=Db.C[Db.at(Db.d[1]-3.5)]; w=norm(hb-ha); t=norm(Da.T[Da.at(Da.d[1])]+Db.T[Db.at(Db.d[1])]); t=norm(t-(t@w)*w); up=np.cross(w,t); up=up*np.sign(up[1])
    c=(ha+hb)/2
    from trimesh.proximity import closest_point as cp
    pa=cp(A,c[None])[0][0]; pb=cp(Bm,c[None])[0][0]; c=(pa+pb)/2; gap=np.linalg.norm((pb-pa)@w); c=c+up*1.5+t*(5 if a in(1,2) else -1); s=trimesh.creation.icosphere(2); v=s.vertices; rw=max(.9,gap/2-.35); L=(8 if a in(1,2) else 6); v=c+np.outer(v[:,0]*rw,w)+np.outer(v[:,1]*3.6,up)+np.outer(v[:,2]*L,t)
    for mm in (A,Bm):                                 # keep off the bone
        q,dd,_=cp(mm,v); ins=trimesh.proximity.signed_distance(mm,v); k=ins>-.25; v[k]+=0; g=(q-v); v=np.where(k[:,None]&(ins>0)[:,None],q+norm(g)*.25,v)
    d2=np.abs((dt.vertices-c)@t)<3; print('bursa',a+1,'gap %.1f'%gap,'lowest %.1f'%((v-c)@up).min(),'ligament top %.1f'%(((dt.vertices[(np.linalg.norm(dt.vertices-c,axis=1)<9)]-c)@up).max() if (np.linalg.norm(dt.vertices-c,axis=1)<9).any() else np.nan))
    add(f'BUR_IM{a+1}',f'Intermetatarsal bursa of right foot, {OR[a]}',(v,s.faces if np.linalg.det(np.c_[w,up,t])>0 else s.faces[:,::-1]),'#9fd0e8')
pickle.dump(OUT,open('digits_out.pkl','wb')); print(len(OUT)); 
for k,n,v,f,c in OUT: assert np.isfinite(v).all(),n
print([(k,len(v)) for k,n,v,f,c in OUT][:12])
