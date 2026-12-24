"""title_fonts.py : the homepage shows each book's title in that book's own typeface. These are those typefaces cut down to just the letters of the titles."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
F = 'site/assets/fonts/'
JOBS = [('sofia', 't-gale', 'GUARDIANS IN THE GALE Guardians in the Gale', 800), ('caslon', 't-varunah', 'Sham No Varunah', None), ('jost', 't-sky', 'THE SKY REMEMBERS THEIR NAMES The Sky Remembers Their Names', 800), ('bodoni', 't-armies', 'Between the Two Armies', 500), ('rozha-d', 't-sham', 'शं नो वरुणः', None), ('tiro-d', 't-motto', 'अहम् योग्यः अस्मि', None)]
tot = 0
for src, out, text, w in JOBS:
    f = TTFont(F + src + '.woff2')
    if 'fvar' in f:
        ax = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in f['fvar'].axes}; f = instancer.instantiateVariableFont(f, {t: (w if t == 'wght' and w else d) for t, (lo, d, hi) in ax.items()})
    o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['*'] if 'd' in src[-2:] or src.endswith('-d') else ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk']; o.hinting = False; o.notdef_outline = True; o.name_IDs = [0, 1, 2, 13, 14]
    s = subset.Subsetter(o); s.populate(text=text); s.subset(f); f.flavor = 'woff2'; f.save(F + out + '.woff2'); n = os.path.getsize(F + out + '.woff2'); tot += n; print(out, n, 'was', os.path.getsize(F + src + '.woff2'), len(f.getGlyphOrder()), 'glyphs')
print('all', tot)
