# usage: SKIRT_WIN=x0,y0,x1,y1 python export_win.py name outdir outer_u0 outer_u1 outer_v0 outer_v1 title
import sys, json, numpy as np
from final2 import *
name, outdir = sys.argv[1], sys.argv[2]
ou0, ou1, ov0, ov1 = map(float, sys.argv[3:7]); title = sys.argv[7]
lv, fl, px, mg = design(34, 2, pats['alt by row'], True)
pieces = []
for g in lv:
    for q in getattr(g, 'geoms', [g]):
        if q.area >= AMIN: pieces.append(q.simplify(0.01).buffer(0))
fl = [g.simplify(0.05).buffer(0) for g in fl]
U_ = unary_union(pieces)
gap_fl = min([f.distance(U_) for f in fl] + [9])
open_ = (sum(g.area for g in pieces) + sum(g.area for g in fl)) / WIN.area
def path(g):
    c = np.array(g.exterior.coords); return 'M' + ' L'.join(f'{x:.3f},{-y:.3f}' for x, y in c) + ' Z'
W_ = ou1 - ou0 + 16; H_ = ov1 - ov0 + 24
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_:.1f}mm" height="{H_:.1f}mm" viewBox="{ou0-8:.1f} {-ov1-10:.1f} {W_:.1f} {H_:.1f}">',
       f'<title>{title}</title>', f'<rect x="{ou0-8:.1f}" y="{-ov1-10:.1f}" width="{W_:.1f}" height="{H_:.1f}" fill="#fff"/>',
       f'<rect x="{ou0:.2f}" y="{-ov1:.2f}" width="{ou1-ou0:.2f}" height="{ov1-ov0:.2f}" fill="#1a1a1a"/>']
svg += [f'<path d="{path(g)}" fill="#3f9b45"/>' for g in fl] + [f'<path d="{path(g)}" fill="#5fd068"/>' for g in pieces]
x0_, y0_, x1_, y1_ = WIN.bounds
svg.append(f'<rect x="{x0_:.2f}" y="{-y1_:.2f}" width="{x1_-x0_:.2f}" height="{y1_-y0_:.2f}" fill="none" stroke="#29b6f6" stroke-width="0.2" stroke-dasharray="0.6,0.6"/>')
svg.append(f'<text x="{ou0:.1f}" y="{-ov1-4:.1f}" font-family="Arial" font-size="3">{title}: {len(pieces)} leaf cut-outs, {len(fl)} fillers, {open_:.0%} open</text>')
svg.append(f'<text x="{ou0:.1f}" y="{-ov0+5:.1f}" font-family="Arial" font-size="2.4">True scale (mm), seen from outside. Black = skirt face, greens = cut-outs, blue dashed = cut window.</text>')
svg.append('</svg>')
open(f'{outdir}/{name}.svg', 'w').write('\n'.join(svg))
json.dump({'title': title, 'window': list(WIN.bounds), 'pitch': px,
           'leaves': [np.array(g.exterior.coords).round(4).tolist() for g in pieces],
           'fillers': [np.array(g.exterior.coords).round(4).tolist() for g in fl]}, open(f'{outdir}/{name}.json', 'w'))
print(name, 'leaves', len(pieces), 'fillers', len(fl), 'open %.3f' % open_, 'pitch %.2f' % px, 'min leaf gap %.2f' % mg, 'min filler-leaf %.2f' % gap_fl,
      'pts', sum(len(g.exterior.coords) for g in pieces + fl))
