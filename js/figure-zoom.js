// Inspect an individual figure without leaving the current case. Ordinary links work without JS.
(() => {
  if (!window.HTMLDialogElement?.prototype.showModal) return;
  const dialog = document.createElement('dialog');
  dialog.className = 'art-dialog';
  dialog.setAttribute('aria-labelledby', 'art-dialog-title');
  dialog.innerHTML = '<header><strong id="art-dialog-title"></strong><button type="button" autofocus>关闭</button></header>' +
    '<div class="art-window" tabindex="0" role="region" aria-label="放大图稿，可滚动查看"></div>' +
    '<div class="art-tools"><button type="button" aria-label="缩小">−</button><output>100%</output>' +
    '<button type="button" aria-label="放大">＋</button><button type="button">适应窗口</button></div>';
  document.body.append(dialog);
  const pane = dialog.querySelector('.art-window');
  const [close, minus, plus, reset] = dialog.querySelectorAll('button');
  const out = dialog.querySelector('output');
  let ratio = 1;
  let scale = 1;
  function fit(next = scale) {
    if (!dialog.open) return;
    const art = pane.firstElementChild;
    const x = (pane.scrollLeft + pane.clientWidth / 2) / Math.max(1, pane.scrollWidth);
    const y = (pane.scrollTop + pane.clientHeight / 2) / Math.max(1, pane.scrollHeight);
    scale = Math.max(1, Math.min(next, 8));
    const w = Math.floor(Math.min(pane.clientWidth, pane.clientHeight * ratio) * scale);
    art.style.width = w + 'px';
    art.style.height = Math.floor(w / ratio) + 'px';
    pane.scrollTo(x * pane.scrollWidth - pane.clientWidth / 2, y * pane.scrollHeight - pane.clientHeight / 2);
    out.value = Math.round(scale * 100) + '%';
    minus.disabled = scale <= 1;
    plus.disabled = scale >= 8;
  }
  function show(source, caption) {
    const img = document.createElement('img');
    img.alt = caption;
    if (source.tagName === 'IMG') {
      ratio = source.naturalWidth / source.naturalHeight || 1;
      img.src = source.currentSrc || source.src;
      img.onload = () => { if (!img.isConnected) return; ratio = img.naturalWidth / img.naturalHeight || 1; fit(); };
    } else {
      // An independent SVG image keeps plot-local IDs and marker definitions isolated.
      const cloned = source.cloneNode(true);
      const box = source.viewBox.baseVal;
      const rect = source.getBoundingClientRect();
      const width = box.width || rect.width, height = box.height || rect.height;
      ratio = width / height;
      cloned.setAttribute('width', width);
      cloned.setAttribute('height', height);
      if (!box.width) cloned.setAttribute('viewBox', '0 0 ' + width + ' ' + height);
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(cloned));
    }
    dialog.querySelector('strong').textContent = caption;
    pane.replaceChildren(img);
    dialog.showModal();
    fit(1);
  }
  close.onclick = () => dialog.close();
  minus.onclick = () => fit(scale / 1.6);
  plus.onclick = () => fit(scale * 1.6);
  reset.onclick = () => fit(1);
  pane.ondblclick = () => fit(scale === 1 ? 2 : 1);
  dialog.addEventListener('close', () => pane.replaceChildren());
  dialog.addEventListener('click', e => {
    if (e.target !== dialog) return;
    const r = dialog.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dialog.close();
  });
  window.addEventListener('resize', () => fit());
  document.querySelectorAll('[data-enlarge]').forEach(a => {
    const image = a.querySelector('img');
    if (!image) return;
    a.setAttribute('aria-haspopup', 'dialog');
    a.setAttribute('aria-label', '放大查看' + image.alt);
  });
  document.addEventListener('click', e => {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    // The workbench replaces the chart and reference thumbnails on every palette change.
    const image = e.target.closest('[data-enlarge]')?.querySelector('img');
    const chart = e.target.closest('#bk-canvas svg, #pv-chart svg');
    if (image) {
      e.preventDefault();
      show(image, image.alt);
    } else if (chart) {
      show(chart, chart.getAttribute('aria-label') || document.getElementById('bk-title').textContent);
    }
  });
  const zoom = document.getElementById('bk-enlarge');
  if (zoom) {
    zoom.hidden = false;
    zoom.onclick = () => {
      const plot = document.querySelector('#bk-canvas .bk-fig.is-on svg, #bk-canvas > svg') ||
        document.querySelector('#bk-canvas svg');
      if (plot) show(plot, document.getElementById('bk-title').textContent);
    };
  }
})();
