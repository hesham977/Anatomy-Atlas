import json,pickle
from grid import *
from totalsegmentator.map_to_binary import class_map_5_parts as cm5
A=np.load('g_ph.npy',mmap_mode='r'); BB=np.load('bones.npy',mmap_mode='r'); bn=json.load(open('bones.json')); R=pickle.load(open('man2.pkl','rb'))
ORD=['','first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
def bone(n):
    q=n.split('_'); side=q[-1].lower() if q[-1] in('LEFT','RIGHT') else ''; S=side.capitalize(); b='_'.join(q[:-1]) if side else n
    if b.startswith('RIB_'): t=f'{S} {ORD[int(b[4:])]} rib'; return t,[t]
    if b.startswith('VERTEBRA_'):
        k=b[9:]; i=int(k[1:]); w={'C':'cervical','T':'thoracic','L':'lumbar'}[k[0]]; t=f'{ORD[i].capitalize()} {w} vertebra'
        if k=='C1': return 'Atlas (C1)',['Atlas','Atlas (C1)','First cervical vertebra']
        if k=='C2': return 'Axis (C2)',['Axis','Axis (C2)','Second cervical vertebra']
        return t+f' ({k})',[t]
    D={'HIP':'hip bone','SKULL_CRANIAL_MAXILLA':'Skull','SKULL_MANDIBLE':'Mandible','SACRUM':'Sacrum and coccyx','STERNUM':'Sternum'}
    if b in('SKULL_CRANIAL_MAXILLA',): return 'Skull',['Frontal bone','Occipital bone','Right parietal bone','Left parietal bone','Right temporal bone','Left temporal bone','Sphenoid bone','Ethmoid bone','Right maxilla','Left maxilla']
    if b=='STERNUM': return 'Sternum',['Body of sternum','Manubrium of sternum','Xiphoid process']
    if b in D and not side: return D[b],[D[b]]
    if b.startswith('METATARSAL_'): t=f'{S} {ORD[int(b[-1])]} metatarsal bone'; return t,[t]
    if b.startswith('METACARPAL_'): t=f'{S} {ORD[int(b[-1])]} metacarpal bone'; return t,[t]
    F=['','thumb','index finger','middle finger','ring finger','little finger']; T=['','big toe','second toe','third toe','fourth toe','little toe']
    if b.startswith('PHALANGE_'): i=int(b[-1]); f=(F if 'HAND' in b else T)[i]; f={'big toe':'big toe'}.get(f,f); pp=['Proximal','Distal'] if i==1 else ['Proximal','Middle','Distal']; return f'Phalanges of {side} {f}',[f'{x} phalanx of {side} {f}' for x in pp]
    t=f"{S} {D.get(b,b.replace('_',' ').lower())}"; t=t.replace('intermediate cuneiform','intermediate cuneiform bone').replace('lateral cuneiform','lateral cuneiform bone').replace('medial cuneiform','medial cuneiform bone').replace('cuboid','cuboid bone').replace('navicular','navicular bone')
    return t,[t]
TS={0:{'liver':'Liver','stomach':'Stomach','pancreas':'Pancreas','lung_upper_lobe_left':'Superior lobe of left lung','lung_lower_lobe_left':'Inferior lobe of left lung','lung_upper_lobe_right':'Superior lobe of right lung','lung_middle_lobe_right':'Middle lobe of right lung','lung_lower_lobe_right':'Inferior lobe of right lung','small_bowel':'Small intestine','duodenum':'Duodenum','colon':'Colon'},
2:{'portal_vein_and_splenic_vein':'Portal and splenic veins'},
3:{'spinal_cord':'Spinal cord','brain':'Brain','iliopsoas_left':'Left iliopsoas','iliopsoas_right':'Right iliopsoas','autochthon_left':'Left deep back muscles','autochthon_right':'Right deep back muscles',**{f'gluteus_{m}_{s}':f'{s.capitalize()} gluteus {m}' for m in('maximus','medius','minimus') for s in('left','right')}}}
PART={0:'class_map_part_organs',2:'class_map_part_cardiac',3:'class_map_part_muscles'}
LINK={'Small intestine':['Small intestine','Jejunum','Ileum','Jejunum and ileum'],'Colon':['Ascending colon','Transverse colon','Descending and sigmoid colon'],'Brain':['Brain'],'Spinal cord':['C6 segment of spinal cord','T6 segment of spinal cord'],'Portal and splenic veins':['Portal vein','Splenic vein','Hepatic portal vein','Left portal vein','Right portal vein'],'Rectum':['Rectum'],
 'Left iliopsoas':['Left psoas major','Left iliacus'],'Right iliopsoas':['Right psoas major','Right iliacus'],'Left deep back muscles':['Left longissimus thoracis','Left iliocostalis lumborum','Left spinalis thoracis'],'Right deep back muscles':['Right longissimus thoracis','Right iliocostalis lumborum','Right spinalis thoracis']}
labels=[None]; idx={}
def lab(n,l,s):
    if n not in idx: idx[n]=len(labels); labels.append({'n':n,'p':l,'s':s})
    return idx[n]
if __name__=='__main__':
    V=np.lib.format.open_memmap('g_lab.npy','w+',np.uint8,(1878,GH,GW)); V[:]=0
    bmap=np.zeros(256,np.uint8)
    for k,v in bn.items(): n,l=bone(v); bmap[int(k)]=lab(n,l,'bone')
    seg={j:np.load(f'seg{j}.npy') for j in TS}; want={}
    for j,d in TS.items():
        inv={v:k for k,v in cm5[PART[j]].items()}
        for k,n in d.items(): want[(j,inv[k])]=lab(n,LINK.get(n,[n]),'muscle' if j==3 and n not in('Spinal cord','Brain') else 'organ')
    # keep only the main pieces of each automatic label
    for (j,c),_ in want.items():
        m=seg[j]==c; l,n=nd.label(m)
        if n>1:
            s=np.bincount(l.ravel()); s[0]=0; f=.5 if 'lung' in cm5[PART[j]][c] or 'liver' in cm5[PART[j]][c] or 'gluteus' in cm5[PART[j]][c] else .04; bad=(s<f*s.max()); bad[0]=False; seg[j][bad[l]]=0
    Z=733
    for i in range(1878):
        o=np.zeros((GH,GW),np.uint8); im=A[i].astype(np.int16); fat=((im[...,1]>150)&(im[...,2]>175)); fat=cv2.morphologyEx(fat.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))>0; body=np.asarray(np.load('g_m.npy',mmap_mode='r')[i])>0
        k=ck(i); z=(k+.5)/1.5-.5; z0=int(np.clip(np.floor(z),0,Z-1)); z1=min(z0+1,Z-1); f=float(np.clip(z-z0,0,1)); best=np.full((GH,GW),.45,np.float32)
        if k/1.5<Z:
            for (j,c),v in want.items():
                a=seg[j][z0]==c; b=seg[j][z1]==c
                if not(a.any() or b.any()): continue
                q=cv2.GaussianBlur(a.astype(np.float32)*(1-f)+b.astype(np.float32)*f,(0,0),.8); q=fromct(q,i,cv2.INTER_LINEAR,mm=1.5); nm=labels[v]['n']
                if nm not in('Brain','Spinal cord'): q[fat]=0
                w=q>best; o[w]=v; best[w]=q[w]
            for v in np.unique(o)[1:]:   # drop crumbs left by the fat test
                m=(o==v).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)))
                keep=np.zeros(n,bool); 
                for q in range(1,n): keep[q]=s[q,4]>30
                o[(m>0)&~keep[l]]=0
        for name,t in R.items():
            m=t.get(1001+i)
            if m is None: continue
            nm=name.split('#')[0]; m=m.copy()
            if nm=='Esophagus' and m.sum()<330: m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
            if nm=='Azygos vein': m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
            o[m>0]=lab(nm,LINK.get(nm,[nm]),'muscle' if 'obturator' in nm else 'organ')
        b=bmap[fromct(np.asarray(BB[k]),i)]; o[b>0]=b[b>0]; o[~body]=0; V[i]=o
    V.flush(); json.dump(labels,open('labels.json','w'),indent=0); print(len(labels))
