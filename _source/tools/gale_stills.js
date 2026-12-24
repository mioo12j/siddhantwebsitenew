// Still pictures of every place, without words, for visitors who don't want motion.   node gale_stills.js wide|tall [id ...]
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const S = 'work/', OUT = 'site/book 1/assets/still/';
const AT = { 'wind': ['stand', 0.7], 'nathu-la': ['nathu', 0.8], 'the-marshes': ['east', 0.8], 'tiger-hill': ['climb', 0.55], 'the-shadow': ['climb', 3.1], 'the-sea': ['sea', 1.6], 'the-sky': ['sky', 1.0], 'red-devils': ['drop', 0.8], 'the-letter': ['letter', 0.6], 'the-door': ['door', 1.7], 'the-flag': ['fold', 1.95], 'the-flame': ['flame', 0.8], 'still-there': ['watch', 0.6], 'the-eternal-watch': ['watch', 2.95] };
const [,, mode, ...only] = process.argv; const tall = mode === 'tall', V = tall ? { width: 780, height: 1240 } : { width: 1440, height: 900 };
(async () => {
  fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(S + 'shots/still', { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: V })).newPage(); await p.addInitScript(tall => { window.__shot = 1; if (!tall) window.__aside = [.02, 5, .34, .47, -.04, .62, .21] }, tall);
  p.on('pageerror', e => console.log('PAGEERR', e.message));
  await p.goto('http://localhost:4321/book%201/index.html', { waitUntil: 'load' });
  await p.addStyleTag({ content: '.say,.title,.bk,.bar,.skip{display:none!important}' }); await p.waitForTimeout(400);
  for (const id of (only.length ? only : Object.keys(AT))) { const [pl, l] = AT[id];
    await p.evaluate(([pl, l]) => { const g = window.__gale, x = g.PLACES.find(q => q.id === pl).a + l; scrollTo(0, document.querySelector('.march').offsetTop + x * innerHeight) }, [pl, l]);
    await p.waitForTimeout(700); for (let k = 0; k < 60; k++) { const busy = await p.evaluate(() => { const g = window.__gale, x = (scrollY - document.querySelector('.march').offsetTop) / innerHeight; return g.G.busy() || g.PLACES.some(p => x > p.a - g.TURN && x < p.b + g.TURN && (!g.G.ready(p.tex) || (p.seq && !g.SEQ[p.seq].ok()))) }); if (!busy) break; await p.waitForTimeout(150) }
    await p.waitForTimeout(500); const f = S + 'shots/still/' + id + (tall ? '-tall' : '') + '.png'; await p.screenshot({ path: f });
    execFileSync(S + 'venv/bin/python', ['-c', 'import sys;from PIL import Image;Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],quality=78,method=6)', f, OUT + id + (tall ? '-tall' : '') + '.webp']) }
  console.log(mode, 'done'); await b.close();
})();
