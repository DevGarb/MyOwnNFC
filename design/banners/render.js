// Converte os SVGs em JPG 1200x400 (usa o Chromium do Playwright). Uso: node render.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 400 } });
  for (const f of fs.readdirSync(__dirname).filter(f => f.endsWith('.svg'))) {
    await p.goto('file://' + path.join(__dirname, f));
    await p.screenshot({ path: path.join(__dirname, f.replace('.svg', '.jpg')), type: 'jpeg', quality: 84 });
    console.log(f.replace('.svg', '.jpg'));
  }
  await b.close();
})();
