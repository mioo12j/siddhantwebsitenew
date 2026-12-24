"""Small parts the models share: printed plastic with its layer lines, round bars, balls, screws, wires and raised lettering."""
from lib import *
def pla(col,lines=1.,rough=.46):
    """Printed plastic: fine layer lines stacked along the part's own Z, a little sheen on each ridge."""
    key=('pla',col,lines,rough)
    if key in _M_: return _M_[key]
    m,nt=nodes('pla_'+col[1:]); L=nt.links.new; out=N(nt,'ShaderNodeOutputMaterial'); p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=rough); p.inputs['Base Color'].default_value=srgb(col); p.inputs['Specular IOR Level'].default_value=.45
    g=N(nt,'ShaderNodeNewGeometry'); at=N(nt,'ShaderNodeAttribute'); at.attribute_name='lay'; w=N(nt,'ShaderNodeMath',operation='SINE'); mu=N(nt,'ShaderNodeMath',operation='MULTIPLY'); mu.inputs[1].default_value=2*math.pi/.021
    L(at.outputs['Fac'],mu.inputs[0]); L(mu.outputs[0],w.inputs[0]); bp=N(nt,'ShaderNodeBump',_Strength=.32*lines,_Distance=.0035); L(w.outputs[0],bp.inputs['Height']); L(bp.outputs[0],p.inputs['Normal']); L(p.outputs[0],out.inputs[0]); _M_[key]=m; return m
_M_={}
def layers(o,axis=2):
    """Store height along the print direction so the layer lines follow each part."""
    me=o.data; a=me.attributes.new('lay','FLOAT','POINT'); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); a.data.foreach_set('value',co.reshape(-1,3)[:,axis].astype('f')); return o
def cyl(r,h,mat,axis='Y',loc=(0,0,0),seg=40,bev=.012,name='cyl'):
    import bmesh
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h)
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.calc_face_angle(0))>1.],offset=bev,segments=2,affect='EDGES')
    if axis=='Y': bmesh.ops.rotate(bm,matrix=Matrix.Rotation(math.pi/2,3,'X'),verts=bm.verts)
    if axis=='X': bmesh.ops.rotate(bm,matrix=Matrix.Rotation(math.pi/2,3,'Y'),verts=bm.verts)
    bmesh.ops.translate(bm,vec=loc,verts=bm.verts); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); link(o); me.materials.append(mat); smooth(o); return o
def ball(r,mat,loc=(0,0,0),sc=(1,1,1),name='ball'):
    import bmesh
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=22,radius=r); bmesh.ops.scale(bm,vec=sc,verts=bm.verts); bmesh.ops.translate(bm,vec=loc,verts=bm.verts); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); link(o); me.materials.append(mat); smooth(o,60); return o
def plateXZ(g,mat,th,y=0.,bev=.018,name='plate'):
    """Extrude a side-view shape across its width."""
    o=card(g.buffer(-bev,16),mat,th,name,bev); me=o.data; me.transform(Matrix(((1,0,0,0),(0,0,-1,y),(0,1,0,0),(0,0,0,1)))); me.update(); smooth(o,40); return o
def screw(loc,axis,r=.030):
    s=plain('#8d9299',.32,1.); d=plain('#15171a',.6); a=cyl(r,.026,s,axis,loc,20,.006,'screw'); k={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[axis]; sg=1 if (loc[1] if axis=='Y' else loc[0] if axis=='X' else loc[2])>=0 else -1; b=cyl(r*.5,.004,d,axis,tuple(l+q*sg*.0125 for l,q in zip(loc,k)),6,0,'hex'); return [a,b]
def wire(pts,r,mat):
    cu=bpy.data.curves.new('wire','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=2; cu.resolution_u=10; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    t=bpy.data.objects.new('wire',cu); link(t); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); o=bpy.data.objects.new('wire',me); link(o); me.materials.clear(); me.materials.append(mat); smooth(o,60); return o
def text(t,size,depth,mat,font='anek.ttf'):
    cu=bpy.data.curves.new('txt','FONT'); cu.body=t; cu.font=bpy.data.fonts.load(os.path.join(HERE,font),check_existing=True); cu.size=size; cu.extrude=depth; cu.align_x='CENTER'; cu.align_y='CENTER'; o=bpy.data.objects.new('txt',cu); link(o); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); q=bpy.data.objects.new('txt',me); link(q); me.materials.clear(); me.materials.append(mat); return q
def empty(n,p=None,loc=(0,0,0)):
    o=bpy.data.objects.new(n,None); link(o); o.location=loc; o.rotation_mode='XYZ'
    if p: o.parent=p
    return o
def cap(x0,z0,r0,x1,z1,r1): return unary_union([Point(x0,z0).buffer(r0,28),Point(x1,z1).buffer(r1,28)]).convex_hull
