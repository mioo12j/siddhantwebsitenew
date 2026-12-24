// every size of the little pop-up book: tab, home screen, search results.   node icons.js
const sharp = require('work/npm/node_modules/sharp'), fs = require('fs');
const A = 'site/assets/', svg = fs.readFileSync(A + 'icon.svg');
const art = n => sharp(svg, { density: 72 * n / 64 * 4 }).resize(n, n).png().toBuffer();
(async () => {
  // on a phone's home screen it sits on the green the site opens with
  for (const [n, k] of [[180, .74], [192, .70], [512, .66]]) {
    const s = Math.round(n * k), a = await art(s);
    await sharp({ create: { width: n, height: n, channels: 4, background: '#0e2b2c' } })
      .composite([{ input: a, left: Math.round((n - s) / 2), top: Math.round((n - s) / 2) - Math.round(n * .015) }])
      .png({ palette: true, quality: 92 }).toFile(A + 'icon-' + n + '.png');
  }
  // the old-style .ico, for browsers and search engines that ask for it by name
  const pics = [];
  for (const n of [16, 32, 48]) pics.push([n, await art(n)]);
  const head = Buffer.alloc(6 + 16 * pics.length);
  head.writeUInt16LE(1, 2); head.writeUInt16LE(pics.length, 4);
  let at = head.length;
  pics.forEach(([n, b], i) => {
    const o = 6 + 16 * i;
    head[o] = n; head[o + 1] = n; head.writeUInt16LE(1, o + 4); head.writeUInt16LE(32, o + 6);
    head.writeUInt32LE(b.length, o + 8); head.writeUInt32LE(at, o + 12); at += b.length;
  });
  fs.writeFileSync('site/favicon.ico', Buffer.concat([head, ...pics.map(p => p[1])]));
  // a look at them all, on light and dark tabs
  const row = async (bg, y) => Promise.all([16, 32, 48, 96].map(async (n, i) => ({ input: await art(n), left: 20 + [0, 40, 100, 180][i], top: y + (110 - n) / 2 | 0 })));
  await sharp({ create: { width: 620, height: 230, channels: 4, background: '#f1f1f1' } })
    .composite([{ input: { create: { width: 620, height: 115, channels: 4, background: '#23262b' } }, left: 0, top: 115 }, ...await row('l', 0), ...await row('d', 115), { input: A + 'icon-180.png', left: 400, top: 20 }])
    .jpeg({ quality: 92 }).toFile('work/shots/404/icons.jpg');
  for (const f of ['assets/icon.svg', 'assets/icon-180.png', 'assets/icon-192.png', 'assets/icon-512.png', 'favicon.ico']) console.log(f, fs.statSync('site/' + f).size);
})();
