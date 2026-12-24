"""Contact sheet of each printed part from six sides, to read whatever is embossed on it."""
import sys; sys.path.insert(0,'.')
from rw import *
from book import setup
sc,cam,li,gr=setup(640,420,1,catch=False); sc.render.threads_mode='FIXED'; sc.render.threads=2; c=sc.cycles; c.use_denoising=False; c.use_adaptive_sampling=False; c.samples=1; c.max_bounces=0; sc.view_settings.view_transform='Raw'
D=data(); m,nt=nodes('nrm'); o=N(nt,'ShaderNodeOutputMaterial'); e=N(nt,'ShaderNodeEmission'); g=N(nt,'ShaderNodeNewGeometry'); a=N(nt,'ShaderNodeVectorMath',operation='MULTIPLY_ADD'); a.inputs[1].default_value=(.5,)*3; a.inputs[2].default_value=(.5,)*3; nt.links.new(g.outputs['Normal'],a.inputs[0]); nt.links.new(a.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0]); sc.view_layers[0].material_override=m; cam.data.type='ORTHO'; cam.data.clip_end=2000
k,n=map(int,sys.argv[1].split('/'))
for j,(nm,q) in enumerate(sorted((a,b) for a,b in D['meshes'].items() if b['printed'])):
    if j%n!=k: continue
    v=np.frombuffer(base64.b64decode(q['v']),'<f4').reshape(-1,3); f=np.frombuffer(base64.b64decode(q['i']),'<u4').reshape(-1,3); me=bpy.data.meshes.new(nm); me.from_pydata(v.tolist(),[],f.tolist()); ob=bpy.data.objects.new(nm,me); link(ob); lo,hi=v.min(0),v.max(0); ct=V((lo+hi)/2); s=hi-lo
    for i,d in enumerate(((0,-1,0),(0,1,0),(0,0,1),(0,0,-1),(1,0,0),(-1,0,0))):
        d=V(d); mm=((-d).to_track_quat('-Z','Y')).to_matrix().to_4x4() if abs(d.z)<.5 else (Matrix.Identity(4) if d.z>0 else Matrix.Rotation(math.pi,4,'X')); mm.translation=ct+d*400; cam.matrix_world=mm; w=(s[0] if abs(d.x)<.5 else s[1]); h=(s[2] if abs(d.z)<.5 else s[1]); cam.data.ortho_scale=max(w,h*640/420)*1.06; sc.render.filepath=os.path.abspath('../rwm/p6/%s-%d.png'%(nm,i)); bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(ob)
