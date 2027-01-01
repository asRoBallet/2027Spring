"""Recreate the 44 donor-dependent arrays from four LEMO STLs and the LEMO URDF.
No live robot, downloads, external assets, archived hulls, or simulation required.
"""
import hashlib, json, re
from xml.etree import ElementTree as ET
import numpy as np

PINS = {'arm_link6.STL': 'e0fa3550a433a40755c4a8c8f2e9a8b369052b7ab8836f5c44c36554a90a4422', 'gripper_finger_left_link.STL': 'f0bfdd48fc91b37f3156b290fc5947ff54cd3e09a47c568ccc2bd53c984b916e', 'gripper_finger_rIght_link.STL': '7ae5bb8843726cab85befab71ef456f26d437ee313427fd193f25857b590cf27', 'camera_link.STL': 'c04e9aaf955d61700974c3b1c93f1c3bedce24233af4107f4bcb710321636063', 'LEMO.urdf': '000ffb43454b9be35c7cae550413603cc88c213f50ad6d0f97568e56e5ac733e'}
# World registration for export and inverse registration for the original fixture.
FRAMES = {
  "L": {
    "world": [
      [
        0.9261599372172169,
        0.3497140063338673,
        0.14116615907404206
      ],
      [
        -0.2173120359200241,
        0.18895295986938054,
        0.9576388974978489
      ],
      [
        0.3082259718746882,
        -0.9176038866147621,
        0.2509977241557936
      ]
    ],
    "origin": [
      0.28851632406826855,
      0.1736431339419452,
      0.7669854970610478
    ],
    "inverse": [
      [
        0.9224738058585347,
        -0.22144134931891535,
        0.31623694647635475
      ],
      [
        0.36048410965510636,
        0.2008851736231002,
        -0.9108766951155256
      ],
      [
        0.1381784505305947,
        0.9542582857016413,
        0.2651373983027083
      ]
    ],
    "offset": [
      0.2809887962308822,
      0.16505377168629182,
      0.7719515901294213
    ]
  },
  "R": {
    "world": [
      [
        0.971976712339863,
        -0.13505328508627987,
        0.1924107087882455
      ],
      [
        0.22460054630342205,
        0.2918932646677459,
        -0.9297058226352083
      ],
      [
        0.06939643556549119,
        0.9468679592366661,
        0.3140464973563555
      ]
    ],
    "origin": [
      0.26499294093671344,
      -0.18168654632482614,
      0.6885585503082448
    ],
    "inverse": [
      [
        0.9710870596610541,
        0.22354916264733402,
        0.0837597423499147
      ],
      [
        -0.1461947075455953,
        0.2795098397088846,
        0.9489474995970912
      ],
      [
        0.18872474677292891,
        -0.9337558681933888,
        0.304110092844523
      ]
    ],
    "offset": [
      0.2583989353486491,
      -0.1892174577702162,
      0.6886154552652307
    ]
  }
}

def partition(t,axis,edge):
 # Cut triangles by a plane. Complete triangles go into one side.
 masks=t[:,:,axis]<edge;out=[]
 for inside in [masks,~masks]:
  batches=[t[inside.all(1)]]
  for n in [1,2]:
   take=inside.sum(1)==n
   if not take.any():continue
   p=t[take];idx=np.argmax(inside[take] if n==1 else ~inside[take],axis=1)
   a,b,c=(p[np.arange(len(p)),(idx+i)%3] for i in range(3))
   def cut(x):return a+(x-a)*((edge-a[:,axis])/(x-a)[:,axis])[:,None]
   u,w=cut(b),cut(c)
   batches.append(np.stack([a,u,w] if n==1 else [b,c,w],axis=1))
   if n==2:batches.append(np.stack([b,w,u],axis=1))
  out.append(np.concatenate(batches))
 return out


def fingers(t):
    """Course cut planes. Preserve order and double precision through clipping."""
    parts=[]
    for h in [.0829,.0844,.0866,.0885,.0905,.0975]:
        r,t=partition(t,0,h)
        if h<.091:parts.extend(partition(r,2,0.))
        else:parts.append(r)
    parts.append(t)
    for p in parts:
        if len(p):
            yield np.unique(p.reshape(-1,3),axis=0)

def triangles(buf):
    return np.frombuffer(buf, dtype=[('v','<12f'),('tag','<u2')],offset=84)['v'][:,3:].astype(float).reshape(-1,3,3)

def vals(s):
    return np.fromstring(s,sep=' ')

def transform(v,m):
    # The original BLAS evaluated the dot product in this order with two
    # binary64 fused operations. On 3.12 and earlier, use exact rationals.
    try:
        from math import fma
    except ImportError:
        from fractions import Fraction
        def fma(a,b,c):
            return float(Fraction(a)*Fraction(b)+Fraction(c))
    return np.array([[fma(z,c,fma(y,b,x*a)) for a,b,c in m] for x,y,z in v.tolist()])


def camera_world(t,j,pose):
    # The pinned URDF supplies fixed yaw, zero pitch/roll and an identity
    # visual transform. Retain the original double-precision cosine.
    if j.get('rpy')!='0 0 -1.570796326794897':
        raise ValueError('unexpected camera joint')
    eps=-4.440892098500626e-16
    x,y,z=np.moveaxis(t,-1,0)
    t=np.stack((eps*x+y,-x+eps*y,z),axis=-1)+vals(j.get('xyz'))
    # Round to float32 in world space as in the original CAD export.
    return np.asarray(np.stack([t[...,0]*a+t[...,1]*b+t[...,2]*c for a,b,c in pose['world']],axis=-1)+pose['origin'],dtype=np.float32)


def build(files,selection=None,*,record=None):
    """Use precomputed row indices or regenerate them with SciPy.
    Row indices only select from the verified source geometries after slicing.
    """
    if selection is None:
        from scipy.spatial import ConvexHull
    def select(n,v):
        if selection is not None:
            return v[selection[n]]
        ix=ConvexHull(v).vertices
        if record is not None:
            record[n]=ix.tolist()
        return v[ix]

    for key,digest in PINS.items():
        if hashlib.sha256(files[key]).hexdigest()!=digest:
            raise ValueError('LEMO input mismatch: '+key)
    u=ET.fromstring(files['LEMO.urdf'])
    out={}
    for side in 'LR':
        for i,name in enumerate(('arm_link6','gripper_finger_left_link','gripper_finger_rIght_link')):
            target=side+'_'+name
            path=u.find(f'link[@name="{target}"]/collision/geometry/mesh').get('filename')
            t=triangles(files[path.rsplit('/',1)[1]])
            groups=[t.reshape(-1,3)]
            if i:
                j=next(j for j in u.findall('joint') if j.find('child').get('link')==target)
                groups=fingers(t+vals(j.find('origin').get('xyz')))
            for h,v in enumerate(groups):
                key=f'part{i}_{h}'
                out[side+'_'+key]=select(key,v)
        # The original CAD export rounded each point to float32 in *world* space.
        pose=FRAMES[side]
        visual=u.find(f'link[@name="{side}_camera_link"]/visual')
        origin=visual.find('origin')
        t=triangles(files['camera_link.STL'])
        if origin.get('rpy')!='0 0 0' or origin.get('xyz')!='0 0 0':
            raise ValueError('unexpected visual frame')
        j=u.find(f'joint[@name="{side}_camera_joint"]/origin')
        key=side+'_bracket3'
        if selection is not None:
            v=camera_world(t.reshape(-1,3)[selection[key]],j,pose)
        else:
            world=camera_world(t,j,pose)
            cross=np.cross(world[:,1]-world[:,0],world[:,2]-world[:,0])
            keep=np.linalg.norm(cross,axis=1)>1e-12
            src=np.flatnonzero(np.repeat(keep,3))
            unique,first=np.unique(world[keep].reshape(-1,3),axis=0,return_index=True)
            ix=ConvexHull(unique).vertices
            if record is not None:
                record[key]=src[first[ix]].tolist()
            v=unique[ix]
        a=transform(v-pose['offset'],pose['inverse'])
        if side=='L':
            # Original course camera adapter, 25 mm then +90 degrees about x.
            eps=2.220446049250313e-16
            a=transform(a+[0.,0.,.025],[[1.,0.,0.],[0.,eps,-1.],[0.,1.,eps]])
        out[key]=a
    if len(out)!=44:raise ValueError('unexpected hull count')
    return {name:' '.join(map(str,np.ravel(v))) for name,v in out.items()}

_PATTERN=re.compile(rb'(<mesh name="([LR]_(?:part[012]_\d+|bracket3))" vertex=")([^"]*)(")')
def strip_xml(raw):
    """Make a private test template without the 44 original arrays."""
    template,count=_PATTERN.subn(lambda m:m[1]+b'@LEMO@'+m[4],raw)
    if count!=44:raise ValueError('unexpected template')
    return template

def restore_xml(template,arrays,expected):
    """Fill placeholders and require a byte-identical match to the frozen XML."""
    seen=set()
    def fill(m):
        n=m[2].decode('ascii')
        if m[3]!=b'@LEMO@' or n in seen: raise ValueError('invalid template entry')
        seen.add(n)
        return m[1]+arrays[n].encode('ascii')+m[4]
    complete=_PATTERN.sub(fill,template)
    if len(seen)!=44 or seen!=set(arrays) or hashlib.sha256(complete).hexdigest()!=expected:
        raise ValueError('G1Z reconstructed XML checksum mismatch')
    return complete
