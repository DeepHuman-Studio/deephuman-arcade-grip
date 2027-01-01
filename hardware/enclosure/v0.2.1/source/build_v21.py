#!/usr/bin/env python3
"""V2.1 inert arcade grip geometry. Three device-specific cradles; common chassis.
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
 return window(x,y,z,124.5,187.7,-39.5,39.5)
def lower(x,y,z):
 # Preserve all original joins/outer dimensions. Extend through-window rearwards.
 return v2.sub(v2.lower(x,y,z),common_window(x,y,z))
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
 jobs=[('01_lower_chassis_v0.2.1.stl',lower,v2.PARTS[0]['bounds'],.78)]
 jobs += [(f'02_phone_cradle_{m}_v0.2.1.stl',lambda x,y,z,m=m:cradle(x,y,z,m),v2.PARTS[1]['bounds'],.64) for m in MODELS]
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
