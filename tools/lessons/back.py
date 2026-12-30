"""Lectures of the back and vertebral column -> data-les/bk.json. (ui125: a topic on typical and atypical vertebrae and links to three models were added straight into bk.json; tools/models/vertebrae/wire.py.) Texts written for this atlas; run from the root of the repository."""
import json
SK={"y":"S","k":1,"x":["=skin|skin of body"],"side":"b"}
C='=(atlas|axis|[a-z]+ cervical vertebra.*)'; T='=[a-z]+ thoracic vertebra'; L='=[a-z]+ lumbar vertebra'
CTL=[C+'#7db7ea',T+'#f3c553',L+'#58bb77','sacrum#ee8d7c','coccyx#ee8d7c']
COL=['vertebra','atlas','axis','sacrum','coccyx']
def s(y,k,*x,side='b'): return {"y":y,"k":k,"x":list(x),"side":side}
def t(title,sets,notes,**k): return {"t":title,"s":sets+[SK],"n":notes,"side":"b",**k}
lec=[]
# ------------------------------------------------------------------ 1
lec.append({"t":"Vertebral column and vertebrae","topics":[
 t("Regions and surface levels",[s('B',3,*CTL),s('B',2,'disc of|intervertebral disc#9fc0dd'),s('B',1,'hip bone','scapula','occipital bone','rib')],
  ["**33 vertebrae:** 7 cervical, 12 thoracic, 5 lumbar, 5 sacral and usually 4 coccygeal.","The spines are felt in the midline furrow of the back; count them down from **C7** or up from **L4**."],
  d=["post","left"],dx=["ant"],fit=["atlas","coccyx"],
  tb=[[["Landmark on the skin","Vertebral level"],["Most prominent spine at the root of the neck","**C7** (sometimes T1)"],["Medial end of the spine of the scapula","Spine of **T3**"],["Inferior angle of the scapula","Spine of **T7**"],["Highest points of the iliac crests","**L4**"],["Dimples over the posterior superior iliac spines","**S2**"]]],
  cl=["The line between the **iliac crests** guides lumbar puncture to L3–L4 or L4–L5."],lk=[["Curvatures of the column","lec","gen.2.5"]]),
 t("Typical cervical vertebra",[s('B',3,'=fourth cervical vertebra#7db7ea'),s('B',1,'=(third|fifth) cervical vertebra')],
  ["**C3–C6** are typical: small wide body, large triangular vertebral foramen, short **bifid** spine.","The **foramen transversarium** carries the **vertebral artery** (from C6 up), its veins and sympathetic fibres.","The **uncinate processes** on the sides of the body form the uncovertebral joints."],
  d=["lat","post"],dx=["ant","sup"],fit=["=fourth cervical vertebra"],lm=["Foramen transversarium","Uncinate process","Anterior tubercle","Posterior tubercle","Spinous process","Groove for spinal nerve","Articular pillar","Vertebral body"],
  cl=["Bony outgrowths at the uncovertebral or facet joints can narrow the **intervertebral foramen** and press on a cervical nerve."]),
 t("Atlas (C1)",[s('B',3,'atlas#7db7ea'),s('B',1,'axis','occipital bone')],
  ["A ring with **no body and no spine**: anterior arch, posterior arch and two **lateral masses**.","The kidney-shaped upper facets hold the occipital condyles: **nodding** (“yes”).","The **vertebral artery** and the **first cervical nerve** lie in the groove on the posterior arch."],
  d=["sup","post"],dx=["ant","lat"],fit=["atlas"],lm=["Anterior arch","Posterior arch","Lateral mass","Groove for vertebral artery","Anterior tubercle","Posterior tubercle","Superior articular surface","Facet for dens","Foramen transversarium"],
  cl=["**Jefferson fracture:** a blow on the top of the head breaks the ring of the atlas. The canal becomes wider, so the cord often escapes."]),
 t("Axis (C2)",[s('B',3,'axis#7db7ea'),s('B',1,'atlas','=third cervical vertebra')],
  ["The **dens** is the body of the atlas joined to the axis during development.","The atlas and the head turn around the dens: **rotation** (“no”).","The spine is large and bifid: the first spine felt below the occipital bone."],
  d=["ant","lat"],dx=["post","sup"],fit=["axis"],lm=["Dens axis","Apex of dens","Anterior articular facet of dens","Superior articular surface of axis","Spinous process","Transverse process","Pedicle"],
  cl=["**Hangman’s fracture:** break through both pars interarticularis (pedicle region) of C2 by forced extension.","A fracture through the **base of the dens** often heals poorly, because the blood supply of the dens is easily cut."]),
 t("Seventh cervical vertebra (vertebra prominens)",[s('B',3,'=seventh cervical vertebra.*#7db7ea'),s('B',1,'=sixth cervical vertebra','=first thoracic vertebra')],
  ["Long spine that is **not bifid**; the lower end of the nuchal ligament is attached to it.","Its foramen transversarium is small and usually carries only **veins**: the vertebral artery enters at **C6**."],
  d=["post","lat"],dx=["sup"],fit=["=seventh cervical vertebra.*"],lm=["Spinous process","Transverse process","Foramen transversarium","Vertebral body"],
  cl=["A **cervical rib** grows from the costal part of its transverse process and can press on the lower trunk of the brachial plexus and the subclavian artery."]),
 t("Typical thoracic vertebra",[s('B',3,'=sixth thoracic vertebra#f3c553'),s('B',1,'=(fifth|seventh) thoracic vertebra')],
  ["**Heart-shaped** body, small round foramen, long spine sloping downwards.","**Costal facets:** two half-facets on each side of the body for the heads of two ribs; one on the transverse process for the tubercle of its own rib.","Rib 6 meets the bodies of **T5 and T6** and the transverse process of **T6**."],
  d=["lat","post"],dx=["ant"],fit=["=sixth thoracic vertebra"],lm=["Superior costal facet","Inferior costal facet","Transverse costal facet","Spinous process","Pedicle","Lamina","Transverse process","Vertebral body"],lk=[["Costovertebral joints","lec","thx.1.9"]]),
 t("Atypical thoracic vertebrae",[s('B',3,'=first thoracic vertebra#f3c553','=(tenth|eleventh|twelfth) thoracic vertebra#ee9a3d'),s('B',2,'=(second|third|fourth|fifth|sixth|seventh|eighth|ninth) thoracic vertebra'),s('B',1,'rib')],
  ["The differences are in the facets for the ribs."],d=["lat","post"],dx=["ant"],fit=[T],
  tb=[[["Vertebra","Facets on the body (each side)","Facet on the transverse process"],["**T1**","One **complete** for rib 1 and a small half-facet for rib 2","Yes"],["**T10**","Usually one, for rib 10","Yes, often small"],["**T11, T12**","One complete, near or on the pedicle","**None**"]]],
  cl=["At the **thoracolumbar junction** (T11–L2) a stiff part of the column meets a mobile part: most fractures of the thoracic and lumbar column are here."]),
 t("Lumbar vertebra",[s('B',3,'=third lumbar vertebra#58bb77'),s('B',1,'=(second|fourth) lumbar vertebra')],
  ["**Large kidney-shaped** body, triangular foramen, thick square spine.","No costal facets and no foramen in the transverse process.","**L5** has the largest body, higher in front than behind, and thick transverse processes for the iliolumbar ligament."],
  d=["lat","post"],dx=["ant"],fit=["=third lumbar vertebra"],lm=["Mammillary process","Accessory process","Pars interarticularis","Superior articular process","Inferior articular process","Spinous process","Pedicle","Vertebral body"],
  cl=["**Spondylolysis:** a break in the **pars interarticularis**, most often of L5. If the body then slides forwards it is **spondylolisthesis**."]),
 t("Sacrum",[s('B',3,'sacrum#ee8d7c'),s('B',1,'hip bone','=fifth lumbar vertebra','coccyx')],
  ["Five fused vertebrae; the base has the **promontory** in front.","**Four pairs of foramina:** ventral rami leave in front, dorsal rami behind.","The **sacral hiatus** is where the laminae of S5 (sometimes S4) do not meet; the **sacral horns** beside it are felt under the skin.","The **auricular surface** meets the ilium at the sacro-iliac joint."],
  d=["ant","post"],dx=["lat"],fit=["sacrum"],lm=["Promontory","Ala of sacrum","Anterior sacral foramina","Posterior sacral foramina","Median sacral crest","Sacral hiatus","Sacral horn","Auricular surface"],
  tb=[[["Feature","Male","Female"],["Shape","Longer, narrower","**Shorter, wider**"],["Curve","More even","Flatter above, sharper below"],["Body of S1 compared with each ala","Wider","About equal or narrower"]]],
  cl=["**Caudal epidural block:** the needle passes through the sacral hiatus. The dural sac ends at about **S2**."]),
 t("Coccyx",[s('B',3,'coccyx#ee8d7c'),s('B',1,'sacrum','hip bone')],
  ["Usually **four** small vertebrae (3 to 5), more or less fused.","Gives attachment to part of **gluteus maximus**, coccygeus, levator ani (through the anococcygeal body) and the end of the **filum terminale**."],
  d=["post","lat"],dx=["ant"],fit=["coccyx"],lm=["Base of coccyx","Apex of coccyx","Coccygeal horn","Transverse process of coccyx","Sacrococcygeal joint"],
  cl=["A fall on the buttocks can injure the coccyx: pain on sitting (**coccydynia**)."]),
]})
# ------------------------------------------------------------------ 2
lec.append({"t":"Joints and ligaments of the column","topics":[
 t("Intervertebral discs",[s('B',3,'disc of|intervertebral disc#7fb8dd'),s('B',2,'vertebra','atlas','axis','sacrum')],
  ["**23 discs**, from C2–C3 to L5–S1. There is **no disc** between the occipital bone and C1 or between C1 and C2.","**Anulus fibrosus:** rings of fibrocartilage. **Nucleus pulposus:** gel in the middle, a remnant of the **notochord**.","They make about one quarter of the length of the column. In the neck and loin they are thicker **in front**, which gives the lordosis."],
  d=["left","ant"],dx=["post"],fit=["atlas","sacrum"],
  cl=["The nucleus usually escapes **backwards and to the side**, where the posterior longitudinal ligament does not cover the anulus well."],lk=[["Enlarged model of the disc","model","disc"]]),
 t("Zygapophysial (facet) joints",[s('B',3,C+'#7db7ea',T+'#f3c553',L+'#58bb77'),s('B',1,'sacrum')],
  ["**Plane synovial** joints between the articular processes. The direction of the facets decides the movement.","Each joint is supplied by **medial branches of the dorsal rami** of two neighbouring spinal nerves."],
  d=["lat","post"],dx=["pl"],fit=[C,L],
  tb=[[["Region","Direction of the facets","Movement"],["Cervical (C2–C7)","Oblique, about 45°","**Flexion, extension**, rotation with lateral flexion"],["Thoracic","Nearly in the coronal plane","**Rotation**; bending is limited by the ribs"],["Lumbar","Nearly in the sagittal plane","**Flexion, extension**; very little rotation"]]],
  cl=["Arthritis of the facet joints gives local back pain. It can be blocked by an injection beside the **medial branch**."]),
 t("Longitudinal ligaments",[s('J',3,'anterior longitudinal ligament#ee9a3d','posterior longitudinal ligament#4aa3e2'),s('B',1,*COL,'disc of|intervertebral disc','occipital bone')],
  ["**Anterior:** broad and strong, from the occipital bone (as the anterior atlanto-occipital membrane) to the sacrum. It limits **extension**.","**Posterior:** inside the canal, narrow over the bodies and wider over the discs. It continues above C2 as the **tectorial membrane** and limits flexion."],
  d=["ant","left"],dx=["post"],fit=["anterior longitudinal ligament"],
  cl=["In a **whiplash** (hyperextension) injury the anterior longitudinal ligament of the neck may tear."]),
 t("Ligaments between the arches",[s('J',3,'ligamenta flava#f3c553','interspinous ligaments#58bb77','supraspinous ligament#ee9a3d','nuchal ligament#dd5349','intertransverse ligaments#4aa3e2'),s('B',1,*COL,'occipital bone')],
  ["**Ligamenta flava** join the laminae. They are yellow because of **elastic** fibres and help to bring the column back from flexion.","The **supraspinous** ligament joins the tips of the spines; from C7 to the external occipital protuberance it is replaced by the **nuchal ligament**."],
  d=["post","left"],dx=["pl"],fit=["nuchal ligament","ligamenta flava"],
  cl=["Midline **lumbar puncture** passes the supraspinous and interspinous ligaments and the ligamentum flavum before the epidural space.","A thick ligamentum flavum adds to **lumbar canal stenosis** in older people."]),
 t("Atlanto-occipital and atlanto-axial joints",[s('B',3,'occipital bone#c98f6b','atlas#7db7ea','axis#f3c553'),s('B',1,'=third cervical vertebra')],
  ["The **dens** is held against the anterior arch by the **transverse ligament of the atlas**, the main part of the **cruciform ligament**.","The **alar ligaments** pass from the dens to the occipital condyles and check **rotation**."],
  d=["post","lat"],dx=["ant"],fit=["atlas","axis"],lm=["Dens axis","Lateral mass","Facet for dens","Transverse ligament tubercle","Superior articular surface"],
  tb=[[["Joint","Type","Movement"],["Atlanto-occipital (2)","Ellipsoid (condylar) synovial","**Nodding**; a little lateral flexion"],["Lateral atlanto-axial (2)","Plane synovial","Gliding during rotation"],["Median atlanto-axial (1)","**Pivot** synovial","**Rotation** of the head"]]],
  cl=["If the **transverse ligament** tears or is weak (rheumatoid arthritis, Down syndrome), the dens can move back onto the spinal cord."]),
 t("Lumbosacral and sacro-iliac region",[s('J',3,'iliolumbar ligament#ee9a3d','sacrotuberous ligament#58bb77','sacrospinous ligament#4aa3e2'),s('B',2,'=(fourth|fifth) lumbar vertebra','sacrum','coccyx','hip bone')],
  ["The body weight tends to push L5 forwards and down on the sloping sacrum. The facet joints, the disc and the **iliolumbar ligament** hold it.","The weight also tends to tip the upper sacrum forwards. The **sacrotuberous and sacrospinous** ligaments hold down its lower end."],
  d=["post","ant"],dx=["pl"],fit=["iliolumbar ligament","sacrum"],
  cl=["**Sacralization** (L5 joined to the sacrum) and **lumbarization** (S1 free) change the number of lumbar vertebrae. Count from above before surgery."]),
 t("Movements of the column",[s('M',3,'iliocostalis|longissimus|spinalis#ee9a3d','rectus abdominis#4aa3e2','external oblique|abdominal external oblique|internal oblique|abdominal internal oblique#58bb77','psoas major#a877d8','quadratus lumborum#f3c553'),s('B',2,*COL,'rib','hip bone')],
  ["The **cervical and lumbar** regions move most; the thoracic region is held by the ribs."],nomus=1,d=["left","post"],dx=["ant"],
  tb=[[["Movement","Main muscles"],["Flexion","**Rectus abdominis**, obliques, psoas major; gravity, controlled by erector spinae"],["Extension","**Erector spinae**, multifidus, semispinalis"],["Lateral flexion","Obliques, quadratus lumborum, iliocostalis and longissimus of the **same side**"],["Rotation of the trunk","**Internal oblique** of the same side with **external oblique** of the opposite side; multifidus and rotatores"]]]),
]})
# ------------------------------------------------------------------ 3
lec.append({"t":"Muscles of the back","topics":[
 t("Layers of the back muscles",[s('M',3,'trapezius|latissimus dorsi#dd5349','levator scapulae|rhomboid#ee9a3d','serratus posterior#f3c553','splenius#58bb77','iliocostalis|longissimus|spinalis#4aa3e2','semispinalis|multifidus#a877d8'),s('B',2,*COL,'rib','scapula','occipital bone','hip bone','humerus','clavicle')],
  ["**Extrinsic** muscles came from the limbs or the chest wall and are supplied by **ventral rami** (trapezius: accessory nerve).","**Intrinsic (true)** muscles lie deep to the thoracolumbar fascia and are supplied by **dorsal rami**."],nomus=1,d=["post","pl"],dx=["left"],
  tb=[[["Layer","Muscles","Nerve"],["Superficial extrinsic","Trapezius, latissimus dorsi, levator scapulae, rhomboids","CN XI; ventral rami"],["Intermediate extrinsic","Serratus posterior superior and inferior","Ventral rami (intercostal nerves)"],["Superficial intrinsic","**Splenius** capitis and cervicis","Dorsal rami"],["Intermediate intrinsic","**Erector spinae**","Dorsal rami"],["Deep intrinsic","**Transverso\u00adspinales:** semispinalis, multifidus, rotatores; small segmental muscles","Dorsal rami"]]],
  lk=[["Trapezius and latissimus dorsi","lec","ul.2.1"]]),
 t("Thoracolumbar fascia",[s('F',3,'posterior layer of thoracolumbar#f3c553','middle layer of thoracolumbar#ee9a3d','anterior layer of thoracolumbar#dd5349'),s('M',2,'quadratus lumborum','iliocostalis lumborum'),s('B',2,'lumbar vertebra','sacrum','hip bone','rib')],
  ["**Three layers** in the loin wrap the muscles beside the column.","They join at the lateral border of erector spinae, where **transversus abdominis** and internal oblique arise."],d=["post","pl"],dx=["ant"],nomus=1,
  tb=[[["Layer","Attached to","Lies"],["Posterior","Lumbar and sacral spines","Behind **erector spinae**"],["Middle","Tips of the lumbar transverse processes","Between erector spinae and **quadratus lumborum**"],["Anterior","Front of the lumbar transverse processes","In front of quadratus lumborum"]]]),
 t("Serratus posterior and levatores costarum",[s('M',3,'serratus posterior superior','serratus posterior inferior','levatores costarum'),s('B',2,'vertebra','rib'),s('B',1,'scapula','sacrum','hip bone')],
  ["Serratus posterior muscles are thin sheets under the muscles of the upper limb. Superior goes down to **ribs 2–5**, inferior goes up to **ribs 9–12**.","**Levatores costarum** pass from a transverse process to the rib below."],d=["post","pl"],open=1),
 t("Splenius capitis and cervicis",[s('M',3,'splenius capitis','splenius cervicis'),s('B',2,'vertebra','atlas','axis','occipital bone','temporal bone'),s('B',1,'rib','scapula')],
  ["They wrap over the deeper neck muscles like a **bandage**.","**One side:** turns the face to the **same** side. **Both sides:** extend the head and neck."],d=["post","pl"],dx=["lat"],open=1),
 t("Erector spinae",[s('M',3,'iliocostalis#ee9a3d','longissimus#dd5349','spinalis#4aa3e2'),s('B',2,*COL,'rib','hip bone','occipital bone','temporal bone')],
  ["Three columns, from lateral to medial: **I**liocostalis, **L**ongissimus, **S**pinalis (“I Love Spine”).","**Common origin:** broad tendon from the sacrum, iliac crest and the lumbar and lower thoracic spines."],d=["post","pl"],nomus=1,
  tb=[[["Column","Parts","Ends on"],["Iliocostalis","Lumborum, thoracis, cervicis","Angles of the ribs; cervical transverse processes"],["Longissimus","Thoracis, cervicis, capitis","Ribs and transverse processes; **mastoid process**"],["Spinalis","Thoracis, cervicis (capitis blends with semispinalis)","Spines above"]]],
  cl=["It lets the trunk bend forwards slowly and lifts it again. In full flexion it relaxes and the **ligaments** carry the load, so lift with bent knees and a straight back."]),
 t("Semispinalis",[s('M',3,'semispinalis capitis#dd5349','semispinalis cervicis#f3c553','semispinalis thoracis#4aa3e2'),s('B',2,'vertebra','atlas','axis','occipital bone'),s('B',1,'rib')],
  ["Runs up and medially from transverse processes to spines and crosses about **4–6 vertebrae**. It is absent in the loin.","**Semispinalis capitis** is the thickest muscle at the back of the neck and forms the roof of the suboccipital triangle. The **greater occipital nerve** pierces it."],d=["post","pl"],open=1),
 t("Multifidus and rotatores",[s('M',3,'multifidus#a877d8','cervical rotator|thoracic rotator|lumbar rotator#f3c553'),s('B',2,'vertebra','axis','sacrum'),s('B',1,'rib','hip bone')],
  ["**Multifidus** crosses 2–4 vertebrae and is thickest in the **lumbar** region. It keeps the vertebrae steady on each other.","**Rotatores** cross 1–2 vertebrae and are best seen in the thoracic region.","One side turns the trunk to the **opposite** side."],d=["post","pl"],open=1,
  cl=["In long-lasting low back pain multifidus becomes thin and is replaced by fat: visible on MRI."]),
 t("Interspinales and intertransversarii",[s('M',3,'interspinalis|interspinales#58bb77','(?:anterior|posterior) cervical intertransversarii|(?:medial|lateral) lumbar intertransversari#ee9a3d'),s('B',2,'vertebra','atlas','axis'),s('B',1,'rib','sacrum')],
  ["Short muscles between neighbouring **spines** and **transverse processes**. They have many muscle spindles and probably act as sense organs of position.","Interspinales and the **medial** lumbar intertransversarii: **dorsal** rami. The **lateral** lumbar and the anterior cervical ones: **ventral** rami."],d=["post","pl"],nomus=1),
]})
# ------------------------------------------------------------------ 4
SUB=['rectus capitis posterior major#ee9a3d','rectus capitis posterior minor#f3c553','obliquus capitis superior#58bb77','obliquus capitis inferior#4aa3e2']
lec.append({"t":"Suboccipital region","topics":[
 t("Suboccipital muscles",[s('M',3,*SUB),s('B',2,'occipital bone','atlas','axis'),s('B',1,'temporal bone','=third cervical vertebra')],
  ["Four small muscles on each side between the occipital bone, atlas and axis, all supplied by the **suboccipital nerve (dorsal ramus of C1)**.","They steady and finely adjust the position of the head."],d=["post","pl"],open=1,fit=["obliquus capitis","rectus capitis posterior"]),
 t("Suboccipital triangle",[s('M',3,*[SUB[i] for i in(0,2,3)]),s('A',3,'vertebral artery#e0332c'),s('M',2,'rectus capitis posterior minor'),s('B',2,'occipital bone','atlas','axis'),s('B',1,'=third cervical vertebra')],
  [],d=["post","pl"],nomus=1,fit=["obliquus capitis","rectus capitis posterior"],
  tb=[[["Part","Formed by"],["Above and medially","**Rectus capitis posterior major**"],["Above and laterally","**Obliquus capitis superior**"],["Below and laterally","**Obliquus capitis inferior**"],["Roof","Semispinalis capitis (and longissimus capitis)"],["Floor","Posterior atlanto-occipital membrane and posterior arch of the atlas"],["Contents","**Vertebral artery**, **suboccipital nerve**, veins"]]],
  cl=["**Rectus capitis posterior minor** is not a side of the triangle: a common mistake in the practical examination."]),
 t("Vertebral artery",[s('A',3,'vertebral artery#e0332c'),s('B',2,'atlas','axis','cervical vertebra','occipital bone'),s('B',1,'first thoracic vertebra')],
  ["Branch of the **first part of the subclavian artery**."],d=["lat","post"],dx=["ant"],fit=[C],
  tb=[[["Part","Course"],["1","From the subclavian artery up to the foramen of **C6**"],["2","Through the foramina transversaria of **C6–C1**"],["3","Behind the lateral mass of the atlas, in the **groove on its posterior arch**"],["4","Through the dura and **foramen magnum**; joins its fellow as the **basilar artery**"]]],
  cl=["Sudden turning of the neck can tear its wall (**dissection**) at C1–C2 and cause a stroke of the brain stem or cerebellum."]),
 t("Nerves at the back of the neck",[s('M',2,*SUB,'semispinalis capitis'),s('N',3,'lesser occipital#ffe14d','accessory nerve'),s('A',3,'=occipital artery#e0332c'),s('B',2,'occipital bone','atlas','axis','cervical vertebra','temporal bone')],
  ["The first three **dorsal rami** are special. The greater and third occipital nerves are not in the 3D body; the table gives their course."],d=["post","pl"],nomus=1,fit=["occipital bone","axis"],
  tb=[[["Nerve","Root","Course and area"],["**Suboccipital**","Dorsal ramus **C1**","Between the vertebral artery and the atlas; motor to the suboccipital muscles, usually no skin"],["**Greater occipital**","Dorsal ramus **C2**","Winds below obliquus capitis inferior, pierces semispinalis capitis and trapezius; **scalp up to the vertex**"],["Third occipital","Dorsal ramus **C3**","Skin of the upper neck; joint C2–C3"],["**Lesser occipital**","**Ventral** rami C2 (C3)","Posterior border of sternocleidomastoid; skin behind the ear"]]],
  cl=["**Occipital neuralgia:** pain from the neck to the vertex. The greater occipital nerve is blocked near the superior nuchal line, medial to the occipital artery."]),
]})
# ------------------------------------------------------------------ 5
lec.append({"t":"Vertebral canal, spinal nerves and discs","topics":[
 t("Vertebral canal and its contents",[s('C',3,'@^C\\d+ segment#7db7ea','@^T\\d+ segment#f3c553','@^L\\d+ segment#58bb77','@^S\\d+ segment|Coccygeal segment#ee8d7c','@Filum terminale|cauda equina#ffe14d'),s('B',1,*COL,'occipital bone')],
  ["**Walls:** bodies, discs and posterior longitudinal ligament in front; pedicles at the sides; laminae and ligamenta flava behind.","**Contents from outside inwards:** epidural fat and veins, dura, arachnoid, subarachnoid space with CSF, pia and cord or cauda equina.","It is wide in the neck and loin, and **narrowest in the thoracic region**."],
  d=["left","post"],dx=["ant"],b="male",fit=["@segment of spinal cord","sacrum"],lk=[["Meninges and spaces of the cord","lec","neu.2.5"],["Cord and meninges","dia","men"]]),
 t("Spinal nerve and its rami",[s('C',3,'@^Dorsal root of (left|right) (L1|T12|T11)#4aa3e2','@^Dorsal root ganglion of (left|right) (L1|T12|T11)#f3c553','@^Ventral root of (left|right) (L1|T12|T11)#dd5349','@^(Left|Right) (L1|T12|T11) spinal nerve#58bb77'),s('B',1,'=(eleventh|twelfth) thoracic vertebra','=(first|second) lumbar vertebra')],
  ["Dorsal and ventral **roots** join in the intervertebral foramen: the short **spinal nerve** at once divides."],d=["post","ant"],dx=["left"],b="male",fit=["@(L1|T12|T11) spinal nerve"],
  tb=[[["Ramus","Supplies"],["**Dorsal**","**True back muscles**, facet joints and a strip of skin beside the midline"],["**Ventral**","Limbs and front and sides of the trunk; forms the **plexuses** and intercostal nerves"],["Meningeal branch","Dura, posterior longitudinal ligament, outer anulus"],["Rami communicantes","Connect the ventral ramus with the sympathetic trunk"]]],
  cl=["The dorsal rami of **C1, C6–C8, L4 and L5** usually give no branch to the skin."]),
 t("Intervertebral foramen",[s('B',3,'=(third|fourth) lumbar vertebra#58bb77','intervertebral disc of (third|fourth) lumbar#7fb8dd'),s('B',2,'=(second|fifth) lumbar vertebra'),s('C',3,'@^(Left|Right) (L2|L3|L4|L5) spinal nerve#ffe14d')],
  ["**Above and below:** pedicles. **In front:** bodies and disc. **Behind:** facet joint and ligamentum flavum.","It contains the spinal nerve with its dorsal root ganglion, a spinal artery and veins."],d=["lat","pl"],dx=["post"],b="male",fit=["=(third|fourth) lumbar vertebra"],lm=["Superior vertebral notch","Inferior vertebral notch","Intervertebral foramen","Zygapophysial"],
  cl=["The foramen can be narrowed, and the nerve pressed, from the front by a **disc** or from behind by a swollen **facet joint**."]),
 t("Disc prolapse: which root?",[s('B',3,'intervertebral disc of (fourth|fifth) lumbar|intervertebral disc of (fifth|sixth) cervical#dd5349'),s('B',2,'lumbar vertebra','sacrum','cervical vertebra'),s('C',3,'@^(Left|Right) (L5|S1|C6|C7) spinal nerve#ffe14d'),s('B',1,'thoracic vertebra','atlas','axis')],
  ["**Neck:** nerves leave **above** their vertebra, so the disc C5–C6 presses on **C6**.","**Loin:** the nerve of the same number leaves above the disc. A usual (posterolateral) prolapse of L4–L5 presses on the **next root, L5**."],d=["left","post"],b="male",fit=["=fifth cervical vertebra","sacrum"],
  tb=[[["Disc","Root","Weak movement","Skin","Reflex"],["C5–C6","**C6**","Elbow flexion, wrist extension","Thumb side of the forearm and thumb","Biceps, brachioradialis"],["C6–C7","**C7**","Elbow extension","Middle finger","Triceps"],["L3–L4","**L4**","Knee extension","Medial side of the leg","Knee jerk"],["L4–L5","**L5**","Big toe extension, dorsiflexion","Lateral leg, dorsum of the foot","None reliable"],["L5–S1","**S1**","Plantar flexion","Lateral side of the foot, sole","Ankle jerk"]]],
  cl=["A **far lateral** prolapse presses on the root of the same number (L4 at L4–L5)."],lk=[["Enlarged model of the disc","model","disc"]]),
 t("Lumbar puncture and epidural injection",[s('C',3,'@(conus medullaris)#ee8d7c','@cauda equina#ffe14d','@Filum terminale#f3c553'),s('B',2,'lumbar vertebra','sacrum'),s('J',3,'ligamenta flava#58bb77','supraspinous ligament#ee9a3d'),s('B',1,'hip bone')],
  ["In the adult the cord ends at about **L1–L2** and the subarachnoid space at **S2**: the needle goes in at **L3–L4 or L4–L5**.","**Layers:** skin, superficial fascia, supraspinous ligament, interspinous ligament, **ligamentum flavum**, epidural space, dura, arachnoid."],
  d=["left","post"],b="male",fit=["=(third|fourth) lumbar vertebra"],
  tb=[[["Injection","Needle stops in"],["**Epidural**","Fat and veins outside the dura"],["**Spinal**","CSF of the subarachnoid space"],["**Caudal**","Epidural space of the sacral canal, through the **sacral hiatus**"]]],
  cl=["In an infant the cord ends lower (about **L3**), so L4–L5 is used.","Raised pressure in the skull with a mass is a danger sign: the brain may **herniate** when CSF is taken."],lk=[["Lumbar puncture","dia","lp"]]),
]})
# ------------------------------------------------------------------ 6
lec.append({"t":"Vessels and clinical anatomy of the back","topics":[
 t("Arteries of the back",[s('A',3,'vertebral artery#e0332c','deep cervical artery#ee9a3d','posterior intercostal arter|(?:first|second) posterior intercostal#f3785a','subcostal artery|lumbar artery#f3c553','iliolumbar artery|lumbar branch of iliolumbar|median sacral artery#a877d8'),s('B',2,*COL),s('B',1,'rib','hip bone')],
  ["Each region gives **dorsal branches** to the muscles and skin, and **spinal branches** that enter the intervertebral foramina."],d=["post","ant"],dx=["left"],
  tb=[[["Region","Arteries"],["Neck","Vertebral, deep cervical, occipital, ascending cervical"],["Chest","**Posterior intercostal**, subcostal"],["Loin","**Lumbar**, iliolumbar"],["Pelvis","**Lateral sacral**, median sacral"]]],
  cl=["The **great anterior radiculomedullary artery (Adamkiewicz)** usually arises on the **left**, most often between T9 and L2. If it is lost in aortic surgery, the legs can be paralysed."],lk=[["Blood supply of the cord","lec","neu.2.6"]]),
 t("Veins of the column",[s('V',3,'azygos vein#4aa3e2','hemiazygos vein|accessory hemiazygos vein#7db7ea','ascending lumbar vein#58bb77','lumbar vein#5fcfc6','vertebral vein#a877d8','iliolumbar vein#8ed49b'),s('B',2,*COL),s('B',1,'rib','hip bone')],
  ["**Internal vertebral plexus:** in the epidural fat, along the whole canal. **External plexus:** in front of the bodies and behind the arches. They are too fine for the 3D body.","**Basivertebral veins** leave the back of the bodies.","The plexuses have **few or no valves**, so blood can flow both ways between the pelvis, the vertebrae and the skull."],d=["ant","post"],dx=["left"],
  cl=["Cancer of the **prostate or breast** can reach the vertebrae and skull through this plexus (**Batson**)."]),
 t("Abnormal curvatures",[s('B',3,*CTL),s('B',2,'disc of|intervertebral disc#9fc0dd'),s('B',1,'rib','hip bone','sternum|manubrium')],
  ["Look at the column from **behind** and from the **side**, then with the patient bending forwards."],d=["left","post"],dx=["ant"],fit=["atlas","coccyx"],
  tb=[[["Curve","Change","Common causes"],["**Kyphosis**","Too much thoracic curve","Osteoporotic wedge fractures, poor posture, tuberculosis"],["**Lordosis**","Too much lumbar curve","Pregnancy, weak abdominal muscles, tight hip flexors"],["**Scoliosis**","Sideways curve **with rotation**; ribs stand out on the convex side when bending","Unknown (idiopathic) in most adolescents; hemivertebra; unequal legs"]]]),
 t("Defects of the vertebral arch",[s('B',3,'=fifth lumbar vertebra#ee9a3d','sacrum#ee8d7c'),s('B',2,'=(second|third|fourth) lumbar vertebra','disc of (third|fourth|fifth) lumbar'),s('B',1,'hip bone','coccyx')],
  ["The two halves of the arch normally join behind the cord. If they do not, the result is **spina bifida**."],d=["post","pl"],dx=["lat"],fit=["=fifth lumbar vertebra","sacrum"],lm=["Pars interarticularis","Sacral hiatus","Median sacral crest"],
  tb=[[["Defect","What is found"],["**Spina bifida occulta**","Only the arch (L5 or S1) is open; often a tuft of hair; usually no symptoms"],["**Meningocele**","Sac of meninges and CSF"],["**Meningomyelocele**","Sac with cord or roots; weakness, bladder trouble, often hydrocephalus"],["**Spondylolysis**","Break of the pars interarticularis: “collar of the Scottie dog” on the oblique radiograph"],["**Spondylolisthesis**","Body slides forwards, usually L5 on S1"]]],
  cl=["**Folic acid** before and in early pregnancy lowers the risk of neural tube defects."]),
 t("Lumbar triangles and surface anatomy",[s('M',3,'latissimus dorsi#dd5349','external oblique|abdominal external oblique#4aa3e2','trapezius#ee9a3d'),s('M',2,'internal oblique|abdominal internal oblique'),s('B',2,*COL,'rib','hip bone','scapula'),s('F',3,'triangle of auscultation')],
  ["**Inferior lumbar triangle (Petit):** iliac crest below, latissimus dorsi medially, external oblique laterally; floor: internal oblique.","**Superior lumbar triangle (Grynfeltt):** 12th rib above, erector spinae (or quadratus lumborum) medially, internal oblique laterally; covered by latissimus dorsi."],d=["post","pl"],nomus=1,
  cl=["A rare **lumbar hernia** comes through one of these triangles."],lk=[["Triangle of auscultation","lec","ul.2.3"]]),
]})
json.dump({"t":"Back and vertebral column","lectures":lec},open('data-les/bk.json','w'),ensure_ascii=False,separators=(',',':'))
ix=json.load(open('data-les/index.json'))
if not any(x['id']=='bk' for x in ix): ix.insert(2,{"id":"bk","t":"Back and vertebral column"}); json.dump(ix,open('data-les/index.json','w'),ensure_ascii=False)
O=json.load(open('data-les/objectives.json'))
O['bk']=[
 {"en":["Name the regions of the vertebral column and find the main levels on the skin","Tell a cervical, thoracic and lumbar vertebra apart","Describe the atlas, axis, sacrum and coccyx"],"ar":["ذكر مناطق العمود الفقري وتحديد أهم المستويات على الجلد","التمييز بين الفقرة العنقية والصدرية والقطنية","وصف الـ atlas والـ axis والـ sacrum والـ coccyx"]},
 {"en":["Describe the disc and the facet joints and how they decide movement","Name each ligament of the column and the movement it limits","Compare the joints for nodding and for turning the head"],"ar":["وصف الـ disc والـ facet joints وتأثيرهما على الحركة","ذكر كل ligament في العمود الفقري والحركة التي يحدها","مقارنة مفصل الإيماء بالرأس ومفصل دورانها"]},
 {"en":["Arrange the back muscles in layers and give the nerve of each layer","Name the three columns of erector spinae","Compare semispinalis, multifidus and rotatores"],"ar":["ترتيب عضلات الظهر في طبقات وذكر عصب كل طبقة","ذكر الأعمدة الثلاثة للـ erector spinae","مقارنة الـ semispinalis والـ multifidus والـ rotatores"]},
 {"en":["Name the sides, roof, floor and contents of the suboccipital triangle","Follow the four parts of the vertebral artery","Compare the suboccipital, greater and lesser occipital nerves"],"ar":["ذكر حدود الـ suboccipital triangle وسقفه وأرضيته ومحتوياته","تتبع الأجزاء الأربعة للـ vertebral artery","مقارنة الـ suboccipital والـ greater والـ lesser occipital nerves"]},
 {"en":["Describe the vertebral canal and its contents in order","Compare the dorsal and ventral rami","Work out which root a prolapsed disc presses on"],"ar":["وصف الـ vertebral canal ومحتوياته بالترتيب","مقارنة الـ dorsal والـ ventral rami","تحديد الـ root الذي يضغط عليه الـ disc prolapse"]},
 {"en":["Name the arteries of the back by region","Explain how cancer spreads through the vertebral veins","Recognize abnormal curvatures and defects of the vertebral arch"],"ar":["ذكر شرايين الظهر حسب المنطقة","شرح انتشار السرطان عبر الـ vertebral veins","التعرف على الانحناءات غير الطبيعية وعيوب الـ vertebral arch"]}]
json.dump(O,open('data-les/objectives.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(lec),sum(len(l['topics']) for l in lec))
