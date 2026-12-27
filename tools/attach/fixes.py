# corrections against Gray, Moore and Snell. L: areas set by hand: (name, role, scene, bone, points on the bone, radius in mm)
DROP={('ribs','Internal abdominal oblique','o'),('Teres major','o'),('Ulnar head of flexor carpi ulnaris','o'),('hip','External abdominal oblique','o'),('Gluteus medius','i'),('Gluteus minimus','i'),('Procerus','x'),('Rectus capitis posterior minor','i'),('Rectus capitis posterior minor','o'),('Rectus capitis anterior','i'),('Rectus capitis posterior major','o'),('Scalenus anterior','o'),('Scalenus medius','o'),('Scalenus posterior','o'),
('Deep head of flexor pollicis brevis','o'),('Opponens digiti minimi muscle of foot','o'),('Transverse head of adductor hallucis','i'),('Oblique head of adductor hallucis','i'),('Transverse head of adductor hallucis','o'),('Lateral head of flexor hallucis brevis','o'),('Frontalis','o'),('Spinalis capitis','i'),
('Extensor hallucis longus','i'),('Extensor carpi ulnaris','i'),('Abductor hallucis','o'),('Flexor digitorum brevis','o')}
RENAME={'External abdominal oblique':'External oblique','Internal abdominal oblique':'Internal oblique','Abdominal part of pectoralis major muscle':'Pectoralis major, abdominal part','Anterior belly of digastric':'Digastric, anterior belly','Oblique head of adductor hallucis':'Adductor hallucis, oblique head','Bucinator':'Buccinator'}
ROLE={('Anterior belly of digastric','i'):'o'}
FRONT={('scapula','Serratus anterior','i'):(.2,0,1),('ribs','Pectoralis major, sternocostal head','o'):(0,.2,1),('ribs','Pectoralis major, abdominal part','o'):(0,.2,1),('sternum','Pectoralis major, sternocostal head','o'):(0,.2,1)}
LAST=set()
KILL=set()
SWAP={'humerus':[(('Teres major','i'),('Latissimus dorsi','i'))]}
L=[('Gluteus medius','i','femur','femur',[(-138,884,-38),(-143,876,-31),(-147,866,-23)],4.6),('Gluteus minimus','i','femur','femur',[(-142,878,-15),(-141,865,-14)],5),
('Obturator internus and gemelli','i','femur','femur',[(-123,881,-38)],4.6),('Obturator externus','i','femur','femur',[(-120,870,-36)],4),('Iliotibial tract (gluteus maximus and tensor fasciae latae)','i','leg','Right tibia',[(-101,432,0)],6),
('Abductor hallucis','o','foot','calcaneus',[(-55,12,-44),(-58,11,-49)],4),('Flexor digitorum brevis','o','foot','calcaneus',[(-63,12,-42),(-67,13,-48)],4),('Abductor digiti minimi of foot','o','foot','calcaneus',[(-76,18,-41),(-76,14,-52)],3.6),('Plantaris','i','foot','calcaneus',[(-51,39,-65)],3),
('Digastric, posterior belly','o','skull','temporal',[(-48,1567,-32),(-48,1566,-43)],3),('Multifidus','o','sacrum','Sacrum',[(-14,968,-78),(-14,945,-92),(-14,925,-100)],5),('Erector spinae','o','sacrum','Sacrum',[(-3,982,-74),(-3,955,-95),(-3,922,-107)],3),('Erector spinae','o','sacrum','Sacrum',[(-30,965,-80),(-30,940,-91)],4),
('Gluteus maximus','o','sacrum','Sacrum',[(-36,932,-87),(-26,918,-88),(-12,899,-92),(-8,885,-95)],4),('Levator ani','i','sacrum','Sacrum',[(-9,882,-90),(-5,872,-92)],2.6)]

# second review: areas moved to the named line, lip or facet of the books (Gray, Moore, Snell)
CLIP={('femur','Vastus lateralis','o'):lambda V:V[:,1]>600,('femur','Adductor magnus','i'):lambda V:V[:,1]<505,
 ('hip','Adductor magnus','o'):lambda V:V[:,2]>-45}
WIPE={('femur','Pectineus','i'),('femur','Adductor brevis','i'),('femur','Adductor longus','i'),('hip','Semimembranosus','o'),('hip','Semitendinosus','o'),('hip','Long head of biceps femoris','o'),
 ('humerus','Pectoralis major','i'),('humerus','Latissimus dorsi','i'),('humerus','Teres major','i'),('hip','Tensor fasciae latae','o')}
SWAP={}
def _set(n,r,s,b,p,rad):
    global L
    L=[x for x in L if not (x[0]==n and x[1]==r and x[2]==s)]+[(n,r,s,b,q,rad) for q in (p if isinstance(p[0],list) else [p])]
_F=lambda n,r,p,rad:_set(n,r,'femur','femur',p,rad); _H=lambda n,p,rad:_set(n,'o','hip','hip bone',p,rad); _U=lambda n,p,rad:_set(n,'i','humerus','humerus',p,rad)
_F('Gluteus medius','i',[[(-137,884,-40),(-140,880,-36)],[(-143,877,-30),(-145,868,-25)],[(-145,868,-25),(-147,858,-19)]],7)
_F('Gluteus minimus','i',[(-141,877,-14),(-140,863,-12)],6)
_F('Obturator internus and gemelli','i',[(-125,883,-35)],4.6); _F('Obturator externus','i',[(-121,873,-33)],4.2)
_F('Pectineus','i',[(-101,808,-31),(-101,790,-26),(-99,768,-21)],2.2)
_F('Adductor brevis','i',[(-108,802,-33),(-106,785,-27),(-104,765,-24),(-99,740,-20),(-96,718,-19)],2.2)
_F('Adductor longus','i',[(-93,742,-16),(-91,715,-17),(-91,690,-17),(-89,660,-16),(-86,637,-15)],2.2)
_F('Adductor magnus','i',[(-112,812,-38),(-111,790,-28),(-109,765,-24),(-105,740,-22),(-101,715,-21),(-96,690,-19),(-94,662,-19),(-91,639,-18),(-86,617,-15),(-82,589,-16),(-75,566,-15),(-70,552,-14)],2.3)
_F('Vastus medialis','o',[(-97,780,-18),(-93,747,-13),(-88,705,-10),(-87,690,-12),(-85,662,-12),(-82,639,-10),(-79,611,-11),(-73,589,-9),(-70,562,-11),(-64,538,-12)],3)
_H('Semimembranosus',[(-72,853,-66),(-69,844,-61)],5.5); _H('Long head of biceps femoris',[(-60,851,-69)],4.8); _H('Semitendinosus',[(-52,844,-66),(-56,838,-63)],5)
_H('Adductor magnus',[(-66,837,-56),(-57,834,-57),(-46,836,-50),(-40,837,-41)],4.5)
_H('Tensor fasciae latae',[(-131,972,34),(-134,985,30),(-138,1000,20)],3.6)
_U('Pectoralis major',[(-181,1374,-12),(-182,1355,-13),(-183,1338,-13),(-187,1318,-14)],3); _U('Latissimus dorsi',[(-174,1374,-11),(-172,1355,-14),(-173,1342,-16)],2.6); _U('Teres major',[(-165,1368,-15),(-165,1352,-20),(-170,1336,-20)],3)
_K=lambda n,p,rad:_set(n,'o','foot','calcaneus',p,rad)
_K('Abductor hallucis',[(-54,12,-46),(-56,11,-53)],4.2); _K('Flexor digitorum brevis',[(-62,12,-43),(-64,11,-52)],3.8); _K('Abductor digiti minimi of foot',[[(-76,17,-43),(-75,12,-56)],[(-75,12,-56),(-68,10,-55)]],3.6)
_H('Long head of biceps femoris',[(-60,851,-69)],5.6)
L+=[('Gluteus medius','o','hip','hip bone',[(-108,1018,-37),(-133,1014,-20),(-142,1007,-4),(-142,998,8),(-138,992,15)],8.5)]
WIPE|={('scapula','Serratus anterior','i'),('scapula','Subscapularis','o')}
_set('Serratus anterior','i','scapula','scapula',[[(-72,1409,-70),(-66,1400,-76)],[(-91,1281,-95),(-92,1270,-96)]],8)
L+=[('Serratus anterior','i','scapula','scapula',[(-61,1392,-81),(-60,1372,-88),(-62,1350,-91),(-64,1330,-94),(-67,1314,-98),(-76,1298,-101),(-84,1284,-98)],3.6)]
_set('Subscapularis','o','scapula','scapula',[[(-114,1384,-54),(-95,1385,-67),(-78,1386,-77)],[(-112,1370,-62),(-77,1368,-82)],[(-112,1353,-65),(-77,1350,-86)],[(-108,1335,-74),(-79,1333,-90)],[(-104,1318,-82),(-83,1316,-94)],[(-103,1302,-86),(-90,1300,-94)]],9)
L+=[('Brachialis','i','forearm','ulna',[(-214,1104,-19),(-214,1095,-20)],4)]
WIPE|={('mandible','Platysma','i'),('foot','Quadratus plantae','o'),('hyoid','Mylohyoid','i'),('hyoid','Sternohyoid','i'),('hyoid','Geniohyoid','i')}
_set('Platysma','i','mandible','Mandible',[(-41,1518,18),(-35,1512,33),(-28,1508,45),(-17,1504,56)],2.6)
L+=[('Medial pterygoid','i','mandible','Mandible',[(-38,1545,1),(-36,1533,7)],6)]
_set('Quadratus plantae','o','foot','calcaneus',[(-65,34,-22),(-62,30,-32),(-57,23,-39)],5)
L+=[('Quadratus plantae','o','foot','calcaneus',[(-79,25,-26),(-79,22,-34)],3)]
_h=lambda n,p,r:_set(n,'i','hyoid','Hyoid bone',p,r)
_h('Geniohyoid',[(-2,1510,26),(-9,1509,25)],2.6); _h('Mylohyoid',[(-1.5,1506,27),(-10,1505.5,25)],1.4); _h('Sternohyoid',[(-1.5,1502.5,26),(-9,1502,25)],2)
L+=[('Erector spinae','o','sacrum','Sacrum',[(-30,940,-91),(-20,920,-98),(-8,911,-103),(-3,916,-106)],3)]
CLIP[('scapula','Teres minor','o')]=lambda V:V[:,1]>1323
WIPE|={('femur','Vastus medialis','o')}
L+=[('Vastus medialis','o','femur','femur',[(-102,842,-9),(-95,826,-13),(-94,808,-17),(-97,792,-19)],3.2),('Vastus medialis','o','femur','femur',[(-64,538,-12),(-58,518,-13)],2.6)]
CLIP[('mandible','Medial pterygoid','i')]=lambda V:V[:,1]<1544
L+=[('Geniohyoid','o','mandible','Mandible',[(-1.5,1509,57)],3)]
