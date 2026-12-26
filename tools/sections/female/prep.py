import SimpleITK as s,numpy as np,cv2,glob,json,scipy.ndimage as nd
k=s.ReadImage('f_ct.nii.gz'); print(k.GetSize(),k.GetSpacing(),k.GetDirection()); a=s.GetArrayFromImage(k)[::-1]; print(a.dtype,a.shape,a.min(),a.max(),np.percentile(a[800],[1,50,90,99]))
if a.min()>=0: a=a.astype(np.int32)-1024
a=a.clip(-1024,3000).astype(np.int16); np.save('duhu.npy',a)
b=a[:1150].astype(np.float32); q=.72265625/1.5; V=nd.zoom(b,(1/1.5,q,q),order=1,grid_mode=True,mode='nearest'); np.save('ct15.npy',V.astype(np.int16)); print(V.shape)
out=np.zeros(a.shape,np.uint8); names={}; n=0
for f in sorted(glob.glob('segm/*.nrrd')):
    k=s.ReadImage(f); g=s.GetArrayFromImage(k)[::-1]; i=0; print(f,g.shape,k.GetOrigin()[:3] if k.GetDimension()==3 else '')
    while k.HasMetaDataKey(f'Segment{i}_Name'):
        v=int(k.GetMetaData(f'Segment{i}_LabelValue')); n+=1; names[n]=k.GetMetaData(f'Segment{i}_Name'); ly=int(k.GetMetaData(f'Segment{i}_Layer')) if k.HasMetaDataKey(f'Segment{i}_Layer') else 0; out[(g[...,ly] if g.ndim==4 else g)==v]=n; i+=1
np.save('bones.npy',out); json.dump(names,open('bones.json','w'),indent=0); print(n)
im=np.clip((V+200)/4,0,255); r=[im[z] for z in (60,150,300,450,560,700)]; cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(r[:3]),np.hstack(r[3:])]))
