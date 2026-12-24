"""Small standing emblem for the sentence on the homepage, and for the share image: python stills.py out.png WxH"""
import sys; sys.path.insert(0,'.')
from spreadCD import *
w,h=map(int,sys.argv[2].split('x')); sc,cam,li,gr=setup(w,h,14,catch=False); sc.render.threads_mode='FIXED'; sc.render.threads=1
E=Emblem(2.); E.place(Matrix.Rotation(math.radians(90),4,'X'),1.,.4)
look(cam,(0,0,1.0),14,7,8.4,120); sc.render.filepath=os.path.abspath(sys.argv[1]); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True)
