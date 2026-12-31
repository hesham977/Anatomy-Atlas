"""Dural venous sinuses on the same floor of the skull."""
from cont import *
import trimesh,pickle
O=np.unpackbits(np.load('vox.npz')['O'])[:np.prod(np.load('vox.npz')['n'])].reshape(np.load('vox.npz')['n']).astype(bool);lv=np.load('vox.npz')['lo'];hv=float(np.load('vox.npz')['h'])
def solid(p): g=((np.array(p)-lv)/hv).astype(int);return bool(((g>=0)&(g<O.shape)).all() and O[tuple(g)])
def ray(c,d,mx=110):
    d=np.array(d,float);d/=np.linalg.norm(d);c=np.array(c,float)
    for t in np.arange(10,mx,.2):
        if solid(c+d*t): return c+d*t,t
    return None,None
for d,zz in((57,-42),(55,-38),(50,-38.6),(46,-38.4),(41,-36.6),(35,-33),(30,-29),(0,-80),(0,-70),(0,-62),(4,-62),(0,-10),(0,-16),(0,-22)): print('top',d,zz,round(top(d,zz,q=1),1),round(top(d,zz),1))
W={}
def M(L,q=None): return [tube([(MID+s*a,b,c) for a,b,c in L[0]],L[1],L[2] if len(L)>2 else 14) for s in((1,-1) if q is None else (q,))]
# transverse: on the inner wall, from the confluence to the back of the petrous bone
P=[];R_=[]
for i,th in enumerate(np.linspace(6,86,15)):
    a=np.radians(th);y=1588.5+ (5.5 if th>30 else 5.5*th/30)+(1.5 if th>70 else 0)
    p,t=ray((MID,y,-40),(np.sin(a),0,-np.cos(a)));u=np.array([np.sin(a),0,-np.cos(a)]);p=p-u*2.1;P.append((p[0]-MID,p[1],p[2]));
print('trans',[tuple(np.round(p,1)) for p in P[::3]],P[-1])
P=[(1.5,1589.4,P[0][2]+1.2)]+P[:-1]+[(57.6,1595,-46.5)];W['tra']=M((P,[3]*2+[2.9]*(len(P)-2),18))
e=P[-1]
sg=[e,(56.2,1590,-40)]
sig=sg+[(53.2,1582.6,-37.6),(49.4,1576.8,-38.5),(44.6,1573,-38),(39.6,1572,-36),(35,1573.7,-32.8)]
W['sig']=M((sig,[2.9,3,3,3,2.9,2.9,3],18))
W['bul']=M(([(35,1573.7,-32.8),(31.2,1574.2,-28.6),(30.2,1569.6,-26.2),(30.6,1562,-25.4),(31.6,1550,-22)],[3,3.5,3.1,2.8,2.9],18))
def crest(d,z0,z1): zz=np.arange(z0,z1,.4);t=[top(d,k) for k in zz];i=int(np.argmax(t));return (d,t[i],zz[i])
cr=[crest(d,z-6,z+6) for d,z in((50,-33),(44,-28.5),(38.5,-25),(32,-20.5),(26,-16),(20.5,-11))];print('crest',np.round(cr,1).tolist())
W['sps']=M(([(e[0]-1.5,e[1]+1,e[2]+3)]+[(a,b+.7,c) for a,b,c in cr]+[(16.4,1601.5,-6.5),(13.6,1603.6,-2)],[1.3]+[1.15]*8,12))
W['ips']=M(([(12.8,1601.5,-4),(13.8,1593,-11),(16,1585.6,-17.6),(20.6,1579.4,-23.4),(25.6,1574.6,-26.4),(29.4,1571.5,-26.8)],[1.6,1.5,1.4,1.4,1.4,1.3],13))
W['cav']=M(([(12.6,1602.4,-4.2),(12.8,1604,-1),(13.2,1604.6,5),(13.3,1605,10.5),(14,1604.8,13.6)],[1.8,3,3.1,2.7,1.5],20))
W['ics']=[tube([(MID+a,b,c) for a,b,c in((-12,1604.6,9.6),(-7,1605.6,11.4),(0,1606,12),(7,1605.6,11.4),(12,1604.6,9.6))],1.2,12),tube([(MID+a,b,c) for a,b,c in((-12,1604,1.4),(-6,1602.4,-.2),(0,1601.8,-.6),(6,1602.4,-.2),(12,1604,1.4))],1.2,12)]
def edge(d,z0):          # the free back border of the lesser wing
    z_=np.arange(z0-5,z0+6,.3);t=np.array([top(d,k) for k in z_]);i=np.argmax(np.diff(t));return (d,t[i+2],z_[i])
ed=[edge(d,z) for d,z in((17,11.5),(21,15.5),(26,19),(31,21.5),(36,24),(41,25))];print('edge',np.round(ed,1).tolist())
W['spp']=M(([(13.8,1605,11.5)]+[(a,b-.6,c-.5) for a,b,c in ed]+[(46.5,ed[-1][1]+2.5,24.5)],[1.5,1.15,1.05,1,1,.95,.9,.8],11))
W['sov']=M(([(24.5,1612,38),(24.5,1609.6,27),(24.5,1608.9,22),(19,1606.6,14.5),(14.5,1604.8,10)],[1.1,1.05,1,1,1.3],11))
W['iov']=M(([(21,1592,40),(20.5,1597,31),(20.5,1602.5,24),(17,1602.6,17.5),(13.8,1603.4,11.5)],[.9,.85,.8,.8,1],10))
# basilar plexus: a net on the clivus
B=[]
rs=[-8,-11,-14,-17,-20]
rng=np.random.RandomState(4)
def cl(d,zz): return (d,top(abs(d),zz,q=1 if d>=0 else -1)+.75,zz)
for i,z_ in enumerate(rs): w=9.6+i*.8;B.append(tube([(MID+a,b,c) for a,b,c in [cl(d,z_+rng.uniform(-.7,.7)) for d in np.linspace(-w,w,8)]],.72,9))
for d in(-6.5,-2.2,2.2,6.5): B.append(tube([(MID+a,b,c) for a,b,c in [cl(d+rng.uniform(-1.3,1.3),z_) for z_ in np.linspace(-7.5,-20.5,6)]],.66,9))
for s in(1,-1): B.append(tube([(MID+s*a,b,c) for a,b,c in((9.6,1601.6,-6.5),(12.6,1601,-4))],.7,9));B.append(tube([(MID+s*a,b,c) for a,b,c in((9.5,top(9.5,-15)+.7,-15),(14.6,1588.5,-15))],.7,9))
W['bas']=B
# marginal sinus: along the rim of the foramen magnum
T_=(S_[:,:int((1628-lo[1])/h)]).any(1);Q=[]
for th in np.linspace(-165,165,34):
    a=np.radians(th)
    for t in np.arange(8,30,.1):
        x,zz=MID+np.sin(a)*t,-41+np.cos(a)*t
        if T_[int((x-lo[0])/h),int((zz-lo[2])/h)]: break
    x,zz=MID+np.sin(a)*(t+1.9),-41+np.cos(a)*(t+1.9);c=S_[int((x-lo[0])/h),:int((1625-lo[1])/h),int((zz-lo[2])/h)];Q.append((x,lo[1]+(np.flatnonzero(c).max()+1)*h+.5,zz))
W['mar']=[tube(Q,.85,10,4)]
oc=[(0,top(0,zz,q=1)+.9,zz) for zz in(-66,-70,-75,-80,-85)];print('occ',np.round(oc,1).tolist())
ce=ray((MID,1589,-40),(0,0,-1))[0]
W['occ']=[tube([(MID,b,c) for a,b,c in oc]+[(MID,1587.5,ce[2]+2.6)],[1.,1.05,1.1,1.15,1.2,1.4],12)]+[tube([Q[i],(MID+(Q[i][0]-MID)*.4,oc[0][1]+.2,(Q[i][2]+oc[0][2])/2-.4),(MID,oc[0][1],oc[0][2])],.9,10) for i in(0,-1)]
W['con']=[(lambda s:(s.apply_scale([4.6,3.9,3.4]),s.apply_translation([MID,1589.2,ce[2]+3.1]),s)[2])(trimesh.creation.icosphere(4,1))]
# superior sagittal sinus under the vault
SS=[]
for th in np.linspace(-28,196,30):          # 0 = forwards
    a=np.radians(th);u=np.array([0,np.sin(a),np.cos(a)]);p,t=ray((MID,1640,-10),u)
    if p is not None: SS.append((th,p-u*2.6))
print('sss',[(round(t),np.round(p,0).tolist()) for t,p in SS[::4]])
SS=[p for t,p in SS if p[1]>1590.5 and not(t<0 and p[1]<1616)]+[np.array([MID,1589.5,ce[2]+3.4])]
W['sss']=[tube(SS,np.interp(np.linspace(0,1,len(SS)),[0,.3,1],[1.1,2,3.3]),18,4)]
W['str']=[tube([(MID,1631,-53),(MID,1621,-63),(MID,1605,-79),(MID,1590.5,ce[2]+3.6)],[2,2.1,2.3,2.6],16)]
W['iss']=[tube([(MID,1640,30),(MID,1655,22),(MID,1667,6),(MID,1671,-12),(MID,1665,-31),(MID,1650,-45),(MID,1631.5,-53)],[.8,.9,1,1.1,1.2,1.3,1.6],12)]
W['gal']=[tube([(MID,1626,-38.5),(MID,1630.4,-42.5),(MID,1633,-48),(MID,1631.4,-53)],[1.4,1.6,1.8,1.9],14)]+[tube([(MID+s*7,1624,-28),(MID+s*3.4,1625,-35),(MID,1626,-38.5)],[.7,.9,1.1],10) for s in(1,-1)]
W['cev']=M(([(32,1573.6,-32),(26.5,1573.6,-36.6),(24.3,1566.5,-41.5),(24,1560.5,-45),(24.8,1554,-49)],[.9,.8,.8,.8,.8],10))
g=trimesh.creation.icosphere(4,1);g.apply_scale([6,3.4,4.6]);g.apply_translation([MID,1604.4,4.6]);W['pit']=[g]
def vf(t): return (np.array(t[0]),np.array(t[1])) if isinstance(t,(tuple,list)) else (np.array(t.vertices),np.array(t.faces))
D={}
for k,L in W.items():
    o=0;V=[];F=[]
    for t in L: a,b=vf(t);V.append(a);F.append(b+o);o+=len(a)
    D[k]=(np.vstack(V),np.vstack(F))
nj=json.load(open('neuro.json'))
for k,ids in dict(falx=['NV_d_falx'],tent=['NV_d_tent_L','NV_d_tent_R']).items():
    o=0;V=[];F=[]
    for p in nj:
        if p['id'] in ids: m=trimesh.Trimesh(np.array(p['V']).reshape(-1,3),np.array(p['F']).reshape(-1,3),process=True);V.append(np.array(m.vertices));F.append(np.array(m.faces)+o);o+=len(m.vertices)
    D[k]=(np.vstack(V),np.vstack(F))
pickle.dump(D,open('sin.pkl','wb'));print({k:len(f) for k,(v,f) in D.items()})
