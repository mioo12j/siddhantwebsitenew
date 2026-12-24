import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
R='work/npm/node_modules/@fontsource-variable/big-shoulders-stencil/files/'
src=[f for f in os.listdir(R) if 'latin-opsz' in f and 'ext' not in f] or [f for f in os.listdir(R) if 'latin-wght' in f or 'latin-standard' in f or 'latin-full' in f]
print(src); f=TTFont(R+src[0]); print([(a.axisTag,a.minValue,a.defaultValue,a.maxValue) for a in f['fvar'].axes])
ax={a.axisTag:None for a in f['fvar'].axes}; lim={}
if 'opsz' in ax: lim['opsz']=72
lim['wght']=(500,900); f=instancer.instantiateVariableFont(f,lim); f.flavor=None; t='work/fonts/_s.ttf'; f.save(t)
o='site/assets/fonts/stencil.woff2'
subset.main([t,'--unicodes=U+0020-007E,U+00B7,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2026,U+00B0,U+00D7,U+20B9','--layout-features=kern,liga,calt,ccmp,lnum,tnum','--flavor=woff2','--output-file='+o,'--no-hinting','--desubroutinize']); os.remove(t); print(os.path.getsize(o))
