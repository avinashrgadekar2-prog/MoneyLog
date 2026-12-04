# Same tools, both videos: original video 1 vs the rebuild. Writes comparison.md
import csv, json, re, subprocess, numpy as np, cv2
S = '/tmp/claude-0/s/928145969146/scratchpad'; R = f'{S}/rebuild01'
def rcsv(p): return list(csv.DictReader(open(p)))
def col(rows, k): return np.array([float(r[k]) for r in rows if r[k] not in ('', 'nan')])
def loud(path):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), float(re.findall(r'LRA:\s+([\d.]+) LU', e)[-1])
def detail(path):
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', 'scale=270:480', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); ed, uc = [], []
    while True:
        b = p.stdout.read(270*480*3)
        if len(b) < 270*480*3: break
        f = np.frombuffer(b, np.uint8).reshape(480, 270, 3); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        ed.append((cv2.Canny(g, 80, 160) > 0).mean()*100); q = (f//8).astype(np.int32); uc.append(len(np.unique(q[..., 0]*1024 + q[..., 1]*32 + q[..., 2])))
    return np.median(ed), np.median(uc)
def crash(cam):
    sc = np.clip(col(cam, 'scale'), 0.6, 1.6); run = d = cz = 0
    for x in list(sc) + [1.0]:
        dd = 1 if x >= 1.04 else (-1 if x <= 1/1.04 else 0)
        if dd and dd == d: run += 1
        else:
            if run >= 3: cz += 1
            run = 1 if dd else 0; d = dd
    return cz
def measure(frames, look, cam, video, shots, trans, caps, dur):
    F, L, Cm = rcsv(frames), rcsv(look), rcsv(cam); mo = col(F, 'motion'); I, LRA = loud(video); ed, uc = detail(video)
    w = sum(len(c['text'].split()) for c in caps); d = [c['t1'] - c['t0'] for c in caps]; wc = col(L, 'weight_cx')
    sl = np.diff(shots + [dur])
    return {'Duration (s)': dur, 'Shots': len(shots), 'Shots per minute': len(shots)/dur*60, 'Median shot length (s)': float(np.median(sl)), 'First shot length (s)': sl[0],
        'Transitions: CUT %': 100*trans.count('CUT')/len(trans), 'Transitions: WHIP/STREAK %': 100*(trans.count('WHIP') + trans.count('STREAK'))/len(trans),
        'Transitions: other %': 100*(len(trans) - trans.count('CUT') - trans.count('WHIP') - trans.count('STREAK'))/len(trans),
        'Crash zooms per minute': crash(Cm)/dur*60,
        'Frames static %': 100*np.mean(mo < 0.3), 'Frames slow %': 100*np.mean((mo >= 0.3) & (mo < 1.5)), 'Frames medium %': 100*np.mean((mo >= 1.5) & (mo < 4)), 'Frames fast %': 100*np.mean(mo >= 4),
        'Mean luma': np.mean(col(F, 'luma')), 'Contrast (luma SD)': np.mean(col(F, 'contrast')), 'Black point p1 (median)': np.median(col(F, 'p1')), 'White point p99 (median)': np.median(col(F, 'p99')),
        '% shadow pixels (<50)': np.mean(col(F, 'shadow_pct')), 'Saturation': np.mean(col(F, 'sat')), 'Lab a*': np.mean(col(F, 'lab_a')), 'Lab b*': np.mean(col(F, 'lab_b')),
        'Shadow tint b*': np.mean(col(F, 'shadow_b')), 'Highlight tint b*': np.mean(col(F, 'high_b')), 'Colourfulness': np.mean(col(L, 'colorfulness')), 'Vignette': np.median(col(L, 'vignette')),
        'Grain': np.median(col(L, 'grain')), 'Sharpness (median)': np.median(col(F, 'sharp')), 'Edge density %': ed, 'Distinct colours per frame': uc,
        '% frames weight in centre third': 100*np.mean((wc >= 1/3) & (wc <= 2/3)),
        'Captions': len(caps), 'Words': w, 'Words per minute': w/(caps[-1]['t1'] - caps[0]['t0'])*60, 'Words per caption': w/len(caps), 'Caption on screen, median (s)': float(np.median(d)),
        'First caption (s)': caps[0]['t0'], '% runtime with caption': 100*sum(d)/dur, 'Loudness (LUFS)': I, 'Loudness range (LU)': LRA}
# original video 1 (verified shots + labels from the analysis)
ver = json.load(open(f'{S}/v01/verified.json')); sc1 = json.load(open(f'{S}/v01/script2.json'))
o = measure(f'{S}/v01/frames.csv', f'{S}/v01/look.csv', f'{S}/v01/camera.csv', f'{S}/v01/v01.mp4', [s['t0'] for s in ver['shots']], [t['label'] for t in ver['transitions']], sc1['captions'], 76.375)
# rebuild (shot list from the edit plan)
cp = json.load(open(f'{R}/captions.json'))['captions']; plan = json.load(open(f'{R}/shots.json'))
r = measure(f'{R}/frames.csv', f'{R}/look.csv', f'{R}/camera.csv', f'{R}/rebuild01.mp4', [s['t0'] for s in plan], [s['tr'] for s in plan[1:]], cp, 76.375)
rows = ['| metric | original (video 1) | rebuild | difference |', '|---|---|---|---|']
for k in o:
    a, b = o[k], r[k]; rows.append(f'| {k} | {a:.2f} | {b:.2f} | {b - a:+.2f} |')
open(f'{R}/comparison.md', 'w').write('\n'.join(rows) + '\n'); print('\n'.join(rows))
