// The content security policy blocks inline handlers, so the error box's Reload button is wired here.
document.addEventListener('click', (e) => { if (e.target.closest('#fatal button')) location.reload(); });
