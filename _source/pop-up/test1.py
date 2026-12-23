import sys,time; sys.path.insert(0,'.')
from book import *; import spreadA
w,h,spp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); shots=sys.argv[4:]
sc,cam,li,gr=setup(w,h,spp); bk=Book(); items=[]; spreadA.build(bk,items)
bk.print_page(0,-1,'aL.png'); bk.print_page(1,1,'aR.png')
def show(it,on):
    obs=[o for o,_ in it.o] if isinstance(it,VFold) else (it.o if isinstance(it,Flap) else [it.o])
    for o in obs: o.hide_render=not on
for s in shots:
    name,open_,*c=s.split(','); a0=float(open_)*math.pi; az,el,dist,lens,tx,ty,tz=[float(x) for x in c] if c else (0,30,9.4,60,0,1.35,.55)
    M=Matrix.Identity(4); bk.update(M,[a0]+[0]*NL)
    for it in items: show(it,a0>.05); it.update(M,a0,0.)
    look(cam,(tx,ty,tz),az,el,dist,lens); sc.render.filepath=f'{HERE}/../shots/{name}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print(name,round(time.time()-t,1),'s',flush=True)
