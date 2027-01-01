from final2 import *
import json, sys
OUTDIR=sys.argv[1]
def svgpath(g):
    d=''
    for p in getattr(g,'geoms',[g]):
        for ring in [p.exterior]+list(p.interiors):
            c=np.array(ring.coords); d+='M'+' L'.join(f'{x:.3f},{-y:.3f}' for x,y in c)+' Z '
    return d
def write(name,s,p,title):
    lv,fl,px,mg=design(s,2,pats[p],True)
    # one entry per separate cut-out; drop clipped scraps; light simplification (teeth kept to 0.01 mm)
    pieces=[]
    for g in lv:
        for q in getattr(g,'geoms',[g]):
            if q.area>=AMIN: pieces.append(q.simplify(0.01).buffer(0))
    lv=pieces
    fl=[g.simplify(0.05).buffer(0) for g in fl]
    open_=(sum(g.area for g in lv)+sum(g.area for g in fl))/WIN.area
    W_=160; vb=f'-80 -72 {W_} 82'
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_}mm" height="82mm" viewBox="{vb}">',
      f'<title>{title}</title>',
      '<rect x="-80" y="-72" width="160" height="82" fill="#ffffff"/>',
      '<rect x="-72.6" y="-66.26" width="145.2" height="60.69" fill="#1a1a1a"/>',
      ''.join(f'<path d="{svgpath(g)}" fill="#3f9b45" fill-rule="evenodd"/>' for g in fl),
      ''.join(f'<path d="{svgpath(g)}" fill="#5fd068" fill-rule="evenodd"/>' for g in lv),
      '<rect x="-71.6" y="-64.42" width="142.6" height="54.54" fill="none" stroke="#e53935" stroke-width="0.25" stroke-dasharray="1.5,1"/>',
      '<rect x="-70.4" y="-62.1" width="140.8" height="51.1" fill="none" stroke="#29b6f6" stroke-width="0.2" stroke-dasharray="0.6,0.6"/>',
      f'<text x="-72.6" y="-68" font-family="Arial" font-size="3">{title}: {len(lv)} leaf cells, {len(fl)} filler cells, rib 2.2 mm, {open_:.0%} open</text>',
      '<text x="-72.6" y="3.5" font-family="Arial" font-size="2.4">True scale (mm). Black = skirt face (145.2 x 60.7). Light green = leaf cut-outs, darker green = filler cut-outs (both show the backing panel).</text>',
      '<text x="-72.6" y="7" font-family="Arial" font-size="2.4" fill="#29b6f6">Blue dashed = cut window (same margins as the stock hex skirt).</text>',
      '<text x="20" y="7" font-family="Arial" font-size="2.4" fill="#e53935">Red dashed = backing panel.</text>',
      '</svg>']
    open(f'{OUTDIR}/{name}.svg','w').write('\n'.join(parts))
    json.dump({'title':title,'window':list(WIN.bounds),'rib':RIB,'size':s,'pattern':p,'pitch':px,
               'leaves':[list(map(list,np.array(g.exterior.coords).round(4))) for g in lv],
               'fillers':[list(map(list,np.array(g.exterior.coords).round(4))) for g in fl]},open(f'{OUTDIR}/{name}.json','w'))
    print(name,len(lv),len(fl),round(open_,3),'pitch',round(px,2),'mingap',round(mg,3))
write('leaf-lattice-a',34,'alt by row','Option A: 34 mm serrated leaves (teeth 2.0 mm pitch, 0.7 mm deep), top row inverted')
