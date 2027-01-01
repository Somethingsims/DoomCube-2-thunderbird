import adsk.core, adsk.fusion, traceback, os

# Save next to this script (the VORON project folder).
SAVE_DIR = os.path.dirname(os.path.abspath(__file__))

def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            ui.messageBox('No active Fusion design open.')
            return

        root = design.rootComponent

        def dims_mm(occ):
            # World-space axis-aligned bounding box, internal units are cm -> mm.
            try:
                bb = occ.boundingBox
                if not bb:
                    return None
                dx = (bb.maxPoint.x - bb.minPoint.x) * 10.0
                dy = (bb.maxPoint.y - bb.minPoint.y) * 10.0
                dz = (bb.maxPoint.z - bb.minPoint.z) * 10.0
                return (dx, dy, dz, bb)
            except:
                return None

        def mats(comp):
            # Unique physical materials and appearances across this component's bodies.
            m, a = set(), set()
            for b in comp.bRepBodies:
                try:
                    if b.material:
                        m.add(b.material.name)
                except:
                    pass
                try:
                    if b.appearance:
                        a.add(b.appearance.name)
                except:
                    pass
            return m, a

        overall = None  # union of top-level bounding boxes -> whole-machine envelope

        lines = []

        def walk(occs, depth):
            nonlocal overall
            for occ in occs:
                indent = '    ' * depth
                comp = occ.component
                bodies = comp.bRepBodies.count
                sketches = comp.sketches.count

                tags = []
                if bodies:
                    tags.append(f'{bodies} bodies')
                if sketches:
                    tags.append(f'{sketches} sketches')

                # material / appearance (only bother when the component owns bodies)
                if bodies:
                    m, a = mats(comp)
                    if m:
                        tags.append('mat=' + '|'.join(sorted(m)[:3]))
                    if a:
                        tags.append('app=' + '|'.join(sorted(a)[:3]))

                if not occ.isLightBulbOn:
                    tags.append('hidden')

                d = dims_mm(occ)
                dimstr = ''
                if d:
                    dx, dy, dz, bb = d
                    dimstr = f'  {dx:.1f}x{dy:.1f}x{dz:.1f}mm'
                    if depth == 1:
                        if overall is None:
                            overall = adsk.core.BoundingBox3D.create(bb.minPoint, bb.maxPoint)
                        else:
                            overall.combine(bb)

                suffix = ('  [' + ', '.join(tags) + ']') if tags else ''
                lines.append(f'{indent}{occ.name}{suffix}{dimstr}')

                if occ.childOccurrences.count:
                    walk(occ.childOccurrences, depth + 1)

        walk(root.occurrences, 1)

        # --- Header: whole-machine envelope ---
        header = [root.name]
        if overall:
            ox = (overall.maxPoint.x - overall.minPoint.x) * 10.0
            oy = (overall.maxPoint.y - overall.minPoint.y) * 10.0
            oz = (overall.maxPoint.z - overall.minPoint.z) * 10.0
            header.append(f'OVERALL ENVELOPE (X x Y x Z): {ox:.1f} x {oy:.1f} x {oz:.1f} mm')
        header.append('Dimensions are world-space bounding boxes (mm). mat=physical material, app=appearance.')
        header.append('')

        # --- Design mode + user parameters ---
        params = ['', '=== DESIGN MODE ===']
        try:
            dt = design.designType  # 0 = DirectDesignType, 1 = ParametricDesignType
            params.append('designType = ' + ('Parametric (timeline ON)' if dt == 1 else 'Direct (timeline OFF - no parameters)'))
        except Exception as e:
            params.append('designType: could not read (' + str(e) + ')')

        params.append('')
        params.append('=== USER PARAMETERS ===')
        try:
            up = design.userParameters
            if up.count == 0:
                params.append('(none defined)')
            else:
                for p in up:
                    try:
                        params.append(f'{p.name} = {p.expression}  (= {p.value} internal)  // {p.comment}')
                    except Exception as e:
                        params.append(f'{p.name} = <error: {e}>')
        except Exception as e:
            params.append('userParameters unavailable: ' + str(e))
            params.append('(this is expected when designType is Direct)')

        text = '\n'.join(header + lines + params)
        path = os.path.join(SAVE_DIR, 'fusion_tree.txt')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)

        ui.messageBox(f'Wrote {len(lines)} components to:\n{path}')
    except:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
