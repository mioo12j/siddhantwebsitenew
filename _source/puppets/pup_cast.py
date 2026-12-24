"""The cast of the shadow theatre. Each function gives one frame: a dressed Pup and the points other things hang on.
python pup_cast.py name,name|all [--sheet out.png] [--only i]"""
import sys, json, time, argparse
from pup_kit import *

L = lambda a, b, t: a + (b - a) * t
STAND = dict(pelvis=(0, 0, 0), spine=d(0, -.02, 1), neck=(d(0, -.12, 1), 0), head=(d(0, -.02, 1), 0), legL=dict(d=(d(.05, -.18, -1), d(.02, .10, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.05, .12, -1), d(-.02, .22, -1)), end=d(-.1, -1, -.3)))


def hero(p, k=0., sway=0., qs=1, quiv=True, tash=True, closed=False, cr=True, low=.42, **kw):
    dhoti(p); fan(p, low=low); belt(p); jewels(p); hair(p); earring(p); eye(p, closed=closed)
    if cr: crown(p, **kw)
    if tash: moustache(p)
    if quiv: quiver(p, side=qs)
    ends(p, sway); return p


# 1 ------------------------------------------------ the field
def arjuna(t):
    """He lets go of the bow and sits down."""
    A = dict(STAND, armL=dict(to=(.22, -.47, 1.20), pole=(.8, .1, .9), end=d(0, -.3, 1)), armR=dict(to=(-.22, -.10, .86), pole=(-.7, .5, 1.1), end=d(0, -.4, -1)), gripL=1.2, gripR=.6)
    M = dict(root=(0, .05, -.20), pelvis=(4, 0, 0), spine=d(0, -.20, 1), neck=(d(0, -.34, 1), 0), head=(d(0, -.40, 1), 0), legL=dict(d=(d(.08, -.72, -1), d(.02, .55, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.08, -.60, -1), d(-.02, .60, -1)), end=d(-.1, -1, -.3)), armL=dict(to=(.20, -.48, .92), pole=(.8, .1, .8), end=d(0, -.5, -.6)), armR=dict(to=(-.20, -.26, .98), pole=(-.7, .2, .7), end=d(0, -.6, .3)), gripL=.35, gripR=.5)
    B = dict(root=(0, .10, -.44), pelvis=(6, 0, 0), spine=d(0, -.30, 1), neck=(d(0, -.50, 1), 0), head=(d(0, -.66, 1), 0), legL=dict(d=(d(.10, -1, .06), d(.02, .16, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.10, -1, .02), d(-.02, .34, -1)), end=d(-.1, -1, -.3)),
             armL=dict(to=(.10, -.52, .66), pole=(.8, .1, .7), end=d(0, -.6, -1)), armR=dict(to=(-.055, -.37, 1.01), pole=(-.6, -.45, .55), end=d(.1, .12, 1)), gripL=.5, gripR=.6)
    e = mix(A, M, t * 2) if t < .5 else mix(M, B, t * 2 - 1); p = Pup(e, 74, muscle='max'); hero(p, sway=.5 - .7 * t, closed=t > .75, low=L(.42, .54, t)); p.tint.update(endsa=1, endsb=1); return p, dict(hand=p.P.tip('hand_l'))


def krishna(t):
    """From the reins to his friend."""
    A = dict(STAND, armL=dict(to=(.12, -.42, 1.10), pole=(.7, .1, .9), end=d(0, -1, .1)), armR=dict(to=(-.12, -.44, 1.13), pole=(-.7, .1, .9), end=d(0, -1, .1)), gripL=1.1, gripR=1.1)
    B = dict(STAND, spine=d(0, -.06, 1), neck=(d(0, -.18, 1), 0), head=(d(0, -.12, 1), 0), armR=dict(to=(-.20, -.38, 1.40), pole=(-.6, -.05, .85), end=d(.05, -.18, 1)), armL=dict(to=(.36, .08, 1.02), pole=(.8, .5, 1.1), end=d(.5, -.2, -.3)), gripL=1.1, gripR=.30)
    u = ss(.1, .9, t); y = L(80, -70, ss(0, 1, u)); p = Pup(mix(A, B, u), y, muscle='average'); hero(p, sway=.4, quiv=False, tash=False, tall=.86)
    F = []; c = d(0, -.115, 1.742) * p.k; fe = [(0, 0), (-.012, .05), (-.040, .095), (-.050, .145), (-.030, .190), (.004, .205), (.038, .188), (.050, .140), (.034, .092), (.010, .05)]
    R = H.euler(14); fr_ = lambda x, y_: c + R @ d(0, -x * 1.0 + .02 * y_, y_); p.on('head', flat(smooth2(fe), fr_), 'feather'); q = lambda x, y_: p.pt3('head', fr_(x, y_)); p.marks.append(('dot', [q(0, .138), q(0, .138 + .031)], 0)); p.marks.append(('dot', [q(0, .138), q(0, .138 + .021)], 1)); p.marks.append(('dot', [q(0, .132), q(0, .132 + .009)], 0))
    face(p)
    G = d(0, -.03, 1.40) * p.k; p.cut('torso', lambda r: (np.abs(np.hypot(r[:, 0] * 1.35, r[:, 2] - G[2]) - .235) < .0045) & (r[:, 2] < 1.36 * p.k) & (r[:, 1] < -.02)); p.tint.update(crown=3, feather=3, belt=3, endsa=3, endsb=3); return p, dict(rein=p.P.tip('hand_l'))


def smooth2(P, n=5):
    q = [d(*x, 0) for x in P]; q = q + [q[0]]; return [(a[0], a[1]) for a in smooth(q, n)][:-1]


def eye2(p, x):
    k = p.k; q = lambda y, z: p.pt3('head', d(x * k, y * k, z * k)); p.marks.append(('dot', [q(-.13, 1.628), q(-.13, 1.628 + .008)], 0)); return p


# 2 ------------------------------------------------ the enemy within
def bhishma(t=0):
    e = dict(root=(0, 0, 0), pelvis=(-90, 0, 0), spine=d(0, 1, -.02), neck=(d(0, 1, .14), 0), head=(d(0, 1, .26), 0), legL=dict(d=(d(.05, -1, .10), d(.02, -1, -.16)), end=d(.1, -.45, 1)), legR=dict(d=(d(-.05, -1, .0), d(-.02, -1, -.05)), end=d(-.1, -.40, 1)),
             armR=dict(to=(-.13, .30, 1.16), pole=(-.8, .1, .75), end=d(.5, .4, -.1)), armL=dict(d=(d(.35, -.45, -.55), d(.1, -.3, -1)), end=d(0, -.2, -1)), gripL=.35, gripR=.2)
    p = Pup(e, 90, muscle='max', age='old'); dhoti(p, wide=.03); belt(p); jewels(p, neck=False); hair(p, .16); earring(p); eye(p, closed=True); beard(p, 1.0, long=.26); armour(p, hem=.98); crown(p, tall=.72)
    q = lambda a, b, c: p.pt3('pelvis', d(a, b, c) * p.k)
    # cloth falls towards the ground
    h = p.P.P['thigh_r']; sash(p, [h + d(-.10, -.02, .02), h + d(-.14, -.06, -.12), h + d(-.13, -.02, -.26), h + d(-.12, -.10, -.40)], lambda u: .10 + .05 * u, up=(0, 1, 0), name='fall'); g = p.pt3('head', d(0, .06, 1.62) * p.k)
    for i in range(3): p.free(tube(smooth([g + d(0, -.02 + .03 * i, 0), g + d(0, .03 + .03 * i, -.09), g + d(0, .02 + .035 * i, -.19 - .02 * i), g + d(0, .05 + .03 * i, -.27 - .03 * (i % 2))]), lambda u: .026 * (1 - .8 * u)), 'locks')
    p.tint.update(fall=1); return p, dict(head=p.P.P['head'], hip=p.P.P['pelvis'], toe=p.P.tip('ball_r'))


# 3 ------------------------------------------------ power
def cloak(p, long=1.05, flare=.12, sway=0., name='cloak', bone='spine_03', w=.17):
    k = p.k; V, F, U = [], [], []; m, n = 14, 16; a = p.pt3(bone, d(0, .06, 1.47) * k); f = p.P.G['pelvis'] @ d(0, 1, 0); f[2] = 0; f = H.unit(f); r = np.cross(f, (0, 0, 1)); r = H.unit(r)
    for i in range(m + 1):
        t = i / m; hw = w + flare * t; back = .055 + (.20 + .10 * sway) * t + .16 * sway * t * t + .035 * math.sin(t * 7 + sway * 5)
        for j in range(n + 1): s = j / n * 2 - 1; V.append(a - d(0, 0, 1) * (long * t * (1 - .10 * sway * t)) * k + r * s * hw * k + f * (back + .030 * t * math.sin(s * 9 + 1) - .07 * (s * s) * (1 - .5 * t)) * k); U.append((s, t * long, hw))
    for i in range(m):
        for j in range(n): q = i * (n + 1) + j; F += [(q, q + 1, q + n + 2), (q, q + n + 2, q + n + 1)]
    p.free((np.array(V), np.array(F), np.array(U)), name); p.cut(name, lambda q: (np.abs(fr(q[:, 0] * 2.6 + .2)) * q[:, 2] / 2.6 < .0030 * np.clip((q[:, 1] - .25) / .2, 0, 1)) & (q[:, 1] < long - .075) | (np.abs(q[:, 1] - long + .055) < .0038) | (np.abs(q[:, 1] - long + .020) < .0038)); return p


def alexander(t):
    """He turns the helmet over."""
    A = dict(STAND, spine=d(0, -.03, 1), neck=(d(0, -.22, 1), 0), head=(d(0, -.24, 1), 0), armL=dict(to=(.09, -.40, 1.13), pole=(.7, .1, .8), end=d(-.2, -.9, .3)), armR=dict(to=(-.09, -.40, 1.13), pole=(-.7, .1, .8), end=d(.2, -.9, .3)), gripL=.45, gripR=.45)
    B = dict(STAND, spine=d(0, .02, 1), neck=(d(0, -.10, 1), 0), head=(d(0, .04, 1), 0), armL=dict(to=(.10, -.60, 1.40), pole=(.7, .0, .95), end=d(-.1, -.9, .2)), armR=dict(to=(-.10, -.58, 1.42), pole=(-.7, .0, .95), end=d(.1, -.9, .2)), gripL=.55, gripR=.55)
    p = Pup(mix(A, B, ss(0, .8, t)), -74, muscle='max'); k = p.k
    p.cloth('cuir', ('torso',), lambda x, y, z: (z > .985 * k) & (z < 1.50 * k), lambda x, y, z: .020); p.cloth('sleeve', ('armL', 'armR'), lambda x, y, z: np.abs(x) < .235 * k, .020)
    p.cloth('pter', ('torso', 'legL', 'legR'), lambda x, y, z: (z > .70 * k) & (z < 1.03 * k), lambda x, y, z: .024 + .055 * np.clip((1.03 * k - z) / (.33 * k), 0, 1)); p.cut('pter', lambda r: ((np.abs(fr(np.arctan2(r[:, 0], -r[:, 1] - .01) * 18 / 2 / math.pi)) < .045) & (r[:, 2] < .985 * k)) | (np.abs(r[:, 2] - .765 * k) < .0036) | (np.abs(r[:, 2] - .990 * k) < .0036))
    p.cut('cuir', lambda r: ((np.abs(np.hypot((np.abs(r[:, 0]) - .075), (r[:, 2] - 1.335 * k)) - .073) < .0034) & (r[:, 2] < 1.335 * k) & (r[:, 1] < -.02)) | (np.abs(r[:, 2] - 1.445 * k) < .0034) | dots(np.arctan2(r[:, 0], -r[:, 1]) * .15, r[:, 2] - 1.022 * k, .034, 9., .0078) | ((np.abs(r[:, 0]) < .0030) & (r[:, 2] < 1.27 * k) & (r[:, 2] > 1.07 * k) & (r[:, 1] < 0)))
    for q in ('legL', 'legR'): p.cloth('gre' + q, (q,), lambda x, y, z: (z > .115 * k) & (z < .505 * k), .013); p.cut('gre' + q, lambda r: (np.abs(r[:, 2] - .480 * k) < .0036) | (np.abs(r[:, 2] - .140 * k) < .0036))
    # short curls, swept up from the forehead
    p.cloth('hair', ('head',), lambda x, y, z: (z > 1.690 * k) | ((y > -.045 * k) & (z > 1.545 * k)) | ((y > -.080 * k) & (z > 1.64 * k)), .016); hairline(p)
    for a in np.linspace(-.6, 3.3, 9): p.on('head', ball(d(0, -.052 - .100 * math.cos(a) * 1.05, 1.622 + .100 * math.sin(a) * 1.05) * k, d(.050, .026, .026) * k, 12), 'hair')
    eye(p, .95); cloak(p, 1.12, .15, .75 + .5 * t); p.tint.update(cloak=1); a, b = p.P.tip('hand_l'), p.P.tip('hand_r'); return p, dict(helm=(a + b) / 2, near=a)


def trooper(t, j=0):
    """Worn out, then up on his feet."""
    A = dict(STAND, root=(0, 0, -.045), pelvis=(8, 0, 0), spine=d(0, -.26, 1), neck=(d(0, -.55, 1), 0), head=(d(0, -.66, 1), 0), legL=dict(d=(d(.05, -.34, -1), d(.02, .30, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.05, -.04, -1), d(-.02, .38, -1)), end=d(-.1, -1, -.35)), armL=dict(to=(.02, -.40, 1.20), pole=(.7, -.1, .8), end=d(0, -.4, 1)), armR=dict(to=(-.02, -.40, 1.06), pole=(-.7, .0, .7), end=d(0, -.4, 1)), gripL=1.2, gripR=1.2)
    B = dict(STAND, spine=d(0, .03, 1), neck=(d(0, -.04, 1), 0), head=(d(0, .10, 1), 0), armL=dict(to=(.02, -.40, 1.46), pole=(.7, -.1, .9), end=d(0, -.3, 1)), armR=dict(to=(-.20, -.02, .88), pole=(-.7, .5, 1.0), end=d(0, -.2, -1)), gripL=1.2, gripR=.5)
    p = Pup(mix(A, B, t), 78, muscle='average'); k = p.k; p.cloth('tunic', ('torso', 'legL', 'legR'), lambda x, y, z: (z > .62 * k) & (z < 1.48 * k), lambda x, y, z: .016 + .075 * np.clip((1.02 * k - z) / (.40 * k), 0, 1)); p.cloth('tsl', ('armL', 'armR'), lambda x, y, z: np.abs(x) < .27 * k, .022)
    p.ids.append(('tunic', 'tsl')); p.cut('tunic', lambda r: ((np.abs(fr(np.arctan2(r[:, 0], -r[:, 1]) * 9 / 2 / math.pi)) < .05 * np.clip((.98 * k - r[:, 2]) / .15, 0, 1)) & (r[:, 2] > .665 * k)) | (np.abs(r[:, 2] - .650 * k) < .0040)); belt(p, 1.03, .045, .030, dot=False)
    p.on('head', lathe([(1.18, 1.640 * k), (1.22, 1.648 * k), (1.04, 1.668 * k), (.96, 1.72 * k), (.78, 1.775 * k), (.50, 1.820 * k), (.22, 1.846 * k), (.03, 1.856 * k)], .080 * k, .104 * k, 26, HC * k), 'pilos'); p.cut('pilos', lambda r: np.abs(r[:, 1] - 1.672 * k) < .0038); eye(p, .9, closed=t < .3, brow=False); beard(p, .8)
    # the shield, slung on his back
    c = d(0, .215, 1.20) * k; V, F, U = lathe([(0, 0), (.15, -.006), (.27, -.030), (.285, -.045), (.285, -.055)], 1, 1, 34); R = H.euler(-90 + 8); p.on('spine_03', ((R @ (V * k).T).T + c, F, U), 'shield'); p.cut('shield', lambda r: (np.abs(r[:, 2] - .235) < .0045) | (np.abs(r[:, 2] - .10) < .0045)); p.tint.update(shield=3); return p, dict(hand=p.P.tip('hand_l'), low=p.P.tip('hand_r'))


# 5 ------------------------------------------------ the soldier's choice
def abhimanyu(t):
    A = dict(root=(0, 0, -.10), pelvis=(10, 0, 0), spine=d(0, -.30, 1), neck=(d(0, -.25, 1), 0), head=(d(0, -.05, 1), 0), legL=dict(d=(d(.10, -.62, -1), d(.02, .18, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.10, .22, -1), d(-.02, .62, -1)), end=d(-.1, -1, -.5)), armL=dict(to=(.20, -.42, .80), pole=(.8, .1, .9), end=d(0, -.6, -.6)), armR=dict(to=(-.20, -.40, .82), pole=(-.8, .1, .9), end=d(0, -.6, -.6)), gripL=1.0, gripR=1.0)
    B = dict(root=(0, 0, -.07), pelvis=(-3, 0, 0), spine=d(0, .10, 1), neck=(d(0, .02, 1), 0), head=(d(0, .14, 1), 0), legL=dict(d=(d(.12, -.70, -1), d(.02, .16, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.12, .34, -1), d(-.02, .56, -1)), end=d(-.1, -1, -.45)), armL=dict(to=(.18, -.17, 1.98), pole=(.8, -.4, 1.5), end=d(-.1, .0, 1)), armR=dict(to=(-.18, .10, 1.98), pole=(-.8, .4, 1.5), end=d(.1, .0, 1)), gripL=1.1, gripR=1.1)
    M = dict(A, armL=dict(to=(.22, -.52, 1.36), pole=(.8, .0, 1.0), end=d(0, -.4, .8)), armR=dict(to=(-.22, -.46, 1.36), pole=(-.8, .1, 1.0), end=d(0, -.4, .8)), spine=d(0, -.08, 1), root=(0, 0, -.085))
    e = mix(A, M, t * 2) if t < .5 else mix(M, B, t * 2 - 1); p = Pup(e, 76, muscle='average'); k = p.k; armour(p, hem=.97); dhoti(p, hem=.42); fan(p, low=.50); belt(p); jewels(p, neck=False, thread=False); hair(p, .14); earring(p); eye(p); crown(p, tall=.70); ends(p, .3 + .5 * t, l=1.1); p.tint.update(endsa=1, endsb=1, mail=3); a, b = p.P.tip('hand_l'), p.P.tip('hand_r'); return p, dict(wheel=(a + b) / 2, a=a, b=b)


def march(t):
    """One man of the ring, walking."""
    a = 2 * math.pi * t; s, c = math.sin(a), math.cos(a); leg = lambda s, c, x: dict(d=(d(x, -.52 * s - .08, -1), d(x * .4, -.52 * s + .30 + .34 * max(0, c), -1)), end=d(x, -1, -.3 - .25 * max(0, c)))
    p = Pup(dict(root=(0, 0, -.035), pelvis=(4, 0, 0), spine=d(0, -.10, 1), neck=(d(0, -.18, 1), 0), head=(d(0, -.04, 1), 0), legL=leg(s, c, .05), legR=leg(-s, -c, -.05), armR=dict(to=(-.19, -.36, 1.18), pole=(-.8, .3, .9), end=d(0, -1, .1)), armL=dict(to=(.16, -.30, 1.10), pole=(.8, .1, .9), end=d(0, -1, .1)), gripL=1.1, gripR=1.1), 80, muscle='average'); k = p.k
    dhoti(p, hem=.46, lines=False); belt(p, dot=False); hair(p); crown(p, tall=.55, cuts=False); p.cut('crown', lambda r: np.abs(r[:, 1] - 1.70 * k) < .006)
    g = p.P.tip('hand_r'); p.free(tube([g + d(0, 1.0, -.05), g + d(0, -1.25, .05)], .0135, 6), 'spear'); tip = g + d(0, -1.25, .05); p.free(flat([(0, -.045), (.13, 0), (0, .045), (-.03, 0)], lambda x, y: tip + d(-.02, -x, y)), 'spear')
    c0 = p.P.tip('hand_r') + d(-.10, .10, -.02); V, F, U = lathe([(0, 0), (.10, -.01), (.23, -.03), (.245, -.045)], 1, 1, 30); R = H.euler(0, -90, 0); p.free(((R @ V.T).T + c0, F, U), 'shield', bias=.35); p.tint.update(shield=3); p.cut('shield', lambda r: (np.abs(r[:, 2] - .195) < .0060) | (np.abs(r[:, 2] - .075) < .0060)); return p, {}


# 6 ------------------------------------------------ the people around you
SIT = dict(root=(0, .06, -.50), pelvis=(0, 0, 0), spine=d(0, -.04, 1), neck=(d(0, -.12, 1), 0), head=(d(0, -.02, 1), 0), legL=dict(d=(d(.18, -1, .02), d(.02, .05, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.18, -1, .0), d(-.02, .20, -1)), end=d(-.1, -1, -.3)), armL=dict(to=(.17, -.25, .60), pole=(.7, .4, .75), end=d(-.1, -1, -.35)), armR=dict(to=(-.17, -.27, .60), pole=(-.7, .4, .75), end=d(.1, -1, -.35)), gripL=.35, gripR=.35)


def shawl(p, name='shawl', low=.98):
    """A heavy cloth over one shoulder and across the lap."""
    k = p.k; s = near(p); p.cloth(name, ('torso', 'armL' if s > 0 else 'armR'), lambda x, y, z: (z > low * k) & (z < 1.485 * k) & ((s * x > -.05 + .20 * (1.45 * k - z)) & (np.abs(x) < .27 * k)), .030)
    p.cut(name, lambda r: ((np.abs(fr((r[:, 1] * 1.0 + r[:, 2] * .55 + np.abs(r[:, 0]) * .5) / .058)) < .050) & (np.abs(r[:, 0]) < .235 * k)) | (np.abs(np.abs(r[:, 0]) - .247 * k) < .0040)); return p


def elder(t, who=0):
    """The old men of the court, who look at the floor."""
    B = dict(SIT, spine=d(0, -.20, 1), neck=(d(0, -.62, 1), 0), head=(d(0, -.98, 1), 0))
    p = Pup(mix(SIT, B, t), 80, muscle='average', age='old'); dhoti(p, hem=.22, wide=.055); fan(p, low=.62); jewels(p, thread=who != 0, feet=False); shawl(p); p.tint.update(shawl=(1, 4, 2)[who], crown=3); earring(p); eye(p, closed=t > .45)
    if who == 0: beard(p, 1., long=.06); hair(p); crown(p, tall=1.)
    if who == 1: beard(p, 1., long=.26); hair(p, .20); crown(p, tall=.66)
    if who == 2:
        beard(p, .95, long=.13); hair(p, .02, cap=True); k = p.k
        for c, r in (((0, .010, 1.755), .048), ((0, .012, 1.800), .034)): p.on('head', ball(d(*c) * k, r * k, 14), 'bun')
        p.cloth('hb', ('head',), lambda x, y, z: np.abs(z - 1.675 * k + .12 * (y + .05)) < .012, .018)
    return p, {}


def vikarna(t):
    """The youngest of the brothers, and the only one who gets up."""
    M = dict(root=(0, -.06, -.26), pelvis=(16, 0, 0), spine=d(0, -.36, 1), neck=(d(0, -.12, 1), 0), head=(d(0, .06, 1), 0), legL=dict(d=(d(.12, -.92, -.62), d(.02, .42, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.12, -.85, -.70), d(-.02, .50, -1)), end=d(-.1, -1, -.3)), armL=dict(to=(.20, -.46, .80), pole=(.8, .2, .9), end=d(0, -1, -.3)), armR=dict(to=(-.20, -.50, 1.10), pole=(-.8, .2, .9), end=d(0, -1, .2)), gripL=.4, gripR=.3)
    B = dict(STAND, spine=d(0, .0, 1), neck=(d(0, -.06, 1), 0), head=(d(0, .08, 1), 0), armR=dict(to=(-.16, -.36, 1.86), pole=(-.8, -.3, 1.35), end=d(.0, -.2, 1)), armL=dict(to=(.22, -.18, .90), pole=(.8, .5, 1.0), end=d(0, -.4, -1)), gripL=.6, gripR=.05)
    A = dict(SIT, neck=(d(0, -.35, 1), 0), head=(d(0, -.40, 1), 0)); e = mix(A, M, t * 2) if t < .5 else mix(M, B, t * 2 - 1); p = Pup(e, -76, muscle='average'); dhoti(p); fan(p, low=L(.60, .42, t)); belt(p); jewels(p); hair(p); earring(p); eye(p, closed=t < .2); crown(p, tall=.80); ends(p, -.6 + t, l=.8); p.tint.update(crown=3, endsa=3, endsb=3, belt=3); return p, {}


def draupadi(t=0):
    """Alone in the middle, with her back to us."""
    e = dict(spine=d(0, .02, 1), neck=(d(0, -.04, 1), 0), head=(d(0, .06, 1), -16), legL=dict(d=(d(.03, -.02, -1), d(.0, .06, -1)), end=d(.1, -1, -.3)), legR=dict(d=(d(-.03, .0, -1), d(.0, .06, -1)), end=d(-.1, -1, -.3)), armL=dict(d=(d(.32, .02, -1), d(.10, -.12, -1)), end=d(.0, -.1, -1)), armR=dict(d=(d(-.40, .05, -1), d(-.55, -.55, .55)), end=d(-.3, -.5, .7)), gripL=.35, gripR=.10)
    p = Pup(e, 172, gender='female', muscle='average'); k = p.k; c = d(0, -.03, 0)
    V, F, U = lathe([(1.62, .020), (1.58, .05), (1.40, .30), (1.22, .60), (1.20, .82), (1.00, 1.00), (.90, 1.06)], .150 * k, .125 * k, 40, c); V[:, 2] *= 1; a = U[:, 0]; w = 1 + .045 * np.sin(a * 11) * np.clip((.85 - U[:, 1]) / .8, 0, 1); V[:, 0] = c[0] + (V[:, 0] - c[0]) * w; V[:, 1] = c[1] + (V[:, 1] - c[1]) * w; V[:, 2] *= k; p.on('pelvis', (V, F, U), 'skirt')
    p.cut('skirt', lambda r: ((np.abs(fr(r[:, 0] * 11 / 2 / math.pi)) < .040 * np.clip((.90 - r[:, 1]) / .35, 0, 1)) & (r[:, 1] > .125)) | (np.abs(r[:, 1] - .108) < .0042) | (np.abs(r[:, 1] - .045) < .0042) | dots(r[:, 0] * .23, r[:, 1] - .0765, .042, 9., .0095)); p.cloth('blouse', ('torso', 'armL', 'armR'), lambda x, y, z: (z > 1.20 * k) & (z < 1.46 * k) & (np.abs(x) < .235 * k), .012); p.cut('blouse', lambda r: np.abs(np.abs(r[:, 0]) - .222 * k) < .0035); jewels(p, thread=False, neck=False, feet=False)
    # hair, let down, and not to be tied again until this is answered
    H_ = [((0, -.030, 1.615), (.088, .105, .115)), ((0, .045, 1.53), (.098, .060, .10)), ((0, .085, 1.42), (.118, .050, .11)), ((0, .105, 1.29), (.128, .045, .13)), ((.004, .110, 1.15), (.122, .042, .14)), ((.010, .105, 1.02), (.100, .038, .13)), ((.016, .105, .91), (.068, .032, .11)), ((.022, .100, .83), (.034, .026, .08))]
    for q, r in H_: p.on('spine_03' if q[2] < 1.5 else 'head', ball(d(*q) * k, d(*r) * k, 18), 'hair')
    for i in range(7):
        x = (i - 3) * .030; p.marks.append(('line', [p.pt3('spine_03' if z < 1.5 else 'head', d(x * (1 + .35 * math.sin((1.62 - z) * 3.2)) * (1 if z > 1.0 else (z - .80) / .2) + .008 * math.sin(z * 14 + i) + .010, .16, z) * k) for z in np.linspace(1.60 - .02 * abs(i - 3), .93 + .05 * abs(i - 3), 16)] + [p.pt3('head', d(0, 0, 1.6)), p.pt3('head', d(0, 0, 1.6 + .0062))], 0))
    V, F, U = ribbon([p.pt3('spine_03', d(.16, .06, 1.455) * k), p.pt3('spine_03', d(.19, .15, 1.32) * k), p.pt3('pelvis', d(.22, .17, 1.05) * k), p.pt3('pelvis', d(.25, .19, .78) * k), p.pt3('pelvis', d(.27, .20, .52) * k)], lambda t: .10 + .09 * t, up=(1, 0, 0)); p.free((V, F, U), 'pallu'); p.cut('pallu', edge()); LL = U[:, 0].max(); p.cut('pallu', lambda r: ((np.abs(fr(r[:, 1] / r[:, 2] * 4)) * r[:, 2] / 4 < .0026) & (r[:, 0] > .10) & (r[:, 0] < LL - .09)) | (np.abs(LL - r[:, 0] - .070) < .004) | dots(r[:, 1], LL - r[:, 0] - .046, .034, 9., .0078) | (np.abs(LL - r[:, 0] - .022) < .004)); p.tint.update(skirt=1, pallu=1, blouse=1); return p, {}


# 7 ------------------------------------------------ defeat, time and becoming
def loin(p):
    k = p.k; p.cloth('loin', ('torso', 'legL', 'legR'), lambda x, y, z: (z > .74 * k) & (z < 1.03 * k), lambda x, y, z: .016 + .040 * np.clip((1.0 * k - z) / (.26 * k), 0, 1)); p.cut('loin', lambda r: ((np.abs(fr(np.arctan2(r[:, 0], -r[:, 1]) * 9 / 2 / math.pi)) < .05) & (r[:, 2] < .96 * k)) | (np.abs(r[:, 2] - .985 * k) < .0040)); p.cloth('hair', ('head',), lambda x, y, z: (z > 1.690 * k) | ((y > -.04 * k) & (z > 1.545 * k)) | ((y > -.080 * k) & (z > 1.64 * k)), .017); hairline(p); beard(p, 1.06, long=.09); eye(p, .95); p.tint.update(loin=1); return p


def push(t):
    """Sisyphus going up. One stride is t 0..1."""
    a = 2 * math.pi * t; s, c = math.sin(a), math.cos(a); leg = lambda s, c, x: dict(d=(d(x, -.10 - .62 * s, -1), d(x * .4, .62 - .36 * s + .45 * max(0, c), -1)), end=d(x, -1, -.35 - .5 * max(0, c)))
    p = Pup(dict(root=(0, 0, -.16 + .012 * math.cos(2 * a)), pelvis=(34, 0, 0), spine=d(0, -.86, 1), neck=(d(0, -.80, 1), 0), head=(d(0, -.50, 1), 0), legL=leg(s, c, .07), legR=leg(-s, -c, -.07), armL=dict(d=(d(.10, -1, .40), d(-.04, -1, .62)), end=d(0, -.35, 1)), armR=dict(d=(d(-.10, -1, .12), d(.04, -1, .42)), end=d(0, -.35, 1)), gripL=.0, gripR=.0), 84, muscle='max'); loin(p); return p, dict(hand=(p.P.tip('hand_l') + p.P.tip('hand_r')) / 2, hip=p.P.P['pelvis'])


def walk(t):
    """And going back down, in no hurry."""
    a = 2 * math.pi * t; s, c = math.sin(a), math.cos(a); leg = lambda s, c, x: dict(d=(d(x, -.40 * s - .05, -1), d(x * .4, -.36 * s + .22 + .38 * max(0, c), -1)), end=d(x, -1, -.3 - .3 * max(0, c)))
    p = Pup(dict(root=(0, 0, -.022), pelvis=(0, 0, 0), spine=d(0, -.02, 1), neck=(d(0, -.16, 1), 0), head=(d(0, -.12, 1), 0), legL=leg(s, c, .05), legR=leg(-s, -c, -.05), armL=dict(d=(d(.14, .34 * s, -1), d(.02, .30 * s - .28, -1)), end=d(0, -.2, -1)), armR=dict(d=(d(-.14, -.34 * s, -1), d(-.02, -.30 * s - .28, -1)), end=d(0, -.2, -1)), gripL=.45, gripR=.45), -82, muscle='max'); loin(p); return p, {}


# 8 ------------------------------------------------ act as you wish
def archer(t):
    """He is on his feet again. t up to .8 draws the string, after that it is gone."""
    q = ss(0, .72, t); rel = ss(.80, .90, t); up = L(.05, .52, ss(.0, .55, t))
    A = dict(root=(0, 0, -.045), pelvis=(0, 0, 0), spine=d(L(.03, -.13, q), 0, 1), neck=(d(L(.05, -.02, q), -.03, 1), 26), head=(d(L(.06, -.05, q), -.02, 1), 52), legL=dict(d=(d(.40, -.10, -1), d(.24, .04, -1)), end=d(1, -.35, -.28)), legR=dict(d=(d(-.36, .02, -1), d(-.30, .10, -1)), end=d(-1, -.55, -.28)))
    sh = 1.42; ar = H.unit(d(1, -.10, up)); A['armL'] = dict(d=(ar + d(0, 0, -.12 * (1 - q)), ar + d(0, 0, .04)), end=ar); p0 = Pup(A, 10, muscle='max'); g = p0.P.tip('hand_l'); c0 = p0.P.P['upperarm_l']; n = H.unit(g - c0); pull = L(.22, .66, q); h = g - n * pull; h[1] = min(h[1], -.175); h = h + d(-.20, .0, -.02) * rel
    A['armR'] = dict(to=tuple(h), pole=tuple(h + d(-.7, .06, .16 - .24 * (1 - q))), end=n); A['gripR'] = L(1.15, .35, rel); A['gripL'] = 1.15; p = Pup(A, 10, muscle='max'); hero(p, sway=.6, qs=-1, low=.40); p.tint.update(endsa=1, endsb=1, fan=1); p.bow = (p.P.tip('hand_l'), p.P.tip('hand_r'), n, q * (1 - ss(.80, .84, t)), t >= .80); return p, dict(grip=p.P.tip('hand_l'), nock=p.P.tip('hand_r'), sh=p.P.P['upperarm_l'])


def slater(t=0):
    """The boy who carried a factory in his head: a cut-out bust, the way they made portraits in his day."""
    V = H.body(muscle='min', extra=[('head/head-age-decr', 1.), ('nose/nose-curve-concave', .8), ('nose/nose-base-up', .5), ('chin/chin-prominent-decr', .3), ('head/head-back-scale-depth-incr', .5)])
    p = Pup(dict(STAND, neck=(d(0, -.20, 1), 0), head=(d(0, .10, 1), 0), armL=dict(d=(d(.16, .10, -1), d(0, .1, -1))), armR=dict(d=(d(-.16, .10, -1), d(0, .1, -1)))), -90, V0=V); k = p.k; p.S = 2100
    p.L = [l for l in p.L if l[0] in ('head', 'torso', 'armL', 'armR')]; keep = lambda V, F: F[(V[F][:, :, 2] > 1.12 * k).all(1)]; p.L = [(n, v, keep(v, f), u, s_, b) for n, v, f, u, s_, b in p.L]
    p.cloth('coat', ('torso', 'armL', 'armR'), lambda x, y, z: (z > 1.05 * k) & (z < 1.478 * k), .022); g = lambda y, z: p.pt3('spine_03', d(-.19 * near(p) * -1, y, z) * k)
    # a turned-down collar, a neckcloth and its frill
    C = [(-.052, 1.452), (-.030, 1.500), (.010, 1.545), (.050, 1.560), (.074, 1.548), (.082, 1.500), (.080, 1.452), (.050, 1.420), (.000, 1.405), (-.035, 1.418)]; p.on('spine_03', flat(smooth2(C, 6), lambda y, z: d(.16 * near(p), y, z) * k), 'collar', bias=.02); p.cut('collar', lambda r: np.abs(np.hypot(r[:, 0] - .012, (r[:, 1] - 1.485) * .92) - .056) < .0011)
    N = [(-.098, 1.512), (-.060, 1.530), (-.018, 1.548), (.012, 1.544), (-.008, 1.490), (-.040, 1.448), (-.078, 1.448), (-.092, 1.480)]; p.on('neck_01', flat(smooth2(N, 6), lambda y, z: d(.12 * near(p), y, z) * k), 'stock', bias=.0); p.cut('stock', lambda r: (np.abs(r[:, 1] - 1.500 - .32 * (r[:, 0] + .05)) < .0009) | (np.abs(r[:, 1] - 1.476 - .32 * (r[:, 0] + .05)) < .0009))
    J = [(-.082, 1.462), (-.066, 1.470), (-.052, 1.456), (-.070, 1.420), (-.076, 1.380), (-.096, 1.338), (-.112, 1.352), (-.126, 1.372), (-.132, 1.402), (-.122, 1.420), (-.118, 1.440), (-.100, 1.446)]; p.on('spine_03', flat(smooth2(J, 5), lambda y, z: d(.17 * near(p), y, z) * k), 'frill', bias=.03); p.cut('frill', lambda r: np.abs(fr(np.arctan2(r[:, 0] + .070, 1.462 - r[:, 1]) * 5.4)) * np.hypot(r[:, 0] + .07, 1.462 - r[:, 1]) / 5.4 < .0008)
    p.cut('coat', lambda r: (np.abs((r[:, 1] + .062 * k) * .92 - (r[:, 2] - 1.42 * k) * .30) < .0013) & (r[:, 2] < 1.40 * k))
    for z in (1.335, 1.275, 1.215): q_ = g(-.092 + (1.40 - z) * -.02, z); p.marks.append(('dot', [q_, q_ + d(0, 0, .0085)], 0)); p.marks.append(('dot', [q_, q_ + d(0, 0, .0052)], 1))
    p.cloth('hair', ('head',), lambda x, y, z: (z > 1.703 * k) | ((y > -.040 * k) & (z > 1.545 * k)) | ((y > -.078 * k) & (z > 1.660 * k)), .013); hairline(p, w=.0034, P=[(-.128, 1.728), (-.108, 1.706), (-.092, 1.690), (-.086, 1.664), (-.074, 1.638), (-.054, 1.622), (-.044, 1.600), (-.048, 1.576)])
    for i, (c, r) in enumerate((((0, .056, 1.560), (.040, .026, .030)), ((0, .078, 1.505), (.030, .019, .050)), ((0, .086, 1.440), (.024, .016, .050)), ((0, .090, 1.385), (.012, .009, .034)))): p.on('head' if i < 2 else 'neck_01', ball(d(*c) * k, d(*r) * k, 24), 'tail')
    bow_ = [[(.0, .0), (.030, .030), (.066, .040), (.074, .010), (.060, -.014), (.028, -.008)], [(.0, -.002), (.018, -.040), (.030, -.088), (.050, -.078), (.058, -.090), (.054, -.040), (.024, -.006)]]
    for B_ in bow_: p.on('head', flat(smooth2(B_, 5), lambda x, y: d(.05 * near(p), .066 + x, 1.545 + y) * k), 'ribbon', bias=.02)
    p.on('head', ball(d(.05 * near(p), .066, 1.545) * k, d(.01, .014, .019) * k, 16), 'knot', bias=.05); p.cut('ribbon', lambda r: (np.abs(r[:, 1] - r[:, 0] * .55) < .0009) & (r[:, 0] > .018) & (r[:, 0] < .058))
    p.ids += [('coat', 'armL'), ('coat', 'armR'), ('coat', 'torso'), ('head', 'neck'), ('torso', 'head'), ('hair', 'tail')]; eye(p, .90); q = lambda y, z: p.pt3('head', d(-.09 * near(p) * -1, y, z) * k)
    # the bust line
    M = [(.40, 1.36), (.128, 1.345), (.105, 1.275), (.045, 1.205), (-.030, 1.170), (-.095, 1.185), (-.150, 1.235), (-.165, 1.262), (-.40, 1.30), (-.40, .80), (.40, .80)]; p.marks.append(('poly', [g(a, b) for a, b in [M[0]] + smooth2(M[1:8] + M[7:0:-1], 5)[:35] + M[8:]], 0))
    # the opening into his head
    P = [(-.070, 1.694), (-.046, 1.716), (-.010, 1.722), (.026, 1.708), (.048, 1.680), (.056, 1.645), (.048, 1.612), (.024, 1.592), (-.006, 1.592), (-.026, 1.608), (-.036, 1.632), (-.054, 1.652), (-.070, 1.670)]; w = smooth2(P, 7); p.marks.append(('poly', [q(a, b) for a, b in w], 0)); p.tint.update(coat=2, collar=2, stock=4, frill=4, ribbon=1, knot=1); return p, dict(brain=q(0., 1.660), front=q(-.082, 1.680), back=q(.056, 1.645), top=q(-.014, 1.722))


CAST = dict(slater=(slater, 1), arjuna=(arjuna, 16), krishna=(krishna, 14), bhishma=(bhishma, 1), alexander=(alexander, 12), trooper=(trooper, 8), abhimanyu=(abhimanyu, 12), march=(march, 6), elder0=(lambda t: elder(t, 0), 6), elder1=(lambda t: elder(t, 1), 6), elder2=(lambda t: elder(t, 2), 6), vikarna=(vikarna, 12), draupadi=(draupadi, 1), push=(push, 12), walk=(walk, 12), archer=(archer, 18))
LOOP = {'march', 'push', 'walk'}


def one(a):
    n, i = a; f, N = CAST[n]; t = i / N if n in LOOP else (i / (N - 1) if N > 1 else 0.); p, an = f(t); fine = p.S / S; p.sheet(line=.0115 / fine ** .8); y = p.layers(small=26 * fine); r = [q for c in sorted(y) for q in y[c]]; b = p.rings(p.full, tol=.9, small=200); q = {k: [round(float(x), 4) for x in p.proj(v)[:2]] for k, v in an.items()}
    if hasattr(p, 'bow'):
        g, h, u, dr, gone = p.bow; g, h, u = (p.proj(v)[:2] for v in (g, h, u)); u = H.unit(u) if len(u) == 3 else u / np.linalg.norm(u); R = np.array([[u[0], -u[1]], [u[1], u[0]]]); w, a, b, _ = bow(dr); at = lambda v: R @ np.asarray(v, float) + g; a, b = at(a), at(b); from shapely.geometry import LineString
        m = (a + b) / 2 if gone else (h if dr > .06 else (a + b) / 2); y[5] = [np.array([at(v) for v in c]) for c in w]; y[6] = [np.array(LineString([a, m, b]).buffer(.0036).exterior.coords)[:-1]]; q['ang'] = [round(float(math.atan2(u[1], u[0])), 4), 0.]
    o = dict(r=[np.round(x, 4).tolist() for x in r], y={c: [np.round(x, 4).tolist() for x in y[c]] for c in y}, b=[np.round(x, 4).tolist() for x in b], a=q); os.makedirs('pup', exist_ok=True); json.dump(o, open('pup/%s-%02d.json' % (n, i), 'w')); return n, i, len(r), sum(len(x) for x in r)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('names'); ap.add_argument('--sheet'); ap.add_argument('--only'); ap.add_argument('--k', type=float, default=230); ap.add_argument('--cols', type=int, default=8); a = ap.parse_args(); names = list(CAST) if a.names == 'all' else a.names.split(','); t0 = time.time()
    J = [(n, i) for n in names for i in range(CAST[n][1]) if not a.only or i in map(int, a.only.split(','))]
    from multiprocessing import Pool
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    print(len(R), 'frames', round(time.time() - t0, 1), 's; points', {n: max(q[3] for q in R if q[0] == n) for n in names})
    if a.sheet:
        T = []; w, h = int(a.k * 1.75), int(a.k * 2.25)
        for n, i in J: Y = json.load(open('pup/%s-%02d.json' % (n, i)))['y']; Y = {int(c): [np.array(x) for x in Y[c]] for c in Y}; x0 = np.concatenate([x for c in Y for x in Y[c]]); z = a.k * (2.6 if n == 'slater' else 1); lift = 1.05 if n == 'slater' else 0; PAL = {0: (110, 60, 20) if n in ('krishna', 'vikarna') else (26, 22, 20), 1: (27, 31, 168), 2: (110, 60, 20), 3: (30, 130, 200), 4: (220, 232, 240)}; T.append(view([([q - [0, lift] for q in Y[c]], w / 2 - (x0[:, 0].min() + x0[:, 0].max()) / 2 * z, PAL[c], z / a.k) for c in Y], w=w, h=h, k=a.k, ground=22, back=((.5, .5), .40, (53, 165, 227)), ss_=2))
        while len(T) % a.cols: T.append(np.full_like(T[0], 40))
        cv2.imwrite(a.sheet, np.vstack([np.hstack(T[i:i + a.cols]) for i in range(0, len(T), a.cols)]))
