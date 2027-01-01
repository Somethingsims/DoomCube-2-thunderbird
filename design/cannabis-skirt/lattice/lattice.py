import numpy as np, itertools, json, sys
from shapely.geometry import box, Point, LineString
from shapely.ops import unary_union
from shapely import affinity
from leafmodel import build, S, hub
from shapely.geometry import Point
import os
RIB=2.2
_w=[float(x) for x in os.environ.get('SKIRT_WIN','-70.4,11.0,70.4,62.1').split(',')]
WIN=box(*_w); VC=(_w[1]+_w[3])/2
TOOTH_PITCH=2.0; TOOTH_DEPTH=0.7; MIN_SOLID=1.0   # mm
_cache={}
def leaf_base(size):
    if size not in _cache:
        smooth,stl,_=build(shrink=(TOOTH_DEPTH/2/size if TOOTH_PITCH>0 else 0))
        sm=affinity.scale(smooth,size,size,origin=(0,0))
        fillin=sm.buffer(MIN_SOLID/2).buffer(-MIN_SOLID/2).difference(sm)   # slivers between leaflets too thin to print
        if TOOTH_PITCH>0:
            t,_,_=build(TOOTH_PITCH/size,TOOTH_DEPTH/size,shrink=TOOTH_DEPTH/2/size); t=affinity.scale(t,size,size,origin=(0,0))
        else: t=sm
        t=unary_union([t,fillin]).buffer(0)
        _cache[size]=(t, stl)
    return _cache[size]
def leaf_shape(size, rot, cx, cy, stem_w=1.2):
    g,stemline=leaf_base(size)
    st=affinity.scale(stemline,size,size,origin=(0,0)).buffer(stem_w/2,cap_style=2)
    g=unary_union([g,st])
    # recentre on bbox centre of leaf body
    g=affinity.translate(g,-0.0,-0.0)
    g=affinity.rotate(g,rot,origin=(0,0))
    return affinity.translate(g,cx,cy)
def layout(size, rows, rot_pattern, stagger, tweak=0):
    """rows: number of rows; leaves placed on rows centred in window; horizontal pitch found by bisection so min gap = RIB"""
    H=WIN.bounds[3]-WIN.bounds[1]
    vs=[VC+(i-(rows-1)/2)*(H/rows) for i in range(rows)]
    def make(px, py_scale=1.0):
        L=[]
        for r,v in enumerate(vs):
            off=(px/2 if (stagger and r%2) else 0)
            for k in range(-8,9):
                u=k*px+off
                rot=rot_pattern(r,k)
                g=leaf_shape(size,rot,u,VC+(v-VC)*py_scale)
                if g.intersects(WIN.buffer(-1)) : L.append(g)
        return L
    def mingap(L):
        m=1e9
        for a,b in itertools.combinations(L,2):
            if a.distance(b)<m: m=a.distance(b)
        return m
    # vertical: scale row spacing until row gap ok; horizontal: bisection on px
    lo,hi=size*0.2,size*1.6
    for _ in range(18):
        px=(lo+hi)/2
        L=make(px)
        if mingap(L)>=RIB: hi=px
        else: lo=px
    L=make(hi)
    return L, hi, mingap(L)
def cells(L, mode='outline', rf=1.0, amin=8.0):
    leaves=[g.intersection(WIN) for g in L]
    leaves=[g for g in leaves if not g.is_empty]
    U=unary_union(L)
    if mode=='envelope':
        env=U.buffer(3.0).buffer(-3.0)   # fill notches between leaflets: they stay solid
        free=WIN.difference(env.buffer(RIB))
    else:
        free=WIN.difference(U.buffer(RIB))
    free=free.buffer(-rf).buffer(rf)   # filler cells: no part thinner than 2*rf, corners radius rf
    fill=[p for p in getattr(free,'geoms',[free]) if p.area>=amin]
    return leaves, fill
