"""Outline a word as polygons for the paper modeller: python glyphs.py font.ttf WORD out.json [tracking]"""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen


class Flat(BasePen):
    def __init__(s, gs):
        super().__init__(gs)
        s.r = []

    def _moveTo(s, p):
        s.r.append([p])

    def _lineTo(s, p):
        s.r[-1].append(p)

    def _curveToOne(s, a, b, c):
        p = s._getCurrentPoint()
        for i in range(1, 11):
            t = i / 10
            u = 1 - t
            s.r[-1].append((u**3 * p[0] + 3 * u * u * t * a[0] + 3 * u * t * t * b[0] + t**3 * c[0], u**3 * p[1] + 3 * u * u * t * a[1] + 3 * u * t * t * b[1] + t**3 * c[1]))

    def _closePath(s):
        pass


f = TTFont(sys.argv[1])
cm, gs = f.getBestCmap(), f.getGlyphSet()
print('axes', [(a.axisTag, a.minValue, a.defaultValue, a.maxValue) for a in f['fvar'].axes] if 'fvar' in f else 'static', 'has', [c for c in sys.argv[2] if ord(c) in cm])
x = 0
out = []
up = f['head'].unitsPerEm
tr = float(sys.argv[4]) if len(sys.argv) > 4 else 0
for c in sys.argv[2]:
    g = gs[cm[ord(c)]]
    p = Flat(gs)
    g.draw(p)
    out += [[((q[0] + x) / up, q[1] / up) for q in r] for r in p.r]
    x += g.width + tr * up
json.dump({'w': (x - tr * up) / up, 'rings': out}, open(sys.argv[3], 'w'))
print('width', (x - tr * up) / up, len(out), 'rings')
