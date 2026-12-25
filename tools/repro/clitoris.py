# erectile tissue of the vulva (clitoris and bulbs of the vestibule) as one clean, high-resolution dissection
from female import *
import trimesh
def sm_(g,n=12):          # uniform smoothing, shrink corrected
    from scipy.sparse import coo_matrix,diags
    t=trimesh.Trimesh(*g,process=True); v=np.asarray(t.vertices,float); f=np.asarray(t.faces); e=np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]; A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(len(v),)*2).tocsr(); A.data[:]=1; W=diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
    for k in range(n//3): v=v+.4*(W@v-v); v=v-.36*(W@v-v)
    return v,f
sx_=lambda L:[(x0+a,b,c) for a,b,c in L]
def two(L,r,**k): s=tube(sx_(L),r,**k); return s,S(lambda p:s(np.c_[2*x0-p[:,0],p[:,1:]]),[2*x0-s.hi[0],s.lo[1],s.lo[2]],[2*x0-s.lo[0],s.hi[1],s.hi[2]])
nz=lambda p,f,a:a*(np.sin(p[:,0]*f+1.7*np.sin(p[:,1]*f*.7))*np.sin(p[:,1]*f*.9+np.sin(p[:,2]*f))*np.sin(p[:,2]*f*.8+1.1*np.sin(p[:,0]*f*.6)))
def clitoris():
    pre='RK_'; a=lambda id,n,s,c,h=.28,fc=12000,k=12:add(pre+id,n,sm_(solid(s,h,fc),k),c)
    def LL(id,n,s,c,h=.28,fc=9000,k=12,g=None):
        v,f=g or sm_(solid(s,h,fc),k); add(pre+id+'_R','Left '+n,(v,f),c); add(pre+id+'_L','Right '+n,(np.c_[2*x0-v[:,0],v[:,1:]],f[:,::-1]),c)
    MED=[(0,762.5,-47),(0,769.5,-40),(0,774.5,-32),(0,772.5,-24.5),(0,765,-22),(0,757.5,-24)]
    off=lambda L,d:[(d,y,z) for _,y,z in L]
    c1,c2=two(off(MED,2.0),[3.2,3.5,3.4,3.3,3.1,2.7],n=90); BO=smin(c1,c2,1.0)
    k1,k2=two([(1.6,763.5,-46),(6.5,762,-50.5),(13.5,759.5,-59),(20.5,756.5,-69.5),(26.5,754,-81),(30,752.5,-91),(31.5,751.8,-97)],[3.2,3.9,4.2,4.0,3.3,2.1,.6],n=120)
    med=half((-1,0,0),-x0); cap_=half((0,-.707,-.707),-(764.5*.707-44.5*.707))
    a('cb','Body of clitoris (corpora cavernosa)',BO,'#c9566f',.25,12000); LL('cr','crus of clitoris',(k1&med)-BO.grow(.05),'#c04a63',.28,11000)
    gc=np.array([x0,751.3,-26.6]); R=np.array([(1,0,0),(0,.94,.34),(0,-.34,.94)]); gl=ell(gc,(3.9,4.6,3.7),R); co=ell(gc+[0,2.1,.7],(4.3,2.3,4.1),R); G=smin(gl,co,1.4); cl=tube([gc+[0,-5,-3.6],gc+[0,-1.5,-4.2]],.9,n=20); a('cg','Glans of clitoris',(G-cl)-BO.grow(-.3),'#dd4f6a',.2,7000)
    hd=smin(ell(gc+[0,3.2,.6],(6.0,5.2,5.8),R),tube([(x0,766,-21.5),(x0,758,-22.8)],[3.9,5.3],n=30),2.2); inn=G.grow(.55)|BO.grow(.25); mouth=half((0,.94,.10),751.4*.94-26.6*.10); a('ho','Prepuce (hood) of clitoris',((hd-inn)&half((0,1,0),768))&half((0,-.955,-.10),-(750.9*.955-26.6*.10)),'#e3a398',.22,9000)
    LL('fr','frenulum of clitoris',None,'#e8b0a6',g=pipe(sx_([(.8,748.2,-30.2),(1.7,746.9,-32),(3,745.9,-34.6),(4,745.3,-37.2)]),[.75,.8,.65,.3],24,8))
    b1,b2=two([(1.7,757,-42.5),(5.6,755.2,-47),(10.2,753.2,-55),(13.1,752,-64.5),(13.4,751.6,-73)],[1.9,3.4,5.5,6.7,5.6],n=110,flat=(.86,(0,1,0)))
    uo=[(0,778,-58),(0,764,-55.5),(0,752,-53.2),(0,746.2,-52.4)]; UO=tube(sx_(uo),[3.3,3.3,3.1,3.0],n=60); UL=tube(sx_(uo+[(0,743.5,-52)]),[1.0,1.0,1.0,1.3,2.3],n=70)
    vp=[(0,786,-89),(0,770,-79),(0,757,-71),(0,750,-67.6),(0,745.6,-66)]; VOu=loft(sx_(vp),[13.5,12.2,8.0,7.1,7.3],[6.8,7.4,8.7,9.3,9.4],X); VLu=loft(sx_(vp+[(0,741,-64.5)]),[11.3,9.9,5.9,5.0,5.5,7.2],[3.6,4.4,6.4,7.1,7.6,9.2],X)
    rg=S(lambda p:VLu(p)+.38*np.maximum(0,np.sin(p[:,1]*2.0+.6*np.sin(p[:,0]*.6)))*np.clip((p[:,1]-748)/6,0,1),VLu.lo,VLu.hi)
    BU=(b1&med)-VOu.grow(.15)-UO.grow(.15); LL('bu','bulb of vestibule',S(lambda p:BU(p)+nz(p,1.1,.16),BU.lo,BU.hi),'#cf7488',.28,12000); a('bc','Commissure of bulbs',tube(sx_([(-2.6,757.3,-42.4),(0,758.2,-40.6),(2.6,757.3,-42.4)]),[1.5,1.7,1.5],n=30)-b1-b2,'#c0637a',.2,2500)
    ub=(UO&half((0,1,0),776))-UL; lip=tube([(x0+3.0*np.cos(t),745.9+.5*np.cos(2*t),-52.4+3.3*np.sin(t)) for t in np.linspace(0,2*np.pi,40)],.95,n=80); a('ur','Female urethra',smin(ub,lip,1.0)-UL,'#d23a50',.22,8000)
    vb=(VOu&half((0,1,0),784))-rg; vl=tube([(x0+6.5*np.cos(t),745.4+.6*np.cos(2*t),-66+8.6*np.sin(t)) for t in np.linspace(0,2*np.pi,60)],1.35,n=120); a('vg','Vagina (lower part)',(smin(vb,vl,1.4)-rg)-UO.grow(.05),'#c4304a',.26,16000)
    hy=[]
    for i in range(11): t=2*np.pi*(i+.3)/11; c=np.array([x0+5.3*np.cos(t),747.2+.4*np.sin(3*t),-66.5+7.2*np.sin(t)]); hy.append(solid(ell(c,(1.0,1.5+.4*np.sin(2.3*i),1.1)),.2,260))
    add(pre+'hy','Hymen (carunculae hymenales)',join(hy),'#ec9aa0')
    gv=ell((x0+12.6,749.6,-82),(3.4,3.0,3.9)); g2=S(lambda p:gv(p)+nz(p,2.3,.55),gv.lo-.6,gv.hi+.6)-b1.grow(.1); LL('gv','greater vestibular (Bartholin) gland',g2,'#e8b63a',.2,4000,6); LL('gd','duct of greater vestibular gland',None,'#f3da86',g=pipe(sx_([(10.6,748,-79.6),(8.9,746.2,-76.2),(7.6,745.3,-73),(6.7,744.9,-71)]),[.6,.55,.5,.5],24,8))
    # suspensory ligament, dorsal nerves and vessels
    a('sl','Suspensory ligament of clitoris',S(lambda p:(lambda u:np.maximum(np.maximum(np.abs(p[:,0]-x0)-(.7+.05*(p[:,1]-776)),np.abs(p[:,2]-(-33.5-.32*(p[:,1]-776)))-(3.1+.16*(p[:,1]-776))),np.maximum(774.5-p[:,1],p[:,1]-793)))(0),[x0-3,773,-48],[x0+3,794,-26])-BO,'#e4d3b0',.3,3000,20)
    C_=curve(MED,90); Tn=np.gradient(C_,axis=0); Tn/=np.linalg.norm(Tn,axis=1)[:,None]; D=np.cross(Tn,[1.,0,0]); D*=np.sign((D@np.array([0,1.,1.])).sum()); rr=np.interp(np.arange(90),[0,45,89],[4.1,4.2,3.6]); pt=lambda i,ang,e=0:np.array([x0,0,0])+C_[i]+(rr[i]+e)*np.cos(ang)*D[i]+np.array([1.,0,0])*((rr[i]+e)*1.18*np.sin(ang))
    ix=[8,20,34,48,60,72,82]
    top=lambda dx,h:[(x0+dx+31,756.5+h,-93),(x0+dx+26.3,759+h,-81),(x0+dx+20.2,762+h,-69.5),(x0+dx+13.2,765+h,-58.5),(x0+dx+7.4,767+h,-50.5)]
    def br(P,r,n=90): return pipe(P,r,n,9)
    N=top(0,.6)+[tuple(pt(i,.95,.55)) for i in ix]; ng=[br(N,[.95,.95,.95,.95,.9,.9,.85,.8,.75,.7,.6,.5])]
    for i,da in((40,.5),(52,.55),(64,.6),(74,.5)): ng.append(br([tuple(pt(i,.95,.5)),tuple(pt(i+5,.95+da*.6,.45)),tuple(pt(i+11,.95+da*1.5,.35))],[.45,.35,.15],14))
    LL('dn','dorsal nerve of clitoris',None,'#f0cf4a',g=join(ng)); A=top(-1.9,.9)+[tuple(pt(i,.5,.5)) for i in ix]; LL('da','dorsal artery of clitoris',None,'#d8332c',g=br(A,[.8,.8,.8,.75,.75,.7,.7,.65,.6,.5,.45,.35]))
    add(pre+'dv','Deep dorsal vein of clitoris',br([(x0,781,-52),(x0,776.5,-45)]+[tuple(pt(i,0,.45)) for i in ix[1:]],[1.25,1.2,1.1,1.05,1,.9,.75,.6]),'#3f67c8')
if __name__=='__main__':
    import time; t=time.time(); OUT.clear(); clitoris(); pickle_=__import__('pickle'); pickle_.dump(OUT,open('/home/claude/rep/clitoris.pkl','wb')); print(len(OUT),[(o[0],len(o[2])) for o in OUT],round(time.time()-t))
