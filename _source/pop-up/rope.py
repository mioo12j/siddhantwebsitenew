"""Three-strand rope: one loopable length and two knots.  ../bl/bin/python rope.py"""
import bpy,json,math,numpy as np,sys,os
from mathutils import Vector as V
OUT=os.path.abspath('../frames/rope/'); os.makedirs(OUT,exist_ok=True); PX=52   # pixels for one rope radius
K=json.load(open('knots.json')); PITCH=6.0
def strands(P,phase0=0.):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=int(d[-1]/.09); s=np.linspace(0,d[-1],n); P=np.stack([np.interp(s,d,P[:,i]) for i in range(3)],1)
    for _ in range(14): P[1:-1]=(P[:-2]+P[2:]+2*P[1:-1])/4
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.zeros_like(P); N[0]=[1,0,0]
    for i in range(1,n): v=N[i-1]-T[i]*np.dot(N[i-1],T[i]); N[i]=v/np.linalg.norm(v)
    B=np.cross(T,N); return [P+N*(np.cos(s/PITCH*2*np.pi+phase0+k*2*np.pi/3)[:,None]*.5)+B*(np.sin(s/PITCH*2*np.pi+phase0+k*2*np.pi/3)[:,None]*.5) for k in range(3)]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=72; sc.cycles.adaptive_threshold=.02; sc.cycles.use_denoising=False; sc.render.threads_mode='FIXED'; sc.render.threads=2
    sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.50,.62,.70,1); w.node_tree.nodes['Background'].inputs[1].default_value=.42
    for r,e,c in (((.62,.62,-.72),4.4,(1,.94,.84)),((-.9,.42,.02),1.1,(.55,.82,1.))):
        l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=.12; l.color=c; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=V(r).to_track_quat('-Z','Y').to_euler()
    return sc
def mat():
    m=bpy.data.materials.new('rope'); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.92
    try: b.inputs['Specular IOR Level'].default_value=.12
    except KeyError: pass
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3.2,150,1); L.new(tc.outputs['UV'],mp.inputs[0])
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.; n1.inputs['Detail'].default_value=3; mp.inputs['Scale'].default_value=(90,9,1); L.new(mp.outputs[0],n1.inputs['Vector'])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.1; L.new(tc.outputs['Object'],n2.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[0].color=(.36,.215,.095,1); r.color_ramp.elements[1].position=.70; r.color_ramp.elements[1].color=(.78,.57,.31,1); L.new(n1.outputs[0],r.inputs[0])
    mx=N.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.35; L.new(r.outputs[0],mx.inputs[1]); L.new(n2.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.05; L.new(n1.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def lay(sc,P,m,ph=0.):
    for S in strands(P,ph):
        c=bpy.data.curves.new('r','CURVE'); c.dimensions='3D'; c.bevel_depth=.515; c.bevel_resolution=6; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(S)-1); s.points.foreach_set('co',np.c_[S,np.ones(len(S))].ravel()); s.use_smooth=True; o=bpy.data.objects.new('r',c); sc.collection.objects.link(o); c.materials.append(m)
def shoot(sc,name,w,h,cz=0.,yaw=0.):
    cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; cd.ortho_scale=max(w,h); o=bpy.data.objects.new('c',cd); sc.collection.objects.link(o); a=math.radians(yaw); o.location=(math.sin(a)*40,-math.cos(a)*40,cz); o.rotation_euler=(math.radians(90),0,a); sc.camera=o; sc.render.resolution_x=int(w*PX); sc.render.resolution_y=int(h*PX); sc.render.filepath=OUT+'/'+name+'.png'; bpy.ops.render.render(write_still=True); print(name,sc.render.resolution_x,sc.render.resolution_y,flush=True)
W=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 0
if W==0:
    sc=reset(); m=mat(); lay(sc,np.stack([np.zeros(500),np.zeros(500),np.linspace(30,-30,500)],1),m); shoot(sc,'length',2.4,PITCH*3)
J=[('overhand',0),('overhand',95),('overhand',205),('overhand',300),('eight',20),('eight',90),('eight',200)]
for i,(nm,y) in enumerate(J):
    if i%2!=W: continue
    sc=reset(); m=mat(); P=np.array(K[nm]); a=math.radians(y); P=np.stack([P[:,0]*math.cos(a)-P[:,1]*math.sin(a),P[:,0]*math.sin(a)+P[:,1]*math.cos(a),P[:,2]],1); P=np.vstack([[[0,0,30]],P,[[0,0,-30]]]); lay(sc,P,m); shoot(sc,'k%d'%i,10.0,14.0)
