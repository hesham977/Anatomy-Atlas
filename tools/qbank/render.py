"""pictures of the regional models with one part in orange, for picture questions and OSPE stations"""
import sys; sys.path[:0]=['/home/claude/fine','/home/claude/w/Anatomy-Atlas/tools/ear','/home/claude/mdl']
from br import *; from streams import read as rd; from build import read as rs
import numpy as np,json,os
W='/home/claude/w/Anatomy-Atlas/'; D=W+'data-qbank/img/'; os.makedirs(D,exist_ok=True); O=[]; import colorsys
def mute(c): r,g,b=[int(c[i:i+2],16)/255 for i in(1,3,5)]; l=.3*r+.59*g+.11*b; f=lambda x:int(255*(l*.62+x*.38)*.86); return '#%02x%02x%02x'%(f(r),f(g),f(b))
VD={'front':(0,0),'back':(180,0),'side':(-90,0),'side2':(90,0),'med':(85,0),'above':(0,60),'below':(0,-50)}
def draw(C,d,S,off): return scene(C,d,off,S,520)
for m in rs():
    f=W+f"data-les/model-{m['id']}.bin.gz"; H,L=rd(f); lo,hi=np.array(H['lo']),np.array(H['hi']); X={}
    for q in m['parts']:
        if q['k'] in L: Q_,_,F=L[q['k']]; X[q['k']]=(lo+Q_*(hi-lo)/16383,F,q)
    base=[k for k,(v,f_,q) in X.items() if 'off' not in q['o'] and not (re.search(r'o\d',q['o']) and k not in('tc',))]
    if m['id']=='livseg': base=[k for k in X if k in('s2','s3','s4','s1','s5','s6','s7','s8','gb')]
    views=[]
    for x in m['views'].split(','):
        n,*a=x.split(':'); az,el=VD[n]; az=float(a[0]) if a else az; el=float(a[1]) if len(a)>1 else el; views.append((az,el))
    views+=[(-40,15),(40,15),(140,10),(-140,10)]; ok=[]
    for k in base:
        best=(0,None)
        for az,el in views:
            A,E=np.radians(az),np.radians(el); d=np.array([np.sin(A)*np.cos(E),np.sin(E),np.cos(A)*np.cos(E)]); z=np.zeros(3)
            im=scene([(X[j][0],X[j][1],'#00ff00' if j==k else '#ff0000') for j in base],d,z,18,170); im=np.asarray(im)[...,:3].astype(int); g=(im[...,1]>im[...,0]+25)&(im[...,1]>im[...,2]+25); s=g.sum()
            if s>best[0]: best=(s,(az,el),np.argwhere(g))
        if best[0]<45: continue
        (az,el)=best[1]; A,E=np.radians(az),np.radians(el); d=np.array([np.sin(A)*np.cos(E),np.sin(E),np.cos(A)*np.cos(E)])
        im=np.asarray(scene([(X[j][0],X[j][1],'#ff8a00' if j==k else mute(X[j][2]['col'])) for j in base],d,np.zeros(3),18,560)).copy()
        h,w=im.shape[:2]; bg=im[0,0].astype(int); no=np.argwhere(np.abs(im.astype(int)-bg).sum(2)>14); a,b=no.min(0),no.max(0); p=14; im=im[max(0,a[0]-p):b[0]+p,max(0,a[1]-p):b[1]+p]
        cv2.imwrite(D+f"{m['id']}-{k}.webp",im,[cv2.IMWRITE_WEBP_QUALITY,80]); ok.append(k)
    O.append(dict(id=m['id'],title=m['title'],ok=ok,parts={k:[X[k][2]['n'],X[k][2]['t']] for k in X})); print(m['id'],len(ok),len(base),flush=True)
json.dump(O,open('/home/claude/q/renders.json','w'),ensure_ascii=False)
