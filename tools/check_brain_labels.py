import nibabel as nib,numpy as np,csv,pickle,re
from scipy import ndimage
im=nib.load('annotation.nii.gz'); a=np.asarray(im.dataobj); A=im.affine
R={int(r['id']):r for r in csv.DictReader(open('voxel_count.csv'))}
u,inv=np.unique(a,return_inverse=True); inv=inv.ravel().astype(np.int16); a=None; cnt=np.bincount(inv); L={}; C=[]; E=[]
for d,n in enumerate((394,466,378)):
    sh=[1,1,1]; sh[d]=n; g=np.broadcast_to(np.arange(n,dtype=np.float32).reshape(sh),(394,466,378)).ravel()
    C.append(np.bincount(inv,g)/cnt); mx=ndimage.maximum(g,inv,np.arange(len(u))); mn=ndimage.minimum(g,inv,np.arange(len(u))); E.append((mx-mn)*0.5)
for j,i in enumerate(u):
    if i: L[int(i)]=dict(n=R[int(i)]['name'],c=np.array([C[0][j],C[1][j],C[2][j]])*0.5+A[:3,3],e=np.array([E[0][j],E[1][j],E[2][j]]),vol=cnt[j]/8)
print('x range of half',min(l['c'][0] for l in L.values()),max(l['c'][0] for l in L.values()))
G=pickle.load(open('m.pkl','rb'))
def norm(s): return re.sub(r'[^a-z]','',s.lower())
N={norm(l['n']):i for i,l in L.items()}
M={}
for k,(v,f) in G.items():
    if k.endswith('_L'):
        M[k]=dict(c=v.mean(0)*1000,e=(v.max(0)-v.min(0))*1000)
un=[]; pairs=[]
for k in M:
    b=norm(k[6:-2]); hit=[i for n,i in N.items() if n==b or n.startswith(b) or b.startswith(n)]
    if len(hit)==1: pairs.append((k,hit[0]))
    else: un.append((k,[L[i]['n'] for i in hit]))
print(len(pairs),'unmatched',un)
# mesh (x,y,z)-> mni (−|x|..., ) : mni_x ~ mesh x ; mni_y ~ mesh z ; mni_z ~ mesh y
X=np.array([[M[k]['c'][0],M[k]['c'][2],M[k]['c'][1]] for k,i in pairs]); Y=np.array([L[i]['c'] for k,i in pairs])
def fit(X,Y,w):
    P=[]
    for d in range(3):
        c=np.polyfit(X[w,d],Y[w,d],1); P.append(c)
    return np.array(P)
w=np.ones(len(X),bool)
for it in range(4):
    P=fit(X,Y,w); pr=X*P[:,0]+P[:,1]; r=np.linalg.norm(pr-Y,axis=1); w=r<np.median(r)*3
print(P.round(3)); 
o=np.argsort(-r)
for j in o[:30]: print(round(r[j],1),pairs[j][0],'|',L[pairs[j][1]]['n'],(pr[j]-Y[j]).round(0))
print('median',np.median(r))
pickle.dump(dict(L=L,M=M,pairs=pairs,P=P),open('chk.pkl','wb'))
used={i for k,i in pairs}; print('labels without mesh',[L[i]['n'] for i in L if i not in used])
