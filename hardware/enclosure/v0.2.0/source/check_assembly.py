#!/usr/bin/env python3
"""Sample pairwise overlaps of analytic design volumes in assembled pose.
Not a continuous collision or tolerance proof; does not certify physical fit.
"""
import json,itertools
from pathlib import Path
import numpy as np
from build_v2 import PARTS
ROOT=Path(__file__).resolve().parents[1]
report=json.loads((ROOT/"stl"/"mesh_validation.json").read_text())
hits=[];tested=0
for a,b in itertools.combinations(PARTS,2):
    ar=next(v for v in report.values() if v["id"]==a["id"])
    br=next(v for v in report.values() if v["id"]==b["id"])
    lo=np.maximum(ar["mins_mm"],br["mins_mm"]);hi=np.minimum(ar["maxs_mm"],br["maxs_mm"])
    if np.any(hi<=lo):continue
    axes=[np.arange(l+.10,h,.35) for l,h in zip(lo,hi)]
    if not all(map(len,axes)):continue
    x,y,z=np.ix_(*axes);v1=a["field"](x,y,z);v2=b["field"](x,y,z)
    mask=(v1<-.10)&(v2<-.10);count=int(np.count_nonzero(mask));tested+=1
    if count:
        hits.append({"part_a":a["id"],"part_b":b["id"],"samples":count,
                     "estimated_overlap_mm3":round(count*.35**3,3),
                     "deepest_sample_mm":round(float(np.max(np.minimum(-v1[mask],-v2[mask]))),3)})
out={"method":"analytic SDF sample grid, bounding-box intersecting pairs only; 0.35 mm pitch, both field values below -0.10 mm","pairs_sampled":tested,"all_part_pairs":len(PARTS)*(len(PARTS)-1)//2,"overlaps":hits,"limitations":"Does not check exact triangle mesh intersections, print tolerances, assembly path or structural strength."}
(ROOT/"stl"/"assembly_check.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
