import sys, json, subprocess, numpy as np, cv2
vid, vj, out = sys.argv[1:4]
d = json.load(open(vj)); shots = d['shots']
w, h = 96, 171
raw = subprocess.check_output(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'])
th = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
cells = []
for s in shots:
    a, b = s['start'], s['end']; m = (a+b)//2
    trip = [th[min(a+1,b)].copy(), th[m].copy(), th[max(b-1,a)].copy()]
    block = np.hstack(trip)
    lab = np.zeros((22, block.shape[1], 3), np.uint8)
    cv2.putText(lab, f"S{s['shot']} {s['t0']:.1f}-{s['t1']:.1f}s", (3, 16), 0, 0.5, (255,255,255), 1)
    cells.append(np.vstack([lab, block, np.zeros((4, block.shape[1], 3), np.uint8)]))
cols = 5
rows = [np.hstack(cells[i:i+cols] + [np.zeros_like(cells[0])]*(cols-len(cells[i:i+cols]))) for i in range(0, len(cells), cols)]
per = 4
for p in range(0, len(rows), per):
    cv2.imwrite(f"{out}_{p//per+1:02d}.jpg", np.vstack(rows[p:p+per]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print(len(cells))
