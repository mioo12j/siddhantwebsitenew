"""The shadow theatre, packed for the web: one small file for every scene -> assets/field/play/<scene>.json
Outlines are whole millimetres, written as steps from point to point, one character for each step.
python pup_pack.py [scene,scene]"""
import json, os, sys, glob, math, gzip
import numpy as np
from shapely.geometry import Polygon
from pup_kit import geom
import pup_props

OUT = 'site/assets/field/play/'
ABC = [chr(c) for c in range(35, 127) if c != 92]; M = 45      # 91 letters, -45..45
SCENES = dict(
    field=(dict(arjuna={}, krishna={}), ('chariot', 'wheel', 'seat', 'grass0', 'grass1', 'hostr', 'hostn', 'bow0')),
    bed=(dict(bhishma=dict(free=True)), ('arrowr', 'arrown', 'grass2', 'grass3', 'wheel')),
    sand=(dict(alexander={}, trooper={}), ('helmet', 'spear', 'dune0', 'dune1')),
    head=(dict(slater=dict(free=True, u=2600, tol=.45)), ('ship', 'sea0', 'sea1', 'gear0', 'gear1', 'gear2', 'gear3', 'bobbin')),
    ring=(dict(abhimanyu={}, march=dict(tol=5.0, small=.0004)), ('wheel',)),
    hall=(dict(elder0={}, elder1={}, elder2={}, vikarna={}, draupadi={}), ('pillar', 'beam', 'floor', 'seat', 'die', 'lamp')),
    hill=(dict(push=dict(slope=True), walk=dict(slope=True)), ('slope', 'stone')),
    bow=(dict(archer={}), ('arrowr', 'grass4')))
SLOPE = math.tan(math.radians(17))


def enc(R):
    """Rings of whole numbers -> text."""
    o = []; big = lambda v: ' ' + ABC[(v + 364500) // 8100] + ABC[(v + 364500) // 90 % 90] + ABC[(v + 364500) % 90]; x = y = 0
    for r in R:
        for a, b in r:
            for v in (int(a) - x, int(b) - y): o.append(ABC[v + M] if -M <= v <= M else big(v)); assert abs(v) < 364000, v
            x, y = int(a), int(b)
        o.append('!')
    return ''.join(o)


def tidy(r, u, tol):
    p = Polygon(r) if len(r) > 2 else None
    if p is None or p.is_empty: return None
    q = np.array(p.simplify(tol / 1000, preserve_topology=False).exterior.coords)[:-1] if not p.simplify(tol / 1000, preserve_topology=False).is_empty and p.simplify(tol / 1000, preserve_topology=False).geom_type == 'Polygon' else np.asarray(r)
    q = np.rint(q * u).astype(int); q = q[np.any(q != np.roll(q, 1, 0), 1)]; return q if len(q) > 2 else None


def figure(n, free=False, u=1000, tol=.95, small=0., slope=False):
    F = []
    for f in sorted(glob.glob('pup/%s-??.json' % n)):
        j = json.load(open(f)); Y = {int(c): [np.array(r) for r in j['y'][c]] for c in j['y']}; P = np.concatenate([r for c in Y if c < 5 for r in Y[c]]); dy = 0. if free else -P[:, 1].min()
        if slope:      # the lower foot stands on the hill
            a = math.radians(9 if n == 'push' else 0); c0 = np.array(j['a'].get('hip', [0, .9])); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); T = lambda q: (np.asarray(q, float) - c0) @ R.T + c0; Y = {c: [T(r) for r in Y[c]] for c in Y}; j['a'] = {k: T(v).tolist() for k, v in j['a'].items()}; P = np.concatenate([r for c in Y for r in Y[c]]); s = SLOPE; dy = -(P[:, 1] - P[:, 0] * s).min()
        y = {}
        for c in sorted(Y):
            R_ = [r for r in Y[c] if Polygon(r).area > small]; q = [tidy(r + [0, dy], u, tol) for r in R_]; y[c] = enc([r for r in q if r is not None])
        F.append(dict(y=y, a={k: ([v[0], 0] if k == 'ang' else [round(v[0], 3), round(v[1] + dy, 3)]) for k, v in j['a'].items()}))
    return dict(u=u, f=F)


def bow0():
    from pup_kit import bow; from shapely.geometry import LineString
    w, a, b, _ = bow(0.); return {3: w, 0: [np.array(LineString([a, b]).buffer(.0036).exterior.coords)[:-1]]}


def props():
    P = pup_props.props(); T = pup_props.tufts
    P.update(grass2={0: T(-3.4, 3.4, 21, amp=.02, tall=.07, dens=16)}, grass3={0: T(-3.4, 3.4, 14, amp=.035, tall=.05, dens=12)}, grass4={0: T(-6., 6., 31, amp=.035, tall=.13, dens=22)}, lamp=lamp()); return P


def lamp():
    """A hanging lamp."""
    from shapely.geometry import LineString, Point, box; from shapely.ops import unary_union as U
    s = pup_props.sm; g = U([LineString([(0, 1.0), (0, .20)]).buffer(.0055), Point(0, .19).buffer(.022), Polygon(s([(-.045, .165), (-.028, .125), (-.052, .095), (-.150, .070), (-.165, .040), (-.110, .0), (-.045, -.028), (0, -.075), (.045, -.028), (.110, .0), (.165, .040), (.150, .070), (.052, .095), (.028, .125), (.045, .165)], 5))]); g = g.difference(LineString(s([(-.140, .036), (-.06, .012), (.06, .012), (.140, .036)], 5)).buffer(.0045)); return {3: g}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); W = sys.argv[1].split(',') if len(sys.argv) > 1 else list(SCENES); P = props(); tot = 0
    for s in W:
        figs, pr = SCENES[s]; o = dict(f={n: figure(n, **k) for n, k in figs.items() if glob.glob('pup/%s-??.json' % n)}, p={})
        for n in pr:
            g = bow0() if n == 'bow0' else P[n]; fine = n.startswith(('gear', 'bobbin')); u = 9000 if fine else 1000; o['p'][n] = dict(u=u, y={c: enc([q for q in (tidy(r, u, .12 if fine else .9) for r in (g[c] if isinstance(g[c], list) else geom(g[c], .0001 if fine else .0008))) if q is not None]) for c in g})
        t = json.dumps(o, separators=(',', ':')); open(OUT + s + '.json', 'w').write(t); z = len(gzip.compress(t.encode(), 9)); tot += z; print(s, len(t) // 1024, 'KB,', z // 1024, 'KB on the wire', {n: len(v['f']) for n, v in o['f'].items()})
    print('together', tot // 1024, 'KB')
