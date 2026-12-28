import sys; sys.path[:0]=['/home/claude/fine','/home/claude/w/Anatomy-Atlas/tools/ear']
from br import *; from streams import read; from build import read as rs
import numpy as np
M=rs(); I=[]
ids=sys.argv[2:]
for m in M:
    if ids and m['id'] not in ids: continue
    H,L=read(f'/home/claude/w/Anatomy-Atlas/data-les/model-{m["id"]}.bin.gz'); lo,hi=np.array(H['lo']),np.array(H['hi']); C=[]
    for q in m['parts']:
        if q['k'] not in L or 'off' in q['o'] or re.search(r'o\d',q['o']) and q['k']!='tc': continue
        Q,_,F=L[q['k']]; C.append((lo+Q*(hi-lo)/16383,F,q['col']))
    for v in m['views'].split(',')[:3]:
        n,*a=v.split(':'); az={'front':0,'back':180,'side':-90,'side2':80,'med':80,'below':0,'above':0}[n]; el=0
        if a: az=float(a[0]); el=float(a[1]) if len(a)>1 else 0
        A,E=np.radians(az),np.radians(el); d=np.array([np.sin(A)*np.cos(E),np.sin(E),np.cos(A)*np.cos(E)])
        im=lab(scene(C,d,np.zeros(3),18,300),d,np.zeros(3),18,[],300); cv2.putText(im,m['id']+' '+v,(4,14),0,.42,(255,255,255),1); I.append(im)
grid(sys.argv[1],I,6)
