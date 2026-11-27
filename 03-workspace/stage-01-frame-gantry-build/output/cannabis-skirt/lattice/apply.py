import adsk.core, adsk.fusion, json, time
# One-off template run through the Fusion MCP (IDX is filled in per batch).
# Set SCR to the full path of lattice/cut_pieces.json before running.
SCR = 'cut_pieces.json'
IDX = __IDX__
def run(_context: str):
    app = adsk.core.Application.get()
    tdoc = [dd for dd in app.documents if dd.name.startswith('Leaf lattice tools')][0]
    tdes = adsk.fusion.Design.cast(tdoc.products.itemByProductType('DesignProductType'))
    tools = {b.name.replace('tools ', ''): b for b in tdes.rootComponent.bRepBodies}
    doc = [dd for dd in app.documents if dd.name.startswith('Project Thunderbird')][0]
    if app.activeDocument != doc: doc.activate()
    d = adsk.fusion.Design.cast(doc.products.itemByProductType('DesignProductType'))
    r = d.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()
    pieces = json.load(open(SCR))
    occ = {o.fullPathName: o for o in r.allOccurrences}
    for i in IDX:
        t0 = time.time()
        pc = pieces[i]
        o = occ[pc['path']]
        native = o.bRepBodies.item(0).nativeObject
        O = pc['origin']; n = pc['n']; u = pc['u']; v = pc['v']; vs = pc['vshift']
        org = adsk.core.Point3D.create(*[(O[k] + vs*v[k] + 0.5*n[k])/10 for k in range(3)])
        M = adsk.core.Matrix3D.create()
        M.setWithCoordinateSystem(org, adsk.core.Vector3D.create(*u), adsk.core.Vector3D.create(*v), adsk.core.Vector3D.create(*n))
        Minv = o.transform2.copy(); Minv.invert()
        T = tb.copy(tools[pc['layout']])
        tb.transform(T, M); tb.transform(T, Minv)
        B = tb.copy(native)
        v0 = B.volume
        tb.booleanOperation(B, T, adsk.fusion.BooleanTypes.DifferenceBooleanType)
        comp = native.parentComponent
        app_ = native.appearance; name = native.name
        nb = comp.bRepBodies.add(B); nb.appearance = app_
        native.deleteMe(); nb.name = name
        removed = (v0 - nb.volume) * 1000
        print(i, pc['path'].split('+')[-1], pc['layout'], 'removed %.0f expect %.0f (%+.2f%%)' % (removed, pc['expect'], 100*(removed/pc['expect']-1)), 'lumps', nb.lumps.count, 'faces', nb.faces.count, 's %.1f' % (time.time()-t0))
