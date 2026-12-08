// calendario_psi_*.html → calendario_psi_*.pdf (A4 horizontal) + captura PNG de control. Uso: node pdf.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1400, height: 900 } });
  for (const l of ['es', 'en']) {
    await p.goto('file://' + path.join(__dirname, `calendario_psi_${l}.html`));
    await p.pdf({ path: path.join(__dirname, `calendario_psi_${l}.pdf`), landscape: true, format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(`calendario_psi_${l}.pdf`);
  }
  await p.screenshot({ path: process.argv[2] || '/tmp/cal_psi.png', fullPage: true });
  await b.close();
})();
