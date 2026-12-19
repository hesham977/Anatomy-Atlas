/* Interface languages and translated structure names.
   Interface text: written for this atlas.
   Structure names in Latin, French, Spanish and Portuguese: Terminologia Anatomica (TA2, FIPAT) as published
   by the Z-Anatomy project, and TA98 Latin matched by FMA ID. Names with no TA match stay in English. */

export const LANGS = [
  { id: 'en', name: 'English' },
  { id: 'fr', name: 'Français' },
  { id: 'es', name: 'Español' },
  { id: 'pt', name: 'Português' },
  { id: 'de', name: 'Deutsch' },
  { id: 'ar', name: 'العربية', rtl: true },
  { id: 'zh', name: '中文' },
  { id: 'ja', name: '日本語' },
  { id: 'ko', name: '한국어' },
  { id: 'hi', name: 'हिन्दी' },
  { id: 'la', name: 'Latina (TA)' },
];
const ORDER = ['en', 'fr', 'es', 'pt', 'de', 'ar', 'zh', 'ja', 'ko', 'hi'];

// key: [en, fr, es, pt, de, ar, zh, ja, ko, hi]
const D = {
  brand: ['3D Anatomy Atlas', 'Atlas d\'anatomie 3D', 'Atlas de anatomía 3D', 'Atlas de anatomia 3D', '3D-Anatomieatlas', 'أطلس التشريح ثلاثي الأبعاد', '3D 解剖图谱', '3D 解剖アトラス', '3D 해부학 아틀라스', '3D शरीर-रचना एटलस'],
  sub_male: ['Adult male reference', 'Référence : homme adulte', 'Referencia: hombre adulto', 'Referência: homem adulto', 'Referenz: erwachsener Mann', 'مرجع: ذكر بالغ', '参考：成年男性', '基準：成人男性', '기준: 성인 남성', 'संदर्भ: वयस्क पुरुष'],
  sub_female: ['Adult female reference (partial)', 'Référence : femme adulte (partielle)', 'Referencia: mujer adulta (parcial)', 'Referência: mulher adulta (parcial)', 'Referenz: erwachsene Frau (teilweise)', 'مرجع: أنثى بالغة (جزئي)', '参考：成年女性（部分）', '基準：成人女性（一部）', '기준: 성인 여성(일부)', 'संदर्भ: वयस्क महिला (आंशिक)'],
  note_female: ['Skull, ribs, limbs, most muscles and ligaments are adapted from the male model: sex differences in their shape are not shown.', 'Crâne, côtes, membres, la plupart des muscles et ligaments sont adaptés du modèle masculin : les différences de forme liées au sexe n\'y sont pas montrées.', 'Cráneo, costillas, miembros y la mayoría de músculos y ligamentos están adaptados del modelo masculino: no muestran las diferencias de forma entre sexos.', 'Crânio, costelas, membros e a maioria dos músculos e ligamentos foram adaptados do modelo masculino: as diferenças de forma entre os sexos não são mostradas.', 'Schädel, Rippen, Gliedmaßen sowie die meisten Muskeln und Bänder sind vom männlichen Modell übernommen: Geschlechtsunterschiede in ihrer Form werden nicht gezeigt.', 'الجمجمة والأضلاع والأطراف ومعظم العضلات والأربطة مأخوذة من النموذج الذكري بعد تكييفها: لا تظهر فيها الفروق بين الجنسين في الشكل.', '颅骨、肋骨、四肢及大部分肌肉和韧带改编自男性模型：未显示其形态上的性别差异。', '頭蓋骨・肋骨・四肢と大部分の筋・靱帯は男性モデルから調整したもので、形態の性差は表示されません。', '두개골, 갈비뼈, 팔다리, 대부분의 근육과 인대는 남성 모델에서 변형한 것으로, 형태의 성별 차이는 표시되지 않습니다.', 'खोपड़ी, पसलियाँ, अंग और अधिकांश मांसपेशियाँ व स्नायु पुरुष मॉडल से अनुकूलित हैं: इनके आकार में लिंग-भेद नहीं दिखाया गया है।'],
  male: ['Male', 'Homme', 'Hombre', 'Homem', 'Mann', 'ذكر', '男性', '男性', '남성', 'पुरुष'],
  female: ['Female', 'Femme', 'Mujer', 'Mulher', 'Frau', 'أنثى', '女性', '女性', '여성', 'महिला'],
  explore: ['Explore', 'Explorer', 'Explorar', 'Explorar', 'Erkunden', 'استكشاف', '浏览', '探索', '탐색', 'अन्वेषण'],
  quiz: ['Quiz', 'Quiz', 'Test', 'Teste', 'Quiz', 'اختبار', '测验', 'クイズ', '퀴즈', 'प्रश्नोत्तरी'],
  search_ph: ['Search anatomy', 'Rechercher une structure', 'Buscar estructura', 'Buscar estrutura', 'Struktur suchen', 'ابحث عن تركيب تشريحي', '搜索解剖结构', '構造を検索', '구조 검색', 'संरचना खोजें'],
  scene: ['Scene', 'Scène', 'Escena', 'Cena', 'Szene', 'المشهد', '场景', 'シーン', '장면', 'दृश्य'],
  custom: ['Custom', 'Personnalisée', 'Personalizada', 'Personalizada', 'Eigene', 'مخصص', '自定义', 'カスタム', '사용자 지정', 'अनुकूलित'],
  system_h: ['System', 'Système', 'Sistema', 'Sistema', 'System', 'الجهاز', '系统', '系統', '계통', 'तंत्र'],
  view_h: ['View', 'Vue', 'Vista', 'Vista', 'Ansicht', 'العرض', '视图', '表示', '보기', 'दृश्य'],
  layers: ['Layers', 'Calques', 'Capas', 'Camadas', 'Ebenen', 'الطبقات', '图层', 'レイヤー', '레이어', 'परतें'],
  region: ['Region', 'Région', 'Región', 'Região', 'Region', 'المنطقة', '区域', '部位', '부위', 'क्षेत्र'],
  direction: ['Direction', 'Orientation', 'Orientación', 'Orientação', 'Richtung', 'الاتجاه', '方位', '方向', '방향', 'दिशा'],
  section: ['Section plane', 'Plan de coupe', 'Plano de corte', 'Plano de corte', 'Schnittebene', 'مستوى المقطع', '切面', '断面', '절단면', 'काट-तल'],
  tools: ['Tools', 'Outils', 'Herramientas', 'Ferramentas', 'Werkzeuge', 'أدوات', '工具', 'ツール', '도구', 'उपकरण'],
  p_overview: ['Overview', 'Vue d\'ensemble', 'Vista general', 'Visão geral', 'Überblick', 'نظرة عامة', '总览', '全体像', '개요', 'अवलोकन'],
  p_inside: ['Inside the body', 'Intérieur du corps', 'Interior del cuerpo', 'Interior do corpo', 'Im Körper', 'داخل الجسم', '人体内部', '体の内部', '몸 속', 'शरीर के भीतर'],
  p_skeleton: ['Skeleton', 'Squelette', 'Esqueleto', 'Esqueleto', 'Skelett', 'الهيكل العظمي', '骨骼', '骨格', '골격', 'कंकाल'],
  p_muscles: ['Muscles', 'Muscles', 'Músculos', 'Músculos', 'Muskeln', 'العضلات', '肌肉', '筋', '근육', 'मांसपेशियाँ'],
  p_vessels: ['Heart and vessels', 'Cœur et vaisseaux', 'Corazón y vasos', 'Coração e vasos', 'Herz und Gefäße', 'القلب والأوعية', '心脏与血管', '心臓と血管', '심장과 혈관', 'हृदय और वाहिकाएँ'],
  p_nerves: ['Nervous system', 'Système nerveux', 'Sistema nervioso', 'Sistema nervoso', 'Nervensystem', 'الجهاز العصبي', '神经系统', '神経系', '신경계', 'तंत्रिका तंत्र'],
  p_organs: ['Organs', 'Organes', 'Órganos', 'Órgãos', 'Organe', 'الأعضاء', '器官', '臓器', '장기', 'अंग'],
  p_resp: ['Respiratory', 'Respiratoire', 'Respiratorio', 'Respiratório', 'Atmung', 'التنفسي', '呼吸系统', '呼吸器', '호흡계', 'श्वसन'],
  p_dig: ['Digestive', 'Digestif', 'Digestivo', 'Digestório', 'Verdauung', 'الهضمي', '消化系统', '消化器', '소화계', 'पाचन'],
  p_uro: ['Urogenital', 'Urogénital', 'Urogenital', 'Urogenital', 'Urogenital', 'البولي التناسلي', '泌尿生殖系统', '泌尿生殖器', '비뇨생식계', 'मूत्र-जनन'],
  p_endo: ['Endocrine', 'Endocrinien', 'Endocrino', 'Endócrino', 'Endokrin', 'الغدد الصماء', '内分泌系统', '内分泌', '내분비계', 'अंतःस्रावी'],
  p_all: ['Everything', 'Tout', 'Todo', 'Tudo', 'Alles', 'الكل', '全部', 'すべて', '전체', 'सब कुछ'],
  L_skeletal: ['Bones', 'Os', 'Huesos', 'Ossos', 'Knochen', 'العظام', '骨', '骨', '뼈', 'हड्डियाँ'],
  L_connective: ['Cartilage & ligaments', 'Cartilages et ligaments', 'Cartílagos y ligamentos', 'Cartilagens e ligamentos', 'Knorpel und Bänder', 'الغضاريف والأربطة', '软骨与韧带', '軟骨と靱帯', '연골과 인대', 'उपास्थि और स्नायु'],
  L_muscular: ['Muscles', 'Muscles', 'Músculos', 'Músculos', 'Muskeln', 'العضلات', '肌肉', '筋', '근육', 'मांसपेशियाँ'],
  L_arterial: ['Arteries', 'Artères', 'Arterias', 'Artérias', 'Arterien', 'الشرايين', '动脉', '動脈', '동맥', 'धमनियाँ'],
  L_venous: ['Veins', 'Veines', 'Venas', 'Veias', 'Venen', 'الأوردة', '静脉', '静脈', '정맥', 'शिराएँ'],
  L_nervous: ['Brain & nerves', 'Encéphale et nerfs', 'Encéfalo y nervios', 'Encéfalo e nervos', 'Gehirn und Nerven', 'الدماغ والأعصاب', '脑与神经', '脳と神経', '뇌와 신경', 'मस्तिष्क और तंत्रिकाएँ'],
  L_cardiac: ['Heart', 'Cœur', 'Corazón', 'Coração', 'Herz', 'القلب', '心脏', '心臓', '심장', 'हृदय'],
  L_respiratory: ['Respiratory', 'Appareil respiratoire', 'Aparato respiratorio', 'Sistema respiratório', 'Atmungsorgane', 'الجهاز التنفسي', '呼吸系统', '呼吸器', '호흡계', 'श्वसन तंत्र'],
  L_digestive: ['Digestive', 'Appareil digestif', 'Aparato digestivo', 'Sistema digestório', 'Verdauungsorgane', 'الجهاز الهضمي', '消化系统', '消化器', '소화계', 'पाचन तंत्र'],
  L_urinary: ['Urinary', 'Appareil urinaire', 'Aparato urinario', 'Sistema urinário', 'Harnorgane', 'الجهاز البولي', '泌尿系统', '泌尿器', '비뇨계', 'मूत्र तंत्र'],
  L_reproductive: ['Reproductive', 'Appareil génital', 'Aparato genital', 'Sistema genital', 'Geschlechtsorgane', 'الجهاز التناسلي', '生殖系统', '生殖器', '생식계', 'प्रजनन तंत्र'],
  L_prostate_hra: ['Prostate zones & ducts (detailed)', 'Zones et canaux de la prostate (détaillé)', 'Zonas y conductos de la próstata (detallado)', 'Zonas e ductos da próstata (detalhado)', 'Prostatazonen und -gänge (detailliert)', 'مناطق البروستاتا وقنواتها (مفصّل)', '前列腺分区与导管（详细）', '前立腺の区域と導管（詳細）', '전립샘 구역과 관(상세)', 'प्रोस्टेट के क्षेत्र और नलिकाएँ (विस्तृत)'],
  L_endocrine: ['Endocrine', 'Glandes endocrines', 'Glándulas endocrinas', 'Glândulas endócrinas', 'Hormondrüsen', 'الغدد الصماء', '内分泌腺', '内分泌腺', '내분비샘', 'अंतःस्रावी ग्रंथियाँ'],
  L_lymphatic: ['Lymphatic', 'Système lymphatique', 'Sistema linfático', 'Sistema linfático', 'Lymphsystem', 'الجهاز اللمفي', '淋巴系统', 'リンパ系', '림프계', 'लसीका तंत्र'],
  L_sensory: ['Eyes & ears', 'Yeux et oreilles', 'Ojos y oídos', 'Olhos e orelhas', 'Augen und Ohren', 'العينان والأذنان', '眼与耳', '眼と耳', '눈과 귀', 'आँखें और कान'],
  L_integumentary: ['Skin & hair', 'Peau et poils', 'Piel y pelo', 'Pele e pelos', 'Haut und Haare', 'الجلد والشعر', '皮肤与毛发', '皮膚と毛', '피부와 털', 'त्वचा और बाल'],
  L_integumentary_f: ['Skin & breast', 'Peau et sein', 'Piel y mama', 'Pele e mama', 'Haut und Brust', 'الجلد والثدي', '皮肤与乳房', '皮膚と乳房', '피부와 유방', 'त्वचा और स्तन'],
  L_pregnancy: ['Pregnancy reference', 'Référence grossesse', 'Referencia de embarazo', 'Referência de gestação', 'Schwangerschaftsreferenz', 'مرجع الحمل', '妊娠参考', '妊娠の参考', '임신 참고', 'गर्भावस्था संदर्भ'],
  r_whole: ['Whole body', 'Corps entier', 'Cuerpo entero', 'Corpo inteiro', 'Ganzer Körper', 'الجسم كاملاً', '全身', '全身', '전신', 'पूरा शरीर'],
  r_head: ['Head & neck', 'Tête et cou', 'Cabeza y cuello', 'Cabeça e pescoço', 'Kopf und Hals', 'الرأس والعنق', '头颈', '頭頸部', '머리와 목', 'सिर और गर्दन'],
  r_thorax: ['Thorax', 'Thorax', 'Tórax', 'Tórax', 'Thorax', 'الصدر', '胸部', '胸部', '가슴', 'वक्ष'],
  r_abdomen: ['Abdomen', 'Abdomen', 'Abdomen', 'Abdome', 'Abdomen', 'البطن', '腹部', '腹部', '배', 'उदर'],
  r_pelvis: ['Pelvis', 'Pelvis', 'Pelvis', 'Pelve', 'Becken', 'الحوض', '盆部', '骨盤', '골반', 'श्रोणि'],
  r_rarm: ['Right upper limb', 'Membre supérieur droit', 'Miembro superior derecho', 'Membro superior direito', 'Rechte obere Extremität', 'الطرف العلوي الأيمن', '右上肢', '右上肢', '오른쪽 팔', 'दायाँ ऊपरी अंग'],
  r_larm: ['Left upper limb', 'Membre supérieur gauche', 'Miembro superior izquierdo', 'Membro superior esquerdo', 'Linke obere Extremität', 'الطرف العلوي الأيسر', '左上肢', '左上肢', '왼쪽 팔', 'बायाँ ऊपरी अंग'],
  r_rleg: ['Right lower limb', 'Membre inférieur droit', 'Miembro inferior derecho', 'Membro inferior direito', 'Rechte untere Extremität', 'الطرف السفلي الأيمن', '右下肢', '右下肢', '오른쪽 다리', 'दायाँ निचला अंग'],
  r_lleg: ['Left lower limb', 'Membre inférieur gauche', 'Miembro inferior izquierdo', 'Membro inferior esquerdo', 'Linke untere Extremität', 'الطرف السفلي الأيسر', '左下肢', '左下肢', '왼쪽 다리', 'बायाँ निचला अंग'],
  d_front: ['Anterior', 'Antérieure', 'Anterior', 'Anterior', 'Vorne', 'أمامي', '前面', '前面', '앞', 'अग्र'],
  d_back: ['Posterior', 'Postérieure', 'Posterior', 'Posterior', 'Hinten', 'خلفي', '后面', '後面', '뒤', 'पश्च'],
  d_right: ['Right', 'Droite', 'Derecha', 'Direita', 'Rechts', 'أيمن', '右侧', '右側', '오른쪽', 'दायाँ'],
  d_left: ['Left', 'Gauche', 'Izquierda', 'Esquerda', 'Links', 'أيسر', '左侧', '左側', '왼쪽', 'बायाँ'],
  d_top: ['Superior', 'Supérieure', 'Superior', 'Superior', 'Oben', 'علوي', '上面', '上面', '위', 'ऊर्ध्व'],
  c_off: ['Off', 'Aucun', 'No', 'Não', 'Aus', 'إيقاف', '关闭', 'なし', '끄기', 'बंद'],
  c_sag: ['Sagittal', 'Sagittal', 'Sagital', 'Sagital', 'Sagittal', 'سهمي', '矢状', '矢状', '시상', 'सैजिटल'],
  c_cor: ['Coronal', 'Frontal', 'Coronal', 'Coronal', 'Frontal', 'إكليلي', '冠状', '冠状', '관상', 'कोरोनल'],
  c_tra: ['Transverse', 'Transversal', 'Transversal', 'Transversal', 'Transversal', 'مستعرض', '横断', '横断', '횡단', 'अनुप्रस्थ'],
  flip: ['Flip side', 'Inverser le côté', 'Invertir lado', 'Inverter lado', 'Seite wechseln', 'اعكس الجهة', '翻转方向', '反対側', '방향 뒤집기', 'दिशा उलटें'],
  restore: ['Show hidden parts', 'Afficher les parties masquées', 'Mostrar partes ocultas', 'Mostrar partes ocultas', 'Ausgeblendetes zeigen', 'أظهر الأجزاء المخفية', '显示隐藏部分', '非表示を戻す', '숨긴 부분 보이기', 'छिपे भाग दिखाएँ'],
  clear_labels: ['Clear labels', 'Effacer les étiquettes', 'Borrar etiquetas', 'Limpar rótulos', 'Beschriftungen löschen', 'امسح التسميات', '清除标签', 'ラベルを消去', '라벨 지우기', 'लेबल हटाएँ'],
  save_image: ['Save image', 'Enregistrer l\'image', 'Guardar imagen', 'Salvar imagem', 'Bild speichern', 'احفظ الصورة', '保存图片', '画像を保存', '이미지 저장', 'चित्र सहेजें'],
  white_bg: ['White background (for print)', 'Fond blanc (impression)', 'Fondo blanco (impresión)', 'Fundo branco (impressão)', 'Weißer Hintergrund (Druck)', 'خلفية بيضاء (للطباعة)', '白色背景（打印用）', '白背景（印刷用）', '흰 배경(인쇄용)', 'सफ़ेद पृष्ठभूमि (प्रिंट हेतु)'],
  ao: ['Depth shading', 'Ombrage de profondeur', 'Sombreado de profundidad', 'Sombreamento de profundidade', 'Tiefenschattierung', 'تظليل العمق', '深度阴影', '奥行きの陰影', '깊이 음영', 'गहराई छायांकन'],
  opacity: ['Opacity', 'Opacité', 'Opacidad', 'Opacidade', 'Deckkraft', 'العتامة', '不透明度', '不透明度', '불투명도', 'अपारदर्शिता'],
  zoom_to: ['Zoom to', 'Zoomer', 'Acercar', 'Aproximar', 'Heranzoomen', 'تكبير', '放大', 'ズーム', '확대', 'ज़ूम'],
  add_label: ['Add label', 'Étiqueter', 'Etiquetar', 'Rotular', 'Beschriften', 'أضف تسمية', '添加标签', 'ラベル追加', '라벨 추가', 'लेबल जोड़ें'],
  focus: ['Focus', 'Focaliser', 'Enfocar', 'Destacar', 'Fokus', 'تركيز', '聚焦', 'フォーカス', '강조', 'फ़ोकस'],
  isolate: ['Isolate', 'Isoler', 'Aislar', 'Isolar', 'Isolieren', 'عزل', '单独显示', '単独表示', '단독 보기', 'अलग करें'],
  hide: ['Hide', 'Masquer', 'Ocultar', 'Ocultar', 'Ausblenden', 'إخفاء', '隐藏', '非表示', '숨기기', 'छिपाएँ'],
  also_called: ['Also called', 'Aussi appelé', 'También llamado', 'Também chamado', 'Auch genannt', 'يسمى أيضاً', '又称', '別名', '다른 이름', 'अन्य नाम'],
  en_name: ['English', 'Anglais', 'Inglés', 'Inglês', 'Englisch', 'بالإنجليزية', '英文', '英語', '영어', 'अंग्रेज़ी'],
  left_side: ['Left side', 'Côté gauche', 'Lado izquierdo', 'Lado esquerdo', 'Linke Seite', 'الجهة اليسرى', '左侧', '左側', '왼쪽', 'बायाँ भाग'],
  right_side: ['Right side', 'Côté droit', 'Lado derecho', 'Lado direito', 'Rechte Seite', 'الجهة اليمنى', '右侧', '右側', '오른쪽', 'दायाँ भाग'],
  source: ['Source', 'Source', 'Fuente', 'Fonte', 'Quelle', 'المصدر', '来源', '出典', '출처', 'स्रोत'],
  quiz_setup: ['Quiz setup', 'Paramètres du quiz', 'Configurar test', 'Configurar teste', 'Quiz einrichten', 'إعداد الاختبار', '测验设置', 'クイズ設定', '퀴즈 설정', 'प्रश्नोत्तरी सेटअप'],
  mode_find: ['Find it — click the structure', 'Trouver — cliquez sur la structure', 'Encontrar — haz clic en la estructura', 'Encontrar — clique na estrutura', 'Finden — Struktur anklicken', 'حدّد — انقر على التركيب', '找出 — 点击该结构', '探す — 構造をクリック', '찾기 — 구조를 클릭', 'खोजें — संरचना पर क्लिक करें'],
  mode_name: ['Name it — multiple choice', 'Nommer — choix multiple', 'Nombrar — opción múltiple', 'Nomear — múltipla escolha', 'Benennen — Mehrfachauswahl', 'سمِّه — اختيار من متعدد', '命名 — 多项选择', '名前 — 選択式', '이름 — 객관식', 'नाम बताएँ — बहुविकल्पी'],
  topics: ['Topics', 'Thèmes', 'Temas', 'Temas', 'Themen', 'الموضوعات', '主题', 'テーマ', '주제', 'विषय'],
  questions: ['Questions', 'Questions', 'Preguntas', 'Perguntas', 'Fragen', 'الأسئلة', '题数', '問題数', '문항 수', 'प्रश्न'],
  start_quiz: ['Start quiz', 'Commencer', 'Empezar', 'Começar', 'Quiz starten', 'ابدأ الاختبار', '开始测验', 'クイズ開始', '퀴즈 시작', 'शुरू करें'],
  quiz_hint: ['Labels and hover names are hidden while a quiz is running. Rotate and zoom freely; a tap or click gives your answer.', 'Les étiquettes et noms au survol sont masqués pendant le quiz. Tournez et zoomez librement ; un clic donne votre réponse.', 'Las etiquetas y nombres se ocultan durante el test. Gira y acerca libremente; un clic da tu respuesta.', 'Rótulos e nomes ficam ocultos durante o teste. Gire e aproxime à vontade; um clique dá sua resposta.', 'Beschriftungen und Namen sind während des Quiz ausgeblendet. Frei drehen und zoomen; ein Klick ist Ihre Antwort.', 'تُخفى التسميات والأسماء أثناء الاختبار. دوّر وكبّر بحرية، والنقرة هي إجابتك.', '测验期间隐藏标签和悬停名称。可自由旋转缩放，点击即作答。', 'クイズ中はラベルと名前が隠れます。自由に回転・拡大でき、クリックで回答します。', '퀴즈 중에는 라벨과 이름이 숨겨집니다. 자유롭게 돌리고 확대하세요. 클릭이 답입니다.', 'प्रश्नोत्तरी के दौरान लेबल और नाम छिपे रहते हैं। स्वतंत्र रूप से घुमाएँ और ज़ूम करें; क्लिक ही आपका उत्तर है।'],
  question_n: ['Question {a} / {b}', 'Question {a} / {b}', 'Pregunta {a} / {b}', 'Pergunta {a} / {b}', 'Frage {a} / {b}', 'السؤال {a} / {b}', '第 {a} / {b} 题', '問題 {a} / {b}', '문제 {a} / {b}', 'प्रश्न {a} / {b}'],
  score: ['Score {a}', 'Score {a}', 'Puntos {a}', 'Pontos {a}', 'Punkte {a}', 'النتيجة {a}', '得分 {a}', 'スコア {a}', '점수 {a}', 'अंक {a}'],
  find_x: ['Find: {a}', 'Trouvez : {a}', 'Encuentra: {a}', 'Encontre: {a}', 'Finde: {a}', 'حدّد: {a}', '找出：{a}', '探す：{a}', '찾기: {a}', 'खोजें: {a}'],
  what_is: ['What is the highlighted structure?', 'Quelle est la structure en surbrillance ?', '¿Cuál es la estructura resaltada?', 'Qual é a estrutura destacada?', 'Welche Struktur ist markiert?', 'ما التركيب المحدد؟', '高亮的结构是什么？', '強調表示された構造は？', '강조된 구조는 무엇입니까?', 'हाइलाइट की गई संरचना क्या है?'],
  click_direct: ['Click directly on a structure.', 'Cliquez directement sur une structure.', 'Haz clic directamente en una estructura.', 'Clique diretamente em uma estrutura.', 'Klicken Sie direkt auf eine Struktur.', 'انقر مباشرة على تركيب.', '请直接点击一个结构。', '構造を直接クリックしてください。', '구조를 직접 클릭하세요.', 'सीधे किसी संरचना पर क्लिक करें।'],
  correct: ['Correct!', 'Correct !', '¡Correcto!', 'Correto!', 'Richtig!', 'صحيح!', '正确！', '正解！', '정답!', 'सही!'],
  it_was: ['Not quite. It was: {a}', 'Pas tout à fait. C\'était : {a}', 'No exactamente. Era: {a}', 'Não exatamente. Era: {a}', 'Nicht ganz. Es war: {a}', 'ليس تماماً. الإجابة: {a}', '不对。正确答案：{a}', '惜しい。正解：{a}', '아쉽네요. 정답: {a}', 'सही नहीं। उत्तर: {a}'],
  you_clicked: ['That is: {a}', 'Vous avez cliqué : {a}', 'Has elegido: {a}', 'Você clicou: {a}', 'Das ist: {a}', 'نقرت على: {a}', '你点击的是：{a}', '選んだのは：{a}', '클릭한 것: {a}', 'आपने चुना: {a}'],
  next: ['Next', 'Suivant', 'Siguiente', 'Próxima', 'Weiter', 'التالي', '下一题', '次へ', '다음', 'अगला'],
  finish: ['Finish', 'Terminer', 'Terminar', 'Concluir', 'Beenden', 'إنهاء', '完成', '終了', '완료', 'समाप्त'],
  exit: ['Exit', 'Quitter', 'Salir', 'Sair', 'Beenden', 'خروج', '退出', '終了', '나가기', 'बाहर'],
  to_review: ['Structures to review:', 'Structures à revoir :', 'Estructuras para repasar:', 'Estruturas para revisar:', 'Zu wiederholen:', 'تراكيب تحتاج مراجعة:', '需要复习的结构：', '復習する構造：', '복습할 구조:', 'दोहराने योग्य संरचनाएँ:'],
  perfect: ['Perfect score!', 'Score parfait !', '¡Puntuación perfecta!', 'Pontuação perfeita!', 'Volle Punktzahl!', 'درجة كاملة!', '满分！', '満点！', '만점!', 'पूर्ण अंक!'],
  retry_missed: ['Retry missed', 'Refaire les erreurs', 'Repetir fallos', 'Refazer erros', 'Fehler wiederholen', 'أعد الأخطاء', '重做错题', '間違いを再挑戦', '틀린 문제 다시', 'गलत दोबारा करें'],
  new_quiz: ['New quiz', 'Nouveau quiz', 'Nuevo test', 'Novo teste', 'Neues Quiz', 'اختبار جديد', '新测验', '新しいクイズ', '새 퀴즈', 'नई प्रश्नोत्तरी'],
  back_explore: ['Back to explore', 'Retour à l\'exploration', 'Volver a explorar', 'Voltar a explorar', 'Zurück zum Erkunden', 'عودة للاستكشاف', '返回浏览', '探索に戻る', '탐색으로 돌아가기', 'अन्वेषण पर लौटें'],
  h_drag: ['drag', 'glisser', 'arrastrar', 'arrastar', 'ziehen', 'اسحب', '拖动', 'ドラッグ', '드래그', 'खींचें'],
  h_rotate: ['rotate', 'tourner', 'girar', 'girar', 'drehen', 'للتدوير', '旋转', '回転', '회전', 'घुमाएँ'],
  h_scroll: ['scroll', 'molette', 'rueda', 'rolar', 'scrollen', 'العجلة', '滚轮', 'スクロール', '스크롤', 'स्क्रॉल'],
  h_zoom: ['zoom', 'zoom', 'zoom', 'zoom', 'zoomen', 'للتكبير', '缩放', '拡大', '확대', 'ज़ूम'],
  h_right: ['right-click', 'clic droit', 'clic derecho', 'botão direito', 'Rechtsklick', 'زر الفأرة الأيمن', '右键', '右クリック', '오른쪽 클릭', 'राइट-क्लिक'],
  h_pan: ['pan', 'déplacer', 'desplazar', 'mover', 'verschieben', 'للتحريك', '平移', '移動', '이동', 'खिसकाएँ'],
  h_click: ['click', 'clic', 'clic', 'clique', 'Klick', 'انقر', '点击', 'クリック', '클릭', 'क्लिक'],
  h_select: ['select', 'sélectionner', 'seleccionar', 'selecionar', 'auswählen', 'للتحديد', '选择', '選択', '선택', 'चुनें'],
  compare: ['Compare', 'Comparer', 'Comparar', 'Comparar', 'Vergleichen', 'مقارنة', '比较', '比較', '비교', 'तुलना'],
  first_s: ['1st structure…', '1re structure…', '1.ª estructura…', '1.ª estrutura…', '1. Struktur…', 'التركيب الأول…', '第一个结构…', '1つ目の構造…', '첫째 구조…', 'पहली संरचना…'],
  second_s: ['2nd structure…', '2e structure…', '2.ª estructura…', '2.ª estrutura…', '2. Struktur…', 'التركيب الثاني…', '第二个结构…', '2つ目の構造…', '둘째 구조…', 'दूसरी संरचना…'],
  cmp_hint: ['Choose two structures: muscles, bones, vessels, nerves, organs… The answer is measured on the 3D model.', 'Choisissez deux structures : muscles, os, vaisseaux, nerfs, organes… La réponse est mesurée sur le modèle 3D.', 'Elige dos estructuras: músculos, huesos, vasos, nervios, órganos… La respuesta se mide en el modelo 3D.', 'Escolha duas estruturas: músculos, ossos, vasos, nervos, órgãos… A resposta é medida no modelo 3D.', 'Wählen Sie zwei Strukturen: Muskeln, Knochen, Gefäße, Nerven, Organe… Die Antwort wird am 3D-Modell gemessen.', 'اختر تركيبين: عضلات، عظام، أوعية، أعصاب، أعضاء… تُحسب الإجابة على النموذج ثلاثي الأبعاد.', '选择两个结构：肌肉、骨、血管、神经、器官……结果在三维模型上测得。', '2つの構造を選んでください：筋・骨・血管・神経・臓器… 結果は3Dモデル上で計測されます。', '두 구조를 고르세요: 근육, 뼈, 혈관, 신경, 장기… 결과는 3D 모델에서 측정됩니다.', 'दो संरचनाएँ चुनें: मांसपेशी, हड्डी, वाहिका, तंत्रिका, अंग… उत्तर 3D मॉडल पर मापा जाता है।'],
  rel_of: ['Position of {a} relative to {b}', 'Position de {a} par rapport à {b}', 'Posición de {a} respecto a {b}', 'Posição de {a} em relação a {b}', 'Lage von {a} zu {b}', 'موضع {a} بالنسبة إلى {b}', '{a}相对于{b}的位置', '{b}に対する{a}の位置', '{b}에 대한 {a}의 위치', '{b} के सापेक्ष {a} की स्थिति'],
  w_sup: ['Superior', 'Supérieur', 'Superior', 'Superior', 'Kranial', 'علوي', '上方', '上方', '위쪽', 'ऊर्ध्व'],
  w_inf: ['Inferior', 'Inférieur', 'Inferior', 'Inferior', 'Kaudal', 'سفلي', '下方', '下方', '아래쪽', 'अधो'],
  w_ant: ['Anterior', 'Antérieur', 'Anterior', 'Anterior', 'Ventral', 'أمامي', '前方', '前方', '앞쪽', 'अग्र'],
  w_post: ['Posterior', 'Postérieur', 'Posterior', 'Posterior', 'Dorsal', 'خلفي', '后方', '後方', '뒤쪽', 'पश्च'],
  w_med: ['Medial', 'Médial', 'Medial', 'Medial', 'Medial', 'إنسي', '内侧', '内側', '안쪽', 'मध्य'],
  w_lat: ['Lateral', 'Latéral', 'Lateral', 'Lateral', 'Lateral', 'وحشي', '外侧', '外側', '가쪽', 'पार्श्व'],
  w_opp: ['Opposite side', 'Côté opposé', 'Lado opuesto', 'Lado oposto', 'Gegenseite', 'الجهة المقابلة', '对侧', '反対側', '반대쪽', 'विपरीत भाग'],
  w_level: ['Same level', 'Même niveau', 'Mismo nivel', 'Mesmo nível', 'Gleiche Höhe', 'المستوى نفسه', '同一水平', '同じ高さ', '같은 높이', 'समान स्तर'],
  closest: ['Closest distance', 'Distance minimale', 'Distancia mínima', 'Distância mínima', 'Kleinster Abstand', 'أقرب مسافة', '最近距离', '最短距離', '최단 거리', 'न्यूनतम दूरी'],
  touching: ['in contact', 'en contact', 'en contacto', 'em contato', 'in Kontakt', 'متلامسان', '相互接触', '接触', '맞닿음', 'संपर्क में'],
  largest: ['Largest dimension', 'Plus grande dimension', 'Dimensión mayor', 'Maior dimensão', 'Größte Ausdehnung', 'أكبر بُعد', '最大尺寸', '最大径', '최대 길이', 'सबसे बड़ा माप'],
  slice_view: ['Slice view', 'Vue en coupe', 'Vista en corte', 'Vista em corte', 'Schnittansicht', 'عرض المقاطع', '切面视图', '断面表示', '단면 보기', 'काट दृश्य'],
  from_floor: ['{a} cm from the floor', '{a} cm du sol', '{a} cm del suelo', '{a} cm do chão', '{a} cm über dem Boden', '{a} سم من الأرض', '距地面 {a} cm', '床から {a} cm', '바닥에서 {a} cm', 'ज़मीन से {a} सेमी'],
  from_mid: ['{a} cm {b}', '{a} cm {b}', '{a} cm {b}', '{a} cm {b}', '{a} cm {b}', '{a} سم {b}', '{b} {a} cm', '{b} {a} cm', '{b} {a} cm', '{a} सेमी {b}'],
  top: ['Top', 'Haut', 'Arriba', 'Topo', 'Oben', 'أعلى', '上', '上', '위', 'ऊपर'],
  bottom: ['Bottom', 'Bas', 'Abajo', 'Base', 'Unten', 'أسفل', '下', '下', '아래', 'नीचे'],
  zoom_in: ['Zoom in', 'Zoom avant', 'Acercar', 'Aproximar', 'Vergrößern', 'تكبير', '放大', '拡大', '확대', 'ज़ूम इन'],
  zoom_out: ['Zoom out', 'Zoom arrière', 'Alejar', 'Afastar', 'Verkleinern', 'تصغير', '缩小', '縮小', '축소', 'ज़ूम आउट'],
  reset_view: ['Reset view', 'Réinitialiser la vue', 'Restablecer vista', 'Redefinir vista', 'Ansicht zurücksetzen', 'إعادة العرض', '重置视图', '表示をリセット', '보기 초기화', 'दृश्य रीसेट'],
  v_side: ['Side', 'Profil', 'Perfil', 'Perfil', 'Seite', 'جانبي', '侧面', '側面', '측면', 'पार्श्व'],
  split: ['Split', 'Éclater', 'Separar', 'Separar', 'Explodieren', 'تفكيك', '分离', '分解', '분리', 'अलग करें'],
  dims: ['Size (width × depth × height)', 'Taille (largeur × profondeur × hauteur)', 'Tamaño (ancho × profundidad × alto)', 'Tamanho (largura × profundidade × altura)', 'Größe (Breite × Tiefe × Höhe)', 'الأبعاد (العرض × العمق × الارتفاع)', '尺寸（宽 × 深 × 高）', '大きさ（幅 × 奥行 × 高さ）', '크기(너비 × 깊이 × 높이)', 'आकार (चौड़ाई × गहराई × ऊँचाई)'],
  prev_s: ['Previous structure', 'Structure précédente', 'Estructura anterior', 'Estrutura anterior', 'Vorherige Struktur', 'التركيب السابق', '上一个结构', '前の構造', '이전 구조', 'पिछली संरचना'],
  next_s: ['Next structure', 'Structure suivante', 'Estructura siguiente', 'Próxima estrutura', 'Nächste Struktur', 'التركيب التالي', '下一个结构', '次の構造', '다음 구조', 'अगली संरचना'],
  au_signin: ['Sign in', 'Se connecter', 'Iniciar sesión', 'Entrar', 'Anmelden', 'تسجيل الدخول', '登录', 'ログイン', '로그인', 'साइन इन'],
  au_register: ['Create account', 'Créer un compte', 'Crear cuenta', 'Criar conta', 'Konto erstellen', 'إنشاء حساب', '注册', 'アカウント作成', '계정 만들기', 'खाता बनाएँ'],
  au_create: ['Create account', 'Créer le compte', 'Crear cuenta', 'Criar conta', 'Konto erstellen', 'أنشئ الحساب', '创建账户', '作成', '계정 만들기', 'खाता बनाएँ'],
  au_have: ['Already have an account? Sign in', 'Déjà inscrit ? Se connecter', '¿Ya tienes cuenta? Inicia sesión', 'Já tem conta? Entrar', 'Schon registriert? Anmelden', 'لديك حساب؟ سجّل الدخول', '已有账户？登录', 'アカウントをお持ちの方はログイン', '계정이 있나요? 로그인', 'खाता है? साइन इन करें'],
  au_new: ['New here? Create an account', 'Nouveau ? Créer un compte', '¿Nuevo? Crea una cuenta', 'Novo aqui? Crie uma conta', 'Neu hier? Konto erstellen', 'جديد؟ أنشئ حساباً', '新用户？注册账户', '初めての方はアカウント作成', '처음이세요? 계정 만들기', 'नए हैं? खाता बनाएँ'],
  au_google: ['Continue with Google', 'Continuer avec Google', 'Continuar con Google', 'Continuar com Google', 'Weiter mit Google', 'المتابعة بحساب Google', '使用 Google 继续', 'Google で続行', 'Google로 계속', 'Google के साथ जारी रखें'],
  au_or: ['or', 'ou', 'o', 'ou', 'oder', 'أو', '或', 'または', '또는', 'या'],
  au_name: ['Name', 'Nom', 'Nombre', 'Nome', 'Name', 'الاسم', '姓名', '名前', '이름', 'नाम'],
  au_email: ['Email', 'E-mail', 'Correo', 'E-mail', 'E-Mail', 'البريد الإلكتروني', '电子邮件', 'メール', '이메일', 'ईमेल'],
  au_pass: ['Password (at least 6 characters)', 'Mot de passe (6 caractères min.)', 'Contraseña (mín. 6 caracteres)', 'Senha (mín. 6 caracteres)', 'Passwort (mind. 6 Zeichen)', 'كلمة المرور (6 أحرف على الأقل)', '密码（至少 6 位）', 'パスワード（6文字以上）', '비밀번호(6자 이상)', 'पासवर्ड (कम से कम 6 अक्षर)'],
  au_forgot: ['Forgot password?', 'Mot de passe oublié ?', '¿Olvidaste la contraseña?', 'Esqueceu a senha?', 'Passwort vergessen?', 'نسيت كلمة المرور؟', '忘记密码？', 'パスワードを忘れた', '비밀번호를 잊으셨나요?', 'पासवर्ड भूल गए?'],
  au_signout: ['Sign out', 'Se déconnecter', 'Cerrar sesión', 'Sair', 'Abmelden', 'تسجيل الخروج', '退出', 'ログアウト', '로그아웃', 'साइन आउट'],
  au_bad: ['Wrong email or password.', 'E-mail ou mot de passe incorrect.', 'Correo o contraseña incorrectos.', 'E-mail ou senha incorretos.', 'E-Mail oder Passwort falsch.', 'البريد أو كلمة المرور غير صحيحة.', '邮箱或密码错误。', 'メールまたはパスワードが違います。', '이메일 또는 비밀번호가 틀렸습니다.', 'ईमेल या पासवर्ड गलत है।'],
  au_exists: ['This email already has an account. Sign in instead.', 'Cet e-mail a déjà un compte. Connectez-vous.', 'Este correo ya tiene cuenta. Inicia sesión.', 'Este e-mail já tem conta. Entre.', 'Für diese E-Mail gibt es schon ein Konto.', 'هذا البريد له حساب بالفعل. سجّل الدخول.', '该邮箱已注册，请直接登录。', 'このメールは登録済みです。ログインしてください。', '이미 가입된 이메일입니다. 로그인하세요.', 'इस ईमेल का खाता पहले से है। साइन इन करें।'],
  au_weak: ['Password must have at least 6 characters.', 'Le mot de passe doit avoir au moins 6 caractères.', 'La contraseña debe tener al menos 6 caracteres.', 'A senha deve ter pelo menos 6 caracteres.', 'Das Passwort braucht mindestens 6 Zeichen.', 'يجب أن تكون كلمة المرور 6 أحرف على الأقل.', '密码至少需要 6 位。', 'パスワードは6文字以上必要です。', '비밀번호는 6자 이상이어야 합니다.', 'पासवर्ड कम से कम 6 अक्षरों का हो।'],
  au_bademail: ['Please enter a valid email.', 'Saisissez un e-mail valide.', 'Introduce un correo válido.', 'Digite um e-mail válido.', 'Bitte gültige E-Mail eingeben.', 'أدخل بريداً إلكترونياً صحيحاً.', '请输入有效邮箱。', '有効なメールを入力してください。', '올바른 이메일을 입력하세요.', 'मान्य ईमेल दर्ज करें।'],
  au_popup: ['The Google window was closed or blocked. Please try again.', 'La fenêtre Google a été fermée ou bloquée. Réessayez.', 'La ventana de Google se cerró o bloqueó. Inténtalo de nuevo.', 'A janela do Google foi fechada ou bloqueada. Tente de novo.', 'Das Google-Fenster wurde geschlossen oder blockiert.', 'أُغلقت نافذة Google أو حُجبت. حاول مرة أخرى.', 'Google 窗口被关闭或拦截，请重试。', 'Google のウィンドウが閉じられたかブロックされました。', 'Google 창이 닫혔거나 차단되었습니다. 다시 시도하세요.', 'Google विंडो बंद या अवरुद्ध हुई। फिर प्रयास करें।'],
  au_fail: ['Something went wrong. Please try again.', 'Une erreur est survenue. Réessayez.', 'Algo salió mal. Inténtalo de nuevo.', 'Algo deu errado. Tente de novo.', 'Etwas ist schiefgelaufen. Bitte erneut versuchen.', 'حدث خطأ. حاول مرة أخرى.', '出错了，请重试。', 'エラーが発生しました。もう一度お試しください。', '문제가 발생했습니다. 다시 시도하세요.', 'कुछ गलत हुआ। फिर प्रयास करें।'],
  au_need_email: ['Type your email first.', 'Saisissez d\'abord votre e-mail.', 'Escribe primero tu correo.', 'Digite primeiro seu e-mail.', 'Bitte zuerst E-Mail eingeben.', 'اكتب بريدك الإلكتروني أولاً.', '请先输入邮箱。', '先にメールを入力してください。', '먼저 이메일을 입력하세요.', 'पहले अपना ईमेल लिखें।'],
  au_reset_sent: ['A reset link was sent to your email.', 'Un lien de réinitialisation a été envoyé.', 'Te enviamos un enlace para restablecerla.', 'Enviamos um link de redefinição.', 'Ein Link zum Zurücksetzen wurde gesendet.', 'أرسلنا رابط إعادة التعيين إلى بريدك.', '重置链接已发送到你的邮箱。', 'リセット用リンクを送信しました。', '재설정 링크를 보냈습니다.', 'रीसेट लिंक आपके ईमेल पर भेजा गया।'],
  au_note: ['Free account. We store only your name and email.', 'Compte gratuit. Seuls votre nom et votre e-mail sont conservés.', 'Cuenta gratuita. Solo guardamos tu nombre y correo.', 'Conta gratuita. Guardamos apenas seu nome e e-mail.', 'Kostenloses Konto. Gespeichert werden nur Name und E-Mail.', 'حساب مجاني. نحفظ اسمك وبريدك فقط.', '免费账户，仅保存你的姓名和邮箱。', '無料アカウント。保存するのは名前とメールのみです。', '무료 계정. 이름과 이메일만 저장합니다.', 'निःशुल्क खाता। केवल आपका नाम और ईमेल सहेजा जाता है।'],
  st_views: ['Page views', 'Pages vues', 'Visitas', 'Visualizações', 'Seitenaufrufe', 'مرات المشاهدة', '浏览次数', '閲覧数', '조회수', 'पृष्ठ दृश्य'],
  st_visitors: ['Visitors', 'Visiteurs', 'Visitantes', 'Visitantes', 'Besucher', 'الزوار', '访客', '訪問者', '방문자', 'आगंतुक'],
  st_users: ['Registered users', 'Inscrits', 'Usuarios registrados', 'Usuários registrados', 'Registrierte Nutzer', 'المستخدمون المسجلون', '注册用户', '登録ユーザー', '가입자', 'पंजीकृत उपयोगकर्ता'],
  offline: ['Offline app', 'Appli hors ligne', 'App sin conexión', 'App offline', 'Offline-App', 'نسخة بدون إنترنت', '离线版', 'オフライン版', '오프라인 앱', 'ऑफ़लाइन ऐप'],
  loading: ['Loading…', 'Chargement…', 'Cargando…', 'Carregando…', 'Wird geladen…', 'جارٍ التحميل…', '加载中…', '読み込み中…', '불러오는 중…', 'लोड हो रहा है…'],
  loading_x: ['Loading {a} ({b} MB)…', 'Chargement : {a} ({b} Mo)…', 'Cargando {a} ({b} MB)…', 'Carregando {a} ({b} MB)…', '{a} wird geladen ({b} MB)…', 'تحميل {a} ({b} ميجابايت)…', '正在加载{a}（{b} MB）…', '{a}を読み込み中（{b} MB）…', '{a} 불러오는 중({b} MB)…', '{a} लोड हो रहा है ({b} MB)…'],
  theme: ['Light / dark', 'Clair / sombre', 'Claro / oscuro', 'Claro / escuro', 'Hell / dunkel', 'فاتح / داكن', '浅色 / 深色', 'ライト / ダーク', '밝게 / 어둡게', 'हल्का / गहरा'],
  language: ['Language', 'Langue', 'Idioma', 'Idioma', 'Sprache', 'اللغة', '语言', '言語', '언어', 'भाषा'],
  panel: ['Panel', 'Panneau', 'Panel', 'Painel', 'Seitenleiste', 'اللوحة', '面板', 'パネル', '패널', 'पैनल'],
  names_note: ['Structure names: English (Terminologia Anatomica). Latin, French, Spanish and Portuguese names come from TA2 where a match exists.', 'Noms des structures : TA2 en français lorsqu\'une correspondance existe, sinon en anglais.', 'Nombres de estructuras: TA2 en español cuando existe correspondencia; si no, en inglés.', 'Nomes das estruturas: TA2 em português quando há correspondência; caso contrário, em inglês.', 'Strukturnamen bleiben Englisch (Terminologia Anatomica); der lateinische TA-Name steht im Infofeld.', 'أسماء التراكيب بالإنجليزية (المصطلحات التشريحية الدولية)، والاسم اللاتيني يظهر في بطاقة المعلومات.', '结构名称为英文（国际解剖学术语），拉丁名显示在信息面板中。', '構造名は英語（国際解剖学用語）で、ラテン名は情報パネルに表示されます。', '구조 이름은 영어(국제해부학용어)이며, 라틴어 이름은 정보 패널에 표시됩니다.', 'संरचनाओं के नाम अंग्रेज़ी में (अंतरराष्ट्रीय शरीर-रचना शब्दावली) हैं; लैटिन नाम सूचना पैनल में दिखता है।'],
};

let cur = 'en';
let NAMES = {};                       // English name -> [la, fr, es, pt, side]
const NAME_COL = { la: 0, fr: 1, es: 2, pt: 3 };
const SIDE_WORD = { la: ['dexter', 'sinister'], fr: ['droit', 'gauche'], es: ['derecho', 'izquierdo'], pt: ['direito', 'esquerdo'] };

function storeGet(k) { try { return localStorage.getItem(k); } catch { return null; } }
function storeSet(k, v) { try { localStorage.setItem(k, v); } catch { /* storage blocked */ } }

export function initialLang() {
  const saved = storeGet('atlas.lang'); if (saved && LANGS.some(l => l.id === saved)) return saved;
  const nav = (navigator.language || 'en').slice(0, 2).toLowerCase();
  return LANGS.some(l => l.id === nav) ? nav : 'en';
}
export const lang = () => cur;
export function setLangCode(id) { cur = id; storeSet('atlas.lang', id); }
export function t(key, a, b) {
  const row = D[key]; if (!row) return key;
  const i = ORDER.indexOf(cur === 'la' ? 'en' : cur);
  let s = row[i] || row[0];
  if (a !== undefined) s = s.replace('{a}', a);
  if (b !== undefined) s = s.replace('{b}', b);
  return s;
}
export async function loadNames(url) {
  try { const r = await fetch(url); if (r.ok) NAMES = await r.json(); } catch { NAMES = {}; }
}
export function latinOf(n) { const e = NAMES[n]; if (!e || !e[0]) return ''; return e[4] ? `${e[0]} (${SIDE_WORD.la[e[4] === 'r' ? 0 : 1]})` : e[0]; }
/* Display name of a structure in the current language (TA2 term when one exists, otherwise the English name). */
export function dn(n) {
  const c = NAME_COL[cur]; if (c === undefined) return n;
  const e = NAMES[n]; if (!e || !e[c]) return n;
  return e[4] ? `${e[c]} (${SIDE_WORD[cur][e[4] === 'r' ? 0 : 1]})` : e[c];
}
/* Every translated form of a name, for search in any language. */
export function allNames(n) { const e = NAMES[n]; return e ? e.slice(0, 4).filter(Boolean).join(' ') : ''; }

export function applyStatic(root = document) {
  const L = LANGS.find(l => l.id === cur);
  document.documentElement.lang = cur === 'la' ? 'la' : cur;
  document.documentElement.dir = L && L.rtl ? 'rtl' : 'ltr';
  for (const el of root.querySelectorAll('[data-i18n]')) el.textContent = t(el.dataset.i18n);
  for (const el of root.querySelectorAll('[data-i18n-ph]')) el.placeholder = t(el.dataset.i18nPh);
  for (const el of root.querySelectorAll('[data-i18n-title]')) { el.title = t(el.dataset.i18nTitle); el.setAttribute('aria-label', el.title); }
}
