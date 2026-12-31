from vw import *
D=pickle.load(open('fibula.pkl','rb'));O=pickle.load(open('fib_o.pkl','rb'));D['out']=[O[3]];pickle.dump(D,open('fibula.pkl','wb'))
SIDE={'femur':-1,'tibia':-1,'fibula':-1,'radius':-1,'ulna':1,'clavicle':-1,'scapula':-1,'hip':-1,'sacrum':1,'atlas':1,'axis':1,'c4':1,'t5':1}
FJ={'femur':'FJ3365','tibia':'FJ3387','fibula':'FJ3366','radius':'FJ3349','ulna':'FJ3391','clavicle':'FJ3362','scapula':'FJ3384','hip':'FJ3152','sacrum':'FJ3393','atlas':'FJ3176','axis':'FJ3177','c4':'FJ3164','t5':'FJ3174'}
if __name__=='__main__':
  for k in (sys.argv[1:] or S):
    mir=SIDE[k];D,H,Mb,sc,v,f,u,e,_,(R,s,t)=fit(k,mir);T=cKDTree(v);ts=cKDTree(np.array(sc.vertices));SN=np.array(sc.vertex_normals);L=[]
    seen=set()
    DROP=re.compile(r'^(Site of|Nutrient foramen|Third trochanter|Groove for popliteus|Coccygeal|.*coccyx|Sacrococcygeal|Attachment of inter)')
    for x in MK:
        if x['b']!=FJ[k] or x.get('j')==1 or x['t'] in seen or DROP.search(x['t']): continue
        seen.add(x['t']);p=np.array(x['p'])*1000-H['c'];n=np.array(x.get('n') or [0,0,0],float);d,j=T.query(p,k=8);w=1/(d+.5)**2;q=p+(u[j]*w[:,None]).sum(0)/w.sum()
        dd,jj=ts.query(q,k=400);c=np.where((SN[jj]@n)>.3 if np.linalg.norm(n)>.5 else np.ones(len(jj),bool),dd,1e6);b=jj[c.argmin()];L.append([x['t'],np.array(sc.vertices[b]),SN[b] if np.linalg.norm(n)>.5 else n,float(c.min()),x.get('w')])
    # true size and true side
    X=np.array(sc.vertices)/s*[mir,1,1];F=np.array(sc.faces);F=F if mir==1 else F[:,::-1];c=(X.min(0)+X.max(0))/2;X=X-c
    L=[[a,(p/s*[mir,1,1])-c,n*[mir,1,1],d] for a,p,n,d,_ in L]
    pickle.dump(dict(V=X,F=F,L=L,side=mir),open(f'{k}_lm.pkl','wb'));sz=np.ptp(X,axis=0);print(k,'rms',round(e,2),'mm size',np.round(sz),'far',[(l[0],round(l[3],1)) for l in L if l[3]>4])
    P=[(i,l[1],l[2]) for i,l in enumerate(L)]
    vs=['front','back','xneg','xpos'];z=(300,760)
    if k in('sacrum','hip','scapula'): z=(430,520);vs+=['top','below']
    if k in('atlas','axis','c4','t5'): z=(420,380);vs+=['top','below']
    if k=='clavicle': z=(520,260);vs+=['top','below']
    if len(vs)==6: 
        VN=np.array(trimesh.Trimesh(X,F,process=False).vertex_normals);g=[cell(X,F,VN,q,*z,P) for q in vs];M=np.vstack([np.hstack(g[:3]),np.hstack(g[3:])])
    else:
        VN=np.array(trimesh.Trimesh(X,F,process=False).vertex_normals);y=X[:,1];W=[]
        for lo,hi in((y.max()-80,y.max()+1),(y.min()-1,y.min()+80)):
            fk=F[(y[F].min(1)>lo)&(y[F].max(1)<hi)];uq,ix=np.unique(fk,return_inverse=True);W.append(np.hstack([cell(X[uq],ix.reshape(-1,3),VN[uq],q,430,400,P) for q in vs]))
        cv2.imwrite(f'{k}_e.png',np.vstack(W));M=np.hstack([cell(X,F,VN,q,*z,P) for q in vs])
    cv2.imwrite(f'{k}_l.png',M);print('   ',' '.join(f'{i}:{l[0]};' for i,l in enumerate(L)))
