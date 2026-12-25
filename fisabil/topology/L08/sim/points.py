"""points.py PAGE.png : the six measured points of Xie et al. 2019 (npj Quantum Information 5, 55; Figure 3; CC BY), read off the picture.
PAGE.png = page 15 of arXiv:1906.12019 at 400 dots per inch (pdftoppm -r 400 -f 15 -l 15 -png -singlefile xie.pdf PAGE). Writes points.json next to this file: [ratio of the products, mean chiral displacement, half length of the error bar].
The scale comes from the frame (ratio 0 and 2) and from the two levels of the red dashed line (displacement 0 and 1)."""
import json, os, sys
from collections import deque
import numpy as np
from PIL import Image

a = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)[2580:3320, 1200:2200]; black = a.sum(2) < 150; red = (a[..., 0] > 200) & (a[..., 1] < 80) & (a[..., 2] < 80)
c = np.flatnonzero(black.sum(0) > 500); left, right = c[c < 500].mean(), c[c > 500].mean(); r = np.flatnonzero(red.sum(1) > 60); one, zero = r[r < 300].mean(), r[r > 300].mean(); X = lambda x: 2 * (x - left) / (right - left); Y = lambda y: (zero - y) / (zero - one)
e = black.copy()
for _ in range(6): e = e & np.roll(e, 1, 0) & np.roll(e, -1, 0) & np.roll(e, 1, 1) & np.roll(e, -1, 1)          # only thick spots survive: the points
seen = np.zeros(e.shape, bool); P = []
for i, j in zip(*np.nonzero(e)):
    if seen[i, j]: continue
    q, S = deque([(i, j)]), []; seen[i, j] = True
    while q:
        u, v = q.popleft(); S.append((u, v))
        for d, f in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if e[u + d, v + f] and not seen[u + d, v + f]: seen[u + d, v + f] = True; q.append((u + d, v + f))
    y, x = np.array(S).mean(0); k = int(round(x)); col = black[:, k - 1:k + 2].any(1); up = dn = int(round(y))
    while col[up - 9:up].any(): up -= 9 - int(np.argmax(col[up - 9:up]))                                           # a coloured line may cross the bar
    while col[dn + 1:dn + 10].any(): dn += 9 - int(np.argmax(col[dn + 1:dn + 10][::-1]))
    P.append([round(float(X(x)), 3), round(float(Y(y)), 3), round(float((dn - up) / 2 / (zero - one)), 3)])
P.sort(); json.dump(P, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'points.json'), 'w')); print(P)
