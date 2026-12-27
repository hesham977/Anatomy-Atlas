"""Right kidney, front half taken away. Unit: 1 = 1 cm. x to the midline (hilum), y up, z towards the viewer; the cut is z = 0."""
from sdf import *
g=Grid((-3.9,-6.1,-2.35),(5.2,6.1,.12),.05); x,y,z=g.x,g.y,g.z; A=np.array
def bean(X,Y,Z,e=0): u=X-.052*Y*Y; r=np.sqrt((u/(2.95))**2+(Y/5.55)**2+(Z/2.05)**2); return (r-1)*2.45/np.maximum(.75,np.sqrt(np.clip(r,.4,2)))-e
hil=lambda X,Y,Z: (np.sqrt(((X-2.75)/2.35)**2+(Y/2.75)**2+(Z/1.15)**2)-1)*1.5
body=sI(bean(x,y,z),-(np.sqrt(((x-3.6)/1.35)**2+(y/1.55)**2+(z/1.5)**2)-1)*1.2,.5); sinus=hil(x,y,z); cut=z
C=A([1.25,0]); ang=np.radians([84,103,123,145,168,192,215,237,257,276]); e=lambda a:A([np.cos(a),np.sin(a)])
def march(f,a,s0,lim):
    s=s0
    while s<9 and f(C[0]+np.cos(a)*s,C[1]+np.sin(a)*s,0.)<lim: s+=.01
    return s
P=[]
for a in ang:
    s0=march(lambda X,Y,Z:-(-hil(X,Y,Z)),a,.05,-.02); s1=march(bean,a,s0,-.98); P.append((a,s0,s1))
pyr=[];tip=[]
for i,(a,s0,s1) in enumerate(P):
    d=e(a); L=s1-s0; s=(x-C[0])*d[0]+(y-C[1])*d[1]-s0; q=-(x-C[0])*d[1]+(y-C[1])*d[0]; t=np.clip(s/L,0,1.15); w=.17+(.50 if 2<i<7 else .47)*(L/1.5)**.5*np.clip(t,0,1)**.82; rr=np.sqrt(q*q+(z*1.0)**2)
    pyr.append(I((rr-w)*.9,s-L-.10+.22*(q/w)**2*.5,-s-.12*np.sqrt(np.clip(1-(rr/.2)**2,0,1))))
py=U(*pyr); strip=U(*[np.where(np.abs((np.arctan2(y-C[1],x-C[0])-a+np.pi)%(2*np.pi)-np.pi)<.22,np.abs(((np.arctan2(y-C[1],x-C[0])-a)*46)%1-.5)-.5,0.) for a,_,_ in P])*.022
py=I(py,cut+.035-strip*0+np.where(z>-.14,np.abs(((np.arctan2(y-C[1],x-C[0]))*26)%1-.5)*.07,0)); pap=U(*[I(q,((x-C[0])*np.cos(a)+(y-C[1])*np.sin(a))-s0-.42) for q,(a,s0,_) in zip(pyr,P)]); pap=I(pap,cut+.035); py=I(py,-(pap-.0))
deep=bean(x,y,z)+.98; par=I(body,-sinus,cut,-(U(*pyr)-.0)); cortex=I(par,-(deep)); col=I(par,deep)
cap=I(body-.075,-body,cut,-(sinus+.1)); 
# calyces, pelvis, ureter: hollow, cut open
minor=[];net=[]
hub=[A([2.55,1.75,-.1]),A([2.25,.05,-.15]),A([2.55,-1.75,-.1])]; own=[0,0,0,0,1,1,2,2,2,2]; pel=A([3.55,-.15,-.15])
for (a,s0,_),o in zip(P,own):
    d=e(a); b=A([*(C+d*(s0+.16)),-.05]); m=A([*(C+d*(s0-.32)),-.08]); minor.append((b,m,.33,.17)); net.append((m,hub[o],.17,.24))
seg=minor+net+[(h,pel,.27,.42) for h in hub]+[(pel,A([4.15,-.75,-.12]),.42,.26),(A([4.15,-.75,-.12]),A([4.35,-2.2,-.05]),.24,.17),(A([4.35,-2.2,-.05]),A([4.25,-6.3,0]),.17,.17)]
f=lambda L,k: (lambda Q: Q)(__import__('functools').reduce(lambda a,b:sU(a,b,k),[capsule(g,a,b,r0,r1) for a,b,r0,r1 in L]))
mi=I(f(minor+net,.12),-(U(*pyr)-.03)); mj=f([(h,pel,.27,.42) for h in hub],.2); pv=f(seg[-3:],.2); allc=sU(sU(mi,mj,.12),pv,.15); lum=allc+.075; zc=z+.02
w=I(allc,-lum,zc); isP=I(pv-.12,-(mj+.17)); isJ=I(mj-.02,-(pv+.1))
pelvis=I(w,U(pv-.02,-9+0*x) if 0 else pv-.03); major=I(w,mj-.03,-(pv-.03)); minr=I(w,-(mj-.03),-(pv-.03)); uret=I(pelvis,y+1.5); pelvis=I(pelvis,-(y+1.5))
fat=I(sinus+.03,body+.02,-(allc-.02),z+.24+.06*noise(g,3,2),-(U(*pyr)-.02))
# vessels on the cut surface
def pt(a,s,zz=.03): q=C+e(a)*s; return (q[0],q[1],zz)
def tree(off,dz,sc,x0,hubs):
    out={'main':[tube([(5.4,.62+off*2.2,.36+dz),(4.5,.55+off*2,.34+dz),(3.85,.4+off*1.6,.3+dz)],.19*sc,14,8)],'seg':[],'lobar':[],'arc':[],'rad':[]}
    gaps=[(P[i][0]+P[i+1][0])/2 for i in range(len(P)-1)]
    for k,ga in enumerate(gaps):
        h=hubs[0 if k<3 else 1 if k<6 else 2]; s0=(P[k][1]+P[k+1][1])/2; s1=(P[k][2]+P[k+1][2])/2; o=off*.55
        out['seg'].append(tube([(3.9,.42+off*1.6,.3+dz),h,(pt(ga,s0-.35)[0],pt(ga,s0-.35)[1],.16+dz*.6)],[.10*sc,.085*sc,.065*sc],10,7))
        n=A([-np.sin(ga),np.cos(ga)])*o; L=[A(pt(ga,s))+A([n[0],n[1],0]) for s in np.linspace(s0-.35,s1-.02,5)]; L[0][2]=.16+dz*.6; out['lobar'].append(tube(L,[.065*sc,.06*sc,.055*sc,.05*sc,.045*sc],9,5))
        for sg in(-1,1):
            j=k if sg<0 else k+1; aa=P[j][0]; tq=np.linspace(ga,aa+(ga-aa)*.12,7); R=np.linspace(s1,P[j][2]+.14,7)+off*.32; arc=[pt(q,r+.03*np.sin(i)) for i,(q,r) in enumerate(zip(tq,R))]; out['arc'].append(tube(arc,np.linspace(.045,.028,7)*sc,8,4))
            for i in range(0,7): 
                q=arc[i]; aa2=np.arctan2(q[1]-C[1],q[0]-C[0])+off*.05; r0=np.hypot(q[0]-C[0],q[1]-C[1]); rE=march(bean,aa2,r0,-.13); out['rad'].append(tube([q,pt(aa2+.006,(r0+rE)/2),pt(aa2,rE)],[.02*sc,.017*sc,.011*sc],6,3))
    return {k:join(v) for k,v in out.items()}
ar=tree(.12,.0,1.0,0,[(2.9,1.35,.28),(2.6,.35,.28),(2.9,-1.1,.28)]); ve=tree(-.12,.16,1.32,0,[(3.0,1.05,.42),(2.7,-.1,.42),(3.0,-1.35,.42)])
D=lambda f,n: g.mesh(f,n); a5=P[4][0]; mid=(P[4][2]+march(bean,a5,.5,0))/2; ca=(P[3][0]+P[4][0])/2
parts=[('capsule',D(cap,26000),(*(C+e(P[6][0])*(march(bean,P[6][0],.5,0)+.03)),0)),('cortex',D(cortex,60000),(*(C+e(P[2][0])*(P[2][2]+.55)),0)),('column',D(col,40000),(*(C+e((P[7][0]+P[8][0])/2)*(P[7][1]+.95)),0)),('pyramid',D(py,70000),(*(C+e(P[5][0])*(P[5][1]*.35+P[5][2]*.65)),-.02)),('papilla',D(pap,16000),(*(C+e(P[6][0])*(P[6][1]+.12)),0)),
 ('minor',D(minr,40000),(minor[7][0][0]*.4+minor[7][1][0]*.6,minor[7][0][1]*.4+minor[7][1][1]*.6-.12,-.02)),('major',D(major,20000),(2.95,-1.15,-.02)),('pelvis',D(pelvis,20000),(3.75,-.62,-.05)),('ureter',D(uret,14000),(4.3,-4.4,0)),('fat',D(fat,40000),(2.0,2.05,-.25)),
 ('art',join([ar['main'],ar['seg']]),(4.7,.82,.5)),('lobar',ar['lobar'],pt(ca,(P[3][1]+P[3][2])/2)),('arc',ar['arc'],pt(P[1][0]+.12,P[1][2]+.2)),('rad',ar['rad'],pt(P[8][0]+.1,P[8][2]+.6)),('vein',join([ve['main'],ve['seg'],ve['lobar'],ve['arc'],ve['rad']]),(4.8,.36,.75))]
print([(round(np.degrees(a)),round(s0,2),round(s1,2)) for a,s0,s1 in P])
print('empty:',[i for i,m,_ in parts if m is None])
if __name__=='__main__': pack('kidney',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
