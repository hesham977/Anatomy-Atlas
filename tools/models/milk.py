"""Deciduous dentition: the 20 teeth, each made from the matching permanent tooth of the body (BodyParts3D) brought to the mean size of the deciduous tooth
(crown and root length, mesiodistal and labiolingual width) and set on the arch of a child of 3 to 6 years. The roots of the molars are spread as they are over the permanent germs."""
from sdf import *; import sys,json
sys.path.insert(0,'/home/claude/fine'); from br import B
A=np.array
# length, crown height, mesiodistal and labiolingual width of the crown in mm (Wheeler); source tooth; its own crown share of the length
SZ={'u1':(16.0,6.0,6.5,5.0,'Right upper central permanent incisor tooth',10.5/23.5),'u2':(15.8,5.6,5.1,4.0,'Right upper lateral permanent incisor tooth',9/22),'u3':(19.0,6.5,7.0,7.0,'Right upper permanent canine tooth',10/27),
 'u4':(15.2,5.1,7.3,8.5,'Right upper second permanent molar tooth',7/18),'u5':(17.5,5.7,8.2,10.0,'Right upper first permanent molar tooth',7.5/19.5),
 'l1':(14.0,5.0,4.2,4.0,'Right lower central permanent incisor tooth',9/21.5),'l2':(15.0,5.2,4.1,4.0,'Right lower lateral permanent incisor tooth',9.5/23.5),'l3':(17.5,6.0,5.0,4.8,'Right lower permanent canine tooth',11/27),
 'l4':(15.8,6.0,7.7,7.0,'Right lower second permanent molar tooth',7/20),'l5':(18.8,5.5,9.9,8.7,'Right lower first permanent molar tooth',7.5/21.5)}
ORD=['central permanent incisor','lateral permanent incisor','permanent canine','first permanent premolar','second permanent premolar','first permanent molar','second permanent molar']
def cen(j): return A([B.m(f'Right {j} {o} tooth')[0].mean(0) for o in ORD])
def local(k):
    L,cr,md,bl,src,share=SZ[k]; jaw='upper' if k[0]=='u' else 'lower'; v,f=B.m(src); c=v.mean(0); C=cen(jaw); i=[o in src for o in ORD].index(True); t=C[min(i+1,6)]-C[max(i-1,0)]
    u=np.linalg.svd(v[::3]-c,full_matrices=False)[2]; a=u[np.argmax(np.abs(u[:,1]))] if k[1] in '45' else u[0]; a=a*np.sign(a[1])*(1 if jaw=='upper' else -1)     # towards the root tip
    t-=a*(t@a); t/=np.linalg.norm(t); b=np.cross(a,t); out=c-A([-3.5,c[1],C[:,2].min()]); b*=np.sign(b@out); q=np.c_[(v-c)@t,(v-c)@b,(v-c)@a]                  # distal, buccal, apical
    q[:,2]-=q[:,2].min(); T=q[:,2].max(); h=q[:,2]/T; w=np.where(h<share,h/share*cr,cr+(h-share)/(1-share)*(L-cr)); K=(h<share*.95)
    for j,s in ((0,md),(1,bl)): lo,hi=q[K,j].min(),q[K,j].max(); q[:,j]=(q[:,j]-(lo+hi)/2)*s/(hi-lo)
    x=np.clip((h-share)/(1-share),0,1)
    neck=1-.07*np.exp(-((h-share)/.07)**2); q[:,0]*=neck; q[:,1]*=neck                                                                                      # tight neck of a deciduous tooth
    if k[1] in '45': g=1+.42*np.sin(np.pi*np.clip(x*1.0,0,1))**1.0*(x>0)+.12*x; q[:,0]*=g; q[:,1]*=1+(g-1)*.55
    q[:,2]=w; return q,(f if np.linalg.det(np.c_[t,b,a])>0 else f[:,::-1])
# arch: half ellipse; teeth follow each other with small spaces, the wide ones (primate spaces) mesial to the upper and distal to the lower canine
def arch(jaw):
    a,b=(22.8,29.5) if jaw=='u' else (20.4,27.0); th=np.linspace(0,np.pi/2*1.12,900); P=np.c_[a*np.sin(th),b*np.cos(th)]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; return P,s
G=[]; parts=[]; NX={}; S=.5
for jaw in 'ul':
    P,s=arch(jaw); pos=.35; row=[]
    for n in '12345':
        k=jaw+n; md=SZ[k][2]; pos+={'u3':1.3,'l4':1.2}.get(k,.35); m=pos+md/2; pos+=md; p=A([np.interp(m,s,P[:,0]),np.interp(m,s,P[:,1])]); q0=A([np.interp(m+.6,s,P[:,j]) for j in (0,1)])-A([np.interp(m-.6,s,P[:,j]) for j in (0,1)]); d=q0/np.linalg.norm(q0); row.append((k,p,d))
    for k,p,d in row:
        q,f=local(k); up=1 if jaw=='u' else -1; D=A([-d[0],0,d[1]]); O_=A([-d[1],0,-d[0]]); O_*=np.sign(O_@A([-p[0],0,p[1]+1e-6])) or 1                                                                        # right side of the body: x < 0
        tip={'1':.16,'2':.13,'3':.08}.get(k[1],0.); y=A([0,up,0])-O_*tip*1.0; y/=np.linalg.norm(y); v=A([-p[0],0,p[1]])+q[:,:1]*D+q[:,1:2]*O_+q[:,2:]*y; v[:,1]+=up*(-1.0 if jaw=='u' else -.6)+(3.6 if jaw=='u' else -3.6)
        flip=np.linalg.det(np.c_[D,O_,y])<0; F=f[:,::-1] if flip else f; V=v*S; m=join([trimesh.Trimesh(V,F,process=False),trimesh.Trimesh(V*[-1,1,1],F[:,::-1],process=False)])
        c=(A([-p[0],0,p[1]])+O_*SZ[k][3]*.5); c[1]=v[:,1].mean()-up*4.6; parts.append((k,m,[(c*S).round(2).tolist(),((c*S)*[-1,1,1]).round(2).tolist()])); NX[k]=(p,O_)
# gum: a band around the necks and roots
def gum(jaw):
    P,s=arch(jaw); up=1 if jaw=='u' else -1; g=Grid((-16,-12 if jaw=='l' else 2.2,-3),(15.5,-2.2 if jaw=='l' else 12,19.5),.16); tot=.35+sum(SZ[jaw+n][2] for n in '12345')+1.2+.35*5
    k=s<tot+1.2; R=P[k][::14]; L=[(-p[0]*S,0,p[1]*S) for p in R[::-1]]+[(p[0]*S,0,p[1]*S) for p in R[1:]]; L=A(L); d=np.full(g.x.shape,1e9,np.float32)
    for i in range(len(L)-1): d=np.minimum(d,capsule(type('G',(),dict(x=g.x,y=g.y*0,z=g.z)),L[i],L[i+1],0))
    y0=(3.6-1.0+5.6)*S*up if jaw=='u' else -(3.6-.6+5.2)*S; h=(g.y-y0)*up; w=2.75+.12*np.clip(h,0,9)-.9*np.exp(-np.clip(h,0,9)/.5); return g.mesh(sI(d-w,sI(-h-.25*np.cos(d),h-5.6,.6),.7),26000)
parts+=[('gumu',gum('u'),(0,7.6,16.2)),('guml',gum('l'),(0,-7.4,14.6))]
if __name__=='__main__': pack('milk',parts); [print(i,len(m.faces),m.bounds.round(1).tolist()) for i,m,_ in parts]
