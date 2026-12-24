"""A red paper post box for the contact page.  python postbox.py --px 900 --spp 40"""
import sys, os, argparse, json
ap = argparse.ArgumentParser()
ap.add_argument('--h', type=int, default=1500)
ap.add_argument('--spp', type=int, default=36)
ap.add_argument('--threads', type=int, default=2)
ap.add_argument('--out', default='../frames/postbox')
ar = ap.parse_args()
from spreads import *
from spreadR import lathe

w, h = round(ar.h * .72), ar.h
sc, cam, li, gr = setup(w, h, ar.spp, catch=False)
sc.render.threads_mode = 'FIXED'
sc.render.threads = ar.threads
R1, R2, BK, CRM = P('#c2231c', .04), P('#a01712', .04), P('#1b1a1c', .02), P('#f4ead2', .06)
R = .60


def curved(img, a, z0, z1, r, n=40, name='print'):
    """A printed sheet wrapped round the front of the box; a = half-angle in degrees."""
    v, f, uv = [], [], []
    for j in range(2):
        for i in range(n + 1):
            t = math.radians(-90 + lerp(-a, a, i / n))
            v.append((r * math.cos(t), r * math.sin(t), z1 if j else z0))
            uv.append((i / n, float(j)))
    for i in range(n):
        f.append((i, i + 1, n + 2 + i, n + 1 + i))
    o = mesh(v, f, printed(os.path.join(TEX, img)), name, uv)
    smooth(o, 60)
    return o


def arc(r0, r1, z0, z1, a, mat, n=36, name='arc'):
    """A block that follows the curve of the box."""
    v, f = [], []
    for i in range(n + 1):
        t = math.radians(-90 + lerp(-a, a, i / n))
        c, s = math.cos(t), math.sin(t)
        for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1)):
            v.append((r * c, r * s, z))
    for i in range(n):
        p, q = i * 4, i * 4 + 4
        for k in range(4):
            f.append((p + k, q + k, q + (k + 1) % 4, p + (k + 1) % 4))
    f += [(3, 2, 1, 0), (n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3)]
    o = mesh(v, f, mat, name)
    b = o.modifiers.new('b', 'BEVEL')
    b.width = .006
    b.segments = 2
    b.limit_method = 'ANGLE'
    smooth(o, 40)
    return o


lathe([(.655, 0), (.665, .015), (.665, .235), (.640, .262), (.612, .270)], BK, 128, name='base')
lathe([(R, .262), (R, 1.80)], R1, 160, name='body')
lathe([(R, .300), (.618, .305), (.618, .335), (R, .340)], R2, 128, name='ring')
lathe([(R, 1.775), (.640, 1.790), (.655, 1.815), (.655, 1.850), (.640, 1.865)], R2, 128, name='collar')
# the cap: a fluted rim and a shallow dome
lathe([(.640, 1.855), (.735, 1.862), (.752, 1.885), (.752, 1.945), (.735, 1.968), (.690, 1.975)], R1, 288, flute=lambda z, a: 1 + (.0085 * math.cos(44 * a) if 1.87 < z < 1.96 else 0), name='rim')
dome = [(.690, 1.972)] + [(.690 * math.cos(math.radians(q)), 1.985 + .235 * math.sin(math.radians(q))) for q in range(4, 89, 5)] + [(.0, 2.222)]
lathe(dome, R1, 160, name='dome')
lathe([(.060, 2.205), (.085, 2.222), (.085, 2.240), (.045, 2.262), (.0, 2.268)], R2, 48, name='knob')
# the mouth
arc(R - .02, R + .050, 1.468, 1.660, 31, R2, name='mouth')
arc(R + .02, R + .115, 1.622, 1.676, 33, R1, name='hood')
arc(R + .030, R + .0535, 1.538, 1.592, 25, P('#0c0a0b', .0), name='slot')
# the door, its hinges and its lock
arc(R - .01, R + .012, .395, 1.035, 35, R1, name='door')
for z in (.500, .930):
    o = arc(R, R + .030, z - .035, z + .035, 4, R2, 10, 'hinge')
    o.rotation_euler = (0, 0, math.radians(-37))
k = arc(R, R + .034, .690, .765, 2.6, foil('#d9a23c', .3), 10, 'lock')
k.rotation_euler = (0, 0, math.radians(31.4))
def bent(g, z, r, mat, th=.012, name='word'):
    """Cut paper letters, bent to the curve of the box."""
    o = card(g, mat, th, name, .002)
    me = o.data
    # enough points along long straight edges for a smooth bend
    v = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get('co', v)
    v = v.reshape(-1, 3)
    t = math.radians(-90) + v[:, 0] / r
    q = r + v[:, 2]
    me.vertices.foreach_set('co', np.stack([q * np.cos(t), q * np.sin(t), v[:, 1] + z], 1).ravel())
    me.update()
    return o


from shapes import evenodd
W = json.load(open('letters_word.json'))
k = .66 / W['w']
g = evenodd([[((x - W['w'] / 2) * k, y * k) for x, y in r] for r in W['rings']], 1e-6).segmentize(.012)
bent(g, 1.292, R + .001, CRM)
arc(R - .01, R + .020, .452, .978, 27.5, CRM, name='plate')
curved('pb_plate.png', 26, .468, .962, R + .0215)
look(cam, (0, 0, 1.128), -13, 7, 9, 62)
cam.data.type = 'ORTHO'
cam.data.sensor_fit = 'VERTICAL'
cam.data.ortho_scale = 2.46
bpy.context.view_layer.update()
sc.render.filepath = os.path.abspath(os.path.join(ar.out, 'box.png'))
bpy.ops.render.render(write_still=True)
print('done', w, h)
