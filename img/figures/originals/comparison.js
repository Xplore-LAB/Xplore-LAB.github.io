// Progressive enhancement. The ordinary image and download links also work offline.
(() => {
  const pairs = document.querySelectorAll('.paper-compare');
  // Local files are already unpacked. A file: browser may ignore download.
  if (location.protocol === 'file:') {
    document.querySelectorAll('.paper-provenance a[download]').forEach(link => {
      link.removeAttribute('download');
      link.target = '_blank';
      link.rel = 'noopener';
      if (link.classList.contains('redraw-download')) link.textContent = '打开重绘 SVG';
    });
  }
  if (!pairs.length || !window.HTMLDialogElement || !HTMLDialogElement.prototype.showModal) return;

  const dialog = document.createElement('dialog');
  dialog.className = 'paper-viewer';
  dialog.setAttribute('aria-labelledby', 'paper-viewer-title');
  dialog.innerHTML = `
    <div class="bar">
      <strong id="paper-viewer-title"></strong>
      <button type="button" data-close autofocus>关闭</button>
    </div>
    <div class="viewport" role="region" aria-label="图稿对照，可滚动查看细节" tabindex="0">
      <div class="layers"><img alt="论文原图"><img alt="忠实重绘"></div>
    </div>
    <div class="controls">
      <button type="button" data-ratio="0">原图</button>
      <button type="button" data-ratio="50">叠加</button>
      <button type="button" data-ratio="100">重绘</button>
      <label class="mix">重绘占比<input type="range" min="0" max="100" step="1" value="50"><output></output></label>
      <button type="button" data-zoom>放大</button>
    </div>`;
  document.body.append(dialog);
  const viewport = dialog.querySelector('.viewport');
  const layers = dialog.querySelector('.layers');
  const [original, redraw] = layers.querySelectorAll('img');
  const slider = dialog.querySelector('input');
  const zoom = dialog.querySelector('[data-zoom]');
  const modes = dialog.querySelectorAll('[data-ratio]');
  let active;
  let enlarged = false;

  function mix(value) {
    slider.value = value;
    redraw.style.opacity = value / 100;
    dialog.querySelector('output').value = value + '%';
    modes.forEach(button => {
      const ratio = Number(button.dataset.ratio);
      const selected = ratio === 50 ? value > 0 && value < 100 : value === ratio;
      button.setAttribute('aria-pressed', String(selected));
    });
  }

  function fit() {
    if (!dialog.open || !active) return;
    const width = Number(active.getAttribute('width'));
    const height = Number(active.getAttribute('height'));
    const fitWidth = Math.min(viewport.clientWidth, viewport.clientHeight * width / height);
    layers.style.width = (enlarged ? Math.max(width, fitWidth * 2) : Math.floor(fitWidth)) + 'px';
    zoom.textContent = enlarged ? '适应' : '放大';
  }

  function show(pair, value) {
    const [left, right] = pair.querySelectorAll('img');
    active = left;
    // Keep the new canvas stable even if the full-size original is still decoding.
    original.width = Number(left.getAttribute('width'));
    original.height = Number(left.getAttribute('height'));
    original.src = left.src;
    redraw.src = right.src;
    dialog.querySelector('strong').textContent = pair.dataset.title;
    mix(value);
    enlarged = false;
    dialog.showModal();
    fit();
    viewport.scrollTo(0, 0);
  }

  pairs.forEach(pair => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = '叠加对照';
    button.setAttribute('aria-haspopup', 'dialog');
    button.setAttribute('aria-label', pair.dataset.title + ' 叠加对照');
    button.onclick = () => show(pair, 50);
    pair.parentElement.querySelector('.paper-provenance').prepend(button);
    pair.querySelectorAll('a').forEach((link, index) => {
      link.setAttribute('aria-haspopup', 'dialog');
      link.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button) return;
        event.preventDefault();
        show(pair, index === 0 ? 0 : 100);
      });
    });
  });

  slider.oninput = () => mix(slider.valueAsNumber);
  modes.forEach(button => { button.onclick = () => mix(Number(button.dataset.ratio)); });
  zoom.onclick = () => {
    enlarged = !enlarged;
    fit();
    viewport.scrollTo((viewport.scrollWidth - viewport.clientWidth) / 2,
                      (viewport.scrollHeight - viewport.clientHeight) / 2);
  };
  window.addEventListener('resize', fit);
  dialog.querySelector('[data-close]').onclick = () => dialog.close();
  dialog.addEventListener('close', () => { active = null; });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  });
})();
