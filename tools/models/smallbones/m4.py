from parts import *
from m2 import skin,fill,hit
from scipy.ndimage import gaussian_filter1d as gf
def hull(t,s):   # taut line over the high points
    k=[0]
    for i in range(1,len(t)):
        while len(k)>1 and (s[k[-1]]-s[k[-2]])*(t[i]-t[k[-2]])<=(s[i]-s[k[-2]])*(t[k[-1]]-t[k[-2]]): k.pop()
        k.append(i)
    return np.interp(t,t[k],s[k])
def drape(B,p,q,d,w0,w1=None,th=1.3,deep=9,m=30,n=16,lift=0):
    """ligament from p to q over the bones B, seen from the direction d; it lies on the bones and is taut over the gaps"""
    p,q,d=[np.array(x,float) for x in(p,q,d)]; d/=np.linalg.norm(d); w1=w1 or w0; T=q-p; T-=d*(T@d); T/=np.linalg.norm(T); W=np.cross(d,T); t=np.linspace(0,1,m); u=np.linspace(-.5,.5,n); O=np.array([[p+(q-p)*a+W*b*(w0+(w1-w0)*a) for b in u] for a in t]); h=hit(B,(O+d*45).reshape(-1,3),-d).reshape(m,n,3); s=h@d; base=O@d; s[s<base-deep]=np.nan; s[s>base+deep+4]=np.nan
    bad=np.isnan(s).all(0); 
    for j in range(n):
        if np.isfinite(s[:,j]).sum()>2: s[:,j]=hull(t,fill(s[:,j]))
    for i in range(m): s[i]=fill(s[i]) if np.isfinite(s[i]).sum()>1 else base[i]
    s=np.maximum(gf(gf(s,2,axis=0),1.6,axis=1),s-.35); P=O+(s-base)[:,:,None]*d+d*(th*.38+lift); return skin(P,np.r_[.35,np.full(n-2,1.),.35]*th)
J=sdf.join
def gapfill(A,B,gap,r,box=None):
    ka,kb=patch(A,B,gap,box); p=np.vstack([A.triangles_center[ka],B.triangles_center[kb]]); return None if len(p)<8 else capsule(p,r,.4,2500)
def clip(m,lo,hi):
    for a in range(3):
        for s,v in((1,lo[a]),(-1,hi[a])):
            if v is None: continue
            n=np.zeros(3);n[a]=s;o=np.zeros(3);o[a]=v
            if m.bounds[0][a]<v<m.bounds[1][a]: m=cutp(m,n,o)
    cs=m.split(only_watertight=False); return J([c for c in cs if c.area>.02*m.area]) if len(cs)>1 else m
N=None
def wrist():
    f=lambda b:fine('hand',b); P=dict(rad=clip(fine('forearm','radius'),(N,866,N),(N,922,N)),uln=clip(fine('forearm','ulna'),(N,866,N),(N,922,N)),sca=f('scaphoid'),lun=f('lunate'),tri=f('triquetral'),pis=f('pisiform'),tzm=f('trapezium'),tzd=f('trapezoid'),cap=f('capitate'),ham=f('hamate'),mc=clip(f('metacarpal'),(-300,836,N),(N,N,N))); B=J(list(P.values())); C=J([P[k] for k in P if k!='pis']); V=(0,0,1); D=(0,0,-1); D_=lambda *a,**k:drape(B,*a,**k); Dc=lambda *a,**k:drape(C,*a,**k)
    P['disc']=sheet2([(-250.5,892.2,10),(-250.5,892.4,15),(-250.5,892.2,21)],[(-235.6,889.4,11.5),(-235.4,889.3,14),(-235.8,889.4,16.5)],1.6,n=30)
    P['prc']=J([Dc((-272.5,891,20),(-258,878,24),V,5,4.5),Dc((-265.5,893.5,24),(-246,884,26),V,5,5)])
    P['puc']=J([Dc((-247.5,893.5,22),(-245.5,884.5,26),V,4.5),Dc((-240,892,22),(-239,879,25),V,4.5)])
    P['sti']=J([Dc((-257.5,872,26),e,V,3.6,3.2,1.1) for e in((-265.5,881,24),(-241.5,877.5,24),(-266.5,868.5,28),(-248,870,24))])
    P['pih']=D_((-237.5,871.5,35),(-243.5,869.5,33),V,3.6,th=1.5); P['pim']=D_((-235.8,871,36),(-238,859,30),V,3.8,3.4,1.5)
    P['pcm']=J([D_(a,b,V,3.6,th=1.1) for a,b in(((-268.5,867,27),(-270.5,858,31)),((-258.5,867,27),(-258.5,858,27)),((-250,866,24),(-249.5,857.5,27)),((-240.5,866,27),(-239,858,30)),((-276.5,876,33),(-283,871,36)))])
    P['fr']=sheet2([(-271.5,882.5,32.5),(-262,883.5,37.5),(-250,882,39),(-236.5,879.5,36.5)],[(-270.5,869,33),(-262,867,37),(-253,866.5,37.5),(-245.6,867.5,34.8)],1.5,n=60,bulge=(0,0,.8))
    P['drc']=Dc((-261,892,7),(-238,878,15),D,8,6); P['dic']=J([Dc((-237.5,876,15),(-267,881,15),D,4,4,1.2),Dc((-238,874,15),(-268,869,16),D,4,4,1.2)])
    P['dcm']=J([Dc(a,b,D,4,th=1.1) for a,b in(((-268,867.5,14),(-269.5,858,18)),((-258.5,867,11),(-259.5,858,14)),((-246.5,866,12),(-248,857,17)),((-240.5,865,14),(-237.5,857.5,21)),((-277,875,22),(-284,870,24)))])
    P['rcl']=Dc((-278.5,887,18),(-270.8,882.5,19),(-1,-.1,0),5,4,1.3); P['ucl']=Dc((-234.6,887,13),(-233,875.5,17),(1,0,-.1),5,5,1.3)
    I=[gapfill(P[a],P[b],3.4,.9) for a,b in(('sca','lun'),('lun','tri'),('tzm','tzd'),('tzd','cap'),('cap','ham'))]; print('interosseous',[x is not None for x in I]); P['int']=J([x for x in I if x is not None]); return P
def foot():
    f=lambda b:fine('foot',b); P=dict(tib=clip(fine('leg','tibia'),(N,30,N),(N,118,N)),fib=clip(fine('leg','fibula'),(N,30,N),(N,118,N)),tal=f('talus'),cal=f('calcaneus'),nav=f('avicular'),cub=f('cuboid'),cm=f('medial cun'),ci=f('intermediate cun'),cl=f('lateral cun'),mt=clip(f('metatarsal'),(N,N,-60),(N,N,56))); B=J(list(P.values())); F=J([P[k] for k in P if k not in('tib','fib')]); U=(0,1,.35); S=(0,-1,.05); M=(1,0,0); L=(-1,0,0)
    d=lambda *a,**k:drape(B,*a,**k); g=lambda *a,**k:drape(F,*a,**k)
    P['del']=J([d((-49,80,-15),(-60,63,5),(1,.1,.25),9,8,1.4),d((-48.5,78,-22),(-57.5,55.5,-21),M,9,9,1.6),d((-50.5,80,-29),(-54,64,-38),(1,0,-.35),8,7,1.5)])
    P['atf']=d((-104,68,-30),(-90,69.5,-19),(-.7,.1,.7),6,6,1.4,deep=14); P['caf']=d((-103,60.5,-43),(-84,41,-49),L,5,5,1.6,deep=20); P['ptf']=d((-97,62,-48),(-83,62,-47),(0,-.1,-1),5,5,1.5,deep=14)
    P['tif']=J([d((-90,97,-20),(-102,84,-33),(-.55,0,.85),11,8,1.3,deep=14),d((-79,92,-45),(-94,80,-50),(0,0,-1),11,8,1.3,deep=14)])
    P['itc']=gapfill(clip(P['tal'],(-92,40,-36),(-62,70,-8)),clip(P['cal'],(-92,40,-36),(-62,70,-8)),7,1.0)
    P['bif']=J([g((-91,54,-15),(-92,64.5,1),(-.3,1,.2),4,4.5,1.4,deep=13),g((-93,54,-16),(-100,55.5,-4),(-.3,1,.2),4,4.5,1.4,deep=13)])
    P['tna']=g((-75,74.5,-8),(-76,69,9),U,15,14,1.2)
    P['dta']=J([g(a,b,U,w,th=1.1) for a,b,w in(((-68,64,12),(-73,60.5,25),6),((-79,68,12),(-90,65,20),6),((-86,68,10),(-99,61,13),5),((-90,67,6),(-103,56.5,5),5),((-97,55,-12),(-104,53,-2),6),((-85,62,25),(-95,63,22),5),((-93,64,22),(-103,59,18),5),((-102,60,12),(-108,53,8),5))])
    P['dtm']=J([g(a,b,U,5,th=1.1) for a,b in(((-84,58,34),(-85,55,46),),((-94,63,24),(-98,58,36)),((-104,57.5,20),(-108,51.5,33)),((-111,50,10),(-114,49,24)),((-114,42,7),(-121,39,17)))])
    P['spr']=J([g((-66,44,-15),(-66,51,4),S,9,9,1.8,deep=14),g((-76,43,-13),(-78,48,4),S,5,5,1.6,deep=14)])
    P['spl']=g((-84,31,-18),(-95,29,-3),S,10,11,1.5,deep=14)
    P['lpl']=J([g((-79,20,-36),(-99,29,1),S,11,14,1.4,deep=16,lift=1.4)]+[g((-98+o,29,0),e,S,4,3.4,1.1,deep=16,lift=1.) for o,e in((4,(-100,39,28)),(0,(-107,36,28)),(-4,(-115,28,24)))])
    P['pta']=J([g(a,b,S,5,th=1.1,deep=14) for a,b in(((-68,48.5,11),(-74,38,20)),((-79,46.5,10),(-86,46,17)),((-83,48,7),(-92,33,2)),((-84,34,31),(-85,34,42)),((-93,43,24),(-99,39.5,32)),((-100,36,17),(-106,35.5,28)))])
    P['lis']=sdf.tube([(-84.5,50,31),(-90,50.5,34),(-95.5,51,36.5)],[1.9,1.7,1.9],14); return P
CW=dict(rad='#e6dcc6',uln='#d9cba8',sca='#7db7ea',lun='#f3c553',tri='#58bb77',pis='#dd8fb0',tzm='#ee9a3d',tzd='#b58fd6',cap='#8fd0c0',ham='#e98a7a',mc='#efe6d2',disc='#4aa3e2',prc='#dd5349',puc='#c9507c',sti='#f7d04a',pih='#3f8fd0',pim='#7a5fc0',pcm='#57c7a5',fr='#c9d6e2',drc='#dd5349',dic='#4aa3e2',dcm='#57c7a5',rcl='#a7d36a',ucl='#a7d36a',int='#8a5a44')
CF=dict(tib='#e6dcc6',fib='#d9cba8',tal='#7db7ea',cal='#f3c553',nav='#58bb77',cub='#ee9a3d',cm='#b58fd6',ci='#8fd0c0',cl='#e98a7a',mt='#efe6d2',**{'del':'#dd5349'},atf='#4aa3e2',caf='#7a5fc0',ptf='#c9507c',tif='#a7d36a',itc='#8a5a44',bif='#c9507c',tna='#57c7a5',dta='#b7a0e0',dtm='#9fd0dd',spr='#dd5349',spl='#4aa3e2',lpl='#f7e08a',pta='#57c7a5',lis='#c04a3f')
if __name__=='__main__':
    import pickle; W,Q=wrist(),foot(); pickle.dump((W,Q),open('/home/claude/cv/m4.pkl','wb')); c=lambda P,C,h=():[(m,C[k]) for k,m in P.items() if k not in h]
    w=(-256,876,22); z=(-88,52,2)
    sheet([render(c(W,CW,('fr',)),0,0,w,28,W=900,title='palm'),render(c(W,CW),180,0,w,28,W=900,title='back'),render(c(W,CW),20,-10,w,28,W=900,title='retinaculum'),render(c(Q,CF),-90,10,z,56,W=900,title='lat'),render(c(Q,CF),90,10,z,56,W=900,title='med'),render(c(Q,CF,('tib','fib')),180,-80,z,56,W=900,title='sole'),render(c(Q,CF,('tib','fib')),0,70,z,56,W=900,title='dorsum'),render(c(Q,CF),180,5,(-80,66,-40),45,W=900,title='behind'),render(c(Q,CF,('lpl',)),180,-80,z,56,W=900,title='sole deep')],'/tmp/m4.jpg',3)
