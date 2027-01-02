#!/usr/bin/env python3
"""Align privately supplied phone STL geometry to the DeepHuman V2 datum, no rescaling."""
import argparse, pathlib, hashlib, json, struct
import numpy as np
DT=np.dtype([('normal','<f4',(3,)),('points','<f4',(3,3)),('attribute','<u2')])
MODELS={
 '17':('iPhone 17.stl',-1,7.948),
 '17-pro':('iPhone 17 Pro.stl',1,15.463),
 '17-pro-max':('iPhone 17 Pro Max.stl',-1,15.459)
}
def read_stl(p):
 raw=p.read_bytes()
 n=struct.unpack_from('<I',raw,80)[0]
 if len(raw)!=84+50*n: raise ValueError(f'not a standard binary STL: {p}')
 return np.frombuffer(raw,DT,offset=84).copy()
def align(p, orientation, back_z):
 a=read_stl(p)
 pts=a['points'].astype(float)
 R=np.array([[0,orientation,0],[orientation,0,0],[0,0,-1.]])
 q=pts@R.T
 v=q.reshape(-1,3)
 # The outer bounds include buttons. Center the body on the extracted screen footprint instead.
 front_z=v[:,2].max()
 screen=v[np.abs(v[:,2]-front_z)<.05]
 cy=(screen[:,1].min()+screen[:,1].max())/2
 tr=np.array([22.8-v[:,0].min(),-cy,138+back_z])
 a['points']=q+tr
 t=a['points'].astype(float)
 n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); magnitude=np.linalg.norm(n,axis=1)
 a['normal']=n/np.maximum(magnitude[:,None],1e-30)
 return a,R,tr
def bbox(v):
 return {'min_mm':v.min(0).round(3).tolist(),'max_mm':v.max(0).round(3).tolist(),'span_mm':np.ptp(v,axis=0).round(3).tolist()}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('input',type=pathlib.Path)
 ap.add_argument('output',type=pathlib.Path)
 args=ap.parse_args();args.output.mkdir(parents=True,exist_ok=True)
 report={}
 for slug,(fn,orientation,back_z) in MODELS.items():
  p=args.input/fn;a,R,tr=align(p,orientation,back_z)
  v=a['points'].reshape(-1,3)
  camera=v[v[:,2]<137.8]
  screen=v[v[:,2]>v[:,2].max()-.05]
  # Points at the broader body cross-section (including side controls).
  body=v[v[:,2]>=137.8]
  t=a['points'];areas=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)
  valid=areas>1.e-10
  # The reference may be an assembly with coincident, overlapping or open component surfaces.
  vv,f=np.unique(v,axis=0,return_inverse=True);f=f.reshape(-1,3)
  e=np.sort(np.concatenate((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]])),axis=1)
  _,counts=np.unique(e,axis=0,return_counts=True)
  name=f'iphone-{slug}-aligned-reference.stl'
  out=args.output/name
  out.write_bytes(b'Private supplied device reference; mm; no scaling; not a printable enclosure'.ljust(80,b' ')+struct.pack('<I',len(a))+a.tobytes())
  report[slug]={'input_file':fn,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'triangles':len(a),'degenerate_triangles':int((~valid).sum()),'boundary_edges':int((counts==1).sum()),'nonmanifold_edges_including_boundary':int((counts!=2).sum()),'full_envelope':bbox(v),'body_and_buttons':bbox(body),'screen_plane':bbox(screen),'camera_below_back_plane':bbox(camera),'source_to_assembly_rotation':R.tolist(),'source_to_assembly_translation_mm':tr.tolist(),'file':name}
  print(slug,json.dumps(report[slug],indent=2))
 (args.output/'phone_mesh_measurements.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
