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
