# names only: label packs of the three planes + index (pictures stay as they are).  python3 export_lab.py <work folder> <out folder> 
import sys,json,gzip,os,colorsys,numpy as np
W,O=sys.argv[1:3]; V=np.load(W+'/g_lab.npy'); lb=json.load(open(W+'/labels.json')); J=json.load(open(O+'/index.json')); pl=J['planes']; z0=pl['a']['from']
used=[k for k in np.unique(V) if k]; mp=np.zeros(len(lb)+1,np.uint16)
for j,k in enumerate(used): mp[k]=j+1
V=mp[V]; lb=[None]+[lb[k] for k in used]
bad=json.load(open(W+'/bad.json')) if os.path.exists(W+'/bad.json') else []; n=len(V); good=np.array([i for i in range(n) if i+z0 not in bad]); L2=V.copy()
for q in bad:
    i=q-z0
    if 0<=i<n: L2[i]=V[good[np.abs(good-i).argmin()]]
def packs(p,L):
    os.makedirs(f'{O}/{p}l',exist_ok=True)
    for j in range(0,len(L),16):
        a=np.stack(L[j:j+16]); open(f'{O}/{p}l/{j//16}.bin.gz','wb').write(gzip.compress((a&255).astype(np.uint8).tobytes()+(a>>8).astype(np.uint8).tobytes(),9,mtime=0))
R=[{} for _ in lb]
for p,L in (('a',[V[q-z0] for q in pl['a']['n']]),('c',[L2[:,y] for y in pl['c']['n']]),('s',[L2[:,:,x] for x in pl['s']['n']])):
    packs(p,L)
    for j,a in enumerate(L):
        for k in np.unique(a): R[k].setdefault(p,[j,j])[1]=j
out=[None]
for k,l in enumerate(lb):
    if not l: continue
    r=colorsys.hls_to_rgb((k*.61803)%1,.66,.8 if l['s']!='bone' else .55); out.append({'n':l['n'],'p':l['p'],'c':'#%02x%02x%02x'%tuple(int(v*255) for v in r),'r':R[k]})
N=json.load(open(sys.argv[3])); have={p['n'] for p in N['parts']}
# the same structure can carry another name in the other body
ALI={'navicular bone':['Navicular bone of {s} foot'],'triquetrum':['{S} triquetral'],'Seventh cervical vertebra (C7)':['Seventh cervical vertebra (vertebra prominens)','Cervical vertebra C7'],'Small intestine':['Jejunum','Ileum','Proximal part of jejunum','Middle part of jejunum','Distal part of jejunum','Proximal part of ileum','Middle part of ileum','Terminal ileum'],'Right atrium':['Cavity of right atrium','Wall of right atrium'],'Left atrium':['Cavity of left atrium','Wall of left atrium'],'Right ventricle':['Cavity of right ventricle'],'Left ventricle':['Cavity of left ventricle'],'tibial collateral ligament':['Deep part of {s} tibial collateral ligament'],'Duodenum':['Superior part of duodenum','Descending part of duodenum','Horizontal part of duodenum','Ascending part of duodenum'],'Sternum':['Sternum','Manubrium of sternum'],
 'Superior lobe of left lung':['Left apical bronchopulmonary segment','Left posterior bronchopulmonary segment','Left anterior bronchopulmonary segment','Superior lingular bronchopulmonary segment','Inferior lingular bronchopulmonary segment'],'Inferior lobe of left lung':['Left superior bronchopulmonary segment','Left anterior basal bronchopulmonary segment','Left lateral basal bronchopulmonary segment','Left posterior basal bronchopulmonary segment','Left medial basal bronchopulmonary segment'],'Superior lobe of right lung':['Right apical bronchopulmonary segment','Right posterior bronchopulmonary segment','Right anterior bronchopulmonary segment'],'Middle lobe of right lung':['Right medial bronchopulmonary segment','Right lateral bronchopulmonary segment'],'Inferior lobe of right lung':['Right superior bronchopulmonary segment','Right anterior basal bronchopulmonary segment','Right lateral basal bronchopulmonary segment','Right posterior basal bronchopulmonary segment','Right medial basal bronchopulmonary segment']}
import re
for l in out[1:]:
    n=l['n']; s=n.split(' ')[0]; q=re.search(r'\(([CTL])(\d+)\)$',n); c=list(l['p'])+[f"{{'C':'Cervical','T':'Thoracic','L':'Lumbar'}}"][:0]
    if q: c+=[{'C':'Cervical vertebra C','T':'Thoracic vertebra ','L':'Lumbar vertebra '}[q[1]]+q[2]]
    if 'hip bone' in n: c+=[f'{s} {k} ({t} bone)' for k in('ilium','ischium','pubis') for t in('compact','trabecular')]
    for k,v in ALI.items():
        if n==k or (n.endswith(' '+k) and s in('Left','Right')): c+=[x.format(s=s.lower(),S=s) for x in v]
    f=list(dict.fromkeys(x for x in c if x in have)); l['p']=f
J['labels']=out; J['b']=2; json.dump(J,open(O+'/index.json','w'),ensure_ascii=False,separators=(',',':')); print(len(out)-1)
N=json.load(open(sys.argv[3])) if len(sys.argv)>3 else None
if N:
    S={p['n'] for p in N['parts']}; print('no 3D:',[l['n'] for l in out if l and not any(x in S for x in l['p'])])
