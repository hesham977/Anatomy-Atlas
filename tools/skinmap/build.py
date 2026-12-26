import sys,json,numpy as np,trimesh,cv2,re,colorsys; sys.path[:0]=['/home/claude/w/Anatomy-Atlas/tools/skinmap','/home/claude/dm']
from maps import *; from rd import render
D='/home/claude/dm/'
def bones(sx):
    d=D+('f/' if sx=='f' else ''); O=['First','Second','Third','Fourth','Fifth','Sixth','Seventh','Eighth','Ninth','Tenth','Eleventh','Twelfth']; B={}
    for i,n,s,_,_ in json.load(open(d+'ix.json')):
        if s=='integumentary' or re.search('disc|Nucleus|enthesis|ligament|epicondyl|perichond|cartilage of|tooth|menisc|condyle|Intercondylar',n,re.I): continue
        v=np.fromfile(d+i+'.v',np.float32).reshape(-1,3).astype(float)
        if len(v)==0: continue
        q=re.match(r'(Cervical|Thoracic|Lumbar) vertebra [CTL]?(\d+)',n)
        if q: n=f'{O[int(q[2])-1]} {q[1].lower()} vertebra'
        q=re.match(r'(Left|Right) (ilium|ischium|pubis)',n)
        if q: n=q[1]+' hip bone'
        B[n]=np.vstack([B[n],v]) if n in B else v
    if 'Body of sternum' not in B and 'Sternum' in B: B['Body of sternum']=B['Sternum']
    if not any('iphoid' in n for n in B): v=B['Sternum']; B['Xiphoid process']=v[v[:,1]<v[:,1].min()+.02]
    return B
def side(V): P=V.copy(); P[:,0]=np.abs(P[:,0]); return P
def labels(Bd,m):
    P=side(m.triangles_center); N=m.face_normals.copy(); N[m.triangles_center[:,0]<0,0]*=-1; return Bd.dermatome(P,N),Bd.nerve(P,N)
def clean(m,L,n=70):     # small islands take the name of what surrounds them
    a=m.face_adjacency
    for _ in range(3):
        same=L[a[:,0]]==L[a[:,1]]; g=trimesh.graph.connected_component_labels(a[same],node_count=len(L)); A=np.bincount(g,m.area_faces); sm_=A[g]<n*1e-6; e=a[~same]; 
        for u,v in e:
            if sm_[u] and not sm_[v]: L[g==g[u]]=L[v]; sm_[g==g[u]]=False
            elif sm_[v] and not sm_[u]: L[g==g[v]]=L[u]; sm_[g==g[v]]=False
    return L
def cut(V,Nv,F,carry,fn):
    L=fn(V,Nv); U,Li=np.unique(L,return_inverse=True); f=Li[F]; mix=(f[:,0]!=f[:,1])|(f[:,1]!=f[:,2]); M=F[mix]; fm=f[mix]
    e=np.sort(np.vstack([M[:,[0,1]],M[:,[1,2]],M[:,[2,0]]]),1); e=np.unique(e,axis=0); e=e[Li[e[:,0]]!=Li[e[:,1]]]
    A,B,NA,NB=V[e[:,0]].copy(),V[e[:,1]].copy(),Nv[e[:,0]],Nv[e[:,1]]; la=L[e[:,0]]; lo=np.zeros(len(e)); hi=np.ones(len(e))
    for _ in range(9):
        t=(lo+hi)/2; q=fn(A+(B-A)*t[:,None],NA+(NB-NA)*t[:,None])==la; lo=np.where(q,t,lo); hi=np.where(q,hi,t)
    t=(lo+hi)/2; t=np.clip(t,.04,.96); X=A+(B-A)*t[:,None]; NX=NA+(NB-NA)*t[:,None]; n0=len(V); ix={(int(u),int(v)):n0+i for i,(u,v) in enumerate(e)}; V2=[X]; N2=[NX]; nv=n0+len(e); out=[];lab=[];car=[]; P=lambda u,v: ix[(u,v) if u<v else (v,u)]; cc=[c[mix] for c in carry]; extra=[];en=[]
    for j,(T,q) in enumerate(zip(M.tolist(),fm.tolist())):
        if len(set(q))==2:
            k=next(i for i in range(3) if q[i]!=q[(i+1)%3] and q[i]!=q[(i+2)%3]); a,b,c=T[k],T[(k+1)%3],T[(k+2)%3]; p,r=P(a,b),P(a,c); out+=[(a,p,r),(p,b,c),(p,c,r)]; lab+=[q[k],q[(k+1)%3],q[(k+1)%3]]; car+=[j]*3
        else:
            a,b,c=T; p,r,s_=P(a,b),P(b,c),P(c,a); o=nv+len(extra); extra.append((V2[0][p-n0]+V2[0][r-n0]+V2[0][s_-n0])/3); en.append(N2[0][p-n0]); out+=[(a,p,o),(a,o,s_),(b,r,o),(b,o,p),(c,s_,o),(c,o,r)]; lab+=[q[0],q[0],q[1],q[1],q[2],q[2]]; car+=[j]*6
    V=np.vstack([V,X]+([np.array(extra)] if extra else [])); N=np.vstack([Nv,NX]+([np.array(en)] if en else [])); car=np.array(car); F2=np.vstack([F[~mix],np.array(out)]); L2=np.r_[f[~mix][:,0],np.array(lab)]; C2=[np.r_[c[~mix],q[car]] for c,q in zip(carry,cc)]
    return V,N,F2,C2+[U[L2]]
DL=['V1','V2','V3','C2','C3','C4','C5','C6','C7','C8']+[f'T{i}' for i in range(1,13)]+['L1','L2','L3','L4','L5','S1','S2','S3','S4','S5']
NL=['V1','V2','V3','goc','loc','gau','tcn','scl','prc','prt','icn','icl','ihl','iha','iig','gfn','scn','mcl','pud','axi','ilc','pca','icb','mca','lcf','mcf','pcf','rad','med','uln','lct','fem','obt','pct','sap','lsu','msu','sfn','sur','dfn','mpl','lpl','cal']
def pack(sx,m,d,n):
    """skinmap file: u32 header length, JSON, then streams. Patches (one dermatome and one nerve) own their vertices; order of vertices = order of first use."""
    import gzip
    V,F=np.array(m.vertices),np.array(m.faces); mm=trimesh.Trimesh(V,F,process=False); N=np.nan_to_num(np.array(mm.vertex_normals)); e=mm.edges_unique
    for _ in range(2): A=N.copy(); np.add.at(A,e[:,0],N[e[:,1]]*.5); np.add.at(A,e[:,1],N[e[:,0]]*.5); N=A/np.maximum(np.linalg.norm(A,axis=1,keepdims=True),1e-6)
    lo=V.min(0); hi=V.max(0); Q=np.round((V-lo)/(hi-lo)*16383).astype(np.int32); Nq=np.round(N*127).astype(np.int32)
    di=np.array([DL.index(x) for x in d]); ni=np.array([NL.index(x) for x in n]); sd=(V[F].mean(1)[:,0]>0).astype(int); key=di*200+ni*2+sd; groups=[]; pos=[];nor=[];ib=bytearray(); nv=0
    o=np.lexsort((np.arange(len(F)),key)); K=key[o]; cuts=np.r_[0,np.where(np.diff(K))[0]+1,len(K)]
    for a,b in zip(cuts,cuts[1:]):
        f=F[o[a:b]]; mp={}; nxt=0; k=int(K[a])
        for t in f.tolist():
            for v in t:
                j=mp.get(v)
                if j is None: mp[v]=nxt; pos.append(Q[v]); nor.append(Nq[v]); nxt+=1; c=0
                else: c=nxt-j
                while c>127: ib.append((c&127)|128); c>>=7
                ib.append(c)
        groups.append([k//200,(k%200)//2,k%2,nxt,len(f)]); nv+=nxt
    P=np.array(pos); Nn=np.array(nor); z=lambda A: (lambda D:((D<<1)^(D>>31)))(np.diff(A,axis=0,prepend=0).astype(np.int32)); zp=z(P); zn=z(Nn); S=[(zp&255).astype(np.uint8).T.tobytes(),(zp>>8).astype(np.uint8).T.tobytes(),(zn&255).astype(np.uint8).T.tobytes(),(zn>>8).astype(np.uint8).T.tobytes(),bytes(ib)]
    H=json.dumps({'d':DL,'n':NL,'lo':lo.round(6).tolist(),'hi':hi.round(6).tolist(),'nv':nv,'nt':len(F),'g':groups},separators=(',',':')).encode(); H+=b' '*(-len(H)%4); R=len(H).to_bytes(4,'little')+H+b''.join(S); out='/home/claude/w/Anatomy-Atlas/data-les/skinmap-'+sx+'.bin.gz'; open(out,'wb').write(gzip.compress(R,9,mtime=0)); import os; print(out,nv,len(F),len(groups),os.path.getsize(out))
def run(sx):
    m=trimesh.load((D+'f/' if sx=='f' else D)+'outer.ply',process=True); m.merge_vertices(digits_vertex=6); trimesh.repair.fill_holes(m); print('open edges',len(m.edges_sorted[trimesh.grouping.group_rows(m.edges_sorted,require_count=1)])); Bd=Body(bones(sx),np.array(m.vertices),sx); V,F=trimesh.remesh.subdivide_to_size(m.vertices,m.faces,.010); m=trimesh.Trimesh(V,F,process=True); N=np.array(m.vertex_normals); print(len(m.faces))
    def w(g):
        def h(P,Nn): Q=side(P); M=Nn/np.maximum(np.linalg.norm(Nn,axis=1,keepdims=True),1e-9); M[P[:,0]<0,0]*=-1; return g(Q,M)
        return h
    V,N,F,C=cut(np.array(m.vertices),N,np.array(m.faces),[],w(Bd.dermatome)); V,N,F,C=cut(V,N,F,C,w(Bd.nerve)); m=trimesh.Trimesh(V,F,process=False); print(len(F)); return Bd,m,clean(m,C[0]),clean(m,C[1])
if __name__=='__main__':
    sx=sys.argv[1]; Bd,m,d,n=run(sx); np.savez(D+sx+'_map.npz',d=d,n=n,V=m.vertices,F=m.faces); pack(sx,m,d,n)
    for nm,L in (('d',d),('n',n)):
        U=sorted(set(L)); C=np.array([[int(255*v) for v in colorsys.hls_to_rgb((i*.381966)%1,.62,.65)] for i in range(len(U))],float); c=C[[U.index(q) for q in L]]; print(nm,len(U),[u for u in U]); cv2.imwrite(f'/tmp/{nm}{sx}.jpg',np.hstack([render(m,c,v,900) for v in 'fbl']))
