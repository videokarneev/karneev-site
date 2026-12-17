// Mobile menu
const burger = document.querySelector('.burger');
const nav = document.querySelector('.nav');
if (burger) burger.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  burger.setAttribute('aria-expanded', open);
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
    fit();
    if (src === liveUrl) hint(f);
  }
  // A tip over the scene ("swipe to rotate"): appears once the scene is on screen, goes away after a few
  // seconds or as soon as the visitor touches the scene. It never catches clicks itself.
  let hinted = false;
  function hint(f) {
    if (!d.hintTouch || hinted) return;
    const touch = window.matchMedia('(hover: none), (pointer: coarse)').matches;
    const h = document.createElement('div');
    h.className = 'hint';
    h.innerHTML = '<svg viewBox="0 0 56 24" aria-hidden="true"><path d="M9 6 3 12l6 6M47 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="28" cy="12" r="6"/></svg><span></span>';
    h.querySelector('span').textContent = touch ? d.hintTouch : d.hintMouse;
    media.appendChild(h);
    let timer;
    const hide = () => { hinted = true; clearTimeout(timer); clearInterval(watch); h.classList.remove('on'); setTimeout(() => h.remove(), 700); };
    // The scene is another site's frame, so what the visitor does inside it is not visible here.
    // Two signs are: focus moving into the frame (a tap) and the mouse pointer coming over it.
    const watch = setInterval(() => { if (document.activeElement === f) hide(); }, 250);
    f.addEventListener('mouseenter', () => { if (h.classList.contains('on')) { clearTimeout(timer); timer = setTimeout(hide, 1800); } });
    f.addEventListener('load', () => {
      const io = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return;
        io.disconnect();
        timer = setTimeout(() => { if (hinted) return; h.classList.add('on'); timer = setTimeout(hide, 6000); }, 2500);
      }, { threshold: 0.6 });
      io.observe(media);
    });
  }
  // Some scenes draw their content at a fixed pixel size and do not adapt to a small frame.
  // data-fit="WxH" is the smallest window such a scene needs: when the frame is smaller,
  // the scene is rendered at that size and scaled down to the frame.
  function fit() {
    const f = media.querySelector('iframe');
    if (!f) return;
    if (!d.fit || !stage.classList.contains('is-live')) { f.style.cssText = ''; return; }
    const [mw, mh] = d.fit.split('x').map(Number), w = media.clientWidth, h = media.clientHeight;
    const k = Math.min(w / mw, h / mh, 1);
    f.style.cssText = 'inset:auto;left:0;top:0;width:' + (w / k) + 'px;height:' + (h / k) + 'px;transform:scale(' + k + ');transform-origin:0 0';
  }
  if (d.fit && window.ResizeObserver) new ResizeObserver(fit).observe(media);
  function showLive() {
    stage.classList.add('is-live');
    frame(liveUrl);
    bar.hidden = false;
    if (swap) swap.textContent = swap.dataset.video;
  }
  function showVideo() {
    if (isFs()) toggleFs();
    stage.classList.remove('is-live');
    frame(d.video);
    bar.hidden = true;
    if (swap) swap.textContent = swap.dataset.live;
  }
  const poster = media.querySelector('.play');
  if (poster) poster.addEventListener('click', () => d.video ? showVideo() : showLive());
  if (swap) swap.addEventListener('click', () => stage.classList.contains('is-live') ? showVideo() : showLive());
  // A heavy scene: starts by itself on computers; on phones it waits for a tap on the poster
  if (d.auto === 'desktop' && window.matchMedia('(min-width: 821px)').matches) showLive();

  // Layout switcher: data-variants="001a,003b,..." gives numbered buttons that change ?unit= in the scene URL
  if (d.variants) {
    const list = d.variants.split(',');
    unitsEl.innerHTML = '<span>' + (ru ? 'Планировка' : 'Layout') + '</span>' +
      list.map((u, i) => '<button type="button" data-u="' + u + '" aria-pressed="' + (i === 0) + '">' + (i + 1) + '</button>').join('');
    unitsEl.querySelectorAll('button').forEach(b => b.onclick = () => {
      unitsEl.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
      liveUrl = d.live.replace(/unit=\w+/, 'unit=' + b.dataset.u);
      frame(liveUrl);
    });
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
