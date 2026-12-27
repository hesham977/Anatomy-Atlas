"""more bone points: places picked on pictures of the male bones (see lm.py), ends of bones found by direction, joints between two existing points"""
from jn import *; import jn1; from lm import pick,old
R='Right '; OUT={}   # (name, t) -> P, n   on male bones
def p(b,t,side,x,y,crop=None):
    q=pick('^'+re.escape(b)+'$',side,x,y,crop); assert q is not None,(b,t); OUT[b,t]=q
def ext(b,t,box,d):
    v,f=BB['m'].m(b); m=trimesh.Trimesh(v,f,process=False); n=np.array(m.vertex_normals); k=np.where(box(v))[0]; d=np.array(d,float)/np.linalg.norm(d); i=k[np.argmax(v[k]@d)]; OUT[b,t]=(v[i],n[i])
p(R+'calcaneus','Posterosuperior prominence of calcaneal tuberosity','L',46,205); p(R+'calcaneus','Crucial angle (of Gissane)','L',390,210)
p(R+'talus','Medial shoulder of trochlea of talus','T',488,215); p(R+'talus','Lateral shoulder of trochlea of talus','T',165,215)
p(R+'cuboid bone','Calcaneal process of cuboid bone','M',575,440)
a=(280,560,340); p(R+'tibia','Anterior colliculus of medial malleolus','M',262,488,a); p(R+'tibia','Intercollicular groove of medial malleolus','M',385,405,a); p(R+'tibia','Posterior colliculus of medial malleolus','M',480,412,a)
p(R+'tibia','Groove for semimembranosus','B',165,78,(200,10,440)); p(R+'tibia','Area for deep infrapatellar bursa','F',225,118,(200,10,440))
v=BB['m'].m(R+'tibia')[0]; y0=v[:,1].min(); v2=v[(v[:,1]<y0+45)]; pla=np.percentile(v2[v2[:,0]<np.median(v2[:,0])][:,1],2)
ext(R+'tibia','Anterior tubercle of distal tibia (of Tillaux-Chaput)',lambda v:(v[:,1]>pla)&(v[:,1]<pla+12),(-.75,0,.66))
def phys(b,t,y,d,yr=3):
    ext(b,t,lambda v:abs(v[:,1]-y)<yr,d)
tv=BB['m'].m(R+'tibia')[0]; fv=BB['m'].m(R+'femur')[0]; fb=BB['m'].m(R+'fibula')[0]; rv=BB['m'].m(R+'radius')[0]; uv=BB['m'].m(R+'ulna')[0]
mk={t:q for t,q in old(R+'femur')}
def ray(b,t,x,y,z=(0,0,1)):
    m=trimesh.Trimesh(*BB['m'].m(b),process=False); o=np.array([x,y,0.])+np.array(z)*900.; loc,_,ti=trimesh.ray.ray_triangle.RayMeshIntersector(m).intersects_location([o],[-np.array(z,float)]); i=np.argmax(loc@np.array(z)); OUT[b,t]=(loc[i],m.face_normals[ti[i]])
cx=lambda v,y,h=4:(lambda w:(w[:,0].min()+w[:,0].max())/2)(v[abs(v[:,1]-y)<h])
y=mk['Adductor tubercle'][1]; ray(R+'femur','Site of distal epiphysial line of femur',cx(fv,y),y)
y=tv[:,1].max()-20; ray(R+'tibia','Site of proximal epiphysial line of tibia',cx(tv,y)+12,y); y=pla+13; ray(R+'tibia','Site of distal epiphysial line of tibia',cx(tv,y),y)
y=fb[:,1].max()-20; ray(R+'fibula','Site of proximal epiphysial line of fibula',cx(fb,y),y,(-1,0,0) if 0 else (0,0,1)); y=pla; ray(R+'fibula','Site of distal epiphysial line of fibula',cx(fb,y),y)
y=rv[:,1].min()+16; ray(R+'radius','Site of distal epiphysial line of radius',cx(rv,y),y,(0,0,-1)); y=uv[:,1].min()+13; ray(R+'ulna','Site of distal epiphysial line of ulna',cx(uv,y),y,(0,0,-1))
f=(200,0,420); p(R+'femur','Site of epiphysial line of head of femur','F',272,125,f); p(R+'femur','Head–neck junction of femur','F',300,185,f); p(R+'femur','Spiral line of femur','F',268,335,f); p(R+'femur','Lateral condylopatellar sulcus','U',262,262)
p(R+'scapula','Anteroinferior rim of glenoid cavity','L',400,195); p(R+'clavicle','Nutrient foramen of clavicle','U',245,345); p(R+'clavicle','Posterior surface of clavicle','B',230,295)
c=(180,280,460); p(R+'hip bone','Acetabular roof (weight-bearing dome)','L',360,195,c); p(R+'hip bone','Anterior wall of acetabulum','L',500,300,c); p(R+'hip bone','Posterior wall of acetabulum','L',205,330,c)
p(R+'hip bone','Site of ischiopubic synchondrosis (fused in the adult)','L',325,570); p(R+'hip bone','Site of accessory sacro-iliac facet (inconstant)','M',455,175)
p(R+'patella','Lateral border of patella','B',598,320); p(R+'patella','Medial border of patella','B',18,320); p(R+'patella','Non-articular part of posterior surface of patella','B',330,525)
p(R+'humerus','Site of supracondylar process (inconstant)','M',350,327,(200,400,420))
p(R+'ulna','Fovea of ulna','U',178,76); p(R+'ulna','Distal articular surface of head of ulna','U',150,45)
p(R+'fibula','Anterior tubercle of lateral malleolus','L',408,265,(280,550,350)); p(R+'scaphoid','Nutrient foramina of scaphoid (along the dorsal ridge)','B',420,268)
p(R+'temporal bone','Inferior surface of petrous part','U',430,310); p(R+'temporal bone','Hiatus for greater petrosal nerve','T',372,318); p(R+'temporal bone','Cerebral surface of squamous part','M',230,190)
p(R+'palatine bone','Palatine surface of horizontal plate','U',420,110); p(R+'palatine bone','Lesser palatine foramina','U',215,252); p(R+'zygomatic bone','Infra-orbital margin of zygomatic bone','F',385,372); p(R+'nasal bone','Medial border of nasal bone','F',362,180)
p(R+'maxilla','Lacrimal notch','M',290,280); p(R+'maxilla','Nasal surface of maxilla','M',240,428); p(R+'maxilla','Alveolar foramina','L',140,430); p(R+'maxilla','Interalveolar septa of maxilla','U',352,188); p(R+'maxilla','Interradicular septa of maxilla','U',303,388)
p(R+'lunate','Palmar horn of lunate','L',520,485); p(R+'lunate','Dorsal horn of lunate','L',65,520); p(R+'triquetral','Dorsal ridge of triquetrum','B',310,250)
p('Mandible','Groove for facial artery','L',238,466); p('Vomer','Superior border of vomer','L',130,140); p('Vomer','Anterior border of vomer','L',482,312); p('Vomer','Inferior border of vomer','L',350,512); p('Vomer','Groove for nasopalatine nerve (vomerine groove)','L',330,380)
p('Sphenoid bone','Site of sphenoidal emissary foramen (of Vesalius, inconstant)','T',213,245); p('Sphenoid bone','Palatovaginal groove','U',226,350); p('Sphenoid bone','Groove for abducens nerve','B',362,248); p('Sphenoid bone','Sphenoidal part of clivus','B',312,252)
p('Sacrum and coccyx','Site of accessory sacro-iliac facet of sacrum (inconstant)','B',455,215); p('Sacrum and coccyx','Body of first sacral vertebra','F',310,150); p('Sacrum and coccyx','Laminae of first sacral vertebra','B',345,112)
p('Frontal bone','Granular foveolae','B',352,112)
p(R+'first metatarsal bone','Crista of head of first metatarsal bone (between the sesamoid grooves)','U',258,140); p(R+'fifth metatarsal bone','Metaphysial–diaphysial junction of fifth metatarsal bone','T',345,215); p(R+'fifth metacarpal bone','Neck of fifth metacarpal bone','M',262,445)
p(R+'medial cuneiform bone','Attachment of Lisfranc ligament (medial cuneiform)','L',430,330); p(R+'second metatarsal bone','Attachment of Lisfranc ligament (second metatarsal)','M',528,228)
v=BB['m'].m(R+'first metacarpal bone')[0]; ext(R+'first metacarpal bone','Palmar beak of base of first metacarpal bone',lambda v:v[:,1]>v[:,1].max()-9,(.7,-.2,.7)); ext(R+'fifth metacarpal bone','Tubercle of base of fifth metacarpal bone',lambda v:v[:,1]>v[:,1].max()-9,(1,0,-.2))
c1=dict(old('Atlas')); p_=c1['Groove for vertebral artery']; m=trimesh.Trimesh(*BB['m'].m('Atlas'),process=False); q,_,t=trimesh.proximity.closest_point(m,p_[None]+np.array([[-1.5,0,1.5]])); OUT['Atlas','Site of canal for vertebral artery (arcuate foramen, inconstant)']=(q[0],m.face_normals[t[0]])
for f in ('index finger','middle finger','ring finger','little finger'):
    for k,prox in (('Middle','Proximal'),('Distal','Middle')):
        b=f'{k} phalanx of right {f}'; v,fc=BB['m'].m(b); w=BB['m'].m(f'{prox} phalanx of right {f}')[0]; n=np.array(trimesh.Trimesh(v,fc,process=False).vertex_normals)
        ax_=np.linalg.svd(v-v.mean(0),full_matrices=False)[2][0]; ax_*=np.sign((v.mean(0)-w.mean(0))@ax_); s=v@ax_; k2=np.where(s<s.min()+.16*(s.max()-s.min()))[0]; pal=np.array([0,0,1.])-ax_[2]*ax_; pal/=np.linalg.norm(pal)
        for t,d in ((('Dorsal tubercle of base of middle phalanx (central slip)' if k=='Middle' else 'Dorsal lip of base of distal phalanx (terminal tendon)'),-pal),(('Palmar lip of base of middle phalanx' if k=='Middle' else 'Palmar tubercle of base of distal phalanx (profundus)'),pal)):
            i=k2[np.argmax(v[k2]@d)]; OUT[b,t]=(v[i],n[i])
pickle.dump(OUT,open('jn3.pkl','wb')); print(len(OUT))
