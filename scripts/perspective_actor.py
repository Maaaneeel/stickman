"""V11 view-dependent drawing. Caller supplies world rig pose and camera; no automatic scene or animation."""
import bpy,math,importlib.util
from pathlib import Path
from mathutils import Vector as V,Euler
spec=importlib.util.spec_from_file_location('drawn', str(Path(__file__).with_name('drawn_primitives.py')));d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
def ease(a,b,t):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*u*(10+u*(-15+6*u))
def key(o,f,*props):
 for p in props:o.keyframe_insert(p,frame=f)
def curve(name,n,mat,r=.007,loop=False):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;sp=c.splines.new('POLY');sp.points.add(n-1);sp.use_cyclic_u=loop
 o=bpy.data.objects.new(name,c);d.col.objects.link(o);c.materials.append(mat);return o
def line_frame(o,points,f):
 for q,p in zip(o.data.splines[0].points,points):q.co=(*p,1);q.keyframe_insert('co',frame=f)
def patch(name,n,mat,r=.008):
 o=d.polygon(name,[(0,0)]*n,mat,None,stroke=0);o.shape_key_add(name='Basis');o.data.shape_keys.use_relative=False
 return o,curve(name+' · tinta',n,d.ink,r,True) if r else None
def bake(pair,points,f):
 o,stroke=pair;k=o.shape_key_add(name=f'F{f:04}');k.interpolation='KEY_LINEAR'
 for q,p in zip(k.data,points):q.co=p
 o.data.shape_keys.eval_time=k.frame;o.data.shape_keys.keyframe_insert('eval_time',frame=f)
 if stroke:line_frame(stroke,points,f)
def ik(a,b,l1,l2,pole):
 delta=b-a;dist=delta.length;assert .001<dist<l1+l2-.00001,('IK reach',dist,l1+l2)
 axis=delta/dist;along=(l1*l1-l2*l2+dist*dist)/(2*dist);h=math.sqrt(max(0,l1*l1-along*along));side=(pole-axis*pole.dot(axis)).normalized();return a+axis*along+side*h
def rounded(a,b,c):
 points=[]
 for j in range(19):
  t=j/18
  if t<.42:p=a.lerp(b,t/.5)
  elif t>.58:p=b.lerp(c,(t-.5)/.5)
  else:
   u=(t-.42)/.16;p=a.lerp(b,.84)*(1-u)**2+b*(2*u*(1-u))+b.lerp(c,.16)*u*u
  points.append(p)
 return points
class PerspectiveActor:
 def __init__(self,name='Humano'):
  if not hasattr(d,'col'):d.initialize('Personagens · desenho espacial V11')
  self.grey=d.mat(name+' · cabelo cinza',(.46,.49,.52),.20);self.beardmat=d.mat(name+' · barba cinza clara',(.60,.63,.65),.20)
  self.torso=patch(name+' · silhueta espacial da túnica',18,d.robe,.009);self.band=patch(name+' · barra',4,d.gold,.004);self.fold=patch(name+' · dobra',4,d.fold,0)
  self.head=patch(name+' · oval branco V11',64,d.white,.010);self.cel=patch(name+' · sombra cel',10,d.shade,0)
  self.hair=patch(name+' · cabelo integrado',64,self.grey,.008);self.glint=curve(name+' · fio de luz',16,d.shade,.004)
  self.beard=patch(name+' · barba integrada',56,self.beardmat,.006)
  self.eyes=[patch(name+' · olho desenhado '+str(i),24,d.ink,0) for i in range(2)];self.brows=[curve(name+' · sobrancelha '+str(i),16,d.ink,.006) for i in range(2)]
  self.mouth=curve(name+' · boca',24,d.ink,.005,True)
  self.arms=[curve(name+' · braço '+str(i),19,d.ink,.014) for i in range(2)];self.legs=[curve(name+' · perna '+str(i),19,d.ink,.015) for i in range(2)]
  self.hands=[patch(name+' · palma '+str(i),32,d.white,.0055) for i in range(2)];self.shoes=[curve(name+' · sandália '+str(i),3,d.ink,.016) for i in range(2)]
  self.audit=[]
 def update(self,p,f,cam):
  hip,r,fw,up=[p[k] for k in ['hip','r','fw','up']];hc=p['head'];q=cam.matrix_world.to_quaternion();U=q@V((1,0,0));W=q@V((0,1,0));normal=(hc-cam.location).normalized()
  def project(point,center,offset=0):
   n=(center-cam.location).normalized();ray=point-cam.location;return cam.location+ray*((center-cam.location).dot(n)/ray.dot(n))-n*offset
  def circle(c,rx,rz,n):return [c+U*(rx*math.cos(j*math.tau/n))+W*(rz*math.sin(j*math.tau/n)) for j in range(n)]
  def be(z,rx,ry,side):
   ur,uf=r.dot(U),fw.dot(U);L=math.hypot(rx*ur,ry*uf);return hip+up*z+side*(r*(rx*rx*ur/L)+fw*(ry*ry*uf/L))
  levels=[(0,.143,.072),(.035,.164,.080),(.10,.153,.076),(.17,.142,.074),(.24,.148,.078),(.30,.159,.080),(.34,.140,.074),(.365,.110,.063),(.375,.075,.050)]
  center=hip+up*.18
  def body(pair,points,depth=0):bake(pair,[project(x,center,depth) for x in points],f)
  body(self.torso,[be(z,rx,ry,-1) for z,rx,ry in levels]+[be(z,rx,ry,1) for z,rx,ry in reversed(levels)])
  body(self.band,[be(.037,.162,.080,-1),be(.037,.162,.080,1),be(.062,.160,.080,1),be(.062,.160,.080,-1)],.003)
  a,b=be(.075,.155,.077,-1),be(.075,.155,.077,1);c,e=be(.32,.15,.078,-1),be(.32,.15,.078,1)
  body(self.fold,[a.lerp(b,.83),a.lerp(b,.97),c.lerp(e,.94),c.lerp(e,.83)],.002)
  bake(self.head,circle(hc,.244,.232,64),f)
  side=1 if U.dot(V((-4,-6,7)).normalized())<0 else -1
  cel=[(.18,.15),(.215,.10),(.239,.035),(.236,-.045),(.209,-.12),(.166,-.173),(.103,-.209),(.17,-.12),(.195,-.025),(.193,.075)]
  bake(self.cel,[hc+U*x*side+W*z-normal*.001 for x,z in cel],f)
  hair=[(-.239,.075),(-.228,.151),(-.20,.204),(-.15,.235),(-.09,.249),(-.03,.243),(.035,.252),(.10,.238),(.16,.212),(.207,.177),(.232,.123),(.241,.066),(.15,.096),(.02,.13),(-.11,.104),(-.20,.08)]
  for _ in range(2):hair=[q for a,b in zip(hair,hair[1:]+hair[:1]) for q in [(a[0]*.8+b[0]*.2,a[1]*.8+b[1]*.2),(a[0]*.2+b[0]*.8,a[1]*.2+b[1]*.8)]]
  bake(self.hair,[hc+U*x+W*z-normal*.004 for x,z in hair],f)
  line_frame(self.glint,[hc+U*x+W*z-normal*.009 for x,z in d.bez((-.18,.195),(-.07,.25),(.07,.218))],f)
  hr,hf=p['hr'],p['hf'];toward=-normal;view=hf.dot(toward);surprise=p['surprise']
  # Beard is anchored to the facing hemisphere, as are eyes and mouth in the V11 reference.
  beard=[(-.19,-.06),(-.15,-.105),(-.09,-.105),(-.045,-.124),(0,-.135),(.045,-.124),(.09,-.105),(.15,-.105),(.19,-.06),(.15,-.17),(.085,-.225),(0,-.252),(-.085,-.225),(-.15,-.17)]
  for _ in range(2):beard=[q for a,b in zip(beard,beard[1:]+beard[:1]) for q in [(a[0]*.8+b[0]*.2,a[1]*.8+b[1]*.2),(a[0]*.2+b[0]*.8,a[1]*.2+b[1]*.8)]]
  pts=[]
  for x,z in beard:
   front=.13*math.sqrt(max(.06,1-(x/.25)**2));pts.append(project(hc+hr*x+hf*front+up*z,hc,.011))
  bake(self.beard,pts,f)
  blink=max(max(0,1-abs(f-k)/4) for k in (200,255,327,413))
  for i,x in enumerate([-.075,.075]):
   front=math.sqrt(max(.01,1-(x/.244)**2))*.161;n=(hr*(x/.244**2)+hf*(front/.161**2)).normalized();visibility=max(0,min(1,(n.dot(toward)+.02)/.18))
   ec=project(hc+hr*x+hf*(front+.006)-up*.002,hc,.014)
   bake(self.eyes[i],[ec+U*(.014*visibility*math.cos(j*math.tau/24))+W*(.021*visibility*(1+.30*surprise)*(1-.97*blink)*math.sin(j*math.tau/24)) for j in range(24)],f)
   z=.075+.022*surprise;bc=project(hc+hr*x+hf*(front+.009)+up*z,hc,.015)
   line_frame(self.brows[i],[bc+U*(bx-x)*visibility+W*(bz-z)*visibility for bx,bz in d.bez((x-.029,z-.005),(x,z+.009),(x+.029,z-.004))],f)
  mc=project(hc+hf*.157-up*.080,hc,.017);mv=max(0,min(1,(view+.06)/.20))
  line_frame(self.mouth,[mc+U*(.025*(1-.2*surprise)*math.cos(j*math.tau/24)*mv)+W*((.002+.017*surprise)*math.sin(j*math.tau/24)*mv) for j in range(24)],f)
  err=0
  for i in range(2):
   line_frame(self.arms[i],rounded(p['shoulders'][i],p['elbows'][i],p['hands'][i]),f);line_frame(self.legs[i],rounded(p['hips'][i],p['knees'][i],p['feet'][i]),f)
   bake(self.hands[i],circle(p['hands'][i],.029,.029,32),f);foot=p['feet'][i];line_frame(self.shoes[i],[foot+up*.015,foot+fw*.045+up*.008,foot+fw*.085+up*.008],f)
   for a,b,L in [('shoulders','elbows',.235),('elbows','hands',.235),('hips','knees',.390),('knees','feet',.440)]:err=max(err,abs((p[a][i]-p[b][i]).length-L))
  self.audit.append(dict(frame=f,head=list(hc),hip=list(hip),head_view_dot=view,max_length_error=err,feet=[list(x) for x in p['feet']],hands=[list(x) for x in p['hands']]))
  return p
