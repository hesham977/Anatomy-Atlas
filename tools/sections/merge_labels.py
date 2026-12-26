# carry the hand corrections published in ui89 (pancreas, duodenum, end of the spinal cord) into the newer label packs
# python3 merge_labels.py <folder of the sections before> <folder after the correction> <folder to correct>
import sys,json,gzip,os,re,collections,numpy as np
A,B,M=sys.argv[1:4]; J=[json.load(open(f'{p}/index.json')) for p in (A,B,M)]
def rd(d,j,p,k):
    f=f'{d}/{p}l/{k}.bin.gz'; a=np.frombuffer(gzip.decompress(open(f,'rb').read()),np.uint8)
    return a[:len(a)//2].astype(np.uint16)|a[len(a)//2:].astype(np.uint16)<<8 if j.get('b')==2 else a.astype(np.uint16)
na,nb,nm=[[l and l['n'] for l in j['labels']] for j in J]; L=J[2]['labels']
nw=[l for l in J[1]['labels'] if l and l['n'] not in na]; print('new names:',[l['n'] for l in nw])
for l in nw:
    if l['n'] not in nm: L.append({k:v for k,v in l.items()}); nm.append(l['n'])
ia=np.array([nm.index(n) if n in nm else 65535 for n in na],np.uint32); ib=np.array([nm.index(n) if n in nm else 65535 for n in nb],np.uint32)
for i,l in enumerate(J[1]['labels']):
    if l and l['n'] in na and l['p']!=J[0]['labels'][na.index(l['n'])]['p']: print('link changed',l['n'],l['p']); L[nm.index(l['n'])]['p']=l['p']
C=collections.Counter(); R=[{} for _ in L]
for p in 'acs':
    n=len(J[2]['planes'][p]['n'])
    for k in range((n+15)//16):
        a,b,m=ia[rd(A,J[0],p,k)],ib[rd(B,J[1],p,k)],rd(M,J[2],p,k).copy(); d=(a!=b)&(b!=65535)
        ok=d&((m==a)|(m==0)|(a==65535)); 
        for x,y,c in zip(*(lambda u,c:(u[0],u[1],c))(*np.unique(np.stack([a[ok],b[ok]]),axis=1,return_counts=True))): C[(nm[x] if x<65535 else '?',nm[y])]+=c
        C['skipped']+=int((d&~ok).sum()); m[ok]=b[ok]
        if ok.any(): open(f'{M}/{p}l/{k}.bin.gz','wb').write(gzip.compress((m&255).astype(np.uint8).tobytes()+(m>>8).astype(np.uint8).tobytes(),9,mtime=0))
        t=min(16,n-k*16); m=m.reshape(t,-1)
        for j in range(t):
            for z in np.unique(m[j]):
                if z: R[z].setdefault(p,[k*16+j]*2)[1]=k*16+j
for l,r in zip(L,R):
    if l: l['r']=r
json.dump(J[2],open(M+'/index.json','w'),ensure_ascii=False,separators=(',',':'))
for k,c in C.most_common(30): print(k,c)
print(len(L)-1,'labels; unused:',[l['n'] for l in L if l and not l['r']])
