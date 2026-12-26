# turn the network's labels into named parts in the atlas' own words
import numpy as np,cv2,scipy.ndimage as nd
S=sorted([0,14,15,16,2,3,4,5,7,8,10,11,12,13,17,18,26,28,41,42,43,44,46,47,49,50,51,52,53,54,58,60])
B={3:'cerebral cortex',2:'cerebral white matter',4:'lateral ventricle',7:'half of cerebellum',8:'half of cerebellum',10:'thalamus',11:'caudate nucleus',12:'putamen',13:'globus pallidus',17:'hippocampus',18:'amygdaloid body',26:'nucleus accumbens',28:'ventral diencephalon'}
off={3:39,2:39,4:39,7:39,8:39,10:39,11:39,12:39,13:39,17:36,18:36,26:32,28:32}
def names():
    N={14:'Third ventricle',15:'Fourth ventricle',16:'Brain stem',5:'Left lateral ventricle',44:'Right lateral ventricle'}
    for k,n in B.items(): N[k]='Left '+n; N[k+off[k]]='Right '+n
    return N
def link(n):
    s=n.split(' ')[0]; h={'Left':'left','Right':'right'}.get(s,''); t=n[len(s)+1:]
    D={'cerebral cortex':[f'{s} '+q for q in ['superior frontal gyrus', 'middle frontal gyrus', 'precentral gyrus (primary motor cortex)', 'postcentral gyrus (primary somatosensory cortex)', 'supramarginal gyrus', 'angular gyrus', 'superior temporal gyrus', 'middle temporal gyrus', 'inferior temporal gyrus', 'superior occipital gyrus', 'inferior occipital gyrus', 'lingual gyrus', 'triangular part of inferior frontal gyrus', 'opercular part of inferior frontal gyrus']],'cerebral white matter':[f'{s} corona radiata (projection fibres fanning out of the internal capsule)',f'{s} white matter of forebrain'],'lateral ventricle':[n,f'{s} body of lateral ventricle',f'{s} anterior horn of lateral ventricle',f'{s} posterior horn of lateral ventricle',f'{s} inferior horn of lateral ventricle'],
    'half of cerebellum':['Cerebellum',f'Cerebellar vermis ({h} half)',f'{s} lateral hemisphere of cerebellum',f'{s} paravermis of cerebellum'],'globus pallidus':[n,f'{s} external segment of globus pallidus',f'{s} internal segment of globus pallidus'],'caudate nucleus':[n,f'{s} head of caudate',f'{s} body of caudate',f'{s} tail of caudate'],'hippocampus':[n,f'{s} head of hippocampus',f'{s} body of hippocampus',f'{s} tail of hippocampus'],'amygdaloid body':[f'{s} amygdala',f'{s} amygdaloid complex'],'ventral diencephalon':['Hypothalamus',f'Hypothalamus ({h} half)',f'{s} subthalamic nucleus']}
    if t in D: return D[t]
    H=lambda x:[x,f'{x} (left half)',f'{x} (right half)']
    return {'Third ventricle':H('Third ventricle'),'Fourth ventricle':H('Fourth ventricle'),'Corpus callosum':H('Corpus callosum'),'Midbrain':['Midbrain','Left midbrain tegmentum','Right midbrain tegmentum','Left crus cerebri','Right crus cerebri'],'Pons':['Pons','Left basilar pons (basilar part of pons)','Right basilar pons (basilar part of pons)'],'Medulla oblongata':['Medulla oblongata','Left tegmentum of medulla oblongata','Right tegmentum of medulla oblongata','Left pyramid of medulla oblongata','Right pyramid of medulla oblongata']}.get(n,[n])

def split(L,line1,line2,flip=False):
    """L: raw labels (z,y,x); returns dict name->mask. line1/line2: (y0,z0,slope) borders midbrain/pons and pons/medulla in crop coordinates"""
    A=np.array(S,np.uint8)[L]; nm=names(); out={}
    lft=np.isin(A,[2,3,4,5,7,8,10,11,12,13,17,18,26,28]); rgt=np.isin(A,[k+39 for k in(2,3,4,5,7,8,10,11,12,13)]+[53,54,58,60]); X=np.arange(A.shape[2])
    Z,Y=np.where((lft.sum(2)>25)&(rgt.sum(2)>25)); xl=(lft[Z,Y]*X).sum(1)/lft[Z,Y].sum(1); xr=(rgt[Z,Y]*X).sum(1)/rgt[Z,Y].sum(1); q=(xl+xr)/2
    c=np.linalg.lstsq(np.c_[Z,Y,np.ones(len(Z))],q,rcond=None)[0]; z,y,x=np.indices(A.shape); d=x-(c[0]*z+c[1]*y+c[2]); print('midline',c.round(3))
    wm=np.isin(A,(2,41))&(np.abs(d)<=3.5); l,n=nd.label(wm); 
    sz=np.bincount(l.ravel()); sz[0]=0; k=sz.argmax(); core=(l==k); prof=core.sum(2)>=4; prof=nd.binary_opening(prof,np.ones((3,3))); l2,n2=nd.label(prof); prof=l2==(np.bincount(l2.ravel())[1:].argmax()+1)
    cc=np.isin(A,(2,41))&(np.abs(d)<=9)&nd.binary_dilation(prof,iterations=1)[:,:,None]
    # one clean mirror line between the hemispheres
    for a in set(A.ravel())-{0}:
        m=A==a
        if a in(2,41): m&=~cc
        if a==16:
            t1=line1[1]+(y-line1[0])*line1[2]; t2=line2[1]+(y-line2[0])*line2[2]
            out['Midbrain']=m&(z<t1); out['Pons']=m&(z>=t1)&(z<t2); out['Medulla oblongata']=m&(z>=t2); continue
        n=nm[a]; out[n]=out.get(n,np.zeros(m.shape,bool))|m
    out['Corpus callosum']=cc
    for n in out:   # crumbs
        m=out[n]; l,k=nd.label(m); 
        if k>1: s=np.bincount(l.ravel()); s[0]=0; f=.0005 if 'cortex' in n or 'white' in n else .08; out[n]=m&(s>max(f*s.max(),8))[l]
    return out
