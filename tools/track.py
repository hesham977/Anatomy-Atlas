import numpy as np,pickle,trimesh,cv2,re
from scipy import ndimage as nd
from canal import load,mesh,level
R=2000 # px per m (0.5 mm)
out={}
for body in('male','female'):
    M,buf=load(body,'skeletal'); T=[]; VB={}
    for p in M['parts']:
        if p['s']!='skeletal': continue
        n=p['n'];L=level(n)
        if L is None and not re.search(r'^Intervertebral disc|occipital bone|coccyx',n,re.I): continue
        v,f=mesh(p,buf); T.append((L,trimesh.Trimesh(v,f,process=True)))
        if L: VB[L]=(n,v.min(0),v.max(0))
    x0,z0=-.05,-.20 if body=='female' else -.12; W,H=200,300
    def mask(y):
        m=np.zeros((H,W),np.uint8)
        for L,t in T:
            if not t.bounds[0][1]<y<t.bounds[1][1]: continue
            s=t.section(plane_origin=[0,y,0],plane_normal=[0,1,0])
            if s is None: continue
            q=np.zeros((H,W),np.uint8)
            P=[np.round(np.c_[(e[:,0]-x0)*R,(e[:,2]-z0)*R]).astype(np.int32) for e in s.discrete if len(e)>3]
            cv2.fillPoly(q,P,1); cv2.polylines(q,P,True,1,1); m|=q
        return m
    s=.0; cur=None; path={}
    y6,sx,sz={'male':(1.400,-.0005,-.0543),'female':(1.322,-.0075,-.1279)}[body]; seed=((sz-z0)*R,(sx-x0)*R); m=mask(y6); print(body,'seed free radius mm',nd.distance_transform_edt(m==0)[int(seed[0]),int(seed[1])]/2)
    ytop=VB[1][2][1]+.004; ybot=VB[25][1][1]+.01
    for dr in(1,-1):
        cur=np.array(seed,float); vel=np.zeros(2); y=y6
        while ybot<y<ytop:
            m=mask(y); d=nd.distance_transform_edt(m==0); g=cur+vel*0.5; yy,xx=np.mgrid[0:H,0:W]; r2=(yy-g[0])**2+(xx-g[1])**2
            sc=np.minimum(d,16)-0.10*r2; sc[r2>36]=-99; j=np.unravel_index(sc.argmax(),sc.shape); new=np.array(j,float); vel=.6*vel+.4*(new-cur); cur=.35*cur+.65*new
            path[round(y,4)]=(cur[1]/R+x0,cur[0]/R+z0,d[j]/R); y+=dr*.001
    if body=='male':      # lower part: the gaps between the spines are wide, so keep a fixed distance behind the vertebral bodies
        for y in [q for q in path if q<1.165]:
            m=mask(y); c=m[:,99-2:99+3].max(1); lab,k=nd.label(c); L=max(range(1,k+1),key=lambda i:(lab==i).sum()) if k else 0
            zb=np.where(lab==L)[0].min(); below=np.where(c[:zb]>0)[0]; gap=(zb-below.max()) if len(below) else 99; path[y]=(-.0006,(zb-min(6 if y<.985 else 17,gap/2))/R+z0,min(17,gap/2)/R)
    ys=np.array(sorted(path)); P=np.array([path[q] for q in ys]); P[:,0]=nd.gaussian_filter1d(P[:,0],8); P[:,1]=nd.gaussian_filter1d(P[:,1],5)
    out[body]=(ys,P,VB); 
    for L in sorted(VB): 
        yc=(VB[L][1][1]+VB[L][2][1])/2; i=np.abs(ys-yc).argmin(); print(L,VB[L][0][:22],round(yc,3),P[i].round(4),end=' | ')
    print()
    # overview: sagittal picture
    im=np.zeros((int((ytop-ybot)*R)//2,H),np.uint8)
    for r in range(im.shape[0]):
        y=ytop-r*2/R; m=mask(y); xm=int((np.interp(y,ys,P[:,0])-x0)*R); im[r]=m[:,max(0,xm-1):xm+2].max(1)*110
        for w in(-1,0,1): im[r,int(np.clip((np.interp(y,ys,P[:,1])-z0)*R+w,0,H-1))]=255
    cv2.imwrite(f'track_{body}.png',cv2.resize(im,None,fx=1.0,fy=1.0))
pickle.dump(out,open('track.pkl','wb'))
