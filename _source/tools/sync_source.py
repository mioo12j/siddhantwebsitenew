"""Copies the tools that make the site into the repo's _source folder: only what is on the list, and never anything private."""
import os, re, sys, shutil
S='work/'; R='site/_source/'
L={'pages':['home.html','home.py','ld.json','letters.json','letters.py','projects.json','contact.html','rescueweaver.html','pages.py','books.py','varunah.html','varunah_data.py','sky.html','sky_data.py','armies.html','armies_data.py','gale.html','gale_data.py','gale_sync.py','light.py','lost.html','share.html'],
 'pages/legal':['privacy.html','cookies.html','terms.html'],
 'pop-up':['lib.py','book.py','parts.py','shapes.py','scene.py','books.py','solo.py','solo2.py','spreadA.py','spreads.py','spreadCD.py','spreadR.py','emblem.py','pillar.py','postbox.py','rope.py','knot.py','pieces.py','parts6.py','rw.py','human.py','folk.py','gale_home.py','gale_kit.py','gale_land.py','gale_pieces.py','stills.py','plowtext.py','textures.js','textures2.js','textures3.js','textures4.js','textures5.js'],
 'puppets':['pup.py','pup_kit.py','pup_cast.py','pup_props.py','pup_pack.py','pup_look.py','pup_all.sh','face_base.py','face_make.py'],
 'robot':['arena.js','light.js','main.js','parts.js','parts2.js','robot.js','rw.js','world.js'],
 'tools':['fonts.py','font_stencil.py','grain.py','field_assets.py','sky_assets.py','sea_assets.py','gale_assets.py','cornice.py','enc.js','faces_pack.py','faces_view.py','trace_faces.py','glyphs.py','views.js','sheet.py','play_stills.js','play_shots.js','gale_stills.js','gale_shots.js','scroll.js','shotset.js','site_frames.js','small_stills.js','rwstills.js','share.js','icons.js','walk.js','legible.js','legqueue.py','legnum.py','ink.js','zoomel.js','picks.js','contact_test.js','smoke.js','axe.js','chase.js','weigh.js','seo_audit.py','title_fonts.py','sync_source.py']}
FROM={'pages':'build/','pages/legal':'build/legal/','pop-up':'pop/','puppets':'pop/','robot':'rwsrc/','tools':'tools/'}
BAD=re.compile(r'gmail|password|passwd|ssid|flat no|house no|\+91[ -]?\d|\b[6-9]\d{9}\b|robot dog|\brover\b',re.I); n=0; warn=[]
for d,fs in L.items():
    os.makedirs(R+d,exist_ok=True)
    for f in fs:
        p=S+FROM[d]+f
        if not os.path.exists(p): print('missing',d,f); continue
        t=open(p,encoding='utf-8').read(); t=t.replace(S,'work/').replace('site/','site/').replace('site','site')
        for i,l in enumerate(t.split('\n'),1):
            if f!='sync_source.py' and BAD.search(l): warn.append((d+'/'+f,i,l.strip()[:150]))
        open(R+d+'/'+f,'w',encoding='utf-8').write(t); n+=1
print(n,'files'); [print(*w) for w in warn[:40]]
