# second full pass: every frame, caption band locked from first-pass clean reads
import sys, json, numpy as np, cv2
sys.path.insert(0, '/tmp/claude-0/s/928145969146/scratchpad/tools')
import capmask
src, first, out = sys.argv[1:4]
f1 = json.load(open(first))
boxes = [s['box'] for s in f1['segments'] if s.get('box') and s.get('conf', 0) >= 90 and s['n_frames'] >= 4]
cy = np.median([(b[1]+b[3])/2 for b in boxes]); hh = np.median([b[3]-b[1] for b in boxes])
band = (float(cy - 0.75*hh), float(cy + 0.75*hh))
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)); capmask.setup(W, H, band)
rows = []; segs = []; prev = None; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    keep, box, nc = capmask.caption_mask(f)
    px = int(keep.sum())
    if px < 120: keep = np.zeros_like(keep); box = None
    if prev is not None and (prev.sum() or keep.sum()):
        iou = (keep & prev).sum() / max((keep | prev).sum(), 1)
    else: iou = 1.0 if prev is not None else 0.0
    if prev is None or iou < 0.6: segs.append(dict(start=i, frames=[]))
    segs[-1]['frames'].append((i, px, box))
    rows.append(dict(frame=i, t=round(i/fps,3), px=px, box=box, iou=round(float(iou),3)))
    if px >= 120 and px > segs[-1].get('best_px', 0): segs[-1].update(best_px=px, best_mask=keep.copy(), best_box=box)
    prev = keep; i += 1
out_segs = []
for s in segs:
    fr = [f for f, _, _ in s['frames']]
    d = dict(start_frame=fr[0], end_frame=fr[-1], t0=round(fr[0]/fps,3), t1=round((fr[-1]+1)/fps,3), n_frames=len(fr))
    if 'best_mask' in s: d['text'], d['conf'] = capmask.ocr(s['best_mask']); d['box'] = s['best_box']; d['px'] = s['best_px']
    else: d['text'] = ''; d['conf'] = 0
    out_segs.append(d)
json.dump(dict(fps=fps, W=W, H=H, band=band, frames=rows, segments=out_segs), open(out, 'w'))
print('band', [round(x) for x in band], 'segments', len(out_segs))
