"""seo_audit.py : reads every public page of the site and reports what a search engine would trip over."""
import re, os, json, sys, html, collections, urllib.parse
from html.parser import HTMLParser
R = 'site/'; SITE = 'https://siddhantkumar.in/'; G = 'https://guardians.siddhantkumar.in/'
SKIP = ('_source/', 'projects/_build/', 'journal/_build/', '.git/', '.github/', 'node_modules/')
pages = []
for d, _, fs in os.walk(R):
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), R)
        if f.endswith('.html') and not p.startswith(SKIP): pages.append(p)
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.title = ''; s.meta = {}; s.links = []; s.imgs = []; s.h = []; s.canon = None; s.ld = []; s.ids = set(); s.lang = None; s._t = None; s._buf = ''; s.scripts = []; s.words = 0; s.skip = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if 'id' in a: s.ids.add(a['id'])
        if t == 'html': s.lang = a.get('lang')
        if t == 'meta': s.meta[a.get('name') or a.get('property') or ''] = a.get('content', '')
        if t == 'link' and a.get('rel') == 'canonical': s.canon = a.get('href')
        if t == 'link' and a.get('href'): s.scripts.append(a['href'])
        if t == 'script' and a.get('src'): s.scripts.append(a['src'])
        if t == 'a' and a.get('href') is not None: s.links.append(a['href'])
        if t == 'img': s.imgs.append(a)
        if t in ('title', 'h1', 'h2', 'h3') : s._t = t; s._buf = ''
        if t == 'script' and a.get('type') == 'application/ld+json': s._t = 'ld'; s._buf = ''
        elif t in ('script', 'style'): s.skip += 1
    def handle_data(s, d):
        if s._t: s._buf += d
        if not s.skip and s._t != 'ld': s.words += len(d.split())
    def handle_endtag(s, t):
        if s._t == 'ld' and t == 'script': s.ld.append(s._buf); s._t = None; return
        if s._t == t:
            b = ' '.join(s._buf.split())
            if t == 'title': s.title = s.title or b
            else: s.h.append((t, b))
            s._t = None
        if t in ('script', 'style') and s.skip: s.skip -= 1
D = {}
for p in sorted(pages):
    q = P(); q.feed(open(R + p, encoding='utf-8', errors='replace').read()); D[p] = q
def url(p):
    if p.startswith('book 1/'): return G + (p[7:] if p != 'book 1/index.html' else '')
    return SITE + (p[:-10] if p.endswith('index.html') else p)
issues = collections.defaultdict(list); T = collections.defaultdict(list); DD = collections.defaultdict(list); inbound = collections.Counter()
for p, q in D.items():
    nx = 'noindex' in q.meta.get('robots', '')
    if not q.title: issues['no title'].append(p)
    elif len(q.title) > 65: issues['title over 65 letters'].append(f'{p} ({len(q.title)})')
    desc = q.meta.get('description', '')
    if not desc and not nx: issues['no description'].append(p)
    elif len(desc) > 170: issues['description over 170'].append(f'{p} ({len(desc)})')
    elif desc and len(desc) < 70: issues['description under 70'].append(f'{p} ({len(desc)})')
    if not nx: T[q.title].append(p); DD[desc].append(p)
    if not q.canon and not nx: issues['no canonical'].append(p)
    elif q.canon and urllib.parse.unquote(q.canon) != url(p) : issues['canonical is another address'].append(f'{p} -> {q.canon}')
    n1 = [h for h in q.h if h[0] == 'h1']
    if len(n1) != 1: issues['not exactly one h1'].append(f'{p} ({len(n1)})')
    if not q.lang: issues['no language'].append(p)
    if 'og:image' not in q.meta and not nx: issues['no share picture'].append(p)
    for a in q.imgs:
        if 'alt' not in a: issues['picture without alt'].append(f"{p}: {a.get('src','')[:50]}")
        if not (a.get('width') and a.get('height')) : issues['picture without size'].append(p)
    for j in q.ld:
        try: json.loads(j)
        except Exception as e: issues['broken structured data'].append(f'{p}: {e}')
    if not q.ld and not nx: issues['no structured data'].append(p)
    base = os.path.dirname(p)
    for l in q.links + q.scripts + [a.get('src', '') for a in q.imgs]:
        if not l or l.startswith(('mailto:', 'tel:', 'data:', 'javascript:')): continue
        m = l
        if m.startswith(SITE): m = '/' + m[len(SITE):]
        elif m.startswith(('http:', 'https:', '//')): continue
        path, _, frag = m.partition('#'); path = urllib.parse.unquote(path.split('?')[0])
        if path == '': f = p
        elif path.startswith('/'): f = path[1:]
        else: f = os.path.normpath(os.path.join(base, path)) + ('/' if path.endswith('/') else '')
        if f in ('', './') : f = 'index.html'
        full = R + f
        if os.path.isdir(full): f = os.path.normpath(os.path.join(f, 'index.html')); full = R + f
        if not os.path.exists(full): issues['link to nothing'].append(f'{p} -> {l}'); continue
        if f in D and f != p: inbound[f] += 1
        if frag and f in D and frag not in D[f].ids: issues['link to a missing place on a page'].append(f'{p} -> {l}')
for t, L in T.items():
    if len(L) > 1: issues['same title'].append(f'{t[:60]} : {len(L)} pages, e.g. {L[:3]}')
for t, L in DD.items():
    if len(L) > 1 and t: issues['same description'].append(f'{t[:60]} : {len(L)} pages, e.g. {L[:3]}')
sm = set(re.findall(r'<loc>(.*?)</loc>', open(R + 'sitemap.xml', encoding='utf-8').read()))
U = {url(p): p for p in D if not p.startswith('book 1/')}
for u, p in U.items():
    if 'noindex' not in D[p].meta.get('robots', '') and u not in sm: issues['not in the sitemap'].append(p)
for u in sm:
    if u not in U: issues['in the sitemap, but no such page'].append(u)
for p in D:
    if inbound[p] == 0 and 'noindex' not in D[p].meta.get('robots', ''): issues['no page links here'].append(p)
print(len(D), 'pages;', len(sm), 'in the sitemap')
only = sys.argv[1:] 
for k, L in sorted(issues.items(), key=lambda z: -len(z[1])):
    print(f'\n== {k}: {len(L)}')
    g = collections.Counter(x.split('/')[0] if '/' in x else x for x in L)
    for x in (L if len(L) < 14 else L[:6]): print('   ', x[:200])
    if len(L) >= 14: print('    …', dict(collections.Counter('/'.join(x.split(':')[0].split(' ->')[0].split('/')[:2]) if x.startswith('projects/') else x.split('/')[0][:40] for x in L).most_common(8)))
