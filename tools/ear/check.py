import numpy as np,h5py,glob,pydicom
from scipy.spatial import cKDTree
from scipy.interpolate import splprep,splev
for f in glob.glob('/mnt/user-data/uploads/ZETA/01*/**/*.dcm',recursive=True):
    d=pydicom.dcmread(f,stop_before_pixels=True,force=True); print(f.split('/')[-2:],[(e.keyword,str(e.value)[:70]) for e in d if e.keyword in('Laterality','ImageLaterality','PatientOrientation','ImageOrientationPatient','ImagePositionPatient','PatientName','StudyDescription','SeriesDescription','PatientPosition','BodyPartExamined')])
for f in sorted(glob.glob('/mnt/user-data/uploads/ZETA/05*/Trans*/*.h5')):
    h=h5py.File(f); h.visititems(lambda n,x: print(f.split('/')[-1],'det',round(float(np.linalg.det(np.array(x).ravel()[:9].reshape(3,3))),4)) if hasattr(x,'shape') and x.size in(9,12) else None)
from build1 import D,O
L=np.load('lab4.npy'); Z=np.load('loops.npz'); P=lambda k:np.argwhere(L==k)[:,::-1]*.125+O
def order(p):
    c=p.mean(0); u=np.linalg.svd(p-c)[2]; a=np.arctan2((p-c)@u[1],(p-c)@u[0]); return p[np.argsort(a)]
def ln(q): 
    t,_=splprep(q.T,s=len(q)*.012); x=np.array(splev(np.linspace(0,1,300),t)).T; return np.linalg.norm(np.diff(x,axis=0),axis=1).sum()
for k,l,g in (('sup',14,'15-20'),('post',15,'18-22'),('lat',16,'12-15')):
    q=order(Z[k]); t=cKDTree(P(l)).query(q)[0]<.3; tc=cKDTree(P(17)).query(q)[0]<.3 if k!='lat' else np.zeros(len(q),bool); 
    use=t|tc; i=np.argmax(np.convolve(np.r_[~use,~use],np.ones(12),'valid')[:len(q)]); q=np.roll(q,-i-6,0); u=np.roll(use,-i-6); w=np.nonzero(u)[0]; seg=q[w[0]:w[-1]+1]; c=np.roll(tc,-i-6); 
    print(k,'length incl. common limb',round(ln(seg),1),'mm; Gray',g,'; whole ring',round(ln(np.vstack([q,q[:1]])),1),'crus part',c.sum())
for k,n in ((17,'crus'),(20,'vest'),(1,'st'),(2,'sv')):
    p=P(k); u=np.linalg.svd(p-p.mean(0),full_matrices=False)[2]; print(n,'extent',np.ptp((p-p.mean(0))@u.T,axis=0).round(1),'vol',round(len(p)/512,1))
p=np.vstack([P(1),P(2)]); u=np.linalg.svd(p-p.mean(0),full_matrices=False)[2]; print('cochlea',np.ptp((p-p.mean(0))@u.T,axis=0).round(1))
