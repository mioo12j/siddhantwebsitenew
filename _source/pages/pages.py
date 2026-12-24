"""Pages that sit one folder down: put in the shared footer, then write them into the site."""
import re,sys,os
B='work/build/'; R='site/'
f=re.search(r'(?s)<footer class="foot".*?</footer>',open(B+'home.html',encoding='utf-8').read()).group(0)
def foot(up,cls=''): 
    s=re.sub(r'href="(?!https?:|mailto:)([^"]*)"',lambda m:'href="'+(up+'index.html'+m.group(1) if m.group(1).startswith('#') else up+m.group(1))+'"',f); return s
for src,out,up in [('rescueweaver.html','projects/rescueweaver.html','../'),('contact.html','contact/index.html','../')]:
    s=open(B+src,encoding='utf-8').read().replace('{{foot}}',foot(up)); os.makedirs(os.path.dirname(R+out),exist_ok=True); open(R+out,'w',encoding='utf-8').write(s); print(out,len(s))
