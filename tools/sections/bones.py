import SimpleITK as s,numpy as np,glob,json,os
out=np.zeros((1873,552,520),np.uint8); names={}
n=0
for f in sorted(glob.glob('segm/*.nrrd')):
    k=s.ReadImage(f); a=s.GetArrayFromImage(k)[::-1]
    i=0
    while k.HasMetaDataKey(f'Segment{i}_Name'):
        v=int(k.GetMetaData(f'Segment{i}_LabelValue')); n+=1; names[n]=k.GetMetaData(f'Segment{i}_Name'); ly=int(k.GetMetaData(f'Segment{i}_Layer')) if k.HasMetaDataKey(f'Segment{i}_Layer') else 0; out[(a[...,ly] if a.ndim==4 else a)==v]=n; i+=1
np.save('bones.npy',out); json.dump(names,open('bones.json','w'),indent=0); print(n)
