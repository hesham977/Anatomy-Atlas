import numpy as np,trimesh,cv2,sys
def render(m,col,view,s=600,box=None): # simple z-buffer painter: orthographic, per-face colour
    V=m.vertices; F=m.faces; ax={'f':(0,1,2,1,1),'b':(0,1,2,-1,-1),'l':(2,1,0,-1,1),'r':(2,1,0,1,-1),'t':(0,2,1,1,1),'u':(0,2,1,1,-1)}[view]; x=V[:,ax[0]]*ax[3]; y=V[:,ax[1]]; z=V[:,ax[2]]*ax[4]
    if box is None: box=(x.min()-.01,x.max()+.01,y.min()-.01,y.max()+.01)
    W=int((box[1]-box[0])*s); H=int((box[3]-box[2])*s); im=np.zeros((H,W,3),np.uint8); n=m.face_normals; nz=n[:,ax[2]]*ax[4]; o=np.argsort(z[F].mean(1)); o=o[nz[o]>0]; X=np.stack([(x-box[0])*s,(box[3]-y)*s],1); T=np.round(X[F]*16).astype(np.int32); c=(col*(.45+.55*nz)[:,None]).astype(int)
    for i in o: cv2.fillConvexPoly(im,T[i],c[i].tolist(),shift=4)
    return im
if __name__=='__main__':
    m=trimesh.load('outer.ply'); c=np.full((len(m.faces),3),200.); cv2.imwrite('/tmp/v.jpg',np.hstack([render(m,c,v,500) for v in 'fbl']))
