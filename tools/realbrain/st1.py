import urllib.request,zlib,numpy as np,struct
u="https://s3.amazonaws.com/openneuro.org/ds002179/derivatives/sub-EXC004/processed_data/MNI/Synthesized_FLASH25_in_MNI_v2_100um.nii.gz"
z=zlib.decompressobj(31);buf=bytearray();hdr=None;got=0;tot=7300118419
def rd(s): return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':f'bytes={s}-'}),timeout=60)
f=rd(0);iz=0;cs=lambda a:np.clip(a*5.,0,255).astype('u1')
while got<tot:
    try:c=f.read(1<<22)
    except Exception as e:print('re',got,flush=True);f=rd(got);continue
    if not c:f=rd(got);continue
    got+=len(c);buf+=z.decompress(c)
    if hdr is None and len(buf)>400:
        h=bytes(buf[:352]);d=struct.unpack('<8h',h[40:56]);dt=struct.unpack('<h',h[70:72])[0];vo=int(struct.unpack('<f',h[108:112])[0]);sr=[struct.unpack('<4f',h[280+16*i:296+16*i]) for i in range(3)];print(d,dt,sr,flush=True)
        T={2:'u1',4:'<i2',16:'<f4',512:'<u2',64:'<f8'}[dt];nx,ny,nz=d[1:4];L=nx*ny*np.dtype(T).itemsize;sx=sr[0][0];X=lambda m:int(round((m-sr[0][3])/sr[0][0]));Y=lambda m:int(round((m-sr[1][3])/sr[1][1]));Z=lambda m:int(round((m-sr[2][3])/sr[2][2]));hdr=1;del buf[:vo]
        A1={Z(m):m for m in range(-70,0)};A2={Z(m):m for m in range(-20,72,4)};CO=[m for m in range(-100,66,4)]+[-30,-22,-26,-2,2];SA=[-1.5,-1,-.5,0,.5,1,1.5,2,3,-12,12,-20,20,-26,26,-32,32,-42,42]
        a1={};a2={};co=np.zeros((len(CO),nz,nx),'u1');sa=np.zeros((len(SA),nz,ny),'u1');yi=[Y(m) for m in CO];xi=[X(m) for m in SA]
    while hdr and len(buf)>=L and iz<nz:
        s=np.frombuffer(bytes(buf[:L]),T).reshape(ny,nx);del buf[:L]
        co[:,iz]=cs(s[yi]);sa[:,iz]=cs(s[:,xi].T)
        if iz in A1:a1[A1[iz]]=cs(s[Y(-105):Y(15),X(-62):X(62)])
        if iz in A2:a2[A2[iz]]=cs(s)
        iz+=1
np.savez('/tmp/w99/mri/p100.npz',a1=np.stack([a1[k] for k in sorted(a1)]),a1k=sorted(a1),a2=np.stack([a2[k] for k in sorted(a2)]),a2k=sorted(a2),co=co,cok=CO,sa=sa,sak=SA,sr=sr);print('done',iz,nz,flush=True)
