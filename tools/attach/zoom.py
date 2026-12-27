from reg import *
def zoom(sc,d,c,half,fn,W=620,hue=True,step=62,up=(0,1,0)):
    V,F,Nn,col,lab=colour(sc,hue); c=np.array(c,float); dd=np.array(d,float); dd/=np.linalg.norm(dd); r=np.cross(up,dd); r/=np.linalg.norm(r); u=np.cross(dd,r); P=(V-c); k=(np.abs(P@r)<half*1.5)&(np.abs(P@u)<half*1.5); keep=k[F].any(1); lo=np.array([c@r-half,-(c@u)-half,0]); hi=np.array([c@r+half,-(c@u)+half,0])
    im,pr=view([(V,F[keep],Nn,col)],dd,up,W,W,box=(lo,hi)); s=(W-10)/(2*half); ids=np.unique(F[keep]); xy,z=pr(V[ids]); f=Nn[ids]@dd>.05
    for y in range(step//2,W,step):
        for x in range(step//2,W,step):
            q=np.nonzero(f&(np.hypot(xy[:,0]-x,xy[:,1]-y)<5))[0]
            if len(q): j=ids[q[z[q].argmax()]]; p=V[j]; cv2.circle(im,(x,y),1,(0,0,0),-1); [cv2.putText(im,str(int(round(p[a]))),(x-14,y+8+a*9),0,.31,(0,0,0),1,cv2.LINE_AA) for a in range(3)]
    for n,r_,q,nn in lab:
        xy,_=pr(q[None]); x,y=xy[0]
        if nn@dd>.1 and 0<x<W and 0<y<W: cv2.putText(im,n[:22]+' '+r_,(int(x)-30,int(y)-4),0,.36,(255,255,255),2,cv2.LINE_AA); cv2.putText(im,n[:22]+' '+r_,(int(x)-30,int(y)-4),0,.36,(0,0,160),1,cv2.LINE_AA)
    if fn: cv2.imwrite(fn,im,[1,90])
    return im
