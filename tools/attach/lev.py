import pickle,re,sys
from reg import *
W='First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth'.lower().split()
def sh(b):
    b=b.lower(); n=next((i+1 for i,w in enumerate(W) if re.search(r'\b'+w,b)),0); return ('C' if 'cervical' in b else 'T' if 'thoracic v' in b else 'L' if 'lumbar v' in b else 'cc' if 'cartil' in b else 'R' if 'rib' in b else b[:12]+' ')+(str(n) if n else '')
def go(scs):
    for s in scs:
        d=pickle.load(open(f'sc_{s}.pkl','rb')); A=0
        V,F,_=d['m']; a=trimesh.Trimesh(V,F,process=False).area/len(V); print('==',s,sorted({sh(x) for x in d['B']}) if s not in('hand','foot') else '')
        for k,q in sorted(final(s,d).items()):
            u,c=np.unique(d['B'][q],return_counts=True); print(k[0],k[1],' '.join(sorted((f'{sh(x) if s not in ("hand","foot") else x}:{int(n*a)}' for x,n in zip(u,c)),key=lambda t:(t[0],int(re.search(r"(\d*):",t).group(1) or 0)))))
if __name__=='__main__': go(sys.argv[1:])
