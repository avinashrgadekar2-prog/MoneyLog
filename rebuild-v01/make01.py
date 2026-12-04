# Rebuild of video 1's story (Basil I) with original script + code-drawn art, edited to the measured style.
import os, re, json, math, subprocess, wave, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
OUT = os.path.dirname(os.path.abspath(__file__)); os.chdir(OUT)
W, H, FPS = 1080, 1920, 24; K = 2
DUR = 76.375; N = int(round(DUR*FPS))                   # same runtime as the original
rng = np.random.default_rng(11)
# ---------------------------------------------------------------- narration (flite placeholder voice) + caption timing
SCRIPT = json.load(open('script.json')); T0 = 3/FPS; TAIL = 0.6; GAP = 0.10
segs = []
for i, (_, spoken) in enumerate(SCRIPT):
    p = f'{OUT}/vo_{i:02d}.wav'
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f"flite=text='{spoken.replace(chr(39), '')}':voice=rms", '-ar', '48000', '-ac', '1', p], check=True)
    segs.append(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout))
SPAN = DUR - T0 - TAIL; tempo = (sum(segs) + GAP*(len(segs)-1))/SPAN
def chunk(words):
    out, cur = [], []
    for k, w in enumerate(words):
        cur.append(w); left = len(words) - k - 1
        if (w[-1] in '.,!?:' and len(cur) >= 1) or len(cur) == 3 or (len(cur) == 2 and left == 2):
            if left == 1 and len(cur) < 3: continue
            out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur))
    return out
def syl(w): return max(1, len(re.findall(r'[aeiouy]+', w.lower())))
EXP = {'867,': 'eight sixty seven', '189': 'one hundred and eighty nine', 'co-emperor.': 'co emperor'}
capt = []; sent_t = []; t = T0
for i, (txt, spoken) in enumerate(SCRIPT):
    d = segs[i]/tempo; chunks = chunk(txt.split()); tot = sum(syl(w) for x in chunks for y in x.split() for w in EXP.get(y, y).split()); acc = t
    sent_t.append((t, t + d))
    for ci, ch in enumerate(chunks):
        n = sum(syl(w) for y in ch.split() for w in EXP.get(y, y).split()); dd = d*n/tot
        capt.append(dict(text=ch, t0=round(acc, 3), t1=round(acc + dd - 2/FPS, 3), sent=i, idx=ci)); acc += dd
    t += d + GAP
capt[-1]['t1'] = round(min(DUR - 0.25, capt[-1]['t1'] + 0.3), 3)
json.dump(dict(captions=capt, tempo=tempo), open('captions.json', 'w'), indent=1)
def cap_t(sent, idx=0): return next(c['t0'] for c in capt if c['sent'] == sent and c['idx'] == idx)
def word_t(sent, word):   # start of the caption that contains `word` in sentence `sent`
    return next(c['t0'] for c in capt if c['sent'] == sent and word in c['text'])
print('voice', round(sum(segs), 1), 's -> tempo', round(tempo, 3), '| captions', len(capt))
# ---------------------------------------------------------------- shot list: (scene, start time, transition in, move, focus, crash word)
# move: 'in' push-in, 'out' pull-out, 'pan' lateral; focus = (cx, cy) design px; crash = (sent, word) to crash-zoom on, crash focus
SH = [
 ('horse',     0.0,                    None,   'out', (560, 1250), (0, 'groom'),      (260, 1150)),
 ('horse',     word_t(0, 'wrestles'),  'CUT',  'in',  (520, 1050), None,              None),
 ('emp_cu',    cap_t(1),               'WHIP', 'in',  (540, 880),  (1, 'whole'),      (540, 840)),
 ('hire',      cap_t(2),               'CUT',  'out', (540, 1150), None,              None),
 ('basil_cu',  cap_t(3),               'ZOOM', 'in',  (540, 900),  (3, 'fearless'),   (560, 860)),
 ('door',      cap_t(4),               'WHIP', 'in',  (540, 1250), (4, 'sleeps'),     (520, 1520)),
 ('wedding',   cap_t(5),               'CUT',  'out', (540, 1100), (5, 'mistress'),   (780, 1010)),
 ('throne',    cap_t(6),               'WHIP', 'in',  (540, 1150), None,              None),
 ('bardas_cu', cap_t(7),               'CUT',  'in',  (540, 880),  (7, 'really'),     (520, 850)),
 ('whisper',   cap_t(8),               'WHIP', 'in',  (450, 880),  (8, 'throne'),     (620, 860)),
 ('tent',      cap_t(9),               'CUT',  'out', (560, 1150), None,              None),
 ('emp_shock', word_t(9, 'cuts'),      'WHIP', 'in',  (540, 860),  None,              None),
 ('crown',     cap_t(10),              'ZOOM', 'out', (540, 900),  (10, 'crowned'),   (540, 760)),
 ('drinking',  cap_t(11),              'CUT',  'in',  (540, 1100), (11, 'favourite'), (790, 900)),
 ('basil_dark',cap_t(12),              'WHIP', 'in',  (560, 880),  (12, 'old'),       (600, 860)),
 ('feast',     cap_t(13),              'CUT',  'out', (540, 1300), None,              None),
 ('lock',      cap_t(14),              'WHIP', 'in',  (540, 960),  (14, 'broken'),    (580, 930)),
 ('bed',       cap_t(15),              'CUT',  'in',  (420, 1200), None,              None),
 ('doorway',   word_t(15, 'best'),     'ZOOM', 'in',  (540, 820),  None,              None),
 ('shadow',    word_t(15, 'armed'),    'CUT',  'in',  (540, 1150), None,              None),
 ('dawn',      cap_t(16),              'WHIP', 'out', (540, 1150), (16, 'only'),      (540, 1000)),
 ('dynasty',   cap_t(17),              'WHIP', 'out', (540, 1000), (17, '189'),       (540, 1000)),
]
starts = [int(round(s[1]*FPS)) for s in SH] + [N]
SHOTS = [dict(scene=s[0], a=starts[i], b=starts[i+1], tr=s[2], move=s[3], focus=s[4],
              crash=(int(round(word_t(*s[5])*FPS)) if s[5] else None), cfocus=s[6]) for i, s in enumerate(SH)]
print('shots', len(SHOTS), 'lengths', [round((x['b'] - x['a'])/FPS, 2) for x in SHOTS])
json.dump([dict(scene=s['scene'], t0=round(s['a']/FPS, 3), tr=s['tr'] or 'START', move=s['move'], crash_t=round(s['crash']/FPS, 3) if s['crash'] is not None else None) for s in SHOTS], open('shots.json', 'w'), indent=1)
if os.environ.get('PLAN_ONLY'): raise SystemExit
# ---------------------------------------------------------------- art (cached)
import story_art as A
need = sorted({s['scene'] for s in SHOTS}); POSES = 2
cache = 'art01_cache.npz'
if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime('story_art.py'):
    z = np.load(cache); ART = {n: [z[f'{n}_{p}'] for p in range(POSES)] for n in need}
else:
    def _r(job): return job, A.SCENES[job[0]](job[1])
    with Pool(4) as pl: res = pl.map(_r, [(n, p) for n in need for p in range(POSES)])
    ART = {n: [None]*POSES for n in need}
    for (n, p), im in res: ART[n][p] = im
    np.savez(cache, **{f'{n}_{p}': ART[n][p] for n in need for p in range(POSES)})
print('art ready')
# ---------------------------------------------------------------- camera
def ease(x): x = min(1, max(0, x)); return x*x*(3 - 2*x)
def cam(f):
    i = next(k for k, s in enumerate(SHOTS) if s['a'] <= f < s['b']); s = SHOTS[i]; L = s['b'] - s['a']; t = (f - s['a'])/max(1, L - 1)
    cx, cy = s['focus']
    if s['move'] == 'in': sc = 1.05 + 0.30*t; cx += 30*math.sin(f/9); cy += -40*t
    elif s['move'] == 'out': sc = 1.40 - 0.30*ease(t)**0.8; cy += 40*t; cx += -30*math.sin(f/11)
    else: sc = 1.15; cx += -120 + 240*t
    if s['crash'] is not None and f >= s['crash']:
        e = ease((f - s['crash'])/8); sc *= 1 + 0.55*e; cx = cx + (s['cfocus'][0] - cx)*e; cy = cy + (s['cfocus'][1] - cy)*e
    if f >= N - 12: return cam(N - 13)
    return s['scene'], sc, cx, cy, i
def render_cam(scene, sc, cx, cy, pose):
    src = ART[scene][pose]; vis_w, vis_h = W/sc, H/sc
    cx = min(max(cx, vis_w/2), W - vis_w/2) if vis_w < W else W/2; cy = min(max(cy, vis_h/2), H - vis_h/2) if vis_h < H else H/2   # never show past the art edge
    m = np.float32([[sc/K, 0, W/2 - cx*sc], [0, sc/K, H/2 - cy*sc]])
    return cv2.warpAffine(src, m, (W, H), flags=cv2.INTER_AREA if sc < K else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# ---------------------------------------------------------------- grade (targets: video 1 measured values)
yy, xx = np.mgrid[0:H, 0:W]; rr = np.sqrt(((xx - W/2)/(W/2))**2 + ((yy - H/2)/(H/2))**2)
VIG = (1 - 0.16*np.clip(rr - 0.35, 0, None)**1.6)[..., None].astype(np.float32)
def grade(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32); L = lab[..., 0]/255
    lab[..., 0] = 128 + (lab[..., 0] - 128)*1.12; lab[..., 1:] = 128 + (lab[..., 1:] - 128)*1.22
    lab[..., 2] += (-6*(1 - L)**2 + 5*L**2); lab[..., 1] += 3*L**2
    out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)*VIG
    out = cv2.GaussianBlur(out, (0, 0), 1.0)
    out += rng.normal(0, 3.0, (H, W, 1)).astype(np.float32) + rng.normal(0, 1.6, (H, W, 3)).astype(np.float32)
    return np.clip(out, 0, 255).astype(np.uint8)
# ---------------------------------------------------------------- captions (measured: #E2B602 fill, black outline, 70 px, centre y 80%)
FONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; CAPFONT = 71
def caption(img, f):
    tt = f/FPS; c = next((c for c in capt if c['t0'] <= tt < c['t1']), None)
    if not c: return img
    k = int(round((tt - c['t0'])*FPS)); sc = 0.85 if k == 0 else 1.0
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil)
    d.text((W/2, H*0.80), c['text'], font=ImageFont.truetype(FONT, int(CAPFONT*sc)), fill=(0xE2, 0xB6, 0x02), anchor='mm', stroke_width=int(9*sc), stroke_fill=(0, 0, 0))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
# ---------------------------------------------------------------- particles: dust (day) / embers (night), animated on twos
NIGHT = {'door', 'whisper', 'emp_shock', 'drinking', 'basil_dark', 'feast', 'bed', 'tent', 'shadow', 'doorway'}
PX = rng.uniform(0, W, 50); PY = rng.uniform(0, H, 50); PV = rng.uniform(3, 9, 50); PR = rng.uniform(2, 6, 50)
def particles(img, f, scene):
    ff = (f//2)*2; col = (90, 170, 250) if scene in NIGHT else (200, 225, 240)
    for i in range(50):
        y = (PY[i] - PV[i]*ff*(1 if scene in NIGHT else -0.3)) % H; x = (PX[i] + 25*math.sin(ff/13 + i)) % W
        cv2.circle(img, (int(x), int(y)), int(PR[i]), col, -1, cv2.LINE_AA)
    return img
# ---------------------------------------------------------------- render
os.makedirs('frames', exist_ok=True)
TR = {s['a']: s['tr'] for s in SHOTS if s['tr']}
for f in range(N):
    scene, sc, cx, cy, i = cam(f); pose = (min(f, N - 13)//2) % POSES
    img = render_cam(scene, sc, cx, cy, pose)
    for tf, kind in TR.items():
        if kind == 'WHIP' and tf - 3 <= f < tf + 2:
            k = f - (tf - 3); off = [140, 420, 900, -420, -140][k]; ks = [61, 121, 181, 121, 61][k]
            img = cv2.filter2D(np.roll(img, off, axis=1), -1, np.ones((1, ks), np.float32)/ks)
        if kind == 'ZOOM' and tf - 3 <= f < tf + 3:
            k = f - (tf - 3); z = [1.15, 1.5, 2.2, 1.6, 1.25, 1.08][k]; img = render_cam(scene, sc*z, cx, cy, pose); acc = img.astype(np.float32)
            for jj in range(1, 6):
                o = int(H*0.0125*jj), int(W*0.0125*jj); acc += cv2.resize(img, None, fx=1 + 0.025*jj, fy=1 + 0.025*jj)[o[0]:o[0] + H, o[1]:o[1] + W].astype(np.float32)
            img = (acc/6).astype(np.uint8)
    img = particles(img, min(f, N - 13), scene)
    cv2.imwrite(f'frames/{f:04d}.png', caption(grade(img), f))
print('frames done')
# ---------------------------------------------------------------- sound: voice + 110 bpm bass bed with dynamics + whooshes + impacts -> -16.1 LUFS (video 1)
sr = 48000; n = int(sr*DUR); tt = np.arange(n)/sr; bed = np.zeros(n); beat = 60/110
for b in np.arange(0, DUR, beat):
    i = int(b*sr); L_ = int(0.25*sr); x = np.arange(min(L_, n - i))/sr; bed[i:i + len(x)] += np.sin(2*np.pi*(48 + 80*np.exp(-x*30))*x)*np.exp(-x*9)*0.8
roots = [55.0, 55.0, 43.65, 49.0]
for k in range(int(DUR/2.18) + 1):
    i0, i1 = int(k*2.18*sr), min(n, int((k + 1)*2.18*sr)); x = tt[i0:i1]; r_ = roots[k % 4]
    bed[i0:i1] += 0.35*np.sin(2*np.pi*r_*x) + 0.12*np.sin(2*np.pi*2*r_*x)
bed += sum(np.sin(2*np.pi*f0*tt) for f0 in (220, 261.6, 329.6))*0.025*(0.6 + 0.4*np.sin(2*np.pi*0.2*tt))
for s in SHOTS:
    if s['tr'] in ('WHIP', 'ZOOM'):
        i = int((s['a']/FPS - 0.15)*sr); L2 = int(0.35*sr); nz = np.convolve(rng.normal(0, 1, L2), np.ones(12)/12, 'same')*np.sin(np.linspace(0, np.pi, L2))**2*0.9; bed[i:i + L2] += nz[:max(0, min(L2, n - i))]
for tim in (cap_t(11), word_t(15, 'armed'), cap_t(16)):                           # impacts: 'But', the murder, dawn
    i = int(tim*sr); L2 = int(0.9*sr); x = np.arange(L2)/sr; bed[i:i + L2] += 1.5*np.sin(2*np.pi*(38 + 60*np.exp(-x*14))*x)*np.exp(-x*4)
env = np.interp(tt, [0, 20, 30, 40, 52, 58, 64, 70, DUR], [0.8, 0.9, 0.7, 1.0, 0.6, 1.3, 1.5, 1.0, 1.4]); bed *= env; bed /= np.abs(bed).max()
def wwav(p, x):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes())
wwav('bed.wav', bed)
parts = []
for i in range(len(segs)):
    parts.append(f'vo_{i:02d}.wav')
    if i < len(segs) - 1:
        g = f'gap.wav'
        if not os.path.exists(g): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', f'{GAP*tempo:.4f}', g], check=True)
        parts.append(g)
open('vo_list.txt', 'w').write(''.join(f"file '{OUT}/{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'vo_list.txt', '-af', f'atempo={tempo:.4f},adelay={int(T0*1000)},apad', '-t', str(DUR), 'voice.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'voice.wav', '-i', 'bed.wav', '-filter_complex',
    '[0]highpass=f=90,acompressor=threshold=-18dB:ratio=2[v];[1]volume=0.30[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-16.1:TP=-1.0:LRA=6,aresample=48000', '-ac', '2', 'mix.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-i', 'frames/%04d.png', '-i', 'mix.wav', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '3666k', '-maxrate', '5000k',
    '-bufsize', '7300k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'rebuild01.mp4'], check=True)
print('video done')
