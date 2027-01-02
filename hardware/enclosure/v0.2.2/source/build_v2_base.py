#!/usr/bin/env python3
"""DeepHuman Arcade Grip v0.2: parametric inert form-and-fit model.
Units mm. +X forward, +Z screen-up. Meshes share assembly coordinates.
Requires NumPy. No functional game input mechanism, electrical geometry,
real-phone retention or production fastening design is included.
"""
import json, struct, argparse, math
from pathlib import Path
import numpy as np

def rb(x,y,z,c,h,r):
    a=np.abs(x-c[0])-(h[0]-r); b=np.abs(y-c[1])-(h[1]-r); d=np.abs(z-c[2])-(h[2]-r)
    return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2+np.maximum(d,0)**2)+np.minimum(np.maximum(np.maximum(a,b),d),0)-r
def prism(x,y,z,c,h,r):
    a=np.abs(x-c[0])-(h[0]-r);b=np.abs(y-c[1])-(h[1]-r)
    f=np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)+np.minimum(np.maximum(a,b),0)-r
    return np.maximum(f,np.abs(z-c[2])-h[2])
def sm(a,b,k):
    t=np.maximum(k-np.abs(a-b),0)/k
    return np.minimum(a,b)-t*t*k*.25
def un(*s):
    a=s[0]
    for b in s[1:]: a=np.minimum(a,b)
    return a
def intersect(*s):
    a=s[0]
    for b in s[1:]: a=np.maximum(a,b)
    return a
def sub(a,*s):
    for b in s: a=np.maximum(a,-b)
    return a

# Shared styling and dimensions. Nominal uncased iPhone 17 Pro Max body;
# exact corners, camera module and USB port dimensions have not been measured.
PHONE=(163.4,78.,8.75)
PC=(104.5,0,142.375)
POCKET=(166.0,80.8)
# Seams nominal 0.30 mm; locating keys/socket clearance nominal 0.40 mm per side.
SEAM=.30
CLEAR=.40
def outer(x,y,z):
    return rb(x,y,z,(109,0,124.5),(109,48,19.5),15)
def camera_keepout(x,y,z):
    # deliberately broad through-window (46.8 x 79 mm); not an Apple camera drawing
    return prism(x,y,z,(164.3,0,124),(23.4,39.5,37),2.5)
def phone_well(x,y,z):
    return prism(x,y,z,(104.5,0,155),(POCKET[0]/2,POCKET[1]/2,17),9)
def electronics_void(x,y,z):
    # Top-open shallow electronics space, purely an envelope; no PCB mounts.
    return rb(x,y,z,(106,0,137),(84,37,18),7)
def dock_cut(x,y,z):
    # Pocket for the removable, non-electric connector mock; meets phone well.
    return rb(x,y,z,(13.5,0,141),(10.2,12.9,9.3),3)
def top_tab(x,y,z,c,extra=0):
    return rb(x,y,z,c,(6.8+extra,2.1+extra,2.6+extra),1.2)
TOP_TABS=[(36,-43,131.1),(36,43,131.1),(122,-43,131.1),(122,43,131.1)]
def nose_tab(x,y,z,c,extra=0):
    return rb(x,y,z,c,(5.5+extra,2.0+extra,3.8+extra),1.4)
NOSE_TABS=[(192,-42,123.5),(192,42,123.5)]
def gu(x,y,z):
    # Sculpted grip tilted rearward at the bottom, leaning under the deck.
    vx=.27;vz=math.sqrt(1-vx*vx)
    dx=x-37.5;dz=z-55
    return vz*dx-vx*dz, y, vx*dx+vz*dz
def grip_outer(x,y,z):
    u,v,w=gu(x,y,z); h=np.clip((w+55)/110,0,1)
    # widest palm zone, tapered lower heel and neck
    hx=21.4+3.0*np.sin(np.pi*h)-1.0*h
    hy=19.5+2.3*np.sin(np.pi*h)-0.8*h
    r=9.0
    a=np.abs(u)-(hx-r);b=np.abs(v)-(hy-r);d=np.abs(w)-(57-r)
    return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2+np.maximum(d,0)**2)+np.minimum(np.maximum(np.maximum(a,b),d),0)-r
def grip_key(x,y,z,extra=0):
    return rb(x,y,z,(48.5,0,109.0),(14.6+extra,12.1+extra,5.3+extra),2.0)
def panel_region(x,y,z,side,extra=0):
    u,v,w=gu(x,y,z)
    return rb(u,v,w,(0,side*20.8,-3.0),(18.3+extra,6.6+extra,45.0+extra),5.5)
def panel(x,y,z,side):
    core=intersect(grip_outer(x,y,z)-.7,panel_region(x,y,z,side),z-103.8)
    # subtle broad tactile-looking rib grooves, on exterior surface of inlay only.
    # No functional mechanical interface; dry-fit inlay.
    u,v,w=gu(x,y,z)
    for k in (-34,-23,-12,-1,10,21,32):
        groove=rb(u,v,w,(0,side*22.2,k),(14.8,1.35,1.05),.75)
        core=sub(core,groove)
    return core
def grip(x,y,z):
    shape=intersect(grip_outer(x,y,z),z-104.7)
    shape=sub(shape,panel_region(x,y,z,-1,CLEAR),panel_region(x,y,z,1,CLEAR))
    # Exposed study cavity behind removable left inlay; no actual PCB mounting design.
    u,v,w=gu(x,y,z)
    shape=sub(shape,rb(u,v,w,(0,-7,-3),(13.8,13.6,34.8),4.0))
    return un(shape,grip_key(x,y,z))
def guard(x,y,z):
    o=rb(x,y,z,(99,0,96),(35,12.0,32),12.0)
    i=rb(x,y,z,(99,0,94),(25.5,24,21.5),8)
    return sub(o,i)
def paddle_tab(x,y,z,extra=0):
    return rb(x,y,z,(88.5,0,109.7),(6.1+extra,6.4+extra,6.3+extra),2.1)
def lower(x,y,z):
    core=intersect(outer(x,y,z),z-131.85,x-191.85)
    # Integral rounded protective arcade finger opening, as in the visual concept.
    core=sm(core,guard(x,y,z),4)
    core=intersect(core,z-131.85,x-191.85)
    # Avoid overlap with detachable grip; preserve mounting key's blind pocket.
    core=sub(core,intersect(grip_outer(x,y,z)-.35,z-104.9),grip_key(x,y,z,CLEAR))
    core=sub(core,electronics_void(x,y,z),camera_keepout(x,y,z),paddle(x,y,z)-CLEAR)
    for c in TOP_TABS: core=sub(core,top_tab(x,y,z,c,CLEAR))
    for c in NOSE_TABS: core=sub(core,nose_tab(x,y,z,c,CLEAR))
    return core
def tray(x,y,z):
    shape=intersect(outer(x,y,z),132.15-z,x-191.85)
    shape=sub(shape,phone_well(x,y,z),camera_keepout(x,y,z),dock_cut(x,y,z))
    for c in TOP_TABS: shape=un(shape,top_tab(x,y,z,c))
    return shape
def nose(x,y,z):
    a=intersect(outer(x,y,z),192.15-x)
    # Open-backed bumper void, with positive front wall and side rails.
    a=sub(a,rb(x,y,z,(194.0,0,124.5),(10.0,35.0,11.8),5.0))
    for c in NOSE_TABS: a=un(a,nose_tab(x,y,z,c))
    return a
def paddle(x,y,z):
    # Fixed cosmetic game button cap, not a moving or functioning trigger.
    vx=.31;vz=math.sqrt(1-vx*vx);dx=x-84.;dz=z-92
    u=vz*dx-vx*dz;w=vx*dx+vz*dz
    a=rb(u,y,w,(0,0,0),(6.1,8.0,17),5.0)
    return sm(a,paddle_tab(x,y,z),1.8)
def plug_socket(x,y,z,extra=0):
    return rb(x,y,z,(18.7,0,141.9),(5+extra,5.2+extra,2.3+extra),1.0)
def dock(x,y,z):
    # Removable connector housing dummy. No USB pins, electrical contacts or
    # actual plug-scale fastening details.
    a=rb(x,y,z,(13.5,0,140),(9.7,12.4,7.3),2.8)
    a=intersect(a,132.35-z,x-22.15) # base plane and gap to dummy phone
    a=sub(a,plug_socket(x,y,z,CLEAR))
    return a
def plug(x,y,z):
    # abstract blunt connector envelope; does not mate with real port
    return intersect(rb(x,y,z,(18.7,0,141.9),(4.5,4.7,1.95),.8),x-22.0)
def dummy_phone(x,y,z):
    # Simple nominal body with deliberately hypothetical conservative camera
    # keepout block, NOT an accurate iPhone camera bump or connector drawing.
    flat=prism(x,y,z,PC,(PHONE[0]/2,PHONE[1]/2,PHONE[2]/2),9.2)
    bump=rb(x,y,z,(165.1,0,136.0),(18.8,37.6,2.7),2)
    return un(flat,bump)
def pcb_gauge(x,y,z):
    # Abstract PCB size study: no traces, holes, components or circuitry.
    u,v,w=gu(x,y,z)
    return rb(u,v,w,(0,-3,-3),(11.5,1.3,25.0),.9)
PARTS=[
    dict(id="01",name="lower_chassis",field=lower,bounds=[(-5,196),(-53,53),(59,136)],step=.86,color=[46,69,72],explode=[0,0,0],label="Lower chassis & finger opening"),
    dict(id="02",name="phone_cradle",field=tray,bounds=[(-5,196),(-53,53),(124,149)],step=.67,color=[54,83,85],explode=[0,0,40],label="Phone cradle"),
    dict(id="03",name="grip_core",field=grip,bounds=[(-8,88),(-28,28),(-10,120)],step=.72,color=[42,59,61],explode=[-8,0,-29],label="Grip core"),
    dict(id="04",name="grip_inlay_left",field=lambda x,y,z:panel(x,y,z,-1),bounds=[(-8,86),(-27,-9),(-10,112)],step=.62,color=[30,34,36],explode=[-30,-35,-48],label="Left grip inlay"),
    dict(id="05",name="grip_inlay_right",field=lambda x,y,z:panel(x,y,z,1),bounds=[(-8,86),(9,27),(-10,112)],step=.62,color=[30,34,36],explode=[-27,39,-24],label="Right grip inlay"),
    dict(id="06",name="orange_nose",field=nose,bounds=[(182,223),(-53,53),(101,149)],step=.68,color=[236,108,27],explode=[39,0,0],label="Orange nose cap"),
    dict(id="07",name="arcade_input_cap",field=paddle,bounds=[(66,104),(-11,11),(67,120)],step=.54,color=[241,116,31],explode=[34,-24,-36],label="Fixed arcade input cap"),
    dict(id="08",name="usb_dock_insert",field=dock,bounds=[(0,27),(-16,16),(129,151)],step=.46,color=[54,59,63],explode=[-45,-1,38],label="USB-C dock insert (dummy)"),
    dict(id="09",name="usb_plug_envelope",field=plug,bounds=[(12,26),(-8,8),(137,147)],step=.38,color=[134,147,151],explode=[-67,-5,56],label="Connector envelope (dummy)"),
    dict(id="10",name="phone_fit_gauge",field=dummy_phone,bounds=[(18,192),(-44,44),(130,151)],step=.65,color=[69,74,81],explode=[0,0,82],label="Dummy iPhone & camera keepout"),
    dict(id="11",name="electronics_envelope",field=pcb_gauge,bounds=[(5,66),(-8,2),(22,93)],step=.48,color=[47,128,95],explode=[-8,-75,-12],label="PCB space gauge (dummy)"),
]
OFF=np.array([(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)],dtype=np.int64)
TETS=((0,1,2,6),(0,2,3,6),(0,3,7,6),(0,7,4,6),(0,4,5,6),(0,5,1,6))
def mesh(field,bounds,step):
    axes=[np.arange(a,b+step,step,dtype=np.float64) for a,b in bounds]
    x,y,z=np.ix_(*axes);v=np.asarray(field(x,y,z),dtype=np.float64)
    assert v.shape==tuple(len(a) for a in axes),v.shape
    # Numerical ties create degeneracy; avoid exact zero samples.
    v=np.where(np.abs(v)<.012,np.where(v<0,-.012,.012),v)
    boundary=min(v[0].min(),v[-1].min(),v[:,0].min(),v[:,-1].min(),v[:,:,0].min(),v[:,:,-1].min())
    assert boundary>0, f"bounds cross part: {boundary}"
    nx,ny,nz=v.shape;n=nx*ny*nz
    mask=v<0;base=mask[:-1,:-1,:-1];mixed=np.zeros_like(base)
    for ox,oy,oz in OFF[1:]: mixed|=mask[ox:nx-1+ox,oy:ny-1+oy,oz:nz-1+oz]!=base
    cells=np.argwhere(mixed)
    nodes=cells[:,None,:]+OFF[None,:,:]
    ni=(nodes[:,:,0]*ny+nodes[:,:,1])*nz+nodes[:,:,2]
    s=v.reshape(-1)[ni]<0
    allkeys=[]; dirs=[]
    for tt in TETS:
        tt=np.array(tt); nd=ni[:,tt]; coords=nodes[:,tt,:]
        case=s[:,tt].astype(np.int32)@np.array([1,2,4,8])
        for c in range(1,15):
            rows=np.flatnonzero(case==c)
            if not len(rows): continue
            ins=[i for i in range(4) if (c>>i)&1];outs=[i for i in range(4) if not (c>>i)&1]
            rr=nd[rows]
            def e(i,j):
                a,b=rr[:,i],rr[:,j]
                return np.minimum(a,b)*n+np.maximum(a,b)
            if len(ins)==1: poly=[e(ins[0],j) for j in outs]
            elif len(outs)==1: poly=[e(i,outs[0]) for i in ins]
            else:
                a,b=ins;q,r=outs
                poly=[e(a,q),e(a,r),e(b,r),e(b,q)]
            direction=coords[rows][:,outs,:].mean(1)-coords[rows][:,ins,:].mean(1)
            for tri in ([poly] if len(poly)==3 else [poly[:3],[poly[0],poly[2],poly[3]]]):
                allkeys.append(np.stack(tri,axis=-1));dirs.append(direction)
    keys,idx=np.unique(np.concatenate(allkeys).reshape(-1),return_inverse=True)
    lo,hi=keys//n,keys%n
    def point(ii):
        return np.stack((axes[0][ii//(ny*nz)],axes[1][ii//nz%ny],axes[2][ii%nz]),axis=-1)
    w=v.reshape(-1)
    t=w[lo]/(w[lo]-w[hi])
    verts=(point(lo)+(point(hi)-point(lo))*t[:,None]).astype(np.float32)
    faces=idx.reshape(-1,3)
    cross=np.cross(verts[faces[:,1]]-verts[faces[:,0]],verts[faces[:,2]]-verts[faces[:,0]])
    flip=np.einsum("ij,ij->i",cross,np.concatenate(dirs))<0
    faces[flip]=faces[flip][:,[0,2,1]]
    # Quantized STL dedup validates actual stored precision.
    verts,remap=np.unique(verts,axis=0,return_inverse=True)
    return verts,remap[faces]
def check(v,f):
    edges=np.concatenate((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]))
    ordered=np.sort(edges,axis=1); ue,counts=np.unique(ordered,axis=0,return_counts=True)
    balance=np.bincount(np.unique(ordered,axis=0,return_inverse=True)[1],weights=np.where(edges[:,0]<edges[:,1],1,-1))
    cross=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    areas=np.linalg.norm(cross,axis=1)
    vol=float(np.einsum("ij,ij->i",v[f[:,0]].astype(float),np.cross(v[f[:,1]].astype(float),v[f[:,2]].astype(float))).sum()/6)
    parent=np.arange(len(v),dtype=np.int32)
    def root(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]];a=parent[a]
        return a
    for a,b in ue:
        ar,br=root(a),root(b)
        if ar!=br:parent[br]=ar
    cc=len({int(root(i)) for i in range(len(v))})
    report=dict(vertices=len(v),triangles=len(f),bounds_mm=np.round(np.ptp(v,axis=0).astype(float),2).tolist(),mins_mm=np.round(v.min(axis=0).astype(float),2).tolist(),maxs_mm=np.round(v.max(axis=0).astype(float),2).tolist(),connected_components=cc,boundary_edges=int(np.count_nonzero(counts==1)),nonmanifold_edges=int(np.count_nonzero(counts!=2)),inconsistent_winding_edges=int(np.count_nonzero(balance)),degenerate_triangles=int(np.count_nonzero(areas<1e-8)),enclosed_volume_cm3=round(vol/1000,3))
    report["watertight"]=report["nonmanifold_edges"]==0 and report["inconsistent_winding_edges"]==0 and report["degenerate_triangles"]==0 and vol>0
    if not report["watertight"] or cc!=1: raise ValueError(report)
    return report
def write_stl(path,v,f):
    tri=v[f]
    n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]
    data=np.zeros(len(f),dtype=[("normal","<f4",(3,)),("points","<f4",(3,3)),("attribute","<u2")])
    data["normal"]=n;data["points"]=tri
    with path.open("wb") as s:
        s.write(b"DeepHuman Arcade Grip v0.2 - non-operational form model, mm".ljust(80,b" "))
        s.write(struct.pack("<I",len(f)));s.write(data.tobytes())
    assert path.stat().st_size==84+50*len(f)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=Path(__file__).resolve().parents[1]/"stl")
    parser.add_argument("--part",nargs="*",help="Optional part IDs to generate")
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    report_path=args.out/"mesh_validation.json"
    records=json.loads(report_path.read_text()) if report_path.exists() and args.part else {}
    for p in PARTS:
        if args.part and p["id"] not in args.part:continue
        filename=p["id"]+"_"+p["name"]+"_v0.2.stl"
        print("Meshing",filename,flush=True)
        vv,ff=mesh(p["field"],p["bounds"],p["step"])
        record=check(vv,ff);write_stl(args.out/filename,vv,ff)
        records[filename]={**record,"id":p["id"],"label":p["label"],"color_rgb":p["color"],"exploded_offset_mm":p["explode"],"grid_mm":p["step"]}
        print(record,flush=True)
        report_path.write_text(json.dumps(records,indent=2)+"\n")
    # Shared assembly coordinates are kept; slicers should place parts on the build plate.
if __name__=="__main__":main()
