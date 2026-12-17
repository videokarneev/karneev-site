// Renders tools/cv/cv-en.html and cv-ru.html to assets/cv/Viktor-Karneev-CV-EN.pdf / -RU.pdf
//   node tools/cv/make-pdf.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const lang of ['en', 'ru']) {
    const p = await b.newPage();
    await p.goto('file://' + path.join(__dirname, `cv-${lang}.html`), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const over = await p.evaluate(() => [...document.querySelectorAll('.left,.right')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom - document.querySelector('.page').getBoundingClientRect().bottom)));
    await p.pdf({ path: path.join(__dirname, `../../assets/cv/Viktor-Karneev-CV-${lang.toUpperCase()}.pdf`), format: 'A4', printBackground: true });
    console.log(lang, 'content bottom vs page bottom, px (left,right; must be negative):', over.join(','));
    await p.close();
  }
  await b.close();
})();
