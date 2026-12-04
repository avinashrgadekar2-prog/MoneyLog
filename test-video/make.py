# 10-second test video built from the measured style targets (STYLE_BIBLE.md / SCRIPT_FORMULA.md).
# Original art drawn in code; original script; narration = offline flite voice (placeholder).
import os, json, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, N = 1080, 1920, 24, 240
K = 2            # scene art resolution = 2x design space (room for push-ins)
SS = 2           # supersampling for anti-aliased line art
rng = np.random.default_rng(7)
# ---------- measured targets ----------
PAL = dict(navy='#2A2F45', ink='#101218', blue='#364B7D', violet='#737090', brown='#54443E', skin='#E69281', skin_sh='#936355',
           lav='#A1A9C4', cream='#E7C5B6', orange='#D76D4E', blue2='#3962B0', gold='#E0AC5C')
CAP_FILL = '#E2B602'; CAP_BOX_H = 70; CAP_CY = 0.80     # measured caption fill, height (px), centre y
OUTLINE = 7                                             # line-art outline in design px
FONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
def rgb(h):
    if isinstance(h, tuple): return h
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def shade(h, f): return tuple(int(max(0, min(255, c*f))) for c in rgb(h))
# ---------- drawing helpers (design coords, 1080x1920) ----------
class Art:
    def __init__(s, bg):
        s.S = K*SS; s.im = Image.new('RGB', (W*s.S, H*s.S), rgb(bg) if isinstance(bg, str) else bg); s.d = ImageDraw.Draw(s.im)
    def P(s, pts): return [(x*s.S, y*s.S) for x, y in pts]
    def poly(s, pts, fill, ow=OUTLINE):
        s.d.polygon(s.P(pts), fill=rgb(fill) if isinstance(fill, str) else fill)
        if ow: s.d.line(s.P(pts + [pts[0]]), fill=rgb(PAL['ink']), width=int(ow*s.S), joint='curve')
    def ell(s, x0, y0, x1, y1, fill, ow=OUTLINE):
        s.d.ellipse([x0*s.S, y0*s.S, x1*s.S, y1*s.S], fill=rgb(fill) if isinstance(fill, str) else fill, outline=rgb(PAL['ink']) if ow else None, width=int(ow*s.S))
    def rect(s, x0, y0, x1, y1, fill, ow=OUTLINE, r=0):
        s.d.rounded_rectangle([x0*s.S, y0*s.S, x1*s.S, y1*s.S], radius=r*s.S, fill=rgb(fill) if isinstance(fill, str) else fill, outline=rgb(PAL['ink']) if ow else None, width=int(ow*s.S))
    def line(s, pts, col=None, w=OUTLINE):
        s.d.line(s.P(pts), fill=rgb(col or PAL['ink']), width=int(w*s.S), joint='curve')
    def text(s, x, y, t, size, col, font=FONT, anchor='mm', stroke=0):
        f = ImageFont.truetype(font, int(size*s.S)); s.d.text((x*s.S, y*s.S), t, font=f, fill=rgb(col), anchor=anchor, stroke_width=int(stroke*s.S), stroke_fill=rgb(PAL['ink']))
    def grad(s, top, bot, y0=0, y1=H):
        a, b = np.array(rgb(top), float), np.array(rgb(bot), float); arr = np.array(s.im)
        ys = np.linspace(0, 1, int((y1-y0)*s.S))[:, None]; arr[int(y0*s.S):int(y0*s.S)+len(ys)] = (a + (b-a)*ys)[:, None, :].astype(np.uint8)
        s.im = Image.fromarray(arr); s.d = ImageDraw.Draw(s.im)
    def done(s): return cv2.cvtColor(np.array(s.im.resize((W*K, H*K), Image.LANCZOS)), cv2.COLOR_RGB2BGR)
def coin(a, cx, cy, r, mark=True):
    a.ell(cx-r, cy-r*0.42+10, cx+r, cy+r*0.42+10, shade(PAL['gold'], 0.62))
    a.ell(cx-r, cy-r*0.42, cx+r, cy+r*0.42, PAL['gold'])
    a.ell(cx-r*0.72, cy-r*0.28, cx+r*0.72, cy+r*0.28, shade(PAL['gold'], 1.12), ow=OUTLINE*0.5)
    if mark: a.text(cx, cy, 'B', r*0.42, PAL['brown'])
def man(a, cx, base, pose):
    """original character: young programmer in a blue hoodie, waist up; pose 0..3 (on twos)"""
    hand_dy = [0, -34, 14, -22][pose]; hb = [0, -10, 4, -14][pose]; base = base + hb; blink = pose == 3
    a.poly([(cx-300, base), (cx-250, base-380), (cx-120, base-470), (cx+120, base-470), (cx+250, base-380), (cx+300, base)], PAL['blue2'])
    a.poly([(cx-250, base-380), (cx-120, base-470), (cx-60, base-300), (cx-200, base-120)], shade(PAL['blue2'], 0.7), ow=0)      # hoodie shadow, cool side
    a.poly([(cx-70, base-470), (cx+70, base-470), (cx+40, base-410), (cx-40, base-410)], PAL['skin_sh'])                       # neck
    a.ell(cx-150, base-800, cx+150, base-440, PAL['skin'])                                                                     # head
    a.poly([(cx-150, base-640), (cx-160, base-760), (cx-60, base-830), (cx+90, base-825), (cx+165, base-740), (cx+150, base-650), (cx+90, base-720), (cx-40, base-735), (cx-110, base-690)], PAL['ink'])  # hair
    a.poly([(cx+60, base-520), (cx+150, base-600), (cx+145, base-520), (cx+80, base-470)], PAL['skin_sh'], ow=0)                # warm screen light / jaw shadow
    for ex in (-62, 62):                                                                                                       # glasses + eyes
        a.rect(cx+ex-52, base-650, cx+ex+52, base-585, PAL['lav'], ow=OUTLINE*0.8, r=16)
        if blink: a.line([(cx+ex-24, base-617), (cx+ex+24, base-617)], w=6)
        else: a.ell(cx+ex-13, base-632, cx+ex+13, base-602, PAL['ink'], ow=0)
    a.line([(cx-10, base-585), (cx+10, base-585)], w=5); a.line([(cx-40, base-520), (cx+40, base-512)], w=7)                  # nose, mouth
    for hx in (-170, 170):                                                                                                     # hands on keyboard
        a.ell(cx+hx-60, base-60+hand_dy*(1 if hx < 0 else -1), cx+hx+60, base+20+hand_dy*(1 if hx < 0 else -1), PAL['skin'])
# ---------- scenes ----------
def scene1(pose):      # MS, night room, laptop glow (push-in)
    a = Art(PAL['navy']); a.grad(PAL['navy'], shade(PAL['navy'], 0.6))
    a.rect(620, 250, 980, 760, PAL['blue'], r=8); a.ell(820, 320, 920, 420, PAL['cream'], ow=4)                               # window + moon
    a.line([(800, 250), (800, 760)], w=7); a.line([(620, 505), (980, 505)], w=7)
    for x, y in [(680, 340), (720, 600), (900, 650), (660, 460)]: a.ell(x-5, y-5, x+5, y+5, PAL['lav'], ow=0)
    a.rect(60, 330, 300, 700, PAL['violet'], r=6); [a.rect(80+i*55, 360, 120+i*55, 670, [PAL['orange'], PAL['gold'], PAL['blue2'], PAL['skin_sh']][i], ow=4) for i in range(4)]  # shelf of books
    man(a, 540, 1500, pose)
    a.poly([(0, 1380), (1080, 1380), (1080, 1920), (0, 1920)], PAL['brown'])                                                  # desk
    a.poly([(300, 1400), (780, 1400), (850, 1520), (230, 1520)], PAL['lav'])                                                  # laptop base
    a.poly([(290, 1010), (790, 1010), (780, 1400), (300, 1400)], shade(PAL['lav'], 0.55))                                       # laptop lid (back to us)
    a.ell(500, 1170, 580, 1240, shade(PAL['lav'], 0.8), ow=4)
    glow = Image.new('L', a.im.size, 0); ImageDraw.Draw(glow).ellipse([380*a.S, 700*a.S, 700*a.S, 1100*a.S], fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(60*a.S)); a.im = Image.composite(Image.new('RGB', a.im.size, rgb(PAL['gold'])), a.im, glow); a.d = ImageDraw.Draw(a.im)
    for j, y in enumerate((1500, 1420)):                                                                                       # two pizza boxes on the desk
        a.poly([(670, y), (950, y), (965, y+80), (655, y+80)], shade(PAL['orange'], 0.75 if j == 0 else 0.9))
        a.poly([(670, y), (950, y), (940, y-25), (680, y-25)], shade(PAL['cream'], 0.95))
    a.ell(735, 1300, 885, 1400, PAL['gold']); a.ell(745, 1308, 875, 1392, PAL['orange'], ow=0)
    for x, y in [(780, 1335), (835, 1350), (805, 1370)]: a.ell(x-14, y-10, x+14, y+10, PAL['skin_sh'], ow=3)
    for i in range(4): coin(a, 150, 1560-i*40, 85, mark=(i == 3))                                                              # bitcoin stack beside laptop
    return a.done()
def scene2(pose):      # CU, two pizza boxes + bitcoin stack on a blue burst (pull-out)
    a = Art(PAL['blue'])
    for k in range(18):
        th = k*math.pi/9 + pose*0.03
        a.poly([(540, 900), (540+1700*math.cos(th), 900+1700*math.sin(th)), (540+1700*math.cos(th+0.17), 900+1700*math.sin(th+0.17))], PAL['blue2'] if k % 2 else PAL['blue'], ow=0)
    a.poly([(120, 1150), (960, 1150), (1000, 1330), (80, 1330)], shade(PAL['orange'], 0.75))                                  # bottom box
    a.poly([(80, 1330), (1000, 1330), (1000, 1420), (80, 1420)], shade(PAL['orange'], 0.55))
    a.poly([(140, 980), (940, 980), (980, 1150), (100, 1150)], PAL['cream'])                                                  # open top box
    a.ell(170, 860, 910, 1180, PAL['gold'])                                                                                   # pizza
    a.ell(210, 890, 870, 1150, shade(PAL['orange'], 1.1), ow=0)
    for x, y in [(330, 960), (500, 930), (680, 970), (420, 1060), (620, 1080), (760, 1040), (300, 1060)]:
        a.ell(x-42, y-30, x+42, y+30, PAL['skin_sh'], ow=4)
    a.poly([(140, 980), (940, 980), (900, 560), (180, 560)], PAL['cream'])                                                    # lid
    a.text(540, 760, 'x2', 150, PAL['orange'], stroke=6)
    for i in range(7): coin(a, 220, 1600-i*58 - (8 if (pose + i) % 2 else 0), 120, mark=(i == 6))                            # coin stacks
    for i in range(5): coin(a, 860, 1620-i*58, 120, mark=(i == 4))
    a.text(540, 1700, '10,000', 120, PAL['gold'], stroke=8)
    return a.done()
def scene3(pose):      # INS, receipt on a dark desk (push-in)
    a = Art(PAL['ink']); a.grad(PAL['brown'], PAL['ink'])
    a.poly([(240, 330), (860, 300), (900, 1600), (260, 1640)], shade(PAL['ink'], 1.6), ow=0)                                  # shadow
    pts = [(200, 280), (840, 260), (860, 1560)] + [(860 - i*40, 1560 + (18 if i % 2 else 0)) for i in range(1, 17)]
    a.poly(pts, PAL['cream'])
    a.text(525, 400, 'PIZZA SHOP', 70, PAL['ink'], MONO); a.text(525, 480, 'MAY 22, 2010', 50, PAL['brown'], MONO)
    a.line([(260, 560), (800, 560)], PAL['brown'], 5)
    a.text(270, 660, 'LARGE PIZZA x2', 52, PAL['ink'], MONO, 'lm')
    a.text(270, 740, 'PAID IN:', 52, PAL['ink'], MONO, 'lm'); a.text(800, 810, '10,000 BTC', 60, PAL['orange'], MONO, 'rm')
    a.line([(260, 870), (800, 870)], PAL['brown'], 5)
    a.text(270, 960, 'VALUE', 64, PAL['ink'], MONO, 'lm'); a.text(800, 960, '$41', 110, PAL['ink'], MONO, 'rm')
    st = Image.new('RGBA', (560*a.S, 230*a.S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([10*a.S, 10*a.S, 550*a.S, 220*a.S], radius=24*a.S, outline=rgb(PAL['orange']) + (235,), width=14*a.S)
    sd.text((280*a.S, 115*a.S), 'PAID', font=ImageFont.truetype(FONT, 150*a.S), fill=rgb(PAL['orange']) + (235,), anchor='mm')
    st = st.rotate(14 + pose, expand=True, resample=Image.BICUBIC); a.im.paste(st, (int(250*a.S), int(1060*a.S)), st); a.d = ImageDraw.Draw(a.im)
    return a.done()
def scene4(pose):      # WS, mountain of gold coins at sunset, tiny figure (pull-out + crash zoom)
    a = Art(PAL['orange']); a.grad(PAL['violet'], PAL['orange'], 0, 1300)
    a.ell(360, 780, 720, 1140, shade(PAL['gold'], 1.15), ow=0)                                                                # sun
    a.poly([(0, 1150), (300, 950), (520, 1100), (760, 900), (1080, 1120), (1080, 1300), (0, 1300)], PAL['violet'], ow=0)      # far hills
    a.poly([(-50, 1920), (540, 700), (1130, 1920)], PAL['gold'])                                                              # the coin mountain
    a.poly([(540, 700), (1130, 1920), (700, 1920)], shade(PAL['gold'], 0.72), ow=0)                                           # shaded side (warm highlight / cool shadow)
    for k in range(70):
        y = rng.uniform(760, 1880); half = (y-700)/1220*590; x = 540 + rng.uniform(-half, half)*0.92
        coin(a, x, y, 38 + (y-700)/1220*36, mark=(k % 5 == 0))
    a.poly([(470, 720), (610, 720), (540, 470)], PAL['gold'])                                                                 # pizza slice on top
    a.poly([(485, 705), (595, 705), (540, 520)], PAL['orange'], ow=0)
    for x, y in [(525, 640), (560, 600), (540, 680)]: a.ell(x-13, y-11, x+13, y+11, PAL['skin_sh'], ow=3)
    a.ell(510, 1690+pose*3, 570, 1750+pose*3, PAL['skin']); a.poly([(495, 1745), (585, 1745), (600, 1900), (480, 1900)], PAL['blue2'])  # tiny figure looking up
    a.text(540, 330, '$$$,$$$,$$$', 92, PAL['gold'], stroke=8)
    return a.done()
SCENES = [scene1, scene3, scene4]
import art
from multiprocessing import Pool
def _r(ij): return art.SCENES[ij[0]](ij[1])
print('drawing scenes')
_cache = os.path.join(OUT, 'art_cache.npy')
if os.path.exists(_cache) and os.path.getmtime(_cache) > os.path.getmtime(os.path.join(OUT, 'art.py')):
    _all = list(np.load(_cache))
else:
    with Pool(4) as _p: _all = _p.map(_r, [(i, p) for i in range(3) for p in range(4)])
    np.save(_cache, np.stack(_all))
ART = [_all[i*4:(i+1)*4] for i in range(3)]
# ---------- edit plan (measured: first shot longest; CUT/WHIP/ZOOM mix; push-in 52% / pull-out 33%) ----------
SHOTS = [dict(a=0, b=68, sc=0), dict(a=68, b=136, sc=1), dict(a=136, b=240, sc=2)]
TR = {68: ('WHIP', 5, 'left'), 136: ('CUT', 1, None)}
def ease(x): return x*x*(3-2*x)
def cam(f):
    if f >= 223: return cam_(222)          # final hold: last ~0.6 s static (measured static frames 8.7%, motion drops in the last 10%)
    return cam_(f)
def cam_(f):
    """(scene, scale, cx, cy) in design coords. Crash zoom = >=3 frames each scaling >=4%. Constant drift: measured static frames only 8.7%."""
    if f < 68:                       # shot 1: push-in 1.00->1.30 + drift; crash zoom onto the pizza boxes on 'for two pizzas' (f 40-49)
        if f < 20: s = 2.1*(1.0/2.1)**(f/20); cx, cy = 540, 560 + 400*f/20 + 30*math.sin(f/2)   # open on his face, fast pull-out reveal (<4%/frame: not a crash zoom)
        else: s = 1.0 + 0.45*ease((min(f, 40)-20)/20)**0.8; cx = 540 - 4*(f-20); cy = 960 + 7*(f-20)   # fast opening move (measured hook motion 4.4 vs 3.4 average)
        if f >= 40:
            e = ease(min(1, (f-40)/9)); s = 1.45*(1 + 0.30*e) + 0.012*(f-49 if f > 49 else 0); cx = 460 + 350*e + 6.0*max(0, f-49) + 20*math.sin(f/3); cy = 1100 + 300*e
        return 0, s, cx, cy
    if f < 136:                      # shot 2: whip landing, push-in + tilt down the receipt, crash in on '41 dollars' (f 103-111)
        t = f-68; s = 1.25 + 0.006*t; cx, cy = 540 + 8*math.sin(t/5), 760 + 3.6*min(t, 35)
        if f >= 103:
            e = ease(min(1, (f-103)/8)); s *= 1 + 0.6*e; cx = 540 + 150*e; cy = 886 + 80*e + 0.8*max(0, f-111)
        return 1, s, cx, cy
    t = f-136; s = 1.95 - 0.82*ease(min(1, t/14)) + 0.003*t; cy = 1250 - 4.5*min(t, 14) - 2.2*max(0, min(t, 53)-14)     # shot 3: reveal + tilt up the coin mountain; crash in on 'hundreds of millions' (f 189-198)
    if f >= 189:
        e = ease(min(1, (f-189)/9)); s *= (1 + 0.7*e)*(1 + 0.009*max(0, f-198)); cy = 1101 - 476*e - 5*max(0, f-198)
    return 2, s, 540 + 40*math.sin(f/9), cy
COIN_R = rng.uniform(26, 52, 60); COIN_X = rng.uniform(0, W, 60); COIN_V = rng.uniform(34, 64, 60); COIN_P = rng.uniform(0, H, 60)
def coins_fall(img, f, n, f0):
    """animated on twos: coins raining through frame (subject motion; measured local motion ~3 px/frame at 270x480)"""
    ff = f - f0
    for i in range(n):
        y = (COIN_P[i] + COIN_V[i]*ff) % (H + 200) - 100; x = COIN_X[i] + 30*math.sin(ff/7 + i); r = int(COIN_R[i]); sq = abs(math.cos(ff/5 + i))*0.8 + 0.2
        cv2.ellipse(img, (int(x), int(y)), (r, max(3, int(r*sq))), (i*23) % 180, 0, 360, (92, 172, 224), -1, cv2.LINE_AA)
        cv2.ellipse(img, (int(x), int(y)), (r, max(3, int(r*sq))), (i*23) % 180, 0, 360, (24, 18, 16), 5, cv2.LINE_AA)
    return img
def render_cam(sc, s, cx, cy, pose):
    src = ART[sc][pose]; m = np.float32([[s/K, 0, W/2 - cx*s], [0, s/K, H/2 - cy*s]])
    return cv2.warpAffine(src, m, (W, H), flags=cv2.INTER_AREA if s < K else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# ---------- grade (measured: luma ~104, contrast ~49, cool shadows b* -7, warm highlights b* +20 / a* +13, grain sd 2.6, vignette 0.885) ----------
yy, xx = np.mgrid[0:H, 0:W]; rr = np.sqrt(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)
VIG = (1 - 0.16*np.clip(rr-0.35, 0, None)**1.6)[..., None].astype(np.float32)
def grade(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32); L = lab[..., 0]/255
    lab[..., 0] = 128 + (lab[..., 0] - 128)*1.18; lab[..., 1:] = 128 + (lab[..., 1:] - 128)*1.12
    lab[..., 2] += (-7*(1-L)**2 + 5*L**2); lab[..., 1] += 4*L**2
    out = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32) * VIG
    out = cv2.GaussianBlur(out, (0, 0), 1.0)                                     # soften ink edges (measured sharpness 1216 vs 2687)
    out += rng.normal(0, 3.0, (H, W, 1)).astype(np.float32) + rng.normal(0, 1.6, (H, W, 3)).astype(np.float32)   # luma + colour grain
    return np.clip(out, 0, 255).astype(np.uint8)
# ---------- narration + captions (measured: 158 wpm, 2-3 words/caption, first caption 0.083 s, centre y 80%) ----------
CAPS = [['He pays', '10,000 bitcoin', 'for two pizzas.'], ['In 2010,', "that's about", '41 dollars.'], ['But today,', 'those same two pizzas', 'are worth', 'hundreds of millions.']]
SPOKEN = ['He pays ten thousand bitcoin for two pizzas.', "In twenty ten, that's about forty one dollars.", 'But today, those same two pizzas are worth hundreds of millions.']
words = sum(len(c.split()) for s in CAPS for c in s); T0 = 2/FPS; SPAN = words/158*60
segs = []
for i, t in enumerate(SPOKEN):
    p = f'{OUT}/s{i}.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f"flite=text='{t}':voice=rms", '-ar', '48000', '-ac', '1', p], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout); segs.append(d)
GAP = 0.08; tempo = (sum(segs) + GAP*2) / SPAN
print('voice raw', round(sum(segs), 2), 's -> tempo', round(tempo, 3), 'to fit', round(SPAN, 2), 's')
capt = []; t = T0
def syl(w): return max(1, len(__import__('re').findall(r'[aeiouy]+', w.lower())))
for i, s in enumerate(CAPS):
    d = segs[i]/tempo; tot = sum(syl(w) for c in s for w in c.split()) if i != 1 else None
    sp = SPOKEN[i].split(); tot = sum(syl(w) for w in sp)
    # spoken-syllable weight per caption (numerals expanded)
    exp = {'10,000': 'ten thousand', '2010,': 'twenty ten', '41': 'forty one'}
    acc = t
    for c in s:
        n = sum(syl(w) for x in c.split() for w in exp.get(x, x).split()); dd = d*n/tot
        capt.append(dict(text=c, t0=round(acc, 3), t1=round(acc + dd - 2/FPS, 3))); acc += dd     # 2-frame gap (measured median 0.084 s)
    t += d + GAP
capt[-1]['t1'] = round(min(N/FPS - 0.4, capt[-1]['t1'] + 0.35), 3)
json.dump(dict(captions=capt, tempo=tempo), open(f'{OUT}/captions.json', 'w'), indent=1)
fsz = 10
while True:
    f_ = ImageFont.truetype(FONT, fsz); bb = f_.getbbox('for two pizzas.')
    if bb[3]-bb[1] >= CAP_BOX_H: break
    fsz += 1
CAPFONT = fsz; print('caption font px', CAPFONT)
def caption(img, f):
    tt = f/FPS; c = next((c for c in capt if c['t0'] <= tt < c['t1']), None)
    if not c: return img
    k = int(round((tt - c['t0'])*FPS)); sc = 0.85 if k == 0 else 1.0                       # measured: full size by frame 1
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil)
    f_ = ImageFont.truetype(FONT, int(CAPFONT*sc))
    d.text((W/2, H*CAP_CY), c['text'], font=f_, fill=rgb(CAP_FILL), anchor='mm', stroke_width=int(9*sc), stroke_fill=(0, 0, 0))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
# ---------- render ----------
os.makedirs(f'{OUT}/frames', exist_ok=True)
for f in range(N):
    pose = ((min(f, 222))//2) % 4                                                              # drawn animation on twos
    sc, s, cx, cy = cam(f); img = render_cam(sc, s, cx, cy, pose)
    for tf, (kind, L_, dirn) in TR.items():
        if kind == 'WHIP' and tf-3 <= f < tf+2:                                    # 5-frame whip, camera moves left -> image flows right
            k = f-(tf-3); off = [120, 380, 900, -380, -120][k]
            if f >= tf: img = render_cam(*cam(f), pose)
            img = np.roll(img, off, axis=1); ks = [61, 121, 181, 121, 61][k]
            img = cv2.filter2D(img, -1, np.ones((1, ks), np.float32)/ks)
        if kind == 'ZOOM' and tf-3 <= f < tf+3:                                    # 6-frame zoom-through with radial blur
            k = f-(tf-3); z = [1.15, 1.5, 2.2, 1.6, 1.25, 1.08][k]
            sc2, s2, cx2, cy2 = cam(f); img = render_cam(sc2, s2*z, cx2, cy2, pose)
            acc = img.astype(np.float32)
            for j in range(1, 6): acc += cv2.resize(img, None, fx=1+0.025*j, fy=1+0.025*j)[int(H*0.0125*j):int(H*0.0125*j)+H, int(W*0.0125*j):int(W*0.0125*j)+W].astype(np.float32)
            img = (acc/6).astype(np.uint8)
    if 68 <= f < 136 and f >= 103: img = coins_fall(img, f, 5, 103)            # coins burst when the $41 lands
    if f >= 136: img = coins_fall(img, min(f, 222), int(np.interp(f, [136, 150, 175, 189, 200, 226], [50, 40, 6, 6, 40, 40])), 136)                               # coins rain over the mountain
    img = caption(grade(img), f)
    cv2.imwrite(f'{OUT}/frames/{f:04d}.png', img)
print('frames done')
# ---------- sound: voice + 120 bpm bass-heavy bed + whooshes, mastered to -16.5 LUFS ----------
sr = 48000; n = int(sr*N/FPS); t_ = np.arange(n)/sr; bed = np.zeros(n)
beat = 60/120
for b in np.arange(0, N/FPS, beat):                                               # kick
    i = int(b*sr); L_ = int(0.25*sr); tt = np.arange(min(L_, n-i))/sr
    bed[i:i+len(tt)] += np.sin(2*np.pi*(50+90*np.exp(-tt*30))*tt)*np.exp(-tt*9)*0.9
for k, (root) in enumerate([55.0, 55.0, 43.65, 49.0, 55.0]):                       # bass line A-A-F-G-A, 2 s each
    i0 = int(k*2*sr); i1 = min(n, int((k+1)*2*sr)); tt = t_[i0:i1]
    bed[i0:i1] += 0.35*np.sin(2*np.pi*root*tt) + 0.12*np.sin(2*np.pi*root*2*tt) + 0.05*np.sin(2*np.pi*root*3*tt)
pad = sum(np.sin(2*np.pi*f0*t_) for f0 in (220, 261.6, 329.6))*0.03; bed += pad*(0.6+0.4*np.sin(2*np.pi*0.25*t_))
for tf, (kind, L_, _) in TR.items():                                              # whoosh SFX on whip / zoom
    if kind == 'CUT': continue
    i = int((tf/FPS-0.15)*sr); L2 = int(0.35*sr); nz = rng.normal(0, 1, L2)
    env = np.sin(np.linspace(0, np.pi, L2))**2; nz = np.convolve(nz, np.ones(12)/12, 'same')*env*0.9; bed[i:i+L2] += nz
i = int(5.62*sr); L2 = int(0.9*sr); tt = np.arange(L2)/sr
bed[i:i+L2] += 1.6*np.sin(2*np.pi*(38+60*np.exp(-tt*14))*tt)*np.exp(-tt*4)           # impact on the 'But' cut
env = np.interp(t_, [0, 2.7, 3.0, 5.5, 5.62, 7.6, 10], [0.5, 0.5, 0.2, 0.2, 1.5, 1.6, 3.2]); bed *= env
bed /= np.abs(bed).max()
import wave
def wwav(p, x):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes())
wwav(f'{OUT}/bed.wav', bed)
lst = f'{OUT}/voice_list.txt'; parts = []
for i in range(3):
    parts.append(f's{i}.wav')
    if i < 2: subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', str(GAP*tempo), f'{OUT}/g{i}.wav'], check=True); parts.append(f'g{i}.wav')
open(lst, 'w').write(''.join(f"file '{OUT}/{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-af', f'atempo={tempo:.4f},adelay={int(T0*1000)},apad', '-t', str(N/FPS), f'{OUT}/voice.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{OUT}/voice.wav', '-i', f'{OUT}/bed.wav', '-filter_complex',
    '[0]highpass=f=90,volume=volume=\'if(gt(t,5.6),1.5,0.85)\':eval=frame,acompressor=threshold=-18dB:ratio=2,volume=1.0[v];[1]volume=0.34[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-16.5:TP=-1.0:LRA=9,aresample=48000',
    '-ac', '2', f'{OUT}/mix.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-i', f'{OUT}/frames/%04d.png', '-i', f'{OUT}/mix.wav', '-c:v', 'libx264', '-preset', 'slow',
    '-b:v', '3700k', '-maxrate', '5000k', '-bufsize', '7400k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/test10.mp4'], check=True)
print('video done')
