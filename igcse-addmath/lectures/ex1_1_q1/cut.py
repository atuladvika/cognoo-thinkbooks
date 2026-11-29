import cv2, numpy as np
im = cv2.imread('profile.jpeg'); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
b = cv2.GaussianBlur(g, (7, 7), 0)
dark = (b < 10).astype(np.uint8)
n, lab = cv2.connectedComponents(dark)
bgl = set(np.unique(lab[0, :])) - {0}
bg = np.isin(lab, list(bgl)).astype(np.uint8)
# GrabCut seeded: sure bg = bg region eroded, sure fg = face/shirt core
gc = np.full(g.shape, cv2.GC_PR_FGD, np.uint8)
gc[cv2.erode(bg, np.ones((9, 9))) > 0] = cv2.GC_BGD
gc[bg > 0] = np.where(gc[bg > 0] == cv2.GC_BGD, cv2.GC_BGD, cv2.GC_PR_BGD)
cv2.ellipse(gc, (310, 230), (100, 140), 0, 0, 360, cv2.GC_FGD, -1)
gc[540:, 160:420] = cv2.GC_FGD
bgd = np.zeros((1, 65), np.float64); fgd = np.zeros((1, 65), np.float64)
cv2.grabCut(im, gc, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
m = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
# keep the largest component, fill holes
n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); m = np.where(lab == k, 255, 0).astype(np.uint8)
inv = 255 - m; n, lab = cv2.connectedComponents(inv); edge = set(np.unique(np.r_[lab[0], lab[:, 0], lab[:, -1]])) - {0}
m[~np.isin(lab, list(edge)) & (inv > 0)] = 255
# smooth the top of the head: convex hull of the head rows (above the collar)
head = m[:200].copy(); cs, _ = cv2.findContours(head, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
hull = cv2.convexHull(max(cs, key=cv2.contourArea)); hm = np.zeros_like(head); cv2.fillPoly(hm, [hull], 255)
m[:200] = np.maximum(m[:200], hm)
m = cv2.GaussianBlur(m, (5, 5), 0)
cv2.imwrite('mask.png', m)
vis = im.copy(); vis[m < 128] = (60, 140, 120); cv2.imwrite('maskvis.png', vis)
