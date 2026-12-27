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
