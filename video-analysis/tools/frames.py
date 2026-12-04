import sys, cv2, numpy as np, json, csv
cv2.setNumThreads(1)
src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
prev_g = None; prev_h = None; rows = []
i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    small = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    lab = cv2.cvtColor(small, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = g.astype(np.float32)
    p = np.percentile(L, [1, 5, 50, 95, 99])
    b, gch, r = [small[..., k].astype(np.float32) for k in range(3)]
    shadows = L < 50; highs = L > 200
    def tint(mask):
        if mask.sum() < 50: return (0.0, 0.0)
        return (float(lab[...,1][mask].mean()-128), float(lab[...,2][mask].mean()-128))
    sa, sb = tint(L < 70); ha, hb = tint(L > 170)
    hist = cv2.calcHist([hsv], [0, 1], None, [30, 16], [0, 180, 0, 256]); cv2.normalize(hist, hist)
    row = dict(frame=i, t=round(i/fps, 3), luma=float(L.mean()), contrast=float(L.std()),
        p1=p[0], p5=p[1], p50=p[2], p95=p[3], p99=p[4],
        shadow_pct=float(shadows.mean()*100), high_pct=float(highs.mean()*100),
        crushed_pct=float((L < 8).mean()*100), clipped_pct=float((L > 248).mean()*100),
        sat=float(hsv[...,1].mean()), warmth=float((r-b).mean()),
        lab_a=float(lab[...,1].mean()-128), lab_b=float(lab[...,2].mean()-128),
        shadow_a=sa, shadow_b=sb, high_a=ha, high_b=hb,
        sharp=float(cv2.Laplacian(g, cv2.CV_64F).var()))
    if prev_g is not None:
        row['diff'] = float(np.abs(L - prev_g.astype(np.float32)).mean())
        row['histdist'] = float(cv2.compareHist(prev_h, hist, cv2.HISTCMP_BHATTACHARYYA))
        flow = cv2.calcOpticalFlowFarneback(prev_g, g, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        fx, fy = flow[...,0], flow[...,1]
        row['motion'] = float(np.sqrt(fx**2+fy**2).mean())
        row['pan_x'] = float(np.median(fx)); row['pan_y'] = float(np.median(fy))
        h, w = g.shape; ys, xs = np.mgrid[0:h, 0:w]
        rx, ry = xs - w/2, ys - h/2; rn = np.sqrt(rx**2+ry**2)+1e-6
        row['zoom'] = float(((fx*rx + fy*ry)/rn).mean())   # + = zoom in / push
        row['rot'] = float(((fy*rx - fx*ry)/rn).mean())
        # global vs local: residual after removing median translation
        row['local_motion'] = float(np.sqrt((fx-row['pan_x'])**2+(fy-row['pan_y'])**2).mean())
    else:
        for k in ['diff','histdist','motion','pan_x','pan_y','zoom','rot','local_motion']: row[k]=0.0
    rows.append(row); prev_g = g; prev_h = hist; i += 1
with open(out, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('frames', i, 'fps', fps)
