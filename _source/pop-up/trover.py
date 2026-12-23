import sys,time; sys.path.insert(0,'.')
from book import *; import rover
w,h,spp=map(int,sys.argv[1:4]); views=[tuple(map(float,v.split(','))) for v in sys.argv[4:]]
sc,cam,li,gr=setup(w,h,spp); gr.location=(0,0,0); R=rover.build()
P=[dict(head=(-.35,.05,.12),tail=(.25,.34),feet=[(0,0),(.0,0),(0,0),(0,0)]),dict(h=1.18,pitch=-.06,feet=[(.26,.0),(-.22,.0),(-.22,0),(.26,.0)],head=(.1,.1,0),tail=(-.3,.3)),dict(h=.55,head=(0,.15,.25),tail=(.4,.2)),dict(h=1.1,pitch=.1,feet=[(.5,.5),(0,0),(0,0),(0,0)],head=(-.4,-.2,.3),tail=(.5,.4))]
for i,(p,az,el,d,ln) in enumerate(views):
    rover.pose(R,**P[int(p)]); bpy.context.view_layer.update(); look(cam,(.1,0,1.0),az,el,d,ln); sc.render.filepath=f'{HERE}/../shots/rv{i}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print(i,round(time.time()-t,1),'s',flush=True)
print('tris',sum(len(o.data.polygons) for o in sc.objects if o.type=='MESH'))
