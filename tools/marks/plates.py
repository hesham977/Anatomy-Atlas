# bone plates: one smooth bone per file in the format of the attachment files, without areas; landmarks come from marks-male.json
import sys,os,pickle,json; sys.path.insert(0,'/home/claude/att'); os.chdir('/home/claude/att')
import reg,fin,spec,numpy as np,re
R=lambda n:'^Right '+n+'$'
G=[('head',[('occipital','^Occipital bone$'),('sphenoid','^Sphenoid bone$'),('temporal',R('temporal bone')),('frontal','^Frontal bone$'),('parietal',R('parietal bone')),('ethmoid','^Ethmoid bone$'),('maxilla',R('maxilla')),('zygomatic',R('zygomatic bone')),('palatine',R('palatine bone')),('concha',R('inferior nasal concha')),('nasal',R('nasal bone')),('lacrimal',R('lacrimal bone')),('vomer','^Vomer$'),('mandible','^Mandible$'),('molar',R('lower first permanent molar tooth')),('hyoid','^Hyoid bone$'),('thyroid','^Thyroid cartilage$'),('cricoid','^Cricoid cartilage$'),('arytenoid',R('arytenoid cartilage'))]),
('back',[('atlas','^Atlas$'),('axis','^Axis$'),('c4','^Fourth cervical vertebra$'),('c7','^Seventh cervical vertebra'),('t1','^First thoracic vertebra$'),('t8','^Eighth thoracic vertebra$'),('t12','^Twelfth thoracic vertebra$'),('l3','^Third lumbar vertebra$'),('sacrum','^Sacrum and coccyx$')]),
('thorax',[('sternum','^(Body of sternum|Manubrium of sternum|Xiphoid process)$'),('rib1',R('first rib')),('rib2',R('second rib')),('rib6',R('sixth rib'))]),
('upper_extremity',[('clavicle',R('clavicle')),('scapula',R('scapula')),('humerus',R('humerus')),('radius',R('radius')),('ulna',R('ulna')),('scaphoid',R('scaphoid')),('lunate',R('lunate')),('triquetrum',R('triquetral')),('trapezium',R('trapezium')),('trapezoid',R('trapezoid')),('capitate',R('capitate')),('hamate',R('hamate')),('mc3',R('third metacarpal bone')),('handpp','^Proximal phalanx of right middle finger$'),('handdp','^Distal phalanx of right middle finger$')]),
('lower_extremity',[('hip',R('hip bone')),('femur',R('femur')),('patella',R('patella')),('tibia',R('tibia')),('fibula',R('fibula')),('talus',R('talus')),('calcaneus',R('calcaneus')),('navicular','^Navicular bone of right foot$'),('cuboid',R('cuboid bone')),('cunmed',R('medial cuneiform bone')),('cunint',R('intermediate cuneiform bone')),('cunlat',R('lateral cuneiform bone')),('mt1',R('first metatarsal bone')),('mt3',R('third metatarsal bone')),('mt5',R('fifth metatarsal bone')),('footpp','^Proximal phalanx of right third toe$'),('footdp','^Distal phalanx of right third toe$')])]
fin.OUT='/home/claude/w/Anatomy-Atlas/data-les/plates'; os.makedirs(fin.OUT,exist_ok=True)
_s=fin.fs.simplify
fin.fs.simplify=lambda v,f,target_count,**k:(v,f) if target_count>=len(f) else _s(v,f,target_count=target_count,**k)
fin.final=lambda sc,d:{}
if __name__=='__main__':
    for g,L in G:
        for k,rx in L:
            a=sum(reg.weld(*reg.raw(x)).area for x in reg.XR if re.search(rx,x['n'])) if k!='molar' else 400
            if k=='molar': reg.XR=[x for x in reg.X if re.search(rx,x['n'])]
            ed=float(np.clip((a/17000/.433)**.5,.09,1.4)); reg.SC['p_'+k]=(rx,ed); fin.SC['p_'+k]=(rx,ed); m,B=reg.bones('p_'+k); V=np.array(m.vertices); pickle.dump(dict(m=(V,np.array(m.faces),np.array(m.vertex_normals)),B=B,R={}),open(f'sc_p_{k}.pkl','wb'))
            if k=='molar': reg.XR=[x for x in reg.X if x['s']=='skeletal' and 'tooth' not in x['n'] and 'disc' not in x['n']]
            fin.write('p_'+k); os.replace(f'{fin.OUT}/p_{k}.bin.gz',f'{fin.OUT}/{k}.bin.gz')
    out=[]
    from lm import X
    for g,L in G:
        for k,rx in L:
            q=[x for x in X if x['s']=='skeletal' and re.search(rx,x['n'])]; out.append([k,g,q[0]['n'] if len(q)<2 else 'Sternum',[x['id'] for x in q]])
    print(json.dumps(out,separators=(',',':')))
