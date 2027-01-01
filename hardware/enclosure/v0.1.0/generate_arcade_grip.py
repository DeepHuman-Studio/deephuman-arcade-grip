#!/usr/bin/env python3
"""DeepHuman Arcade Grip concept mesh generator (mm). Requires numpy.

A non-operational ergonomic form study for a phone-based video game controller.
No working trigger mechanism, electronic hardware, retention, or fastening design.
Produces closed triangle meshes using a signed-distance field and a marching-
tetrahedra isosurface. Intended for visual/fit prototyping only.
"""
import argparse, json, math, struct
from collections import Counter
from pathlib import Path
import numpy as np

# Nominal uncased phone (Apple's iPhone 17 Pro Max tech specs)
PHONE=(163.4,78.0,8.75)
CLEARANCE=1.0 # per XY side; provisional only
POCKET=(PHONE[0]+2*CLEARANCE,PHONE[1]+2*CLEARANCE)
STEP=1.15 # mm; approximate tessellation resolution

def rounded_box(x,y,z,c,h,r):
    a=np.abs(x-c[0])-(h[0]-r)
    b=np.abs(y-c[1])-(h[1]-r)
    d=np.abs(z-c[2])-(h[2]-r)
    return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2+np.maximum(d,0)**2)+np.minimum(np.maximum(np.maximum(a,b),d),0)-r

def rounded_prism(x,y,z,c,h,r):
    a=np.abs(x-c[0])-(h[0]-r); b=np.abs(y-c[1])-(h[1]-r)
    flat=np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)+np.minimum(np.maximum(a,b),0)-r
    return np.maximum(flat,np.abs(z-c[2])-h[2])

def smooth_min(a,b,k):
    h=np.maximum(k-np.abs(a-b),0)/k
    return np.minimum(a,b)-h*h*k*.25

def grip(x,y,z):
    # Swept, angled rounded rectangular grip. Screen faces +Z, front points +X.
    vx, vz=.235, math.sqrt(1-.235**2)
    dx,dz=x-34,z-65
    xx=vz*dx-vx*dz
    zz=vx*dx+vz*dz
    # Taper toward the body in the longitudinal direction.
    r=8.5
    hx=21.5-2.0*np.clip((zz+55)/110,0,1)
    hy=19.5-2.0*np.clip((zz+55)/110,0,1)
    a=np.abs(xx)-(hx-r); b=np.abs(y)-(hy-r); d=np.abs(zz)-(57-r)
    return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2+np.maximum(d,0)**2)+np.minimum(np.maximum(np.maximum(a,b),d),0)-r

def controller_field(x,y,z):
    # Rounded deck, integrated solid nose, sculpted handle.
    deck=rounded_box(x,y,z,(99,0,124),(99,46,15),11)
    main=smooth_min(deck,grip(x,y,z),8)
    # Large rounded opening and fixed cosmetic paddle, both integral to mockup.
    guard=rounded_box(x,y,z,(79,0,102),(34,11,34),10)
    inner=rounded_box(x,y,z,(79,0,100),(25,24,24),6)
    guard=np.maximum(guard,-inner)
    main=smooth_min(main,guard,5)
    # Fixed, non-operational finger pad for evaluating reach only.
    theta=-.24
    dx,dz=x-60,z-110
    tx=math.cos(theta)*dx-math.sin(theta)*dz
    tz=math.sin(theta)*dx+math.cos(theta)*dz
    paddle=rounded_box(tx,y,tz,(0,0,0),(7.5,8,19),6)
    main=smooth_min(main,paddle,2)
    # Top well for a nominal bare phone. Concept only, no retention latch.
    well=rounded_prism(x,y,z,(96,0,149),(POCKET[0]/2,POCKET[1]/2,20),8)
    main=np.maximum(main,-well)
    # Wide open underside camera region near far end. Exact camera/optical envelope TBD.
    cam=rounded_box(x,y,z,(156,0,124),(23,33,26),8)
    main=np.maximum(main,-cam)
    # Rear cable/connector access, not an actual port or fixing.
    access=rounded_box(x,y,z,(8,0,140),(19,12,10),4)
    main=np.maximum(main,-access)
    # shallow thumb reliefs for lifting a dummy phone out
    for side in (-1,1):
        scallop=rounded_box(x,y,z,(52,side*46,140),(18,9,10),8)
        main=np.maximum(main,-scallop)
    return main

def phone_field(x,y,z):
    # Simple smooth fit gauge: no camera bump, no button geometry.
    return rounded_prism(x,y,z,(PHONE[0]/2,0,PHONE[2]/2),(PHONE[0]/2,PHONE[1]/2,PHONE[2]/2),10)

OFF=np.array([(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)],dtype=np.int32)
TETS=((0,1,2,6),(0,2,3,6),(0,3,7,6),(0,7,4,6),(0,4,5,6),(0,5,1,6))
def mesh(field,bounds,step):
    axes=[np.arange(a,b+step,step,dtype=np.float32) for a,b in bounds]
    x,y,z=np.ix_(*axes)
    vals=np.asarray(field(x,y,z),dtype=np.float32)
    # No exact-zero samples: prevents degenerate vertices.
    tiny=np.abs(vals)<0.025
    vals[tiny]=np.where(vals[tiny]<0,-0.025,0.025)
    # All polygons inside padded field.
    assert min(vals[0].min(),vals[-1].min(),vals[:,0].min(),vals[:,-1].min(),vals[:,:,0].min(),vals[:,:,-1].min())>0
    nx,ny,nz=vals.shape
    mask=vals<0
    base=mask[:-1,:-1,:-1].copy()
    mixed=np.zeros_like(base)
    for ox,oy,oz in OFF[1:]:
        mixed |= mask[ox:nx-1+ox,oy:ny-1+oy,oz:nz-1+oz] != base
    active=np.argwhere(mixed)
    verts=[]; faces=[]; edge_vertex={}
    def point(g1,g2,v1,v2):
        a,b=tuple(g1),tuple(g2)
        key=(a,b) if a<b else (b,a)
        if key in edge_vertex:return edge_vertex[key]
        p=np.array([axes[i][a[i]] for i in range(3)],dtype=np.float64)
        q=np.array([axes[i][b[i]] for i in range(3)],dtype=np.float64)
        t=float(v1)/(float(v1)-float(v2))
        idx=len(verts); verts.append(p+t*(q-p)); edge_vertex[key]=idx
        return idx
    for cell in active:
        g=cell+OFF
        vv=vals[g[:,0],g[:,1],g[:,2]]
        for tt in TETS:
            ins=[i for i in tt if vv[i]<0]; outs=[i for i in tt if vv[i]>0]
            if not ins or not outs:continue
            def ep(a,b):return point(g[a],g[b],vv[a],vv[b])
            if len(ins)==1:
                poly=[ep(ins[0],b) for b in outs]
            elif len(outs)==1:
                poly=[ep(a,outs[0]) for a in ins]
            else:
                a,b=ins;c,d=outs
                poly=[ep(a,c),ep(a,d),ep(b,d),ep(b,c)]
            direction=g[outs].mean(axis=0)-g[ins].mean(axis=0)
            for tri in ([poly] if len(poly)==3 else [poly[:3],[poly[0],poly[2],poly[3]]]):
                u,v,w=[verts[i] for i in tri]
                n=np.cross(v-u,w-u)
                if np.dot(n,direction)<0: tri=[tri[0],tri[2],tri[1]]
                faces.append(tri)
    v=np.array(verts); f=np.array(faces,dtype=np.int32)
    # Translate mesh minimum Z to zero for slicer import.
    v[:,2]-=v[:,2].min()
    return v,f

def validation(v,f):
    edges=Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)))
    # Oriented half-edge balance catches winding inconsistency.
    balance=Counter((int(a),int(b)) for face in f for a,b in zip(face,np.roll(face,-1)))
    boundary=sum(n==1 for n in edges.values())
    nonmanifold=sum(n!=2 for n in edges.values())
    bad_winding=sum(balance[(a,b)]!=balance[(b,a)] for a,b in edges)
    cross=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    deg=int(np.count_nonzero(np.linalg.norm(cross,axis=1)<1e-9))
    vol=float(np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum()/6)
    parent=list(range(len(v)))
    def root(a):
        while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
        return a
    for a,b in edges:
        a,b=root(a),root(b)
        if a!=b: parent[b]=a
    cc=len({root(i) for i in range(len(v))})
    report=dict(vertices=len(v),triangles=len(f),bounds_mm=[round(float(t),2) for t in (v.max(0)-v.min(0))],
        connected_components=cc,boundary_edges=boundary,nonmanifold_edges=nonmanifold,inconsistent_winding_edges=bad_winding,degenerate_triangles=deg,
        enclosed_volume_cm3=round(vol/1000,2),watertight=not nonmanifold and not bad_winding and not deg)
    if vol<=0 or cc!=1 or not report['watertight']:raise ValueError(report)
    return report

def save_stl(p,v,f):
    triangles=v[f]
    n=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0])
    n/=np.linalg.norm(n,axis=1)[:,None]
    data=np.zeros(len(f),dtype=[('normal','<f4',(3,)),('points','<f4',(3,3)),('attribute','<u2')])
    data['normal']=n;data['points']=triangles
    with open(p,'wb') as out:
        out.write(b'DeepHuman Arcade Grip - non-operational concept, millimetres'.ljust(80,b' '))
        out.write(struct.pack('<I',len(f)));out.write(data.tobytes())
    assert p.stat().st_size==84+50*len(f)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=Path(__file__).parent)
    parser.add_argument('--step',type=float,default=STEP)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    records={}
    for name,field,bounds in [('Arcade_Grip_Concept_v0.1.stl',controller_field,[(-10,210),(-55,55),(-8,155)]),('iPhone_17_Pro_Max_Fit_Gauge.stl',phone_field,[(-7,171),(-46,46),(-7,17)])]:
        v,f=mesh(field,bounds,args.step); report=validation(v,f);save_stl(args.out/name,v,f)
        records[name]=report
        print(name,report,flush=True)
    (args.out/'mesh_validation.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':main()
