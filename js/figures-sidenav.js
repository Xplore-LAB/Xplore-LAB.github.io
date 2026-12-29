// One collection of ordinary HTML figures serves both the reader and the thumbnail index.
// With JavaScript disabled the group links, original details and files remain available.
(() => {
  'use strict';
  const atlas = document.querySelector('.atlas[data-start]');
  if (!atlas) return;

  const find = (s, parent = atlas) => parent.querySelector(s);
  const list = (s, parent = atlas) => [...parent.querySelectorAll(s)];
  const element = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  };
  const button = (label, className, action) => {
    const b = element('button', className, label);
    b.type = 'button';
    b.addEventListener('click', action);
    return b;
  };
  const norm = s => s.toLowerCase().normalize('NFKC').replace(/[\s·_–—-]/g, '');
  const groups = list('[data-collection]');
  const cards = list('details.fig-card[data-name]');
  if (!cards.length) return;

  const work = find('.atlas-items');
  const pipeline = atlas.hasAttribute('data-pipeline');
  const toolbar = element('div', 'atlas-toolbar');
  const filters = element('nav', 'atlas-filters');
  filters.setAttribute('aria-label', pipeline ? '按构图方式筛选' : '按用途筛选');
  const search = element('label', 'atlas-search');
  search.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="6.7"/><path d="m15 15 6 6"/></svg><input type="search" autocomplete="off">';
  const input = find('input', search);
  input.placeholder = atlas.dataset.hint;
  input.setAttribute('aria-label', input.placeholder);
  const mobileFilter = element('select', 'atlas-select');
  mobileFilter.setAttribute('aria-label', filters.getAttribute('aria-label'));
  toolbar.append(filters, mobileFilter, search);
  const layout = element('div', 'atlas-layout');
  const rail = element('aside', 'atlas-rail');
  rail.setAttribute('aria-label', '图例导航');
  const summary = element('div', 'rail-bar');
  const listTitle = element('strong', '', '浏览图例');
  const status = element('span', 'rail-count');
  status.setAttribute('role', 'status');
  status.setAttribute('aria-atomic', 'true');
  const thumbnails = element('div', 'thumbnails');
  const mobileNav = element('div', 'mobile-controls');
  const readerHead = element('div', 'reader-header');
  const title = element('h2', 'reader-title');
  title.tabIndex = -1;
  const subtitle = element('p', 'reader-topic');
  const heading = element('div', 'reader-name');
  heading.append(title, subtitle);
  const pager = element('div', 'reader-pager');
  const arrow = (step, name) => {
    const b = button('', '', () => stepTo(step));
    b.setAttribute('aria-label', name);
    b.title = name;
    b.innerHTML = '<svg width="18" height="18" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.65" aria-hidden="true"><path d="'
      + (step < 0 ? 'm12 4-6 6 6 6' : 'm8 4 6 6-6 6') + '"/></svg>';
    return b;
  };
  const prev = arrow(-1, '上一张');
  const next = arrow(1, '下一张');
  const position = element('span', 'reader-count');
  pager.append(prev, position, next);
  const views = [];
  function viewSwitch(where) {
    const v = button('', 'view-toggle', () => {
      wall = !wall;
      render();
      saveView();
      if (wall) revealTop();
      else focusCard();
    });
    views.push(v);
    where.append(v);
  }
  viewSwitch(mobileNav);
  viewSwitch(summary);
  summary.prepend(listTitle, status);
  rail.append(summary, thumbnails);
  const headRight = element('div', 'reader-actions');
  headRight.append(mobileNav, pager);
  readerHead.append(heading, headRight);
  work.prepend(readerHead);
  const blank = element('div', 'empty-results');
  blank.append(element('h2', '', '没有匹配的图例'), element('p', '', '换个关键词，或清除当前筛选。'),
    button('显示全部', 'reset-filters', () => { input.value = ''; chooseGroup(null); input.focus(); }));
  blank.hidden = true;
  atlas.prepend(toolbar);
  atlas.append(layout, blank);
  layout.append(work, rail);

  const aliases = { 'c-p1':'RLHF 人类反馈 PPO', 'c-p2':'注意力 迁移学习 BERT NLP',
    'c-p3':'多头注意力 attention', 'c-p5':'diffusion 去噪 扩散模型', 'c-p6':'ViT 视觉',
    'c-p7':'GPT3 曲线', 'c-p8':'RLHF PPO', 'c-p9':'专家 MoE', 'c-p10':'CoT 思维链 推理' };
  const links = new Map();
  const lookup = new Map();
  const groupOf = c => c.closest('[data-collection]');
  const home = cards.find(c => c.id === atlas.dataset.start) || cards[0];
  // Keep the opening example first in the pager without renumbering published links.
  if (home !== cards[0]) cards.unshift(cards.splice(cards.indexOf(home), 1)[0]);
  const byId = new Map(cards.map(c => [c.id, c]));
  // Connect distinct treatments of the same method; each description states what changes.
  const related = {
    'c-p1': [['/pipeline/#pipeline-instructgpt', '三栏如何对齐'], ['#advanced-alignment-expanded', '奖励与策略怎样更新']],
    'c-p2': [['#c-p3', '对照 Transformer 编码器']],
    'c-p3': [['#advanced-transformer-expanded', '追踪 Q、K、V'], ['#c-02', '层堆叠的 Python 模板']],
    'c-p4': [['/pipeline/#pipeline-clip', '双路构图分析'], ['#advanced-clip-expanded', '图文相似度矩阵']],
    'c-p8': [['/pipeline/#pipeline-dpo', '如何画并列对照'], ['#advanced-alignment-expanded', '对比两种参数更新']],
    'c-p9': [['#advanced-switch-expanded', '逐词元查看专家选择']],
    'c-02': [['#c-p3', 'Transformer 原图与重绘'], ['#advanced-transformer-expanded', '编码器与解码器详图']],
    'advanced-transformer-expanded': [['#c-02', '层堆叠的 Python 模板']],
    'advanced-alignment-expanded': [['#c-p1', 'InstructGPT 原图']],
    'advanced-industrial-agent': [['#paper-industrial-agent-full', '系统总览'], ['#paper-experience-validity-detail', '经验适用性判断']],
    'paper-industrial-agent-full': [['#paper-experience-validity-detail', '查看经验门控细节'], ['#advanced-industrial-agent', '查看闭环中的反馈路径']],
    'paper-experience-validity-detail': [['#paper-industrial-agent-full', '回到系统总览']],
  };
  const categoryButtons = new Map();
  let current = home;
  let category = null;
  let visible = cards;
  let wall = false;
  let paperMode = 'redraw';

  for (const g of [null, ...groups]) {
    const label = g ? g.dataset.collection : '全部';
    const count = g ? list('details.fig-card[data-name]', g).length : cards.length;
    const b = button(label, '', () => chooseGroup(g));
    b.append(element('span', 'count', String(count)));
    filters.append(b);
    categoryButtons.set(g, b);
    mobileFilter.add(new Option(label + ' ' + count, g ? g.id : ''));
  }
  mobileFilter.onchange = () => chooseGroup(groups.find(g => g.id === mobileFilter.value) || null);

  function paperControls(c, pair) {
    const controls = element('div', 'media-controls');
    const modes = element('div', 'media-modes');
    modes.setAttribute('role', 'group');
    modes.setAttribute('aria-label', '查看原图或重绘');
    for (const [key, name] of [['redraw','忠实重绘'],['original','论文原图'],['both','并排']]) {
      const b = button(name, '', () => { paperMode = key; showMode(c); saveView(); });
      b.dataset.mode = key;
      modes.append(b);
    }
    controls.append(modes);
    const overlay = find('.paper-provenance button', c);
    if (overlay) controls.append(overlay);
    pair.before(controls);
  }
  function showMode(c) {
    c.dataset.mode = paperMode;
    list('.media-modes button', c).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === paperMode)));
  }
  // Place group downloads after the active example in both reading and tab order.
  for (const g of groups) {
    const extras = find('.group-resources', g);
    if (extras) g.append(extras);
  }
  for (const card of cards) {
    const {name, topic, tags} = card.dataset;
    const group = groupOf(card);
    const pair = find('.paper-compare', card);
    if (pair) {
      paperControls(card, pair);
      const notes = find('ol.tips', card);
      if (notes) {
        const recipe = element('details', 'recipe');
        notes.replaceWith(recipe);
        recipe.append(element('summary', '', '构图要点'), notes);
      }
    }
    if (related[card.id]) {
      const nav = element('nav', 'related-examples');
      nav.setAttribute('aria-label', '相关图例');
      for (const [href, label] of related[card.id]) {
        const link = element('a', '', label + ' →');
        link.href = href;
        nav.append(link);
      }
      find('.card-body', card).append(nav);
    }
    const preview = pair ? find('figure:last-child img', pair) : find('.artwork img', card);
    const entry = element('a', 'thumb-entry');
    entry.href = '#' + card.id;
    const mini = element('span', 'thumb-image');
    const im = element('img');
    im.alt = '';
    im.loading = 'lazy';
    im.decoding = 'async';
    im.src = preview.src;
    const frame = preview.closest('.paper-frame');
    if (frame) {
      const crop = frame.cloneNode(false);
      crop.style.setProperty('--ratio', frame.style.aspectRatio);
      crop.append(im);
      mini.append(crop);
    } else mini.append(im);
    const text = element('span', 'thumb-caption');
    const detail = element('span', '', topic);
    detail.prepend(element('small', 'thumb-group', group.dataset.collection + ' · '));
    text.append(element('strong','',name), detail);
    entry.append(mini, text);
    entry.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
      event.preventDefault();
      saveView();
      const wasWall = wall;
      wall = false;
      openCard(card);
      if (wasWall) focusCard();
    });
    thumbnails.append(entry);
    links.set(card, entry);
    const types = [];
    if (pair) types.push('忠实重绘 论文原图 叠加 对照');
    if (pipeline) types.push('论文原图 Pipeline');
    if (find('details.code', card)) types.push('Python Matplotlib 示例 模板 代码 源码');
    if (find('a[download][href*=".svg"]', card)) types.push('可编辑 矢量 SVG');
    if (find('a[download][href$=".csv"]', card)) types.push('模拟数据 CSV');
    lookup.set(card, norm([card.id, name, topic, tags || '', group.dataset.collection, ...types,
      aliases[card.id] || '', find('.why', card)?.textContent || ''].join(' ')));
  }

  // A deep link always refers to a case, never to its position in the current filter.
  function saveView() {
    const view = { hash: location.hash, id: current.id, category: category?.id,
      term: input.value, wall, paperMode, scroll: window.scrollY };
    history.replaceState({...history.state, atlas: view}, '');
  }
  function hashFor(node, replace = false) {
    const hash = node ? '#' + node.id : '#' + atlas.id;
    if (location.hash !== hash) history[replace ? 'replaceState' : 'pushState']({}, '', hash);
  }
  function revealTop() {
    const top = toolbar.getBoundingClientRect().top;
    const nav = document.querySelector('.site-nav');
    const offset = nav?.getBoundingClientRect().bottom || 0;
    if (top < offset - 2 || top > innerHeight * .54) toolbar.scrollIntoView({block:'start', behavior:'instant'});
  }
  function focusCard() {
    revealTop();
    title.focus({preventScroll:true});
  }
  function openCard(card) {
    if (!card) return;
    current = card;
    hashFor(card);
    saveView();
    render();
    revealTop();
  }
  function stepTo(step) {
    const i = visible.indexOf(current);
    if (visible.length > 1) openCard(visible[(i + step + visible.length) % visible.length]);
  }
  function chooseGroup(g) {
    category = g;
    input.value = '';
    current = g ? cards.find(c => groupOf(c) === g) : home;
    hashFor(g);
    saveView();
    thumbnails.scrollTop = 0;
    render();
    revealTop();
  }

  function render() {
    const terms = input.value.trim().split(/\s+/).map(norm).filter(Boolean);
    visible = cards.filter(c => (!category || groupOf(c) === category) && terms.every(t => lookup.get(c).includes(t)));
    if (visible.length && !visible.includes(current)) current = visible[0];
    const i = visible.indexOf(current);
    for (const [group, b] of categoryButtons) b.setAttribute('aria-pressed', String(group === category));
    mobileFilter.value = category?.id || '';
    const empty = visible.length === 0;
    blank.hidden = !empty;
    layout.hidden = empty;
    work.hidden = wall;
    atlas.classList.toggle('is-wall', wall);
    atlas.classList.toggle('show-groups', !category && (wall || terms.length > 0));
    for (const v of views) {
      v.innerHTML = '<svg width="16" height="16" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.45" aria-hidden="true">'
        + (wall ? '<rect x="2" y="3" width="14" height="12" rx="1.5"/><path d="M12 3V15"/>'
          : '<path d="M2 2h5v5H2zM11 2h5v5h-5zM2 11h5v5H2zM11 11h5v5h-5z"/>')
        + '</svg>' + (wall ? '单图阅读' : '缩略图');
    }
    status.textContent = visible.length + ' 张';
    listTitle.textContent = terms.length ? '搜索结果' : (category?.dataset.collection || '全部图例');
    position.textContent = (i+1) + ' / ' + visible.length;
    prev.disabled = next.disabled = visible.length < 2;
    const activeGroup = groupOf(current);
    for (const group of groups) group.hidden = group !== activeGroup;
    for (const card of cards) {
      const chosen = current === card;
      const entry = links.get(card);
      entry.hidden = !visible.includes(card);
      if (chosen) entry.setAttribute('aria-current', 'true');
      else entry.removeAttribute('aria-current');
      card.hidden = !chosen;
      card.open = chosen;
    }
    if (empty) return;
    title.textContent = current.dataset.name;
    subtitle.textContent = current.dataset.topic;
    if (find('.paper-compare', current)) showMode(current);
    const a = links.get(current);
    if (!wall && thumbnails.clientHeight) {
      const delta = a.getBoundingClientRect().top - thumbnails.getBoundingClientRect().top;
      if (delta < 0 || delta + a.offsetHeight > thumbnails.clientHeight) {
        thumbnails.scrollTop += delta - (thumbnails.clientHeight - a.offsetHeight) / 2;
      }
    }
  }
  function syncHash(first = false) {
    const key = location.hash.slice(1);
    const target = document.getElementById(key);
    const group = groups.find(g => g === target || (target && g.contains(target)));
    if (key && target && !group && target !== atlas) {
      if (first) render();
      for (let p = target; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true;
      requestAnimationFrame(() => target.scrollIntoView({block:'start'}));
      return;
    }
    const view = history.state?.atlas;
    if (view && view.hash === location.hash && byId.has(view.id)) {
      current = byId.get(view.id);
      category = groups.find(g => g.id === view.category) || null;
      input.value = view.term;
      wall = view.wall;
      paperMode = view.paperMode;
      render();
      if (wall) requestAnimationFrame(() => window.scrollTo(0, view.scroll));
      else if (key) requestAnimationFrame(() => revealTop());
      return;
    }
    const item = byId.get(key);
    input.value = '';
    category = group && !item ? group : null;
    current = item || (group ? cards.find(c => groupOf(c) === group) : home);
    wall = false;
    render();
    if (key) requestAnimationFrame(() => toolbar.scrollIntoView({block:'start'}));
  }
  input.addEventListener('input', () => {
    render();
    if (visible.length) { hashFor(current, true); saveView(); }
  });
  atlas.addEventListener('keydown', e => {
    if (wall || !visible.length || e.altKey || e.ctrlKey || e.metaKey ||
        e.target.closest('input,select,textarea,pre,[contenteditable]')) return;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      const wasList = thumbnails.contains(e.target);
      stepTo(e.key === 'ArrowRight' ? 1 : -1);
      if (wasList) links.get(current).focus({preventScroll:true});
      else if (!pager.contains(e.target)) title.focus({preventScroll:true});
    }
  });
  window.addEventListener('hashchange', () => syncHash());
  // A second click on an already-active anchor does not fire hashchange.
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href]');
    if (!link || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (link.pathname === location.pathname && link.origin === location.origin && link.hash &&
        link.hash === location.hash && document.getElementById(link.hash.slice(1))) {
      e.preventDefault();
      syncHash();
    }
  });
  atlas.classList.add('is-ready');
  syncHash(true);
})();
