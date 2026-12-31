import sys,json,gzip;sys.path[:0]=['/tmp/w99/sk'];sys.path.append('/tmp/w99')
from mdl import dec
from rrn import rend
import numpy as np,trimesh
from PIL import Image
P='/home/claude/n1/ana/data-les/'
def hd(f): u=gzip.open(f).read();return json.loads(u[4:4+int.from_bytes(u[:4],'little')])
if __name__=='__main__':
    H=hd(P+'attach/skull.bin.gz');print({k:(v if len(str(v))<200 else '') for k,v in H.items()},H['g'][:2])
    S=[e for e in json.load(open(P+'attach/single.json')) if e['g']=='skull'];print([(e['n'],e['c'],len(e['r'].get('bone',[]))) for e in S])
    R=dec(P+'plates/sphenoid.bin.gz');print([(type(x),len(x) if hasattr(x,'__len__') else x,str(x)[:200]) for x in R])
    R=dec(P+'attach/skull.bin.gz');i=[g[0] for g in H['g']].index('bone');k=R[2][i] if isinstance(R[2],list) else None;print(k[0],[getattr(x,'shape',x) for x in k][:6] if k is not None else '')
