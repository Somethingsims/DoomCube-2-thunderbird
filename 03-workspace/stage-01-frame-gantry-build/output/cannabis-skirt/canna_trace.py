"""Trace the Canna Leaf.svg mask into a normalized polygon + stem segment."""
import cv2, numpy as np, json
m = cv2.imread('canna_src0.png', cv2.IMREAD_GRAYSCALE)
_, b = cv2.threshold(m, 127, 255, cv2.THRESH_BINARY)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
body = cv2.morphologyEx(b, cv2.MORPH_OPEN, k)
stem = cv2.subtract(b, body)
# keep the largest stem-like component (the petiole), drop tip slivers
n, lab, st, _ = cv2.connectedComponentsWithStats(stem)
big = max(range(1, n), key=lambda i: st[i, cv2.CC_STAT_AREA])
ys, xs = np.nonzero(lab == big)
pts = np.column_stack([xs, ys]).astype(np.float32)
# stem axis by PCA, endpoints = extreme projections
mean = pts.mean(0); u, s, vt = np.linalg.svd(pts - mean); d = vt[0]
proj = (pts - mean) @ d
a, c = mean + d * proj.min(), mean + d * proj.max()
cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cs = sorted(cs, key=cv2.contourArea, reverse=True)
print('contours', len(cs), 'areas', [int(cv2.contourArea(c)) for c in cs[:4]])
poly = cv2.approxPolyDP(cs[0], 1.8, True)[:, 0, :].astype(float)
# normalize: center = bbox center of body, scale so max(width,height) = 1
x0, y0 = poly.min(0); x1, y1 = poly.max(0)
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; S = max(x1 - x0, y1 - y0)
norm = lambda p: [round((p[0] - cx) / S, 5), round(-(p[1] - cy) / S, 5)]   # flip y (image down -> up)
out = {'poly': [norm(p) for p in poly], 'stem': [norm(a), norm(c)], 'aspect': [(x1 - x0) / S, (y1 - y0) / S]}
json.dump(out, open('canna_leaf.json', 'w'))
print('points', len(out['poly']), 'stem', out['stem'], 'stem len px %.0f' % np.linalg.norm(c - a), 'aspect', out['aspect'])
vis = cv2.cvtColor(b // 3, cv2.COLOR_GRAY2BGR)
cv2.polylines(vis, [poly.astype(np.int32)], True, (0, 255, 0), 1)
cv2.line(vis, tuple(int(v) for v in a), tuple(int(v) for v in c), (0, 0, 255), 3)
cv2.imwrite('canna_trace_check.png', vis)
