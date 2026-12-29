from vulf import *; import pickle,sys
# hymen: eight small vestibules
def hy(kind):
    g=Grid((-21,-21,-12),(21,21,9),.17); x,y,z=g.x,g.y,g.z; ax=np.abs(x); R=np.sqrt(x*x+(y*.93)**2); th=np.arctan2(y+3,x)
    S=-1.2+6.0*sm((np.sqrt((x/17)**2+((y)/19.5)**2)-.62)/.30)-1.5*sm((np.sqrt((x/17)**2+(y/19.5)**2)-.94)/.1)+.10*noise(g,1.0,3); b=(z-S)*.75
    r=np.sqrt((x/9.0)**2+((y+3)/9.8)**2); lum=np.maximum((r-1)*9+.35*np.sin(z*2.2+np.sin(x)),-(z+30)); b=sI(b,-lum,.9)
    me=np.sqrt((np.sqrt(x*x+((y-11.2)*.85)**2)-1.25)**2+(z+.9)**2)-.95; b=sU(b,me,.6); b=sI(b,-np.maximum(np.sqrt((x/.45)**2+((y-11.2)/.95)**2)*.45-.45,-(z+8)),.2)
    b=I(b,np.maximum((np.sqrt((x/19)**4+(y/20)**4)**.5-1)*19,-(z+10)))
    bul=0; rr=r*9.4; dy=y+3; hole=None; zc=-2.4-.05*(9-rr)*0
    if kind=='ann': hole=rr-4.1-.10*np.sin(5*th)
    if kind=='cre': hole=np.sqrt((x/6.6)**2+((dy-3.6)/6.6)**2)*6.6-6.6
    if kind=='fim': hole=rr-4.4-1.0*np.sin(12*th)-.35*np.sin(23*th+1); zc=zc+.75*np.cos(12*th)*sm((9-rr)/5)
    if kind=='sep': hole=np.maximum(rr-5.6,1.05+.02*dy**2-ax)
    if kind=='mic': hole=np.sqrt(x*x+(dy-5.0)**2)-.75
    if kind=='cri': P_=[(0,0),(3.3,1.2),(-3.1,1.6),(1.6,4.2),(-1.8,4.5),(2.2,-3.0),(-2.2,-2.9),(5.4,-1.8),(-5.5,-1.4),(0.1,-5.6),(5.0,3.9),(-5.1,4.4)]; hole=np.minimum.reduce(np.broadcast_arrays(*[np.sqrt((x-a)**2+(dy-c)**2)-(.72+.16*np.sin(i*2.1)) for i,(a,c) in enumerate(P_)]))
    if kind=='imp': bul=4.6
    if kind in('tor','rep'):
        cl=9*(x*0+y*0)+9
        for a0 in(-.62,np.pi+.55): d_=x*np.sin(a0)-dy*np.cos(a0); f_=x*np.cos(a0)+dy*np.sin(a0); cl=np.minimum(cl,np.maximum(np.abs(d_)-(.12+.17*np.maximum(f_-0,0)*0+.20*np.maximum(8.8-f_,0)),-f_))
        hole=np.minimum(rr-4.3-.1*np.sin(5*th),cl) if kind=='tor' else rr-4.0
    if kind=='cru': hole=np.sqrt((x/6.2)**2+((dy)/7.0)**2)*6.6-6.6-.2*np.sin(9*th)
    zc=zc+bul*(1-np.clip(r,0,1)**2)
    if kind=='car':
        h=np.minimum.reduce(np.broadcast_arrays(*[np.sqrt(((x-8.6*np.cos(a))/k)**2+((dy-9.3*np.sin(a))/k)**2+((z+2.0)/(1.15*k))**2)*1.25*k-1.25*k for a,k in((.35,1.9),(1.15,1.5),(2.1,2.0),(3.05,1.6),(3.85,2.1),(4.6,1.7),(5.45,2.0))]))+.12*noise(g,1.6,5)
    else:
        h=np.maximum((np.abs(z-zc)-.50)*.85,rr-9.6)
        if hole is not None: h=sI(h,-hole,.45)
    b=np.maximum(b,-(h-.02)); base=g.mesh(b,44000); hh=g.mesh(h,16000); return base,hh
out=[]
def knots(k):
    L=[]
    if k=='rep':
        for a0 in(-.62,np.pi+.55):
            e=np.array([np.cos(a0),np.sin(a0)]); n_=np.array([-e[1],e[0]])
            for r_ in(4.9,6.1,7.3,8.5): p=e*r_+[0,-3]; L.append(tube([(*(p-n_*1.25),-1.9),(*(p-n_*.6),-1.35),(*(p+n_*.6),-1.35),(*(p+n_*1.25),-1.9)],[.13]*4,n=8,k=8)); L.append(tube([(*(p+n_*.1),-1.3),(*(p+n_*.5+e*.6),-.8)],[.2,.07],n=7,k=4))
    if k=='cru':
        for a0 in np.linspace(0,2*np.pi,12,endpoint=False)+.26: e=np.array([np.cos(a0),np.sin(a0)]); p=np.array([6.4*e[0],7.2*e[1]-3]); L.append(tube([(*(p-e*.3),-2.3),(*(p+e*.7),-1.5),(*(p+e*1.9),-1.7)],[.14]*3,n=8,k=8)); L.append(tube([(*(p+e*.8),-1.4),(*(p+e*1.2+np.array([-e[1],e[0]])*.6),-.8)],[.2,.07],n=7,k=4))
    return join(L) if L else None
out2=[]
for i,k in enumerate(['imp','cru','tor','rep']):
    b,h=hy(k); q=knots(k)
    for id_,m in(('base',b),('h_'+k,h),('stitch',q)):
        if m is not None: m.vertices+=[(i%2-.5)*41,(.5-i//2)*44,0]; out2.append((id_,np.asarray(m.vertices),np.asarray(m.faces),None))
pickle.dump(out2,open('hymrep.pkl','wb'))
K=['ann','cre','fim','car','sep','mic','cri','imp']
for i,k in enumerate(K):
    b,h=hy(k); o=np.array([(i%4-1.5)*41,(.5-i//4)*44,0]); 
    for id_,m in(('base',b),('h_'+k,h)): m.vertices+=o; out.append((id_,np.asarray(m.vertices),np.asarray(m.faces),None))
pickle.dump(out,open('hymen.pkl','wb')); print('hymen',sum(len(q[2]) for q in out))
def board(name,L,cols,lo,hi,fr_,dx,dy,tris,h=.34,zlo=-9):
    out=[]; rows=-(-len(L)//cols)
    for i,(k,kw,mp) in enumerate(L):
        m,lab=vulva(lo=lo,hi=hi,h=h,fr_=fr_,zlo=zlo,tris=tris,**kw); o=np.array([(i%cols-(cols-1)/2)*dx,((rows-1)/2-i//cols)*dy-fr_[2],0]); lab=np.array([mp.get(a,a) for a in lab],object); out.append((np.asarray(m.vertices)+o,np.asarray(m.faces),lab)); print(k,set(lab),flush=True)
    pickle.dump(out,open(name+'.pkl','wb'))
Z=lambda k:{'gla':'c_'+k}
board('clit',[('typ',{},Z('typ')),('big',dict(cl=2.15),Z('big')),('sma',dict(cl=.52),Z('sma')),('phi',dict(cover=True),{'hoo':'c_phi','gla':'c_phi'}),('bif',dict(bif=True,cl=.85),Z('bif')),('age',dict(cl=0),{})],3,(-30,-28,-10),(30,46,26),(28.5,34.5,9),62,76,110000)
board('fgm',[('0',{},{}),('1',dict(cl=0,scar1=True),{'sca':'f_1'}),('2',dict(cl=0,lm=0,scar1=True,scar2=True),{'sca':'f_2'}),('3',dict(cl=0,lm=0,seal=True,scar1=False),{'sca':'f_3','opn':'f_o'})],4,(-36,-46,-10),(36,54,26),(34,48,4),73,100,120000)
V=lambda k:{'adh':'v_'+k,'cys':'v_'+k}
board('vano',[('nor',{},{}),('hyp',dict(lm=2.0),{'lmi':'v_hyp'}),('asy',dict(lm=.6,lm2=1.75),{'lmi':'v_asy'}),('adh',dict(adh=True),V('adh')),('cys',dict(cyst=True),V('cys')),('vir',dict(cl=2.1,lm=.35,pfus=True),V('vir'))],3,(-31,-36,-10),(31,46,34),(29.5,38.5,5),64,84,110000)
