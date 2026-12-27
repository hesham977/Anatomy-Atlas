import numpy as np, networkx as nx
from skimage.morphology import skeletonize
from scipy import ndimage as N
L=np.load('lab.npy'); O=np.array([-17.3069,-7.3702,-.1107]); m=(L==2)|(L==1); z0=[max(0,a-3) for a in np.argwhere(m).min(0)]; z1=np.argwhere(m).max(0)+4
v=(L==2)[z0[0]:z1[0],z0[1]:z1[1],z0[2]:z1[2]]; v=N.binary_closing(v,iterations=2)
sk=np.argwhere(skeletonize(v)); G=nx.Graph(); S={tuple(int(x) for x in p) for p in sk}
for p in S:
    for a in range(-1,2):
        for b in range(-1,2):
            for c in range(-1,2):
                q=(p[0]+a,p[1]+b,p[2]+c)
                if q!=p and q in S: G.add_edge(p,q,weight=(a*a+b*b+c*c)**.5)
ids={p:i for i,p in enumerate(S)}; back=list(ids); G=nx.relabel_nodes(G,ids); print(len(S)); C=[c for c in nx.minimum_cycle_basis(G,weight='weight') if len(c)>25]; C=[[back[i] for i in c] for c in C]
for c in C:
    P=(np.array(c)+z0)[:,::-1]*.125+O; ce=P.mean(0); u,s,w=np.linalg.svd(P-ce); print(len(c),'centre',ce.round(1),'normal',w[2].round(2),'flat',(s/np.sqrt(len(c))).round(2),P.min(0).round(1),P.max(0).round(1))
np.save('sk.npy',(sk+z0)[:,::-1]*.125+O)
# EAC and IAC axes
for k,n in ((11,'EAC'),(6,'CVN'),(13,'ICA'),(4,'INC')):
    P=np.argwhere(L==k)[:,::-1]*.125+O; w=np.linalg.svd((P-P.mean(0))[::max(1,len(P)//20000)],full_matrices=False)[2]; print(n,P.mean(0).round(1),w[0].round(2))
