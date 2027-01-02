#!/usr/bin/env python3
"""V2.2 inert arcade grip geometry. Three device-specific cradles; common chassis.
In mm, common V2 assembly datum. Not a real phone retention or operational control design."""
import argparse, json, pathlib
import numpy as np
import build_v2_base as v2

# Cutouts derive from the aligned, user-provided mesh coordinates, padded.
# All are deliberately rounded rectangular windows rather than reverse copies.
MODELS={
 '17': {'pocket':(21.5,173.7,37.5),'camera':(127.5,172.,-35.2,-8.5),'access':((42,83),(99,147))},
 '17-pro': {'pocket':(21.5,174.2,37.75),'camera':(125.,172.5,-35.7,35.7),'access':((42,83),(99,148))},
 '17-pro-max': {'pocket':(21.5,187.5,40.5),'camera':(138.5,185.8,-38.5,38.5),'access':((55,97),(112,161))},
}
def window(x,y,z,xmin,xmax,ymin,ymax):
 return v2.prism(x,y,z,((xmin+xmax)/2,(ymin+ymax)/2,124),((xmax-xmin)/2,(ymax-ymin)/2,37),1.5)
def common_window(x,y,z):
 # Same XY opening as V2.1, now cut through the entire model height.
 # No material may survive below the original cutter's z=87 floor.
 return v2.prism(x,y,z,(156.1,0,100),(31.6,39.5,80),1.5)

def guard(x,y,z):
 # Shorten the forward end without moving the rear join. Taper only the
 # forward half towards the rear at the bottom, away from oblique camera rays.
 # The nominal outer front is x=122 at z>=105, behind the x=124.5 window.
 # This coordinate warp is an implicit geometry field, not a metric SDF.
 xx=np.where(x>93,93+(x-93)/(1-.010*np.clip(105-z,0,40)),x)
 outer=v2.rb(xx,y,z,(93,0,96),(29,12,32),12)
 inner=v2.rb(xx,y,z,(93,0,94),(19.5,24,21.5),8)
 return v2.sub(outer,inner)

def lower(x,y,z):
 # Rebuild from the pre-window deck+loop rather than cutting V2.1 again.
 # Retain the original split planes, connector interfaces and clearance.
 core=v2.intersect(v2.outer(x,y,z),z-131.85,x-191.85)
 core=v2.sm(core,guard(x,y,z),4)
 core=v2.intersect(core,z-131.85,x-191.85)
 core=v2.sub(core,v2.intersect(v2.grip_outer(x,y,z)-.35,z-104.9),v2.grip_key(x,y,z,v2.CLEAR))
 core=v2.sub(core,v2.electronics_void(x,y,z),v2.paddle(x,y,z)-v2.CLEAR)
 for c in v2.TOP_TABS: core=v2.sub(core,v2.top_tab(x,y,z,c,v2.CLEAR))
 for c in v2.NOSE_TABS: core=v2.sub(core,v2.nose_tab(x,y,z,c,v2.CLEAR))
 return v2.sub(core,common_window(x,y,z))
def cradle(x,y,z,model):
 cfg=MODELS[model]
 xmin,xmax,hw=cfg['pocket']
 pocket=v2.prism(x,y,z,((xmin+xmax)/2,0,155),((xmax-xmin)/2,hw,17.25),8.0)
 shape=v2.intersect(v2.outer(x,y,z),132.15-z,x-191.85)
 shape=v2.sub(shape,pocket,window(x,y,z,*cfg['camera']),v2.dock_cut(x,y,z))
 # Shallow, top-open finger relief at the approximate side-button regions.
 # Relief is a usability study, not verified functional access.
 for s in (-1,1):
  for a,b in cfg['access']:
   shape=v2.sub(shape,v2.rb(x,y,z,((a+b)/2,s*43,148),((b-a)/2,11,8.5),2.5))
 for c in v2.TOP_TABS:shape=v2.un(shape,v2.top_tab(x,y,z,c))
 return shape
def build(out):
 out.mkdir(parents=True,exist_ok=True)
 jobs=[('01_lower_chassis_v0.2.2.stl',lower,v2.PARTS[0]['bounds'],.78)]
 jobs += [(f'02_phone_cradle_{m}_v0.2.2.stl',lambda x,y,z,m=m:cradle(x,y,z,m),v2.PARTS[1]['bounds'],.64) for m in MODELS]
 records={}
 for name,field,bounds,step in jobs:
  print('Meshing',name,flush=True)
  vv,ff=v2.mesh(field,bounds,step)
  record=v2.check(vv,ff);v2.write_stl(out/name,vv,ff)
  records[name]={**record,'grid_mm':step}
  print(record,flush=True)
  (out/'mesh_validation.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1]/'stl')
 build(p.parse_args().out)
