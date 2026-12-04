import sys, cv2, numpy as np, pytesseract, json
cv2.setNumThreads(1)
src, out = sys.argv[1], sys.argv[2]
tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
sc = 1080 / W
y0 = int(H*0.60); y1 = int(H*0.95)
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
        if dark_frac < 0.45: continue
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
rows = []; segs = []; prev = None; i = 0
while True:
    ok, f = cap.read()
    if not ok or i / fps > tmax: break
    keep, box, nc = caption_mask(f)
    px = int(keep.sum())
    if px < 120: keep = np.zeros_like(keep); box = None
    if prev is not None and (prev.sum() or keep.sum()):
        inter = (keep & prev).sum(); uni = (keep | prev).sum(); iou = inter / max(uni, 1)
    else: iou = 1.0 if prev is not None else 0.0
    new_seg = prev is None or iou < 0.6
    if new_seg: segs.append(dict(start=i, frames=[]))
    segs[-1]['frames'].append((i, px, box))
    rows.append(dict(frame=i, t=round(i/fps,3), px=px, box=box, iou=round(float(iou),3)))
    seg_store = segs[-1]
    if px >= 120:
        # keep the frame with the most caption pixels in this segment (fully revealed)
        if px > seg_store.get('best_px', 0): seg_store['best_px'] = px; seg_store['best_mask'] = keep.copy(); seg_store['best_box'] = box
    prev = keep; i += 1
out_segs = []
for s in segs:
    fr = [f for f, px, b in s['frames']]
    d = dict(start_frame=fr[0], end_frame=fr[-1], t0=round(fr[0]/fps,3), t1=round((fr[-1]+1)/fps,3), n_frames=len(fr))
    if 'best_mask' in s:
        d['text'], d['conf'] = ocr(s['best_mask']); d['box'] = s['best_box']; d['px'] = s['best_px']
    else: d['text'] = ''; d['conf'] = 0
    out_segs.append(d)
json.dump(dict(fps=fps, W=W, H=H, frames=rows, segments=out_segs), open(out, 'w'))
print('frames', i, 'segments', len(out_segs))
