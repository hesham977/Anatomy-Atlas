/* Runs before the first picture: sets the language and its direction, so that the page does not jump when the texts arrive (cumulative layout shift). app.js takes the class away; without it, it goes after four seconds. */
(function () {
  // the full view is the start; a student view saved by itself in ui111 is cleared once, a view chosen by the visitor is kept (display.js)
  try { var w = localStorage.getItem('atlas.display'), o = w ? JSON.parse(w) : {}; if (!localStorage.getItem('atlas.fullview')) { if (o.mode === 'simple') { o.mode = ''; localStorage.setItem('atlas.display', JSON.stringify(o)); } localStorage.setItem('atlas.fullview', '1'); } if (o.mode) document.documentElement.dataset.way = o.mode; } catch (x) { /* storage blocked */ }
  // the atlas opens with the whole body in 3D: an older choice to open with the page of regions is cleared once; a new choice is kept (home.js)
  try { if (!localStorage.getItem('atlas.body3d')) { localStorage.removeItem('atlas.start'); localStorage.setItem('atlas.body3d', '1'); } } catch (z) { /* storage blocked */ }
  var l = ''; try { l = localStorage.getItem('atlas.lang') || ''; } catch (e) { /* storage blocked */ }
  l = l || (navigator.language || 'en').slice(0, 2).toLowerCase();
  if (l === 'en' || !/^(fr|es|pt|de|ar|zh|ja|ko|hi|it|tr|vi|la)$/.test(l)) return;
  var d = document.documentElement; d.lang = l; if (l === 'ar') d.dir = 'rtl'; d.classList.add('wait'); setTimeout(function () { d.classList.remove('wait'); }, 4000);
})();
