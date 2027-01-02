#!/usr/bin/env python3
"""Regression checks for the inert form model, not optical calibration or load testing."""
import argparse
import json
from pathlib import Path
import numpy as np
import build_v2_base as base
import build_v22 as new

ROOT = Path(__file__).resolve().parents[1]
# Lens-front centre estimates, from the bounds of the raised lens clusters
# (vertices within 0.45 mm of the frontmost camera plane) in the aligned
# Satyr references. Coordinates only; no third-party mesh is distributed.
LENS_CENTRES = {
    '17': [(141.042, -22.017, 134.551), (158.759, -22.018, 134.551)],
    '17-pro': [(139.255, -21.541, 133.570), (158.503, -21.541, 133.570),
               (148.878, -3.563, 133.570)],
    '17-pro-max': [(152.674, -24.603, 133.566), (171.922, -24.603, 133.566),
                   (162.299, -6.624, 133.566)],
}
ANGLES = (0, 5, 10, 15, 20, 25, 30, 45, 60)
THRESHOLD = -0.10

def old_lower(x,y,z):
    # Exact V2.1 baseline (its window stops at z=87).
    return base.sub(base.lower(x,y,z),new.window(x,y,z,124.5,187.7,-39.5,39.5))

def parts(model, lower):
    for p in base.PARTS:
        if p['id']=='10':
            continue
        f = (lower if p['id']=='01' else
             (lambda x,y,z: new.cradle(x,y,z,model)) if p['id']=='02' else
             p['field'])
        yield f, np.array(p['bounds'])

def blocked(model, lower, x, y, z):
    """Sample all assembly fields, skipping points outside padded part bounds."""
    x,y,z=np.broadcast_arrays(x,y,z)
    shape=x.shape
    x=x.reshape(-1);y=y.reshape(-1);z=z.reshape(-1)
    hits=np.zeros(len(x),dtype=bool)
    for f,b in parts(model,lower):
        eligible=(~hits)&(x>=b[0,0])&(x<=b[0,1])&(y>=b[1,0])&(y<=b[1,1])&(z>=b[2,0])&(z<=b[2,1])
        ids=np.flatnonzero(eligible)
        for start in range(0,len(ids),150000):
            i=ids[start:start+150000]
            hits[i]=f(x[i],y[i],z[i])<THRESHOLD
    return hits.reshape(shape)

def loop_witness(lower):
    # Four continuous sections make a closed path in the y=0 region:
    # front strut, original rear root, bottom bridge and upper deck.
    z=np.arange(72,116.01,.25)
    y=np.arange(-4,4.01,.5)
    dx=np.arange(-1.5,1.51,.25)
    centre=93+24*(1-.010*np.clip(105-z,0,40))
    fields={
        'front_strut':lower(centre[:,None,None]+dx[None,:,None],y[None,None,:],z[:,None,None]),
        'rear_root':lower(np.arange(71.75,72.26,.25)[:,None,None],y[None,:,None],np.arange(69,117.01,.25)[None,None,:]),
        'bottom_bridge':lower(np.arange(72,109.01,.25)[:,None],y[None,:],69),
        'upper_deck':lower(np.arange(72,117.01,.25)[:,None],y[None,:],117),
    }
    # The front path joins the bottom bridge via this short transition.
    z2=np.arange(69,72.01,.25)
    c2=93+24*(1-.010*np.clip(105-z2,0,40))
    fields['front_bottom_transition']=lower(c2[:,None,None]+np.arange(-.5,.51,.25)[None,:,None],y[None,None,:],z2[:,None,None])
    z3=np.arange(116,117.01,.25)
    fields['front_deck_transition']=lower(117+np.arange(-.5,.51,.25)[None,:,None],y[None,None,:],z3[:,None,None])
    result={k:{'samples':int(v.size),'max_field_mm':round(float(v.max()),4),'all_solid':bool((v<THRESHOLD).all())} for k,v in fields.items()}
    opening=lower(np.arange(82,104,.5)[:,None],0,np.arange(84,101,.5)[None,:])
    result['open_interior']={'samples':int(opening.size),'all_open':bool((opening>.1).all())}
    return result

def window_projection(model,lower):
    a,b,c,d=new.MODELS[model]['camera']
    x,y=np.meshgrid(np.arange(a+.25,b,.5),np.arange(c+.25,d,.5),indexing='ij')
    q=new.window(x,y,124,*new.MODELS[model]['camera'])<-.10
    x=x[q];y=y[q]
    z=np.arange(59,138,.5)
    hits=blocked(model,lower,x[:,None],y[:,None],z[None,:]).any(axis=1)
    return {'columns':len(x),'blocked_columns':int(hits.sum())}

def lens_rays(model,lower):
    az=np.radians(np.arange(0,360,5))
    azimuth,angle=np.meshgrid(az,np.radians(ANGLES))
    result=[]
    for c in LENS_CENTRES[model]:
        z=np.arange(c[2]-.1,59,-.25)
        distance=(c[2]-z)*np.tan(angle[:,:,None])
        x=c[0]+np.cos(azimuth[:,:,None])*distance
        y=c[1]+np.sin(azimuth[:,:,None])*distance
        hits=blocked(model,lower,x,y,z[None,None,:]).any(axis=-1)
        result.append({'centre_mm':c,'blocked_directions_by_half_angle_deg':{str(a):int(n) for a,n in zip(ANGLES,hits.sum(axis=-1))}})
    return result

def private_projection(model,lower,reference_dir):
    from import_phones import read_stl
    v=read_stl(reference_dir/f'iphone-{model}-aligned-reference.stl')['points'].reshape(-1,3)
    v=np.unique(v,axis=0)
    v=v[v[:,2]<137.8]
    z=np.arange(59,138,.5)
    n=0
    for start in range(0,len(v),512):
        q=v[start:start+512]; hit=blocked(model,lower,q[:,0,None],q[:,1,None],z[None,:])
        n+=int((hit&(z[None,:]<q[:,2,None])).any(axis=-1).sum())
    return {'unique_camera_surface_vertices':len(v),'blocked_normal_columns':n}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--references',type=Path,help='Optional locally aligned private STL models')
    ap.add_argument('--out',type=Path,default=ROOT/'stl'/'clearance_validation.json')
    args=ap.parse_args()
    old_witness=loop_witness(old_lower); witness=loop_witness(new.lower)
    assert not old_witness['front_strut']['all_solid'], old_witness
    assert all(v.get('all_solid',v.get('all_open',False)) for v in witness.values()),witness
    models={}
    for m in new.MODELS:
        before=window_projection(m,old_lower);after=window_projection(m,new.lower)
        old_rays=lens_rays(m,old_lower);rays=lens_rays(m,new.lower)
        assert after['blocked_columns']==0,(m,after)
        assert all(not c['blocked_directions_by_half_angle_deg'][str(a)] for c in rays for a in ANGLES if a<=25),(m,rays)
        r={'v2_1_window_projection':before,'v2_2_window_projection':after,'v2_1_lens_centre_rays':old_rays,'v2_2_lens_centre_rays':rays}
        if args.references:
            r['v2_1_camera_reference_normal_projection']=private_projection(m,old_lower,args.references)
            r['v2_2_camera_reference_normal_projection']=private_projection(m,new.lower,args.references)
            assert r['v2_2_camera_reference_normal_projection']['blocked_normal_columns']==0,r
        models[m]=r
        print(m,json.dumps(r),flush=True)
    result={'method':'Sample analytic assembly fields: solid when field < -0.10 mm. Opening projection samples the rounded V2.1 cradle-window interior at 0.5 mm XY and Z pitch; lens-centre rays every 5 degrees azimuth at listed half-angles with 0.25 mm longitudinal/Z pitch. Loop witness tests continuous sampled front/rear/bridge/deck sections and a free interior. Not a continuous collision, camera FOV, lens calibration, retention, strength or print test. Lens centres are geometric estimates from Satyr reference models, not principal points. Larger-angle obstructions are reported, not ignored.', 'v2_1_loop':old_witness,'v2_2_loop':witness,'models':models}
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print('Clearance regression passed',flush=True)
if __name__=='__main__':main()
