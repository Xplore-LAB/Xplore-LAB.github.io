(() => {
  'use strict';
  const root = document.querySelector('[data-site-nav]');
  if (!root) return;
  const page = document.documentElement;
  const nav = root.querySelector('nav');
  const brand = root.querySelector('.site-nav__brand');
  const toggle = root.querySelector('.site-nav__toggle');
  const label = root.querySelector('[data-nav-toggle-label]');
  const links = root.querySelector('.site-nav__links');
  const languageControl = root.querySelector('.site-nav__language');
  const languageButtons = languageControl ? [...languageControl.querySelectorAll('button')] : [];
  const storageKey = 'xplore-site-language';
  const defaultLanguage = root.lang || root.dataset.navLanguage || 'zh-CN';
  const fields = [...document.querySelectorAll('[data-en], [data-zh]')].map(element => {
    const attribute = element.dataset.languageAttribute;
    const original = attribute ? element.getAttribute(attribute) : element.textContent;
    return { element, attribute, en: element.dataset.en ?? original, zh: element.dataset.zh ?? original };
  });
  const groups = [...root.querySelectorAll('[data-nav-group]')];
  const mobile = window.matchMedia('(max-width: 900px)');
  const closeGroups = (except) => {
    groups.forEach(group => { if (group !== except) group.open = false; });
  };
  const updateToggleLabel = (expanded) => {
    const english = root.lang === 'en';
    if (english) {
      toggle.setAttribute('aria-label', expanded ? 'Collapse navigation' : 'Expand navigation');
      label.textContent = expanded ? 'Close' : 'Menu';
    } else {
      toggle.setAttribute('aria-label', expanded ? '收起导航' : '展开导航');
      label.textContent = expanded ? '收起' : '菜单';
    }
  };
  const setExpanded = (expanded) => {
    toggle.setAttribute('aria-expanded', String(expanded));
    updateToggleLabel(expanded);
    links.hidden = mobile.matches && !expanded;
    if (!expanded) closeGroups();
  };
  const updateCurrent = () => {
    const current = new URL(window.location.href);
    const pathname = current.pathname.replace(/index\.html$/, '');
    groups.forEach(group => group.removeAttribute('data-current'));
    root.querySelectorAll('a[aria-current]').forEach(link => link.removeAttribute('aria-current'));
    root.querySelectorAll('a[href]').forEach(link => {
      const url = new URL(link.href, current);
      if (url.origin !== current.origin || url.pathname !== pathname) return;
      const group = link.closest('[data-nav-group]');
      if (group) group.setAttribute('data-current', 'true');
      if ((url.hash && url.hash === current.hash) || (!url.hash && !current.hash)) {
        link.setAttribute('aria-current', url.hash ? 'location' : 'page');
      }
    });
    if (root.dataset.pageLayout === 'post') {
      const writing = root.querySelector('[data-nav-group="writing"]');
      if (writing) writing.setAttribute('data-current', 'true');
    }
  };
  const savedLanguage = () => {
    try {
      const value = localStorage.getItem(storageKey);
      if (value === 'en' || value === 'zh-CN') return value;
    } catch { /* The controls work for this page with storage disabled. */ }
    return defaultLanguage;
  };
  const applyLanguage = (language) => {
    const english = language === 'en';
    const key = english ? 'en' : 'zh';
    root.lang = language;
    if (page.hasAttribute('data-bilingual')) page.lang = language;
    fields.forEach(({ element, attribute, [key]: value }) => {
      if (attribute) element.setAttribute(attribute, value);
      else element.textContent = value;
      const contentLanguage = element.dataset[key + 'Lang'];
      if (contentLanguage) element.lang = contentLanguage;
    });
    nav.setAttribute('aria-label', english ? 'Main navigation' : '站点主导航');
    brand.setAttribute('aria-label', `${brand.textContent} ${english ? 'Home' : '首页'}`);
    if (languageControl) languageControl.setAttribute('aria-label', english ? 'Site language' : '网站语言');
    languageButtons.forEach(button => {
      button.setAttribute('aria-pressed', String(button.dataset.setSiteLanguage === language));
    });
    updateToggleLabel(toggle.getAttribute('aria-expanded') === 'true');
    document.dispatchEvent(new CustomEvent('site-language-change', { detail: language }));
  };
  root.dataset.enhanced = 'true';
  applyLanguage(savedLanguage());
  if (languageControl) languageControl.hidden = false;
  setExpanded(false);
  updateCurrent();
  document.addEventListener('click', event => {
    const button = event.target.closest('button[data-set-site-language]');
    if (!button) return;
    const language = button.dataset.setSiteLanguage;
    if (language !== 'en' && language !== 'zh-CN') return;
    try { localStorage.setItem(storageKey, language); } catch { /* Storage is optional. */ }
    if (root.lang !== language) applyLanguage(language);
  });
  window.addEventListener('pageshow', event => {
    if (!event.persisted) return;
    const language = savedLanguage();
    if (root.lang !== language) applyLanguage(language);
  });
  toggle.addEventListener('click', () => {
    const expanded = toggle.getAttribute('aria-expanded') !== 'true';
    setExpanded(expanded);
    if (expanded) links.querySelector('a, summary')?.focus({ preventScroll: true });
  });
  groups.forEach(group => {
    const summary = group.querySelector('summary');
    group.addEventListener('toggle', () => {
      summary.setAttribute('aria-expanded', String(group.open));
      if (group.open) closeGroups(group);
    });
  });
  root.addEventListener('click', event => {
    if (event.target.closest('a[href]')) setExpanded(false);
  });
  document.addEventListener('click', event => {
    if (!root.contains(event.target)) setExpanded(false);
  });
  document.addEventListener('focusin', event => {
    if (!root.contains(event.target)) setExpanded(false);
  });
  root.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const openGroup = groups.find(group => group.open);
    if (openGroup) {
      openGroup.open = false;
      openGroup.querySelector('summary').focus();
    } else if (mobile.matches && toggle.getAttribute('aria-expanded') === 'true') {
      setExpanded(false);
      toggle.focus();
    }
    event.preventDefault();
  });
  mobile.addEventListener('change', () => setExpanded(false));
  window.addEventListener('hashchange', updateCurrent);
})();
