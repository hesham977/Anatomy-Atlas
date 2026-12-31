from lm import *
sys.path.insert(0,'/tmp/w99/mri');sys.path.insert(0,'/tmp/w99')
import pk,json as J
from ao import bake
import os
OUT=A+'data-les/plates/';NM={'t5':'t5'}
_d=J.dumps
for k in (sys.argv[1:] or S):
    D=pickle.load(open(f'{k}_f.pkl','rb'));V,F=D['V'],D['F'];N=np.array(trimesh.Trimesh(V,F,process=False).vertex_normals)
    a=np.clip(bake(V,F,N,n=150,res=1000),0,1)
    # hollows darker and crests lighter: open sky and the bend of the surface at three sizes
    import scipy.sparse as sp;m=trimesh.Trimesh(V,F,process=False);E=m.edges_unique;n=len(V);W=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)).tocsr();W=W+W.T+sp.eye(n);W=sp.diags(1/np.asarray(W.sum(1)).ravel())@W
    lo,hi=np.percentile(a,[3,85]);b=np.clip((a-lo)/(hi-lo),0,1);X=V.copy();c=np.zeros(n);st=0
    for it,w in((3,.30),(12,.30),(40,.22)):
        while st<it: X=W@X;st+=1
        d=((V-X)*N).sum(1);d/=np.percentile(np.abs(d),92)+1e-9;c+=w*np.clip(d,-1.3,1.)
    a=np.clip(.22+.58*b+.42*c,.0,1)
    mk=[[l[0]]+[round(float(x),2) for x in l[1]]+[round(float(x),2) for x in l[2]] for l in D['L']]
    # the list of points travels in the header
    pk.json.dumps=lambda H,**kw:_d({**H,'c':[0,0,0],'p':[],'mk':mk,'sd':-D['side'] if k not in('sacrum','atlas','axis','c4','t5') else 0},**kw)
    import fast_simplification as fs;vo,fo=fs.simplify(V.astype('f4'),F.astype('i4'),target_count=9000);No=np.array(trimesh.Trimesh(vo,fo,process=False).vertex_normals);vo=vo-No*.25;pk.pack(OUT+f'{k}_r.bin.gz',[('bone',V,F,N,a),('occ',vo.astype(float),fo,No,None)],{});pk.json.dumps=_d
