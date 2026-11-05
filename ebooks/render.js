// Converte ebooks/html/*.html em PDF (ebooks/pdf), capa PNG (assets/capas) e prévia de página (assets/paginas).
// Uso: node ebooks/render.js [nome-do-arquivo-sem-extensao ...]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = __dirname;
const out = (d) => { const p = path.join(ROOT, d); fs.mkdirSync(p, { recursive: true }); return p; };
const HTML = path.join(ROOT, 'html'), PDF = out('pdf'), CAPAS = out('../assets/capas'), PAGS = out('../assets/paginas');

(async () => {
  let stems = process.argv.slice(2);
  if (!stems.length) stems = fs.readdirSync(HTML).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
  const browser = await chromium.launch();
  for (const stem of stems.sort()) {
    const num = stem.slice(0, 2);
    const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(HTML, stem + '.html'), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(PDF, stem + '.pdf'), preferCSSPageSize: true, printBackground: true });
    // capa (proporção A4)
    await page.locator('.cover').screenshot({ path: path.join(CAPAS, num + '.png') });
    // prévia de uma página interna, começando no 1º capítulo
    await page.addStyleTag({ content: 'body{padding:0 76px}' });
    const top = await page.evaluate(() => document.querySelector('#c1').getBoundingClientRect().top + scrollY - 70);
    await page.screenshot({ path: path.join(PAGS, num + '.png'), clip: { x: 0, y: top, width: 794, height: 1060 }, fullPage: true });
    const n = (fs.readFileSync(path.join(PDF, stem + '.pdf'), 'latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
    console.log(`${num}  ${n} páginas  ->  pdf/${stem}.pdf`);
    await page.close();
  }
  await browser.close();
})();
