// Renders every Viktor-Karneev-CV-*.html in this folder to a one-page A4 PDF next to it (folder ../pdf if it exists).
// The main text size (--fs in the file) is reduced step by step until the page fits, and the result is saved back to the file.
//   node make-pdf.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = process.argv[2] || __dirname, out = process.argv[3] || dir;
  const b = await chromium.launch();
  for (const f of fs.readdirSync(dir).filter(x => /^Viktor-Karneev-CV-.*\.html$/.test(x)).sort()) {
    const p = await b.newPage();
    await p.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const measure = () => p.evaluate(() => [...document.querySelectorAll('.left,.right')].map(c => Math.round(c.lastElementChild.getBoundingClientRect().bottom - document.querySelector('.page').getBoundingClientRect().bottom)));
    let size = 8.0, m;
    for (; size >= 6.2; size = Math.round((size - 0.05) * 100) / 100) {
      await p.evaluate(s => document.documentElement.style.setProperty('--fs', s + 'pt'), size);
      m = await measure();
      if (m[1] <= -14) break;
    }
    await p.pdf({ path: path.join(out, f.replace('.html', '.pdf')), format: 'A4', printBackground: true });
    fs.writeFileSync(path.join(dir, f), fs.readFileSync(path.join(dir, f), 'utf8').replace(/--fs:[\d.]+pt/, '--fs:' + size + 'pt'));
    console.log(f, '| text size', size + 'pt', '| free space below, px (left,right):', m.map(x => -x).join(','));
    await p.close();
  }
  await b.close();
})();
