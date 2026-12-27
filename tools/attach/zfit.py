from base import *; import pickle
Z=pickle.load(open('z.pkl','rb')); A={x['id'][3:]:x for x in X if x['s']=='attach_z'}
key=lambda n: re.sub(r'\W+','_',re.sub(r'\.([oe])(\d*)\.?([lr]?)$',lambda x:f'_{x[1]}{x[2]}_{x[3].upper()}',n)).strip('_')
P=[];Q=[];N=[]
for n,(v,f) in Z.items():
    k=key(n)
    if k in A and len(f): a=raw(A[k])[0]; P.append((v.min(0)+v.max(0))/2); Q.append((a.min(0)+a.max(0))/2); N.append(k)
P,Q=np.array(P),np.array(Q); A1=np.c_[P,np.ones(len(P))]; ok=np.ones(len(P),bool)
for _ in range(8): M=np.linalg.lstsq(A1[ok],Q[ok],rcond=None)[0]; e=np.linalg.norm(A1@M-Q,axis=1); ok=e<max(4,np.percentile(e,70))
print(len(P),M.round(2).tolist(),np.percentile(e,[25,50,75,90,99]).round(1)); np.save('zM.npy',M); np.savez('zpairs.npz',P=P,Q=Q,e=e)
print([ (N[i],round(e[i],1)) for i in np.argsort(-e)[:25]])
