"""Pictures for the page of Between the Two Armies: two armies, one person, arrows, and grass in ink."""
import os
import numpy as np
from PIL import Image
S = 'work/frames/pieces/'
O = 'site/assets/field/'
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


save(fit(load('red'), 760), 'red', 74, 78)
save(fit(load('navy'), 880), 'navy', 74, 78)
save(fit(load('figure'), 300), 'figure', 60, 90)
save(fit(load('arrowr'), 560), 'arrowr', 82)
save(fit(load('arrown'), 560), 'arrown', 82)
for n, w in (('bank5', 1800), ('bank3', 1800)):
    a = np.asarray(fit(load(n), w)).astype(float)
    ink = np.array([20., 22., 26.]) if n == 'bank5' else np.array([92., 88., 80.])
    l = a[..., :3].mean(-1)
    l = np.clip(l / max(1, np.median(l[a[..., 3] > 200])), .7, 1.4)
    a[..., :3] = (ink[None, None] * (l[..., None] ** .5)).clip(0, 255)
    save(Image.fromarray(a.astype('uint8')), 'grass' if n == 'bank5' else 'grass-far', 60, 80)
print('all', round(tot / 1024), 'KB')
