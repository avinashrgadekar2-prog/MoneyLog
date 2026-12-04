# per-frame structural discontinuity signals, saved to struct.npz
import sys, subprocess, numpy as np, cv2
cv2.setNumThreads(1)
vid, out = sys.argv[1], sys.argv[2]
w, h = 72, 128
raw = subprocess.check_output(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'])
th = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
N = len(th)
G = np.stack([cv2.GaussianBlur(cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32),(3,3),0) for t in th])
E = np.stack([cv2.Canny(cv2.cvtColor(t, cv2.COLOR_BGR2GRAY), 60, 140).astype(np.float32)/255 for t in th])
LAB = np.stack([cv2.cvtColor(t, cv2.COLOR_BGR2LAB).astype(np.float32) for t in th])
def corr(a, b):
    a = a - a.mean(); b = b - b.mean(); return float((a*b).sum() / (np.sqrt((a*a).sum()*(b*b).sum()) + 1e-6))
def d(i, j):
    # 1-corr on grayscale, mean Lab distance, edge overlap
    c = 1 - corr(G[i], G[j])
    lab = float(np.linalg.norm(LAB[i]-LAB[j], axis=2).mean())
    ei = cv2.dilate(E[i], np.ones((3,3))); ej = cv2.dilate(E[j], np.ones((3,3)))
    inter = (ei*ej).sum(); uni = ((ei+ej)>0).sum()
    eo = 1 - inter/max(uni,1)
    return c, lab, eo
D1 = np.zeros((N, 3)); D3 = np.zeros((N, 3))
for i in range(1, N):
    D1[i] = d(i-1, i)
    D3[i] = d(max(i-3,0), min(i+2, N-1))   # wider window across boundary
np.savez(out, D1=D1, D3=D3)
print('ok', N)
# long-window drift (1 s span)
L = np.zeros(N)
for i in range(N):
    a, b = max(i-12, 0), min(i+12, N-1)
    L[i] = 1 - corr(G[a], G[b])
np.savez(out, D1=D1, D3=D3, L=L)
