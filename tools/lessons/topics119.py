# Adds the topics found missing when the lectures were compared with the indexes of the reference textbooks (ui118). Run from the atlas folder.
import json,os,copy
J={k:json.load(open(f'data-les/{k}.json')) for k in('ul','ll','cvs','thx','hn','gen','abd')}
SK={"y":"S","k":1,"x":["=skin|skin of body"],"side":"b"}
def T(k,l,i): return J[k]['lectures'][l-1]['topics'][i-1]
def scene(k,l,i,**o):
    t={x:copy.deepcopy(v) for x,v in T(k,l,i).items() if x in('s','d','dx','fit','c','flat','b','side','z','open')}; t.update(o); return t
def add(k,l,title,base,**o):
    L=J[k]['lectures'][l-1]['topics']; L[:]=[t for t in L if t['t']!=title]; L.append({'t':title,**base,**o})
FT="talus|calcaneus|navicular bone of foot|cuboid bone|cuneiform bone"
B=lambda k,*x:{"y":"B","k":k,"x":list(x)}
M=lambda k,*x:{"y":"M","k":k,"x":list(x)}

add('hn',1,'Fractures of the face: Le Fort lines and buttresses',scene('hn',1,3,s=[
  {"y":"B","k":3,"x":["maxilla#ee9a3d","zygomatic bone#f3c553","nasal bone#dd5349","frontal bone#7db7ea","mandible#8ed49b","lacrimal bone#ff9ad5","ethmoid#5fcfc6","sphenoid#a877d8"],"side":"b"},{"y":"B","k":2,"x":["parietal bone","temporal bone","tooth"],"side":"b"},SK],d=['ant','al','left'],dx=['inf']),
  n=["Three lines of weakness of the middle of the face, described by **Le Fort**. Real fractures are often mixed or different on the two sides.",
     "**Buttresses:** thick columns of bone between the thin walls of the sinuses. They carry the force of chewing to the skull: the **frontonasal** buttress (canine tooth to the frontal bone) and the **zygomatic** buttress (molar teeth to the lateral margin of the orbit and the zygomatic arch). Surgeons fix the plates here."],
  tb=[[["Type","Line of the fracture","What moves"],["**Le Fort I**","Horizontal, above the alveolar process and the hard palate; through the septum and the pterygoid plates","The upper teeth with the palate"],["**Le Fort II**","From the wall of the maxillary sinus through the infra-orbital margin to the bridge of the nose: a pyramid","The middle of the face with the nose"],["**Le Fort III**","Through the orbits, the frontozygomatic sutures and the bridge of the nose","The whole face, separated from the skull"]]],
  cl=["In types II and III the **ethmoid** can break: clear CSF may run from the nose, and no tube is passed through the nose.","**Blow-out fracture:** a blow on the eye breaks the thin floor of the orbit; the inferior rectus may be caught (double vision on looking up) and the cheek is numb (infra-orbital nerve).","The **mandible** breaks most often at the condyle, the angle and the body near the canine tooth. Test: do the teeth still meet?"])

add('cvs',2,'Cardiac cycle and heart sounds',scene('cvs',1,8,d=['ant','left'],dx=['sup','right']),
  n=["One beat lasts about **0.8 s** at 75 beats per minute: diastole about 0.5 s, systole about 0.3 s.",
     "The valves are opened and closed only by **differences of pressure**.",
     "**First sound (S1, \"lub\"):** mitral and tricuspid valves close, start of systole. **Second sound (S2, \"dub\"):** aortic and pulmonary valves close, start of diastole. In deep inspiration S2 is split: the pulmonary valve closes later."],
  tb=[[["Phase","AV valves","Semilunar valves","What happens"],["**Filling**","Open","Closed","Blood flows from the atria to the ventricles; at the end the atria contract"],["**Isovolumetric contraction**","Closed (S1)","Closed","Pressure rises, volume stays the same"],["**Ejection**","Closed","Open","Blood leaves to the aorta and the pulmonary trunk"],["**Isovolumetric relaxation**","Closed","Closed (S2)","Pressure falls, volume stays the same"]],
      [["ECG","Electrical event"],["**P wave**","Atria depolarize, just before they contract"],["**QRS**","Ventricles depolarize, just before they contract"],["**T wave**","Ventricles repolarize"]]],
  cl=["A **systolic** murmur lies between S1 and S2: narrow aortic or pulmonary valve, leaking mitral or tricuspid valve, ventricular septal defect. A **diastolic** murmur follows S2: leaking aortic or pulmonary valve, narrow mitral or tricuspid valve.","The coronary arteries of the left ventricle fill mainly in **diastole**: a very fast heart is fed badly."])

add('ul',1,'Breast: imaging, cancer and surgery',scene('ul',1,9),
  n=["**Quadrants:** about half of all cancers lie in the **upper lateral quadrant**, which holds the most glandular tissue and the axillary tail.",
     "**Mammography** shows a cancer as a dense, irregular shadow, often with fine calcifications. In young, dense breasts **ultrasound** shows more.",
     "**Spread:** by lymph to the axillary nodes first; by blood through the intercostal and azygos veins to the **vertebral venous plexus**: vertebrae, then skull, brain; also lungs and liver."],
  tb=[[["Nerve at risk in the axilla","Result"],["**Long thoracic** (serratus anterior)","Winged scapula, arm cannot be raised above the shoulder"],["**Thoracodorsal** (latissimus dorsi)","Weaker medial rotation and adduction of the arm"],["**Intercostobrachial**","Numb skin on the medial side of the arm"]]],
  cl=["**Sentinel node:** the first node that receives the lymph of the tumour, found with a dye or a tracer. If it is free, the other nodes can usually stay.","**Lymphoedema:** the arm swells after removal or irradiation of the axillary nodes.","**Gynaecomastia:** growth of the male breast (puberty, age, some drugs, liver disease, Klinefelter syndrome). About **1\u00a0%** of breast cancers occur in men.","Extra nipples or breasts lie on the **milk line** from the axilla to the groin."],
  lk=[["Breast histology","histo","x"]])

add('ul',7,'Fractures of the wrist and hand',scene('ul',7,1,s=[B(3,"scaphoid#dd5349","lunate#ee9a3d","triquetral#8ed49b","pisiform#5fcfc6","trapezium#7db7ea","trapezoid#a877d8","capitate#f3c553","hamate#ff9ad5","radius#c98f6b","first metacarpal#8fbfe0","fifth metacarpal#c6e36b"),B(2,"ulna","metacarpal bone","phalanx.*(finger|thumb)"),SK]),
  n=["The usual cause is a **fall on the outstretched hand**. The bone that breaks depends on age: distal radius (child, old person), scaphoid (young adult)."],
  tb=[[["Fracture","Where","Point to remember"],["**Colles**","Distal radius, piece moved **backwards**","\"Dinner fork\" shape"],["**Smith**","Distal radius, piece moved **forwards**","Fall on the bent wrist"],["**Scaphoid**","Usually its waist","Pain in the **anatomical snuffbox**; the first X-ray can be normal"],["**Bennett**","Base of the 1st metacarpal, into the joint","Pulled out of place by abductor pollicis longus"],["**Boxer's**","Neck of the 5th metacarpal","Blow with the closed fist"],["**Hook of hamate**","Medial side of the palm","The ulnar nerve lies beside it"]]],
  cl=["Blood enters the **scaphoid** mostly at its distal part: after a fracture of the waist the **proximal** piece may die (avascular necrosis).","**Dislocated lunate:** moves forwards into the carpal tunnel and presses the **median nerve**.","**Skier's (gamekeeper's) thumb:** tear of the ulnar collateral ligament of the metacarpophalangeal joint.","**Mallet finger:** the extensor tendon is torn from the distal phalanx; the finger tip hangs."])

add('ul',9,'Painful shoulder and elbow',scene('ul',9,3),
  n=["Ask which movement hurts and whether the patient or the examiner moves the arm: a **joint** problem limits both, a **tendon** problem hurts mainly in active movement."],
  tb=[[["Condition","Structure","Sign"],["**Impingement, tear of the cuff**","Supraspinatus tendon under the acromion","Painful arc, about 60–120° of abduction"],["**Frozen shoulder**","Capsule thick and tight (adhesive capsulitis)","All movements small, **lateral rotation** first; age 40–60"],["**Tennis elbow**","Common **extensor** origin, lateral epicondyle","Pain on extending the wrist against resistance"],["**Golfer's elbow**","Common **flexor** origin, medial epicondyle","Pain on bending the wrist against resistance"],["**Student's elbow**","Subcutaneous olecranon bursa","Soft swelling at the tip of the elbow"],["**Cubital tunnel**","Ulnar nerve behind the medial epicondyle","Tingling of the little finger"]]],
  cl=["Pain at the shoulder tip with a **normal** shoulder may come from the diaphragm (blood, pus or gas under it): phrenic nerve, C3–C5."])

add('ll',1,'Fractures and injuries of the thigh and leg',scene('ll',1,1,s=[B(3,"femur#7db7ea","tibia#ee9a3d","fibula#58bb77","patella#f3c553"),B(2,"hip bone",FT,"metatarsal bone","phalanx.*toe"),SK],d=['ant','lat'],dx=['post','med']),
  n=["**Fracture of the neck of the femur:** old person after a small fall; the limb is **short and laterally rotated**. The retinacular arteries (medial circumflex femoral) are torn: the head may **die**.",
     "**Shaft of the tibia:** weakest where the middle and lower thirds meet. It lies under the skin (open fractures) and has a poor blood supply there: slow healing."],
  tb=[[["Injury","What happens"],["**Slipped epiphysis of the head**","Age about 10–16: pain in the hip **or the knee**, limp"],["**Osgood–Schlatter**","Pull of the patellar ligament on the growing **tibial tuberosity**: painful lump"],["**Groin strain**","Adductors, iliopsoas: tear near their origin"],["**Hamstring strain**","Tear near the ischial tuberosity in sprinting and kicking"],["**\"Charley horse\"**","Bruise of quadriceps with a haematoma"],["**Pott fracture**","Forced eversion: the deltoid ligament pulls off the medial malleolus, the talus breaks the fibula"],["**Stress fracture**","Repeated load: 2nd–4th metatarsals, tibia"]]],
  cl=["A child with **knee pain** needs an examination of the **hip**: the obturator and femoral nerves supply both joints.","A fractured shaft of the femur can hide a loss of more than a litre of blood in the thigh."])

add('ll',8,'Deformities of the foot and toes',scene('ll',8,8,d=['dors','med'],dx=['lat','sole','ant'],s=[B(3,"talus#7db7ea","calcaneus#f3c553","navicular bone of foot#8ed49b","cuboid#ee8d7c","cuneiform#b99fe6","first metatarsal#ee9a3d","phalanx.*toe#c6e36b"),B(2,"metatarsal bone","tibia","fibula"),SK]),
  n=["A deformity that can be corrected by hand is **flexible**; one that cannot is **rigid** and needs treatment earlier."],
  tb=[[["Name","Position"],["**Clubfoot** (talipes equinovarus)","Present at birth: foot points down, heel and sole turn in, forefoot adducted"],["**Flat foot** (pes planus)","Medial arch down when standing. If it returns on tiptoe it is flexible; normal in small children"],["**High arch** (pes cavus)","Often from a nerve disease"],["**Hallux valgus**","Big toe turns laterally; the bunion lies over the head of the 1st metatarsal"],["**Hammer toe**","Proximal interphalangeal joint bent; usually the 2nd toe"],["**Claw toes**","Metatarsophalangeal joints extended, both interphalangeal joints bent: weak lumbricals and interossei"]]],
  cl=["**Plantar fasciitis:** pain under the heel, worst with the first steps in the morning. A **heel spur** on the X-ray is often only a chance finding.","The diabetic foot loses feeling: small wounds become ulcers. Examine the **sole** and the pulses."],lk=[["Clubfoot (Embryology Atlas)","embryo","clubfoot"]])

add('ll',9,'Blocked arteries of the lower limb',scene('ll',9,1),
  n=["**Atherosclerosis** narrows the arteries slowly; the collaterals round the hip and the knee widen. The commonest place in the thigh is the **femoral artery in the adductor canal**.",
     "**Intermittent claudication:** cramp in the muscles **below** the block on walking; it goes in a few minutes of rest. Pain at rest and ulcers mean danger for the limb."],
  tb=[[["Block","Pain in","Pulses lost"],["**Aorta, common iliac**","Buttock and thigh; erection may fail (**Leriche**)","Femoral and all below"],["**Femoral**","Calf","Popliteal and foot"],["**Arteries of the leg**","Foot","Foot"]],
      [["Sudden block: six P's",""],["**P**ain","**P**ale"],["**P**ulseless","**P**erishing cold"],["**P**araesthesia","**P**aralysis (late: muscle is dying)"]]],
  cl=["**Ankle–brachial index:** systolic pressure at the ankle divided by that of the arm; normal about 1.0–1.3, below **0.9** means narrowing.","A sudden block is an **emergency**: muscle and nerve are lost after about 6 hours.","**Catheters** for the heart and the brain can enter the femoral artery just below the inguinal ligament, over the head of the femur. Bleeding is stopped by pressing it against the bone."])

add('ll',11,'Walking: the gait cycle',{"s":[M(3,"gluteus medius#ee9a3d","gluteus maximus#dd5349","iliopsoas|psoas major|iliacus#a877d8","rectus femoris|vastus#7db7ea","biceps femoris|semitendinosus|semimembranosus#58bb77","tibialis anterior|extensor hallucis longus|extensor digitorum longus#f3c553","gastrocnemius|soleus#5fcfc6"),B(1,"hip bone","sacrum","femur","tibia","fibula","patella",FT,"metatarsal bone","phalanx.*toe"),SK],"d":["lat","ant"],"dx":["post","med"],"fit":["gluteus medius","gastrocnemius|soleus","rectus femoris|vastus"]},
  n=["One cycle: from one heel strike to the next heel strike of the **same** foot. **Stance** about 60\u00a0%, **swing** about 40\u00a0%; both feet are on the ground twice. In running both feet are off the ground.",
     "Most muscles work to **brake** the movement (eccentric), not to push."],
  tb=[[["Phase","Muscles","Work"],["**Heel strike, loading**","Tibialis anterior; quadriceps; gluteus maximus","Let the foot down softly; keep the knee from giving way; hold the hip"],["**Midstance**","**Gluteus medius and minimus**; soleus","Keep the pelvis level; control the tibia as it moves over the foot"],["**Push-off**","Gastrocnemius, soleus, flexor hallucis longus","Drive the body forwards"],["**Early swing**","Iliopsoas, rectus femoris; tibialis anterior","Lift the thigh; keep the toes off the ground"],["**Late swing**","Hamstrings; tibialis anterior","Slow the leg before heel strike; set the foot"]],
      [["Gait","Cause"],["**Trendelenburg, waddling**","Gluteus medius weak, superior gluteal nerve, disease of the hip"],["**High stepping, foot slaps**","Dorsiflexors weak: common fibular nerve, L5"],["**Trunk leans back at heel strike**","Gluteus maximus weak"],["**Hand presses the knee back**","Quadriceps weak: femoral nerve"],["**Leg swings out, stiff**","Spastic hemiplegia (upper motor neuron)"],["**Wide, unsteady**","Cerebellum; loss of position sense"]]])

add('gen',2,'Fractures, healing and weak bone',scene('gen',2,2),
  n=["**Healing:** haematoma → soft callus (cartilage and fibres, from about the 1st week) → **hard callus** (woven bone) → lamellar bone and remodelling (months to years).",
     "It needs blood supply, contact and rest. A child heals faster than an adult, and the arm faster than the leg."],
  tb=[[["Type","Meaning"],["**Closed / open**","Skin whole / bone in contact with the outside: infection"],["**Greenstick**","Child: one side breaks, the other bends"],["**Comminuted**","Several pieces"],["**Compression**","Vertebral body pressed flat"],["**Pathological**","Small force on a diseased bone (tumour, osteoporosis)"],["**Avulsion**","A tendon or ligament pulls off a piece"]]],
  cl=["**Osteoporosis:** normal bone but too little of it, most in women after the menopause: vertebrae, neck of the femur, distal radius.","**Avascular necrosis:** a piece without blood dies: head of the femur, proximal scaphoid, body of the talus.","**Intraosseous infusion:** in an emergency fluid is given into the marrow, usually of the **upper medial tibia below the tuberosity**, away from the growth plate; it reaches the veins at once.","**Bone age:** the ossification centres of the left hand are compared with a standard."],lk=[["Histology of bone","histo","x"]])

G=J['gen']['lectures']; G[:]=[L for L in G if L['t']!='Skin and fascia']
CUT={"y":"N","k":3,"x":["cutaneous nerve","cutaneous branch","saphenous nerve","superficial fibular nerve","sural nerve","superficial branch of radial"]}
VE={"y":"V","k":3,"x":["cephalic vein","basilic vein","median cubital vein","great saphenous vein","small saphenous vein"]}
BO={"y":"B","k":1,"x":["hip bone","sacrum","femur","tibia","fibula","patella",FT,"metatarsal bone","phalanx","humerus","radius","ulna","scapula","clavicle","metacarpal bone"]}
G.append({'t':'Skin and fascia','topics':[
 {"t":"Layers of the skin","s":[VE,CUT,BO,SK],"d":["ant","post"],"dx":["lat","med"],"fit":["cephalic vein","great saphenous vein","=femur"],
  "n":["The skin is the largest organ. The picture shows what lies just under it, in the **subcutaneous tissue**: cutaneous nerves and superficial veins.","**Functions:** barrier, control of temperature, touch and pain, vitamin D."],
  "tb":[[["Layer","Structure"],["**Epidermis**","Keratinized stratified squamous epithelium, **no blood vessels**; melanocytes in its deepest layer"],["**Dermis**","Collagen and elastic fibres, vessels, nerve endings, hair follicles with arrector muscles, sebaceous and sweat glands"],["**Subcutaneous tissue** (superficial fascia)","Fat, superficial veins, lymph vessels, cutaneous nerves; **skin ligaments** tie the dermis to the deep fascia"]]],
  "cl":["**Thick skin** (palm, sole) has no hair and no sebaceous glands.","**Cyanosis:** blue lips and nails, too little oxygen. **Jaundice:** yellow, seen first in the sclera.","**Melanoma:** a dark spot that changes its shape, border, colour or size."],"lk":[["Histology of the skin","histo","x"]]},
 {"t":"Tension lines, wounds and burns","s":[VE,CUT,BO,SK],"d":["ant","post"],"dx":["lat","med"],"fit":["cephalic vein","great saphenous vein","=femur"],
  "n":["**Tension (cleavage) lines:** the direction of most collagen fibres: across on the trunk and neck, along on the limbs. A cut **along** them gapes little and leaves a thin scar.","**Rule of nines (adult):** head and neck 9\u00a0%, each upper limb 9\u00a0%, front of the trunk 18\u00a0%, back of the trunk 18\u00a0%, each lower limb 18\u00a0%, perineum 1\u00a0%. The patient's own hand with the fingers is about **1\u00a0%**."],
  "tb":[[["Burn","Depth","Signs"],["**Superficial** (1st degree)","Epidermis","Red, painful, no blisters; heals in days"],["**Partial thickness** (2nd degree)","Into the dermis","Blisters, very painful; heals from hair follicles and sweat glands"],["**Full thickness** (3rd degree)","The whole skin","White, brown or black, **no pain** (nerve endings gone); needs a graft"],["**4th degree**","Fascia, muscle, bone","Threat to life and limb"]]],
  "cl":["In a **child** the head is a larger part of the surface and the lower limbs a smaller one.","A deep burn round a limb or the chest works like a tight band: it is cut open (**escharotomy**).","**Stretch marks:** torn collagen in the dermis after fast stretching."]},
 {"t":"Fascia, compartments and spaces","s":[{"y":"F","k":3,"x":["fascia lata#cfe0ea","crural fascia#9fc7e0","extensor retinaculum#5fb3d9","flexor retinaculum#5fb3d9","antebrachial fascia#9fc7e0","brachial fascia#cfe0ea"]},BO,SK],"d":["ant","post"],"dx":["lat","med"],"fit":["fascia lata","crural fascia","brachial fascia"],
  "n":["**Deep fascia:** dense sheet without fat that covers the muscles. It sends **intermuscular septa** to the bone and so makes compartments, each with its own nerve and artery.","Near joints it is thick: **retinacula** hold the tendons in place.","In walking the muscles swell against the stiff fascia and press the deep veins empty: the **muscle pump**."],
  "tb":[[["Compartment","Nerve"],["Arm: front / back","Musculocutaneous / radial"],["Forearm: front / back","Median and ulnar / radial"],["Thigh: front / medial / back","Femoral / obturator / sciatic"],["Leg: front / lateral / back","Deep fibular / superficial fibular / tibial"]]],
  "cl":["**Compartment syndrome:** bleeding or swelling raises the pressure in the closed space. The first sign is **pain on passive stretch**, stronger than the injury explains; a pulse can still be felt. The fascia is opened (**fasciotomy**).","Pus follows the **fascial planes**: this explains where an infection appears."]}]})

A="**Angina:** pain on effort when an artery is narrow; it goes with rest. A **stent** is brought in by a catheter from the radial or the femoral artery."
for k in('cvs','thx'):
    for L in J[k]['lectures']:
        for t in L['topics']:
            if t['t']=='Dominance, crux and areas supplied' and A not in t['cl']: t['cl'].insert(0,A)
O=json.load(open('data-les/objectives.json'));
if len(O['gen'])==len(G)-1:
    O['gen'].append({"en":["Name the layers of the skin and say what each one contains","Estimate the depth and the area of a burn","Explain how the deep fascia makes compartments and why a compartment syndrome is an emergency"],"ar":["ذكر طبقات الجلد ومحتويات كل طبقة","تقدير عمق الحرق ومساحته","شرح كيف تكوّن الـ deep fascia الـ compartments ولماذا الـ compartment syndrome حالة طوارئ"]})
def w(p,x): os.remove(p); json.dump(x,open(p,'w'),ensure_ascii=False,separators=(',',':'))
for k in J: w(f'data-les/{k}.json',J[k])
w('data-les/objectives.json',O)
print({k:[len(L['topics']) for L in v['lectures']] for k,v in J.items()},len(O['gen']),sum(len(L['topics']) for v in J.values() for L in v['lectures']))
