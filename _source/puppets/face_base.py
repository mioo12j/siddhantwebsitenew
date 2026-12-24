"""Bare heads in profile, one for every thinker who still needs a face. Everything is (forward, up) in metres, looking right."""
import sys, os, json, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import human as H, pup
from shapely.geometry import Polygon
from shapely.ops import unary_union
W = dict(
 clausewitz=dict(kind=dict(muscle='average', weight='average'), extra=[('nose/nose-hump-incr', .35), ('nose/nose-point-down', .25), ('chin/chin-prominent-decr', .25), ('head/head-age-incr', .35), ('forehead/forehead-trans-backward', .5), ('neck/neck-double-incr', .25), ('mouth/mouth-lowerlip-volume-decr', .4)]),
 nietzsche=dict(kind=dict(muscle='average', weight='average'), extra=[('nose/nose-hump-incr', .45), ('nose/nose-scale-vert-incr', .35), ('nose/nose-point-down', .4), ('eyebrows/eyebrows-trans-forward', 1.), ('forehead/forehead-trans-forward', .5), ('chin/chin-prominent-decr', .4), ('head/head-age-incr', .5), ('forehead/forehead-scale-vert-incr', .6)]),
 stockdale=dict(kind=dict(muscle='max', weight='average'), extra=[('chin/chin-prominent-incr', .6), ('chin/chin-height-incr', .5), ('chin/chin-jaw-drop-incr', .4), ('nose/nose-hump-incr', .5), ('nose/nose-scale-depth-incr', .4), ('head/head-age-incr', .7), ('neck/neck-double-incr', .2)]),
 aristotle=dict(kind=dict(muscle='average', weight='average'), extra=[('nose/nose-greek-incr', .7), ('nose/nose-scale-vert-incr', .3), ('eyebrows/eyebrows-trans-forward', .6), ('head/head-age-incr', .6), ('forehead/forehead-trans-forward', .4)]),
 rawls=dict(kind=dict(muscle='min', weight='min'), extra=[('nose/nose-scale-depth-incr', .7), ('nose/nose-scale-vert-incr', .7), ('nose/nose-hump-incr', .35), ('nose/nose-point-down', .3), ('head/head-scale-vert-incr', .8), ('chin/chin-height-incr', .4), ('head/head-age-incr', .8), ('chin/chin-prominent-incr', .15)]),
 camus=dict(kind=dict(muscle='average', weight='min'), extra=[('nose/nose-scale-depth-incr', .55), ('nose/nose-hump-incr', .30), ('nose/nose-point-up', .15), ('mouth/mouth-lowerlip-volume-incr', .3), ('chin/chin-prominent-incr', .25), ('forehead/forehead-scale-vert-incr', .3), ('eyebrows/eyebrows-trans-forward', .4)]),
 krishna=dict(kind=dict(muscle='min', weight='average'), extra=[('nose/nose-hump-decr', .4), ('nose/nose-point-down', .15), ('mouth/mouth-lowerlip-volume-incr', .6), ('mouth/mouth-upperlip-volume-incr', .5), ('head/head-age-decr', .5), ('nose/nose-scale-depth-incr', .15), ('chin/chin-prominent-decr', .1)]))


def head(n, parts=(0, 3)):
    w = W[n]; V = H.body(extra=w['extra'], **w['kind']); V = V - [0, 0, V[:13380, 2].min()]; T = pup.body_tris(); P = H.Pose(V, {}) if False else None
    q = np.stack([-V[:, 1], V[:, 2]], 1); top = V[:13380, 2].max(); keep = (V[T][:, :, 2] > top - .52).all(1); X = np.abs(V[T][:, :, 0]).max(1) < .19; t = T[keep & X]; A = q[t]; e1, e2 = A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]; a = np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]); g = unary_union([Polygon(p).buffer(.0004) for p, s in zip(A, a) if s > 1e-9]); g = max(g.geoms, key=lambda k: k.area) if hasattr(g, 'geoms') else g; o = np.array(Polygon(g.exterior).simplify(.00025).exterior.coords)
    # put the tip of the nose at 0,0
    f = o[(o[:, 1] > top - .22) & (o[:, 1] < top - .06)]; tip = f[np.argmax(f[:, 0])]; ear = V[[i for i in range(13380) if abs(V[i, 0]) > .066 and top - .20 < V[i, 2] < top - .08]]; e = np.array([-ear[:, 1].mean(), ear[:, 2].mean()]) if len(ear) else tip * 0; return o - tip, e - tip, top - tip[1]


if __name__ == '__main__':
    import cv2; R = {}; k = 1500; S = []
    for n in W:
        o, e, top = head(n); R[n] = dict(o=np.round(o, 5).tolist(), ear=e.tolist(), top=float(top)); im = np.full((760, 640, 3), 245, 'u1'); P = lambda q: np.round((np.asarray(q) * [1, -1] * k + [470, 340]) * 16).astype(int)
        cv2.fillPoly(im, [P(o)], (60, 50, 45), cv2.LINE_AA, 4)
        for i in range(-6, 3):
            for a, b in (((i * .05, -.3), (i * .05, .25)), ((-.32, i * .05 + .05), (.1, i * .05 + .05))): cv2.line(im, tuple(P(a)), tuple(P(b)), (190, 170, 120) if i else (0, 0, 220), 1, cv2.LINE_AA, 4)
            cv2.putText(im, '%.2f' % (i * .05), tuple((P((i * .05 + .002, -.27)) // 16).tolist()), 0, .42, (0, 0, 180), 1, cv2.LINE_AA); cv2.putText(im, '%.2f' % (i * .05 + .05), tuple((P((-.31, i * .05 + .052)) // 16).tolist()), 0, .42, (0, 0, 180), 1, cv2.LINE_AA)
        cv2.circle(im, tuple(P(e)), 6 * 16, (0, 120, 255), -1, cv2.LINE_AA, 4); cv2.putText(im, n, (14, 28), 0, .8, (0, 0, 0), 2, cv2.LINE_AA); S.append(im)
    json.dump(R, open('face_base.json', 'w')); S.append(np.full_like(S[0], 40)); cv2.imwrite('../shots/play/heads.png', np.vstack([np.hstack(S[:4]), np.hstack(S[4:])]))
