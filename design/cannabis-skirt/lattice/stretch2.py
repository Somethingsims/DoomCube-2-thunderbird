import adsk.core, adsk.fusion, time
from collections import Counter
HOLES = [-16.5, -8.8333, -1.1667, 6.5]
PINS = [-16.0, -8.6667, -1.3333, 6.0]
I = adsk.fusion.BooleanTypes.IntersectionBooleanType; D = adsk.fusion.BooleanTypes.DifferenceBooleanType; U = adsk.fusion.BooleanTypes.UnionBooleanType
def box(tb, x0, x1, y0, y1, z0, z1):
    c = adsk.core.Point3D.create((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)
    ob = adsk.core.OrientedBoundingBox3D.create(c, adsk.core.Vector3D.create(1,0,0), adsk.core.Vector3D.create(0,1,0), x1-x0, y1-y0, z1-z0)
    return tb.createBox(ob)
def op(tb, a, b, t):
    a = tb.copy(a); tb.booleanOperation(a, b, t); return a
def moved(tb, a, dy):
    a = tb.copy(a); m = adsk.core.Matrix3D.create(); m.translation = adsk.core.Vector3D.create(0, dy, 0); tb.transform(a, m); return a
def run(_context: str):
    t0 = time.time()
    d = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    r = d.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()
    occ = {o.fullPathName: o for o in r.allOccurrences}
    base = 'Skirts:1+Blank Skirts:1+'
    targets = []
    for sec in ('Top Side Section:1', 'Top Right Section:1', 'Bottom Left Section:1', 'Bottom Right Section:1'):
        for p, o in occ.items():
            if p.startswith(base + sec + '+') and '+CenterSkirtBlank' in p and o.bRepBodies.count:
                kind = 'accent' if 'Accent' in p.split('+')[-1] else 'main'
                b = o.bRepBodies.item(0).boundingBox
                if abs(b.minPoint.y + 7.3) < 0.02 and abs(b.maxPoint.y - 7.3) < 0.02:
                    targets.append((p, kind))
    for path, kind in targets:
        o = occ[path]; pb = o.bRepBodies.item(0)
        B = tb.copy(pb); bb = B.boundingBox
        X0, X1, Z0, Z1 = bb.minPoint.x-1, bb.maxPoint.x+1, bb.minPoint.z-1, bb.maxPoint.z+1
        v0 = B.volume
        E1 = op(tb, B, box(tb, X0, X1, -8.0, -6.7, Z0, Z1), I)
        E2 = op(tb, B, box(tb, X0, X1, 6.7, 8.0, Z0, Z1), I)
        S = op(tb, B, box(tb, X0, X1, 1.0, 5.0, Z0, Z1), I)
        new = moved(tb, E1, -10.0)
        tb.booleanOperation(new, E2, U)
        for s in [-17.7 + 4.0*k for k in range(5)] + [1.7]:
            tb.booleanOperation(new, moved(tb, S, s), U)
        feats = [f for f in pb.faces if f.geometry.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(f.geometry.axis.y) < 0.5 and abs(f.geometry.origin.y) < 0.05]
        log = []
        for f in feats:
            rad = f.geometry.radius; fb = f.boundingBox
            if kind == 'main' and abs(rad - 0.18) < 0.003:      # flange screw hole
                V = op(tb, box(tb, fb.minPoint.x-0.06, fb.maxPoint.x+0.06, -0.3, 0.3, fb.minPoint.z-0.03, fb.maxPoint.z+0.03), B, D)
                for y in HOLES: tb.booleanOperation(new, moved(tb, V, y), D)
                log.append('hole')
            elif kind == 'main' and abs(rad - 0.225) < 0.003:   # peg for the accent
                P = op(tb, B, box(tb, fb.minPoint.x-0.06, fb.maxPoint.x+0.06, -0.3, 0.3, Z0, Z1), I)
                for y in PINS: tb.booleanOperation(new, moved(tb, P, y), U)
                log.append('peg')
            elif kind == 'accent' and abs(rad - 0.225) < 0.003: # hole for the peg
                V = op(tb, box(tb, fb.minPoint.x-0.06, fb.maxPoint.x+0.06, -0.3, 0.3, Z0, Z1), B, D)
                for y in PINS: tb.booleanOperation(new, moved(tb, V, y), D)
                log.append('pinhole')
        M = o.transform2.copy(); M.invert(); tb.transform(new, M)
        native = pb.nativeObject; comp = native.parentComponent
        app_ = native.appearance; name = native.name
        nb = comp.bRepBodies.add(new); nb.appearance = app_
        native.deleteMe(); nb.name = name
        pb2 = {x.fullPathName: x for x in r.allOccurrences}[path].bRepBodies.item(0); b2 = pb2.boundingBox
        cyl = sorted(round((f.boundingBox.minPoint.y+f.boundingBox.maxPoint.y)*5, 1) for f in pb2.faces if f.geometry.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType and abs(f.geometry.axis.y) < 0.5)
        print(path.split('+')[-1], kind, log, 'vol', round(v0*1000), '->', round(pb2.volume*1000), 'slice/mm', round(S.volume*25, 1), 'y', round(b2.minPoint.y*10, 1), round(b2.maxPoint.y*10, 1), 'lumps', pb2.lumps.count, 'faces', pb2.faces.count, 'cyl y', cyl)
    print('s', round(time.time()-t0, 1))
