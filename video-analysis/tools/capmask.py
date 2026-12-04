import cv2, numpy as np, pytesseract
cv2.setNumThreads(1)
BAND = None
def setup(W_, H_, band=None):
    global W, H, sc, y0, y1, BAND
    W, H = W_, H_; sc = 1080 / W; y0 = int(H*0.60); y1 = int(H*0.95); BAND = band
k3 = np.ones((3,3), np.uint8)
def caption_mask(f):
    band = f[y0:y1]
    if sc != 1: band = cv2.resize(band, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
    hsv = cv2.cvtColor(band, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[...,0].astype(int), hsv[...,1].astype(int), hsv[...,2].astype(int)
    yel = ((h >= 17) & (h <= 32) & (s > 150) & (v > 170)).astype(np.uint8)
    dark = (v < 75).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(yel, 8)
    keep = np.zeros_like(yel); comps = []
    for k in range(1, n):
        x, y, w, hh, a = st[k]
        if a < 30 or hh < 14 or hh > 110 or w > 260: continue
        comp = (lab[y:y+hh, x:x+w] == k).astype(np.uint8)
        pad = 8
        y_a, y_b, x_a, x_b = max(y-pad,0), y+hh+pad, max(x-pad,0), x+w+pad
        sub = (lab[y_a:y_b, x_a:x_b] == k).astype(np.uint8)
        ring = cv2.dilate(sub, k3, iterations=6) - cv2.dilate(sub, k3, iterations=1)
        ring = ring.astype(bool)
        if ring.sum() == 0: continue
        dark_frac = dark[y_a:y_b, x_a:x_b][ring].mean()
        if dark_frac < (0.55 if BAND else 0.45): continue
        if BAND is not None:
            cyy = y + hh/2 + y0*sc
            if not (BAND[0] <= cyy <= BAND[1]): continue
        comps.append((x, y, w, hh, k))
    if not comps: return keep, None, 0
    # caption baseline: modal vertical centre weighted by area
    cys = np.array([y + hh/2 for x, y, w, hh, k in comps])
    hs = np.array([hh for *_, hh, k in comps])
    best = None
    for c in cys:
        sel = np.abs(cys - c) < 40
        score = hs[sel].sum()
        if best is None or score > best[0]: best = (score, c)
    cy = best[1]
    chosen = [c for c, y_ in zip(comps, cys) if abs(y_ - cy) < 40]
    if BAND is not None and chosen:
        maxh = max(c[3] for c in chosen)
        top = min(c[1] for c in chosen if c[3] >= 0.6*maxh); bot = max(c[1]+c[3] for c in chosen if c[3] >= 0.6*maxh)
        lh = max(bot - top, 1); kept = []
        for c in chosen:
            x, y, w, hh, k = c
            if hh >= 0.45*maxh: kept.append(c); continue
            cyc = y + hh/2
            if hh >= 1.4*w: kept.append(c); continue                      # apostrophe / comma / quote
            if cyc >= top + 0.7*lh and w <= 0.45*maxh: kept.append(c)      # full stop on baseline
        chosen = kept
    for x, y, w, hh, k in chosen: keep[lab == k] = 1
    ys, xs = np.where(keep)
    box = [int(xs.min()), int(ys.min() + y0*sc), int(xs.max()), int(ys.max() + y0*sc)]
    return keep, box, len(chosen)
def ocr(keep):
    ys, xs = np.where(keep)
    crop = keep[max(ys.min()-12,0):ys.max()+12, max(xs.min()-12,0):xs.max()+12]
    crop = cv2.morphologyEx(crop, cv2.MORPH_CLOSE, k3)
    img = 255 - crop*255
    img = cv2.copyMakeBorder(img, 25, 25, 25, 25, cv2.BORDER_CONSTANT, value=255)
    d = pytesseract.image_to_data(img, config='--psm 7', output_type=pytesseract.Output.DICT)
    words = [(w, float(c)) for w, c in zip(d['text'], d['conf']) if w.strip() and float(c) >= 0]
    return ' '.join(w for w, _ in words), (float(np.mean([c for _, c in words])) if words else 0.0)
