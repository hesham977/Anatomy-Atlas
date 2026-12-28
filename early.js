/* Runs before the first picture: sets the language and its direction, so that the page does not jump when the texts arrive (cumulative layout shift). app.js takes the class away; without it, it goes after four seconds. */
(function () {
  var l = ''; try { l = localStorage.getItem('atlas.lang') || ''; } catch (e) { /* storage blocked */ }
  l = l || (navigator.language || 'en').slice(0, 2).toLowerCase();
  if (l === 'en' || !/^(fr|es|pt|de|ar|zh|ja|ko|hi|it|tr|vi|la)$/.test(l)) return;
  var d = document.documentElement; d.lang = l; if (l === 'ar') d.dir = 'rtl'; d.classList.add('wait'); setTimeout(function () { d.classList.remove('wait'); }, 4000);
})();
