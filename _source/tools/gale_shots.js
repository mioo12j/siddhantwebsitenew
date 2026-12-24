// node gale_shots.js <out prefix> <d|p|s|w> place:l place:l …   photographs places of the journey ("open:0.4" = the opening)
const { chromium } = require('playwright');
const [,, out, dev, ...at] = process.argv; const V = { d: [1440, 900], p: [390, 664], s: [360, 640], w: [1920, 1080], n: [1280, 720], t: [820, 1180] }[dev];
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const c = await b.newContext({ viewport: { width: V[0], height: V[1] }, hasTouch: 'ps'.includes(dev), isMobile: 'ps'.includes(dev), deviceScaleFactor: +(process.env.DPR || 1) }); const p = await c.newPage(); await p.addInitScript(() => { window.__shot = 1 });
  const errs = new Set(); p.on('console', m => { if (['error', 'warning'].includes(m.type()) && !/GPU stall|swiftshader|Automatic fallback/i.test(m.text())) errs.add(m.text().slice(0, 300)) }); p.on('pageerror', e => errs.add('PAGEERR ' + e.message + (e.stack || '').split('\n')[1])); p.on('response', r => { if (r.status() >= 400) errs.add(r.status() + ' ' + r.url().replace(/^https?:\/\/[^/]+/, '')) });
  await p.goto('http://localhost:4321/book%201/index.html', { waitUntil: 'load' }); await p.waitForTimeout(500); let i = 0;
  for (const a of at) { const [id, l] = a.split(':');
    if (id.startsWith('.')) await p.evaluate(([s, l]) => { scrollTo(0, document.querySelector(s).getBoundingClientRect().top + scrollY + l * innerHeight) }, [id, +l]);
    else await p.evaluate(([id, l]) => { const g = window.__gale; if (!g) return; const x = id === 'open' ? l : g.PLACES.find(p => p.id === id).a + l; scrollTo(0, document.querySelector('.march').offsetTop + x * innerHeight) }, [id, +l]);
    const t0 = Date.now(); await p.waitForTimeout(700); for (let k = 0; k < 60; k++) { const busy = await p.evaluate(() => { const g = window.__gale; if (!g) return false; const x = (scrollY - document.querySelector('.march').offsetTop) / innerHeight; return g.G.busy() || g.PLACES.some(p => x > p.a - g.TURN && x < p.b + g.TURN && (!g.G.ready(p.tex) || (p.seq && !g.SEQ[p.seq].ok()))) }); if (!busy) break; await p.waitForTimeout(150) } await p.waitForTimeout(+(process.env.WAIT || 500));
    await p.screenshot({ path: `${out}-${dev}-${String(i++).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 84 }) }
  console.log(dev, [...errs].slice(0, 14).join('\n') || 'no errors'); await b.close();
})();
