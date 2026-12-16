// guia_*.html → guia_*.pdf (A4). Uso: node pdf.js  (convierte todas las guías generadas por guia.py)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const htmls = fs.readdirSync(__dirname).filter(f => /^guia_.*\.html$/.test(f)).sort();
  for (const f of htmls) {
    await p.goto('file://' + path.join(__dirname, f), { waitUntil: 'networkidle' }).catch(() => {});
    await p.evaluate(() => document.fonts.ready);
    const out = f.replace(/\.html$/, '.pdf');
    await p.pdf({ path: path.join(__dirname, out), format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(out);
  }
  await b.close();
})();
