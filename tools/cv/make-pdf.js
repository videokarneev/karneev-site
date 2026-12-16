// Renders the CV sources in this folder to PDFs in assets/cv/
//   node tools/cv/make-pdf.js            all CVs
//   node tools/cv/make-pdf.js cv-en      only the named ones
const { chromium } = require('playwright');
const path = require('path');

const CVS = {
  'cv-ru': 'Viktor-Karneev-CV-RU.pdf',
  'cv-en': 'Viktor-Karneev-CV-EN.pdf',
};

(async () => {
  const names = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(CVS);
  const unknown = names.filter(n => !CVS[n]);
  if (unknown.length) { console.error('unknown CV: ' + unknown.join(', ')); process.exit(1); }
  const b = await chromium.launch();
  let bad = false;
  for (const name of names) {
    const p = await b.newPage();
    await p.goto('file://' + path.join(__dirname, name + '.html'), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const over = await p.evaluate(() => [...document.querySelectorAll('.left,.right')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom - document.querySelector('.page').getBoundingClientRect().bottom)));
    await p.pdf({ path: path.join(__dirname, '../../assets/cv', CVS[name]), format: 'A4', printBackground: true });
    console.log(name + ': content bottom vs page bottom, px (left,right; must be negative): ' + over.join(','));
    if (over.some(v => v >= 0)) bad = true;
    await p.close();
  }
  await b.close();
  if (bad) { console.error('some content does not fit on the page'); process.exit(1); }
})();
