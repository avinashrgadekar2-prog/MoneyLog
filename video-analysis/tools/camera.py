# robust per-frame camera motion: track features, fit similarity transform with RANSAC
import sys, subprocess, csv, numpy as np, cv2
cv2.setNumThreads(1)
vid, out = sys.argv[1:3]
w, h = 360, 640
p = subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'], stdout=subprocess.PIPE)
mask = np.full((h, w), 255, np.uint8); mask[int(h*0.70):int(h*0.90)] = 0  # ignore caption band
prev = None; rows = []; i = 0
while True:
    b = p.stdout.read(w*h)
    if len(b) < w*h: break
    g = np.frombuffer(b, np.uint8).reshape(h, w)
    r = dict(frame=i, scale=1.0, tx=0.0, ty=0.0, rot_deg=0.0, inlier_frac=0.0, n_pts=0)
    if prev is not None:
        pts = cv2.goodFeaturesToTrack(prev, 400, 0.01, 7, mask=mask)
        if pts is not None and len(pts) >= 12:
            nxt, st, err = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, winSize=(21,21), maxLevel=3)
            ok = st.ravel() == 1
            a, bb = pts[ok].reshape(-1,2), nxt[ok].reshape(-1,2)
            if len(a) >= 12:
                M, inl = cv2.estimateAffinePartial2D(a, bb, method=cv2.RANSAC, ransacReprojThreshold=1.5, maxIters=2000, confidence=0.99)
                if M is not None:
                    s = float(np.hypot(M[0,0], M[1,0])); ang = float(np.degrees(np.arctan2(M[1,0], M[0,0])))
                    # translation of frame centre
                    c = np.array([w/2, h/2]); cn = M[:, :2] @ c + M[:, 2]
                    r.update(scale=round(s,5), tx=round(float(cn[0]-c[0]),3), ty=round(float(cn[1]-c[1]),3), rot_deg=round(ang,4),
                             inlier_frac=round(float(inl.mean()),3), n_pts=int(len(a)))
    rows.append(r); prev = g; i += 1
with open(out, 'w', newline='') as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
print('frames', i)
