import json,html,re,os,copy
B='work/build/'; R='site/'
exec(open(B+'letters.py').read().split("assert len(L)==27")[0]) if False else None
L=json.load(open(B+'letters.json')); P=json.load(open(B+'projects.json')); e=lambda s:html.escape(s,quote=False).replace("'", "’")
dims={'letter-1':(898,1280),'letter-2':(1124,1600),'letter-3':(901,1280),'letter-4':(899,1280),'letter-5':(1364,1948),'letter-6':(899,1280),'letter-7-part1':(899,1280),'letter-7-part2':(1124,1600),'letter-harvard-engell':(1000,1294),'letter-stanford-miller':(957,941)}
o=[]
for x in L:
    lang=' lang="hi"' if x.get('hi') else ''
    body=''.join('<p>'+e(p)+'</p>' for p in x['b'])
    scan=''
    if x.get('scan'):
        scan='<div class="scan">'+''.join(f'<a href="assets/letters/{s}.webp"><img src="assets/letters/{s}.webp" alt="The letter from {e(x["n"])}, page {i+1}" width="{dims[s][0]}" height="{dims[s][1]}" loading="lazy"></a>' for i,s in enumerate(x['scan']))+f'<p>{"The letter itself." if len(x["scan"])==1 else "The letter itself, both pages."}</p></div>'
    words=f'<div class="words">{body}</div>' if body else ''
    o.append(f'''    <details class="letter" id="letter-{x['id']}"><summary><span class="who">{e(x['n'])}</span><span class="office">{e(x['p'])}</span><span class="where"><span>{e(x['w'])}</span>{'<span>'+x['d']+'</span>' if x.get('d') else ''}</span></summary><div class="sheet"{lang}><p class="lead">{e(x['lead'])}</p>{words}{scan}</div></details>''')
letters='\n'.join(o)
g=' <i>/</i> '.join(f'<a href="projects/docs/{p["s"]}.html">{e(p["t"])}</a>' for p in P if p['s'])
# structured data: start from what the site already said, take out invented ratings, correct the quotes
import subprocess
old=subprocess.run(['git','-C',R,'show','72cc512:index.html'],capture_output=True,text=True).stdout
D=json.loads(re.search(r'(?s)<script type="application/ld\+json">(.*?)</script>',old).group(1)); by={x['id']:x for x in L}
def strip(d):
    if isinstance(d,dict):
        for k in ('aggregateRating','reviewRating'): d.pop(k,None)
        for v in d.values(): strip(v)
    elif isinstance(d,list):
        for v in d: strip(v)
strip(D)
for n in D['@graph']:
    t=n.get('@type'); i=n.get('@id','')
    if t=='Person':
        n['jobTitle']=['Poet','Author','Engineer','Founder','Researcher','Student']; n['address'].update(addressLocality='New Delhi',addressRegion='Delhi'); n['image']='https://siddhantkumar.in/assets/og-image.png'
        n['award']=[a for a in n['award'] if 'Inspire Talent Hub' not in a]; n['description']="Siddhant Kumar is an Indian poet, author, engineer, founder and researcher from New Delhi, and an India Book of Records 2027 record holder. He wrote the poetry collections 'Guardians in the Gale', 'Sham No Varunah' and 'The Sky Remembers Their Names', is building RescueWeaver, a 3D-printed six-legged rescue robot, and founded Inspire Talent Hub, Peacock One and Geo Terminal."
    if t=='ProfilePage': n['name']='Siddhant Kumar: poet, author, engineer, founder, researcher'; n['dateModified']='2026-12-23'; n['speakable']['cssSelector']=['.hero .copy','.rebus']; n['description']="The official page of Siddhant Kumar: the books, the six-legged rescue robot RescueWeaver, the ventures, the accolades and the letters people have written about the work."
    if t=='WebSite': n['description']='The official website of Siddhant Kumar, poet, author, engineer, founder and researcher from New Delhi, India.'
    if 'review' in n:
        rv=[]
        for who in ('adityanath','parnaik','devvrat','ap-singh','sarin','kalaiselvan','raja-subramani','thesleff'):
            x=by[who]; rv.append({'@type':'Review','author':{'@type':'Person','name':x['n'],'jobTitle':x['p']},'reviewBody':' '.join(x['b']) or x['lead'],'inLanguage':'hi' if x.get('hi') else 'en'})
        n['review']=rv
ld=json.dumps(D,ensure_ascii=False,indent=1).replace("robot dog called Rover","six-legged rescue robot called RescueWeaver"); assert 'Rover' not in ld and 'robot dog' not in ld, [l for l in ld.split('\n') if 'Rover' in l or 'robot dog' in l]
# the Inspire Talent Hub emblem, traced from its own logo; y runs up in the tracing
K={'navy':'#123a6b','gold':'#d99a26'}
def em():
    o={}
    for x in json.load(open(B+'../pop/emblem.json')):
        q=[(round(a*1000),round(-b*1000)) for a,b in x['pts']]; d='M%d %dl'%q[0]+' '.join('%d %d'%(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]) for i in range(1,len(q)) if q[i]!=q[i-1])+'z'; o.setdefault(x['col'],[]).append(d)
    return ''.join(f'<path fill="{K[c]}" d="{"".join(v).replace(" -","-")}"/>' for c,v in o.items())
qr=open(B+'qr.svg.txt').read()
s=open(B+'home.html',encoding='utf-8').read().replace('{{letters}}',letters).replace('{{guides}}',g).replace('{{jsonld}}',ld).replace('{{emblem}}',em()).replace('{{qr}}',qr)
open(R+'index.html','w',encoding='utf-8').write(s); print(len(s),'bytes', s.count('<details'),'letters')
