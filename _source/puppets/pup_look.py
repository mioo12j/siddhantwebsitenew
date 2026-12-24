"""python pup_look.py out.png k name:frame[:zoom[:lift[:tint0]]] ...   a close look at finished sheets, in colour"""
import sys, json, numpy as np, cv2
from pup import view
PAL = {0: (26, 22, 20), 1: (27, 31, 168), 2: (110, 60, 20), 3: (30, 130, 200), 4: (220, 232, 240)}
out, k = sys.argv[1], float(sys.argv[2]); T = []
for a in sys.argv[3:]:
    q = a.split(':'); n, i = q[0], int(q[1]); z = float(q[2]) if len(q) > 2 else 1; lift = float(q[3]) if len(q) > 3 else 0; own = int(q[4]) if len(q) > 4 else 0
    Y = json.load(open('pup/%s-%02d.json' % (n, i)))['y']; Y = {int(c): [np.array(x) for x in Y[c]] for c in Y}; P = np.concatenate([x for c in Y for x in Y[c]]); w = int((P[:, 0].max() - P[:, 0].min()) * k * z) + 60; h = int(2.35 * k)
    T.append(view([([r - [0, lift] for r in Y[c]], 30 - P[:, 0].min() * k * z, PAL[own if c == 0 else c], z) for c in Y], w=w, h=h, k=k, ground=20, back=((.5, .5), .40, (53, 165, 227)), ss_=2))
cv2.imwrite(out, np.hstack(T))
