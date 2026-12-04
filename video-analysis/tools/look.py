# per-frame look metrics + video palette (every frame)
import sys, subprocess, json, numpy as np, cv2, csv
cv2.setNumThreads(1)
vid, out_csv, out_json = sys.argv[1:4]
w, h = 270, 480
raw = subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE)
rng = np.random.default_rng(0)
yy, xx = np.mgrid[0:h, 0:w]
cx, cy = w/2, h/2
rr = np.sqrt(((xx-cx)/cx)**2 + ((yy-cy)/cy)**2)
center = rr < 0.45; corner = rr > 1.15
cap_band = np.zeros((h, w), bool); cap_band[int(h*0.70):int(h*0.90)] = True
rows = []; samples = []; i = 0
while True:
    buf = raw.stdout.read(w*h*3)
    if len(buf) < w*h*3: break
    f = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    # vignette: corner luma / centre luma
    vig = float(g[corner].mean() / max(g[center].mean(), 1))
    # grain: std of high-pass residual in flat regions
    blur = cv2.GaussianBlur(g, (0,0), 1.5); hp = g - blur
    gx = cv2.Sobel(blur, cv2.CV_32F, 1, 0); gy = cv2.Sobel(blur, cv2.CV_32F, 0, 1); mag = np.sqrt(gx**2+gy**2)
    flat = mag < np.percentile(mag, 40)
    grain = float(hp[flat].std())
    # light direction: luminance-weighted mean gradient on heavily blurred image (low-frequency shading)
    lb = cv2.GaussianBlur(g, (0,0), 25)
    lgx = cv2.Sobel(lb, cv2.CV_32F, 1, 0, ksize=5); lgy = cv2.Sobel(lb, cv2.CV_32F, 0, 1, ksize=5)
    mgx, mgy = float(lgx.mean()), float(lgy.mean())
    light_angle = float(np.degrees(np.arctan2(-mgy, mgx)))  # direction brightness increases toward; 90 = top
    light_strength = float(np.hypot(mgx, mgy))
    # bright-region centroid (where the light pools)
    top = g > np.percentile(g, 90)
    bx, by = (float(xx[top].mean()/w), float(yy[top].mean()/h)) if top.any() else (0.5, 0.5)
    # visual weight: edge-density centroid excluding caption band
    e = cv2.Canny(f, 80, 160).astype(np.float32); e[cap_band] = 0
    tot = e.sum()
    ex, ey = (float((e*xx).sum()/tot/w), float((e*yy).sum()/tot/h)) if tot > 0 else (0.5, 0.5)
    # symmetry: correlation of image with its mirror
    a = g - g.mean(); b = a[:, ::-1]; sym = float((a*b).sum() / ((a*a).sum()+1e-6))
    # depth of field proxy: sharpness of centre third vs top 20% (background) and edges
    lap = cv2.Laplacian(g, cv2.CV_32F)
    s_c = float(lap[int(h*0.25):int(h*0.65), int(w*0.2):int(w*0.8)].var()); s_t = float(lap[:int(h*0.2)].var())
    dof = float(s_c / max(s_t, 1e-3))
    # colourfulness (Hasler-Susstrunk)
    B, Gc, R = [f[...,k].astype(np.float32) for k in range(3)]
    rg = R - Gc; yb = 0.5*(R+Gc) - B
    colorful = float(np.sqrt(rg.std()**2 + yb.std()**2) + 0.3*np.sqrt(rg.mean()**2 + yb.mean()**2))
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    neutral = float((hsv[...,1] < 40).mean()*100)
    rows.append(dict(frame=i, vignette=round(vig,4), grain=round(grain,3), light_angle=round(light_angle,1), light_strength=round(light_strength,3),
        bright_cx=round(bx,3), bright_cy=round(by,3), weight_cx=round(ex,3), weight_cy=round(ey,3), symmetry=round(sym,3),
        dof_ratio=round(dof,3), colorfulness=round(colorful,2), neutral_pct=round(neutral,2)))
    # palette samples: 400 px per frame, excluding caption band
    idx = rng.integers(0, h*w, 600); idx = idx[~cap_band.reshape(-1)[idx]][:400]
    samples.append(f.reshape(-1,3)[idx])
    i += 1
with open(out_csv, 'w', newline='') as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
S = np.concatenate(samples).astype(np.float32)
lab = cv2.cvtColor(S.reshape(-1,1,3).astype(np.uint8), cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32)
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 50, 0.5)
_, lbl, cen = cv2.kmeans(lab, 10, None, crit, 3, cv2.KMEANS_PP_CENTERS)
cnt = np.bincount(lbl.ravel(), minlength=10) / len(lbl)
cen_bgr = cv2.cvtColor(cen.reshape(-1,1,3).astype(np.uint8), cv2.COLOR_LAB2BGR).reshape(-1,3)
pal = sorted([dict(hex='#%02X%02X%02X' % (int(c[2]),int(c[1]),int(c[0])), share_pct=round(float(p)*100,2),
    L=round(float(l[0])*100/255,1), a=round(float(l[1])-128,1), b=round(float(l[2])-128,1)) for c, p, l in zip(cen_bgr, cnt, cen)], key=lambda d: -d['share_pct'])
hsvS = cv2.cvtColor(S.reshape(-1,1,3).astype(np.uint8), cv2.COLOR_BGR2HSV).reshape(-1,3)
sat = hsvS[:,1] >= 40
hb = np.histogram(hsvS[sat,0].astype(int)*2, bins=12, range=(0,360))[0]
hue = {f'{k*30:03d}-{k*30+30:03d}': round(float(v)/len(hsvS)*100,2) for k, v in enumerate(hb)}
hue['neutral(<40 sat)'] = round(float((~sat).mean()*100),2)
json.dump(dict(palette=pal, hue_distribution_pct=hue, n_samples=int(len(S))), open(out_json,'w'), indent=1)
print('frames', i)
