import sys, csv, json, subprocess, numpy as np, cv2
cv2.setNumThreads(1)
vid, fcsv, snpz, out = sys.argv[1:5]
r = list(csv.DictReader(open(fcsv)))
col = lambda k: np.array([float(x[k]) for x in r])
sharp, motion, panx, pany, zoom, rot, luma, local = col('sharp'), col('motion'), col('pan_x'), col('pan_y'), col('zoom'), col('rot'), col('luma'), col('local_motion')
z = np.load(snpz); D1 = z['D1'][:,0]; L = z['L']
N = len(r)
fr = subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=avg_frame_rate','-of','csv=p=0',vid]).decode().strip().split('/')
fps = float(fr[0]) / float(fr[1])
w, h = 72, 128
raw = subprocess.check_output(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'])
th = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)[:N]
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(4,4))
G = [cv2.GaussianBlur(cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32),(3,3),0) for t in th]
HS = []
for t in th:
    hsv = cv2.cvtColor(t, cv2.COLOR_BGR2HSV); hh = cv2.calcHist([hsv],[0,1],None,[18,8],[0,180,0,256]); cv2.normalize(hh,hh); HS.append(hh)
def corr(a, b):
    a = G[a]-G[a].mean(); b = G[b]-G[b].mean(); return float((a*b).sum()/(np.sqrt((a*a).sum()*(b*b).sum())+1e-6))
base = np.array([np.median(sharp[max(0,i-48):i+48]) for i in range(N)])
brk = D1 > 0.45
# isolated spikes catch punch-in cuts between similar framings
for i in range(1, N-1):
    if i < 2 or i > N-3: continue
    if D1[i] > 0.25 and D1[i] >= 1.8 * max(D1[i-1], D1[i+1], D1[i-2], D1[i+2], 1e-3): brk[i] = True
events = []; i = 1
while i < N:
    if brk[i]:
        j = i
        while j + 1 < N and brk[j+1]: j += 1
        pre, post = i - 1, min(j, N-1)
        # for runs, compare the last clean frame before with first clean frame after
        post_clean = min(j + 1, N - 1) if j > i else j
        c = corr(pre, post_clean)
        n = j - i + 1
        typ = 'hard_cut' if n == 1 else 'whip_blur'
        if n > 1 and c > 0.5: typ = 'motion_burst'
        seg = slice(i, j+1)
        px, py = float(panx[seg].sum()), float(pany[seg].sum())
        events.append(dict(type=typ, start=i, end=j, t=round(i/fps,3), frames=n, dur_s=round(n/fps,3),
            pre_post_corr=round(c,3), peak_D1=round(float(D1[seg].max()),3),
            min_sharp_ratio=round(float((sharp[seg]/base[seg]).min()),3),
            pan_x_sum=round(px,1), pan_y_sum=round(py,1), zoom_sum=round(float(zoom[seg].sum()),2),
            direction=(('right' if px>0 else 'left') if abs(px)>=abs(py) else ('down' if py>0 else 'up')),
            luma_jump=round(float(luma[min(j+1,N-1)]-luma[i-1]),1)))
        i = j + 1
    else: i += 1
# flashes: luma spike >= 40 above both sides within 3 frames
for i in range(3, N-3):
    if luma[i] - max(luma[i-3], luma[i+3]) >= 40 and luma[i] == luma[i-2:i+3].max():
        events.append(dict(type='flash', start=i, end=i, t=round(i/fps,3), frames=1, luma_peak=round(float(luma[i]),1)))
events.sort(key=lambda e: e['start'])
# decide which breaks are real shot changes (rule calibrated on hand-checked video 1)
for e in events:
    if e['type'] == 'flash': continue
    pre = e['start'] - 1
    # transient test: does the picture come back to the pre-break image within 6 frames?
    back = max(corr(pre, min(e['end'] + k, N-1)) for k in range(1, 7))
    e['return_corr'] = round(back, 3)
    e['hist_pre_post'] = round(float(cv2.compareHist(HS[pre], HS[min(e['end']+1, N-1)], cv2.HISTCMP_BHATTACHARYYA)), 3)
    e['pre_post_corr'] = round(corr(pre, min(e['end']+1, N-1)), 3)
    transient = back > 0.6
    e['is_change'] = bool((not transient) and (e['pre_post_corr'] < 0.30 or (e['frames'] >= 3 and e['min_sharp_ratio'] < 0.10) or e['peak_D1'] > 1.0))
# merge changes closer than 4 frames into one transition
merged = []
for e in [e for e in events if e.get('is_change')]:
    if merged and e['start'] - merged[-1]['end'] <= 4:
        m = merged[-1]; m['end'] = e['end']; m['frames'] = m['end'] - m['start'] + 1; m['dur_s'] = round(m['frames']/fps, 3)
        m['min_sharp_ratio'] = min(m['min_sharp_ratio'], e['min_sharp_ratio']); m['peak_D1'] = max(m['peak_D1'], e['peak_D1'])
        m['pan_x_sum'] += e['pan_x_sum']; m['pan_y_sum'] += e['pan_y_sum']; m['zoom_sum'] += e['zoom_sum']
    else: merged.append(dict(e))
for m in merged:
    m['type'] = 'hard_cut' if (m['frames'] <= 2 and m['min_sharp_ratio'] > 0.35) else 'blur_transition'
    px, py = m['pan_x_sum'], m['pan_y_sum']
    m['direction'] = ('right' if px>0 else 'left') if abs(px)>=abs(py) else ('down' if py>0 else 'up')
for e in events:
    if e['type'] != 'flash' and not e.get('is_change'): e['type'] = 'motion_burst'
events = merged + [e for e in events if (not e.get('is_change')) and e['type'] in ('motion_burst','flash')]
events.sort(key=lambda e: e['start'])
bnd = merged
starts = [0] + [e['end']+1 for e in bnd]; stops = [e['start']-1 for e in bnd] + [N-1]
shots = []
for k, (s, t) in enumerate(zip(starts, stops)):
    if t < s: continue
    seg = slice(s, t+1); n = t - s + 1
    shots.append(dict(shot=len(shots)+1, start=s, end=t, t0=round(s/fps,3), t1=round((t+1)/fps,3), frames=n, dur_s=round(n/fps,3),
        in_transition=(bnd[k-1]['type'] if k>0 else 'start'), out_transition=(bnd[k]['type'] if k<len(bnd) else 'end'),
        start_end_corr=round(corr(s, t),3),
        pan_x_total=round(float(panx[seg].sum()),1), pan_y_total=round(float(pany[seg].sum()),1),
        zoom_total=round(float(zoom[seg].sum()),2), rot_total=round(float(rot[seg].sum()),2),
        mean_motion=round(float(motion[seg].mean()),3), mean_local_motion=round(float(local[seg].mean()),3),
        mean_drift_1s=round(float(L[seg].mean()),3)))
json.dump(dict(fps=fps, n_frames=N, events=events, shots=shots), open(out,'w'), indent=1)
d = np.array([s['dur_s'] for s in shots]); cnt = lambda t: sum(e['type']==t for e in events)
print(f"shots {len(shots)} hard {cnt('hard_cut')} blur {cnt('blur_transition')} burst {cnt('motion_burst')} flash {cnt('flash')} mean {d.mean():.2f}s median {np.median(d):.2f}s")
