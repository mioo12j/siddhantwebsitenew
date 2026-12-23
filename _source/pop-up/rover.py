from lib import *
A_,B_=.80,.84      # upper and lower leg, in decimetres
BONE,COAL,ORNG='#ece6d8','#22262b','#f0501b'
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
    """Extrude a side-view shape across the dog's width."""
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
def build():
    bone,coal,org=pla(BONE),pla(COAL,.8,.5),pla(ORNG,.8,.52); blk=plain('#0b0c0e',.12,coat=1.); steel=plain('#b9bec5',.26,1.); dark=plain('#101215',.5); brass=plain('#c79a45',.3,1.)
    R=dict(); root=empty('rover'); body=empty('body',root); R['root'],R['body']=root,body
    def put(o,p):
        for q in (o if isinstance(o,(list,tuple)) else [o]): q.parent=p
        return o
    prof=Polygon([(-1.06,.0),(-.99,.21),(-.72,.30),(.52,.33),(.90,.27),(1.05,.06),(1.0,-.18),(.80,-.27),(-.80,-.27),(-1.01,-.19)]).buffer(-.10,24).buffer(.10,24)
    top=prof.intersection(box(-2,-.045,2,1)); bot=prof.buffer(-.022).intersection(box(-2,-1,2,-.066)); mid=prof.buffer(-.06).intersection(box(-2,-.12,2,.02))
    put(layers(plateXZ(top,bone,.80,bev=.055,name='shell')),body); put(layers(plateXZ(bot,coal,.76,bev=.05,name='tray')),body); put(plateXZ(mid,dark,.72,bev=.01,name='gap'),body)
    # deck on top: charcoal lid with vents, a handle, screws
    lid=layers(rbox(1.02,.52,.05,.02,coal,'lid',loc=(-.12,0,.325))); put(lid,body)
    for i in range(7): put(rbox(.030,.34,.012,.004,dark,'vent',loc=(-.42+i*.075,0,.352)),body)
    for x in (-.57,.33):
        for y in (-.21,.21): put(screw((x,y,.355),'Z',.026),body)
    put(cyl(.046,.024,org,'Z',(.17,.0,.356),32,.006,'power'),body); put(cyl(.018,.03,plain('#ff8a3a',.4,emit=3.),'Z',(.17,0,.358),20,.004,'led'),body)
    hd=LineString([(-.50,.33),(-.44,.50),(.20,.52),(.27,.34)]).buffer(.036,cap_style=2,join_style=1); put(layers(plateXZ(hd,org,.07,y=.0,bev=.018,name='handle')),body) if False else None
    for sd in (1,-1):
        t=text('ROVER',.205,.006,coal); t.matrix_world=Matrix.Translation((-.02,sd*.402,.115))@Matrix.Rotation(math.pi/2,4,'X')@(Matrix.Rotation(math.pi,4,'Y') if sd>0 else Matrix.Identity(4)); m=t.matrix_world.copy(); t.data.transform(m); t.matrix_world=Matrix.Identity(4); put(t,body)
        for x in (-.86,.80): put(screw((x,sd*.402,.12),'Y',.028),body)
        put(layers(rbox(.62,.02,.045,.008,org,'stripe',loc=(-.02,sd*.392,-.155))),body)
    # legs
    for i,(sx,sy) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
        hx=.70*sx; put(layers(rbox(.50,.17,.42,.045,coal,'hipbox',loc=(hx,sy*.462,-.04))),body); put(rbox(.41,.02,.24,.012,dark,'servo',loc=(hx,sy*.548,-.02)),body)
        for a in (-.20,.20):
            for b in (-.165,.115): put(screw((hx+a,sy*.548,b),'Y',.022),body)
        hip=empty('hip%d'%i,body,(hx,sy*.62,-.04)); R['hip%d'%i]=hip
        up=cap(0,0,.205,0,-A_,.150).difference(cap(0,-.32,.062,0,-.56,.052)).difference(Point(0,0).buffer(.09)); put(layers(plateXZ(up,bone,.13,y=0,bev=.022,name='femur')),hip)
        put(cyl(.150,.05,org,'Y',(0,sy*.075,0),44,.012,'horn'),hip); put(cyl(.052,.10,steel,'Y',(0,sy*.06,0),28,.01,'axle'),hip)
        for k in range(4): put(screw((.10*math.cos(k*math.pi/2+.78),sy*.104,.10*math.sin(k*math.pi/2+.78)),'Y',.018),hip)
        put(rbox(.030,.022,A_-.02,.010,steel,'rod',loc=(.118,-sy*.082,-A_/2)),hip)
        for z in (-.02,-A_+.01): put(ball(.036,brass,(.118,-sy*.082,z)),hip)
        knee=empty('knee%d'%i,hip,(0,0,-A_)); R['knee%d'%i]=knee
        c=[(0,0,.132),(-.035,-.20,.098),(-.045,-.42,.074),(-.028,-.64,.058),(0,-B_+.06,.050)]
        lo=unary_union([cap(*c[j],*c[j+1]) for j in range(4)]).buffer(.02).buffer(-.02).difference(cap(-.030,-.24,.036,-.040,-.46,.026)); put(layers(plateXZ(lo,coal,.105,y=0,bev=.020,name='tibia')),knee)
        put(cyl(.080,.150,org,'Y',(0,0,0),36,.012,'kneecap'),knee); put(screw((0,sy*.078,0),'Y',.030),knee)
        put(ball(.088,pla(ORNG,.4,.7),(0,0,-B_+.055),(1.05,.86,.92),'foot'),knee)
        for j,cw in enumerate(('#6b3a1e','#c22d1c','#e08a1f')): put(wire([(hx-.20*sx,sy*(.47+j*.018),.12),(hx-.34*sx,sy*(.505+j*.02),.02+.02*j),(hx-.42*sx,sy*(.44+j*.012),-.10),(hx-.52*sx,sy*.33,-.10)],.011,plain(cw,.45)),body)
    # neck and head
    neck=empty('neck',body,(.92,0,.18)); R['neck']=neck; put(layers(rbox(.24,.30,.40,.05,coal,'neckbox',loc=(.04,0,.14))),neck); put(cyl(.085,.36,org,'Y',(.06,0,.30),36,.012,'neckpin'),neck)
    head=empty('head',neck,(.06,0,.32)); R['head']=head
    hp=Polygon([(-.26,-.10),(-.28,.20),(-.20,.36),(.28,.38),(.40,.30),(.42,-.04),(.34,-.14),(-.16,-.17)]).buffer(-.07,20).buffer(.07,20); put(layers(plateXZ(hp,bone,.66,bev=.075,name='skull')),head)
    face=rbox(.06,.53,.36,.028,blk,'face',seg=4,loc=(.400,0,.140)); put(face,head)
    for sd,n in ((1,'eyeL'),(-1,'eyeR')):
        e=empty(n,head,(.4325,sd*.125,.150)); R[n]=e; put(rbox(.006,.105,.150,.0028,plain('#c9f4ff',.3,emit=5.),'eye',loc=(0,0,0)) if False else eye(plain('#d4f6ff',.3,emit=4.2)),e)
        ear=empty('ear'+n[-1],head,(.06,sd*.215,.355)); R['ear'+n[-1]]=ear; g=Polygon([(-.13,-.02),(.10,-.02),(.055,.20),(-.045,.33),(-.105,.22)]).buffer(-.035,16).buffer(.035,16); put(layers(plateXZ(g,org,.055,y=0,bev=.016,name='ear')),ear); g2=Polygon([(-.075,.02),(.055,.02),(.03,.15),(-.035,.245),(-.068,.16)]).buffer(-.02,12).buffer(.02,12); put(plateXZ(g2,plain('#b93410',.7),.058,y=0,bev=.004,name='earin'),ear)
        put(cyl(.066,.09,steel,'X',(.455,sd*.088,-.108),36,.010,'sonar'),head); put(cyl(.050,.012,dark,'X',(.500,sd*.088,-.108),30,.0,'mesh'),head)
    put(layers(rbox(.13,.40,.150,.035,coal,'muzzle',loc=(.390,0,-.108))),head); put(cyl(.030,.02,blk,'X',(.432,0,.275),28,.004,'cam'),head); put(cyl(.018,.024,plain('#28406b',.08,coat=1.),'X',(.434,0,.275),24,.003,'lens'),head)
    # tail: printed links on a cable
    p=body; loc=(-1.02,0,.17); R['tail']=[]
    for k in range(7):
        j=empty('tail%d'%k,p,loc); R['tail'].append(j); r=.068-.0055*k; put(ball(r*1.04,coal if k<6 else org,(0,0,0),name='link'),j); put(cyl(r*.72,.115,org if k==6 else coal,'X',(-.06,0,0),24,.012,'seg'),j); p=j; loc=(-.112,0,0)
    return R
def eye(m):
    g=box(-.036,-.058,.036,.058).buffer(.026,20); o=card(g,m,.006,'eye',.0016); o.data.transform(Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))); return o
def ik(x,z,a=A_,b=B_-.055,bend=-1):
    d=min(max(math.hypot(x,z),abs(a-b)+.02),a+b-.004); k=math.acos(clamp((d*d-a*a-b*b)/(2*a*b),-1,1)); th=math.atan2(x,-z); g=math.atan2(b*math.sin(k),a+b*math.cos(k)); h=th-bend*g*1.; return h,bend*k
def pose(R,h=1.24,feet=None,pitch=0.,roll=0.,yaw=0.,dx=0.,head=(0,0,0),tail=(0,.35),blink=1.,ears=(0,0),neck=0.):
    """h: hip height over the ground. feet: per leg (forward offset, lift). Angles in radians."""
    b=R['body']; b.location=(dx,0,h+.04+.06); b.rotation_euler=(roll,pitch,yaw)
    for i in range(4):
        fx,fz=(feet[i] if feet else (0,0)); sx=1 if i<2 else -1; hx=.70*sx; c,s=math.cos(-pitch),math.sin(-pitch)
        gx,gz=hx+fx-dx,.088-(h+.10); lx=gx*c+gz*s; lz=-gx*s+gz*c   # ground point in body space
        lz+=fz; a,k=ik(lx-hx,lz+.04); R['hip%d'%i].rotation_euler=(0,-a,0); R['knee%d'%i].rotation_euler=(0,-k,0)
    R['neck'].rotation_euler=(0,neck,0); R['head'].rotation_euler=(head[2],head[1],head[0])
    for n in ('eyeL','eyeR'): R[n].scale=(1,1,max(blink,.08))
    R['earL'].rotation_euler=(-.20+ears[0],-.10,1.12); R['earR'].rotation_euler=(.20-ears[1],-.10,-1.12)
    for k,j in enumerate(R['tail']): j.rotation_euler=(0,tail[1]*(.55 if k else 1.3),tail[0]*(.35+.12*k))
