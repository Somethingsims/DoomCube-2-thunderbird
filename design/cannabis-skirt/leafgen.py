"""Cannabis leaf outline generator + scattered layout for the skirt test.

Pure Python (no numpy) so the same code runs inside Fusion's interpreter.
Units: mm. Leaf coords: petiole base at origin, leaf points +y.
"""
import math, random

def leaflet(length, ang_deg, origin, half_w_ratio=0.11, min_half_w=0.9, pitch_min=1.8):
    """Serrated lanceolate leaflet as a closed polygon (list of (x, y))."""
    wmax = max(half_w_ratio * length, min_half_w)
    # width profile f(t) = t^0.55 (1-t)^1.0, peak at t ~ 0.355
    tp = 0.55 / 1.55
    fmax = tp ** 0.55 * (1 - tp)
    w = lambda t: wmax * (t ** 0.55 * (1 - t)) / fmax
    pitch = max(pitch_min, length / 12.0)
    ts, te = 0.18, 0.93
    n = max(2, int((te - ts) * length / pitch))
    dt = (te - ts) / n
    right = [(0.0, 0.0)]
    for k in range(n):
        ta = ts + k * dt
        tb = ta + 0.85 * dt
        depth = min(0.8, 0.4 * w(ta))
        right.append((ta, w(ta) - depth))   # notch
        right.append((tb, w(tb)))           # tooth tip (leans toward leaflet tip)
    right.append((1.0, 0.0))
    left = [(t, -o) for t, o in reversed(right[1:-1])]
    pts_local = right + left
    a = math.radians(ang_deg)
    ux, uy = math.sin(a), math.cos(a)        # along leaflet (0 deg = up)
    px, py = uy, -ux                          # perpendicular (to the right)
    ox, oy = origin
    return [(ox + t * length * ux + o * px, oy + t * length * uy + o * py) for t, o in pts_local]

def circle(cx, cy, r, n=16):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]

def leaf(height):
    """Return list of polygons (leaflets, hub, stem) for a leaf `height` mm tall."""
    stem = 0.2 * height
    L = height - stem
    if height >= 26:
        spec = [(0, 1.0), (30, 0.88), (-30, 0.88), (62, 0.66), (-62, 0.66), (98, 0.36), (-98, 0.36)]
    else:
        spec = [(0, 1.0), (36, 0.82), (-36, 0.82), (76, 0.5), (-76, 0.5)]
    j = (0.0, stem)
    polys = [leaflet(L * f, a, j) for a, f in spec]
    polys.append(circle(j[0], j[1], max(1.0, 0.045 * height)))
    sw = max(0.8, 0.03 * height)
    polys.append([(-sw, 0.0), (sw, 0.0), (sw * 0.7, stem + 0.5), (-sw * 0.7, stem + 0.5)])
    return polys

def place(polys, cx, cy, rot_deg, height):
    """Rotate about the leaf's visual center (mid-height) and move it to (cx, cy)."""
    a = math.radians(rot_deg)
    c, s = math.cos(a), math.sin(a)
    my = 0.5 * height
    out = []
    for poly in polys:
        out.append([(cx + (x) * c - (y - my) * s, cy + (x) * s + (y - my) * c) for x, y in poly])
    return out

def _pts(polys):
    return [p for poly in polys for p in poly]

def layout(window, sizes, gap=2.5, seed=7, tries=600, rot_range=50):
    """Greedy scattered placement. window = (u0, u1, v0, v1). Returns [(polys, cx, cy, rot, h)]."""
    u0, u1, v0, v1 = window
    rnd = random.Random(seed)
    placed = []
    cell = gap + 1.0
    grid = {}
    def key(x, y): return (int(math.floor(x / cell)), int(math.floor(y / cell)))
    for h in sizes:
        for _ in range(tries):
            rot = rnd.uniform(-rot_range, rot_range)
            cx = rnd.uniform(u0, u1); cy = rnd.uniform(v0, v1)
            polys = place(leaf(h), cx, cy, rot, h)
            pts = _pts(polys)
            if any(not (u0 <= x <= u1 and v0 <= y <= v1) for x, y in pts):
                continue
            ok = True
            for x, y in pts:
                kx, ky = key(x, y)
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        for qx, qy in grid.get((kx + dx, ky + dy), ()):
                            if (qx - x) ** 2 + (qy - y) ** 2 < (gap + 1.0) ** 2:
                                ok = False; break
                        if not ok: break
                    if not ok: break
                if not ok: break
            if not ok:
                continue
            for x, y in pts:
                grid.setdefault(key(x, y), []).append((x, y))
            placed.append((polys, cx, cy, rot, h))
            break
    return placed

def to_svg(placed, window, path):
    u0, u1, v0, v1 = window
    m = 6
    W, H = (u1 - u0) + 2 * m, (v1 - v0) + 2 * m
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="%g %g %g %g" width="%d" height="%d">' % (u0 - m, -(v1 + m), W, H, W * 6, H * 6),
         '<rect x="%g" y="%g" width="%g" height="%g" fill="#2b2b2b"/>' % (u0 - m, -(v1 + m), W, H),
         '<rect x="%g" y="%g" width="%g" height="%g" fill="none" stroke="#666" stroke-width="0.3" stroke-dasharray="1,1"/>' % (u0, -v1, u1 - u0, v1 - v0)]
    for polys, *_ in placed:
        for poly in polys:
            s.append('<polygon fill="#4caf50" points="%s"/>' % ' '.join('%.2f,%.2f' % (x, -y) for x, y in poly))
    s.append('</svg>')
    open(path, 'w').write('\n'.join(s))

if __name__ == '__main__':
    WINDOW = (-66.0, 66.0, 15.0, 60.0)   # face coords: u along skirt, v up the slanted face
    SIZES = [40, 34, 30, 27, 24, 22, 22]
    pl = layout(WINDOW, SIZES)
    for polys, cx, cy, rot, h in pl:
        print('leaf h=%d at (%.1f, %.1f) rot %.0f, %d polys, %d pts' % (h, cx, cy, rot, len(polys), len(_pts(polys))))
    import os
    to_svg(pl, WINDOW, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leaf-layout.svg'))
