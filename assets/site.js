// Mobile menu
const burger = document.querySelector('.burger');
const nav = document.querySelector('.nav');
if (burger) burger.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  burger.setAttribute('aria-expanded', open);
});

// Click-to-load embeds (YouTube, WebGL scenes): nothing heavy loads until the visitor asks for it
document.querySelectorAll('.play[data-src]').forEach(btn => {
  btn.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = btn.dataset.src;
    f.title = btn.getAttribute('aria-label') || 'Embedded content';
    f.allow = 'autoplay; fullscreen; xr-spatial-tracking; accelerometer; gyroscope';
    f.allowFullscreen = true;
    btn.replaceWith(f);
  });
});

// Lightbox: works for single galleries (.masonry) and grouped projects (.project with data-images)
const lb = document.createElement('div');
lb.className = 'lb';
lb.innerHTML = '<img alt=""><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button><button class="x" aria-label="Close">✕</button><div class="cap"></div>';
document.body.appendChild(lb);
const lbImg = lb.querySelector('img'), lbCap = lb.querySelector('.cap');
let list = [], idx = 0, title = '';
function show() {
  lbImg.src = list[idx];
  lbCap.textContent = (title ? title + ' · ' : '') + (idx + 1) + ' / ' + list.length;
  lb.querySelector('.prev').hidden = lb.querySelector('.next').hidden = list.length < 2;
}
function open(images, i, t) { list = images; idx = i; title = t || ''; show(); lb.classList.add('open'); document.body.style.overflow = 'hidden'; }
function close() { lb.classList.remove('open'); document.body.style.overflow = ''; lbImg.src = ''; }
function step(d) { idx = (idx + d + list.length) % list.length; show(); }
lb.querySelector('.x').onclick = close;
lb.querySelector('.prev').onclick = () => step(-1);
lb.querySelector('.next').onclick = () => step(1);
lb.addEventListener('click', e => { if (e.target === lb) close(); });
document.addEventListener('keydown', e => {
  if (!lb.classList.contains('open')) return;
  if (e.key === 'Escape') close();
  if (e.key === 'ArrowLeft') step(-1);
  if (e.key === 'ArrowRight') step(1);
});
let tx = null;
lb.addEventListener('touchstart', e => { tx = e.touches[0].clientX; }, { passive: true });
lb.addEventListener('touchend', e => { if (tx === null) return; const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 40) step(dx < 0 ? 1 : -1); tx = null; });

document.querySelectorAll('.masonry').forEach(g => {
  const links = [...g.querySelectorAll('a')];
  const imgs = links.map(a => a.href);
  links.forEach((a, i) => a.addEventListener('click', e => { e.preventDefault(); open(imgs, i); }));
});
document.querySelectorAll('.project[data-images]').forEach(p => {
  p.addEventListener('click', () => open(p.dataset.images.split(','), 0, p.dataset.title));
});

// Full-screen window for project videos and live 3D scenes ([data-demo] buttons)
const demoBtns = document.querySelectorAll('[data-demo]');
if (demoBtns.length) {
  const ru = document.documentElement.lang === 'ru';
  const demo = document.createElement('div');
  demo.className = 'demo';
  demo.setAttribute('role', 'dialog');
  demo.setAttribute('aria-modal', 'true');
  demo.innerHTML = '<div class="demo-bar"><span class="demo-title"></span><span class="demo-units"></span>' +
    '<a class="demo-ext" target="_blank" rel="noopener">' + (ru ? 'Открыть в новой вкладке ↗' : 'Open in a new tab ↗') + '</a>' +
    '<button class="demo-x" aria-label="' + (ru ? 'Закрыть' : 'Close') + '">✕</button></div><div class="demo-body"></div>';
  document.body.appendChild(demo);
  const dTitle = demo.querySelector('.demo-title'), dUnits = demo.querySelector('.demo-units'),
        dExt = demo.querySelector('.demo-ext'), dBody = demo.querySelector('.demo-body');
  let opener = null;
  function setFrame(src, title) {
    dBody.innerHTML = '';
    const f = document.createElement('iframe');
    f.src = src; f.title = title;
    f.allow = 'autoplay; fullscreen; xr-spatial-tracking; accelerometer; gyroscope';
    f.allowFullscreen = true;
    dBody.appendChild(f);
    dExt.href = src;
  }
  // Block / apartment switcher, e.g. data-units="a:29,b:19" with a URL ending in ?unit=001a
  function buildUnits(btn) {
    const blocks = btn.dataset.units.split(',').map(x => x.split(':'));
    let block = blocks[0][0], num = 1;
    const go = () => setFrame(btn.dataset.demo.replace(/unit=\w+/, 'unit=' + String(num).padStart(3, '0') + block), btn.dataset.title);
    function render() {
      const max = +blocks.find(b => b[0] === block)[1];
      num = Math.min(num, max);
      dUnits.innerHTML = '<span>' + (ru ? 'Блок' : 'Block') + '</span>' +
        blocks.map(b => '<button data-b="' + b[0] + '" aria-pressed="' + (b[0] === block) + '">' + b[0].toUpperCase() + '</button>').join('') +
        '<span>' + (ru ? 'Квартира' : 'Unit') + '</span><button data-step="-1" aria-label="' + (ru ? 'Предыдущая' : 'Previous') + '">‹</button><select aria-label="' + (ru ? 'Номер квартиры' : 'Unit number') + '">' +
        Array.from({ length: max }, (_, i) => '<option' + (i + 1 === num ? ' selected' : '') + '>' + (i + 1) + '</option>').join('') +
        '</select><button data-step="1" aria-label="' + (ru ? 'Следующая' : 'Next') + '">›</button>';
      dUnits.querySelectorAll('[data-b]').forEach(b => b.onclick = () => { block = b.dataset.b; render(); go(); });
      dUnits.querySelectorAll('[data-step]').forEach(b => b.onclick = () => { num = (num - 1 + +b.dataset.step + max) % max + 1; render(); go(); });
      dUnits.querySelector('select').onchange = ev => { num = +ev.target.value; go(); };
    }
    render();
  }
  function openDemo(btn) {
    opener = btn;
    demo.classList.toggle('video', btn.dataset.kind === 'video');
    demo.classList.toggle('has-units', !!btn.dataset.units);
    dTitle.textContent = btn.dataset.title;
    dExt.style.display = btn.dataset.kind === 'video' ? 'none' : '';
    dUnits.innerHTML = '';
    if (btn.dataset.units) buildUnits(btn);
    setFrame(btn.dataset.demo, btn.dataset.title);
    demo.classList.add('open');
    document.body.style.overflow = 'hidden';
    demo.querySelector('.demo-x').focus();
  }
  function closeDemo() {
    demo.classList.remove('open');
    dBody.innerHTML = '';
    document.body.style.overflow = '';
    if (opener) opener.focus();
  }
  demoBtns.forEach(b => b.addEventListener('click', () => openDemo(b)));
  demo.querySelector('.demo-x').onclick = closeDemo;
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && demo.classList.contains('open')) closeDemo(); });
}
