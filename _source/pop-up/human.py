"""Paper people. A public-domain (CC0) MakeHuman body, posed with plain directions, returned as numpy arrays.
Figure space: metres, x = the figure's left, -y = forward, z = up, feet near z=0 at rest."""
import json, gzip, os, math, numpy as np
D = 'work/mh/anny/anny/data/mpfb2/'
_c = {}


def base():
    if 'base' in _c: return _c['base']
    V, F, g = [], {}, None
    for l in open(D + '3dobjs/base.obj'):
        p = l.split()
        if not p: continue
        if p[0] == 'v': V.append([float(x) for x in p[1:4]])
        elif p[0] == 'g': g = p[1]
        elif p[0] == 'f': F.setdefault(g, []).append([int(x.split('/')[0]) - 1 for x in p[1:]])
    _c['base'] = (np.array(V), F)
    return _c['base']


def target(name):
    if name in _c: return _c[name]
    I, X = [], []
    for l in gzip.open(D + 'targets/' + name + '.target.gz', 'rt'):
        if l[0] in '#"' or not l.strip(): continue
        p = l.split(); I.append(int(p[0])); X.append([float(x) for x in p[1:4]])
    _c[name] = (np.array(I, dtype=int), np.array(X, float).reshape(-1, 3))
    return _c[name]


def body(gender='male', age='young', muscle='average', weight='average', extra=()):
    """Vertices of the whole base mesh for one kind of person, in metres."""
    V, _ = base(); V = V.copy()
    T = [('macrodetails/universal-%s-%s-%smuscle-%sweight' % (gender, age, muscle, weight), 1.)]
    T += [('macrodetails/%s-%s-%s' % (r, gender, age), k) for r, k in (('caucasian', .5), ('asian', .3), ('african', .2))]
    for n, k in list(T) + list(extra):
        i, x = target(n); V[i] += x * k
    return np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1) * .1


def _weights():
    if 'w' in _c: return _c['w']
    w = json.load(open(D + 'rigs/standard/weights.game_engine.json'))['weights']; r = json.load(open(D + 'rigs/standard/rig.game_engine.json'))
    names = [b for b in r]; order = []
    def add(b):
        if b in order: return
        if r[b]['parent']: add(r[b]['parent'])
        order.append(b)
    for b in names: add(b)
    n = len(base()[0]); W = np.zeros((n, len(order)))
    for j, b in enumerate(order):
        for i, k in w.get(b, []): W[int(i), j] = k
    s = W.sum(1); W[s > 0] /= s[s > 0, None]
    _c['w'] = (order, r, W)
    return _c['w']


def _joint(V, e, F):
    if e['strategy'] == 'CUBE':
        q = np.unique(np.array(F[e['cube_name']]).ravel()); return V[q].mean(0)
    if e['strategy'] == 'VERTEX': return V[e['vertex_index']]
    return V[e['vertex_indices']].mean(0)


def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)


def rot(axis, a):
    x, y, z = unit(axis); c, s = math.cos(a), math.sin(a); C = 1 - c
    return np.array([[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]])


def swing(a, b):
    a, b = unit(a), unit(b); x = np.cross(a, b); s = np.linalg.norm(x); c = float(a @ b)
    if s < 1e-7: return np.eye(3) if c > 0 else rot(np.cross(a, [1, 0, 0]) if abs(a[0]) < .9 else np.cross(a, [0, 1, 0]), math.pi)
    return rot(x, math.atan2(s, c))


def euler(rx=0, ry=0, rz=0):
    r = math.radians
    return rot((0, 0, 1), r(rz)) @ rot((0, 1, 0), r(ry)) @ rot((1, 0, 0), r(rx))


def ik(S, T, L1, L2, pole):
    S, T = np.asarray(S, float), np.asarray(T, float); v = T - S; d = min(np.linalg.norm(v), (L1 + L2) * .998); n = unit(v)
    a = math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)))); p = np.asarray(pole, float) - S; b = unit(p - (p @ n) * n)
    u = math.cos(a) * n + math.sin(a) * b; return u, unit(S + n * d - (S + L1 * u))


class Pose:
    """spec keys: root (x,y,z), pelvis (rx,ry,rz degrees), spine/neck/head: direction or (direction, twist degrees),
    armL/armR/legL/legR: dict(to=(x,y,z), pole=(x,y,z)) or dict(d=(upper, lower)), with end=direction of hand or foot; gripL/gripR 0..1; clavL/clavR direction."""
    def __init__(s, V, spec):
        order, rig, W = _weights(); F = base()[1]; s.V0 = V; s.order = order
        H = {b: _joint(V, rig[b]['head'], F) for b in order}; T = {b: _joint(V, rig[b]['tail'], F) for b in order}
        s.H0 = H; s.T0 = T; G = {}; P = {}
        root = np.asarray(spec.get('root', (0, 0, 0)), float); R0 = euler(*spec.get('pelvis', (0, 0, 0)))
        def put(b, want=None, twist=0.):
            p = rig[b]['parent']
            if not p: G[b] = R0; P[b] = H['pelvis'] + root + R0 @ (H[b] - H['pelvis']); return
            Gp = G[p]; P[b] = P[p] + Gp @ (H[b] - H[p]); r = Gp @ (T[b] - H[b])
            g = Gp if want is None else swing(r, want) @ Gp
            if twist: g = rot(want if want is not None else r, math.radians(twist)) @ g
            G[b] = g
        def get(k):
            v = spec.get(k)
            if v is None: return None, 0.
            if len(v) == 2 and hasattr(v[0], '__len__'): return v
            return v, 0.
        limb = {}
        for b in order:
            if b == 'Root': put(b); continue
            if b == 'pelvis':
                G[b] = R0; P[b] = H[b] + root; continue
            if b.startswith('spine_0'): put(b, *get('spine%s' % b[-1] if 'spine%s' % b[-1] in spec else 'spine')); continue
            if b == 'neck_01': put(b, *get('neck')); continue
            if b == 'head': put(b, *get('head')); continue
            side = b[-1].upper(); part = b[:-2]
            if part == 'clavicle': put(b, *get('clav' + side)); continue
            if part in ('upperarm', 'thigh'):
                k = ('arm' if part == 'upperarm' else 'leg') + side; q = spec.get(k); lo = ('lowerarm_' if part == 'upperarm' else 'calf_') + b[-1]
                if q is None: put(b); limb[k] = None; continue
                p = rig[b]['parent']; S = P[p] + G[p] @ (H[b] - H[p]); L1, L2 = np.linalg.norm(T[b] - H[b]), np.linalg.norm(T[lo] - H[lo])
                if 'to' in q: u, l = ik(S, q['to'], L1, L2, q['pole'])
                else: u, l = unit(q['d'][0]), unit(q['d'][1])
                limb[k] = (u, l); put(b, u, q.get('tw', 0.)); continue
            if part in ('lowerarm', 'calf'):
                k = ('arm' if part == 'lowerarm' else 'leg') + side
                if limb.get(k) is None: put(b)
                else: put(b, limb[k][1], (spec.get(k) or {}).get('tw2', 0.))
                continue
            if part in ('hand', 'foot'):
                q = spec.get(('arm' if part == 'hand' else 'leg') + side) or {}
                put(b, q.get('end'), q.get('tw3', 0.)); continue
            if part[:-3] in ('index', 'middle', 'ring', 'pinky', 'thumb'):
                h = 'hand_' + b[-1]; kn = G[h] @ (H['index_01_' + b[-1]] - H['pinky_01_' + b[-1]]); a = spec.get('grip' + side, .25)
                p = rig[b]['parent']; Gp = G[p]; P[b] = P[p] + Gp @ (H[b] - H[p]); sg = 1 if b[-1] == 'l' else -1
                k = (.35 if part.startswith('thumb') else 1.) * a * (1.35 if part.endswith('02') else 1.05); G[b] = rot(kn, sg * k) @ Gp; continue
            put(b)
        s.G, s.P = G, P; out = np.zeros_like(V); ww = W.sum(1)
        for j, b in enumerate(order):
            w = W[:, j]; m = w > 0
            if m.any(): out[m] += w[m, None] * ((G[b] @ (V[m] - H[b]).T).T + P[b])
        out[ww == 0] = V[ww == 0] + root; s.v = out; s.W = W
    def at(s, b, p, rest=True):
        """A point given in rest space (or relative to the head of the bone when rest is False), carried by bone b."""
        p = np.asarray(p, float); return s.P[b] + s.G[b] @ (p - s.H0[b] if rest else p)
    def tip(s, b): return s.P[b] + s.G[b] @ (s.T0[b] - s.H0[b])
    def dom(s): return np.array(s.order)[s.W.argmax(1)]


def normals(v, faces):
    n = np.zeros_like(v)
    for f in faces:
        a = v[f]; x = np.cross(a[2] - a[0], a[3 % len(f)] - a[1]) if len(f) > 3 else np.cross(a[1] - a[0], a[2] - a[0])
        for i in f: n[i] += x
    l = np.linalg.norm(n, axis=1); l[l == 0] = 1; return n / l[:, None]
