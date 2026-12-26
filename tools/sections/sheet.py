import sys,numpy as np,cv2
A=np.load('g_ph.npy',mmap_mode='r')
def sheet(ns,box=(0,581,0,359),sc=1.6,cols=2,out='/tmp/v.jpg',ov=None):
    T=[]
    for n in ns:
        im=A[n-1001][box[2]:box[3],box[0]:box[1]].copy(); im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
        im=np.clip(im*1.25,0,255).astype(np.uint8)
        if ov is not None:
            l=ov(n)[box[2]:box[3],box[0]:box[1]]
            for v in map(int,np.unique(l)):
                if v: cs=cv2.findContours(cv2.resize((l==v).astype(np.uint8),None,fx=sc,fy=sc,interpolation=0),0,1)[0]; cv2.drawContours(im,cs,-1,((v*67)%200+55,(v*131)%200+55,(v*29)%200+55),1)
        for x in range(0,box[1]-box[0],20):
            big=(x+box[0])%100==0; 
            if (x+box[0])%20==0 or True: xx=int(((-box[0])%20+x)*sc); cv2.line(im,(xx,0),(xx,6),(255,255,0),1); cv2.putText(im,str(box[0]+(-box[0])%20+x),(xx,14),0,.3,(255,255,0),1)
        for y in range(0,box[3]-box[2],20): yy=int(((-box[2])%20+y)*sc); cv2.putText(im,str(box[2]+(-box[2])%20+y),(0,yy),0,.3,(255,255,0),1)
        cv2.putText(im,str(n),(20,30),0,.7,(255,255,255),2); T.append(im)
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]))
if __name__=='__main__':
    b=tuple(map(int,sys.argv[1].split(','))); sheet(list(map(int,sys.argv[4:])),b,float(sys.argv[2]),int(sys.argv[3]))
