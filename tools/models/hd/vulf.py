"""Vulva and perineum of an adult, enlarged; for teaching. y towards the mons, z out of the body, millimetres. The labia are drawn apart so that the vestibule is seen."""
from sdf import *; import scipy.ndimage as nd, pickle, sys
sm=lambda t: np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)); G=lambda t,s: np.exp(-(t/s)**2)
from scipy.interpolate import PchipInterpolator as PC
def P1(q,a,b): return PC(a,b)(np.clip(q,min(a),max(a))).astype('f4')
def vulva(lo=(-64,-92,-26),hi=(64,84,34),h=.38,fr_=(62.5,86.5,-4),zlo=-20.5,tris=700000,lm=1.,cl=1.,bif=False,cover=False,hymen=True,seal=False,scar1=False,scar2=False,lm2=None,cyst=False,adh=False,pfus=False):
    S0=lambda a,b: float(np.interp(b,[20,34,46],[4,11.5,15]))
    g=Grid(lo,hi,h); x,y,z=g.x,g.y,g.z; ax=np.abs(x)
    # skin as a height over the plane
    def Hs(ax,y):
        low=sm((-26-y)/46); H=15*G(ax,46)*G(y-56,24)+0*ax
        H=H+15*sm((ax-27)/34)*(1-.75*sm((y-14)/56)); cx=P1(y,[-92,-40,0,40,84],[18,29,32,35,46]); H=H-4.2*G(ax-cx,3.4)*sm((66-y)/34)*sm((y+80)/36)
        H=H+low*(17*(1-G(ax,17))-3); H=H-5*sm((-y-60)/30)*G(ax,40)
        return H
    H=Hs(ax,y)
    ys=[-37,-31,-20,-6,10,24,36,46]; cx=P1(y,ys,[4.5,8.8,14.2,17.4,17.2,14.4,10.5,8.2]); am=P1(y,ys,[0,5.5,11.0,13.4,13.6,12.2,7.5,0]); wd=P1(y,ys,[5,6.2,7.6,8.4,8.5,8.0,7.2,7.0])
    maj=am*np.exp(-(np.abs(ax-cx)/wd)**2.4); cleft=P1(y,[-40,-34,-26,20,32,42],[0,-2.5,-6.5,-6.5,-3.0,0])*G(ax/np.maximum(cx-3,2.2),.95)
    wr=.07*np.sin((y*.8+ax*.5)*1.3+1.9*np.sin(ax*.45+y*.13)+1.2*np.sin(y*.21))*np.exp(-(np.abs(ax-cx)/wd)**2)*sm(am/8)
    # anus with its folds
    r=np.sqrt(x*x+(y+62)**2); th=np.arctan2(y+62,x); an=-5.5*G(r,5.2)+1.6*G(r-6.5,3.6)+.75*np.cos(th*15+.6*np.sin(th*4))*G(r-6.8,4.0)
    raph=.55*G(ax,.55)*sm((y+56)/5)*sm((-31-y)/4)
    S=H+maj+cleft+wr+an+raph+.07*noise(g,.42,2)+.035*noise(g,1.9,9)
    skin=(z-S)*.72
    # vestibule: a shallow floor
    E=(ax/8.8)**2+((y+1)/21.5)**2; floor=-3.2-1.1*G(y+18,4.2)*G(ax,5)+.8*G(y-16,5)
    ves=I((np.sqrt(E)-1)*8.0,-(z-floor)); body=sI(skin,-ves,1.3)
    # labia minora: thin folds from the hood to the fourchette
    ym=[-24.5,-22,-16,-6,6,15,22,27]; mc=P1(y,ym,[.4,2.6,6.9,9.5,9.4,7.0,4.2,2.6]); top=(lm if lm2 is None else np.where(x>0,lm,lm2))*P1(y,ym,[.5,2.6,7.4,12.6,14.8,14.2,12.6,10.6])+.55*np.sin(y*.62+.7*np.sign(x))+.28*np.sin(y*1.27+1.1*np.sign(x)); asy=1+.05*np.sign(x)
    tk=P1(z,[-6,0,8,15],[2.5,1.9,1.35,.9]); lean=mc+(.16 if lm<1.3 else .34)*(z-3)*asy+.5*np.sin(y*.47+z*.22+np.sign(x)*.8)*sm((z+1)/6)
    mino=np.maximum(np.maximum(np.abs(ax-lean)-tk,(z-top*asy)*.8),np.maximum((-24.6-y),(y-25))*.9); mino=np.maximum(mino,-(z+7)); mino=(mino if lm>.05 else mino*0+9)-.05*np.sin(y*1.5+z*.6)*sm((z-2)/6)
    fou=np.sqrt((np.sqrt(ax**2+((y+17)*1.0)**2)-7.0)**2+(z+.2)**2)-1.25; fou=I(fou,y+19.0)
    # clitoris: hood, glans, frenula
    CX=[(0,)] if not bif else [(-4.2,),(4.2,)]; hood=gl=shaft=fr=9*np.ones(1,'f4')*(x*0+y*0+z*0+1)
    def clit(cs,x0):
        X=x-x0; k=cs; hk=.45+.55*min(cs,1) if cs<1 else 1+.62*(cs-1); yT=23.6-(cs-1)*3.2; zT=13+(cs-1)*3.2
        hd=sU(capsule(g,(x0,40,9),(x0*1.0,29.5,12.6-(cs<1)*1.2),3.6*hk,4.6*hk),ball(g,(x0,27.2,13.4+(cs-1)*2.0-(cs<1)*.8),4.9*hk),2.2); fx=1.0 if x0==0 else .8
        sd=sU(capsule(g,(x0+3.0*fx,29,12.5),(x0+5.6*fx,20.5,12.2),2.0,1.4),capsule(g,(x0-3.0*fx,29,12.5),(x0-5.6*fx,20.5,12.2),2.0,1.4),.1); hd=sU(hd,sd,1.2)
        G_=np.sqrt((X/2.9)**2+((y-yT)/2.9)**2+((z-zT)/2.8)**2)*2.85-2.85*k
        if not cover: hd=sI(hd,-(G_-.55),.5); hd=I(hd,-(np.sqrt(X*X+(y-yT+3.0*k)**2+(z-zT-1.6*k)**2)-3.3*k))
        else: hd=sU(hd,ball(g,(x0,24.2,12.8),4.0),1.5); G_=G_+1.6
        sh=capsule(g,(x0,yT,zT-.5),(x0,24,4),2.4*k,3.0*max(k,.8)); f_=sU(capsule(g,(x0+1.4*k,yT-2,zT-.8),(x0+6.0,16.6,11.4),.95,.8),capsule(g,(x0-1.4*k,yT-2,zT-.8),(x0-6.0,16.6,11.4),.95,.8),.1); return hd,G_,sh,f_
    if cl>0:
        for (x0,) in CX: q4=clit(cl,x0); hood,gl,shaft,fr=[U(p,r) for p,r in zip((hood,gl,shaft,fr),q4)]
        if bif: hood=I(hood,-(ax-.9-.10*np.maximum(0,34-y)*0))
    # urethral and vaginal orifices
    um=(0,7.5); ru=np.sqrt(x*x+((y-um[1])*.8)**2); mea=np.sqrt((ru-2.0)**2+(z+2.8)**2)-1.5+.10*np.cos(np.arctan2(y-um[1],x)*7); uh=np.maximum(np.sqrt((x/.75)**2+((y-um[1])/1.5)**2)*.75-.75,-(z+22))
    vy=-7.6; rv=np.sqrt((x/5.6)**2+((y-vy)/7.6)**2); tv=np.arctan2((y-vy)/7.6,x/5.6); rug=.55*np.sin(z*1.75+.7*np.sin(x*.9))*sm((-z-5)/3); bul=1.9*G(ax,3.2)*sm((-z-4)/6)
    vh=np.maximum((rv-1)*6.3+rug+bul,-(z+60)); hym=np.maximum(np.abs(z+4.0+.5*np.sin(tv*5))-.55,np.maximum((rv-1.10)*6.3,((.60+.09*np.sin(tv*6+.4)+.06*np.sin(tv*11))-rv)*6.3))
    pu=np.sqrt((ax-2.6)**2+(y-3.9)**2)-.42; pu=np.maximum(pu,-(z+7)); bd=np.sqrt((ax-6.9)**2+(y+13.4)**2)-.55; bd=np.maximum(bd,-(z+9))
    T=sU(body,sU(mino,fou,1.0),1.5); T=sU(T,hood,1.4); T=sU(T,sU(gl,shaft,.8),.35); T=sU(T,fr,.7); T=sU(T,mea,.8) if not seal else T; T=(sU(sI(T,-vh,.7),hym,.55) if hymen else sI(T,-vh,.7)) if not seal else T; T=sI(T,-uh,.35) if not seal else T; T=sI(sI(T,-pu,.2),-bd,.25) if not seal else T
    sca=9*(x*0+y*0+z*0+1)
    if scar1: sca=U(sca,capsule(g,(0,34,S0(0,34)+.1),(0,20,-1.5 if not seal else 9.5),1.25,1.0)+.18*np.sin(y*2.6)); T=sU(T,sca,1.0)
    if scar2: s2=np.maximum(np.abs(np.sqrt((ax/9.8)**2+((y+1)/22.5)**2)-1)*9.8-1.0,-9+0*y); s2=np.maximum(s2,np.abs(z-(S+.1))-.9)+.12*np.sin(y*2.4); sca=U(sca,s2); T=sU(T,s2,.9)
    opn=9*(x*0+y*0+z*0+1)
    if seal:   # the labia joined over the vestibule; a small opening is left behind
        pl=np.maximum(np.maximum(ax-(cx*.92),np.abs(y-2)-31),np.abs(z-(8.6-.0065*(y-3)**2-.012*ax**2))-2.6); T=sU(T,pl,3.2); rid=np.maximum(np.abs(np.sqrt(ax**2+(z-(11.2-.0065*(y-3)**2))**2))-1.05-.22*np.sin(y*2.2)-.0*y,np.maximum(y-31,-17.5-y)); T=sU(T,rid,.9); sca=U(sca,rid); opn=np.sqrt((x/1.9)**2+((y+21.3)/2.7)**2)*2-2; T=sI(T,-np.maximum(opn,-z-6),.6)
    adf=9*(x*0+y*0+z*0+1); cyf=adf
    if adh: adf=np.maximum(np.maximum(ax-mc-1.6,np.maximum(-24-y,y-13+.10*ax**2)),np.abs(z-(5.6-.012*ax**2+.02*(y+5)))-.75); rp=np.sqrt(x*x+(z-6.5-.02*(y+5))**2)-.55; adf=sU(adf,np.maximum(rp,np.abs(y+5.5)-18),.5); T=sU(T,adf,.8)
    if pfus: adf=np.maximum(np.maximum(ax-cx*.95,np.abs(y+13)-24),np.abs(z-(8.4-.010*ax**2-.004*(y+8)**2))-2.8+.35*np.sin(y*1.5+.6*np.sin(ax*.7))); adf=sU(adf,np.maximum(np.sqrt(x*x+(z-11.4+.004*(y+8)**2)**2)-.9,np.abs(y+14)-22),.8); T=sU(T,adf,3.5); us=np.sqrt((x/2.2)**2+((y-13.2)/2.8)**2)*2.2-2.2; T=sI(T,-np.maximum(us,-z-8),.7)
    if cyst: cyf=np.sqrt(((x-13)/11.5)**2+((y+11)/12.5)**2+((z-5)/11.5)**2)*11.5-11.5; T=sU(T,cyf,4)
    # outline of the block: a rounded frame
    W_,H_,Y_=fr_[0],fr_[1],fr_[2]; fz=np.maximum(np.sqrt((x/W_)**4+((y-Y_)/H_)**4)**.5*W_-W_,-(z-zlo)); T=I(T,fz)
    m=g.mesh(T,tris)
    c=m.triangles_center; ix=((c-g.lo)/g.h).T; q=lambda f: nd.map_coordinates(np.broadcast_to(f,g.n).astype('f4'),ix,order=1,mode='nearest')
    X,Y,Z=c.T; AX=np.abs(X); lab=np.full(len(c),'skin',object)
    cr=P1(Y,[-92,-40,0,40,84],[18,29,32,35,46]); lab[(Y>33+.004*AX**2)&(AX<cr+5)&(Y<80)&(Z>-4)]='mon'
    mm=(np.exp(-(np.abs(AX-P1(Y,ys,[4.5,8.8,14.2,17.4,17.2,14.4,10.5,8.2]))/P1(Y,ys,[5,6.2,7.6,8.4,8.5,8.0,7.2,7.0]))**2.4)*P1(Y,ys,[0,5.5,11,13.4,13.6,12.2,7.5,0])>2.6)&(Y<37); lab[mm]='lma'
    near=lambda f,t: q(f)<t
    lab[(q(E)<1.02)&(Z<floor.max()+3.4)&(lab!='mon')]='ves'
    a=near(mino,.45); lab[a&(Z>-2.2)&(lm>.05)]='lmi'; lab[near(fou,.4)&(Y<-20)&(AX<7)]='fou'; lab[near(hood,.5)&(Z>5)]='hoo'; lab[near(fr,.35)&(Z>7)&(Y<21.6)]='fre'; lab[near(gl,.42)]='gla'
    lab[near(mea,.45)|(near(uh,.5))]='uro'; lab[near(vh,.7)&(Z<-4.4)]='vag'; lab[near(hym,.45)]='hym'; lab[near(pu,.5)&(Z<0)]='par'; lab[near(bd,.6)&(Z<2)]='bar'
    R=np.sqrt(X**2+(Y+62)**2); lab[R<11.5]='anu'; lab[(AX<8)&(Y<-35)&(Y>-50.4)&(lab=='skin')]='per'; lab[(lab=='ves')&(Y<-15.6)&(AX<5.2)]='fos'
    lab[near(adf,1.0 if pfus else .5)&(Z>3)]='adh'; lab[near(cyf,.9)&(Z>2)]='cys'; lab[(near(sca,.3))]='sca'; lab[near(opn,.7)&(Z>-6)&seal]='opn'
    if seal: lab[np.isin(lab,['ves','uro','vag','hym','par','bar','fos','lmi','fou','fre'])]='lma'
    lab[Z<zlo+.3]='cut'; lab[(np.abs((X/W_)**4+((Y-Y_)/H_)**4-1)<.02)]='cut'
    return m,lab

if __name__=='__main__':
    m,lab=vulva(); np.savez('vul_lab.npz',V=m.vertices,F=m.faces,lab=lab.astype(str))
    # pubic hair: thin curved strands on the mons and the outer side of the labia majora
    rs=np.random.RandomState(5); top_=trimesh.Trimesh(m.vertices,m.faces,process=False); vn=top_.vertex_normals; V=m.vertices
    def dens(p):
        X,Y=np.abs(p[:,0]),p[:,1]; mon=sm((Y-20)/20)*sm((67-Y+1.5*np.sin(X*.5))/20)*sm((P1(Y,[20,34,48,60],[26,35,43,47])-X)/20); lat=sm((X-13)/6)*sm((28-X)/9)*sm((Y+36)/40)*sm((46-Y)/18)*.42; return np.maximum(mon,lat)
    cand=np.flatnonzero((V[:,2]>-2)&(vn[:,2]>.25)&(dens(V)>0)); w=dens(V[cand]); pick=rs.choice(cand,4600,replace=False,p=w**1.3/(w**1.3).sum()); hv=[];hf=[];n=0
    for i in pick:
        p=V[i]; nn=vn[i]; L=rs.uniform(7,15); side=np.sign(p[0]) if abs(p[0])>.5 else rs.choice([-1,1]); d=np.array([-side*.35+rs.normal()*.55,-1+rs.normal()*.35,0]); d-=nn*(d@nn); d/=np.linalg.norm(d); b=np.cross(nn,d); k=rs.uniform(.6,1.5)*rs.choice([-1,1]); ph=rs.uniform(0,6); Q=[]
        for t in np.linspace(0,1,8): Q.append(p-nn*.4+nn*(L*.36*np.sin(min(t*1.9,1.6)))+d*L*t*.8+b*(k*1.7*np.sin(t*5.2+ph)-k*1.7*np.sin(ph)))
        Q=np.array(Q); wdt=np.linspace(.13,.04,8)
        for s in range(3):
            aa=2*np.pi*s/3; hv.append(Q+wdt[:,None]*(np.cos(aa)*b+np.sin(aa)*nn))
        for j in range(7):
            for s in range(3): a0=n+s*8+j; b0=n+((s+1)%3)*8+j; hf+=[(a0,b0,a0+1),(b0,b0+1,a0+1)]
        n+=24
    hv=np.vstack(hv); np.savez('vul_hair.npz',V=hv,F=np.array(hf)); import collections; print(collections.Counter(lab.tolist()),len(hf))
