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

// Project frames on the Interactive 3D page (.stage): a video or a live 3D scene plays in place,
// with a full-screen button and, where needed, a block / apartment switcher under the frame.
document.querySelectorAll('.stage').forEach(stage => {
  const ru = document.documentElement.lang === 'ru';
  const media = stage.querySelector('.media'), bar = stage.querySelector('.stage-bar'),
        unitsEl = stage.querySelector('.units'), fsBtn = stage.querySelector('.fs-btn');
  const card = stage.closest('.case'), swap = card && card.querySelector('.swap');
  const d = stage.dataset;
  let liveUrl = d.live;

  function frame(src) {
    media.innerHTML = '';
    const f = document.createElement('iframe');
    f.src = src; f.title = d.title;
    f.allow = 'autoplay; fullscreen; xr-spatial-tracking; accelerometer; gyroscope';
    f.allowFullscreen = true;
    media.appendChild(f);
  }
  function showLive() {
    frame(liveUrl);
    bar.hidden = false;
    stage.classList.add('is-live');
    if (swap) swap.textContent = swap.dataset.video;
  }
  function showVideo() {
    if (isFs()) toggleFs();
    frame(d.video);
    bar.hidden = true;
    stage.classList.remove('is-live');
    if (swap) swap.textContent = swap.dataset.live;
  }
  const poster = media.querySelector('.play');
  if (poster) poster.addEventListener('click', () => d.video ? showVideo() : showLive());
  if (swap) swap.addEventListener('click', () => stage.classList.contains('is-live') ? showVideo() : showLive());

  // Block / apartment switcher, e.g. data-units="a:29,b:19" with a scene URL ending in ?unit=001a
  if (d.units) {
    const blocks = d.units.split(',').map(x => x.split(':'));
    let block = blocks[0][0], num = 1;
    const go = () => { liveUrl = d.live.replace(/unit=\w+/, 'unit=' + String(num).padStart(3, '0') + block); frame(liveUrl); };
    (function render() {
      const max = +blocks.find(b => b[0] === block)[1];
      num = Math.min(num, max);
      unitsEl.innerHTML = '<span>' + (ru ? 'Блок' : 'Block') + '</span>' +
        blocks.map(b => '<button type="button" data-b="' + b[0] + '" aria-pressed="' + (b[0] === block) + '">' + b[0].toUpperCase() + '</button>').join('') +
        '<span>' + (ru ? 'Квартира' : 'Unit') + '</span><button type="button" data-step="-1" aria-label="' + (ru ? 'Предыдущая' : 'Previous') + '">‹</button>' +
        '<select aria-label="' + (ru ? 'Номер квартиры' : 'Unit number') + '">' +
        Array.from({ length: max }, (_, i) => '<option' + (i + 1 === num ? ' selected' : '') + '>' + (i + 1) + '</option>').join('') +
        '</select><button type="button" data-step="1" aria-label="' + (ru ? 'Следующая' : 'Next') + '">›</button>';
      unitsEl.querySelectorAll('[data-b]').forEach(b => b.onclick = () => { block = b.dataset.b; render(); go(); });
      unitsEl.querySelectorAll('[data-step]').forEach(b => b.onclick = () => { num = (num - 1 + +b.dataset.step + max) % max + 1; render(); go(); });
      unitsEl.querySelector('select').onchange = ev => { num = +ev.target.value; go(); };
    })();
  }

  // Full screen: the browser's own mode where it exists, otherwise the frame is stretched over the page (iPhone)
  function isFs() { return document.fullscreenElement === stage || stage.classList.contains('fs'); }
  function label() { fsBtn.querySelector('span').textContent = isFs() ? fsBtn.dataset.exit : fsBtn.dataset.enter; }
  function pseudo(on) { stage.classList.toggle('fs', on); document.body.style.overflow = on ? 'hidden' : ''; label(); }
  function toggleFs() {
    if (document.fullscreenElement === stage) document.exitFullscreen();
    else if (stage.classList.contains('fs')) pseudo(false);
    else if (stage.requestFullscreen) stage.requestFullscreen().catch(() => pseudo(true));
    else pseudo(true);
  }
  fsBtn.addEventListener('click', toggleFs);
  document.addEventListener('fullscreenchange', label);
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && stage.classList.contains('fs')) pseudo(false); });
});
