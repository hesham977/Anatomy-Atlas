# common 1 mm grid of the female: x from 120*.66, y from 108*.66, z = photograph number
from view import *
GW,GH=552,320; X0,Y0=120*.66,108*.66; NZ=1730
pm2=np.load('pm2.npy',mmap_mode='r'); BLANK={1493,1494,1495,1496,1497,1978,2329,2330}
def U(i): return np.unpackbits(pm2[i])[:608*1024].reshape(608,1024).astype(np.uint8)
def fromph(im,interp=cv2.INTER_AREA):
    M=np.float32([[1/.66,0,X0/.66],[0,1/.66,Y0/.66]])
    if interp==cv2.INTER_AREA: im=cv2.blur(im,(2,2))
    return cv2.warpAffine(im,M,(GW,GH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
def fromct(L,i,interp=cv2.INTER_NEAREST,mm=.72266,border=0,d=(0,0)):
    M=np.float32([[1/mm,0,(X0-sm[i,1]-d[1])/mm],[0,1/mm,(Y0-sm[i,0]-d[0])/mm]]); return cv2.warpAffine(L,M,(GW,GH),flags=interp|cv2.WARP_INVERSE_MAP,borderValue=border)
def enc(h): h=h.astype(np.float32); return np.where(h<-200,(h+1000)*60/800,np.where(h<300,60+(h+200)*140/500,200+(h-300)*55/1200)).clip(1,255).astype(np.uint8)
def clean_photo(im,m):
    p=im.astype(np.int16); blue=((p[...,0]-p[...,2]>14)&(p[...,0]>38)).astype(np.uint8)
    blue=cv2.dilate(blue,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(blue.astype(np.float32),(0,0),.8)[...,None]; return (im*(1-a)+np.array([16,14,16])*a),a
if __name__=='__main__':
    A=np.lib.format.open_memmap('g_ph.npy','w+',np.uint8,(NZ,GH,GW,3)); T=np.lib.format.open_memmap('g_ct.npy','w+',np.uint8,(NZ,GH,GW)); M=np.lib.format.open_memmap('g_m.npy','w+',np.uint8,(NZ,GH,GW))
    for i in range(NZ):
        m=U(i); im,_=clean_photo(P[i],m); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9); A[i]=fromph((im*al[...,None]).astype(np.uint8)); M[i]=fromph(m*255)>127; T[i]=fromct(enc(C[ck(i)]),i,cv2.INTER_LINEAR,border=1)
    r=lambda a:np.hstack([a,]); cv2.imwrite('/tmp/v.jpg',np.hstack([A[:,150],A[:,:,290],np.repeat(np.array(T[:,150])[...,None],3,2)]))
