#!/usr/bin/env python3
"""Sample device surfaces and analytic assembly volumes; not an exact collision proof."""
import argparse, itertools, json,pathlib
import numpy as np
import build_v2_base as v2
import build_v21 as n
from import_phones import read_stl
ROOT=pathlib.Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--base-stl',type=pathlib.Path,required=True)
 args=ap.parse_args()
 base_report=json.loads((args.base_stl/'mesh_validation.json').read_text())
 new_report=json.loads((ROOT/'stl'/'mesh_validation.json').read_text())
 report={}
 for m in n.MODELS:
  a=read_stl(ROOT/'references'/f'iphone-{m}-aligned-reference.stl')
  t=a['points']; q=np.concatenate((t.reshape(-1,3),t.mean(1),(t[:,0]+t[:,1])/2,(t[:,1]+t[:,2])/2,(t[:,2]+t[:,0])/2))
  parts=[dict(x) for x in v2.PARTS if x['id']!='10']
  def ext(p):return next(r for r in base_report.values() if r['id']==p['id'])
  for p in parts:
   if p['id']=='01':
    p.update(field=n.lower,bbox=new_report['01_lower_chassis_v0.2.1.stl'])
   elif p['id']=='02':
    p.update(field=lambda x,y,z:n.cradle(x,y,z,m),bbox=new_report[f'02_phone_cradle_{m}_v0.2.1.stl'])
   else:p['bbox']=ext(p)
  device_checks=[]
  for p in parts:
   d=p['field'](*q.T)
   device_checks.append({'part':p['id'],'lowest_field_mm':round(float(d.min()),4),'samples_below_minus_0_1mm':int((d<-.10).sum())})
  pair_hits=[];tested=0
  for a,b in itertools.combinations(parts,2):
   lo=np.maximum(a['bbox']['mins_mm'],b['bbox']['mins_mm']);hi=np.minimum(a['bbox']['maxs_mm'],b['bbox']['maxs_mm'])
   if np.any(hi<=lo):continue
   axes=[np.arange(l+.10,h,.35) for l,h in zip(lo,hi)]
   if not all(map(len,axes)):continue
   x,y,z=np.ix_(*axes);v1=a['field'](x,y,z);v2_=b['field'](x,y,z)
   mask=(v1<-.1)&(v2_<-.1);tested+=1
   if mask.any():pair_hits.append({'part_a':a['id'],'part_b':b['id'],'samples':int(mask.sum()),'deepest_sample_mm':round(float(np.max(np.minimum(-v1[mask],-v2_[mask]))),3)})
  report[m]={'phone_surface_samples':len(q),'phone_part_results':device_checks,'part_pairs_sampled':tested,'part_pair_overlap_hits':pair_hits}
  print(m,'surface points',len(q),'phone overlaps',[(r['part'],r['samples_below_minus_0_1mm'],r['lowest_field_mm']) for r in device_checks if r['samples_below_minus_0_1mm']],'part overlaps',pair_hits,flush=True)
 (ROOT/'stl'/'fit_validation.json').write_text(json.dumps({'method':'Phone STL vertices, centroids and edge midpoints against analytic part fields, threshold -0.10mm; part pairs on 0.35mm grid, both < -0.10mm. Does not verify exact mesh intersections, optical performance, physical retention, material strength, or assembly path.', 'models':report},indent=2)+'\n')
if __name__=='__main__':main()
