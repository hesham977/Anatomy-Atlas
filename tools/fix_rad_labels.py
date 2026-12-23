"""Remove impossible source labels: 'prostate' in the female infant s1700; 'gluteus maximus' at the shoulder in chest CT s1278."""
import json,gzip,os,numpy as np
P='data-rad/'
def rd(f):
    b=open(f,'rb').read(); return np.frombuffer(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b,np.uint8).copy()
for s,k in(('s1700','prostate'),('s1278','gluteus_maximus_left')):
    for m,fs in(('ct',[f'ct_{s}.lab.bin.gz']),('xr',[f'xr_{s}_ap.lab.bin.gz',f'xr_{s}_lat.lab.bin.gz'])):
        j=P+f'{m}_{s}.json'
        if not os.path.exists(j): continue
        d=json.load(open(j)); i=[e['id'] for e in d['labels'] if e['key']==k]
        d['labels']=[e for e in d['labels'] if e['key']!=k]
        if not i: print(m,s,'none'); continue
        json.dump(d,open(j,'w'),ensure_ascii=False,separators=(',',':'))
        for f in fs:
            a=rd(P+f); n=0
            if m=='xr':
                V=d['views'][f.split('_')[2][:3].rstrip('.')]; h=len(a)//2; A,B=a[:h],a[h:]; q=B==i[0]; n+=q.sum(); B[q]=0; q=A==i[0]; n+=q.sum(); A[q]=B[q]; B[q]=0
            else: q=a==i[0]; n=q.sum(); a[q]=0
            open(P+f,'wb').write(gzip.compress(a.tobytes(),9,mtime=0)); print(f,int(n))
