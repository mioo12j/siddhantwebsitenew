"""The Ashoka pillar on its own, for the sentence on the homepage and the share cards."""
import sys
sys.argv = ['x', '--at', '7.4', '--res', '460x900', '--spp', '34', '--threads', '2', '--out', '../shots/r']
src = open('scene3.py').read()
i = src.index("os.makedirs(ar.out,exist_ok=True)")
exec(src[:i])
apply(7.4)
keep = [it for it in items if type(it).__name__ == 'Pillar'][0]
own = set(keep.o)
for o in bpy.data.objects:
    if o.type == 'MESH' and o not in own:
        o.hide_render = True
look(cam, (0, 1.60, 1.62), 4, 7, 7.0, 62)
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 1.98
sc.render.filepath = os.path.abspath('../shots/r/pillar.png')
bpy.ops.render.render(write_still=True)
print('done')
