from lm import *
def pick(V,F,VN,v,W,H,x,y,crop=None):
    if crop is not None:
        fk=F[(V[:,1][F].min(1)>crop[0])&(V[:,1][F].max(1)<crop[1])];u,ix=np.unique(fk,return_inverse=True);V,F,VN=V[u],ix.reshape(-1,3),VN[u]
    d=np.array(DIR[v],float);up=np.array((0,1,0) if abs(d[1])<.5 else ((0,0,-1) if d[1]>0 else (0,0,1)),float);r=np.cross(up,d)
    a,b=V@r,-(V@up);lo=np.array([a.min(),b.min()]);hi=np.array([a.max(),b.max()]);s=min((W-30)/(hi[0]-lo[0]),(H-30)/(hi[1]-lo[1]));c=(lo+hi)/2
    q=(np.array([x,y])-[W/2,H/2])/s+c;dd=np.hypot(a-q[0],b-q[1]);k=np.flatnonzero(dd<max(1.2,dd.min()+.4));j=k[np.argmax((V@d)[k])];return V[j],VN[j]
C={'humerus':[('Head of humerus','T','front',160,110),('Lesser tubercle','T','obl',175,140),('Intertubercular sulcus','T','obl',222,165),('Crest of greater tubercle','T','obl',280,250),('Crest of lesser tubercle','T','obl',225,225),('Olecranon fossa','B','back',290,345),('Coronoid fossa','B','front',245,355),('Groove for ulnar nerve','B','back',382,440)],
'femur':[('Fovea for ligament of head','T','xneg',228,92),('Intertrochanteric line','T','front',262,240)],
'tibia':[('Malleolar groove','B','back',284,292)],
'scapula':[('Infraglenoid tubercle','','xpos',146,222)],
'hip':[('Anterior superior iliac spine','','xpos',80,218),('Acetabular notch','','xpos',202,378),('Auricular surface','','xneg',152,155)],
'radius':[('Radial tuberosity','T','xneg',227,140)],
'fibula':[('Articular facet of lateral malleolus','B','xneg',215,322),('Malleolar fossa','B','xneg',214,366),('Lateral malleolus','B','xpos',185,310)],
'clavicle':[('Conoid tubercle','','front',345,111),('Impression for costoclavicular ligament','','below',185,75),('Sternal articular surface','','xneg',450,185)],
'sacrum':[('Body of first sacral vertebra','','front',213,165),('Base of coccyx','','front',205,388),('Apex of coccyx','','front',190,484)],
't5':[('Superior costal facet','','xneg',235,85)]}
SZ=lambda k:(560,520) if k=='humerus' else (430,520) if k in('sacrum','hip','scapula') else (420,380) if k in('atlas','axis','c4','t5') else (520,260) if k=='clavicle' else (430,400)
if __name__=='__main__':
    for k in (sys.argv[1:] or S):
        D=pickle.load(open(f'{k}_lm.pkl','rb'));V,F=D['V'],D['F'];VN=np.array(trimesh.Trimesh(V,F,process=False).vertex_normals);y=V[:,1];E={l[0]:l for l in D['L']}
        for t,cr,v,a,b in C.get(k,[]):
            p,n=pick(V,F,VN,v,*SZ(k),a,b,{'T':(y.max()-80,y.max()+1),'B':(y.min()-1,y.min()+80),'':None}[cr]);E[t]=[t,p,n,0.]
        D['L']=list(E.values());pickle.dump(D,open(f'{k}_f.pkl','wb'))
        P=[(i,l[1],l[2]) for i,l in enumerate(D['L'])]
        if k in('humerus','femur','tibia','radius','ulna','fibula'): cv2.imwrite(f'{k}_l.png',np.hstack([cell(V,F,VN,q,300,900,P) for q in('front','back','xneg','xpos')]));cv2.imwrite(f'{k}_e.png',np.hstack([cell(V,F,VN,q,420,400,P) for q in('top','below')]))
        print(k,' '.join(f'{i}:{l[0]};' for i,l in enumerate(D['L'])) if k in('fibula','sacrum') else '')
im=[cv2.imread(f'{k}_l.png') for k in('femur','tibia','fibula')];cv2.imwrite('A.png',np.hstack(im)) if __name__=='__main__' and not sys.argv[1:] else 0
im=[cv2.imread(f'{k}_l.png') for k in('radius','ulna')];cv2.imwrite('B.png',np.hstack(im)) if __name__=='__main__' and not sys.argv[1:] else 0
im=[cv2.imread(f'{k}_e.png') for k in('femur','tibia','fibula')];cv2.imwrite('C.png',np.vstack(im)) if __name__=='__main__' and not sys.argv[1:] else 0
