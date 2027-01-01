#!/usr/bin/env python3
"""Public geometry check: no third-party phone files are required."""
from pathlib import Path
import itertools,json
import numpy as np
import build_v2_base as base
import build_v21 as new
ROOT=Path(__file__).resolve().parents[1]
def main():
 b=json.loads((ROOT/'v2-base'/'mesh_validation.json').read_text())
 n=json.loads((ROOT/'stl'/'mesh_validation.json').read_text())
 for collection, count in [(n,4),(b,8)]:
  assert len(collection)==count and all(x['watertight'] and x['connected_components']==1 for x in collection.values())
 results={}
 for m in new.MODELS:
  parts=[]
  for p in base.PARTS:
   i=p['id']
   if i=='10':continue
   if i=='01': field=new.lower; r=n['01_lower_chassis_v0.2.1.stl']
   elif i=='02': field=lambda x,y,z,m=m:new.cradle(x,y,z,m);r=n[f'02_phone_cradle_{m}_v0.2.1.stl']
   else: field=p['field'];r=next(v for v in b.values() if v['id']==i)
   parts.append((i,field,r))
  hits=[];tested=0
  for (ida,fa,a),(idb,fb,b_) in itertools.combinations(parts,2):
   lo=np.maximum(a['mins_mm'],b_['mins_mm']);hi=np.minimum(a['maxs_mm'],b_['maxs_mm'])
   if np.any(hi<=lo):continue
   axes=[np.arange(l+.10,h,.35) for l,h in zip(lo,hi)]
   if not all(map(len,axes)):continue
   x,y,z=np.ix_(*axes);v1=fa(x,y,z);v2=fb(x,y,z)
   count=int(np.count_nonzero((v1<-.1)&(v2<-.1)));tested+=1
   if count:hits.append({'a':ida,'b':idb,'samples':count})
  results[m]={'pairs_sampled':tested,'hits':hits}
  assert not hits,(m,hits)
 (ROOT/'stl'/'assembly_check.json').write_text(json.dumps({'method':'Analytic field sample grid, 0.35 mm pitch, both fields below -0.10 mm; no third-party reference surfaces included. Not exact continuous collision or physical fit proof.','models':results},indent=2)+'\n')
 print(json.dumps(results,indent=2))
if __name__=='__main__':main()
