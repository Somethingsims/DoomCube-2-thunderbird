"""Nesting packer: centers sampled from free space (distance transform), many rotations per center."""
import cv2, numpy as np, json, math, random, time
from canna_pack import leaf_shapes, RES
def pack(window, gap=1.5, seed=1, sizes=(32, 30, 28, 26, 24, 22, 20, 18, 17, 16, 15, 14, 13, 12, 11), fails=250, nrot=24):
    u0, u1, v0, v1 = window
    W, H = int((u1 - u0) * RES), int((v1 - v0) * RES)
    occ = np.zeros((H, W), np.uint8); forb = np.zeros((H, W), np.uint8)
    kg = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * gap * RES) + 1,) * 2)
    g = int(gap * RES) + 1
    rnd = random.Random(seed); nrs = np.random.default_rng(seed); placed = []
    for D in sizes:
        miss = 0
        while miss < fails:
            free = (1 - forb).astype(np.uint8)
            dist = cv2.distanceTransform(free, cv2.DIST_L2, 3)
            ys, xs = np.nonzero(dist >= 0.12 * D * RES)       # room for at least the leaf's center
            if len(xs) == 0: break
            i = nrs.integers(len(xs)); cx = u0 + (xs[i] + 0.5) / RES; cy = v0 + (ys[i] + 0.5) / RES
            r0 = rnd.uniform(0, 360); ok = False
            for k in range(nrot):
                rot = r0 + k * 360.0 / nrot
                body, stem = leaf_shapes(D, rot, cx, cy)
                pb = np.round((body - [u0, v0]) * RES).astype(np.int32); ps = np.round((stem - [u0, v0]) * RES).astype(np.int32)
                allp = np.vstack([pb, ps]); x0, y0 = allp.min(0); x1, y1 = allp.max(0) + 1
                if x0 < 0 or y0 < 0 or x1 > W or y1 > H: continue
                m = np.zeros((y1 - y0, x1 - x0), np.uint8)
                cv2.fillPoly(m, [pb - [x0, y0], ps - [x0, y0]], 1)
                if (m & forb[y0:y1, x0:x1]).any(): continue
                occ[y0:y1, x0:x1] |= m
                ya, yb, xa, xb = max(0, y0 - g), min(H, y1 + g), max(0, x0 - g), min(W, x1 + g)
                forb[ya:yb, xa:xb] |= cv2.dilate(occ[ya:yb, xa:xb], kg)
                placed.append((D, rot % 360, cx, cy)); ok = True; break
            miss = 0 if ok else miss + 1
    return placed, occ
def render(occ, WIN, path):
    img = np.full((int(54.6 * RES), int(146 * RES), 3), 40, np.uint8)
    ox, oy = int((WIN[0] + 73) * RES), int((64.5 - WIN[3]) * RES)
    fl = np.flipud(occ); img[oy:oy + fl.shape[0], ox:ox + fl.shape[1]][fl > 0] = (80, 180, 90)
    cv2.imwrite(path, cv2.resize(img, None, fx=0.6, fy=0.6, interpolation=cv2.INTER_AREA))
if __name__ == '__main__':
    WIN = (-66.0, 66.0, 15.0, 60.0); best = None
    for seed in range(1, 7):
        t = time.time(); pl, occ = pack(WIN, seed=seed)
        print('seed %d: %d leaves, coverage %.0f%%  (%.0fs)' % (seed, len(pl), occ.mean() * 100, time.time() - t), flush=True)
        if best is None or occ.mean() > best[2]: best = (seed, pl, occ.mean(), occ)
    seed, pl, cov, occ = best
    json.dump({'window': WIN, 'seed': seed, 'gap': 1.5, 'placed': pl}, open('canna_layout.json', 'w'))
    render(occ, WIN, 'canna_layout.png')
    print('best seed', seed, len(pl), 'leaves', sorted([d for d, *_ in pl], reverse=True))
