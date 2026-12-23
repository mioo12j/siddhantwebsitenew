import subprocess,os,sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
R='/tmp/claude-0/s/181525704906/scratchpad/npm/node_modules/'; O='/tmp/claude-0/s/181525704906/scratchpad/fonts/'; os.makedirs(O,exist_ok=True)
LAT='U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2026,U+2022,U+00B7,U+2190-2193,U+2197,U+20B9,U+2212,U+00D7,U+2032,U+2033'
def go(src,out,axes=None,uni=LAT,feats='kern,liga,calt,ccmp,locl,mark,mkmk,onum,lnum,pnum,tnum,case,frac,smcp,c2sc'):
    f=TTFont(R+src)
    if axes: f=instancer.instantiateVariableFont(f,axes)
    f.flavor=None; t='/tmp/claude-0/s/181525704906/scratchpad/fonts/_t.ttf'; f.save(t)
    a=[t,'--unicodes='+uni,'--layout-features='+feats,'--flavor=woff2','--output-file='+O+out,'--no-hinting','--desubroutinize']
    subset.main(a); print(out,os.path.getsize(O+out))
V='@fontsource-variable/'; S='@fontsource/'
nsd=V+'noto-serif-display/files/noto-serif-display-'
go(nsd+'latin-wdth-normal.woff2','display.woff2',{'wdth':62.5,'wght':(300,650)})
go(nsd+'latin-wdth-italic.woff2','display-i.woff2',{'wdth':62.5,'wght':(300,650)})
go(nsd+'latin-ext-wdth-normal.woff2','display-x.woff2',{'wdth':62.5,'wght':(300,650)},'U+0101,U+012B,U+016B,U+1E43,U+015B,U+1E63,U+1E47,U+014D,U+1E6D,U+1E0D')
go(nsd+'latin-ext-wdth-italic.woff2','display-xi.woff2',{'wdth':62.5,'wght':(300,650)},'U+0101,U+012B,U+016B,U+1E43,U+015B,U+1E63,U+1E47,U+014D,U+1E6D,U+1E0D')
y=V+'ysabeau/files/ysabeau-latin-wght-'
go(y+'normal.woff2','text.woff2',{'wght':(300,800)}); go(y+'italic.woff2','text-i.woff2',{'wght':(300,700)})
go(V+'ysabeau/files/ysabeau-latin-ext-wght-normal.woff2','text-x.woff2',{'wght':(300,800)},'U+0101,U+012B,U+016B,U+1E43,U+015B,U+1E63,U+1E47,U+014D')
s=V+'sofia-sans-extra-condensed/files/sofia-sans-extra-condensed-latin-wght-'
go(s+'normal.woff2','sofia.woff2',{'wght':(400,900)}); go(s+'italic.woff2','sofia-i.woff2',{'wght':(400,900)})
go(V+'jost/files/jost-latin-wght-normal.woff2','jost.woff2',{'wght':(300,800)}); go(V+'jost/files/jost-latin-wght-italic.woff2','jost-i.woff2',{'wght':(300,800)})
b=V+'bodoni-moda/files/bodoni-moda-latin-'
go(b+'opsz-normal.woff2','bodoni.woff2',{'wght':(400,700)}); go(b+'opsz-italic.woff2','bodoni-i.woff2',{'wght':(400,700)})
go(V+'martian-mono/files/martian-mono-latin-wdth-normal.woff2','mono.woff2',{'wdth':75,'wght':(300,700)},LAT+',U+2500-257F,U+2580-259F,U+25B2,U+25BC,U+25CF')
go(S+'libre-caslon-condensed/files/libre-caslon-condensed-latin-400-normal.woff2','caslon.woff2'); go(S+'libre-caslon-condensed/files/libre-caslon-condensed-latin-400-italic.woff2','caslon-i.woff2'); go(S+'libre-caslon-condensed/files/libre-caslon-condensed-latin-600-normal.woff2','caslon-b.woff2')
D='U+0900-097F,U+0964-0965,U+200C,U+200D,U+25CC,U+0020-0040,U+2018,U+2019,U+201C,U+201D,U+2013'
DF='*'
go(S+'rozha-one/files/rozha-one-devanagari-400-normal.woff2','rozha-d.woff2',None,D,DF); go(S+'rozha-one/files/rozha-one-latin-400-normal.woff2','rozha.woff2')
go(S+'tiro-devanagari-hindi/files/tiro-devanagari-hindi-devanagari-400-normal.woff2','tiro-d.woff2',None,D,DF)
os.remove(O+'_t.ttf')
