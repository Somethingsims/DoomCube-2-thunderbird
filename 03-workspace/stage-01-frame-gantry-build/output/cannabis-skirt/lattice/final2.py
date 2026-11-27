from lattice import *
import cv2
from scipy import ndimage as ndi
from shapely.geometry import Polygon
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
NECK=4.0; AMIN=15.0; RF=1.0; PX=0.05
x0,y0,x1,y1=WIN.bounds
W=int((x1-x0)/PX)+1; H=int((y1-y0)/PX)+1
def rast(geom):
    m=np.zeros((H,W),np.uint8)
    for p in getattr(geom,'geoms',[geom]):
        if p.is_empty: continue
        pts=((np.array(p.exterior.coords)-[x0,y0])/PX).round().astype(np.int32)
        cv2.fillPoly(m,[pts],1)
        for h in p.interiors:
            cv2.fillPoly(m,[((np.array(h.coords)-[x0,y0])/PX).round().astype(np.int32)],0)
    return m.astype(bool)
def vect(mask):
    cs,hier=cv2.findContours(mask.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=[]
    for i,c in enumerate(cs):
        if hier[0][i][3]!=-1 or len(c)<4: continue
        P=c[:,0,:]*PX+[x0,y0]
        g=Polygon(P).buffer(0)
        for j,h in enumerate(cs):
            if hier[0][j][3]==i and len(h)>=4: g=g.difference(Polygon(h[:,0,:]*PX+[x0,y0]).buffer(0))
        out.append(g.simplify(0.02))
    return out
def design(size,rows,pat,stagger):
    L,px,mg=layout(size,rows,pat,stagger)
    U=unary_union(L)
    free=WIN.difference(U.buffer(RIB)).buffer(-RF).buffer(RF)
    F=rast(free)
    dist=ndi.distance_transform_edt(F)*PX
    cores,n=ndi.label(dist>NECK/2)
    # nearest-core assignment for every free pixel
    d2,(iy,ix)=ndi.distance_transform_edt(cores==0,return_indices=True)
    lab=cores[iy,ix]*F
    # rib between different labels: pixel is solid if a different label lies within RIB/2
    r=int(round(RIB/2/PX))
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    mx=cv2.dilate(lab.astype(np.float32),k); mn=-cv2.dilate(-np.where(lab>0,lab,1e6).astype(np.float32),k)
    border=(mx!=lab)|(mn!=lab)
    cellmask=F&(lab>0)&~border
    fill=[]
    for g in vect(cellmask):
        g=g.buffer(-RF).buffer(RF)
        for p in getattr(g,'geoms',[g]):
            if p.area>=AMIN: fill.append(p)
    leaves=[g.intersection(WIN).buffer(0) for g in L]
    return [g for g in leaves if not g.is_empty], fill, px, mg
def draw(ax,leaves,fill,title=''):
    ax.add_patch(plt.Rectangle((-72.6,5.57),145.2,60.7,color='#1a1a1a'))
    for g in leaves+fill:
        for p in getattr(g,'geoms',[g]):
            ax.fill(*p.exterior.xy,color='#4caf50' if g in leaves else '#2e7d32')
            for h in p.interiors: ax.fill(*h.xy,color='#1a1a1a')
    ax.set_aspect('equal'); ax.set_xlim(-74,74); ax.set_ylim(4,68); ax.set_title(title,fontsize=9); ax.axis('off')
pats={'alt by row':lambda r,k:180*(r%2),'checker':lambda r,k:180*((r+k)%2)}
if __name__=='__main__':
    fig,axs=plt.subplots(2,1,figsize=(14,12))
    for ax,(s,p) in zip(axs,[(34,'alt by row'),(30,'checker')]):
        lv,fl,px,mg=design(s,2,pats[p],True)
        draw(ax,lv,fl,f'{s} mm {p}: {len(lv)} leaf pieces, {len(fl)} fillers, open {(sum(g.area for g in lv)+sum(g.area for g in fl))/WIN.area:.0%}')
    plt.tight_layout(); plt.savefig('final_cands.png',dpi=80)
