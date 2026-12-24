# vertebral canal of both models: centre, width and depth of the canal at many heights
import json,gzip,os,re,numpy as np,trimesh,pickle
from scipy import ndimage as nd
from PIL import Image,ImageDraw
A='/home/claude/Anatomy-Atlas/'
def load(body,sysn):
    M=json.load(open(A+('data' if body=='male' else 'data-female')+'/manifest.json')); S=M['systems'][sysn]
    raw=b''.join(open(A+S['file']+(f'.{i}' if S.get('parts') else ''),'rb').read() for i in range(S.get('parts') or 1)); return M,gzip.decompress(raw)
def mesh(p,buf):
    if p.get('q'):
        q=np.frombuffer(buf,np.uint16,p['vc']*3,p['po']).reshape(-1,3)/65535.; b=np.array(p['qb']); v=b[:3]+q*(b[3:]-b[:3])
    else: v=np.frombuffer(buf,np.float32,p['vc']*3,p['po']).reshape(-1,3)
    f=np.frombuffer(buf,np.uint16 if p.get('i2') else np.uint32,p['ic'],p['io']).reshape(-1,3); return v.astype(float),f.astype(int)
ORD=['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
def level(n):
    l=n.lower()
    if 'disc' in l or 'nucleus' in l: return None
    if l.startswith('atlas'): return 1
    if l.startswith('axis'): return 2
    m=re.match(r'(\w+) (cervical|thoracic|lumbar) vertebra',l)
    if m and m[1] in ORD: return ORD.index(m[1])+1+{'cervical':0,'thoracic':7,'lumbar':19}[m[2]]
    m=re.match(r'(cervical|thoracic|lumbar) vertebra c?(\d+)',l)
    if m: return int(m[2])+{'cervical':0,'thoracic':7,'lumbar':19}[m[1]]
    if l.startswith('extra lumbar'): return 24.5
    if l=='sacrum': return 25
if __name__=='__main__':
  out={}
  for body in('male','female'):
    M,buf=load(body,'skeletal'); C=[];VB={}
    for p in M['parts']:
        if p['s']!='skeletal': continue
        L=level(p['n'])
        if L is None: continue
        v,f=mesh(p,buf); VB[L]=(p['n'],v.min(0),v.max(0)); t=trimesh.Trimesh(v,f,process=True); lo,hi=v.min(0),v.max(0); n=0
        for y in np.linspace(lo[1]+.001,hi[1]-.001,28):
            try: s=t.section(plane_origin=[0,y,0],plane_normal=[0,1,0])
            except Exception: continue
            if s is None: continue
            im=Image.new('1',(int((hi[0]-lo[0])*4000)+8,int((hi[2]-lo[2])*4000)+8)); d=ImageDraw.Draw(im)
            for e in s.discrete: d.line([((q[0]-lo[0])*4000+4,(q[2]-lo[2])*4000+4) for q in e],fill=1,width=2)
            a=np.array(im); lab,k=nd.label(~a); bg=lab[0,0]; best=None
            for i in range(1,k+1):
                if i==bg: continue
                m=lab==i; ar=m.sum()/16
                if not 50<ar<700: continue
                yy,xx=np.where(m); cx=xx.mean()/4000+lo[0]-.001; cz=yy.mean()/4000+lo[2]-.001; mid=(lo[0]+hi[0])/2
                if abs(cx-mid)<.007 and cz<(lo[2]+hi[2])/2+.012:
                    w=(xx.max()-xx.min())/4000; dp=(yy.max()-yy.min())/4000
                    # inside of bone would be solid: need wall on the outside too
                    if best is None or ar>best[0]: best=(ar,cx,cz,w,dp)
            if best: C.append((L,y,*best[1:],best[0])); n+=1
        print(body,L,p['n'][:30],n,[round(q,4) for q in np.median([c[1:] for c in C if c[0]==L],0)] if n else '')
    out[body]=(C,VB)
  pickle.dump(out,open('canal.pkl','wb'))
