"""Approved V7 drawing primitives, extracted without episode execution.
Blender module. Import creates nothing; call initialize() then head()/polygon()/line().
Head artwork lies in local XZ planes; orient the root using the world-space rig.
This is the drawing layer, not a complete actor, rig, or walk-cycle generator.
Source: video-projects/balaao-drone-10s/characters_2d.py, V7.
"""
import bpy
import math

def mat(name,color,emission=.20):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=1
 p.inputs['Specular IOR Level'].default_value=0;p.inputs['Emission Color'].default_value=(*color,1);p.inputs['Emission Strength'].default_value=emission
 return m

def root(name):
 ob=bpy.data.objects.new(name,None);col.objects.link(ob);return ob

def line(name,points,material,parent,r=.007,closed=False,depth=-.01):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3
 s=c.splines.new('POLY');s.points.add(len(points)-1)
 for p,(x,z) in zip(s.points,points):p.co=(x,depth,z,1)
 s.use_cyclic_u=closed;o=bpy.data.objects.new(name,c);col.objects.link(o);o.parent=parent;c.materials.append(material);return o

def polygon(name,points,material,parent,depth=0,stroke=.008):
 if 'asa desenhada' in name or 'cabelo integrado' in name:
  for _ in range(2):
   points=[q for a,b in zip(points,points[1:]+points[:1]) for q in [(a[0]*.8+b[0]*.2,a[1]*.8+b[1]*.2),(a[0]*.2+b[0]*.8,a[1]*.2+b[1]*.8)]]
 m=bpy.data.meshes.new(name);m.from_pydata([(x,depth,z) for x,z in points],[],[tuple(range(len(points)))]);m.update()
 o=bpy.data.objects.new(name,m);col.objects.link(o);o.parent=parent;m.materials.append(material)
 if stroke:line(name+' · contorno',points,ink,parent,stroke,True,depth-.001)
 return o

def oval(x,z,rx,rz,n=64):return [(x+rx*math.cos(a*math.tau/n),z+rz*math.sin(a*math.tau/n)) for a in range(n)]

def bez(a,b,c,n=16):return [tuple((1-t)**2*a[i]+2*(1-t)*t*b[i]+t*t*c[i] for i in (0,1)) for t in [j/(n-1) for j in range(n)]]

def head(name,angel=False):
 h=root(name)
 polygon(name+' · oval',oval(0,0,.244,.232),white,h,stroke=.010)
 polygon(name+' · sombra cel',[(.18,.15),(.215,.10),(.239,.035),(.236,-.045),(.209,-.12),(.166,-.173),(.103,-.209),(.17,-.12),(.195,-.025),(.193,.075)],shade,h,-.002,0)
 if angel:
  hairshape=[(-.24,.075),(-.24,.15),(-.20,.205),(-.16,.235),(-.09,.247),(-.04,.235),(.01,.26),(.07,.239),(.12,.246),(.18,.213),(.23,.17),(.24,.10),(.17,.10),(.10,.14),(.04,.135),(-.02,.16),(-.08,.135),(-.15,.12)]
 else:
  hairshape=[(-.24,.065),(-.24,.145),(-.21,.203),(-.15,.238),(-.08,.25),(-.015,.242),(.055,.253),(.12,.23),(.19,.20),(.228,.145),(.237,.078),(.16,.095),(.10,.116),(.03,.135),(-.04,.12),(-.12,.10),(-.18,.077)]
 polygon(name+' · cabelo integrado',hairshape,gold if angel else hair,h,-.007,.008)
 if not angel:polygon(name+' · faixa', [(-.23,.12),(-.13,.157),(.01,.171),(.15,.151),(.226,.115),(.225,.08),(.14,.115),(.01,.134),(-.13,.123),(-.23,.086)],blue,h,-.013,.005)
 line(name+' · brilho cabelo',bez((-.18,.195),(-.07,.25),(.07,.218)),edge,h,.004,depth=-.016)
 eyes=[];brows=[]
 for x in (-.075,.075):
  eyes.append(polygon(name+' · olho',oval(0,0,.015,.023,24),ink,h,-.020,0));eyes[-1].location.x=x
  brows.append(line(name+' · sobrancelha',bez((x-.030,.071),(x,.087),(x+.030,.073)),ink,h,.006,depth=-.021))
 mouth=line(name+' · boca',bez((-.027,-.076),(0,-.071),(.027,-.076)),ink,h,.005,depth=-.021)
 return h,eyes,brows,mouth

def initialize(collection_name="Stickman · arte desenhada"):
 global col, ink, white, shade, robe, gold, hair, blue, fold, edge, angelcloth
 col=bpy.data.collections.new(collection_name)
 bpy.context.scene.collection.children.link(col)
 ink=mat('2D · tinta',(.024,.018,.033),.65);white=mat('2D · branco', (1,1,1),.26)
 shade=mat('2D · sombra cel',(.77,.80,.86),.20);robe=mat('2D · túnica terracota',(.40,.16,.13));gold=mat('2D · ouro',(.72,.46,.17));hair=mat('2D · cabelo',(.15,.073,.043));blue=mat('2D · faixa azul',(.055,.34,.39));fold=mat('2D · dobra',(.26,.09,.075));edge=mat('2D · luz na borda',(.90,.64,.35));angelcloth=mat('2D · veste anjo',(.87,.87,.79))
 return col
