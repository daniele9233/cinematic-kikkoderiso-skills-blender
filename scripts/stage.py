"""Metric Z-up scene kit. All transformations operate on local geometry before shading."""
import numpy as np, bpy, math, json
from pathlib import Path
from olw.core import Geo,T,Rz,S,hexc,to_object,to_instances,tube,apply
from olw import town,ground,plants,props,mats,view
from olw.props_util import rbox
ROOT=Path(__file__).resolve().parents[1]
def presets():return json.loads((ROOT/'assets/light.json').read_text(encoding='utf-8-sig'))
class Stage:
 def __init__(self,seed=17):
  self.seed=seed; self.rng=np.random.default_rng(seed);self.parts=[];self.lights=[]
 def add(self,name,g,x=0,y=0,z=0,a=0,scale=1):
  m=T(x,y,z)@Rz(a)@S(scale)
  if isinstance(g,tuple):
   g,lights=g
   for l in lights:self.lights.append(dict(l,pos=apply(m,[l['pos']])[0]))
  if hasattr(g,'flat'):g=g.flat()
  self.parts.append((name,Geo().merge(g,m)))
 def pave(self,half=13,start=-13,end=6,slab=False):
  r=self.rng;q=ground.course_cells((0,start),(0,end),half,half,r,*((.42,.45,.82) if slab else (.19,.19,.36)),bow=.09)
  self.add('Paving',ground.stones(q,r,ground.SLAB if slab else ground.BASALT,'STONEFINE' if slab else 'COBBLE',dome=.005))
  self.add('Mortar',ground.base_sheet((-half,start,half,end),.25,lambda p:np.ones(len(p),bool),-.026,'SOIL',lambda p:hexc('#55493d')))
 def house(self,name,x,y,width,paint,shutter,kind='door',floors=2,angle=0,climb=None):
  seed=int(self.rng.integers(1,10000));r=np.random.default_rng(seed);h=3.12*floors+.55;w=width
  elems=[dict(t='door',x=w*.2,w=1.28,h=2.58,arch=1,door=hexc(shutter,.23))]
  if kind=='door':
   elems.extend(dict(t='win',x=w*i,z=1.05,w=1,h=1.5,grate=1,sh=None,lit=1) for i in (.52,.82))
  else:elems.append(dict(t='shop',x=w*.635,w=w*.43,h=2.65,room=kind,doorbay=1,bays=3,door=hexc(shutter,.25),name=kind))
  for j in range(1,floors):
   for i,f in enumerate((.18,.5,.82)):
    bal=i==1 and j==1
    elems.append(dict(t='bal' if bal else 'win',x=w*f,z=3.15*j+(.24 if bal else .92),w=1.08,h=2.22 if bal else 1.53,sh=r.choice(['half','open','ajar']),lit=int(i!=1),bw=2.24))
  sk=town.Sink();M=T(x,y,0)@Rz(angle)
  poly=apply(M,[[0,0,0],[w,0,0],[w,6,0],[0,6,0]])[:,:2].tolist()
  side=[dict(t='win',x=u,z=1.1+3.15*j,w=.94,h=1.46,sh='open',lit=1) for j in range(floors) for u in (1.55,4.4)]
  town.building(sk,name,poly,h,dict(plaster=hexc(paint),plaster2=hexc(paint),h2=1.2,shutter=hexc(shutter,.3),damage=.28,strings=(3.15,),plinth=.53,sur='stone',rail='scroll'),{0:elems,1:side,2:[],3:side},r,roof=dict(type='hip',pitch=18,ov=.42,eave='cornice'),seed=seed,downs=[(0,.18)],chimneys=[(.32,.54,{})])
  self.add(name,sk.g);self.lights.extend(sk.lights)
  for k,v in sk.inst.items():
   if len(v):
    from olw.plants_core import Plant
    p=Plant();p.inst[k]=v;self.add(name+' '+k,p)
  if climb:
   holes=[(e['x']-e['w']/2,e['x']+e['w']/2,e.get('z',0),e.get('z',0)+e['h']) for e in elems]
   self.add('Climber '+climb,plants.climber(w,h-.32,seed,climb,holes,[w*.36],.35,.76),x,y,0,angle)
  for u in [.065,.94]:
   pos=apply(M,[[w*u,-.03,2.4]])[0];self.add('Lantern',props.wall_lantern(seed),*pos,a=angle)
 def pot(self,x,y,size,plant):
  self.add('Terracotta',props.terracotta_pot(size=size,seed=int(self.rng.integers(1000))),x,y)
  self.add('Plant',plant,x,y,props.pot_info(size=size)['soil_z'])
 def table(self,x,y,seed,cloth=None):
  self.add('Marble table',props.cafe_table_round(seed,.46,cloth=cloth),x,y)
  self.add('Breakfast',props.breakfast(seed),x,y,.009 if cloth else 0)
  for i in (-1,1):self.add('Cane chair',props.bistro_chair(seed),x+i*.67,y+.12,0,-i*1.36)
 def assemble(self,light,cam,look,lens):
  sc=bpy.context.scene
  cfg=presets()[light]
  for name,g in self.parts:
   if g.tris():to_object(g,name,mats.get)
  view.sky(cfg['sky'],**cfg['colors']);view.sun(cfg['dir'],cfg['sun'],cfg['key'],cfg['angle'])
  for l in self.lights:
   d=bpy.data.lights.new('Practical','POINT');d.energy=l['power']*cfg['lamps'];d.color=l['color'];d.shadow_soft_size=l['radius']
   ob=bpy.data.objects.new('Practical',d);sc.collection.objects.link(ob);ob.location=l['pos']
  c=view.camera(cam,look,lens);c.data.dof.use_dof=True;c.data.dof.focus_distance=math.dist(cam,look);c.data.dof.aperture_fstop=6
  sc.view_settings.exposure=cfg['exposure'];sc['seed']=self.seed;sc['preset']=light
  return sc
