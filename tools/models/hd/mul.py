"""Anomalies of the uterus and of the vagina: front half cut away in the coronal plane. x = her left on the right of the picture (seen from the front), y up, z forwards. Millimetres, schematic."""
from sdf import *; import pickle; from scipy.interpolate import PchipInterpolator as PC
P1=lambda q,a,b: PC(a,b)(np.clip(q,min(a),max(a))).astype('f4'); sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def cap2(g,a,b,r0,r1,f=1.): # capsule flattened from front to back
    class Q: pass
    q=Q(); q.x,q.y,q.z=g.x,g.y,g.z*f; return capsule(q,a,b,r0,r1)
def chain(g,L,f=1.,k=2.): 
    o=None
    for (a,ra),(b,rb) in zip(L[:-1],L[1:]): c=cap2(g,(a[0],a[1],0),(b[0],b[1],0),ra,rb,f); o=c if o is None else sU(o,c,k)
    return o
both=lambda F,L: U(F(L),F([((-p[0],p[1]),r) for p,r in L]))
yy=[-34,-30,-20,-8,-1,8,18,27,33,37.5,40]
def prof(g):
    x,y,z=g.x,g.y,g.z; ax=np.abs(x); wx=P1(y,yy,[7,12,13.8,13.2,12.2,16,22.5,26,23.5,15,1]); wz=P1(y,yy,[6,10.5,12.2,11.6,10.8,13.5,18,19,16.5,10.5,1]); u=(np.sqrt((x/wx)**2+(z/wz)**2)-1)*np.minimum(wx,wz); u=np.maximum(u,np.maximum(y-40,-33.5-y))
    yc=[-34,-31,-26,-17,-6,-1,6,16,26,29,31]; cx=P1(y,yc,[2.6,2.4,3.6,4.2,2.6,1.7,3.6,9.5,17.5,19,2]); cz=P1(y,yc,[1.6,1.6,2.1,2.4,1.8,1.5,1.5,1.6,1.6,1.4,.4]); c=np.maximum((np.sqrt((x/cx)**2+(z/cz)**2)-1)*np.minimum(cx,cz),y-(28.2-.0035*(18-ax)**2*(ax<18))); return u,c
def vagf(g,wall=3.2,lo=-52,w=1.,open_=True):
    x,y,z=g.x,g.y,g.z; v0=P1(y,[-104,-90,-60,-38,-28,-20,-17],[14,15,16.5,18.5,19,16.5,14])*w; v1=P1(y,[-104,-90,-60,-38,-28,-20,-17],[7.5,8,9.5,12.5,14.5,14,12]); e=lambda a,b:(np.sqrt((x/a)**2+(z/b)**2)-1)*np.minimum(a,b); rug=.6*np.sin(y*1.35+.5*np.sin(x*.55))*sm((-34-y)/8)
    return np.maximum(e(v0+wall,v1+wall),np.maximum(y+17.5,lo-y)),np.maximum(e(v0,v1)+rug,np.maximum(y+20.5,(lo-9 if open_ else lo+3)-y))
F=lambda g,f=1.,k=2.: (lambda L: chain(g,L,f,k))
def tile(kind):
    g=Grid((-46,-50,-20),(46,44,2),.42); x,y,z=g.x,g.y,g.z; ax=np.abs(x); u,c=prof(g); vo,vl=vagf(g,lo=-47); tb=[(1,),(-1,)]; sept=None; T0=(23,30); ex=None; band=None
    if kind=='arc': c=np.maximum(c,y-(28.5-6.0*np.exp(-(x/7.5)**2)))
    if kind=='sep': w=P1(y,[-3,0,3,14,26,34],[-3,.2,1.6,2.4,4.2,7]); sept=np.maximum(ax-w,1.0-y)
    if kind=='csep': w=P1(y,[-34,0,8,16,26,34],[1.3,1.3,1.7,2.6,4.2,7]); sept=ax-w
    if kind=='bic': 
        cv=np.maximum(u,y+2); u=sU(cv,both(F(g),[((0,-3),11.5),((6,8),11.5),((21,27),10.5)]),4); c=sU(np.maximum(c,y+0),both(F(g,4.),[((0,-3),1.9),((7,9),2.8),((20,27),4.2)]),1.2); T0=(27,33)
    if kind=='did':
        one=lambda L: F(g)(L); u=both(F(g,1,3),[((9.4,-28),8.6),((9.4,-8),8.6),((12.5,2),8.2),((23,26),10.4)]); u=np.maximum(u,-33-y); c=both(F(g,3.5),[((9.4,-36),1.9),((9.4,-18),2.9),((10.5,-3),1.8),((15,10),2.8),((22.5,26),4.0)]); T0=(29,31); vo=np.maximum(np.maximum((np.sqrt((x/25.5)**2+(z/16)**2)-1)*16,y+18),-47-y); vl=np.maximum(np.maximum((np.sqrt((x/22)**2+(z/13)**2)-1)*13,y+21),-60-y); vl=np.maximum(vl,1.3-ax)
    if kind=='uni':
        cv=np.maximum(prof(g)[0],y+4); u=sU(cv,F(g)([((0,-4),11),((5,8),10.8),((19,27),10.2)]),3); c=sU(np.maximum(c,y+1),F(g,4.)([((0,-3),1.8),((6,9),2.7),((18.5,27),4.0)]),1.2); ex=np.sqrt(((x+20)/7.5)**2+((y-15)/9)**2+(z/7)**2)*7-7; band=F(g)([((-3,4),2.6),((-16,11),2.2)]); T0=(25,33); 
    if kind=='tsh': c0=c; c=sU(F(g,3.)([((0,-34),2.6),((0,-18),3.4),((0,-2),1.8),((0,22),2.2)]),U(F(g,3.)([((0,22),2.3),((17,28),2.0)]),F(g,3.)([((0,22),2.3),((-17,28),2.0)])),1.6)
    if kind=='age':
        u=both(F(g),[((21,20),5.0),((25,24),4.6)]); c=9+0*(x+y+z); band=both(F(g),[((0,10),1.3),((20,19),1.8)]); vo=c; vl=c; T0=(27,27)
    out={}; cut=z                                        # keep z<0
    K=lambda f: I(f,cut); lim=lambda f: f
    en=np.where(y>-2,c-2.9*sm((y+3)/6)-.9,c-1.1); 
    if kind=='did' or kind=='bic' or kind=='uni': en=np.where(y>-2,c-2.2*sm((y+3)/6)-.8,c-1.1)
    if sept is not None: c=np.maximum(c,-sept); 
    tub=lambda s: tube([(s*T0[0],T0[1],-3),(s*(T0[0]+7),T0[1]+4,-3.5),(s*43,T0[1]+(3 if kind!='uni' else 4),-4)],[2.3,2.1,2.6],n=14,k=12)
    A=lambda k,m: out.setdefault(k,[]).append(m) if m is not None and len(m.faces) else None
    mu=np.maximum(en,u+1.0); wal=I(K(u),-(mu-.03))
    if sept is not None: st=np.maximum(np.maximum(sept,en-.02),u+1.0); A('u_'+kind,g.mesh(K(st),9000)); mu=np.maximum(mu,-(sept-.02))
    A('myo',g.mesh(I(wal,-(y+1.5)) if kind!='age' else wal,26000)); 
    if kind!='age': A('cer',g.mesh(I(wal,y+1.5),14000)); A('endo' if sept is not None else 'u_'+kind,g.mesh(I(I(K(mu),-c),-(y+.5)),20000)); A('canal',g.mesh(I(I(K(mu),-c),y+.5),9000)); A('vag',g.mesh(I(I(K(vo),-(vl)),-(u-.05)),16000))
    if ex is not None: 
        cc=np.sqrt(((x+20)/2.2)**2+((y-15.5)/3.8)**2+(z/1.4)**2)*1.4-1.4; A('horn',g.mesh(I(K(ex),-(cc-1.2)),7000)); A('endo',g.mesh(I(K(cc-1.2),-cc),3000))
    if band is not None: A('horn' if kind=='uni' else 'band',g.mesh(I(K(band),-(U(u,ex) if ex is not None else u)),4000))
    for s in (1,-1): 
        if kind=='uni' and s<0: A('tube',tube([(-25,20,-3),(-33,25,-3.5),(-43,24,-4)],[2.0,1.9,2.4],n=14,k=12)); continue
        A('tube',tub(s))
    return out
def pile(L,cols,dx,dy,fn,name):
    out=[]; rows=-(-len(L)//cols)
    for i,k in enumerate(L):
        for id_,ms in fn(k).items():
            for m in ms: out.append((id_,np.asarray(m.vertices)+[(i%cols-(cols-1)/2)*dx,((rows-1)/2-i//cols)*dy,0],np.asarray(m.faces),None))
        print(k,flush=True)
    pickle.dump(out,open(name+'.pkl','wb')); print(name,sum(len(q[2]) for q in out))
pile(['nor','arc','sep','csep','bic','did','uni','tsh','age'],3,98,98,tile,'uano')
def vt(kind):
    s_=.72; g=Grid((-30,-104,-20),(30,32,2),.42); x,y,z=g.x,g.y,g.z; ax=np.abs(x)
    class Q: pass
    q=Q(); q.x,q.y,q.z=x/s_,(y+20)/s_-20*0-27.8,z/s_; q.y=(y-2)/s_ ; u,c=prof(q); u=u*s_; c=c*s_; 
    di=1.0 if kind not in('imp','tra','obs') else 1.18; lo=-92
    wv=lambda a: P1(y,[-104,-92,-84,-60,-38,-26,-18,-14],a); 
    if kind in('imp',): A0=[9,11,17,21,21,20,16,12]; B0=[6,8,13,16,16.5,16,13,10]
    elif kind=='tra': A0=[10,11,11.5,12.5,18,19,16,12]; B0=[6,6.5,6.5,8,14,15,13,10]
    elif kind=='obs': A0=[10,11,12,17,18,18,16,12]; B0=[6,6.5,8,13,14,14,12.5,10]
    else: A0=[10,11,11.5,12,14,14.5,13.5,11]; B0=[6,6.5,6.5,7.5,10.5,11.5,11,9.5]
    a,b=wv(A0),wv(B0); e=lambda a,b:(np.sqrt((x/a)**2+(z/b)**2)-1)*np.minimum(a,b); rug=.5*np.sin(y*1.5+.5*np.sin(x*.7))*sm((-30-y)/6)*(1 if kind not in('imp',) else .3)
    vo=np.maximum(e(a+2.8,b+2.8),np.maximum(y+13,-92-y)); vl=np.maximum(e(a,b)+rug,np.maximum(y+16,-110-y)); mem=None; blood=None; out={}; A=lambda k,m: out.setdefault(k,[]).append(m) if m is not None and len(m.faces) else None; K=lambda f: I(f,z)
    if kind=='nor': mem=np.maximum(np.maximum(np.abs(y+89)-.6,vl),4.2-np.sqrt(x*x+(z*1.5)**2))
    if kind=='imp': mem=np.maximum(np.abs(y+89.5+.05*(ax**2))-1.0+0*x,e(a+.5,b+.5)); blood=np.maximum(np.maximum(vl+.25,-(y+88.3+.05*ax**2)),-(u-.1)); c=np.maximum(c-1.0,u+2.4)
    if kind=='tra': mem=np.maximum(np.abs(y+58)-1.7,e(a+.5,b+.5)); blood=np.maximum(np.maximum(vl+.25,-56.2-y),-(u-.1))
    if kind=='lon': mem=np.maximum(np.maximum(ax-1.1,vl-.6),np.maximum(-90-y,-(u-.1))); mem=np.maximum(mem,-(y+92)*1.)
    if kind=='obs': d=x-(3-P1(y,[-92,-74,-66,-50,-20,-10],[21,20,10,3,2.5,2.6])); mem=np.maximum(np.maximum(np.abs(d)-1.1,vl-.6),np.maximum(-74-y,-(u-.1))); blood=np.maximum(np.maximum(vl+.25,d+1.05),np.maximum(-79-y,-(u-.1)))
    if kind=='agn':
        vo=np.maximum(np.maximum(np.sqrt(x*x+z*z)-8.6,-92-y),y+78); vl=np.maximum(np.sqrt((x/5.2)**2+((y+92)/9)**2+(z/4)**2)*4-4,-200-y); A('band',g.mesh(K(np.maximum(np.sqrt(x*x+z*z)-1.7+.3*np.sin(y*.5),np.maximum(-79-y,y+3))),3000)); u=U(cap2(g,(12,9,0),(17,12,0),4.0,3.6),cap2(g,(-12,9,0),(-17,12,0),4.0,3.6)); A('myo',g.mesh(K(u),5000)); A('band',g.mesh(K(np.maximum(U(cap2(g,(0,2,0),(12,8,0),1.3,1.5),cap2(g,(0,2,0),(-12,8,0),1.3,1.5)),-u)),2500)); A('v_agn',g.mesh(I(K(vo),-vl),9000)); [A('tube',tube([(s*18,13,-2),(s*24,15.5,-2.5),(s*29,14,-3)],[1.5,1.4,1.7],n=12,k=10)) for s in(1,-1)]; return out
    en=np.maximum(np.where(y>0,c-2.2*sm((y+1)/5)-.6,c-.8),u+.8); w=I(K(u),-(en-.03)); 
    if kind=='obs':     # two uteri open into the two halves
        ch=lambda f,k: both(F(g,f,k),[((6.6,-20),6),((6.6,-5),6),((8.5,3),5.8),((16,20),7)]); u=np.maximum(ch(1.,2.5),-23.5-y); c=both(F(g,3.2),[((6.6,-26),1.6),((6.6,-12),2.2),((7.5,-1),1.4),((15.5,20),3.0)]); en=np.maximum(np.where(y>0,c-1.6*sm((y+1)/5)-.5,c-.7),u+.7); w=I(K(u),-(en-.03)); mem=np.maximum(mem,-(u-.05)); blood=np.maximum(blood,-(u-.1))
    A('myo',g.mesh(I(w,-(y-1)),18000)); A('cer',g.mesh(I(w,y-1),10000)); A('endo',g.mesh(I(I(K(en),-c),-(y-1.6)),11000)); A('canal',g.mesh(I(I(K(en),-c),y-1.6),5000)); vw=I(I(K(vo),-vl),-(u-.05)); 
    if mem is not None: vw=np.maximum(vw,-(mem-.02)); A('hymn' if kind=='nor' else 'v_'+kind,g.mesh(K(mem),7000))
    A('vag',g.mesh(vw,26000))
    if blood is not None: A('blood',g.mesh(np.maximum(blood,z+1.0),9000)); A('blood',g.mesh(np.maximum(np.maximum(c+.15,np.maximum(u+1.5,-22-y)),np.maximum(z+.6,(x-0) if kind=='obs' else -99+0*x)),4000))
    [A('tube',tube([(s*(17 if kind!='obs' else 21),23.5,-2),(s*23,26.5,-2.5),(s*29,25.5,-3)],[1.7,1.5,1.9],n=12,k=10)) for s in(1,-1)]; return out
pile(['nor','lon','tra','imp','obs','agn'],3,66,144,vt,'gano')
