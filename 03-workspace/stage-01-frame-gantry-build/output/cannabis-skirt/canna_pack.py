"""Dense non-overlapping scatter of the traced leaf in the skirt window (raster check, 0.1 mm)."""
import cv2, numpy as np, json, math, random, sys
L = json.load(open('canna_leaf.json'))
POLY = np.array(L['poly']); STEM = np.array(L['stem'])
RES = 10.0                                   # px per mm
def leaf_shapes(D, rot, cx, cy, stem_w=1.0):
    a = math.radians(rot); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    body = (POLY * D) @ R.T + [cx, cy]
    s0, s1 = STEM * D
    d = (s1 - s0) / np.linalg.norm(s1 - s0); n = np.array([-d[1], d[0]]) * stem_w / 2
    s0 = s0 - d * 0.8                                    # run the stem slot into the leaf center
    stem = np.array([s0 + n, s1 + n, s1 - n, s0 - n]) @ R.T + [cx, cy]
    return body, stem
def pack(window, gap=1.6, seed=1, sizes=(30, 27, 24, 22, 20, 18, 16, 14), tries=4000, fails=250):
    u0, u1, v0, v1 = window
    W, H = int((u1 - u0) * RES), int((v1 - v0) * RES)
    occ = np.zeros((H, W), np.uint8)
    kg = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * gap * RES) + 1,) * 2)
    rnd = random.Random(seed); placed = []
    topx = lambda P: np.round((P - [u0, v0]) * RES).astype(np.int32)
    for D in sizes:
        miss = 0
        for _ in range(tries):
            rot = rnd.uniform(0, 360); cx = rnd.uniform(u0, u1); cy = rnd.uniform(v0, v1)
            body, stem = leaf_shapes(D, rot, cx, cy)
            allp = np.vstack([body, stem])
            if allp[:, 0].min() < u0 or allp[:, 0].max() > u1 or allp[:, 1].min() < v0 or allp[:, 1].max() > v1:
                miss += 1
                if miss > fails * 4: break
                continue
            m = np.zeros_like(occ); cv2.fillPoly(m, [topx(body), topx(stem)], 1)
            if (cv2.dilate(m, kg) & occ).any():
                miss += 1
                if miss > fails * 4: break
                continue
            occ |= m; placed.append((D, rot, cx, cy)); miss = 0
    return placed, occ
if __name__ == '__main__':
    WIN = (-66.0, 66.0, 15.0, 60.0)
    best = None
    for seed in range(1, 7):
        pl, occ = pack(WIN, seed=seed)
        cov = occ.mean()
        print('seed %d: %d leaves, coverage %.0f%%' % (seed, len(pl), cov * 100))
        if best is None or cov > best[2]: best = (seed, pl, cov, occ)
    seed, pl, cov, occ = best
    json.dump({'window': WIN, 'seed': seed, 'placed': pl}, open('canna_layout.json', 'w'))
    img = np.full((int(54.6 * RES), int(146 * RES), 3), 40, np.uint8)
    ox, oy = int((WIN[0] + 73) * RES), int((64.5 - WIN[3]) * RES)
    fl = np.flipud(occ)
    img[oy:oy + fl.shape[0], ox:ox + fl.shape[1]][fl > 0] = (80, 180, 90)
    cv2.imwrite('canna_layout.png', cv2.resize(img, None, fx=0.6, fy=0.6, interpolation=cv2.INTER_AREA))
    print('best seed', seed, 'leaves', len(pl), 'sizes', sorted([d for d, *_ in pl], reverse=True))
