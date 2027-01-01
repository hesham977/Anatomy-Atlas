/* Without a connection: a message with the two ways to study offline, and the light version (lite.html) kept in the browser.
   Not used in the Windows app. (c) Prof. Hesham N. Mustafa */
const SHOP = 'https://heshamfire6.gumroad.com/l/lutry';
const W = {   // no connection | 3D offline is in the Windows version | open the light version
  en: ['No internet connection.', '3D models without internet are available in the Windows version.', 'Free light version: lectures and questions'],
  fr: ['Pas de connexion Internet.', 'Les modèles 3D hors ligne sont disponibles dans la version Windows.', 'Version légère gratuite : cours et questions'],
  es: ['Sin conexión a Internet.', 'Los modelos 3D sin conexión están disponibles en la versión para Windows.', 'Versión ligera gratuita: lecciones y preguntas'],
  pt: ['Sem ligação à Internet.', 'Os modelos 3D offline estão disponíveis na versão para Windows.', 'Versão leve gratuita: aulas e perguntas'],
  de: ['Keine Internetverbindung.', '3D-Modelle ohne Internet gibt es in der Windows-Version.', 'Kostenlose leichte Version: Vorlesungen und Fragen'],
  ar: ['لا يوجد اتصال بالإنترنت.', 'النماذج ثلاثية الأبعاد دون إنترنت متاحة في نسخة Windows.', 'النسخة الخفيفة المجانية: المحاضرات والأسئلة'],
  zh: ['没有网络连接。', 'Windows 版可离线使用 3D 模型。', '免费轻量版：讲义和题目'],
  ja: ['インターネットに接続されていません。', '3Dモデルのオフライン利用は Windows 版で可能です。', '無料の軽量版：講義と問題'],
  ko: ['인터넷에 연결되어 있지 않습니다.', '오프라인 3D 모델은 Windows 버전에서 사용할 수 있습니다.', '무료 라이트 버전: 강의와 문제'],
  hi: ['इंटरनेट कनेक्शन नहीं है।', 'बिना इंटरनेट के 3D मॉडल Windows संस्करण में उपलब्ध हैं।', 'मुफ़्त हल्का संस्करण: व्याख्यान और प्रश्न'],
  it: ['Nessuna connessione a Internet.', 'I modelli 3D offline sono disponibili nella versione per Windows.', 'Versione leggera gratuita: lezioni e domande'],
  tr: ['İnternet bağlantısı yok.', 'İnternetsiz 3B modeller Windows sürümünde mevcuttur.', 'Ücretsiz hafif sürüm: dersler ve sorular'],
  vi: ['Không có kết nối Internet.', 'Mô hình 3D ngoại tuyến có trong phiên bản Windows.', 'Bản nhẹ miễn phí: bài giảng và câu hỏi'],
};
if (/^https?:$/.test(location.protocol) && window.top === window.self) {
  const box = document.querySelector('#netMsg'), mk = (n, p = {}) => Object.assign(document.createElement(n), p);
  const note = mk('div', { id: 'offNote' }), head = mk('b'), win = mk('a', { href: SHOP, target: '_blank', rel: 'noopener' }), lite = mk('a', { href: 'lite.html' }), x = mk('button', { type: 'button', textContent: '×' });
  note.setAttribute('role', 'status'); note.append(head, win, lite, x); document.body.append(note);
  let closed = false; x.onclick = () => { closed = true; paint(); };
  const paint = () => {
    const w = W[document.documentElement.lang] || W.en, inBox = box && !box.hidden;      // the atlas already says that the connection was interrupted
    head.textContent = w[0]; win.textContent = w[1]; lite.textContent = w[2]; x.setAttribute('aria-label', 'Close');
    head.hidden = x.hidden = !!inBox; note.classList.toggle('in', !!inBox);
    const to = inBox ? box : document.body; if (note.parentNode !== to) to.append(note);
    note.hidden = !inBox && (navigator.onLine || closed);
  };
  addEventListener('online', () => { closed = false; paint(); }); addEventListener('offline', () => { closed = false; paint(); });
  if (box) new MutationObserver(paint).observe(box, { attributes: true, attributeFilter: ['hidden'] });
  new MutationObserver(paint).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  paint();
  // the app is for Windows: on a phone, a tablet or a Mac the Offline button opens the light version
  const b = document.querySelector('#offBtn'); if (b && !/Windows NT/.test(navigator.userAgent)) { b.href = 'lite.html'; b.removeAttribute('target'); }
  // kept for later once the atlas itself is quiet
  if ('serviceWorker' in navigator && !navigator.connection?.saveData) {
    const go = () => setTimeout(() => navigator.serviceWorker.register('sw.js').catch((e) => console.warn('offline', e.message)), 8000);
    if (document.readyState === 'complete') go(); else addEventListener('load', go, { once: true });
  }
}
