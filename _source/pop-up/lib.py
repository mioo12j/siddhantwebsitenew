import bpy, math, json, os, sys
import numpy as np
from mathutils import Matrix, Vector
from shapely.geometry import Polygon, MultiPolygon, box, LineString, Point
from shapely.ops import unary_union
from shapely import affinity as aff
HERE=os.path.dirname(os.path.abspath(__file__)); TEX=os.path.join(HERE,'tex')
V=Vector
def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1.,)
def lerp(a,b,t): return a+(b-a)*t
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def ss(a,b,x):
    t=clamp((x-a)/(b-a)) if b!=a else float(x>=a); return t*t*(3-2*t)
def eio(t,p=3.):
    t=clamp(t); return .5*(2*t)**p if t<.5 else 1-.5*(2-2*t)**p
def eo(t,p=3.): return 1-(1-clamp(t))**p
def back(t,s=1.4):
    t=clamp(t)-1; return 1+t*t*((s+1)*t+s)

# ---------- materials ----------
_M={}
def nodes(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); return m,nt
def N(nt,t,**k):
    n=nt.nodes.new(t)
    for a,b in k.items():
        if a[0]=='_': n.inputs[a[1:].replace('_',' ')].default_value=b
        else: setattr(n,a,b)
    return n
def paper(col,trans=.18,rough=.92,fibre=1.,img=None,name=None,edge=None,var=.05):
    """Heavy cotton paper: diffuse + a little light coming through, faint fibre relief."""
    key=('paper',col,trans,img,edge,var)
    if key in _M: return _M[key]
    m,nt=nodes(name or 'paper'+str(len(_M))); L=nt.links.new
    out=N(nt,'ShaderNodeOutputMaterial'); mix=N(nt,'ShaderNodeMixShader'); mix.inputs[0].default_value=trans
    p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=rough); p.inputs['Specular IOR Level'].default_value=.22
    tr=N(nt,'ShaderNodeBsdfTranslucent')
    tc=N(nt,'ShaderNodeTexCoord')
    if img:
        im=N(nt,'ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.join(TEX,img) if not os.path.isabs(img) else img,check_existing=True); im.interpolation='Cubic'; im.extension='EXTEND'
        L(tc.outputs['UV'],im.inputs['Vector']); csock=im.outputs['Color']
    else:
        rgb=N(nt,'ShaderNodeRGB'); rgb.outputs[0].default_value=srgb(col); csock=rgb.outputs[0]
    def grain(k):
        g=N(nt,'ShaderNodeTexImage'); g.image=bpy.data.images.load(os.path.join(TEX,'grain.png'),check_existing=True); g.image.colorspace_settings.name='Non-Color'; g.extension='REPEAT'; mp=N(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(k,k,k); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],g.inputs['Vector']); sp=N(nt,'ShaderNodeSeparateColor'); L(g.outputs['Color'],sp.inputs[0]); return sp
    g1=grain(.55)
    mr=N(nt,'ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=1-var; mr.inputs['To Max'].default_value=1+var*.6
    L(g1.outputs[1],mr.inputs[0]); hs=N(nt,'ShaderNodeHueSaturation'); L(csock,hs.inputs['Color']); L(mr.outputs[0],hs.inputs['Value'])
    L(hs.outputs[0],p.inputs['Base Color']); L(hs.outputs[0],tr.inputs['Color'])
    g2=grain(1.15)
    bp=N(nt,'ShaderNodeBump',_Strength=.20*fibre,_Distance=.010); L(g2.outputs[0],bp.inputs['Height']); L(bp.outputs[0],p.inputs['Normal'])
    L(p.outputs[0],mix.inputs[1]); L(tr.outputs[0],mix.inputs[2]); L(mix.outputs[0],out.inputs[0])
    _M[key]=m; return m
def foil(col='#d9a441',rough=.3,name=None):
    key=('foil',col,rough)
    if key in _M: return _M[key]
    m,nt=nodes(name or 'foil'); L=nt.links.new; out=N(nt,'ShaderNodeOutputMaterial')
    p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=rough,_Metallic=.55); c_=srgb(col); c_=tuple(min(1,x*1.32) for x in c_[:3])+(1.,); p.inputs['Base Color'].default_value=c_; p.inputs['Emission Color'].default_value=c_; p.inputs['Emission Strength'].default_value=.10
    tc=N(nt,'ShaderNodeTexCoord'); nf=N(nt,'ShaderNodeTexNoise',_Scale=9.,_Detail=4.); L(tc.outputs['Object'],nf.inputs['Vector'])
    bp=N(nt,'ShaderNodeBump',_Strength=.12,_Distance=.02); L(nf.outputs[0],bp.inputs['Height']); L(bp.outputs[0],p.inputs['Normal']); L(p.outputs[0],out.inputs[0]); _M[key]=m; return m
def plain(col,rough=.5,metal=0.,emit=0.,coat=0.,name=None,spec=.5):
    key=('plain',col,rough,metal,emit,coat,spec)
    if key in _M: return _M[key]
    m,nt=nodes(name or 'plain'); out=N(nt,'ShaderNodeOutputMaterial'); p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=rough,_Metallic=metal)
    p.inputs['Base Color'].default_value=srgb(col); p.inputs['Coat Weight'].default_value=coat; p.inputs['Specular IOR Level'].default_value=spec
    if emit: p.inputs['Emission Color'].default_value=srgb(col); p.inputs['Emission Strength'].default_value=emit
    nt.links.new(p.outputs[0],out.inputs[0]); _M[key]=m; return m
def cloth(col,mask=None,foilcol='#e8c98a',name='cloth',frough=.28):
    m,nt=nodes(name); L=nt.links.new; out=N(nt,'ShaderNodeOutputMaterial')
    p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=.86); p.inputs['Sheen Weight'].default_value=.35; p.inputs['Sheen Roughness'].default_value=.4; p.inputs['Specular IOR Level'].default_value=.25
    tc=N(nt,'ShaderNodeTexCoord'); hs=[]
    for d in ('X','Y'):
        w=N(nt,'ShaderNodeTexWave',_Scale=34.,_Distortion=1.1,_Detail=2.); w.wave_type='BANDS'; w.bands_direction=d; w.inputs['Detail Scale'].default_value=3.; L(tc.outputs['Object'],w.inputs['Vector']); hs.append(w)
    mx=N(nt,'ShaderNodeMath',operation='MAXIMUM'); L(hs[0].outputs['Fac'] if 'Fac' in hs[0].outputs else hs[0].outputs[1],mx.inputs[0]); L(hs[1].outputs['Fac'] if 'Fac' in hs[1].outputs else hs[1].outputs[1],mx.inputs[1])
    cr=N(nt,'ShaderNodeMapRange'); cr.inputs['To Min'].default_value=.80; cr.inputs['To Max'].default_value=1.06; L(mx.outputs[0],cr.inputs[0])
    rgb=N(nt,'ShaderNodeRGB'); rgb.outputs[0].default_value=srgb(col); hsv=N(nt,'ShaderNodeHueSaturation'); L(rgb.outputs[0],hsv.inputs['Color']); L(cr.outputs[0],hsv.inputs['Value']); L(hsv.outputs[0],p.inputs['Base Color'])
    bp=N(nt,'ShaderNodeBump',_Strength=.42,_Distance=.008); L(mx.outputs[0],bp.inputs['Height']); L(bp.outputs[0],p.inputs['Normal'])
    if mask:
        im=N(nt,'ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.join(TEX,mask),check_existing=True); im.image.colorspace_settings.name='Non-Color'; im.interpolation='Cubic'; im.extension='CLIP'; L(tc.outputs['UV'],im.inputs['Vector'])
        f=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=frough,_Metallic=1.); f.inputs['Base Color'].default_value=srgb(foilcol)
        inv=N(nt,'ShaderNodeMath',operation='SUBTRACT'); inv.inputs[0].default_value=1.; L(im.outputs[0],inv.inputs[1])
        b2=N(nt,'ShaderNodeBump',_Strength=.7,_Distance=.02); L(inv.outputs[0],b2.inputs['Height']); L(b2.outputs[0],f.inputs['Normal'])
        ms=N(nt,'ShaderNodeMixShader'); L(im.outputs[0],ms.inputs[0]); L(p.outputs[0],ms.inputs[1]); L(f.outputs[0],ms.inputs[2]); L(ms.outputs[0],out.inputs[0])
    else: L(p.outputs[0],out.inputs[0])
    return m

# ---------- geometry ----------
def link(o):
    bpy.context.scene.collection.objects.link(o); return o
def polys(g):
    if g.is_empty: return []
    return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if isinstance(p,Polygon) and p.area>1e-6]
def card(g,mat,th=.012,name='card',bev=.0022,uvbox=None,edge=None):
    """Cut a 2D shape out of card: extruded with a hair of a bevel so edges catch light. Shape lives in local XY, thickness in Z."""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(th/2-bev,1e-4); cu.bevel_depth=bev; cu.bevel_resolution=0
    for p in polys(g):
        for r in [p.exterior]+list(p.interiors):
            c=list(r.coords)[:-1]
            if len(c)<3: continue
            s=cu.splines.new('POLY'); s.points.add(len(c)-1); s.points.foreach_set('co',[x for q in c for x in (q[0],q[1],0,1)]); s.use_cyclic_u=True
    tmp=bpy.data.objects.new(name,cu); link(tmp); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(tmp.evaluated_get(dg)); bpy.data.objects.remove(tmp); bpy.data.curves.remove(cu)
    if uvbox is None: b=g.bounds; uvbox=(b[0],b[1],b[2],b[3])
    co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    uv=me.uv_layers.new(name='uv') if not me.uv_layers else me.uv_layers[0]; li=np.empty(len(me.loops),dtype=int); me.loops.foreach_get('vertex_index',li)
    U=(co[li,0]-uvbox[0])/(uvbox[2]-uvbox[0]); W=(co[li,1]-uvbox[1])/(uvbox[3]-uvbox[1]); uv.data.foreach_set('uv',np.stack([U,W],1).ravel())
    o=bpy.data.objects.new(name,me); link(o); me.materials.clear(); me.materials.append(mat)
    if edge:
        me.materials.append(edge); nz=np.empty(len(me.polygons)*3); me.polygons.foreach_get('normal',nz); nz=nz.reshape(-1,3); me.polygons.foreach_set('material_index',(np.abs(nz[:,2])<.5).astype(int))
    return o
def rbox(sx,sy,sz,r,mat,name='box',seg=3,loc=(0,0,0)):
    import bmesh
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1.); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    if r>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,min(sx,sy,sz)*.49),segments=seg,profile=.5,affect='EDGES')
    bmesh.ops.translate(bm,vec=loc,verts=bm.verts); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new(name,me); link(o); me.materials.append(mat); smooth(o); return o
def smooth(o,ang=35):
    me=o.data
    for p in me.polygons: p.use_smooth=True
    try: me.set_sharp_from_angle(angle=math.radians(ang))
    except Exception: pass
    return o
def mesh(verts,faces,mat,name='mesh',uvs=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); me.update()
    if uvs is not None:
        uv=me.uv_layers.new(name='uv'); 
        for l in me.loops: uv.data[l.index].uv=uvs[l.vertex_index]
    o=bpy.data.objects.new(name,me); link(o); me.materials.append(mat); return o
def frame(x,y,z,o): 
    return Matrix(((x[0],y[0],z[0],o[0]),(x[1],y[1],z[1],o[1]),(x[2],y[2],z[2],o[2]),(0,0,0,1)))
def split(g,u=0.):
    b=g.bounds; R=g.intersection(box(u,b[1]-1,b[2]+1,b[3]+1)); Lh=g.intersection(box(b[0]-1,b[1]-1,u,b[3]+1)); return Lh,R
