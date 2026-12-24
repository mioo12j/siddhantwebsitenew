"""Pictures for the Air Force book's page: paper aircraft, white paper clouds and a floor of clouds that tiles."""
import os
import numpy as np
from PIL import Image
S = 'work/frames/pieces/'
O = 'site/assets/sky/'
tot = 0


def save(im, name, q=80, aq=84):
    global tot
    im.save(O + name + '.webp', quality=q, alpha_quality=aq, method=6)
    z = os.path.getsize(O + name + '.webp')
    tot += z
    print(name.ljust(12), im.size, round(z / 1024), 'KB')


def load(n):
    im = Image.open(S + n + '.png').convert('RGBA')
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 6 else 0).getbbox())


def fit(im, w):
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def white(im, lo=(150, 182, 214), hi=(255, 254, 250), a0=128., a1=214., g=.8):
    """the clouds came out of the render grey: put them in daylight, with sky blue in the shade"""
    a = np.asarray(im).astype(float)
    l = np.clip((a[..., :3].mean(-1) - a0) / (a1 - a0), 0, 1.06) ** g
    rgb = np.array(lo)[None, None] * (1 - l[..., None]) + np.array(hi)[None, None] * l[..., None]
    return Image.fromarray(np.dstack([rgb.clip(0, 255), a[..., 3]]).astype('uint8'))


save(fit(load('jet').transpose(Image.ROTATE_270), 440), 'jet', 84)
save(fit(load('biplane0'), 760), 'biplane0', 80)
save(fit(load('biplane1'), 760), 'biplane1', 80)
save(fit(load('transport'), 1100), 'transport', 80)
cl = [white(load('cloud%d' % i)) for i in range(4)]
for i, c in enumerate(cl):
    save(fit(c, 820), 'cloud%d' % i, 76)

# a floor of clouds, seen from above them; it repeats sideways
W, H = 2100, 420
fl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
fl.paste((196, 216, 233, 255), (0, 128, W, H))
rng = np.random.default_rng(12)
rows = [(0, .50, 8), (74, .62, 7), (160, .74, 6)]
for y, sc, n in rows:
    for k in range(n):
        c = cl[int(rng.integers(0, 4))]
        w = int(1040 * sc * rng.uniform(.8, 1.1))
        p = fit(c, w)
        if rng.random() < .5:
            p = p.transpose(Image.FLIP_LEFT_RIGHT)
        x = int((k + rng.uniform(-.18, .18)) * W / n)
        yy = y + int(rng.uniform(0, 44))
        for dx in (-W, 0, W):
            if x + dx < W and x + dx + p.width > 0:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                lay.paste(p, (x + dx, yy))
                fl = Image.alpha_composite(fl, lay)
a = np.asarray(fl).astype(float)
base = np.array([246., 247., 245.])
f = np.clip((np.arange(H) - (H - 130)) / 110, 0, 1)[:, None]
al = a[..., 3:] / 255
f3 = f[..., None]
a[..., :3] = a[..., :3] * (1 - f3) + base * f3
a[..., 3] = np.maximum(a[..., 3], (np.clip((np.arange(H) - (H - 90)) / 20, 0, 1) * 255)[:, None])
save(Image.fromarray(a.astype('uint8')).resize((1680, 336), Image.LANCZOS), 'floor', 74)
print('all', round(tot / 1024), 'KB')

sh = Image.new('RGB', (1720, 1200), '#2f84c8')
y = 10
for n in ('floor', 'transport', 'cloud0', 'cloud2', 'jet', 'biplane0'):
    im = Image.open(O + n + '.webp').convert('RGBA')
    if n != 'floor':
        im = fit(im, 420)
    x = {'floor': 20, 'transport': 20, 'cloud0': 470, 'cloud2': 920, 'jet': 20, 'biplane0': 470}[n]
    yy = {'floor': 10, 'transport': 380, 'cloud0': 380, 'cloud2': 380, 'jet': 700, 'biplane0': 700}[n]
    sh.paste(im, (x, yy), im)
sh.save('work/shots/sky_assets.jpg', quality=88)
