(() => {
  const button = document.getElementById('post-language');
  const body = document.getElementById('post-body');
  const original = document.getElementById('post-original');
  if (!button || !body || !original) return;
  const contents = {
    en: document.createDocumentFragment(),
    'zh-CN': original.content.cloneNode(true)
  };

  function showLanguage(language) {
    if (language === body.lang) return;
    contents[body.lang].append(...body.childNodes);
    body.replaceChildren(contents[language]);
    body.lang = language;
    const showingOriginal = language === 'zh-CN';
    button.textContent = showingOriginal ? 'Read in English' : '查看中文原文';
    button.lang = showingOriginal ? 'en' : 'zh-CN';
    button.dataset.setSiteLanguage = button.lang;
    if (typeof generateCatalog === 'function') generateCatalog();
  }

  showLanguage(document.documentElement.lang);
  button.hidden = false;
  document.addEventListener('site-language-change', event => showLanguage(event.detail));
})();
