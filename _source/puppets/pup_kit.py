"""What the puppets wear and carry."""
from pup import *


def fr(u, off=0.): return (u + off) % 1. - .5
def dots(u, v, pu, pv, r, ou=0., ov=0.): return np.hypot(fr(u / pu, ou + .5) * pu, fr(v / pv, ov + .5) * pv) < r
def smooth(P, n=8):
    """Catmull-Rom through points."""
    P = [np.asarray(p, float) for p in P]; Q = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(Q) - 2):
        for j in range(n):
            t = j / n; a, b, c, e = Q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - 3 * c + e - a) * t ** 3))
    return o + [P[-1]]
def ribbon(path, w, up=(0, 0, 1), twist=0., n=8):
    P = smooth(path, n); V, F, U = [], [], []; L = 0; m = len(P)
    for i, p in enumerate(P):
        t = H.unit(P[min(i + 1, m - 1)] - P[max(i - 1, 0)]); u = np.asarray(up, float); u = H.unit(u - (u @ t) * t); u = H.rot(t, twist * i / (m - 1)) @ u; L += np.linalg.norm(p - P[i - 1]) if i else 0; ww = w(i / (m - 1)) if callable(w) else w
        for k in range(5): q = (k / 4 - .5) * ww; V.append(p + u * q); U.append((L, q, ww))
    for i in range(m - 1):
        for k in range(4): a = i * 5 + k; F += [(a, a + 1, a + 6), (a, a + 6, a + 5)]
    U = np.array(U); return np.array(V), np.array(F), U
def edge(o=.009, w=.0055):
    """A thin line cut along both edges of a ribbon."""
    return lambda r: np.abs(np.abs(r[:, 1]) - (r[:, 2] / 2 - o - w / 2)) < w / 2


HC = d(0, -.050, 0)      # the axis of the head


def near(p): return -1 if math.sin(p.yaw) > 0 else 1      # which of the two sides we see


def dhoti(p, hem=.34, wide=.045, waist=1.045, pleats=9, lines=True, names=('dhL', 'dhR', 'dhH'), base=.013, border=True):
    k = p.k; hem *= k; waist *= k; z1 = .80 * k; o = lambda x, y, z: base + wide * np.clip((waist - z) / (waist - hem), 0, 1) ** 1.25
    p.cloth(names[2], ('torso', 'legL', 'legR'), lambda x, y, z: (z > z1 - .05) & (z < waist), o)
    for q, (nm, leg) in enumerate(((names[0], 'legL'), (names[1], 'legR'))):
        p.cloth(nm, (leg,), lambda x, y, z: (z > hem) & (z < z1 + .10), o); b = 'thigh_' + 'lr'[q]
        if lines:
            def f(r, b=b, q=q):
                a = p.around(b, r) / (2 * math.pi) * pleats; i = np.floor(a); z = r[:, 2]; top = (z1 - .06 * k) - .17 * k * ((i * 7 + q * 3) % 5) / 4; w = .0052 * np.clip((top - z) / .16, 0, 1) ** .7; low = hem + (.075 if border else .012) * k; return (np.abs(fr(a)) * .56 / pleats < w) & (z > low) & (z < top)
            p.cut(nm, f)
        if border:
            def g(r, b=b):
                z = r[:, 2] - hem; a = p.around(b, r) * .092; return ((z > .013) & (z < .0205)) | ((z > .050) & (z < .0575)) | (dots(a, z - .0352, .031, 9., .0072))
            p.cut(nm, g)
    p.ids += [(names[0], names[2]), (names[1], names[2])]; return p


def fan(p, w=(.07, .20), low=.42, waist=1.03, y=-.03, name='fan', n=5):
    """The pleats that hang in front."""
    k = p.k; a = p.pt3('pelvis', d(0, -.118 - .02, waist * k)); kn = (p.P.P['calf_l'] + p.P.P['calf_r']) / 2; dn = d(a[0], a[1] + y, a[2] - (waist - low) * k); m = (a + dn) / 2 + d(0, -.03, 0); fwd = p.P.G['pelvis'] @ d(1, 0, 0)
    V, F, U = ribbon([a, m, dn], lambda t: w[0] + (w[1] - w[0]) * t ** .8, up=fwd, n=10); p.free((V, F, U), name); L = U[:, 0].max()
    return p.cut(name, lambda r: ((np.abs(fr(r[:, 1] / r[:, 2] * n)) * r[:, 2] / n < .0028) & (r[:, 0] > .06) & (r[:, 0] < L - .060)) | ((L - r[:, 0] > .012) & (L - r[:, 0] < .0195)) | ((L - r[:, 0] > .044) & (L - r[:, 0] < .0515)) | dots(r[:, 1], L - r[:, 0] - .0318, .029, 9., .0062))


def belt(p, z=1.045, h=.050, off=.020, name='belt', knot=True, dot=True):
    k = p.k; z *= k; p.cloth(name, ('torso', 'legL', 'legR'), lambda x, y, q: np.abs(q - z) < h / 2 + .006, off)
    if dot: p.cut(name, lambda r: dots(np.arctan2(r[:, 0], -r[:, 1] - .01) * .15, r[:, 2] - z, .034, 9., .0085))
    return p


def sash(p, path, w=.095, up=(0, 0, 1), twist=0., name='sash', n=9, tip=True):
    V, F, U = ribbon(path, w, up, twist, n); L = U[:, 0].max(); p.free((V, F, U), name); p.cut(name, edge())
    if tip: p.cut(name, lambda r: ((L - r[:, 0]) > .030) & ((L - r[:, 0]) < .037) | dots(r[:, 1], L - r[:, 0] - .052, .026, 9., .0058) | ((L - r[:, 0]) > .067) & ((L - r[:, 0]) < .074))
    return p


def ends(p, sway=0., w=.07, l=1., bone='pelvis', y=.10, z=1.03, name='ends'):
    """The two loose ends of a waist sash, behind."""
    k = p.k; q = lambda a, b, c: p.pt3(bone, d(a, b, c) * k); s = sway
    sash(p, [q(.05, y - .05, z), q(.05, y + .06 * l, z - .02), q(.04, y + (.17 + .02 * s) * l, z - .10 * l), q(.03, y + (.27 + .05 * s) * l, z - (.10 - .07 * s) * l), q(.02, y + (.39 + .05 * s) * l, z - (.17 - .12 * s) * l)], lambda t: w * (.62 + .5 * t), up=(0, .5, 1), name=name + 'a')
    sash(p, [q(-.05, y - .05, z - .01), q(-.05, y + .05 * l, z - .10 * l), q(-.04, y + (.11 + .03 * s) * l, z - .24 * l), q(-.03, y + (.21 + .05 * s) * l, z - (.33 - .04 * s) * l), q(-.02, y + (.29 + .06 * s) * l, z - (.45 - .08 * s) * l)], lambda t: w * (.62 + .5 * t), up=(0, 1, .6), name=name + 'b'); return p


def jewels(p, thread=True, neck=True, arms=True, feet=True):
    J, k = p.J, p.k
    if neck:
        c = d(0, -.03, 1.475 * k)
        def f(r):
            q = np.hypot(r[:, 0], (r[:, 2] - c[2]) * 1.05); fnt = r[:, 1] < -.02; return fnt & (((q > .098) & (q < .1055)) | ((q > .146) & (q < .1535)) | ((np.abs(q - .1262) < .0068) & (np.abs(fr(np.arctan2(r[:, 0], c[2] - r[:, 2]) * .126 / .027)) * .027 < .0068)))
        p.cut('torso', f)
    if thread:
        u = H.unit(d(-.62, 0, -1)); n = H.unit(np.cross(u, (0, 1, 0))); a0 = d(.10, 0, 1.45 * k); p.cut('torso', lambda r: (np.abs((r - a0) @ n) < .0034) & (r[:, 2] < 1.43 * k))
    if arms:
        for q, nm in (('l', 'armL'), ('r', 'armR')):
            ua, la = p.along('upperarm_' + q, p.V0), 0
            U_, L_ = np.linalg.norm(p.P.T0['upperarm_' + q] - J['upperarm_' + q]), np.linalg.norm(p.P.T0['lowerarm_' + q] - J['lowerarm_' + q])
            def f(r, q=q, U_=U_, L_=L_):
                t = p.along('upperarm_' + q, r); v = p.along('lowerarm_' + q, r); a = p.around('upperarm_' + q, r) * .045
                return ((np.abs(t - U_ * .52) < .0036) | (np.abs(t - U_ * .52 - .034) < .0036) | ((np.abs(t - U_ * .52 - .017) < .006) & (np.abs(fr(a / .022)) * .022 < .006))) & (t < U_ * .8) | (np.abs(v - L_ + .052) < .0034) | (np.abs(v - L_ + .028) < .0034)
            p.cut(nm, f)
    if feet:
        for nm in ('legL', 'legR'): p.cut(nm, lambda r: (np.abs(r[:, 2] - .135 * k) < .0036) | (np.abs(r[:, 2] - .113 * k) < .0036))
    return p


def eye(p, size=1., closed=False, brow=True):
    """The long eye every shadow puppet has."""
    x = .040 * near(p); k = p.k; q = lambda y, z: p.pt3('head', d(x * k, y * k, z * k)); y0, z0 = -.139, 1.628; w, h = .052 * size, .0165 * size
    if closed:
        p.marks.append(('line', [q(y0 + w * t, z0 - h * (.1 + .9 * math.sin(math.pi * t))) for t in np.linspace(0, 1, 9)] + [q(y0, z0), q(y0, z0 + .0060 * size)], 0))
    else:
        up = [q(y0 + w * t, z0 + h * .62 * math.sin(math.pi * t) ** .8) for t in np.linspace(0, 1, 9)]; lo = [q(y0 + w * t, z0 - h * .5 * math.sin(math.pi * t)) for t in np.linspace(1, 0, 9)]; p.marks.append(('poly', up + lo, 0)); c = q(y0 + w * .36, z0 + h * .1); p.marks.append(('dot', [c, c + d(0, 0, .0066 * size)], 1))
    if brow: p.marks.append(('line', [q(y0 - .004 + w * 1.18 * t, z0 + .0185 + .0085 * math.sin(math.pi * (.1 + .75 * t))) for t in np.linspace(0, 1, 9)] + [q(y0, z0), q(y0, z0 + .0050 * size)], 0))
    return p


CROWN = [(1., 1.650), (1.05, 1.655), (1.09, 1.690), (1.02, 1.697), (1.05, 1.715), (1.00, 1.745), (.86, 1.775), (.80, 1.785), (.80, 1.795), (.72, 1.820), (.56, 1.850), (.50, 1.856), (.50, 1.866), (.34, 1.890), (.20, 1.902), (.24, 1.915), (.20, 1.930), (.07, 1.940), (.015, 1.965)]
def crown(p, prof=CROWN, tall=.94, name='crown', tilt=-9, cuts=True, up=.016):
    k = p.k; z0 = prof[0][1]; pr = [(r, (z0 + (z - z0) * tall) * k) for r, z in prof]; V, F, U = lathe(pr, .074 * k, .100 * k, 30, HC * k); R = H.euler(tilt); c = d(0, -.05, z0) * k; V = (R @ (V - c).T).T + c + d(0, .004, up) * k; p.on('head', (V, F, U), name)
    if cuts:
        Z = lambda z: (z0 + (z - z0) * tall) * k
        p.cut(name, lambda r: (np.abs(r[:, 1] - Z(1.6935)) < .0036) | (np.abs(r[:, 1] - Z(1.790)) < .0036) | (np.abs(r[:, 1] - Z(1.861)) < .0034) | dots(r[:, 0] * .10, r[:, 1] - Z(1.672), .031, 9., .0078) | ((np.abs(fr(r[:, 0] * 10 / 2 / math.pi)) < .055 + .30 * np.clip(1 - np.abs(r[:, 1] - Z(1.738)) / (.030 * tall), 0, 1) * 0 + .0) & (r[:, 1] > Z(1.703)) & (r[:, 1] < Z(1.779))) | ((np.abs(fr(r[:, 0] * 8 / 2 / math.pi, .5)) < .06) & (r[:, 1] > Z(1.803)) & (r[:, 1] < Z(1.848))))
    return p


def hair(p, long=.10, name='hair', cap=False, lines=True):
    """Locks at the back of the neck."""
    k = p.k; P = [((0, .012, 1.600), (.078, .062, .085)), ((0, .040, 1.535), (.075, .046, .055)), ((0, .058, 1.485 - long * .2), (.080, .040, .050)), ((0, .066, 1.45 - long * .7), (.074, .032, .045 + long * .35))]
    for i, (c, r) in enumerate(P): p.on('head' if i < 2 else 'neck_01', ball(d(*c) * k, d(*r) * k, 16), name)
    if cap: p.cloth(name, ('head',), lambda x, y, z: (z > 1.690 * k) | ((y > -.045 * k) & (z > 1.555 * k)) | ((y > -.080 * k) & (z > 1.64 * k)), .013); hairline(p)
    if lines: p.cut(name, lambda r: np.zeros(len(r), bool))
    return p


HL = [(-.134, 1.722), (-.112, 1.700), (-.088, 1.684), (-.076, 1.660), (-.066, 1.636), (-.050, 1.622), (-.042, 1.598), (-.050, 1.572)]
def hairline(p, P=HL, w=.0046, x=.082):
    """One clean line where the hair begins."""
    k = p.k; s = near(p); q = lambda y, z: p.pt3('head', d(s * x, y, z) * k); C = smooth([d(a, b, 0) for a, b in P], 5); p.marks.append(('line', [q(c[0], c[1]) for c in C] + [q(0, 1.6), q(0, 1.6 + w)], 0)); p.ids += [('hair', 'head')]; return p


def face(p):
    """Nose and mouth, for a head that is turning towards us."""
    k = p.k; c = math.cos(p.yaw); q = lambda x, y, z: p.pt3('head', d(x, y, z) * k); s = near(p); w = lambda a: [q(0, 0, 1.6), q(0, 0, 1.6 + a)]
    if abs(c) < .34: return p
    p.marks.append(('line', [q(s * .012, -.158, 1.594), q(s * .016, -.156, 1.584), q(s * .006, -.166, 1.578), q(-s * .010, -.158, 1.580)] + w(.0042), 0)); p.marks.append(('line', [q(x, -.150 + 6 * x * x, 1.5535 + 2.2 * abs(x) * abs(x)) for x in np.linspace(-.022, .022, 7)] + w(.0044), 0))
    x = -.034 * s; y0, z0, h = -.136, 1.626, .0165; e = lambda t, v: q(x + (t - .5) * .040, y0 + .014 * (abs(x + (t - .5) * .040) / .05) ** 2 - .006, z0 + v); up = [e(t, h * .62 * math.sin(math.pi * t) ** .8) for t in np.linspace(0, 1, 9)]; lo = [e(t, -h * .5 * math.sin(math.pi * t)) for t in np.linspace(1, 0, 9)]
    if abs(c) > .42: p.marks.append(('poly', up + lo, 0)); p.marks.append(('dot', [e(.5, .001), e(.5, .001) + d(0, 0, .0064)], 1)); p.marks.append(('line', [e(t, .0195 + .007 * math.sin(math.pi * (.1 + .8 * t))) for t in np.linspace(0, 1, 9)] + w(.0050), 0))
    p.marks.append(('line', [q(0, -.146, 1.632), q(0, -.142, 1.650)] + w(.0050), 0)); return p


def earring(p, r=.016, drop=.030):
    x = near(p) * .090; c = d(x, -.036, 1.572 - drop) * p.k; p.on('head', ball(c, r * p.k, 14), 'ear', bias=.02); q = p.pt3('head', c + d(x * .3, 0, 0)); p.marks.append(('dot', [q, q + d(0, 0, r * .42)], 0)); return p


def beard(p, size=1., name='beard', long=0.):
    k = p.k; V = [((0, -.120, 1.545), (.050, .038, .038)), ((0, -.128, 1.515), (.046, .036, .042)), ((0, -.030 - .055, 1.560), (.074, .050, .034))]
    n = max(1, int(round(long * 30))) if long else 0
    for i in range(n): t = (i + 1) / n; V.append(((0, -.128 - .012 * t, 1.515 - long * t), (.046 * (1 - .60 * t), .038 * (1 - .62 * t), .045 * (1 - .3 * t))))
    for c, r in V: p.on('head', ball(d(*c) * k, d(*r) * k * size, 14), name, bias=.07)
    return p


def moustache(p):
    x = near(p); k = p.k; V, F, U = tube(smooth([d(0, -.158, 1.5725) * k, d(x * .022, -.155, 1.570) * k, d(x * .046, -.140, 1.563) * k, d(x * .062, -.116, 1.572) * k], 4), lambda t: .0066 * (1 - .8 * t)); p.on('head', (V, F, U), 'tash'); return p


def quiver(p, side=1, n=5, tilt=18):
    """On the back, arrows showing above the shoulder."""
    k = p.k; a = d(side * .02, .135, 1.02) * k; b = d(side * .13, .150, 1.47) * k; V, F, U = tube([a + (b - a) * t for t in np.linspace(0, 1, 8)], lambda t: .046 + .012 * t, 14); p.on('spine_03', (V, F, U), 'quiver'); L = np.linalg.norm(b - a)
    p.cut('quiver', lambda r: (np.abs(r[:, 1] - L + .022) < .004) | (np.abs(r[:, 1] - L + .060) < .004) | (np.abs(r[:, 1] - .05) < .004) | dots(r[:, 0] * .054, r[:, 1] - L + .041, .028, 9., .0070) | ((np.abs(fr((r[:, 1] * 9 + r[:, 0] * .5))) < .07) & (r[:, 1] > .07) & (r[:, 1] < L - .08)))
    u = H.unit(b - a)
    for i in range(n):
        q = b + d((i % 2 - .5) * .030, (i - (n - 1) / 2) * .021, 0); t = H.unit(u + d((i % 2 - .5) * .10, (i - (n - 1) / 2) * .055, 0)); l = .20 + .035 * ((i * 3) % 4) / 3; p.on('spine_03', tube([q - t * .05, q + t * l], .0045, 6), 'arrows')
        for s_ in (-1, 1): p.on('spine_03', fletch(q + t * (l - .10), q + t * l, d(0, 1, 0), .022 * s_), 'arrows')
    return p


def fletch(a, b, side, w):
    """One vane of an arrow."""
    a, b = np.asarray(a, float), np.asarray(b, float); t = H.unit(b - a); s = np.asarray(side, float); s = H.unit(s - (s @ t) * t); l = np.linalg.norm(b - a); P = [a, a + t * l * .25 + s * w, b + t * .010 + s * w * .95, b]; return np.array(P), np.array([(0, 1, 2), (0, 2, 3)]), np.zeros((4, 3))


def armour(p, name='mail', hem=.93, arms=True):
    """A coat of scales."""
    k = p.k; p.cloth(name, ('torso', 'armL', 'armR'), lambda x, y, z: (z > hem * k) & (z < 1.475 * k) & (np.abs(x) < .215 * k), lambda x, y, z: .014 + .010 * np.clip((1.05 * k - z) / .12, 0, 1))
    def f(r):
        u, v = np.where(np.abs(r[:, 0]) > -1, np.arctan2(r[:, 0], -r[:, 1] - .0) * .155, 0), r[:, 2]; pu, pv = .052, .040; row = np.floor(v / pv); a = fr(u / pu, .5 * (row % 2)) * pu; b = (v / pv - row) * pv; q = np.hypot(a, (pv * 1.05 - b) * .78); return (np.abs(q - .0275) < .0032) & (v > 1.065 * k) & (v < 1.42 * k)
    p.cut(name, f); p.cut(name, lambda r: (np.abs(r[:, 2] - (hem + .014) * k) < .0036)); return p


# ---- things that are flat to begin with (metres, their own origin), as lists of rings
def poly(P): return [np.array(P, float)]
def geom(g, tol=.0008):
    out = []; g = g.buffer(0)
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        q = q.simplify(tol)
        if q.is_empty: continue
        out.append(np.array(q.exterior.coords)[:-1]); out += [np.array(i.coords)[:-1] for i in q.interiors]
    return out


def bow(draw=0., L=1.62, thick=.030):
    """A double-curved bow, belly towards -x, held at 0,0. draw 0..1. Returns (wood rings, string points, nock x)."""
    from shapely.geometry import LineString, Point
    from shapely.ops import unary_union
    h = L / 2; b = .26 + .20 * draw; P = []
    for t in np.linspace(-1, 1, 65):
        a = abs(t); x = -b * (a ** 1.7) * 1.0 + .055 * math.exp(-(a / .16) ** 2) * 0 - .0; x += .085 * max(0, (a - .80) / .20) ** 1.5; y = math.copysign(h * (a - .06 * a ** 3 - .05 * draw * a), t); P.append((x, y))
    W = lambda a: thick * (.60 + .55 * math.exp(-((a - .45) / .22) ** 2)) * (1 - .55 * max(0, (a - .75) / .25)); g = []
    for i in range(64):
        a = abs(np.linspace(-1, 1, 65)[i] + 1 / 64); g.append(LineString(P[i:i + 2]).buffer(W(a) / 2, cap_style=1))
    g = unary_union(g).union(Point(P[0]).buffer(.017)).union(Point(P[-1]).buffer(.017)); g = g.union(LineString([P[29], P[35]]).buffer(.022, cap_style=2))
    for i in (10, 13, 18, 46, 51, 54, 30, 34): m = d(*P[i]); t = H.unit(d(*P[i + 1]) - d(*P[i - 1])); n = d(-t[1], t[0]); g = g.difference(LineString([m - n * .05, m + n * .05]).buffer(.0042))
    return geom(g), P[0], P[-1], P
