"""The quiet pages: privacy, cookies, terms (in the site's own look, wording kept, stale facts put right) and the 404.   python3 build/light.py"""
import re, json, sys
B = 'work/build/'; R = 'site/'
sys.path.insert(0, B)
DAY = '24 December 2026'; ISO = '2026-12-24T09:00:00+05:30'
NOTE = ('</a> — the only channel that is monitored.', '</a>, the only channel that is monitored.')
FIX = {
 'privacy': [NOTE,
  ('based in Delhi Cantonment, Delhi, India', 'based in New Delhi, India'),
  ('Everything formal — requests, complaints, legal notices — is handled', 'Everything formal (requests, complaints, legal notices) is handled'),
  ('The contact form on the home page, the book waitlist form and the journal sign-up form each ask for a <strong>name</strong>, an <strong>email address</strong>, an optional <strong>subject</strong> and your <strong>message</strong>. That is all they ask for,',
   'The form on the home page and the one on the <a href="/contact/">contact page</a> ask for a <strong>name</strong>, an <strong>email address</strong>, an optional <strong>subject</strong> and your <strong>message</strong>. The journal sign-up form asks only for an <strong>email address</strong>. That is all they ask for,'),
  ('keeps standard technical logs — typically your IP address,', 'keeps standard technical logs: typically your IP address,'),
  ('<h3>c. A preference stored on your own device</h3>', '<h3>c. Two preferences stored on your own device</h3>'),
  ('If you use that switch, the choice is saved in your browser\'s <code>localStorage</code> under the key <code>sk-doc-theme</code>. It is a single word such as <code>light</code>. It is not a cookie, it is never transmitted anywhere, it contains nothing that identifies you, and clearing your browser\'s site data removes it.',
   'If you use that switch, the choice is saved in your browser\'s <code>localStorage</code> under the key <code>sk-doc-theme</code>, as a single word such as <code>light</code>. The main pages let you switch their animation on or off. If you use that switch, the choice is saved the same way under the key <code>motion</code>, as the word <code>on</code> or <code>off</code>. Neither is a cookie, neither is ever transmitted anywhere, they contain nothing that identifies you, and clearing your browser\'s site data removes them.'),
  ('No cookies of any kind — not analytics,', 'No cookies of any kind: not analytics,'),
  ('so that no request — and therefore no IP address — is sent', 'so that no request, and therefore no IP address, is sent'),
  ('or by email — Article 6(1)(a)', 'or by email: Article 6(1)(a)'),
  ('protecting it from abuse — Article 6(1)(f)', 'protecting it from abuse: Article 6(1)(f)'),
  ('as long as it is useful to keep — typically because a conversation is ongoing or because it is a record of a recognition or an enquiry worth retaining — and delete it', 'as long as it is useful to keep (typically because a conversation is ongoing or because it is a record of a recognition or an enquiry worth retaining) and delete it'),
  ('small amount of data involved — a message you chose to send — this is', 'small amount of data involved (a message you chose to send), this is'),
  ('supervisory authority — in the UK, the', 'supervisory authority: in the UK, the'),
  ('voluntarily submitted</strong> — your name, email address and message — collected', 'voluntarily submitted</strong> (your name, email address and message), collected'),
  ('the applicable law allows — one month', 'the applicable law allows: one month'),
  ('9. How to contact me — and how', '9. How to contact me, and how'),
  ('Anything sent physically — a letter, a legal notice, a courier or a summons delivered by hand — is not', 'Anything sent physically (a letter, a legal notice, a courier or a summons delivered by hand) is not'),
  ('in the subject line — for example <em>', 'in the subject line (for example <em>'),
  ('<em>Legal notice</em> — and tell me', '<em>Legal notice</em>) and tell me'),
  ('as well as, writing to me — your data protection', 'as well as, writing to me (your data protection'),
  ('Data Protection Board in India — and those bodies', 'Data Protection Board in India), and those bodies'),
  ('handles data changes — for example if analytics were ever added — this page', 'handles data changes (for example if analytics were ever added), this page'),
 ],
 'cookies': [NOTE,
  ('consent banner here — there is nothing', 'consent banner here: there is nothing'),
  ('<h2>2. The one thing that is stored on your device</h2>', '<h2>2. The two things that can be stored on your device</h2>'),
  ('If you press that switch, your choice is remembered using <code>localStorage</code> — a browser feature that is related', 'The main pages let you switch their animation on or off. If you press either switch, your choice is remembered using <code>localStorage</code>, a browser feature that is related'),
  ('It simply sits in your browser so the page does not forget your preference next time.', 'It simply sits in your browser so the pages do not forget your preference next time.'),
  ('</tr></tbody>', '</tr><tr><td><code>motion</code></td><td>The word <code>on</code> or <code>off</code></td><td>Remembers whether you want the animation on the main pages</td><td>Until you clear your browser\'s site data</td></tr></tbody>'),
  ('<p>It holds no identifier, nothing personal, and nothing that', '<p>They hold no identifier, nothing personal, and nothing that'),
  ('It is only ever written if you actually press the switch.', 'Each is only ever written if you actually press its switch.'),
  ('in your browser settings removes it, as does browsing', 'in your browser settings removes both, as does browsing'),
  ('Nothing on the site will break — the guides simply return to their default theme.', 'Nothing on the site will break: the guides simply return to their default theme, and the main pages go back to following your device\'s own motion setting.'),
  ('raise about this page — a question, a correction or a complaint — should', 'raise about this page (a question, a correction or a complaint) should'),
 ],
 'terms': [NOTE,
  ('an individual in Delhi, India', 'an individual in New Delhi, India'),
  ('anything here freely — a link back is all I ask.', 'anything here freely. A link back is all I ask.'),
  ('stated in each caption — Creative Commons,', 'stated in each caption: Creative Commons,'),
  ('organisation names</strong> — including the', 'organisation names</strong>, including the'),
  ('and other institutions — belong to', 'and other institutions, belong to'),
  ('correct mistakes — if you find one, please tell me — but I cannot', 'correct mistakes, and if you find one, please tell me, but I cannot'),
  ('somewhere else — a bookseller, a datasheet, an institution — that site', 'somewhere else (a bookseller, a datasheet, an institution), that site'),
  ('10. Notices — email only', '10. Notices: email only'),
  ('email it — attach a scan', 'email it: attach a scan'),
 ],
}
DESC = {
 'privacy': 'How siddhantkumar.in handles personal data: no cookies, no analytics, no tracking. What a form sends, who carries it, and your rights under GDPR, DPDP and CCPA.',
 'cookies': 'siddhantkumar.in sets no cookies: no analytics, no advertising, no tracking. Only two preferences can be stored on your device, and they never leave it.',
 'terms': 'Terms for using siddhantkumar.in: copyright in the poems, essays and build guides, how other people’s pictures are used, and safety notes for electronics.',
}
LOOK = {'privacy': ('#123f63', 'Privacy'), 'cookies': ('#6f3312', 'Cookies'), 'terms': ('#14443a', 'Terms')}

foot = re.search(r'(?s)<footer class="foot".*?</footer>', open(B + 'home.html', encoding='utf-8').read()).group(0)
UP = '../../'
foot = re.sub(r'href="(?!https?:|mailto:)([^"]*)"', lambda m: 'href="' + (UP + 'index.html' + m.group(1) if m.group(1).startswith('#') else UP + m.group(1)) + '"', foot)

def curl(s):   # straight quotes in the running text -> proper ones; tags are left alone
    out = []
    for part in re.split(r'(<[^>]+>)', s):
        if not part.startswith('<'):
            part = re.sub(r"(?<=\w)'(?=\w)|(?<=s)'(?=\s)", '’', part); part = re.sub(r'"([^"]*)"', '“\\1”', part)
        out.append(part)
    return ''.join(out)

for page, (hue, crumb) in LOOK.items():
    src = open(B + 'legal/' + page + '.html', encoding='utf-8').read()
    main = re.search(r'(?s)<main[^>]*>(.*?)</main>', src).group(1)
    for a, b in FIX[page]:
        assert main.count(a) == 1, (page, main.count(a), a[:80]); main = main.replace(a, b)
    assert ' — ' not in main, (page, re.findall(r'.{30} — .{30}', main))
    get = lambda pat: re.search(pat, src).group(1)
    title = get(r'<title>(.*?)</title>'); desc = DESC.get(page) or get(r'name="description" content="([^"]*)"'); url = get(r'rel="canonical" href="([^"]*)"')
    h1 = re.search(r'<h1>(.*?)</h1>', main).group(1)
    short = re.search(r'(?s)<div class="tldr">\s*<h2>(.*?)</h2>(.*?)</div>', main); body = main[short.end():]
    note = re.search(r'(?s)<div class="note">(.*?)</div>', body).group(1); body = re.sub(r'(?s)<div class="note">.*?</div>', '', body)
    toc = []
    def head(m):
        n, t = m.group(1), m.group(2); toc.append((n, t)); return f'<h2 id="s{n}"><span>{n}</span> {t}</h2>'
    body = re.sub(r'<h2>(\d+)\. (.*?)</h2>', head, body)
    def table(m):
        t = m.group(1); names = [re.sub(r'<.*?>', '', x).strip() for x in re.findall(r'(?s)<th[^>]*>(.*?)</th>', t)]
        def row(r):
            k = iter(names); return '<tr role="row">' + re.sub(r'(?s)<td>(.*?)</td>', lambda c: f'<td role="cell" data-h="{next(k)}"><div>{c.group(1)}</div></td>', r.group(1)) + '</tr>'
        t = re.sub(r'(?s)<tr>(.*?)</tr>', row, t).replace('<th>', '<th role="columnheader">').replace('<thead>', '<thead role="rowgroup">').replace('<tbody>', '<tbody role="rowgroup">')
        return '<div class="table"><table role="table">' + t + '</table></div>'
    body = re.sub(r'(?s)<table>(.*?)</table>', table, body)
    body = re.sub(r'href="/(legal|contact)/', lambda m: 'href="' + UP + m.group(1) + '/', body)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": "https://siddhantkumar.in/#website"}, "about": {"@id": "https://siddhantkumar.in/#person"}, "publisher": {"@id": "https://siddhantkumar.in/#person"}, "dateModified": ISO},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Siddhant Kumar", "item": "https://siddhantkumar.in/"}, {"@type": "ListItem", "position": 2, "name": "Legal", "item": "https://siddhantkumar.in/legal/privacy/"}, {"@type": "ListItem", "position": 3, "name": crumb}]}]}
    esc = desc.replace('"', '&quot;')
    here = lambda k: ' aria-current="page"' if k == page else ''
    html = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{esc}">
<meta name="author" content="Siddhant Kumar">
<meta name="robots" content="index,follow,max-snippet:-1">
<meta name="theme-color" content="{hue}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Siddhant Kumar">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{esc}">
<meta property="og:image" content="https://siddhantkumar.in/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A red pop-up book open on a paper sea, with the Tricolour on a mountain">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{UP}favicon.ico" sizes="32x32">
<link rel="icon" href="{UP}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{UP}assets/icon-180.png">
<link rel="manifest" href="{UP}site.webmanifest">
<link rel="preload" href="{UP}assets/fonts/display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{UP}assets/fonts/text.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{UP}assets/site.css">
<link rel="stylesheet" href="{UP}legal/legal.css">
<script src="{UP}assets/site.js"></script>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}
</script>
</head>
<body class="legal" style="--hue:{hue}">
<a class="skip" href="#s1">Skip to the text</a>
<header class="bar">
  <a class="bar-name" href="{UP}">Siddhant Kumar</a>
  <nav aria-label="Main"><a href="{UP}#accolades">Accolades</a><a href="{UP}#letters">Letters</a><a href="{UP}#books">Books</a><a href="{UP}projects/rescueweaver.html">RescueWeaver</a><a href="{UP}#ventures">Ventures</a><a href="{UP}contact/">Contact</a></nav>
  <button type="button" data-toc>Contents</button>
</header>

<main>
<header class="top" data-bar="paper" data-stage>
  <div class="top-l">
    <h1>{h1}</h1>
    <p>Last updated <time datetime="{ISO[:10]}">{DAY}</time></p>
    <nav aria-label="Legal pages"><a class="go" href="../privacy/"{here('privacy')}>Privacy</a> <a class="go" href="../cookies/"{here('cookies')}>Cookies</a> <a class="go" href="../terms/"{here('terms')}>Terms</a></nav>
  </div>
  <div class="short">
    <h2>{short.group(1)}</h2>
    {curl(short.group(2).strip())}
  </div>
</header>

<div class="doc" data-bar="ink">
  <nav class="list" aria-label="On this page"><ol>{''.join(f'<li><a href="#s{n}">{curl(t)}</a></li>' for n, t in toc)}</ol></nav>
  <div class="words">
{curl(body.strip())}
    <aside>{curl(note.strip())}</aside>
  </div>
</div>
</main>

{foot}
<script>
/* the list on the left keeps your place */
(function(){{ const L=[...document.querySelectorAll('.list a')],H=L.map(a=>document.querySelector(a.hash)); const go=()=>{{ let k=0; H.forEach((h,i)=>{{ if(h.getBoundingClientRect().top<innerHeight*.34)k=i }}); L.forEach((a,i)=>i===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')) }}; addEventListener('scroll',go,{{passive:true}}); go() }})();
</script>
</body>
</html>
'''
    open(R + 'legal/' + page + '/index.html', 'w', encoding='utf-8').write(html); print(page, len(html), 'sections', len(toc))
lost = open(B + 'lost.html', encoding='utf-8').read(); open(R + '404.html', 'w', encoding='utf-8').write(lost); print('404', len(lost))
