"""RescueWeaver, from the project's own CAD (docs/portfolio/site/model.json, millimetres, x forward). Every leg is driven by its real joints."""
import base64
from lib import *
import parts
SRC=os.path.join(HERE,'../rw/RescueWeaver/docs/portfolio/site/model.json')
LEGS=('FL','ML','RL','FR','MR','RR'); JO=dict(FL=(38,30),ML=(0,42),RL=(-38,30),FR=(38,-30),MR=(0,-42),RR=(-38,-30)); YAW0=dict(FL=50,ML=90,RL=130,FR=-50,MR=-90,RR=-130)
COXA,HZ,FEM,TIB=40.,-15.25,42.,54.      # yaw axis to hip, hip height, thigh, shin to the tip of the foot
STAND=91.55
FLIGHT=('motor_','prop_','guard_','esc_4in1','fuse_40a','w_motor','w_esc')
COL={'#f26a1b':'#f0641a','#c3c9d2':'#e6e2d8','#d5dae1':'#efebe1','#b8bfc8':'#d3cfc5','#d35a14':'#d4550f','#3d4450':'#3a424d'}
def mt(a): return Matrix((a[0:4],a[4:8],a[8:12],(0,0,0,1)))
_D={}
def data():
    if not _D: _D.update(json.load(open(SRC)))
    return _D
def skip(n,flight,wires): return (not flight and n.startswith(FLIGHT)) or (not wires and n.startswith('w_')) or n=='w_six_volt_pca'
def mat(c,printed,n):
    if n.startswith('prop_') and not n.startswith('prop_g'): return glass()
    if printed: return parts.pla(COL.get(c,c),.55,.50)
    if n.startswith('w_') or n.startswith('splice'): return plain(c,.5)
    if n=='battery': return plain('#f0c22e',.45)
    if n.startswith('boot'): return plain('#191b1f',.72,spec=.3)
    if n.startswith('motor'): return plain('#8c949f',.28,1.)
    if n=='headlight': return plain('#fff6dd',.2,emit=2.2)
    if 'servo' in n: return plain('#1a1c20',.38,coat=.3)
    return plain(c,.42)
def glass():
    m,nt=nodes('prop'); out=N(nt,'ShaderNodeOutputMaterial'); mix=N(nt,'ShaderNodeMixShader'); mix.inputs[0].default_value=.30; t=N(nt,'ShaderNodeBsdfTransparent'); p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=.2); p.inputs['Base Color'].default_value=srgb('#9cc9ff'); nt.links.new(t.outputs[0],mix.inputs[1]); nt.links.new(p.outputs[0],mix.inputs[2]); nt.links.new(mix.outputs[0],out.inputs[0]); return m
def build(scale=1/110.,flight=False,wires=True,keep=None):
    import bmesh
    D=data(); me_={}; R=dict(o={},scale=scale,off={},ref={},flight=flight)
    S=[mt(a) for a in D['poses']['stand']]; X=[mt(a) for a in D['poses']['exploded']]; ix={x['name']:i for i,x in enumerate(D['instances'])}
    for i,x in enumerate(D['instances']):
        n=x['name']
        if skip(n,flight,wires) or (keep and not keep(n)): continue
        k=(x['mesh'],x['color'])
        if k not in me_:
            m=D['meshes'][x['mesh']]; v=np.frombuffer(base64.b64decode(m['v']),'<f4').reshape(-1,3); f=np.frombuffer(base64.b64decode(m['i']),'<u4').reshape(-1,3)
            me=bpy.data.meshes.new(x['mesh']); me.from_pydata(v.tolist(),[],f.tolist()); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.004); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=.001); bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(1.2),verts=bm.verts,edges=bm.edges,use_dissolve_boundaries=False);  bm.to_mesh(me); bm.free(); me.materials.append(mat(x['color'],m['printed'],n)); a=me.attributes.new('lay','FLOAT','POINT'); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); a.data.foreach_set('value',(co.reshape(-1,3)[:,2]*.021/1.5).astype('f')); me_[k]=me
        o=bpy.data.objects.new(n,me_[k]); link(o); smooth(o,28); R['o'][n]=o; R['off'][n]=X[i].translation-S[i].translation; L=n.split('_')[-1]
        # where each part hangs: on the body, or on one of the three moving links of its leg
        if L in LEGS and not n.startswith('w_') and not n.startswith('yaw_servo'):
            A=S[ix['arm_'+L]]; F=S[ix['femur_'+L]]; T=S[ix['tibia_'+L]]; link_='tib' if n.startswith(('tibia','boot')) else 'fem' if n.startswith(('femur','knee_servo')) else 'arm'
            h0=math.radians(34.815); k0=math.radians(70.74); a0=Matrix.Translation((*JO[L],0))@Matrix.Rotation(math.atan2(A[1][0],A[0][0]),4,'Z'); f0=a0@Matrix.Translation((COXA,0,HZ))@Matrix.Rotation(h0,4,'Y'); t0=f0@Matrix.Translation((FEM,0,0))@Matrix.Rotation(k0,4,'Y'); base=dict(arm=a0,fem=f0,tib=t0)[link_]; R['ref'][n]=(L,link_,base.inverted()@S[i])
        elif n in ('head','camera_xiao','vl53l5cx','headlight','ldr'): R['ref'][n]=('head',None,S[i])
        elif n=='door': R['ref'][n]=('door',None,S[i])
        else: R['ref'][n]=(None,None,S[i])
    R['door1']=mt(D['poses']['drop'][ix['door']]); R['head0']=S[ix['head']].translation.copy(); return R
def ik(L,p):
    """Joint angles that put the tip of leg L at p (body frame, mm)."""
    x,y=p[0]-JO[L][0],p[1]-JO[L][1]; yaw=math.atan2(y,x); r=math.hypot(x,y)-COXA; z=p[2]-HZ; d=min(max(math.hypot(r,z),16.),FEM+TIB-.05); k=math.acos(max(-1,min(1,(d*d-FEM*FEM-TIB*TIB)/(2*FEM*TIB)))); a=math.atan2(-z,r)-math.atan2(TIB*math.sin(k),FEM+TIB*math.cos(k)); return yaw,a,k
def rest(L,reach=None):
    """Foot position in the standing pose."""
    a=math.radians(YAW0[L]); r=reach or COXA+FEM*math.cos(math.radians(34.815))+TIB*math.cos(math.radians(105.555)); return V((JO[L][0]+r*math.cos(a),JO[L][1]+r*math.sin(a),-STAND))
def pose(R,root,h=STAND,pitch=0.,roll=0.,yaw=0.,shift=(0,0),feet=None,joints=None,head=0.,door=0.,explode=0.,part=None,spin=0.):
    """root: where the robot stands on the floor (scene units). feet: leg -> foot point on the floor (mm, floor frame). part(name)->extra (offset mm, scale) for one part."""
    k=R['scale']; B=Matrix.Translation((shift[0],shift[1],h))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(pitch,4,'Y')@Matrix.Rotation(roll,4,'X'); Bi=B.inverted(); G=root@Matrix.Scale(k,4)@B; J={}
    for L in LEGS:
        if joints and L in joints: J[L]=joints[L]
        else:
            f=(feet or {}).get(L); f=V(f) if f is not None else rest(L)+V((0,0,STAND)); J[L]=ik(L,Bi@f)
    fr={}
    for L,(y,a,kn) in J.items():
        A=Matrix.Translation((*JO[L],0))@Matrix.Rotation(y,4,'Z'); F=A@Matrix.Translation((COXA,0,HZ))@Matrix.Rotation(a,4,'Y'); T=F@Matrix.Translation((FEM,0,0))@Matrix.Rotation(kn,4,'Y'); fr[L]=dict(arm=A,fem=F,tib=T)
    H=Matrix.Translation(R['head0'])@Matrix.Rotation(head,4,'Z')@Matrix.Translation(-R['head0'])
    for n,o in R['o'].items():
        L,l,m=R['ref'][n]; w=fr[L][l]@m if l else H@m if L=='head' else (m.lerp(R['door1'],door) if L=='door' else m); off=R['off'][n]*explode
        if part:
            q=part(n)
            if q:
                off=off+V(q[0])
                if len(q)>2 and q[2]: c=q[2][2]; w=w@Matrix.Translation(c)@Matrix.Rotation(q[2][1],4,q[2][0])@Matrix.Scale(max(q[1],.001),4)@Matrix.Translation(-c)
                elif len(q)>1 and q[1]!=1: w=w@Matrix.Scale(max(q[1],.001),4)
                o.hide_render=q[1]<.01
            else: o.hide_render=False
        if spin and n.startswith('prop_'): w=w@Matrix.Rotation(spin,4,'Z')
        o.matrix_world=G@Matrix.Translation(off)@w
    return J
def gait(t,stride=34.,lift=17.,legs=('FL','MR','RL')):
    """Tripod gait: three feet down at all times. t in 0..1 is one full cycle; the body moves 2*stride per cycle."""
    f={}
    for L in LEGS:
        p=(t+(0 if L in legs else .5))%1.; q=rest(L); 
        if p<.5: x,z=lerp(stride/2,-stride/2,p/.5),0.
        else: u=(p-.5)/.5; x,z=lerp(-stride/2,stride/2,ss(0,1,u)),lift*math.sin(math.pi*u)
        f[L]=(q.x+x,q.y,z)
    return f
if __name__=='__main__':
    import time; from book import setup,look
    sc,cam,li,gr=setup(720,520,10,catch=False); sc.render.threads_mode='FIXED'; sc.render.threads=2
    R=build(flight='fly' in sys.argv); t=sys.argv[1]
    if t=='walk': pose(R,Matrix.Identity(4),feet=gait(.70))
    elif t=='exp': pose(R,Matrix.Identity(4),explode=1.0)
    elif t=='hand':
        f={}; f['FR']=(150,-62,96); pose(R,Matrix.Identity(4),feet=f,pitch=-.06,head=-.35)
    elif t=='crawl': pose(R,Matrix.Identity(4),h=62)
    else: pose(R,Matrix.Identity(4))
    look(cam,(0,0,.62),float(sys.argv[2]),float(sys.argv[3]),6.2,62); cam.data.clip_end=100; sc.render.filepath=os.path.abspath('../shots/rw-%s%s.png'%(t,'-fly' if 'fly' in sys.argv else '')); a=time.time(); bpy.ops.render.render(write_still=True); print(t,round(time.time()-a,1),'s')
