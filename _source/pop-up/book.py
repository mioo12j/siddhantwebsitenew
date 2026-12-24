from lib import *
from shapes import *
W,H=float(os.environ.get('PW',2.2)),2.9; BW,BH,BT=float(os.environ.get('BWX',2.30)),3.02,.052; G=V((0,1,0)); DZ=.052; NL=int(os.environ.get('NLV',5))   # NL = leaves that sit between the boards
class Ctx: pass
def edir(a): return V((math.cos(a),0,math.sin(a)))
LEFT=[None,0]   # [leaves turned so far, leaves on the left when this spread lies open]
def stackoff(aL,aR,sd):
    """Leaves sit at slightly different heights while one is turning; keep each piece on the face it is glued to."""
    if LEFT[0] is not None: k=(LEFT[1]-LEFT[0])*DZ; return edir(aR+math.pi/2)*(-k+.004) if sd>0 else edir(aL-math.pi/2)*(k+.004)
    return edir(aR+math.pi/2)*(aR/math.pi*DZ*1.05) if sd>0 else edir(aL-math.pi/2)*((1-aL/math.pi)*DZ*1.05)
class VFold:
    """A layer standing across the gutter: each half is glued to its own page, so page angle alone decides its pose."""
    def __init__(s,spread,g,mat,y0,alpha=80,sgn=1,th=.012,off=0.,uvbox=None,name='v',edge=None,lift=0.,shift=0.,lean=0.,sink=False,clear=0.):
        s.sp=spread; s.y0=y0; s.al=math.radians(alpha); s.sg=sgn; s.off=off; s.lift=lift; s.lean=lean; s.sink=sink; s.clear=clear
        L,R=split(g); b=uvbox or g.bounds; s.o=[]
        for h,side in ((L,-1),(R,1)):
            if h.is_empty or h.area<1e-5: continue
            s.o.append((card(h,mat,th,name,uvbox=b,edge=edge),side))
    def update(s,M,aL,aR):
        if aL-aR<.035: aL=aR+.035
        sa,ca=math.sin(s.al),math.cos(s.al); r=edir(aR)*sa+G*(ca*s.sg); l=edir(aL)*sa+G*(ca*s.sg); c=r.cross(l); c.normalize(); m=(aL+aR)/2; b=edir(m)
        if c.dot(b)<0: c=-c
        nr=r.cross(c); nl=(-l).cross(c); o=G*s.y0+b*s.lift
        for ob,sd in s.o:
            x,z=(r,nr) if sd>0 else (-l,nl)
            ob.matrix_world=M@frame(x,c*max(ss(.06,.55,(aL-aR)/math.pi),.01) if s.sink else c,z,o+z*s.off+stackoff(aL,aR,sd)+(edir(aR+math.pi/2) if sd>0 else edir(aL-math.pi/2))*(s.clear*(1-ss(.62,1.,(aL-aR)/math.pi))))
class Flap:
    """A piece hinged on one page, pulled upright by a tab as the page opens."""
    def __init__(s,spread,obs,side,x,y,fold=1,up=90,t0=.25,t1=.95,yaw=0.,z=.0,scale=1.):
        s.sp=spread; s.o=obs if isinstance(obs,list) else [obs]; s.off=[getattr(o,'_o',0) for o in []]; s.side=side; s.x=x; s.y=y; s.fold=fold; s.up=up; s.t0=t0; s.t1=t1; s.yaw=math.radians(yaw); s.z=z; s.dz=[o.get('dz',0.) for o in s.o]
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; psi=math.radians(s.up)*ss(s.t0,s.t1,ph); 
        if s.side>0: ex=edir(aR); n=edir(aR+math.pi/2); p=ex*s.x; u=ex
        else: el=edir(aL); n=edir(aL-math.pi/2); p=el*s.x; u=-el
        a=u*math.cos(s.yaw)+G*math.sin(s.yaw); bk=(G*math.cos(s.yaw)-u*math.sin(s.yaw))*s.fold; up=bk*math.cos(psi)+n*math.sin(psi); zz=a.cross(up); o=p+G*s.y+n*(.006+s.z*ss(.30,.92,ph)**1.3)+stackoff(aL,aR,s.side)+n*(max(0.,-min(s.dz))*math.cos(psi))
        for ob,dz in zip(s.o,s.dz): ob.matrix_world=M@frame(a,up,zz,o+zz*dz)
class Book:
    def __init__(s,cover='#b3240f',foilcol='#f0d9a8'):
        s.cl=cloth(cover,'cover.png',foilcol,'clothF'); s.cs=cloth(cover,'spine.png',foilcol,'clothS'); s.cp=cloth(cover,None,foilcol,'clothP')
        s.front=rbox(BW,BH,BT,.018,s.cp,'front'); s.backb=rbox(BW,BH,BT,.018,s.cp,'backb'); s._uv(s.front,s.cl,top=True)
        s.sp=rbox(.42,BH,BT,.018,s.cp,'spine'); s._uv(s.sp,s.cs,top=False)
        s.leaves=[]
        edge=paper('#efe6d2',.1)
        for i in range(NL+1):
            o=rbox(W,H,.03,.004,edge,'leaf%d'%i,seg=1); s.leaves.append(o)
        s.prints={}
    def _uv(s,o,m,top=True):
        me=o.data; me.materials.append(m); uv=me.uv_layers.new(name='uv') if not me.uv_layers else me.uv_layers[0]; co=me.vertices; b=o.dimensions if o.dimensions.x else None
        xs=[v.co.x for v in co]; ys=[v.co.y for v in co]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
        for p in me.polygons:
            if p.normal.z*(1 if top else -1)>.9:
                p.material_index=1
                for li in p.loop_indices:
                    c=co[me.loops[li].vertex_index].co; u=(c.x-x0)/(x1-x0); uv.data[li].uv=(u if top else 1-u,(c.y-y0)/(y1-y0))
    def print_page(s,leaf,face,img):
        """Paste a printed page on a leaf. face +1 = the side you see when the leaf lies on the right."""
        m=paper('#ffffff',.04,img=img,var=.03); v=[(-W/2,-H/2,0),(W/2,-H/2,0),(W/2,H/2,0),(-W/2,H/2,0)]; uv=[(0,0),(1,0),(1,1),(0,1)] if face>0 else [(1,0),(0,0),(0,1),(1,1)]
        o=mesh(v,[(0,1,2,3)] if face>0 else [(3,2,1,0)],m,'print',uv); s.prints[(leaf,face)]=o; return o
    def update(s,M,ang):
        """ang[i]: angle of leaf i from the right-hand page (0) to the left-hand page (pi). Leaf 0 is glued to the front board."""
        n=NL+1
        for i,a in enumerate(ang):
            t=a/math.pi; zR=-(i+.5)*DZ+0.0; k=i
            # height of the leaf inside its own stack: right stack hangs under the current right page, left stack under the current left page
            cur=sum(1-x/math.pi for x in ang); left=sum(x/math.pi for x in ang)
            dR=-(i-left+.5)*DZ if i>=left-1 else -.5*DZ; dL=-(left-i-.5)*DZ
            nrm=edir(a+math.pi/2); d=lerp(dR,-dL,t) if False else None
            depth=lerp((i-left+.5)*DZ,-(left-i-.5)*DZ,0)
            ie=i-(1-getattr(s,'grow',1.))*(i>=6); off=-((ie+.5)-left)*DZ   # signed along the leaf's own normal: negative on the right stack, positive once turned
            M2=M@frame(edir(a),G,edir(a).cross(G),edir(a)*(W/2+.004)+nrm*off+G*(H/2)); s.leaves[i].matrix_world=M2
            for f in (1,-1):
                if (i,f) in s.prints: s.prints[(i,f)].matrix_world=M@frame(edir(a),G,edir(a).cross(G),edir(a)*(W/2+.004)+nrm*(off+f*.0158)+G*(H/2))
        left=sum(x/math.pi for x in ang); a=ang[0]; nrm=edir(a+math.pi/2)
        of=((0)-left)*DZ; s.front.matrix_world=M@frame(edir(a),G,edir(a).cross(G),edir(a)*(BW/2+.02)+nrm*(-of+BT/2+.004)*(1)+G*(H/2)) if True else None
        zb=-(n-(1-getattr(s,'grow',1.))*(n>6)-left)*DZ-BT/2-.004; s.backb.matrix_world=M@frame(V((1,0,0)),G,V((0,0,1)).cross(V((0,0,0))) if False else V((0,0,1)),V((BW/2+.02,H/2,zb)))
        # spine board runs from the back board's hinge to the front board's hinge
        p0=V((-.01,0,zb)); p1=edir(a)*.0+nrm*(-of+BT/2+.004)+edir(a)*(-.01 if t<1 else 0); d=p1-p0; L=max(d.length,.05); x=d.normalized(); y=G; z=x.cross(y); mid=(p0+p1)/2
        bow=-z if z.dot(edir(a/2+0))>0 else z
        s.sp.matrix_world=M@frame(x*(L+.05)/.42,y,z,mid+(-edir(a/2) if a<2.6 else V((0,0,-1)))*(.036)+G*(H/2))
EXPO=0.
def setup(w=1600,h=1000,spp=32,key=1.,catch=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.035; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces=1; c.ao_bounces_render=1; c.transmission_bounces=2; c.transparent_max_bounces=4; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3.
    sc.render.film_transparent=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=100; sc.render.use_persistent_data=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.compression=30
    sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.exposure=EXPO
    wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; nt.nodes.clear(); L=nt.links.new
    out=N(nt,'ShaderNodeOutputWorld'); bg=N(nt,'ShaderNodeBackground'); L(bg.outputs[0],out.inputs[0]); tc=N(nt,'ShaderNodeTexCoord'); sx=N(nt,'ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'],sx.inputs[0])
    cr=N(nt,'ShaderNodeValToRGB'); L(sx.outputs[2],cr.inputs[0]) if False else None
    mr=N(nt,'ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-1; mr.inputs['From Max'].default_value=1; L(sx.outputs[2],mr.inputs[0]); L(mr.outputs[0],cr.inputs[0]); L(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.62
    e=cr.color_ramp; e.elements[0].position=.30; e.elements[0].color=srgb('#5a6675'); e.elements[1].position=.85; e.elements[1].color=srgb('#f4efe6'); sc['ramp']=1
    def area(n,loc,tgt,size,en,col,shape='RECTANGLE',sy=None):
        l=bpy.data.lights.new(n,'AREA'); l.energy=en; l.color=srgb(col)[:3]; l.shape=shape; l.size=size; l.size_y=sy or size; o=bpy.data.objects.new(n,l); link(o); d=V(tgt)-V(loc); o.location=loc; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); return o
    lights=dict(key=area('key',(-4.6,-1.2,6.6),(0,1.3,.4),2.2,620*key,'#fff1dc'),fill=area('fill',(5.5,-3.5,3.2),(0,1.2,.6),4.5,120,'#cfe0ff'),rim=area('rim',(3.6,6.4,4.2),(0,1.6,.8),2.4,330,'#ffe3c4'),top=area('top',(0,1.5,7.5),(0,1.5,0),4.,120,'#ffffff'))
    cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); link(co); sc.camera=co; cam.sensor_fit='AUTO'; cam.lens=60
    # shadow under the floating book
    g=mesh([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],plain('#ffffff',1.),'ground'); g.is_shadow_catcher=True; g.location=(0,0,-1.25); g.hide_render=not catch
    return sc,co,lights,g
def look(co,tgt,az,el,dist,lens=60,roll=0.):
    a,e=math.radians(az),math.radians(el); d=V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); p=V(tgt)+d*dist; q=(-d).to_track_quat('-Z','Y'); m=q.to_matrix().to_4x4(); 
    if roll: m=m@Matrix.Rotation(math.radians(roll),4,'Z')
    m.translation=p; co.matrix_world=m; co.data.lens=lens
