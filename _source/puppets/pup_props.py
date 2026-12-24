"""The stage pieces of the shadow theatre: flat to begin with. Metres, origin where each thing stands or turns.
Every piece is {tint: geometry}. Tints: 0 its own ink, 1 red, 2 navy, 3 bronze, 4 cream."""
import math, random, json, sys
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box, MultiPolygon
from shapely.ops import unary_union as U
from shapely import affinity as A

R = math.radians
def pol(r, a): return (r * math.cos(a), r * math.sin(a))
def ring(r1, r0, n=48): return Point(0, 0).buffer(r1, n).difference(Point(0, 0).buffer(r0, n))
def sm(P, n=8, closed=False):
    P = [np.asarray(p, float) for p in P]; Q = [P[-1]] + P + [P[0], P[1]] if closed else [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; o = []
    for i in range(1, len(Q) - 2):
        for j in range(n):
            t = j / n; a, b, c, e = Q[i - 1:i + 3]; o.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - 3 * c + e - a) * t ** 3)))
    return o if closed else o + [tuple(P[-1])]
def stroke(P, w0, w1=None, n=10):
    """A tapering line."""
    Q = sm(P, n); w1 = w0 if w1 is None else w1; m = len(Q) - 1; return U([LineString([Q[i], Q[i + 1]]).buffer((w0 + (w1 - w0) * (i + .5) / m) / 2, 6) for i in range(m)])
def dots(x0, x1, y, p, r): return U([Point(x, y).buffer(r, 10) for x in np.arange(x0 + p / 2, x1, p)])


def wheel(r=.50):
    g = ring(r, r * .83).difference(ring(r * .965, r * .948)).difference(ring(r * .872, r * .855)).difference(U([Point(*pol(r * .91, 2 * math.pi * i / 32)).buffer(r * .020) for i in range(32)])); s = []
    for i in range(16):
        a = 2 * math.pi * i / 16
        if i % 2 == 0: q = Polygon([(r * .16, -.045 * r), (r * .34, -.050 * r), (r * .53, -.105 * r), (r * .72, -.050 * r), (r * .85, -.070 * r), (r * .85, .070 * r), (r * .72, .050 * r), (r * .53, .105 * r), (r * .34, .050 * r), (r * .16, .045 * r)]).buffer(r * .012).buffer(-r * .012); q = q.difference(A.translate(ring(r * .062, r * .036), r * .53, 0)).difference(LineString([(r * .27, 0), (r * .40, 0)]).buffer(r * .010)).difference(LineString([(r * .66, 0), (r * .78, 0)]).buffer(r * .010))
        else: q = Polygon([(r * .16, -.016 * r), (r * .5, -.026 * r), (r * .85, -.016 * r), (r * .85, .016 * r), (r * .5, .026 * r), (r * .16, .016 * r)]).union(Point(r * .5, 0).buffer(r * .042))
        s.append(A.rotate(q, a, origin=(0, 0), use_radians=True))
    h = ring(r * .20, r * .045).difference(ring(r * .150, r * .125)); return {0: U([g, h] + s)}


def chariot():
    floor = box(-1.34, .63, 1.12, .70).difference(dots(-1.30, 1.10, .665, .085, .011)); under = Polygon([(-1.26, .615), (1.04, .615), (.95, .52), (.62, .46), (.30, .52), (-.30, .52), (-.62, .46), (-1.16, .52)]).buffer(-.004); under = under.difference(LineString([(-1.18, .585), (.98, .585)]).buffer(.0045)).difference(U([A.translate(A.scale(Point(0, 0).buffer(.030), 1, .8), x, .543) for x in np.arange(-1.02, .95, .118) if abs(x) > .38 and abs(abs(x) - .62) > .10]))
    P = [(1.02, .66), (1.18, .78), (1.30, .98), (1.34, 1.20), (1.28, 1.37), (1.16, 1.41), (1.08, 1.34), (1.10, 1.25), (1.17, 1.25)]; fr = stroke(P, .085, .045); pan = Polygon([(.80, .70), (1.05, .70)] + sm(P, 6)[4:22] + [(1.10, 1.06), (.96, .98), (.86, .86)]).buffer(-.012); lat = []
    for i in range(-14, 26): lat += [LineString([(i * .075, 0), (i * .075 + 1.6, 1.6)]).buffer(.0042), LineString([(i * .075 + 1.4, 0), (i * .075 - .2, 1.6)]).buffer(.0042)]
    pan = pan.difference(U(lat).intersection(pan.buffer(-.022))); pole = stroke([(1.02, .60), (1.7, .66), (2.6, .86), (4.2, 1.30)], .060, .050); rear = stroke([(-1.30, .66), (-1.42, .86), (-1.43, 1.12), (-1.34, 1.26), (-1.25, 1.21), (-1.27, 1.12)], .075, .035)
    posts = U([box(-1.275, .66, -1.235, 2.86), box(.02, .66, .055, 2.86)] + [box(x - .045, z, x + .045, z + .035) for x in (-1.255, .0375) for z in (.98, 1.80, 2.62)]); top = canopy(); return {1: U([floor, under, fr, pan, pole, rear]), 0: U([posts, top])}


def canopy():
    c = -.609; w = .82; d_ = Polygon(sm([(c - w, 2.90), (c - w * .90, 3.02), (c - w * .55, 3.14), (c - .10, 3.22), (c, 3.32), (c + .10, 3.22), (c + w * .55, 3.14), (c + w * .90, 3.02), (c + w, 2.90)], 6) + [(c + w, 2.86), (c - w, 2.86)]); d_ = d_.union(Point(c, 3.33).buffer(.038)).union(box(c - .012, 3.3, c + .012, 3.52)); d_ = d_.difference(LineString([(c - w + .03, 2.925), (c + w - .03, 2.925)]).buffer(.0055)).difference(dots(c - w + .04, c + w - .04, 2.893, .072, .0105))
    for k in (-.62, -.36, -.12, .12, .36, .62): d_ = d_.difference(LineString(sm([(c + k * w * 1.18, 2.955), (c + k * w * .86, 3.06), (c + k * w * .30, 3.17)], 6)).buffer(.0042))
    f = [Polygon([(x, 2.862)] + [(x + .041 + .041 * math.cos(a), 2.852 - .058 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)] + [(x + .082, 2.862)]).difference(Point(x + .041, 2.826).buffer(.0095)) for x in np.arange(c - w, c + w - .04, .082)]; return U([d_] + f)


def seat(w=.60, h=.42):
    g = U([box(-w / 2, h - .10, w / 2, h - .02), box(-w / 2 - .03, h - .02, w / 2 + .03, h + .035).buffer(.012), box(-w / 2 + .02, 0, w / 2 - .02, .05), box(-w / 2 + .03, .05, -w / 2 + .12, h - .10), box(w / 2 - .12, .05, w / 2 - .03, h - .10), Polygon([(-w / 2 + .12, h - .10), (-w / 2 + .12, h - .16), (-w / 2 + .20, h - .12), (0, h - .145), (w / 2 - .20, h - .12), (w / 2 - .12, h - .16), (w / 2 - .12, h - .10)])]); g = g.difference(dots(-w / 2 + .02, w / 2 - .02, h - .06, .062, .0095)).difference(LineString([(-w / 2 + .01, h - .018), (w / 2 - .01, h - .018)]).buffer(.004)); return {3: g}


def arrow(l=.92, tint=1):
    sh = box(-l / 2, -.0065, l / 2, .0065); hd = Polygon([(l / 2 - .005, 0), (l / 2 + .012, .024), (l / 2 + .085, 0), (l / 2 + .012, -.024)]); v = []
    for s in (1, -1): v.append(Polygon([(-l / 2 + .16, s * .008), (-l / 2 + .125, s * .034), (-l / 2 - .012, s * .036), (-l / 2 + .018, s * .008)]).difference(U([LineString([(-l / 2 + x, s * .006), (-l / 2 + x - .024, s * .04)]).buffer(.0022) for x in (.05, .085, .12)])))
    return {0: U([sh, hd]), tint: U(v)}


def spear(l=3.1):
    return {0: U([box(-.011, 0, .011, l), Polygon([(-.016, l - .02), (-.040, l + .05), (0, l + .23), (.040, l + .05), (.016, l - .02)]).difference(LineString([(0, l + .03), (0, l + .15)]).buffer(.004)), box(-.018, l - .06, .018, l - .03)])}


def helmet():
    """A rider's helmet with a flared brim, the kind that is also a very good bowl. Origin at the rim."""
    dome = Polygon(sm([(-.128, .030), (-.122, .085), (-.088, .140), (-.030, .168), (.030, .168), (.088, .140), (.122, .085), (.128, .030)], 6)); brim = Polygon(sm([(-.122, .046), (-.168, .012), (-.205, -.020), (-.190, -.030), (-.110, -.002), (0, .006), (.110, -.002), (.190, -.030), (.205, -.020), (.168, .012), (.122, .046)], 5) + [(0, .05)]); g = U([dome, brim.buffer(0), Point(0, .172).buffer(.017)])
    g = g.difference(LineString(sm([(-.130, .040), (-.06, .050), (.06, .050), (.130, .040)], 5)).buffer(.0042)).difference(U([LineString(sm([(x * .95, .066), (x * .78, .112), (x * .34, .150)], 5)).buffer(.0036) for x in (-.095, -.050, .050, .095)])).difference(LineString([(0, .066), (0, .150)]).buffer(.0036)); pl = [Polygon(sm([(0, .182), (.018 + .03 * i, .235 + .012 * i), (.075 + .03 * i, .250 - .012 * i), (.125 + .018 * i, .205 - .045 * i), (.080 + .02 * i, .222 - .03 * i), (.035 + .02 * i, .212 - .01 * i)], 5, True)).buffer(0) for i in range(3)]; return {3: g, 1: U(pl).difference(g.buffer(.004))}


def gear(n, r, hole=.16, win=5, tooth=.13):
    p = []; q = 2 * math.pi / n
    for i in range(n):
        a = i * q
        for f, k in ((-.30, 1), (-.17, 1 + tooth), (.17, 1 + tooth), (.30, 1)): p.append(pol(r * k, a + f * q))
    g = Polygon(p).difference(Point(0, 0).buffer(r * hole))
    if win:
        w = 2 * math.pi / win
        for i in range(win): a = [i * w + w * .16, i * w + w * .84]; t = np.linspace(a[0], a[1], 9); g = g.difference(Polygon([pol(r * .76, x) for x in t] + [pol(r * .36, x) for x in np.linspace(a[1] - .10, a[0] + .10, 7)]).buffer(-r * .02).buffer(r * .02))
    return g.difference(ring(r * .90, r * .875)) if r > .02 else g


def bobbin(h=.030):
    return U([box(-.0075, 0, .0075, .003), box(-.0055, .003, .0055, h * .78), box(-.0075, h * .78, .0075, h * .86), box(-.0012, h * .86, .0012, h * 1.2)])


def ship():
    """A brig under sail, going west (left)."""
    hull = Polygon(sm([(-.60, .175), (-.52, .06), (-.40, -.01), (.0, -.03), (.36, -.015), (.47, .05), (.52, .20)], 6) + [(.50, .205), (.47, .165), (.30, .135), (.0, .120), (-.32, .135), (-.50, .165)]); hull = hull.difference(LineString(sm([(-.50, .110), (-.2, .078), (.2, .076), (.485, .125)], 6)).buffer(.0050)).difference(U([box(x - .013, .092 + .06 * x * x, x + .013, .112 + .06 * x * x) for x in np.arange(-.36, .42, .085)])); sp = [stroke([(-.55, .160), (-.86, .285)], .020, .010)]
    for x, h in ((-.20, 1.10), (.20, 1.16)): sp.append(stroke([(x, .11), (x + .015, h)], .019, .010))
    sails = []
    for x, h in ((-.20, 1.10), (.20, 1.16)):
        for z0, z1, w0, w1 in ((.24, .50, .205, .185), (.525, .76, .172, .145), (.785, .97, .132, .105)):
            z0, z1 = z0 * h / 1.10, z1 * h / 1.10; x0 = x + .012; b = .055; P = [(x0 - w1, z1), (x0 + w1 * .9, z1)] + [(x0 + w0 * .9 - b * math.sin(math.pi * t) * .55, z1 + (z0 - z1) * t) for t in np.linspace(0, 1, 7)][1:] + [(x0 - w0 - b * math.sin(math.pi * t), z0 + (z1 - z0) * t) for t in np.linspace(0, 1, 7)][:-1]; q = Polygon(P); q = q.difference(U([LineString([(x0 - w0 * 1.3, z0 + (z1 - z0) * f), (x0 + w0, z0 + (z1 - z0) * f)]).buffer(.0026) for f in (.36, .68)])); sails.append(q); sp.append(LineString([(x0 - w1 - .02, z1 + .008), (x0 + w1 * .9 + .015, z1 + .008)]).buffer(.0065))
    for a, b, c in (((-.84, .285), (-.225, .98), (-.40, .33)), ((-.70, .24), (-.225, .74), (-.36, .24))): sails.append(Polygon([a, b, c]).buffer(-.012).buffer(.004))
    sp.append(stroke([(.215, .30), (.52, .42)], .010, .008)); sails.append(Polygon([(.235, .30), (.50, .405), (.44, .68), (.235, .56)])); pen = Polygon([(.216, 1.16), (.36, 1.135), (.216, 1.105)]); return {0: U([hull] + sp), 4: U(sails), 1: pen}


def host(tint, seed, w=5.2, step=.27):
    """A line of soldiers far away: shields, helmets, spears and a few flags. One sheet."""
    r = random.Random(seed); n = int(w / step); g = []; sh = []; cut = []; xs = [-w / 2 + (i + .5) * step + r.uniform(-.03, .03) for i in range(n)]
    for i, x in enumerate(xs):
        y = .86 + r.uniform(-.05, .05); hd = Point(x, y).buffer(.082, 10); hm = Polygon([(x - .098, y + .012), (x - .088, y + .070), (x - .045, y + .125), (x, y + .165), (x + .045, y + .125), (x + .088, y + .070), (x + .098, y + .012)]); g += [hd, hm, Polygon([(x - .15, 0), (x - .15, y - .15), (x - .06, y - .07), (x + .06, y - .07), (x + .15, y - .15), (x + .15, 0)])]; cut.append(LineString([(x - .094, y + .016), (x + .094, y + .016)]).buffer(.0065))
        l = r.uniform(1.55, 1.95); k = r.uniform(-.05, .05); sx = x + .13; g.append(LineString([(sx, 0), (sx + k, l)]).buffer(.0085)); g.append(Polygon([(sx + k - .026, l), (sx + k, l + .14), (sx + k + .026, l), (sx + k, l - .03)]))
        if i % 6 == 2: L_ = 2.25 + r.uniform(-.1, .1); g.append(LineString([(x - .1, 0), (x - .1, L_)]).buffer(.0105)); f = Polygon(sm([(x - .1, L_ - .02), (x + .08, L_ - .045), (x + .28, L_ - .005), (x + .50, L_ - .06)], 5) + [(x + .34, L_ - .15)] + sm([(x + .50, L_ - .25), (x + .28, L_ - .26), (x + .08, L_ - .30), (x - .1, L_ - .27)], 5)); g.append(f.difference(Point(x + .08, L_ - .16).buffer(.045).difference(Point(x + .08, L_ - .16).buffer(.022))))
    body = U(g).difference(U(cut)); out = body
    for i, x in enumerate(xs):
        c = Point(x + .02, .46 + .03 * math.sin(i * 2.3)); out = out.difference(c.buffer(.196, 20)); s = c.buffer(.178, 20).difference(c.buffer(.140, 16).difference(c.buffer(.129, 16))).difference(c.buffer(.048, 10).difference(c.buffer(.034, 10))); sh.append(s.difference(U([Point(q + .02, .46 + .03 * math.sin(j * 2.3)).buffer(.196, 20) for j, q in enumerate(xs) if i < j <= i + 2] or [Point(-99, 0)])))
    return {tint: U([out] + sh)}


def pillar(h=3.0):
    w = .115; g = [box(-.24, 0, .24, .075), box(-.205, .085, .205, .135), Polygon([(-.185, .145), (.185, .145), (.140, .255), (-.140, .255)]), Polygon([(-w, .265), (w, .265), (w * .92, h * .66), (-w * .92, h * .66)])]; s = U(g); s = s.difference(U([LineString([(x, .36), (x * .92, h * .40)]).buffer(.0048) for x in (-.070, -.024, .024, .070)])).difference(dots(-.20, .20, .038, .062, .0105)); y = h * .44
    s = s.difference(LineString([(-.2, y), (.2, y)]).buffer(.0052)).difference(LineString([(-.2, y + .15), (.2, y + .15)]).buffer(.0052)); s = s.difference(U([A.rotate(A.translate(A.scale(Point(0, 0).buffer(.026, 12), .42, 1.), 0, .034), a, origin=(0, 0)) for a in range(0, 360, 45)]).buffer(0)) if False else s.difference(A.translate(U([A.rotate(A.translate(A.scale(Point(0, 0).buffer(.024, 12), .42, 1.), 0, .034), a, origin=(0, 0)) for a in range(0, 360, 45)] + [Point(0, 0).buffer(.008)]), 0, y + .075))
    y = h * .66; cap = [box(-.135, y + .010, .135, y + .045), Polygon(sm([(-.115, y + .055), (-.165, y + .12), (-.150, y + .19), (-.105, y + .215)], 5) + sm([(.105, y + .215), (.150, y + .19), (.165, y + .12), (.115, y + .055)], 5)), box(-.150, y + .225, .150, y + .262)]; c = U(cap); c = c.difference(U([LineString([(x * .75, y + .07), (x, y + .13), (x * .8, y + .205)]).buffer(.0042) for x in (-.095, -.048, 0, .048, .095)]))
    y += .272; br = Polygon(sm([(-.135, y), (-.22, y + .10), (-.335, y + .22), (-.36, y + .33)], 6) + [(-.36, h), (.36, h)] + sm([(.36, y + .33), (.335, y + .22), (.22, y + .10), (.135, y)], 6)); br = br.difference(U([A.translate(ring(.052, .038), x, y + .30) for x in (-.215, .215)] + [A.translate(Point(0, 0).buffer(.016), x, y + .30) for x in (-.215, .215)])).difference(U([LineString(sm([(s_ * .09, y + .055), (s_ * .19, y + .15), (s_ * .30, h - .055)], 6)).buffer(.0048) for s_ in (-1, 1)])).difference(A.translate(A.scale(Point(0, 0).buffer(.05), .8, 1.4), 0, y + .19)); return {0: U([s, c, br])}


def beam(w=6.4):
    g = box(-w / 2, .02, w / 2, .34).difference(LineString([(-w, .072), (w, .072)]).buffer(.006)).difference(LineString([(-w, .285), (w, .285)]).buffer(.006)); m = []
    for x in np.arange(-w / 2 + .11, w / 2, .22): m += [A.translate(A.rotate(box(-.040, -.040, .040, .040), 45), x, .178), Point(x + .11, .178).buffer(.018)]
    g = g.difference(U(m)); f = [Polygon([(x, .022)] + [(x + .08 + .08 * math.cos(a), .012 - .10 * math.sin(a)) for a in np.linspace(math.pi, 0, 11)] + [(x + .16, .022)]).difference(Point(x + .08, -.040).buffer(.017)) for x in np.arange(-w / 2, w / 2 - .01, .16)]; return {0: U([g] + f)}


def die():
    g = box(-.17, -.038, .17, .038).buffer(.006); return {4: g.difference(U([A.translate(ring(.0155, .0085), x, 0) for x in (-.115, -.040, .040, .115)]))}


def tufts(x0, x1, seed, base=-2.2, amp=.03, tall=.15, dens=30, fade=.0):
    """Rough ground with grass standing on it."""
    r = random.Random(seed); f = lambda x: amp * (math.sin(x * 1.9 + seed) + .6 * math.sin(x * 4.7 + seed * 2)); xs = np.linspace(x0, x1, int((x1 - x0) * 22)); g = [Polygon([(x, f(x) + r.uniform(-.004, .008)) for x in xs] + [(x1, base), (x0, base)])]
    for i in range(int((x1 - x0) * dens)):
        x = r.uniform(x0 + .02, x1 - .02); h = tall * r.uniform(.25, 1.) * (.5 + .5 * abs(math.sin(x * 2.3 + seed))); w = r.uniform(.006, .013); b = r.uniform(-.6, .6) * h; P = [(x + b * t * t, f(x) - .01 + h * t) for t in np.linspace(0, 1, 6)]; W = [w * (1 - .93 * t) for t in np.linspace(0, 1, 6)]; g.append(Polygon([(p[0] - q, p[1]) for p, q in zip(P, W)] + [(p[0] + q, p[1]) for p, q in zip(P[::-1], W[::-1])]))
    return U([q.buffer(0) for q in g])


def dunes(x0, x1, seed, amp, base=-2.2):
    f = lambda x: amp * (math.sin(x * .9 + seed) + .35 * math.sin(x * 2.1 + seed * 1.7)); xs = np.linspace(x0, x1, 90); g = Polygon([(x, f(x)) for x in xs] + [(x1, base), (x0, base)]); c = []
    for k in range(1, 5):
        y = lambda x: f(x + .22 * k) - .105 * k - .01 * k * k; a = x0 + .4 + (seed * k * .77) % 1.4
        while a < x1 - .6: L_ = .7 + ((a * 7.3 + k) % 1) * .9; q = np.linspace(a, min(a + L_, x1 - .1), 14); c.append(U([LineString([(q[i], y(q[i])), (q[i + 1], y(q[i + 1]))]).buffer(.0070 * math.sin(math.pi * (i + .5) / 13) + .0012) for i in range(13)])); a += L_ + .35 + ((a * 3.1) % 1) * .5
    return g.difference(U(c))


def sea(x0, x1, seed, amp=.05, wl=.52, base=-1.6):
    """A row of paper waves, each one curling to the left."""
    P = []; n = int((x1 - x0) / wl) + 1
    for i in range(n):
        x = x0 + i * wl; h = amp * (1 + .25 * math.sin(i * 2.4 + seed))
        for u, v in ((.0, -.35), (.10, .35), (.22, .92), (.34, 1.05), (.52, .55), (.74, -.10)): P.append((x + u * wl, h * v))
    g = Polygon(sm(P, 5) + [(x0 + n * wl, base), (x0, base)]).buffer(0); c = []
    for k in range(1, 4):
        for i in range(n): x = x0 + (i + .33 * k + .2 * math.sin(i * 1.7 + k)) * wl; q = sm([(x, -.085 * k + .01), (x + .12 * wl, -.085 * k + .032), (x + .34 * wl, -.085 * k + .028), (x + .56 * wl, -.085 * k)], 5); m = len(q) - 1; c.append(U([LineString([q[j], q[j + 1]]).buffer(.0055 * math.sin(math.pi * (j + .5) / m) + .001) for j in range(m)]))
    return g.difference(U(c))


def slope(ang=17, L_=9.):
    """A rough hillside going up to the right."""
    r = random.Random(4); s = math.tan(R(ang)); xs = np.linspace(-L_ / 2, L_ / 2, 60); y = [x * s + .018 * math.sin(x * 5.1) + .012 * math.sin(x * 11.3 + 1) + r.uniform(-.008, .008) for x in xs]; g = Polygon(list(zip(xs, y)) + [(L_ / 2, -4), (-L_ / 2, -4)]); c = []
    for i in range(70):
        x = r.uniform(-L_ / 2 + .2, L_ / 2 - .6); z = x * s - r.uniform(.07, 1.1); l = r.uniform(.10, .46); c.append(LineString([(x, z), (x + l * .45, z + l * s * .45 + r.uniform(-.02, .02)), (x + l, z + l * s)]).buffer(r.uniform(.0025, .0055)))
    return g.difference(U(c))


def stone():
    """What stops a rolling rock: one stubborn stone and two smaller ones, sunk into the hill."""
    a = Polygon(sm([(-.26, -.20), (-.235, .02), (-.13, .175), (.03, .235), (.155, .19), (.205, .06), (.23, -.20)], 5)).buffer(0); b = Polygon(sm([(-.47, -.20), (-.44, -.02), (-.35, .055), (-.25, .02), (-.22, -.20)], 5)).buffer(0); c = Polygon(sm([(.20, -.10), (.215, .035), (.28, .085), (.35, .05), (.37, -.06)], 5)).buffer(0); g = U([a, b, c])
    return g.difference(U([LineString([(-.12, .15), (-.05, .05), (-.09, -.05)]).buffer(.0048), LineString([(-.05, .05), (.06, .02), (.13, .08)]).buffer(.0042)]))


def props():
    o = dict(hostr=host(1, 5), hostn=host(2, 11), wheel=wheel(), chariot=chariot(), seat=seat(), arrowr=arrow(tint=1), arrown=arrow(tint=2), spear=spear(), helmet=helmet(), ship=ship(), pillar=pillar(), beam=beam(), die=die(), grass0={0: tufts(-3.4, 3.4, 3)}, grass1={0: tufts(-3.4, 3.4, 8, amp=.045, tall=.11, dens=22)}, dune0={0: dunes(-3.6, 3.6, 1.2, .11)}, dune1={0: dunes(-3.6, 3.6, 3.9, .15)}, sea0={0: sea(-2.6, 2.6, 1)}, sea1={0: sea(-2.6, 2.6, 5, .062, .64)}, slope={0: slope()}, stone={0: stone()}, floor={0: box(-3.4, -2.2, 3.4, 0).difference(LineString([(-4, -.055), (4, -.055)]).buffer(.006)).difference(LineString([(-4, -.235), (4, -.235)]).buffer(.006)).difference(U([A.translate(A.rotate(box(-.055, -.055, .055, .055), 45), x, -.145) for x in np.arange(-3.3, 3.4, .22)]))})
    for i, (n, r_, w) in enumerate(((16, .0300, 5), (11, .0200, 4), (24, .0460, 6), (9, .0150, 0))): o['gear%d' % i] = {3 if i % 2 else 0: gear(n, r_, .16 if w else .28, w)}
    o['bobbin'] = {1: bobbin()}; return o


if __name__ == '__main__':
    import cv2; sys.path.insert(0, '.'); from pup import view; from pup_kit import geom
    PAL = {0: (26, 22, 20), 1: (27, 31, 168), 2: (110, 60, 20), 3: (18, 83, 154), 4: (225, 236, 243)}; O = props(); T = []
    for n, g in O.items():
        b = U(list(g.values())).bounds; b = (max(b[0], -2.2), max(b[1], -.7), min(b[2], 2.8), b[3]); k = min(330 / (b[2] - b[0]), 330 / (b[3] - b[1])); T.append(view([([q - [(b[0] + b[2]) / 2, b[1]] for q in geom(g[c], .0008 if k < 2000 else .00008)], 180, PAL[c]) for c in g], w=360, h=360, k=k, ground=15, bg=(200, 205, 205), ss_=2))
    while len(T) % 7: T.append(np.full_like(T[0], 40))
    cv2.imwrite('../shots/pup/props.png', np.vstack([np.hstack(T[i:i + 7]) for i in range(0, len(T), 7)])); print({n: sum(len(q) for c in g for q in geom(g[c], .0008)) for n, g in O.items()})
