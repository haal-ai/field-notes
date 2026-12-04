'use strict';
(() => {
  const button = document.getElementById('training-reader-theme');
  if (!button) return;
  let theme = 'system';
  try {
    const saved = localStorage.getItem('haal-theme');
    if (['system', 'dark', 'light'].includes(saved)) theme = saved;
  } catch {}
  const apply = () => {
    if (theme === 'system') document.documentElement.removeAttribute('data-theme');
    else document.documentElement.dataset.theme = theme;
    button.textContent = 'Thème : ' + {system: 'système', dark: 'sombre', light: 'clair'}[theme];
  };
  button.addEventListener('click', () => {
    theme = theme === 'system' ? 'dark' : theme === 'dark' ? 'light' : 'system';
    apply();
    try { localStorage.setItem('haal-theme', theme); } catch {}
  });
  apply();
})();
