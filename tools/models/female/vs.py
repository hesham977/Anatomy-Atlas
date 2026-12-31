from gpk import *;from vw import ras;import cv2
c=np.array([-0.04939997,37.14509964,-0.264]);s=4.856895570583487
f='female_reproductive_organs-x_section (1).glb';M=raw(f);m=[m for n,m in load(f) if n.endswith('4')][0];V=(np.array(m.vertices)-c)*s;F=np.array(m.faces).astype('i8');u=np.array(m.visual.uv)
T=np.asarray(M['Uterus_XSection']['b'].convert('L')).astype(float);c1=T[np.clip(((1-u[:,1])%1*T.shape[0]).astype(int),0,1023),np.clip((u[:,0]%1*T.shape[1]).astype(int),0,1023)]
W,H=1000,1200;k=40;P=np.stack([V[:,0]*k+W/2,-V[:,1]*k+H/2,-V[:,2]],1);Z,I=ras(P,F,c1,W,H);pickle=__import__('pickle');np.save('vsz.npy',Z)
A_=np.clip(I,0,255).astype('u1');cv2.imwrite('vs.png',A_[:760]) if __name__=='__main__' else 0
N=np.array(m.vertex_normals)
def at(x,y):
    z=Z[y,x];p=np.array([(x-W/2)/k,-(y-H/2)/k,-z]);j=np.argmin(((V-p)**2).sum(1));return [round(float(q),2) for q in (*p,*N[j])]
