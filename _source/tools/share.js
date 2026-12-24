// the pictures that show when a page is shared: node share.js [id ...]   reads build/share.html, writes shots/share/ID.png
const { chromium } = require('playwright');
const only = process.argv.slice(2), base = 'work/';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 700 } });
  await p.goto('file://' + base + 'build/share.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  for (const s of await p.$$('section')) {
    const id = await s.getAttribute('id');
    if (only.length && !only.includes(id)) continue;
    await s.screenshot({ path: base + 'shots/share/' + id + '.png' });
  }
  await b.close();
})();
