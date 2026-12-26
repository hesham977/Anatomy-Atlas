# common 1 mm grid: x = 70*.66 .. (581 wide), y = 62*.66 .. (359 high), z = photograph number
from view import *
GW,GH=581,359; X0,Y0=70*.66,62*.66
pm2=np.load('pm2.npy',mmap_mode='r'); 
def U(i):
    m=np.unpackbits(pm2[i])[:608*1024].reshape(608,1024).astype(np.uint8)
    if i>955: m=m.copy(); m[:150]=0
    return m
BLANK=set(range(2424,2436))|{2017,2018,1001}
def fromph(im,interp=cv2.INTER_AREA):  # .66 mm photo frame -> grid
    M=np.float32([[1/.66,0,X0/.66],[0,1/.66,Y0/.66]]); 
    if interp==cv2.INTER_AREA: im=cv2.blur(im,(2,2))
    return cv2.warpAffine(im,M,(GW,GH),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
def fromct(L,i,interp=cv2.INTER_NEAREST,mm=.9375,border=0):
    M=np.float32([[1/mm,0,(X0-sm[i,1])/mm],[0,1/mm,(Y0-sm[i,0])/mm]]); return cv2.warpAffine(L,M,(GW,GH),flags=interp|cv2.WARP_INVERSE_MAP,borderValue=border)
ck=lambda i: min(max(i+off(i),0),1872)
def enc(h): h=h.astype(np.float32); return np.where(h<-200,(h+1000)*60/800,np.where(h<300,60+(h+200)*140/500,200+(h-300)*55/1200)).clip(1,255).astype(np.uint8)
def clean_photo(im,m):   # paint used by NLM to fill air spaces -> dark; outside -> 0
    p=im.astype(np.int16); blue=((p[...,0]-p[...,2]>14)&(p[...,0]>38)).astype(np.uint8)
    blue=cv2.dilate(blue,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(blue.astype(np.float32),(0,0),.8)[...,None]; return (im*(1-a)+np.array([16,14,16])*a), a
if __name__=='__main__':
    A=np.lib.format.open_memmap('g_ph.npy','w+',np.uint8,(1878,GH,GW,3)); B2=np.lib.format.open_memmap('g_ct.npy','w+',np.uint8,(1878,GH,GW)); M=np.lib.format.open_memmap('g_m.npy','w+',np.uint8,(1878,GH,GW))
    for i in range(1878):
        m=U(i); im,_=clean_photo(P[i],m); al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9); im=im*al[...,None]; A[i]=fromph(im.astype(np.uint8)); M[i]=fromph(m*255)>127
        B2[i]=fromct(enc(C[ck(i)]),i,cv2.INTER_LINEAR,border=1)
    c=A[:,200]; s=A[:,:,290]; cv2.imwrite('/tmp/v.jpg',np.hstack([c,s,np.repeat(B2[:,200,:,None],3,2)])[::2,::2])
