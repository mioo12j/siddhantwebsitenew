"""Shadow puppets. A CC0 MakeHuman body is posed and dressed, seen from one side, and cut out of a single sheet:
wherever something passes in front of something else a thin strip is cut away, and every pattern is cut in the figure's own rest space, so it bends with the body.
Units are metres; the picture is x to the right, y up, the ground at 0."""
import math, sys, os
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import human as H
from skimage import measure
from shapely.geometry import Polygon

d = lambda *v: np.array(v, float)
S = 860            # pixels to the metre while cutting
PARTS = ('torso', 'armL', 'armR', 'head', 'legL', 'legR')


def _part(b):
    if b in ('neck_01', 'head'): return 3
    q = b[-1]
    if b[:-2] in ('thigh', 'calf', 'foot', 'ball'): return 4 if q == 'l' else 5
    if b[:-2] in ('upperarm', 'lowerarm', 'hand') or b[:-5] in ('index', 'middle', 'pinky', 'ring', 'thumb'): return 1 if q == 'l' else 2
    return 0


_T = {}


def body_tris():
    if 't' not in _T:
        f = [q for q in H.base()[1]['body']]; t = []
        for q in f:
            for i in range(1, len(q) - 1): t.append((q[0], q[i], q[i + 1]))
        _T['t'] = np.array(t)
    return _T['t']


def mix(a, b, t):
    """Blend two poses."""
    if isinstance(a, dict):
        o = {}; Z = dict(root=(0., 0., 0.), pelvis=(0., 0., 0.), gripL=.25, gripR=.25); a = {**{k: Z[k] for k in Z if k in b}, **a}; b = {**{k: Z[k] for k in Z if k in a}, **b}
        for k in {**a, **b}:
            o[k] = mix(a[k], b[k], t) if k in a and k in b else a.get(k, b.get(k))
        return o
    if isinstance(a, (tuple, list)) and len(a) and hasattr(a[0], '__len__') or isinstance(a, tuple) and isinstance(b, tuple) and hasattr(a[0], '__len__'):
        return tuple(mix(x, y, t) for x, y in zip(a, b))
    if isinstance(a, (int, float)): return a + (b - a) * t
    return np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t


def ss(a, b, x):
    x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)


def lathe(prof, rx=1., ry=1., n=28, c=(0, 0, 0), a0=0., a1=2 * math.pi):
    """prof: (r, z) from the bottom up. Returns verts, tris, uv (angle*r, z)."""
    V, U, F = [], [], []; c = np.asarray(c, float); m = len(prof); closed = abs(a1 - a0 - 2 * math.pi) < 1e-6
    for r, z in prof:
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n; V.append(c + (r * rx * math.sin(a), -r * ry * math.cos(a), z)); U.append((a, z, r))
    for j in range(m - 1):
        for i in range(n):
            q = j * (n + 1) + i; F += [(q, q + 1, q + n + 2), (q, q + n + 2, q + n + 1)]
    return np.array(V), np.array(F), np.array(U)


def ball(c, r, n=14):
    """An ellipsoid."""
    r = np.ones(3) * np.asarray(r, float); p = [(math.cos(a), math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, n // 2 + 1)]
    V, F, U = lathe([(q[0], q[1]) for q in p], 1, 1, n); return V * r + np.asarray(c, float), F, U


def tube(path, r, n=8):
    P = [np.asarray(p, float) for p in path]; V, F, U = [], [], []; L = 0
    for i, p in enumerate(P):
        t = H.unit(P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]); a = np.cross(t, (0.03, .02, 1)); a = H.unit(a); b = np.cross(t, a); q = r(i / (len(P) - 1)) if callable(r) else r; L += 0 if not i else np.linalg.norm(p - P[i - 1])
        for k in range(n): w = 2 * math.pi * k / n; V.append(p + q * (math.cos(w) * a + math.sin(w) * b)); U.append((w, L, q))
    for i in range(len(P) - 1):
        for k in range(n): A, B = i * n + k, i * n + (k + 1) % n; F += [(A, B, B + n), (A, B + n, A + n)]
    return np.array(V), np.array(F), np.array(U)


def flat(poly, frame):
    """A flat outline (list of x, y) laid in space by frame(x, y) -> 3D."""
    from shapely import constrained_delaunay_triangles
    p = Polygon(poly) if not hasattr(poly, 'geom_type') else poly; p = p.buffer(0); V, F, U = [], [], []
    for t in constrained_delaunay_triangles(p).geoms:
        for x, y in list(t.exterior.coords)[:3]: V.append(frame(x, y)); U.append((x, y, 0))
        F.append((len(V) - 3, len(V) - 2, len(V) - 1))
    return np.array(V, float), np.array(F), np.array(U, float)


class Pup:
    def __init__(s, spec, yaw=78, V0=None, **kind):
        s.V0 = H.body(**kind) if V0 is None else V0.copy(); s.V0 = s.V0 - np.array([0, 0, s.V0[:13380, 2].min()]); s.P = H.Pose(s.V0, spec); s.v = s.P.v; s.yaw = math.radians(yaw)
        T = body_tris(); s.T = T; n = np.zeros_like(s.v); f = np.cross(s.v[T[:, 1]] - s.v[T[:, 0]], s.v[T[:, 2]] - s.v[T[:, 0]])
        for k in range(3): np.add.at(n, T[:, k], f)
        l = np.linalg.norm(n, axis=1); l[l == 0] = 1; s.n = n / l[:, None]
        n0 = np.zeros_like(s.v); f = np.cross(s.V0[T[:, 1]] - s.V0[T[:, 0]], s.V0[T[:, 2]] - s.V0[T[:, 0]])
        for k in range(3): np.add.at(n0, T[:, k], f)
        l = np.linalg.norm(n0, axis=1); l[l == 0] = 1; s.n0 = n0 / l[:, None]
        dom = s.P.dom(); s.dom = dom; s.pv = np.array([_part(b) for b in dom]); q = s.pv[T]; s.pt = np.where(q[:, 0] == q[:, 1], q[:, 0], q[:, 2]); s.J = s.P.H0; s.L = []; s.pat = {}; s.ids = []; s.tint = {}; s.marks = []; s.S = S
        s.k = s.V0[:13380, 2].max() / 1.725
        for i, nm in enumerate(PARTS): s._put(nm, s.v, T[s.pt == i], s.V0, skin=True)
    # -- pieces
    def _put(s, name, V, F, U, skin=False, bias=0.):
        s.L.append((name, np.asarray(V, float), np.asarray(F), np.asarray(U, float), skin, bias)); return s
    def hide(s, *names):
        s.L = [l for l in s.L if l[0] not in names]; return s
    def cloth(s, name, parts, test, off, noise=None):
        """Body skin lifted off the body. test(x,y,z) on rest coordinates, off a number or f(x,y,z)."""
        x, y, z = s.V0.T; ok = np.isin(s.pv, [PARTS.index(p) for p in parts]) & np.asarray(test(x, y, z), bool); o = np.broadcast_to(np.asarray(off(x, y, z) if callable(off) else off, float), x.shape); t = s.T[ok[s.T].all(1)]
        return s._put(name, s.v + s.n * np.asarray(o)[:, None], t, s.V0)
    def on(s, bone, vf, name, bias=0.):
        """Something carried by one bone, given in rest space."""
        V, F, U = vf; W = (s.P.G[bone] @ (V - s.J[bone]).T).T + s.P.P[bone]; return s._put(name, W, F, U, bias=bias)
    def free(s, vf, name, bias=0.): return s._put(name, *vf, bias=bias)
    def pt3(s, bone, p): return s.P.G[bone] @ (np.asarray(p, float) - s.J[bone]) + s.P.P[bone]
    def cut(s, name, f): s.pat.setdefault(name, []).append(f); return s
    # -- where things are, for patterns
    def along(s, bone, r):
        a, b = s.P.H0[bone], s.P.T0[bone]; u = H.unit(b - a); return (r - a) @ u
    def around(s, bone, r):
        a, b = s.P.H0[bone], s.P.T0[bone]; u = H.unit(b - a); e = H.unit(np.cross(u, (0, 1, 0))); f = np.cross(u, e); q = r - a; return np.arctan2(q @ f, q @ e)
    # -- seeing it
    def proj(s, p):
        """Picture coordinates of a point in space."""
        p = np.asarray(p, float); c, n = math.cos(s.yaw), math.sin(s.yaw); x, y = p[..., 0], p[..., 1]; return np.stack([x * c - y * n, p[..., 2], x * n + y * c], -1)
    def raster(s, scale=None, pad=.08):
        scale = scale or s.S
        Q = [s.proj(l[1]) for l in s.L]; lo = np.min([q[np.unique(l[2])].min(0) for q, l in zip(Q, s.L) if len(l[2])], 0) - pad; hi = np.max([q[np.unique(l[2])].max(0) for q, l in zip(Q, s.L) if len(l[2])], 0) + pad
        w, h = int((hi[0] - lo[0]) * scale) + 1, int((hi[1] - lo[1]) * scale) + 1; P, D, I, R = [], [], [], []
        for i, (q, l) in enumerate(zip(Q, s.L)):
            if not len(l[2]): continue
            X = np.stack([(q[:, 0] - lo[0]) * scale, (hi[1] - q[:, 1]) * scale, q[:, 2] - l[5]], 1); t = X[l[2]]; u = l[3][l[2]]; e = np.max([np.hypot(*(t[:, a, :2] - t[:, b, :2]).T) for a, b in ((0, 1), (1, 2), (2, 0))], 0); n = np.maximum(1, np.ceil(e * 1.45)).astype(int); n = np.where(n > 6, (np.ceil(n / 4) * 4).astype(int), n)
            for m in np.unique(n):
                g = n == m; a, b = np.meshgrid(np.arange(m + 1), np.arange(m + 1)); k = a + b <= m; a, b = a[k] / m, b[k] / m; W = np.stack([a, b, 1 - a - b], 1); p = np.einsum('sk,tkc->tsc', W, t[g]).reshape(-1, 3); r = np.einsum('sk,tkc->tsc', W, u[g]).reshape(-1, 3)
                P.append((p[:, 1].round().astype(int) * w + p[:, 0].round().astype(int))); D.append(p[:, 2].astype('f')); R.append(r.astype('f')); I.append(np.full(len(p), i, 'i2'))
        P, D, R, I = map(np.concatenate, (P, D, R, I)); o = np.argsort(-D, kind='stable'); P, D, R, I = P[o], D[o], R[o], I[o]
        idb = np.full(w * h, -1, 'i2'); dep = np.full(w * h, 9., 'f'); rst = np.zeros((w * h, 3), 'f'); idb[P] = I; dep[P] = D; rst[P] = R
        s.box = (lo[0], hi[1], scale, w, h); return idb.reshape(h, w), dep.reshape(h, w), rst.reshape(h, w, 3)
    def px(s, p):
        q = s.proj(p); return (q[..., 0] - s.box[0]) * s.box[2], (s.box[1] - q[..., 1]) * s.box[2]
    def sheet(s, line=.0115, jump=.030, grow=0.):
        """The one-piece sheet: 1 paper, 0 cut."""
        I, D, R = s.raster(); h, w = I.shape; skin = np.array([l[4] for l in s.L] + [False]); names = [l[0] for l in s.L]; lw = line * s.S; cut = np.zeros((h, w), bool)
        soft = np.zeros((len(names) + 1, len(names) + 1), bool)
        for a, b in s.ids:
            for i, n in enumerate(names):
                for j, m in enumerate(names):
                    if (n == a and m == b) or (n == b and m == a): soft[i, j] = True
        k = int(math.ceil(lw)); yy, xx = np.mgrid[-k:k + 1, -k:k + 1]; disk = (np.hypot(yy, xx) <= lw).astype('u1')
        # whatever is behind gives way
        for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
            A = (slice(0, h - dy), slice(max(0, -dx), w - max(0, dx))); B = (slice(dy, h), slice(max(0, dx), w - max(0, -dx))); ia, ib = I[A], I[B]; da, db = D[A], D[B]
            m = (ia >= 0) & (ib >= 0) & (ia != ib) & ~soft[ia, ib]; both = skin[ia] & skin[ib]; m &= ~both | (np.abs(da - db) > jump); same = (ia == ib) & (ia >= 0) & (np.abs(da - db) > jump * 1.6)
            m |= same
            for q, near in ((A, da <= db), (B, db < da)):
                z = np.zeros((h, w), 'u1'); z[q] = m & near
                if not hasattr(s, '_n'): s._n = np.zeros((h, w), 'u1')
                s._n |= z
        nr = s._n; del s._n
        # each strip belongs to the piece in front; it is taken out of everything behind it
        ys, xs = np.nonzero(nr); fr = np.full((h, w), 9., 'f'); fr[ys, xs] = D[ys, xs]; near = cv2.erode(fr, disk); cut |= (I >= 0) & (near < 8) & (D > near + .012) & ((D - near > jump * .8) | True)
        fi = np.full((h, w), -1, 'i2'); fi[ys, xs] = I[ys, xs]; ff = cv2.dilate(fi.astype('f'), disk).astype('i2'); cut &= ~((ff == I) & (D - near < jump * 1.2)) | (D - near > jump * 1.2)
        for i, n in enumerate(names):
            for f in s.pat.get(n, []):
                m = I == i
                if m.any(): r = R[m]; c = np.asarray(f(r), bool); q = np.zeros((h, w), bool); q[m] = c; cut |= q
        m = ((I >= 0) & ~cut).astype('f'); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((2, 2), 'u1'))
        for kind, pts, v in s.marks:
            x, y = s.px(np.asarray(pts, float)); c = np.stack([x, y], -1)
            if kind == 'poly': cv2.fillPoly(m, [np.round(c * 16).astype(int)], float(v), cv2.LINE_AA, 4)
            elif kind == 'dot': cv2.circle(m, tuple(np.round(c[0] * 16).astype(int).tolist()), int(np.hypot(*(c[1] - c[0])) * 16), float(v), -1, cv2.LINE_AA, 4)
            elif kind == 'line': cv2.polylines(m, [np.round(c[:-2] * 16).astype(int)], False, float(v), max(1, int(round(np.hypot(*(c[-1] - c[-2]))))), cv2.LINE_AA, 4)
        s.I = I; s.names = names; s.m = m; q = cv2.morphologyEx((I >= 0).astype('u1'), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))); s.full = cv2.erode(q, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))).astype('f'); return m
    def layers(s, **k):
        """One set of rings for every colour of paper: {tint index: rings}."""
        g = np.zeros(len(s.names) + 1, int)
        for i, n in enumerate(s.names): g[i] = s.tint.get(n, 0)
        G = g[s.I]; o = {}
        for c in sorted(set(g[:-1].tolist())):
            m = s.m * ((G == c) | (s.I < 0)) if c == 0 else s.m * (G == c)
            if c == 0 and len(set(g.tolist())) > 1:
                other = cv2.dilate(((G != 0) & (s.I >= 0)).astype('u1'), np.ones((3, 3), 'u1')); m = m * ~((s.I < 0) & (other > 0))
            if m.max() > .5: o[c] = s.rings(m, **k)
        return o
    def rings(s, m=None, sigma=1.6, tol=.55, small=26):
        m = s.m if m is None else m; g = cv2.GaussianBlur(np.pad(m, 4), (0, 0), sigma); out = []
        for c in measure.find_contours(g, .5):
            if len(c) < 8: continue
            p = Polygon(c[:, ::-1] - 4)
            if not p.is_valid: p = p.buffer(0)
            if p.is_empty or p.area < small: continue
            for q in (p.geoms if hasattr(p, 'geoms') else [p]):
                if q.area < small: continue
                e = np.array(q.simplify(tol).exterior.coords)[:-1]
                if len(e) > 2: out.append(np.stack([e[:, 0] / s.box[2] + s.box[0], s.box[1] - e[:, 1] / s.box[2]], 1))
        s.R = out; return out


def view(items, w=900, h=700, k=360, ground=60, bg=(236, 241, 243), back=None, ss_=3):
    """Quick look at sheets: items = [(rings, x, colour, (scale))]"""
    W, H_ = w * ss_, h * ss_; im = np.zeros((H_, W, 3), 'u1'); im[:] = bg
    if back: c, r, col = back; cv2.circle(im, (int(c[0] * W), int(c[1] * H_)), int(r * H_), col, -1, cv2.LINE_AA)
    for it in items:
        R, x, col = it[:3]; z = it[3] if len(it) > 3 else 1.; P = [np.stack([(q[:, 0] * z * k + x) * ss_, H_ - (q[:, 1] * z * k + ground) * ss_], 1) for q in R]; cv2.fillPoly(im, [np.round(p * 16).astype(int) for p in P], col, cv2.LINE_AA, 4)
    return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
