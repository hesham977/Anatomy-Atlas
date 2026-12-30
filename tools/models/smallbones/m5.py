from parts import *
from m4 import clip,N,J
def area(g,key,bone):
    H,G,L=_c[g]
    if key not in L: return None
    q=np.array([bool(re.search(bone,x)) for x in L[key]]); 
    if not q.any(): return None
    m=trimesh.Trimesh(G[key][0]+np.array(H['c']),G[key][2][q],process=False); m.remove_unreferenced_vertices(); return m
from base import _c
def facets(B,pairs,gap):
    """joint surfaces: parts of two neighbour bones that look at each other; B: name -> bone"""
    o={}
    for key,a,b,g in pairs:
        for A_,m in zip((a,b),patch(B[a],B[b],g or gap,face=-.45)):
            i=np.flatnonzero(m)
            if len(i)<12: continue
            z=B[A_].submesh([i],append=True,repair=False); z.merge_vertices(); cs=[c for c in z.split(only_watertight=False) if c.area>9]
            for c in cs: c.vertices=c.vertices+c.vertex_normals*.12; o.setdefault((key,A_),[]).append(c)
    return o
def carp():
    bones=dict(sca='scaphoid',lun='lunate',tri='triquetral',pis='pisiform',tzm='trapezium',tzd='trapezoid',cap='capitate',ham='hamate',mc='metacarpal'); S=dict(sca=(-6,16,0),lun=(4,18,0),tri=(14,14,0),pis=(24,20,6),tzm=(-20,4,0),tzd=(-7,-4,0),cap=(1,-3,0),ham=(10,-3,0),mc=(0,-17,0))
    M=[('fcu','flexor_carpi_ulnaris_i',['pis']),('adm','abductor_digiti_minimi_of_hand_o',['pis']),('apb','abductor_pollicis_brevis_o',['sca','tzm']),('opp','opponens_pollicis_o',['tzm']),('fps','flexor_pollicis_brevis_superficial_head_o',['tzm']),('fpd','flexor_pollicis_brevis_deep_head_o',['tzd','cap']),('adp','adductor_pollicis_oblique_head_o',['cap','mc']),('fdm','flexor_digiti_minimi_brevis_of_hand_o',['ham']),('odm','opponens_digiti_minimi_of_hand_o',['ham']),('fcr','flexor_carpi_radialis_i',['mc']),('apl','abductor_pollicis_longus_i',['mc']),('ecl','extensor_carpi_radialis_longus_i',['mc']),('ecb','extensor_carpi_radialis_brevis_i',['mc']),('ecu','extensor_carpi_ulnaris_i',['mc'])]
    X=[('rc','sca','rad',4),('rc','lun','rad',4),('rc','tri','lunx',0)][:2]+[('mid',a,b,0) for a,b in(('sca','cap'),('sca','tzm'),('sca','tzd'),('lun','cap'),('lun','ham'),('tri','ham'))]+[('ic',a,b,0) for a,b in(('sca','lun'),('lun','tri'),('tzm','tzd'),('tzd','cap'),('cap','ham'))]+[('pt','pis','tri',0)]+[('cm',a,'mc',0) for a in('tzm','tzd','cap','ham')]
    bones['rad']='rad'
    return build('hand',bones,S,M,X,2.6,lambda B:{**B,'mc':clip(B['mc'],(-306,840,N),(N,N,N))},'forearm','radius')
def build(g,bones,S,M,X,gap,cut,g2,rx2):
    ex=bones.pop('rad',None); B={k:fine(g,rx) for k,rx in bones.items()}; B=cut(B); o=dict(B)
    if ex: o['rad']=fine(g2,rx2)
    FC=facets(o,X,gap); P={}
    for k,m in B.items(): z=m.copy(); z.vertices=z.vertices+S[k]; P[k]=z
    lo,hi=np.array([(b.bounds[0]) for b in B.values()]).min(0),np.array([(b.bounds[1]) for b in B.values()]).max(0)
    for (key,b),L in FC.items():
        if b not in S: continue
        for c in L: c.vertices=c.vertices+S[b]; P.setdefault('j_'+key,[]).append(c)
    for name,key,where in M:
        for b in where:
            a=area(g,key,bones[b])
            if a is None: print('NO AREA',name,b); continue
            a.vertices=a.vertices+a.vertex_normals*.25+S[b]; c=a.triangles_center-S[b]; a=a.submesh([np.flatnonzero(((c>=lo-1)&(c<=hi+1)).all(1))],append=True,repair=False); P.setdefault(name,[]).append(a)
    return {k:(J(v) if isinstance(v,list) else v) for k,v in P.items()}
def tars():
    bones=dict(tal='talus',cal='calcaneus',nav='avicular',cub='cuboid',cm='medial cun',ci='intermediate cun',cl='lateral cun',mt='metatarsal'); S=dict(tal=(6,26,-4),cal=(0,-10,-22),nav=(4,8,12),cub=(-14,-8,4),cm=(12,-2,26),ci=(2,10,28),cl=(-7,6,22),mt=(-4,-6,44))
    M=[('ts','triceps_surae_calcaneal_tendon_i',['cal']),('pla','plantaris_i',['cal']),('abh','abductor_hallucis_o',['cal']),('fdb','flexor_digitorum_brevis_o',['cal']),('adm','abductor_digiti_minimi_of_foot_o',['cal']),('qp','quadratus_plantae_o',['cal']),('edb','extensor_digitorum_brevis_o',['cal']),('ehb','extensor_hallucis_brevis_o',['cal']),('tp','tibialis_posterior_i',['cal','nav','cub','cm','ci','cl','mt']),('fhb','flexor_hallucis_brevis_o',['cub','cl']),('ta','tibialis_anterior_i',['cm','mt']),('fl','fibularis_longus_i',['cm','mt']),('fb','fibularis_brevis_i',['mt']),('ft','fibularis_tertius_i',['mt']),('ahd','adductor_hallucis_oblique_head_o',['mt'])]
    X=[('st','tal','cal',0),('tn','tal','nav',0),('cc','cal','cub',0),('cn','nav','cm',0),('cn','nav','ci',0),('cn','nav','cl',0),('ic','cm','ci',0),('ic','ci','cl',0),('ic','cl','cub',0),('ic','nav','cub',0)]+[('tm',a,'mt',0) for a in('cm','ci','cl','cub')]+[('an','tal','rad',4.2)]
    bones['rad']='rad'; return build('foot',bones,S,M,X,3.2,lambda B:{**B,'mt':clip(B['mt'],(N,N,-60),(N,N,56))},'leg','tibia|fibula')
R='#e0322b'; Bl='#2f6fe4'
CC=dict(sca='#7db7ea',lun='#f3c553',tri='#58bb77',pis='#dd8fb0',tzm='#ee9a3d',tzd='#b58fd6',cap='#8fd0c0',ham='#e9b0a0',mc='#efe6d2',tal='#7db7ea',cal='#f3d58a',nav='#58bb77',cub='#ee9a3d',cm='#b58fd6',ci='#8fd0c0',cl='#e9b0a0',mt='#efe6d2')
J_='#dfeaf2'
if __name__=='__main__':
    import pickle; a,b=carp(),tars(); pickle.dump((a,b),open('/home/claude/cv/m5.pkl','wb')); I_={'fcu','fcr','apl','ecl','ecb','ecu','ts','pla','tp','ta','fl','fb','ft'}; print(list(a),list(b))
    c=lambda P:[(m,CC.get(k) or('#ffffff' if k[:2]=='j_' else Bl if k in I_ else R)) for k,m in P.items()]
    w=(-256,880,22);z=(-88,56,8)
    sheet([render(c(a),0,0,w,46,W=1000,title='palm'),render(c(a),180,0,w,46,W=1000,title='back'),render(c(b),-90,15,z,82,W=1000,title='lat'),render(c(b),90,10,z,82,W=1000,title='med'),render(c(b),180,-75,z,82,W=1000,title='sole'),render(c(b),0,70,z,82,W=1000,title='top')],'/tmp/m5.jpg',2)
