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

// When the visitor last pressed or released something on this page itself (not inside an embedded scene)
let lastOwnAction = 0;
['pointerdown', 'pointerup', 'mousedown', 'touchend', 'keydown'].forEach(n =>
  document.addEventListener(n, () => { lastOwnAction = Date.now(); }, true));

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
  // A tip over the scene ("swipe to rotate"): shown as soon as the scene starts, fades out when the visitor
  // first acts inside the scene. It never catches clicks itself.
  // The scene is another site's frame, so its clicks and swipes are invisible to this page. What the page can
  // see is the browser's "user activation": it switches on when someone presses the mouse (or lifts a finger
  // after a swipe) inside the frame. Activation caused by this page's own clicks is told apart by time.
  let hinted = false;
  function hint(f) {
    if (!d.hintTouch || hinted) return;
    const touch = window.matchMedia('(hover: none), (pointer: coarse)').matches;
    const h = document.createElement('div');
    h.className = 'hint';
    h.innerHTML = '<svg viewBox="0 0 56 24" aria-hidden="true"><path d="M9 6 3 12l6 6M47 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="28" cy="12" r="6"/></svg><span></span>';
    h.querySelector('span').textContent = touch ? d.hintTouch : d.hintMouse;
    media.appendChild(h);
    const ua = navigator.userActivation;
    let timer, was = ua ? ua.isActive : false;
    const hide = () => { hinted = true; clearTimeout(timer); clearInterval(watch); h.classList.remove('on'); setTimeout(() => h.remove(), 1000); };
    const watch = setInterval(() => {
      if (!f.isConnected) return hide();
      if (document.activeElement === f) return hide();           // focus moved into the scene
      if (!ua) return;
      const active = ua.isActive, sinceOwn = Date.now() - lastOwnAction;
      // active with no recent action on this page, or freshly switched on with nothing done here: it came from the scene
      if (h.classList.contains('on') && active && (sinceOwn > 5300 || (!was && sinceOwn > 400))) return hide();
      was = active;
    }, 120);
    const show = () => {
      const io = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return;
        io.disconnect();
        if (hinted) return;
        h.classList.add('on');
        timer = setTimeout(hide, ua ? 14000 : 6000);  // if nothing is ever touched, do not stay forever
      }, { threshold: 0.2 });
      io.observe(media);
    };
    f.addEventListener('load', show, { once: true });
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
