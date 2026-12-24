// node views.js <plan.json> : photographs pages at several sizes at the same time.
// plan = { url, out, views: [ { n, w, h, touch, at: [ y | "css selector" | ["css selector", offset] ], wait, still, nojs, scale } ] } ; y and offset in screens
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const plan = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  await Promise.all(plan.views.map(async v => {
    const c = await b.newContext({ viewport: { width: v.w, height: v.h }, hasTouch: !!v.touch, isMobile: !!v.touch, deviceScaleFactor: v.scale || 1, reducedMotion: v.still ? 'reduce' : 'no-preference', javaScriptEnabled: !v.nojs });
    const p = await c.newPage(); await p.addInitScript(() => { window.__shot = 1 });
    const errs = new Set();
    p.on('console', m => { if (m.type() === 'error' && !/404/.test(m.text())) errs.add('ERR ' + m.text().slice(0, 200)) });
    p.on('pageerror', e => errs.add('PAGEERR ' + e.message));
    p.on('response', r => { if (r.status() >= 400 && !/\/frames\//.test(r.url())) errs.add(r.status() + ' ' + r.url().replace(/^https?:\/\/[^/]+/, '')) });
    await p.goto(v.url || plan.url, { waitUntil: 'load' }); if (!v.nojs) await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(900);
    if (v.nojs || v.full) { const n = v.nojs ? 60 : await p.evaluate(() => Math.ceil(document.documentElement.scrollHeight / innerHeight)); for (let k = 0; k < n * 1.25; k++) { await p.mouse.wheel(0, v.h * .8).catch(() => {}); await p.waitForTimeout(v.nojs ? 45 : 90) } if (!v.nojs) await p.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); await p.waitForTimeout(500); await p.screenshot({ path: `${plan.out}-${v.n}-full.jpg`, type: 'jpeg', quality: 80, fullPage: true }); }
    let i = 0;
    if (!v.nojs) for (const at of v.at || []) {
      await p.evaluate(at => { let t; if (typeof at === 'number') t = at * innerHeight; else { const [s, o] = Array.isArray(at) ? at : [at, 0]; const e = document.querySelector(s); if (!e) throw new Error('no ' + s); t = e.getBoundingClientRect().top + scrollY + o * innerHeight } scrollTo({ top: t, behavior: 'instant' }) }, at);
      await p.waitForTimeout(v.wait || 1500);
      await p.screenshot({ path: `${plan.out}-${v.n}-${String(i++).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 82 });
    }
    const o = v.nojs ? {} : await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h: +(document.documentElement.scrollHeight / innerHeight).toFixed(1) }));
    console.log(v.n, JSON.stringify(o), [...errs].slice(0, 12).join(' | ') || 'no errors');
    await c.close();
  }));
  await b.close();
})();
