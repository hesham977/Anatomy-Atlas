"""enlarged regional models of ui109: parts of the two bodies of the atlas, cut out around a joint, a plexus or an organ, with their own names and texts (spec*.txt)"""
import sys,re,json; sys.path[:0]=['/home/claude/fine','/home/claude/w/Anatomy-Atlas/tools/models']
from jn import *; import sdf, fast_simplification as fs
HERE='/home/claude/mdl/'; OUT='/home/claude/w/Anatomy-Atlas/data-les'
J=dict(gh=[-158,1392,-22],el=[-208,1123,-29],wr=[-256,868,20],hip=[-82,888,-20],kn=[-73,466,-24],an=[-76,42,14],jaw=[-50,1572,2],bp=[-95,1420,-15])
def read():
    M=[]
    for f in('spec1.txt','spec2.txt','spec3.txt'):
        for l in open(HERE+f):
            l=l.rstrip('\n'); p=l.split('|')
            if l[0]=='!': M.append(dict(id=p[0][1:],title=p[1],note=p[2],views=p[3],c=p[4],R=float(p[5]),sx=p[6] if len(p)>6 else 'm',parts=[])); continue
            i=next(k for k,x in enumerate(p) if x.startswith('#')); M[-1]['parts'].append(dict(k=p[0],rx='|'.join(p[1:i]),col=p[i],n=p[i+1],t=p[i+2],o=p[i+3] if len(p)>i+3 else ''))
    return M
def pick(m,q):
    one=m['sx']=='m' and m['id'] in('shoulder','elbow','wrist','hip','knee','ankle','tmj','brplex','lsplex','orbit','testis','cnbase')
    r=[x for x in BB[m['sx']].X if re.search(q['rx'],x['n'],re.I) and x['s'] not in('attach_z','variants_z') and not (one and re.search(r'\bleft\b',x['n'],re.I) and 'temporal' not in q['rx']) and 'hypophysial' not in x['n'] and 'parietal (precuneal)' not in x['n'] and 'orbitofrontal' not in x['n']]
    if m['id']=='brtree': r=[x for x in r if x['s']=='respiratory']
    if q['k']=='mcf' or q['k'] in('ua',): r=[x for x in r if 'vein' not in x['n']]
    if q['k']=='mas': r=[x for x in r if 'part of' in x['n']]
    if m['id']=='wrist' and q['k'] in('tri','tzd','tzm','cap','ham','sca','lun','pis','cub'): r=[x for x in r if 'igament' not in x['n'] and x['s'].startswith('skel')]
    if m['id'] in('willis','basal') and q['k'] in('bs',): r=[x for x in r if not x['id'].startswith(('HB_','Allen'))]
    if m['id']=='orbit' and q['k']=='on': r=[x for x in r if x['id']=='FJ1364'] or r
    return r
def clip(ms,c,R):
    v=ms.vertices-c
    if (np.abs(v)<=R).all(): return ms
    if (np.abs(v[ms.faces]).min(1).max(1)>R*1.6).all() : return None
    for ax_ in range(3):
        for s in(1,-1):
            n=np.zeros(3); n[ax_]=-s; o=c+np.eye(3)[ax_]*s*R
            if len(ms.faces)==0: return None
            try: q=trimesh.intersections.slice_mesh_plane(ms,n,o,cap=ms.is_watertight)
            except Exception: q=trimesh.intersections.slice_mesh_plane(ms,n,o,cap=False)
            ms=q
    return ms if len(ms.faces)>3 else None
def build(m,budget=95000):
    P=[]
    for q in m['parts']:
        L=pick(m,q); q['ids']=[x['id'] for x in L]
        if not L: print('  none',m['id'],q['k']); continue
        cut={'pl':-1,'qt':1}.get(q['k']) if m['id']=='knee' else None
        P.append((q,[trimesh.Trimesh(*BB[m['sx']].m(x),process=True) for x in L]))
        if cut: P[-1]=(q,[trimesh.intersections.slice_mesh_plane(z,[0,cut,0],[0,441,0],cap=z.is_watertight) for z in P[-1][1]])
    if m['c'][0]!='@': c=np.array(J[m['c']],float)
    else:
        k=m['c'][1:]; V=np.vstack([z.vertices for q,L in P for z in L if k=='all' or q['k']==k]); c=(V.min(0)+V.max(0))/2
    if m['R']:
        N=[]
        for q,L in P:
            r=[z for z in (clip(z,c,m['R']) for z in L) if z is not None]
            if r: N.append((q,r))
            else: print('  outside',m['id'],q['k'])
        P=N
    V=np.vstack([z.vertices for q,L in P for z in L]); lo,hi=V.min(0),V.max(0); c0=(lo+hi)/2; k=17/np.linalg.norm((hi-lo)/2)
    tot=sum(len(z.faces) for q,L in P for z in L); w={q['k']:sum(z.area for z in L)**.5 for q,L in P}; out=[]; W=sum(w.values())
    for q,L in P:
        z=trimesh.util.concatenate(L); n=len(z.faces); t=max(500,int(budget*w[q['k']]/W))
        if n>t:
            z.merge_vertices(); a,b=fs.simplify(z.vertices.astype(np.float32),z.faces.astype(np.int64),1-t/n,agg=7); z=trimesh.Trimesh(a,b,process=True)
        z.vertices=(z.vertices-c0)*k; g=z.vertices; mm=z.centroid if not z.is_empty else g.mean(0); at=g[np.argmin(np.linalg.norm(g-g.mean(0),axis=1)-.35*(g[:,2]-g[:,2].mean()))]
        out.append((q['k'],z,at))
    sdf.pack(m['id'],out,OUT); m['kept']=[q['k'] for q,_ in P]; m['scale']=k; return m
if __name__=='__main__':
    M=read(); w=sys.argv[1:]
    for m in M:
        if not w or m['id'] in w: build(m)
    json.dump({m['id']:m.get('kept') for m in M if 'kept' in m},open('/tmp/kept-%s.json'%('-'.join(w) or 'all'),'w'))
