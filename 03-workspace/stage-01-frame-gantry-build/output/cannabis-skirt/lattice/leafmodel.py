import json, numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
L=json.load(open('canna-leaf-layout.json'))
P=np.array(L['poly']); S=np.array(L['stem'])
hub=S[np.argmin(np.linalg.norm(S,axis=1))]
def resample(P,step):
    Q=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    t=np.arange(0,d[-1],step); return np.c_[np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])]
R=resample(P,0.002); rad=np.linalg.norm(R-hub,axis=1); n=len(R)
# smooth radius to find leaflet tips (maxima) and notches (minima)
k=25; rs=np.convolve(np.r_[rad[-k:],rad,rad[:k]],np.ones(2*k+1)/(2*k+1),'same')[k:-k]
tips=[i for i in range(n) if rs[i]==max(rs[(i+j)%n] for j in range(-60,61)) and rad[i]>0.2]
# exact tip = max raw radius near smoothed max
tips=sorted(set(max(range(i-15,i+16),key=lambda j:rad[j%n])%n for i in tips))
notches=[]
for a,b in zip(tips,tips[1:]+[tips[0]+n]):
    seg=[j%n for j in range(a,b)]; notches.append(min(seg,key=lambda j:rad[j]))
stemline=LineString(S)
def leaflets():
    out=[]
    for ti,tip in enumerate(tips):
        a=notches[ti-1]; b=notches[ti]
        seg=[j%n for j in range(a, b+ (n if b<a else 0)+1)]
        seg=[j for j in seg if stemline.distance(Point(R[j]))>0.03 or np.linalg.norm(R[j]-hub)<0.03]
        T=R[tip]; ax=(T-hub)/np.linalg.norm(T-hub); Lg=np.linalg.norm(T-hub); nm=np.array([-ax[1],ax[0]])
        Q=R[seg]-hub; t=(Q@ax)/Lg; s=Q@nm
        st=np.linspace(0.04,0.96,24); up=[];lo=[];ok=[]
        for x in st:
            m=np.abs(t-x)<0.035
            sv=s[m]
            if m.sum()<4: ok.append(False); up.append(0); lo.append(0); continue
            # split into the two sides of the leaflet by the median
            med=np.median(sv); U=sv[sv>=med]; D=sv[sv<med]
            if len(U)<2 or len(D)<2: ok.append(False); up.append(0); lo.append(0); continue
            up.append((U.max()+np.percentile(U,30))/2); lo.append((D.min()+np.percentile(D,70))/2); ok.append(True)
        ok=np.array(ok); out.append(dict(tip=T,ax=ax,L=Lg,st=st[ok],up=np.array(up)[ok],lo=np.array(lo)[ok]))
    return out
LF=leaflets()
def _edge_teeth(E, C, pitch, depth, t0=0.30, lean=0.85):
    """E: edge points hub->tip, C: matching midline points. Returns serrated edge.
    Teeth lean toward the tip: slow rise over lean*pitch, sharp drop."""
    seg=np.linalg.norm(np.diff(E,axis=0),axis=1); s=np.r_[0,np.cumsum(seg)]; Ltot=s[-1]
    half=np.linalg.norm(E-C,axis=1)
    def at(sv):
        x=np.interp(sv,s,E[:,0]); y=np.interp(sv,s,E[:,1])
        k=min(max(np.searchsorted(s,sv),1),len(s)-1)
        tg=E[k]-E[k-1]; tg=tg/np.linalg.norm(tg); nm=np.array([-tg[1],tg[0]])
        out=np.array([x,y])-np.array([np.interp(sv,s,C[:,0]),np.interp(sv,s,C[:,1])])
        if nm@out<0: nm=-nm
        return np.array([x,y]),nm,np.interp(sv,s,half)
    pts=[E[k] for k in range(len(E)) if s[k]<t0*Ltot]
    sv=t0*Ltot
    while sv+pitch < Ltot*0.97:
        for frac,h in ((0.0,0.0),(lean,1.0)):
            p,nm,w=at(sv+frac*pitch); d=min(depth*min(1,(sv-t0*Ltot)/(0.12*Ltot)+0.3),0.7*w)
            pts.append(p+nm*h*d)
        sv+=pitch
    pts += [E[k] for k in range(len(E)) if s[k]>=sv]
    return np.array(pts)
def build(pitch=0.0, depth=0.0, shrink=0.0):
    """clean leaf in normalised units (max dim 1). pitch/depth >0 adds serrations (normalised units)."""
    polys=[]
    for f in LF:
        x=np.linspace(0,1,400)
        cc=np.polyfit(np.r_[0,f['st'],1],np.r_[0,(f['up']+f['lo'])/2,0],3)
        wc=np.polyfit(np.r_[f['st'],1],np.r_[(f['up']-f['lo'])/2,0],4)
        c=np.polyval(cc,x); w=np.clip(np.polyval(wc,x),0,None)
        w=w*np.clip((1-x)/0.10,0,1)**0.9
        w=w-np.minimum(shrink*np.clip(x/0.3,0,1),0.45*w)  # teeth add back what is taken off here
        w[0]=max(w[0],0.006); w[-1]=0
        nm=np.array([-f['ax'][1],f['ax'][0]])
        cen=hub+np.outer(x*f['L'],f['ax'])+np.outer(c,nm)
        A=cen+np.outer(w,nm); B=cen-np.outer(w,nm)
        if pitch>0:
            A=_edge_teeth(A,cen,pitch,depth); B=_edge_teeth(B,cen,pitch,depth)
        polys.append(Polygon(np.vstack([A,B[::-1]])).buffer(0))
    return unary_union(polys+[Point(hub).buffer(0.018)]), LineString(S), hub
if __name__=='__main__':
    print('tips',len(tips),'notches',len(notches))
    for f in LF: print('L %.3f maxw %.3f'%(f['L'],(f['wl']+f['wr']).max()))
