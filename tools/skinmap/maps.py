"""Rules that give every point of the skin its dermatome and its cutaneous nerve.
The borders were written for this atlas from the descriptions in Moore (9th ed., tables 1.x, 3.1, 3.2, 7.1, 7.15, 8.4),
Gray's Anatomy for Students (5th ed., chapters 1, 6, 7, 8) and Snell (10th ed.); they follow the Foerster (clinical) pattern.
Points are given for the left half (x = distance from the midline); units: metres, y up, z forward."""
import numpy as np
from scipy.spatial import cKDTree
deg=np.degrees; clip=lambda v,a=0,b=1: np.clip(v,a,b); lerp=lambda a,b,t: a+(b-a)*t; sm=lambda t: (lambda q:q*q*(3-2*q))(clip(t))
class Body:
    def __init__(s,B,skin,sex='m'):      # B: name -> vertices of the bones; skin: vertices of the skin
        f=lambda *w,no=(): np.vstack([v for n,v in B.items() if any(k in n.lower() for k in w) and 'right' not in n.lower() and not any(k in n.lower() for k in no)])
        s.hum=f('left humerus'); s.rad=f('left radius'); s.uln=f('left ulna'); s.fem=f('left femur'); s.tib=f('left tibia'); s.fib=f('left fibula'); s.pat=f('left patella'); s.cal=f('left calcaneus')
        s.S=s.hum[s.hum[:,1]>s.hum[:,1].max()-.035].mean(0); s.E=s.hum[s.hum[:,1]<s.hum[:,1].min()+.02].mean(0); up=lambda v,d: v[v[:,1]>v[:,1].max()-d].mean(0); lo=lambda v,d: v[v[:,1]<v[:,1].min()+d].mean(0)
        s.W=(lo(s.rad,.012)+lo(s.uln,.012))/2; s.lat=lo(s.rad,.012)-lo(s.uln,.012)
        fin={'thumb':1,'index':2,'middle finger':3,'ring':4,'little finger':5}; toe={'big toe':1,'second toe':2,'third toe':3,'fourth toe':4,'little toe':5}; o={'first':1,'second':2,'third':3,'fourth':4,'fifth':5}
        def rays(tab,meta):
            P=[];K=[]
            for n,v in B.items():
                l=n.lower()
                if 'left' not in l: continue
                k=next((q for w,q in tab.items() if w in l and 'phalanx' in l),0) or next((q for w,q in o.items() if meta in l and w in l),0)
                if k: P.append(v); K+= [k]*len(v)
            return np.vstack(P),np.array(K)
        s.hp,s.hk=rays(fin,'metacarpal'); s.fp,s.fk=rays(toe,'metatarsal'); s.ht=cKDTree(s.hp); s.ft=cKDTree(s.fp)
        ax=lambda P,K,k: P[K==k]
        s.fax={k:np.linalg.svd(ax(s.fp,s.fk,k)-ax(s.fp,s.fk,k).mean(0),full_matrices=False)[2][0] for k in range(1,6)}
        s.hip=up(s.fem,.045); s.kn=lo(s.fem,.02); s.kt=(up(s.tib,.01)); s.an=lo(s.tib,.012)
        s.c1=B['Atlas'] if 'Atlas' in B else f('atlas','c1')
        th=lambda w,k: f(w+' '+k) ; O=['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
        vert=lambda i,k: f(f'{O[i-1]} {k} vertebra')
        s.vt=[vert(i,'thoracic')[:,1].max()-.006 for i in range(1,13)]; s.vl=[vert(i,'lumbar')[:,1].max()-.006 for i in range(1,6)]; s.c7=vert(7,'cervical')
        s.man=f('manubrium'); s.bst=f('body of sternum'); s.xi=f('xiphoid'); s.cla=f('left clavicle'); s.hb=f('left hip bone'); s.sac=f('sacrum','coccyx')
        s.y_ang=s.man[:,1].min(); s.y_xi=s.xi[:,1].min(); a=s.hb[(s.hb[:,2]>s.hb[:,2].max()-.055)&(s.hb[:,1]>s.hb[:,1].max()-.075)]; s.asis=a[a[:,2].argmax()]; pb=s.hb[(s.hb[:,0]<.035)&(s.hb[:,2]>s.hb[s.hb[:,0]<.035][:,2].max()-.045)]; s.zc=vert(12,'thoracic')[:,2].max()-.013; s.pub=pb[pb[:,1].argmax()]
        s.y_sym=s.pub[1]; s.y_umb=lerp(s.y_sym,s.y_xi,.44); s.anus=np.array([0,s.sac[:,1].min()-.018,s.sac[s.sac[:,1]<s.sac[:,1].min()+.012][:,2].mean()+.012])
        s.sex=sex; q=skin[(np.abs(skin[:,0])<.02)&(skin[:,1]<s.y_sym+.05)]; s.anus=q[np.linalg.norm(q-s.anus,axis=1).argmin()]*[0,1,1]; s.crotch=skin[np.abs(skin[:,0])<.006][:,1].min(); s.md=f('mandible'); s.tmp=f('left temporal bone'); s.nas=f('nasal bone'); s.occ=f('occipital bone'); s.y_nas=s.nas[:,1].min(); s.chin=s.md[s.md[:,2]>s.md[:,2].max()-.02][:,1].min()
        s.ear=np.array([s.tmp[:,0].max()+.005,s.tmp[:,1].min()+.028,0]); q=s.tmp[(s.tmp[:,0]>s.tmp[:,0].max()-.012)]; s.ear[2]=np.median(q[:,2])-.004; g=s.md[(s.md[:,0]>.035)]; s.gon=g[g[:,1].argmin()]
        limb=[s.hum,s.rad,s.uln,f('metacarpal','phalanx',no=('toe',)),s.fem,s.pat,s.tib,s.fib,np.vstack([s.fp,s.cal,f('left talus','left navicular','left cuboid','cuneiform','navicular bone of left')])]
        trunk=np.vstack([v for n,v in B.items() if any(k in n.lower() for k in('rib','vertebra','sternum','scapula','clavicle','sacrum','hip bone','costal')) and 'right' not in n.lower()]); head=np.vstack([s.md,s.occ,f('frontal bone','parietal bone','maxilla','zygomatic','temporal bone','nasal bone')])
        s.t=[cKDTree(v[::max(1,len(v)//6000)]) for v in limb+[trunk,head]]; s.O=O
    def frame(s,P,a,b,lat):
        d=b-a; L=np.linalg.norm(d); d=d/L; q=P-a; t=q@d/L; r=q-np.outer(q@d,d); f=np.array([0,0,1.]); f=f-d*(f@d); f/=np.linalg.norm(f); l=np.cross(d,f); l=l if l@lat>0 else -l; return t,deg(np.arctan2(r@l,r@f))   # 0 front, +90 lateral, -90 medial
    def parts(s,P):
        D=np.stack([t.query(P)[0] for t in s.t],1); arm=D[:,:4].min(1); leg=D[:,4:9].min(1); tr=D[:,9]; hd=D[:,10]
        x,y,z=P.T; k=np.full(len(P),'t',dtype='U1'); chinline=lerp(s.chin-.004,s.c1[:,1].min()-.012,clip((s.md[:,2].max()-z)/(s.md[:,2].max()-s.occ[:,2].min()-.03)))
        k[(y>chinline)]='h'; k[(y<=chinline)&(y>s.cla[:,1].max()+.012)&(x<.085)]='n'
        ta,_=s.frame(P,s.S,s.E,np.array([1.,0,0])); near=(D[:,0]<.085)|(D[:,1]<.060)|(D[:,2]<.060)|(D[:,3]<.032); isarm=near&(arm<tr)&(arm<leg)&(x>s.S[0]-.035)&(y<s.S[1]+.05); k[isarm&(k=='t')]='a'; k[(k=='a')&(D[:,1:3].min(1)<D[:,0])&(ta>.97)]='f'; k[(D[:,3]<D[:,1:3].min(1)-.004)&np.isin(k,['a','f'])]='w'; arm[~isarm]=9
        isleg=~isarm&(y<s.hip[1]+.03); k[isleg&(k=='t')&(y<s.anus[1]+.01)]='g'; k[(k=='g')&(D[:,6:8].min(1)<D[:,4])&(y<s.kn[1]+.03)]='l'; k[(D[:,8]<D[:,6:8].min(1))&(y<s.an[1]+.03)&np.isin(k,['l','g'])]='o'
        return k
    # ------------------------------------------------------------------ shared measures
    def meas(s,P,N):
        x,y,z=P.T; m={'x':x,'y':y,'z':z,'k':s.parts(P)}
        zc=s.zc; m['phi']=deg(np.arctan2(x/.15,(z-zc)/.11)); m['w']=sm((m['phi']-40)/110)
        m['ta'],m['aa']=s.frame(P,s.S,s.E,np.array([1.,0,0])); m['tf'],m['af']=s.frame(P,s.E,s.W,s.lat); m['tt'],m['at']=s.frame(P,s.hip*[1,1,1],s.kn,np.array([1.,0,0])); kc=(s.kt+s.fib[s.fib[:,1]>s.fib[:,1].max()-.01].mean(0))/2; ac=(s.an+s.fib[s.fib[:,1]<s.fib[:,1].min()+.01].mean(0))/2; m['tl'],m['al']=s.frame(P,kc,ac,np.array([1.,0,0]))
        m['ray']=s.hk[s.ht.query(P)[1]]; i=s.ft.query(P)[1]; m['toe']=s.fk[i]
        h1=s.fp[s.fk==1]; h5=s.fp[s.fk==5]; a=h1.mean(0); b=h5.mean(0); e=np.array([b[0]-a[0],0,b[2]-a[2]]); e/=np.linalg.norm(e); fd=np.cross(e,[0,1,0]); fd=fd if fd[2]>0 else -fd; tip=(s.fp@fd).max(); heel=(s.cal@fd).min(); m['ff']=(P@fd-heel)/(tip-heel); c0=s.cal.mean(0); lo_=lerp((c0@e)-.024,h1@e@np.ones(len(h1))/len(h1)-.012,clip(m['ff']/.65)); hi_=lerp((c0@e)+.024,(h5@e).mean()+.012,clip(m['ff']/.65)); m['fm']=(P@e-lo_)/(hi_-lo_); m['pl']=(N[:,1]<-.35)
        # the side of a digit: lateral (+) or medial (-) of the middle line of its own bones
        side=np.zeros(len(P))
        for k in range(1,6): q=m['toe']==k; Q=s.fp[s.fk==k]; side[q]=(P[q]-Q.mean(0))@np.cross([0,1,0],s.fax[k]*(1 if s.fax[k][2]>0 else -1))
        m['tside']=side; hs=np.zeros(len(P)); L=s.lat/np.linalg.norm(s.lat)
        for k in range(1,6):
            q=m['ray']==k; Q=s.hp[s.hk==k]; d=np.linalg.svd(Q-Q.mean(0),full_matrices=False)[2][0]; d=d if d[1]<0 else -d; l=L-d*(L@d); l/=np.linalg.norm(l); hs[q]=(P[q]-Q.mean(0))@l
        m['hside']=hs; pn=np.cross(s.lat,s.W-s.E); pn=pn/np.linalg.norm(pn); pn=pn if pn[2]>0 else -pn; m['palm']=N@pn
        ex,ey,ez=np.array([0,s.anus[1],0]),0,0; dx,dy=x/.118,(y-s.anus[1])/.128; m['r3']=np.hypot(dx,np.where(dy>0,dy,dy*2.1)); m['al3']=deg(np.arctan2(x,y-s.anus[1])); m['da']=np.linalg.norm(P-s.anus,axis=1)
        u=clip((x-s.pub[0])/(s.asis[0]-s.pub[0]),0,1.3); m['ing']=y-lerp(s.pub[1]-.006,s.asis[1],u)     # above (+) or below (-) the inguinal ligament
        return m
    def genital(s,m):
        if s.sex=='f': return (m['x']<.024+.10*clip(m['y']-s.crotch,0,.05))&(m['y']<s.crotch+.062)&(m['y']>s.crotch-.012)&(m['z']>s.anus[2]+.045)
        return (m['x']<.037)&(m['y']<s.y_sym-.012)&(m['y']>s.y_sym-.125)&(m['z']>s.pub[2]+.016+.022*clip((s.y_sym-.022-m['y'])/.03))
    def bands(s,m):
        A=[s.y_ang+.012]; xi=s.y_xi-.006; A+=[lerp(s.y_ang+.012,xi,q) for q in (.33,.60,.83,1.0)]; t10=s.y_umb+.026; A+=[lerp(xi,t10,q) for q in (.27,.52,.76,1.0)]; t11=s.y_umb-.022; A+=[t11,lerp(t11,s.y_sym,.36),lerp(t11,s.y_sym,.70)]    # upper borders of T2..T12, L1 in front
        B=[s.c7[:,1].min()+.004]+s.vt[2:]+[s.vl[0]]; L=[lerp(a,b,m['w']) for a,b in zip(A,B)]
        if s.sex=='f':   # the breast carries the skin of T4 and T5 down with it
            g=np.exp(-((m['x']-.085)/.045)**2)*(1-m['w']); L[3]=L[3]-.036*g; L[4]=L[4]-.012*g
        return L
    # ------------------------------------------------------------------ dermatomes
    def dermatome(s,P,N,m=None):
        m=m or s.meas(P,N); x,y,z,k=m['x'],m['y'],m['z'],m['k']; R=np.full(len(P),'',dtype='U3'); post=m['phi']>90
        def put(c,v): R[c&(R=='')]=v
        s.face(m,R); 
        n=k=='n'; put(n&(y>lerp(s.chin-.034,s.c1[:,1].min()-.03,m['w'])),'C2'); put(n&(y>lerp(s.chin-.068,s.c7[:,1].max()+.012,m['w'])),'C3'); put(n,'C4')
        # upper limb
        a=k=='a'; put(a&(y>s.S[1]+.004),'C4'); lat=(m['aa']>4)&(m['aa']<176); put(a&lat,'C5'); put(a&(m['ta']<.55+.05*np.sin(np.radians(m['aa']*2))),'T2'); put(a,'T1')
        f=k=='f'; lat=(m['af']>8)&(m['af']<168); put(f&(m['tf']>.72)&(np.abs(np.abs(m['af'])-180)<(m['tf']-.72)*130),'C7'); put(f&(m['tf']>.88)&(np.abs(m['af']-6)<(m['tf']-.88)*160),'C7'); put(f&lat&(m['tf']<.10+.10*np.cos(np.radians(m['af']-70))),'C5'); put(f&lat,'C6'); put(f&(m['tf']<.84),'T1'); put(f,'C8')
        w=k=='w'; put(w&(m['ray']==1),'C6'); put(w&np.isin(m['ray'],(2,3)),'C7'); put(w,'C8')
        # genital area and the rings of the perineum
        g=k!='x'; t=np.isin(k,['t','g']); put(t&(m['da']<.030),'S5'); put(t&(m['da']<.058),'S4'); put(t&s.genital(m),'S3'); put(t&(x<.016)&(y<s.anus[1]+.02)&(y>s.anus[1]-.035),'S4')
        q=t&post&(y<s.vl[0]); al=m['al3']; r=m['r3']; put(q&(r<1),'S3'); f5=clip(1-al/50); f4=clip(1-al/68); f3=clip(1-al/95); r5=1+.13*f5; r4=r5+.16*f4; r3=r4+.20*f3; up=y>s.anus[1]; put(q&up&(r<r5),'L5'); put(q&up&(r<r4),'L4'); put(q&up&(r<r3),'L3')
        T=(k=='t'); b=s.bands(m); names=['T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12','L1']; put(T&(y>b[0]),'C4')
        for i in range(11): put(T&(y>b[i+1]),names[i])
        lowL1=np.where(m['phi']<75,(m['ing']>-.046),y>lerp(s.asis[1]-.052,s.vl[1],sm((m['phi']-75)/95))); put((T|(k=='g'))&lowL1,'L1')
        # lower limb
        th=np.isin(k,['t','g']); at,tt=m['at'],m['tt']; A=np.abs(at); s2=np.where(at>0,A>lerp(128,132,clip(tt)),A>lerp(128,138,clip(tt))); put(th&s2&(y<s.anus[1]+.03),'S2')
        rad=np.radians(at); tb=np.where(A<=90,.40+.24*np.sin(rad),np.where(at>0,.64+.30*(A-90)/40,.16-.04*(A-90)/40)); put(th&(tt<tb),'L2'); kb=s.pat[:,1].min()-.004; put(th&(y>kb+.028*clip(np.sin(rad),0)-.030*clip(-np.sin(rad),0)),'L3')
        l=np.isin(k,['l','g','t']); tl,al=m['tl'],m['al']; put(l&(y>kb+.028*clip(np.sin(np.radians(al)),0)-.030*clip(-np.sin(np.radians(al)),0))&(np.abs(al)<132),'L3')
        c=lerp(20,-32,sm(tl)); w2=42*(1-clip((tl-.42)/.36)); put(l&(180-np.abs(al)<w2),'S2'); put(l&(al>0)&(al>180-62*sm((tl-.42)/.25))&(tl>.42),'S1'); put(l&(al<0)&(tl>.60)&(al<-180+34*sm((tl-.6)/.2)),'S1'); put(l&(al<c)&(al>-180+w2),'L4'); put(l&(al<0)&(al<c),'L4'); put(l,'L5')
        o=k=='o'; fm,ff=m['fm'],m['ff']; put(o&(ff<.17),'S1'); put(o&m['pl']&(ff<.24),'S1'); put(o&m['pl']&(fm>lerp(.45,.62,clip((ff-.2)/.5))),'S1'); put(o&(fm>lerp(.60,.86,clip((ff-.17)/.4)))&(m['toe']!=4),'S1'); put(o&(m['toe']==5)&(ff>.5),'S1'); hal=(m['toe']==1)&(ff>.62); put(o&hal&(m['tside']<0),'L4'); put(o&~hal&(ff<=.66)&(fm<lerp(.42,.13,clip((ff-.17)/.45))),'L4'); put(o,'L5')
        return R
    def face(s,m,R,nerve=False):
        x,y,z=m['x'],m['y'],m['z']; h=m['k']=='h'; ye=s.y_nas+(.020 if s.sex=='m' else .009); ex,ey,ez=s.ear; top=s.occ[:,1].max()
        # in front of a plane through both ears above; below the ear the border runs to the lower jaw, leaving its angle to C2/C3
        front=np.where(y>ey,z>ez-.012-.10*clip((y-ey)/.12)*0-.012*clip((y-ey-.05)/.05),z>lerp(ez+.006,s.gon[2]+.022,clip((ey-y)/(ey-s.chin))))
        f=h&front; tipz=s.nas[:,2].max(); ym=lerp(s.chin,s.y_nas,.42)
        dome=ye+.056-26*(z-(ez+.014))**2; v1=f&((y>ye)&~((y<dome)&(z<tipz-.058))|((x<.0085)&(y>s.y_nas-.022)&(z>tipz-.022))); 
        u=clip((tipz-.004-z)/((tipz-.004)-(ez+.01)));                       # 0 at the mouth, 1 at the ear
        v3=f&~v1&((y<ym+.075*sm((u-.16)/.62))|(z<ez+.030))
        lab=np.where(v1,'V1',np.where(v3,'V3',np.where(f,'V2','C2'))); R[h]=lab[h]
    # ------------------------------------------------------------------ cutaneous nerves
    def nerve(s,P,N):
        m=s.meas(P,N); x,y,z,k=m['x'],m['y'],m['z'],m['k']; D=s.dermatome(P,N,m); R=np.full(len(P),'',dtype='U4'); phi=m['phi']
        def put(c,v): R[c&(R=='')]=v
        F=np.full(len(P),'',dtype='U3'); s.face(m,F)
        for v in('V1','V2','V3'): put(F==v,v)
        h=k=='h'; ex,ey,ez=s.ear; put(h&(y<ey+.004)&(z>ez-.030),'gau'); put(h&(y<ey+.045)&(z>ez-.050)&(z<ez+.02)&(y<ey+.018),'gau'); put(h&(x>.026)&(((z-(ez-.034))/.055)**2+((y-(ey+.022))/.066)**2<1),'loc'); put(h&(y<ey+.02)&(z>ez-.075)&(x>.034),'loc'); put(h,'goc')
        n=k=='n'; zc=s.c7[:,2].mean()+.02; put(n&(z<zc-.024)&(x<.045),'prc'); put(n&(y>s.gon[1]-.02)&(z<ez+.01)&(x>.03),'gau'); put(n&(y>s.cla[:,1].max()+.022),'tcn'); put(n,'scl')
        back=(phi>90)&(x<lerp(.052,.085,clip((s.vt[1]-y)/(s.vt[1]-s.vl[0])))) ; t=k=='t'
        put(np.isin(k,['t','a'])&(D=='C4')&~(t&back&(x<.05)),'scl')
        # arm
        a=k=='a'; aa,ta=m['aa'],m['ta']; put(a&(y>s.S[1]+.004),'scl'); post=(np.abs(aa)>lerp(118,128,clip(ta))); put(a&(aa>-8)&(aa<150)&(ta<.50),'axi'); put(a&(ta<.36)&(aa<=-8),'icb'); put(a&(ta<.36),'pca'); put(a&post,'pca'); put(a&(aa>8),'ilc'); put(a,'mca')
        f=k=='f'; af,tf=m['af'],m['tf']; put(f&(np.abs(af)>148),'pcf'); put(f&(af>0),'lcf'); put(f,'mcf')
        w=k=='w'; ray=m['ray']; hs=m['hside']; palm=m['palm']; up=y>s.hp[(s.hk==3)][:,1].min()+.052    # not beyond the middle phalanges
        ul=(ray==5)|((ray==4)&(hs<0)); pal=palm>-.12; put(w&ul,'uln'); put(w&pal&(ray>1),'med'); put(w&pal&(hs<.006),'med'); tipd=(ray>1)&(y<np.array([0]+[lerp(s.hp[s.hk==q][:,1].min(),s.hp[s.hk==q][:,1].max(),.27) for q in range(1,6)])[ray]); put(w&tipd,'med'); put(w,'rad')
        # trunk
        g=np.isin(k,['t','g']); put(g&(m['da']<.058),'pud'); put(g&s.genital(m),'pud'); put(g&(x<.016)&(y<s.anus[1]+.02)&(y>s.anus[1]-.035),'pud'); put(t&back&(y>s.vl[0]),'prt')
        q=t&(phi>90)&(y<s.vl[0]); put(q&((x/.082)**2+((y-lerp(s.anus[1],s.vl[4],.56))/.072)**2<1),'mcl'); put(q&(y>s.anus[1]+.052+.35*np.maximum(x-.09,0)),'scn')
        b=s.bands(m); T=t&(y>b[10]); put(T&(phi<34),'icn'); put(T,'icl'); lat=phi>=34; low=np.where(phi<75,m['ing']>-.004,y>lerp(s.asis[1]-.01,s.vl[1],sm((phi-75)/95))); put(t&low&lat&(phi<112),'ihl'); put(t&low&(y>s.y_sym+.030),'iha'); put((t|(k=='g'))&(x<.050)&(m['ing']>-.035)&(phi<90),'iig'); put(g&(m['ing']>-.075)&(x>.045)&(x<lerp(s.pub[0],s.asis[0],.62))&(phi<80),'gfn')
        at,tt=m['at'],m['tt']; A=np.abs(at); g=np.isin(k,['t','g']); put(g&(phi>90)&(A>lerp(118,140,clip(tt)))&(y<s.anus[1]+.045),'pct'); put(g&(at>lerp(48,62,clip(tt)))&(tt<1.0),'lct'); put(g&(at<-62)&(at>-150)&(tt>.10)&(tt<.62),'obt'); put(g&(at<-62)&(tt<=.10),'iig'); kb=s.pat[:,1].min()+.006
        put(g&(y>kb)&(A<140),'fem'); l=np.isin(k,['l','g','t']); al,tl=m['al'],m['tl']; put(l&(np.abs(al)>140)&(tl<.16),'pct'); put(l&(al<lerp(10,-26,clip(tl)))&(al>-150),'sap'); put(l&(np.abs(al)>138)&(al>-181)&(tl<.60),'msu'); put(l&((al>138)|(al<-150))&(tl>=.60),'sur'); put(l&(tl<.60),'lsu'); put(l&(al>112)&(tl>.72),'sur'); put(l,'sfn')
        o=k=='o'; fm,ff,pl,toe,ts=m['fm'],m['ff'],m['pl'],m['toe'],m['tside']; put(o&(pl|(ff<.10))&(ff<.24)&(fm<.72),'mca2'[:4] if 0 else 'cal'); mp=(toe<4)|((toe==4)&(ts<0)); mp=np.where(ff>.62,mp,fm<.62); put(o&pl&mp,'mpl'); put(o&pl,'lpl'); put(o&(ff>.60)&(((toe==1)&(ts>.002))|((toe==2)&(ts<-.001)))&(ff<.97),'dfn'); put(o&(fm>lerp(.50,.86,clip((ff-.1)/.35))),'sur'); put(o&(toe==5)&(ts>0)&(ff>.5),'sur'); put(o&(ff<.62)&(fm<lerp(.55,.15,clip((ff-.1)/.4))),'sap'); put(o,'sfn')
        return R
