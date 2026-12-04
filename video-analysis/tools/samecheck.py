import cv2, numpy as np
orb = cv2.ORB_create(1500)
bf = cv2.BFMatcher(cv2.NORM_HAMMING)
def frame(cap, i, W=360):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read()
    if not ok: return None
    h = int(f.shape[0] * W / f.shape[1]); f = cv2.resize(f, (W, h))
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    g[int(h*0.70):int(h*0.90)] = 0   # mask caption band
    return g
def inliers(a, b):
    ka, da = orb.detectAndCompute(a, None); kb, db = orb.detectAndCompute(b, None)
    if da is None or db is None or len(ka) < 8 or len(kb) < 8: return 0
    m = bf.knnMatch(da, db, k=2)
    good = [x[0] for x in m if len(x) == 2 and x[0].distance < 0.75 * x[1].distance]
    if len(good) < 8: return len(good) // 3
    pa = np.float32([ka[g.queryIdx].pt for g in good]); pb = np.float32([kb[g.trainIdx].pt for g in good])
    H, mask = cv2.findHomography(pa, pb, cv2.RANSAC, 6.0)
    return int(mask.sum()) if mask is not None else 0
def same_score(cap, pre, post):
    # best over small offsets (frames either side of the break)
    best = 0
    for a in (pre, pre-1):
        for b in (post, post+1):
            fa, fb = frame(cap, max(a,0)), frame(cap, b)
            if fa is None or fb is None: continue
            best = max(best, inliers(fa, fb))
    return best
