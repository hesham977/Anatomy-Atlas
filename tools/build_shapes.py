# Outlines for the diagrams (neurofig.js): contours of a midline, a coronal and a horizontal section of the label volume (Allen Human Reference Atlas 3D 2020, CC BY 4.0).
import numpy as np,json,cv2,re
from scipy import ndimage as nd
W='/home/claude/sec/'; V=np.load(W+'V.npy'); J=json.load(open(W+'names.json')); N=J['names']; o=np.array(J['org'])
ids=lambda rx,no='^$':[i for i,n in enumerate(N) if n and re.search(rx,n) and not re.search(no,n)]
def sl(axis,mm): k=int(round((mm-o[axis])/.5)); return np.take(V,k,axis).T    # rows = second axis upwards
def con(S,ii,ox,oy,sm=1.2,eps=.35,mn=6,fill=False):
    m=np.isin(S,ii).astype(np.float32); m=np.pad(m,6)
    if fill: m=nd.binary_fill_holes(nd.binary_closing(m>0,iterations=fill)).astype(np.float32)
    m=cv2.resize(nd.gaussian_filter(m,sm),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); c,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); d=''
    for q in c:
        if cv2.contourArea(q)/64<mn: continue
        q=cv2.approxPolyDP(q,eps*3.6,True)[:,0]; p=(q+.5)/8-3+[ox,oy]
        if len(p)>2: d+='M'+'L'.join(f'{x:.1f} {-y:.1f}' for x,y in p)+'Z'
    return d
O={}
A,B,D=sl(0,-3.2),sl(1,-13),sl(2,4.5); M0=sl(0,-1)
AL=ids('.'); bs='pons|Pontine|medulla|midbrain|peduncle|collicul|nigra|red nuc|olive|yramid|pretect|aqueduct'
O['mid']=dict(cerebrum=con(A,ids('.',bs+'|cerebell|ventricle|hindbrain|thal|canal|olfactory|geniculate|pineal|haben|HTH'),o[1],o[2],1.2,.5,40,3),cc=con(A,ids('corpus callosum'),o[1],o[2]),thal=con(A,ids('thal|nuclear complex','HTH|hypothal'),o[1],o[2],1.5,.4,20,2),hyp=con(A,ids('HTH|hypothal'),o[1],o[2],1.5,.4,8),pin=con(M0,ids('pineal'),o[1],o[2],1,.3,3),
  mb=con(A,ids('midbrain|collicul|nigra|red nuc|pretect|cerebral peduncle'),o[1],o[2],1.4,.4,20,2),pons=con(A,ids('pons|pontine','cerebell'),o[1],o[2],1.4,.4,30,2),med=con(A,ids('medulla|olive|yramid','canal'),o[1],o[2],1.4,.4,20,2),cbl=con(A,ids('cerebell|hindbrain','peduncle'),o[1],o[2],1.0,.4,20,1),cbw=con(A,ids('hindbrain'),o[1],o[2],.8,.4,6),
  v4=con(M0,ids('fourth ventricle'),o[1],o[2],1.2,.3,5),aq=con(M0,ids('aqueduct'),o[1],o[2],.8,.3,2),v3=con(M0,ids('third ventricle'),o[1],o[2],1.2,.3,5),lv=con(sl(0,-14),ids('lateral ventricle'),o[1],o[2],1.4,.4,10))
O['cor']=dict(brain=con(B,ids('.','cerebell|pons|hindbrain|medulla'),o[0],o[2],1.0,.45,40,2),wm=con(B,ids('white matter of fore|capsule|corpus|orceps|radiation'),o[0],o[2],.8,.45,20),cc=con(B,ids('corpus callosum'),o[0],o[2],1,.3,4),cau=con(B,ids('caudate'),o[0],o[2],1,.3,4),put=con(B,ids('putamen'),o[0],o[2],1,.3,6),gp=con(B,ids('globus'),o[0],o[2],1,.3,6),thal=con(B,ids('thal|nuclear complex','HTH|hypothal|subthal'),o[0],o[2],1.3,.3,10,1),lv=con(B,ids('lateral ventricle'),o[0],o[2],1,.3,3),v3=con(B,ids('third ventricle'),o[0],o[2],.8,.3,2),hip=con(B,ids('hippoc'),o[0],o[2],1,.3,6),ic=con(B,ids('internal capsule'),o[0],o[2],1,.3,6),ins=con(B,ids('insular'),o[0],o[2],1,.3,6))
O['hor']=dict(brain=con(D,AL,o[0],o[1],1.0,.45,40,1),wm=con(D,ids('white matter of fore|capsule|corpus|orceps|radiation|ornix'),o[0],o[1],.8,.45,20),cc=con(D,ids('corpus callosum'),o[0],o[1],1,.3,6),cau=con(D,ids('caudate|bed nuc'),o[0],o[1],1,.3,6),put=con(D,ids('putamen'),o[0],o[1],1,.3,6),gp=con(D,ids('globus'),o[0],o[1],1,.3,6),thal=con(D,ids('thal|nuclear complex','HTH|hypothal|subthal'),o[0],o[1],1.3,.3,10,1),lv=con(D,ids('lateral ventricle'),o[0],o[1],1,.3,5),v3=con(D,ids('third ventricle'),o[0],o[1],.8,.3,2),ica=con(D,ids('Anterior limb'),o[0],o[1],1,.3,4),icg=con(D,ids('Genu of internal'),o[0],o[1],.8,.3,2),icp=con(D,ids('Posterior limb'),o[0],o[1],1,.3,4),icr=con(D,ids('Retrolent'),o[0],o[1],1,.3,4),cla=con(D,ids('laustrum'),o[0],o[1],.8,.3,3),ins=con(D,ids('insular'),o[0],o[1],1,.3,6))
# lateral view of the left hemisphere: the first structure met from the side
Q=np.where((V>0).any(0),np.take_along_axis(V,(V>0).argmax(0)[None],0)[0],0).T; q=lambda rx,no='^$',**k:con(Q[:,::-1],ids(rx,no),-(o[1]+(Q.shape[1]-1)*.5),o[2],**k)
bad='cerebell|pons|pontine|hindbrain|medulla|midbrain|peduncle|olive|yramid|canal|olfactory bulb|ventricle'
O['lat']=dict(brain=q('.',bad,sm=1.2,fill=2),cbl=q('cerebell','peduncle',sm=1.2,fill=1),stem=q('pons|pontine|medulla|midbrain|olive|yramid',sm=1.2,mn=30),pre=q('^precentral'),post=q('^postcentral'),ifg=q('inferior frontal gyrus|frontal operculum'),stg=q('superior temporal|planum temporale|transverse temporal'),mtg=q('middle temporal'),ang=q('^angular'),smg=q('supramarginal'),occ=q('occipital pole'),sfg=q('^superior frontal'),mfg=q('^middle frontal'))
s='// Section outlines for the diagrams, made by tools/build_shapes.py from the Allen Human Reference Atlas 3D 2020 (CC BY 4.0). Millimetres, y downwards on the screen.\nexport const SH = '+json.dumps(O,separators=(',',':'))+';\n'; open('/home/claude/Anatomy-Atlas/neuroshape.js','w').write(s); print(len(s),{k:{a:len(b) for a,b in v.items()} for k,v in O.items()})
P=lambda d,c:f'<path d="{d}" fill="{c}" fill-opacity=".75" stroke="#222" stroke-width=".3"/>'
import random; h=''
for i,(k,v) in enumerate(O.items()): random.seed(3); h+=f'<svg x="{i*600}" width="600" height="600" viewBox="{["-110 -90 200 180","-80 -90 100 160","-80 -80 100 190","-90 -90 200 180"][i]}">'+''.join(P(d,f'#{random.randint(0x666666,0xffffff):06x}') for d in v.values())+'</svg>'
open('/tmp/sh.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="600">{h}</svg>')
