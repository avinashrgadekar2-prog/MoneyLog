import sys, json, subprocess, numpy as np, cv2
vid, vj, out = sys.argv[1:4]
shots = json.load(open(vj))['shots']
w, h = 150, 267
raw = subprocess.check_output(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'])
th = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
cells = []
for s in shots:
    m = (s['start'] + s['end']) // 2
    c = th[m].copy()
    cv2.rectangle(c, (0,0), (44,18), (0,0,0), -1)
    cv2.putText(c, f"S{s['shot']}", (2, 14), 0, 0.5, (255,255,255), 1)
    cells.append(c)
cols = 9
while len(cells) % cols: cells.append(np.zeros_like(cells[0]))
rows = [np.hstack(cells[i:i+cols]) for i in range(0, len(cells), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
print(len(shots))
