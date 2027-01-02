#!/usr/bin/env python3
"""Public release, explicit allowlist. No third-party reference STLs or renders."""
import argparse,hashlib,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--dist',type=Path,required=True)
 ap.add_argument('--license',type=Path,required=True)
 a=ap.parse_args();a.dist.mkdir(parents=True,exist_ok=True)
 new=['01_lower_chassis_v0.2.2.stl','02_phone_cradle_17_v0.2.2.stl','02_phone_cradle_17-pro_v0.2.2.stl','02_phone_cradle_17-pro-max_v0.2.2.stl']
 reused=['03_grip_core_v0.2.stl','04_grip_inlay_left_v0.2.stl','05_grip_inlay_right_v0.2.stl','06_orange_nose_v0.2.stl','07_arcade_input_cap_v0.2.stl','08_usb_dock_insert_v0.2.stl','09_usb_plug_envelope_v0.2.stl','11_electronics_envelope_v0.2.stl']
 new_assets=[(ROOT/'stl'/n,'stl/'+n) for n in new]
 old_assets=[(ROOT/'v2-base'/n,'v2-base/'+n) for n in reused]
 assets=new_assets+old_assets
 checks=json.loads((ROOT/'stl'/'mesh_validation.json').read_text())
 assert len(checks)==4 and all(x['watertight'] and x['connected_components']==1 for x in checks.values())
 old=json.loads((ROOT/'v2-base'/'mesh_validation.json').read_text())
 assert len(old)==8 and all(x['watertight'] and x['connected_components']==1 for x in old.values())
 assert not any(x['hits'] for x in json.loads((ROOT/'stl'/'assembly_check.json').read_text())['models'].values())
 clearance=json.loads((ROOT/'stl'/'clearance_validation.json').read_text())
 assert all(v.get('all_solid',v.get('all_open',False)) for v in clearance['v2_2_loop'].values())
 assert not any(v['v2_2_window_projection']['blocked_columns'] or any(c['blocked_directions_by_half_angle_deg'][str(a)] for c in v['v2_2_lens_centre_rays'] for a in range(0,26,5)) for v in clearance['models'].values())
 docs=[(ROOT/'README.md','README.md'),(ROOT/'requirements.txt','requirements.txt'),(a.license,'LICENSES/CC-BY-4.0.txt')]
 for path in ['source/build_v22.py','source/build_v2_base.py','source/check_public_assembly.py','source/import_phones.py','source/check_v22.py','source/check_clearance.py','source/render_loop_section.py','source/render_stl.cpp','source/render_public.py','source/package_release.py','stl/mesh_validation.json','v2-base/mesh_validation.json','stl/assembly_check.json','stl/clearance_validation.json','validation/local_fit_summary.json','validation/local_clearance_summary.json','views/V2.2_Cradle_Comparison.png','views/V2.2_Loop_Section.png']:
  docs.append((ROOT/path,path))
 checksum_path=ROOT/'stl'/'SHA256SUMS.txt'
 checksum_path.write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}\n' for p,name in assets))
 docs+=[(checksum_path,'SHA256SUMS.txt')]
 def archive(label,entries):
  path=a.dist/f'DeepHuman_Arcade_Grip_v2.2_{label}.zip'
  with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
   for source,target in entries:z.write(source,'DeepHuman_Arcade_Grip_v2.2/'+target)
  with zipfile.ZipFile(path) as z:
   assert z.testzip() is None
   assert not any('aligned-reference.stl' in n or 'references/' in n for n in z.namelist())
  print(path.name,path.stat().st_size,flush=True)
 archive('Complete',assets+docs)
 for label,entry in zip(['Common_Chassis','iPhone_17_Cradle','iPhone_17_Pro_Cradle','iPhone_17_Pro_Max_Cradle'],new_assets):archive(label,[entry])
 archive('Reused_V2_Parts',old_assets)
 archive('Source_and_Validation',docs)
if __name__=='__main__':main()
