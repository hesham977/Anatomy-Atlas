"""circulation: vessels of the male model in five circuits, every corner with its way along the vessels from the heart (or, for the portal vein, from the liver)"""
import sys,re; sys.path[:0]=['/home/claude/fine','/home/claude/w/Anatomy-Atlas/tools/models']
from jn import *; import sdf, fast_simplification as fs, json, gzip
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra, connected_components
B=BB['m']; X=[x for x in B.X if x['s'] in('arterial','venous','venous_z','arterial_z','cardiac')]
LU=r'pulmonary (trunk|artery)|(segmental|lingular|lobe).*artery$|branch of (lateral|medial) segmental artery'; LV=r'pulmonary vein|(segmental|lingular).*vein$'
liver=r'hepat|portal'
def g(x):
    if re.match('Hepatovenous segment',x['n']): return None
    n=x['n']
    if x['s']=='cardiac': return 'heart' if re.search('^wall',n,re.I) else None
    if re.search(r'hypophysial|dural|sinus',n,re.I) and x['s'].startswith('ven'): return 'sv'
    if re.search(r'^(hepatic portal vein|splenic vein|superior mesenteric vein|inferior mesenteric vein)$|portal vein|jejunal vein|ileal vein|colic vein|gastric vein|gastro-?(epiploic|omental) vein|sigmoid vein|superior rectal vein|pancreat.*vein|gastrocolic|ileocolic',n,re.I): return 'pv'
    b=x['b'] if 'b' in x else None
    if re.search(LU,n,re.I) and not re.search('renal|hepatic|bronchial|spinal',n,re.I): return 'pa'
    if re.search(LV,n,re.I) and not re.search('renal|hepatic|spinal|portal',n,re.I): return 'pu'
    if x['s'].startswith('art') : return 'sa'
    return 'sv'
S={}
for x in X:
    k=g(x)
    if k: S.setdefault(k,[]).append(x)
print({k:len(v) for k,v in S.items()}); print([x['n'] for x in S['pu']][:6],[x['n'] for x in S['pa']][:8])
ROOT=dict(sa=[('^ascending aorta$',0)],sv=[('superior vena cava',-1),('inferior vena cava',1)],pa=[('^pulmonary trunk$',-1)],pu=[('wall of left atrium',0)],pv=[('^hepatic portal vein$',1)])
out=[];DD={}
for k in('heart','sa','sv','pa','pu','pv'):
    L=[]
    for x in S[k]:
        z=trimesh.Trimesh(*B.m(x),process=True); 
        if np.ptp(z.vertices,axis=0).max()<6: continue
        t=max(36,int(len(z.faces)*{'heart':.1,'sa':.075,'sv':.09}.get(k,.09)))
        if len(z.faces)>t: a,b=fs.simplify(z.vertices.astype(np.float32),z.faces.astype(np.int64),1-t/len(z.faces),agg=7); z=trimesh.Trimesh(a,b,process=True)
        L.append(z)
    m=trimesh.util.concatenate(L); m.vertices=m.vertices-[0,860,0]
    if k!='heart':
        V=m.vertices; e=m.edges_unique; d=np.linalg.norm(V[e[:,0]]-V[e[:,1]],axis=1); T=cKDTree(V); p=T.query_pairs(4.5,output_type='ndarray'); I=np.r_[e[:,0],p[:,0]]; J_=np.r_[e[:,1],p[:,1]]; w=np.r_[d,np.linalg.norm(V[p[:,0]]-V[p[:,1]],axis=1)+.5]
        for r in(9,16,30,60):      # small gaps between two pieces of one vessel
            nc,lb=connected_components(coo_matrix((w,(I,J_)),shape=(len(V),)*2),directed=False)
            if nc==1: break
            sz=np.bincount(lb); main=np.argmax(sz); add=[]
            for c in np.argsort(-sz):
                if c==main: continue
                q=np.where(lb==c)[0]; o=np.where(lb!=c)[0]; dd,jj=cKDTree(V[o]).query(V[q],distance_upper_bound=r); i=np.argmin(dd)
                if np.isfinite(dd[i]): add.append((q[i],o[jj[i]],dd[i]*3+2))
            if add: a_=np.array(add); I=np.r_[I,a_[:,0].astype(int)]; J_=np.r_[J_,a_[:,1].astype(int)]; w=np.r_[w,a_[:,2]]
        src=[]
        for rx,end in ROOT[k]:
            v=np.vstack([B.m(x)[0] for x in B.X if re.search(rx,x['n'],re.I) and x['s'] in('arterial','venous','cardiac')])-[0,860,0]; hc=trimesh.util.concatenate([trimesh.Trimesh(*B.m(x)) for x in S['heart']]).vertices.mean(0)-[0,860,0]
            if end==0 and k=='pu': c=hc
            elif k=='pv': c=v[np.argmax(v[:,1])]
            else: c=v[np.argmin(np.linalg.norm(v-hc,axis=1))]
            dd,j=T.query(c,k=12 if k!='pu' else 60); src+=list(j)
        D=dijkstra(coo_matrix((w,(I,J_)),shape=(len(V),)*2).tocsr(),directed=False,indices=sorted(set(src)),min_only=True); un=~np.isfinite(D); print(k,len(V),len(m.faces),'unreached',un.mean().round(3),'max',D[~un].max().round())
        D[un]=np.linalg.norm(V[un]-V[src[0]],axis=1); DD[k]=(cKDTree(V),D)
    out.append((k,m,m.vertices[np.argmin(np.linalg.norm(m.vertices-m.vertices.mean(0),axis=1))]))
sdf.pack('flow',out,'/home/claude/w/Anatomy-Atlas/data-les')
sys.path.insert(0,'/home/claude/w/Anatomy-Atlas/tools/ear'); from streams import read
H,Q=read('/home/claude/w/Anatomy-Atlas/data-les/model-flow.bin.gz'); lo,hi=np.array(H['lo']),np.array(H['hi']); o=[]
for k,(q,_,F) in Q.items():
    v=lo+q*(hi-lo)/16383; d=np.zeros(len(v)) if k=='heart' else DD[k][1][DD[k][0].query(v)[1]]; o.append(np.clip(np.round(d),0,4000).astype('<u2'))
a=np.concatenate(o); b=np.diff(a.astype(np.int32),prepend=0); z=((b<<1)^(b>>31)).astype('<u2'); open('/home/claude/w/Anatomy-Atlas/data-les/model-flow-d.bin.gz','wb').write(gzip.compress((z&255).astype(np.uint8).tobytes()+(z>>8).astype(np.uint8).tobytes(),9,mtime=0)); print(len(a),a.max())
