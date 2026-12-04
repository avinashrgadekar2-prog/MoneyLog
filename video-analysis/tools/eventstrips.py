import sys, json, subprocess, numpy as np, cv2
vid, sj, out = sys.argv[1:4]
d = json.load(open(sj)); ev = [e for e in d['events'] if e['type'] != 'flash']
w, h = 64, 114
raw = subprocess.check_output(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'])
th = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
rows = []
for k, e in enumerate(ev):
    idx = list(range(max(e['start']-2,0), min(e['end']+3, len(th))))
    tiles = []
    for i in idx:
        t = th[i].copy()
        if e['start'] <= i <= e['end']: cv2.rectangle(t, (0,0), (w-1,h-1), (0,0,255), 2)
        tiles.append(t)
    strip = np.hstack(tiles)
    lab = np.zeros((h, 150, 3), np.uint8)
    cv2.putText(lab, f"#{k+1} {e['type'][:5]}", (3, 20), 0, 0.5, (255,255,255), 1)
    cv2.putText(lab, f"f{e['start']} n{e['frames']}", (3, 45), 0, 0.5, (255,255,255), 1)
    cv2.putText(lab, f"c{e['pre_post_corr']}", (3, 70), 0, 0.5, (255,255,255), 1)
    strip = np.hstack([lab, strip])
    rows.append(strip)
W = max(r.shape[1] for r in rows)
rows = [np.hstack([r, np.zeros((h, W-r.shape[1], 3), np.uint8)]) for r in rows]
per = 12
for p in range(0, len(rows), per):
    cv2.imwrite(f"{out}_{p//per+1:02d}.jpg", np.vstack(rows[p:p+per]))
print(len(rows))
