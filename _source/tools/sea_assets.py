"""Pictures for the Navy book's page: tiling sea, sand, ships, rope and knots, and the carrier as a pencil drawing."""
import os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
S = 'work/frames/'
O = 'site/assets/sea/'
os.makedirs(O, exist_ok=True)
tot = 0


def save(im, name, q=80, aq=84):
    global tot
    im.save(O + name + '.webp', quality=q, alpha_quality=aq, method=6)
    z = os.path.getsize(O + name + '.webp')
    tot += z
    print(name.ljust(14), im.size, round(z / 1024), 'KB')


def troughs(a):
    """x of every dip between two waves, and how high it is"""
    al = a[..., 3] > 128
    top = np.where(al.any(0), al.argmax(0), a.shape[0]).astype(float)
    s = nd.gaussian_filter1d(top, 3)
    m = [x for x in range(20, len(s) - 20) if s[x] == s[max(0, x - 40):x + 41].max()]
    out = []
    for x in m:
        if not out or x - out[-1] > 30:
            out.append(x)
    return out, top


def tile(i):
    a = np.asarray(Image.open(S + 'pieces/sea%d.png' % i).convert('RGBA')).astype(float)
    t, top = troughs(a)
    best = min(((abs(top[p] - top[q]), -(q - p), p, q) for p in t for q in t if q - p > a.shape[1] * .72), key=lambda v: (round(v[0]), v[1]))
    p, q = best[2], best[3]
    o = 26
    c = a[:, p:q].copy()
    # melt the paper's cloudiness across the joint
    k = np.linspace(0, 1, o)[None, :, None]
    c[:, -o:, :3] = c[:, -o:, :3] * (1 - k) + a[:, p - o if p >= o else 0:p if p >= o else o, :3] * k
    # the same solid colour along the bottom, so a plain block can carry on below
    h = c.shape[0]
    base = c[h - 26:h - 8, :, :3].mean((0, 1))
    f = np.clip((np.arange(h) - (h - 58)) / 46, 0, 1)[:, None, None]
    c[..., :3] = c[..., :3] * (1 - f) + base * f
    c[h - 12:, :, 3] = 255
    return Image.fromarray(c.clip(0, 255).astype('uint8')), '#%02x%02x%02x' % tuple(int(v) for v in base)


cols = {}
for i in (0, 1, 2, 3, 5, 7):
    im, col = tile(i)
    cols[i] = col
    save(im.resize((round(im.width * .84), round(im.height * .84)), Image.LANCZOS), 'sea%d' % i, 78)
print('colours below the waves', cols)

# sand: the palest sea, turned over to warm paper
im, _ = tile(4)
a = np.asarray(im).astype(float)
l = a[..., :3].mean(-1)
l = l / np.median(l[a[..., 3] > 200])
sand = np.array([233., 214., 176.])
b = np.dstack([np.clip(sand[None, None] * (np.clip(l, .86, 1.12) ** .7)[..., None], 0, 255), a[..., 3]])
h = b.shape[0]
f = np.clip((np.arange(h) - (h - 58)) / 46, 0, 1)[:, None, None]
b[..., :3] = b[..., :3] * (1 - f) + sand * f
save(Image.fromarray(b.astype('uint8')).resize((round(im.width * .84), round(im.height * .84)), Image.LANCZOS), 'sand', 80)


def piece(n, w, q=80, sub='pieces/'):
    im = Image.open(S + sub + n + '.png').convert('RGBA')
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 6 else 0).getbbox())
    r = w / im.width
    im = im.resize((w, round(im.height * r)), Image.LANCZOS)
    save(im, n, q)
    return im


for n, w in (('dhow', 1000), ('carrier', 1400), ('destroyer', 1300), ('buoy', 640), ('anchor', 760), ('gull0', 300), ('gull1', 240), ('gull2', 300), ('cloud0', 900), ('cloud3', 900)):
    piece(n, w)

# the carrier in pencil: its own edges, drawn twice by a slightly unsteady hand
im = Image.open(O + 'carrier.webp').convert('RGBA')
W, H = im.size
P = 60
big = Image.new('RGBA', (W + 2 * P, H + 2 * P), (0, 0, 0, 0))
big.paste(im, (P, P))
a = np.asarray(big).astype(float)
al = a[..., 3] / 255
lum = a[..., :3].mean(-1) / 255 * al + (1 - al) * .0
e1 = np.hypot(nd.sobel(nd.gaussian_filter(al, 1.0), 0), nd.sobel(nd.gaussian_filter(al, 1.0), 1))
e2 = np.hypot(nd.sobel(nd.gaussian_filter(lum, 1.3), 0), nd.sobel(nd.gaussian_filter(lum, 1.3), 1))
e = np.clip(e1 * .62, 0, 1) + np.clip((e2 - .10) * 1.05, 0, .8) * (al > .5)
rng = np.random.default_rng(1947)


def hand(e, amp, seed):
    r = np.random.default_rng(seed)
    dx = nd.gaussian_filter(r.standard_normal(e.shape), 38)
    dy = nd.gaussian_filter(r.standard_normal(e.shape), 38)
    dx, dy = dx / dx.std() * amp, dy / dy.std() * amp
    y, x = np.mgrid[:e.shape[0], :e.shape[1]]
    return nd.map_coordinates(e, [y + dy, x + dx], order=1, mode='constant')


d = np.clip(hand(e, 1.5, 1) * .85 + hand(e, 2.6, 2) * .5, 0, 1)
# working lines: the waterline and a few uprights, the way a plan is set out
hh, ww = d.shape
yy, xx = np.mgrid[:hh, :ww].astype(float)


def rule(x0, y0, x1, y1, k=.42, w=1.0):
    L = np.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    s = (xx - x0) * ux + (yy - y0) * uy
    n = -(xx - x0) * uy + (yy - y0) * ux
    inside = np.clip(np.minimum(s, L - s) / 60, 0, 1)
    return np.exp(-(n / w) ** 2) * inside * k


box = Image.fromarray((al * 255).astype('uint8')).getbbox()
x0, y0, x1, y1 = box
d = np.maximum(d, rule(6, y1 - (y1 - y0) * .10, ww - 6, y1 - (y1 - y0) * .115, .5))
d = np.maximum(d, rule(6, y0 + (y1 - y0) * .655, ww - 6, y0 + (y1 - y0) * .60, .36))
for fx in (.0, .17, .335, .5, .665, .83, 1.0):
    X = x0 + (x1 - x0) * fx
    d = np.maximum(d, rule(X, y0 + (y1 - y0) * (.30 if .5 < fx < .8 else .44), X, y1 + 34, .30))
grain = nd.gaussian_filter(rng.standard_normal(d.shape), .8)
grain = np.clip(.78 + grain / grain.std() * .26, .15, 1)
d = np.clip(d * grain, 0, 1)
pen = np.zeros((hh, ww, 4))
pen[..., :3] = (47, 45, 52)
pen[..., 3] = d * 235
# a soft shade under the deck, rubbed in
sh = nd.gaussian_filter(((al > .5) & (lum < .42)).astype(float), 5) * .13 * grain
pen[..., 3] = np.clip(pen[..., 3] + sh * 255, 0, 255)
save(Image.fromarray(pen.astype('uint8')), 'carrier-pencil', 78, 82)
print('pencil frame', (ww, hh), 'ship inside at', P, P, W, H)

# rope and knots
r = .56
t = Image.open(S + 'rope/tile.png').convert('RGBA')
save(t.resize((round(t.width * r), round(t.height * r)), Image.LANCZOS), 'rope', 84, 90)
ks = [Image.open(S + 'rope/k%df.png' % k).convert('RGBA') for k in (0, 1, 2, 3, 5)]
w, h = round(ks[0].width * r), round(ks[0].height * r)
at = Image.new('RGBA', (w * 5, h), (0, 0, 0, 0))
for i, k in enumerate(ks):
    at.paste(k.resize((w, h), Image.LANCZOS), (i * w, 0))
save(at, 'knots', 84, 90)
print('knot cell', w, h, 'total', round(tot / 1024), 'KB')
bg = Image.new('RGB', (big.width, big.height * 2 + 260), '#efe0c0')
pn = Image.open(O + 'carrier-pencil.webp').convert('RGBA')
bg.paste(pn, (0, 0), pn)
bg.paste(big, (0, big.height), big)
s = Image.open(O + 'sea2.webp').convert('RGBA')
bg.paste(s, (0, big.height * 2), s)
bg.paste(s, (s.width, big.height * 2), s)
s = Image.open(O + 'sand.webp').convert('RGBA')
bg.paste(s, (-900, big.height * 2 + 130), s)
bg.paste(s, (s.width - 900, big.height * 2 + 130), s)
bg.thumbnail((1300, 1300))
bg.save('work/shots/sea-assets.jpg', quality=88)
