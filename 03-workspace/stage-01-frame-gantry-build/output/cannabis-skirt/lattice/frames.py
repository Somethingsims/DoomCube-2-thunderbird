import json, numpy as np
P=json.load(open('hex_pieces.json'))
def frame(p):
    n=np.array(p['normal']); z=np.array([0,0,1.]); v=z-n*(z@n); v/=np.linalg.norm(v); u=np.cross(v,n)
    return n,u,v
rows=[]
for p in P:
    n,u,v=frame(p)
    O=np.array(p['outerPlanePt'])
    def uv(pts): Q=np.array(pts)-O; return np.c_[Q@u,Q@v]
    outer=[uv(l['pts']) for l in p['outer'] if l['outer']][0]
    holes=np.vstack([uv(l['pts']) for l in p['outer'] if not l['outer']])
    pan=uv([q for l in p['panel']['face'] if l['outer'] for q in l['pts']])
    # shift origin to outer-loop bbox centre
    c=(outer.min(0)+outer.max(0))/2
    o3=O+c[0]*u+c[1]*v
    f=lambda a:(a-c)
    ob=f(outer); hb=f(holes); pb=f(pan)
    name=p['path'].replace('Skirts:1+Hexagon Skirts 350:1+','')

    kind='center' if 'Cente' in name else 'end'
    # which end of the piece points to the printer front (-y world) ?
    fy=-u[1]   # +1: +u goes to front
    rows.append(dict(name=name,kind=kind,origin=o3.tolist(),n=n.tolist(),u=u.tolist(),v=v.tolist(),
        outer=[ob[:,0].min(),ob[:,0].max(),ob[:,1].min(),ob[:,1].max()],
        holes=[hb[:,0].min(),hb[:,0].max(),hb[:,1].min(),hb[:,1].max()],
        panel=[pb[:,0].min(),pb[:,0].max(),pb[:,1].min(),pb[:,1].max()], u_front=float(-u[1]), u_x=float(u[0])))
    print('%-55s %-6s outer u %6.1f..%6.1f v %5.1f..%5.1f | holes u %6.1f..%6.1f v %5.1f..%5.1f | panel u %6.1f..%6.1f v %5.1f..%5.1f | u.front %+.0f u.x %+.0f'%(
        name[:55],kind,*rows[-1]['outer'],*rows[-1]['holes'],*rows[-1]['panel'],-u[1],u[0]))
json.dump(rows,open('frames.json','w'),indent=1)
