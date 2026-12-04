# Ink-and-texture illustration toolkit + the three test scenes (original art, drawn in code).
# Style targets observed in the source frames: thin tapered dark-plum ink lines (also inside shapes: wrinkles,
# hatching, lash ticks), flat fills + airbrushed light + saturated rim light, dry-brush stipple on skin,
# light flecks on dark cloth, soft-focus painterly backgrounds behind sharp foreground figures.
import math, numpy as np, cv2
W, H, K = 1080, 1920, 2                      # design space, canvas scale
CW, CH = W*K, H*K
INK = (40, 22, 38)                           # BGR dark plum ink
def hx(h): h = h.lstrip('#'); return (int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16))   # -> BGR
def mix(a, b, t): return tuple(int(a[i]*(1-t) + b[i]*t) for i in range(3))
def mul(c, f): return tuple(int(max(0, min(255, x*f))) for x in c)
def P(pts): return (np.asarray(pts, np.float64)*K)
def catmull(pts, closed=True, n=14):
    p = np.asarray(pts, np.float64); m = len(p); out = []
    rng_ = range(m) if closed else range(m-1)
    for i in rng_:
        p0, p1, p2, p3 = p[(i-1) % m] if closed or i > 0 else p[0], p[i], p[(i+1) % m], p[(i+2) % m] if closed or i+2 < m else p[-1]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t
            out.append(0.5*((2*p1) + (-p0+p2)*t + (2*p0-5*p1+4*p2-p3)*t2 + (-p0+3*p1-3*p2+p3)*t3))
    if not closed: out.append(p[-1])
    return np.array(out)
class Canvas:
    def __init__(s, bg, seed=0):
        s.img = np.full((CH, CW, 3), bg, np.uint8); s.rng = np.random.default_rng(seed); s.seed = seed
    # ---------- masks ----------
    def mask(s, pts, smooth=True):
        m = np.zeros((CH, CW), np.uint8); q = catmull(pts) if smooth else np.asarray(pts, float)
        cv2.fillPoly(m, [np.round(q*K).astype(np.int32)], 255, cv2.LINE_AA); return m
    def emask(s, cx, cy, rx, ry, ang=0):
        m = np.zeros((CH, CW), np.uint8); cv2.ellipse(m, (int(cx*K), int(cy*K)), (int(rx*K), int(ry*K)), ang, 0, 360, 255, -1, cv2.LINE_AA); return m
    # ---------- paint ----------
    def comp(s, alpha, color):
        x, y, w, h = cv2.boundingRect(alpha)
        if w == 0 or h == 0: return
        a = (alpha[y:y+h, x:x+w].astype(np.float32)/255)[..., None]; roi = s.img[y:y+h, x:x+w]
        s.img[y:y+h, x:x+w] = (roi*(1-a) + np.array(color, np.float32)*a).astype(np.uint8)
    def fill(s, m, color): s.comp(m, color)
    def grad(s, m, c0, c1, p0, p1):
        yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32); d = np.array(p1, float)-np.array(p0, float)
        t = np.clip(((xx/K-p0[0])*d[0] + (yy/K-p0[1])*d[1])/(d@d), 0, 1)[..., None]
        col = np.array(c0, np.float32)*(1-t) + np.array(c1, np.float32)*t
        a = (m.astype(np.float32)/255)[..., None]; s.img = (s.img*(1-a) + col*a).astype(np.uint8)
    def rim(s, m, color, dx, dy, width, strength=0.9, soft=6):
        """light (or shadow) crescent on the side the light comes from: mask minus mask shifted away from the light"""
        sh = np.roll(np.roll(m, int(-dy*width*K), 0), int(-dx*width*K), 1)
        r = cv2.subtract(m, sh); r = cv2.GaussianBlur(r, (0, 0), soft*K); r = cv2.min(r, m)
        s.comp((r.astype(np.float32)*strength).astype(np.uint8), color)
    def airbrush(s, m, cx, cy, rad, color, strength=0.6):
        g = np.zeros((CH, CW), np.uint8); cv2.circle(g, (int(cx*K), int(cy*K)), int(rad*K), 255, -1)
        g = cv2.GaussianBlur(g, (0, 0), rad*K*0.45); g = cv2.min(g, m); s.comp((g*strength).astype(np.uint8), color)
    def stipple(s, m, color, density=0.004, r=(0.6, 1.6), alpha=0.8, weight=None):
        ys, xs = np.nonzero(m[::3, ::3]); n = int(len(xs)*9*density/ (K*K) * 4)
        if not n: return
        idx = s.rng.integers(0, len(xs), n); lay = np.zeros((CH, CW), np.uint8)
        for x, y, rr in zip(xs[idx]*3, ys[idx]*3, s.rng.uniform(*r, n)):
            if weight is not None and s.rng.random() > weight[y, x]/255: continue
            cv2.circle(lay, (int(x), int(y)), max(1, int(rr*K)), 255, -1, cv2.LINE_AA)
        s.comp((cv2.min(lay, m)*alpha).astype(np.uint8), color)
    def flecks(s, m, color, n=300, ln=(4, 12), alpha=0.7):
        ys, xs = np.nonzero(m[::4, ::4])
        if not len(xs): return
        lay = np.zeros((CH, CW), np.uint8)
        for i in s.rng.integers(0, len(xs), n):
            x, y = xs[i]*4, ys[i]*4; a = s.rng.uniform(0, math.pi); L = s.rng.uniform(*ln)*K
            pts = np.array([[x, y], [x+L*math.cos(a), y+L*math.sin(a)], [x+L*0.5*math.cos(a)+2*K, y+L*0.5*math.sin(a)+2*K]], np.int32)
            cv2.fillPoly(lay, [pts], 255, cv2.LINE_AA)
        s.comp((cv2.min(lay, m)*alpha).astype(np.uint8), color)
    # ---------- ink ----------
    def stroke(s, pts, w=3.0, color=INK, taper=(0.25, 0.25), smooth=True, closed=False, jitter=0.6, wvar=0.25):
        q = catmull(pts, closed=closed, n=10) if smooth and len(pts) > 2 else np.asarray(pts, float)
        if len(q) < 2: return
        q = q + s.rng.normal(0, jitter, q.shape)*(1 if jitter else 0)
        d = np.gradient(q, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1); nrm /= (np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9)
        t = np.linspace(0, 1, len(q)); prof = np.ones_like(t)
        if not closed:
            if taper[0]: prof = np.minimum(prof, np.clip(t/taper[0], 0.15, 1))
            if taper[1]: prof = np.minimum(prof, np.clip((1-t)/taper[1], 0.15, 1))
        prof = prof*(1 + wvar*np.sin(t*7 + s.rng.uniform(0, 6)))
        hw = (w*0.5*prof)[:, None]; L_ = (q + nrm*hw)*K; R_ = (q - nrm*hw)*K
        poly = np.concatenate([L_, R_[::-1]]).round().astype(np.int32)
        lay = np.zeros((CH, CW), np.uint8); cv2.fillPoly(lay, [poly], 255, cv2.LINE_AA); s.comp(lay, color)
    def outline(s, pts, w=4.0, color=INK, closed=True, smooth=True):
        if not smooth:   # straight-edged shape: densify the polygon instead of spline-fitting (no overshoot)
            p = np.asarray(pts + [pts[0]] if closed else pts, float); q = []
            for a, b in zip(p[:-1], p[1:]):
                n = max(2, int(np.linalg.norm(b - a)/12)); q += [a + (b - a)*t for t in np.linspace(0, 1, n, endpoint=False)]
            q.append(p[-1]); s.stroke(q, w, color, taper=(0, 0), smooth=False, wvar=0.3); return
        s.stroke(pts, w, color, taper=(0, 0), closed=closed, wvar=0.3)
    def eoutline(s, cx, cy, rx, ry, w=3.0, color=INK):
        q = cv2.ellipse2Poly((int(cx*100), int(cy*100)), (int(rx*100), int(ry*100)), 0, 0, 360, 6).astype(float)/100
        s.stroke(list(q), w, color, taper=(0, 0), smooth=False, wvar=0.25, jitter=0.3)
    def hatch(s, x, y, ang, n=5, length=26, gap=10, w=2.4, color=INK, curve=0.15):
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        for i in range(n):
            ox, oy = x + i*gap*sa, y - i*gap*ca; L = length*s.rng.uniform(0.75, 1.15)
            p0 = (ox - ca*L/2, oy - sa*L/2); p2 = (ox + ca*L/2, oy + sa*L/2); p1 = ((p0[0]+p2[0])/2 + curve*L*sa, (p0[1]+p2[1])/2 - curve*L*ca)
            s.stroke([p0, p1, p2], w, color, taper=(0.35, 0.45))
    def text(s, x, y, t, scale, color, thick=2, font=cv2.FONT_HERSHEY_DUPLEX, anchor='c'):
        sz = cv2.getTextSize(t, font, scale*K, int(thick*K))[0]; ox = {'c': sz[0]/2, 'l': 0, 'r': sz[0]}[anchor]
        cv2.putText(s.img, t, (int(x*K-ox), int(y*K+sz[1]/2)), font, scale*K, color, int(thick*K), cv2.LINE_AA)
    def blur(s, sig): s.img = cv2.GaussianBlur(s.img, (0, 0), sig*K)
    def paper(s, amt=6):
        n = cv2.GaussianBlur(s.rng.normal(0, 1, (CH//4, CW//4)).astype(np.float32), (0, 0), 1.2); n = cv2.resize(n, (CW, CH))
        s.img = np.clip(s.img.astype(np.float32) + n[..., None]*amt, 0, 255).astype(np.uint8)
    def streaks(s, m, color, n=60, vertical=True, alpha=0.25):
        lay = np.zeros((CH, CW), np.uint8)
        for _ in range(n):
            x = s.rng.uniform(0, W); y = s.rng.uniform(0, H); L = s.rng.uniform(80, 400); w = s.rng.uniform(2, 9)
            p = [(x, y), (x + s.rng.normal(0, 6), y + L/2), (x + s.rng.normal(0, 8), y + L)] if vertical else [(x, y), (x + L/2, y + s.rng.normal(0, 6)), (x + L, y)]
            q = (catmull(p, closed=False, n=8)*K).astype(np.int32); cv2.polylines(lay, [q], False, 255, int(w*K), cv2.LINE_AA)
        lay = cv2.GaussianBlur(lay, (0, 0), 2*K); s.comp((cv2.min(lay, m)*alpha).astype(np.uint8), color)
    def out(s): return s.img
FULL = None
def full():
    global FULL
    if FULL is None: FULL = np.full((CH, CW), 255, np.uint8)
    return FULL
# =============================== palette (pooled from the 17 videos) ===============================
C = {k: hx(v) for k, v in dict(navy='#2A2F45', ink='#101218', blue='#364B7D', violet='#737090', brown='#54443E', skin='#E69281', skin_sh='#936355',
     lav='#A1A9C4', cream='#E7C5B6', orange='#D76D4E', blue2='#3962B0', gold='#E0AC5C', red='#D9483B', deep='#1B1F33').items()}
# =============================== character: the buyer (original design) ===============================
def buyer(c, cx, by, pose, light=(1, -0.3)):
    """waist-up, three-quarter view. cx = body centre x, by = desk line y. pose 0..3 drawn on twos (head bob, hands, blink, line boil)."""
    hb = [0, -6, 2, -9][pose]; blink = pose == 3; hy = by - 760 + hb
    # torso: dark hoodie with flecks + rim light from the screen (screen sits below/left)
    torso = [(cx-330, by+40), (cx-300, by-250), (cx-210, by-380), (cx-90, by-430), (cx+100, by-430), (cx+230, by-370), (cx+320, by-220), (cx+350, by+40)]
    m = c.mask(torso); c.fill(m, C['deep']); c.flecks(m, mul(C['lav'], 0.8), n=900, alpha=0.35)
    c.rim(m, C['orange'], -0.4, 1, 60, 0.55, soft=10); c.outline(torso, 4.5)
    c.stroke([(cx-90, by-430), (cx-40, by-330), (cx+20, by-300), (cx+100, by-430)], 3.5)            # hood collar
    c.stroke([(cx-30, by-320), (cx-36, by-200)], 3); c.stroke([(cx+30, by-318), (cx+40, by-205)], 3)  # drawstrings
    for fx in ([(cx-250, by-180), (cx-210, by-80), (cx-220, by+20)], [(cx+240, by-200), (cx+200, by-120)], [(cx-120, by-260), (cx-95, by-170)]):
        c.stroke(fx, 3, taper=(0.4, 0.4))                                                                  # cloth folds
    # neck
    nk = [(cx-62, hy+330), (cx+70, hy+330), (cx+60, hy+420), (cx-56, hy+420)]; m = c.mask(nk, smooth=False); c.fill(m, C['skin_sh'])
    # head: big rounded skull, strong jaw, ears; skin flat + red rim light from screen + stipple
    head = [(cx-150, hy+40), (cx-40, hy-30), (cx+110, hy-10), (cx+175, hy+90), (cx+180, hy+220), (cx+150, hy+320), (cx+70, hy+385), (cx-40, hy+380), (cx-130, hy+300), (cx-165, hy+170)]
    m = c.mask(head); c.fill(m, C['skin'])
    c.airbrush(m, cx+120, hy+260, 140, C['skin_sh'], 0.35)
    c.rim(m, C['red'], -1, 0.4, 44, 0.85, soft=9)
    wt = cv2.max(cv2.max(c.emask(cx+20, hy+335, 120, 48), c.emask(cx-95, hy+265, 55, 45)), c.emask(cx+120, hy+260, 50, 45))
    c.stipple(m, mul(C['skin_sh'], 0.75), density=0.012, alpha=0.6, weight=cv2.GaussianBlur(wt, (0, 0), 14*K))       # dry-brush patches: jaw stubble + cheeks
    for ex, ey in [(cx-170, hy+190), (cx+178, hy+190)]:                                                  # ears
        e = [(ex, ey-50), (ex+(-38 if ex < cx else 38), ey-30), (ex+(-40 if ex < cx else 40), ey+30), (ex, ey+55)]
        me = c.mask(e); c.fill(me, C['skin']); c.rim(me, C['red'], -1, 0, 30, 0.6, soft=6); c.outline(e, 3.5, closed=False)
        c.stroke([(ex+(-14 if ex < cx else 14), ey-20), (ex+(-24 if ex < cx else 24), ey+5), (ex+(-12 if ex < cx else 12), ey+28)], 2.6)
    c.outline(head, 4.2)
    # hair: dark clumps with fleck texture and strand strokes
    hair = [(cx-175, hy+130), (cx-190, hy+30), (cx-120, hy-60), (cx-10, hy-95), (cx+110, hy-80), (cx+190, hy-10), (cx+195, hy+90), (cx+150, hy+40), (cx+60, hy+25), (cx-30, hy+40), (cx-100, hy+70), (cx-140, hy+140)]
    m = c.mask(hair); c.fill(m, C['ink']); c.flecks(m, C['violet'], n=260, ln=(6, 18), alpha=0.5); c.outline(hair, 3.5)
    for i in range(6): c.stroke([(cx-110+i*44, hy-40+abs(i-3)*8), (cx-92+i*44, hy+5), (cx-84+i*45, hy+42)], 2.0, mul(C['violet'], 0.6))
    # face: brows, lidded eyes with lash ticks, big nose, mouth, cheek lines
    for side, ex in ((-1, cx-62), (1, cx+72)):
        c.stroke([(ex-48, hy+150-side*2), (ex, hy+132), (ex+46, hy+146+side*3)], 5.0, taper=(0.3, 0.5))         # brows
        if blink: c.stroke([(ex-34, hy+196), (ex, hy+206), (ex+34, hy+196)], 3.4)
        else:
            em = c.emask(ex, hy+195, 33, 22); c.fill(em, hx('#D9D6EE'))
            c.fill(c.emask(ex+6, hy+197, 12, 12), C['ink']); c.fill(c.emask(ex+10, hy+192, 3.5, 3.5), (255, 255, 255))
            c.stroke([(ex-40, hy+194), (ex-12, hy+172), (ex+20, hy+172), (ex+42, hy+190)], 3.6, taper=(0.2, 0.3))  # upper lid
            c.stroke([(ex-28, hy+214), (ex+4, hy+220), (ex+30, hy+211)], 2.2, taper=(0.4, 0.4))                     # lower lid
            for k in range(4): c.stroke([(ex-24+k*15, hy+230), (ex-26+k*15, hy+240)], 1.8, taper=(0.3, 0.6))       # lash ticks
        c.stroke([(ex-28, hy+250), (ex, hy+258), (ex+20, hy+252)], 1.8, taper=(0.5, 0.5))                         # eye bags
    nose = [(cx+2, hy+175), (cx-10, hy+240), (cx-26, hy+272), (cx+6, hy+292), (cx+46, hy+280)]
    m = c.mask(nose + [(cx+30, hy+190)]); c.fill(m, mul(C['skin'], 1.04)); c.rim(m, C['red'], -1, 0, 18, 0.6, soft=4)
    c.stroke(nose, 3.6, taper=(0.5, 0.15)); c.fill(c.emask(cx-6, hy+286, 8, 5, 20), INK); c.fill(c.emask(cx+30, hy+288, 8, 5, -20), INK)
    mo = [(cx-48, hy+330), (cx-10, hy+338 + (4 if pose % 2 else 0)), (cx+40, hy+330)]
    c.stroke(mo, 4.0, taper=(0.3, 0.3)); c.stroke([(cx-30, hy+372), (cx+10, hy+380), (cx+44, hy+370)], 2.2, taper=(0.4, 0.4)); c.stroke([(cx-60, hy+300), (cx-54, hy+322)], 2.4); c.stroke([(cx+56, hy+296), (cx+52, hy+320)], 2.4)
    c.hatch(cx-110, hy+250, 80, n=3, length=22, gap=9, w=2.0)                                                       # cheek hatch
    c.hatch(cx-40, hy+60, 10, n=3, length=60, gap=14, w=2.0, curve=0.05)                                            # forehead lines
# =============================== scene 1: buyer at his laptop, night, two pizza boxes ===============================
def scene1(pose):
    c = Canvas(C['deep'], seed=100+pose)
    # background (soft focus): wall, window with city bokeh, shelf, poster -> then blurred (dof)
    c.grad(full(), mul(C['navy'], 1.15), mul(C['deep'], 0.8), (0, 0), (0, 1500))
    win = [(560, 120), (1020, 120), (1020, 760), (560, 760)]; m = c.mask(win, smooth=False); c.grad(m, mul(C['blue'], 1.1), C['violet'], (0, 120), (0, 760))
    for i in range(40):
        x, y, r = c.rng.uniform(580, 1000), c.rng.uniform(420, 740), c.rng.uniform(4, 14); col = [C['gold'], C['orange'], C['cream']][i % 3]
        c.fill(c.emask(x, y, r, r), col)
    c.fill(c.emask(900, 230, 46, 46), C['cream'])
    c.stroke([(790, 120), (790, 760)], 10, C['ink'], taper=(0, 0)); c.stroke([(560, 440), (1020, 440)], 10, C['ink'], taper=(0, 0))
    shelf = [(40, 300), (330, 300), (330, 760), (40, 760)]; c.fill(c.mask(shelf, smooth=False), mul(C['brown'], 0.9))
    for i in range(6): c.fill(c.mask([(60+i*44, 330+(i % 3)*14), (95+i*44, 330+(i % 3)*14), (95+i*44, 520), (60+i*44, 520)], smooth=False), [C['orange'], C['gold'], C['blue2'], C['skin_sh'], C['lav'], C['red']][i])
    c.fill(c.mask([(60, 560), (310, 560), (310, 720), (60, 720)], smooth=False), mul(C['violet'], 0.8))
    c.streaks(full(), C['lav'], n=50, alpha=0.12); c.blur(5); c.paper(4)
    # screen glow on the wall behind him
    c.airbrush(full(), 520, 1100, 520, C['orange'], 0.25)
    buyer(c, 540, 1420, pose)
    # desk (sharp foreground): wood grain lines, laptop back, pizza boxes, coin stack
    desk = [(0, 1380), (1080, 1380), (1080, 1920), (0, 1920)]; m = c.mask(desk, smooth=False); c.grad(m, C['brown'], mul(C['brown'], 0.55), (0, 1380), (0, 1920))
    for i in range(14): y = 1420 + i*36 + c.rng.uniform(-6, 6); c.stroke([(0, y), (300, y+c.rng.uniform(-8, 8)), (700, y+c.rng.uniform(-8, 8)), (1080, y)], 1.6, mul(C['brown'], 0.6), taper=(0, 0))
    c.outline([(0, 1380), (1080, 1380)], 4.5, closed=False, smooth=False)
    lid = [(300, 1040), (780, 1030), (790, 1400), (290, 1405)]; m = c.mask(lid, smooth=False); c.grad(m, mul(C['lav'], 0.75), mul(C['lav'], 0.45), (0, 1040), (0, 1400))
    c.rim(m, C['cream'], 0, -1, 14, 0.7, soft=3); c.outline(lid, 4.5, smooth=False)
    c.stroke([(330, 1060), (760, 1052)], 2.0, mul(C['lav'], 0.9), taper=(0.2, 0.2))                                                # lid highlight line
    base = [(250, 1400), (830, 1400), (900, 1520), (180, 1520)]; m = c.mask(base, smooth=False); c.fill(m, C['lav']); c.rim(m, C['cream'], 0, -1, 20, 0.6, 4); c.outline(base, 4, smooth=False)
    for j, y in enumerate((1500, 1420)):                                                                          # two pizza boxes
        side = [(660, y), (960, y), (975, y+80), (645, y+80)]; m = c.mask(side, smooth=False); c.fill(m, mul(C['orange'], 0.72 if j == 0 else 0.85))
        c.stipple(m, mul(C['brown'], 0.8), density=0.002, alpha=0.4); c.outline(side, 4, smooth=False)
        top = [(660, y), (960, y), (945, y-26), (675, y-26)]; m = c.mask(top, smooth=False); c.fill(m, C['cream']); c.outline(top, 3.5, smooth=False)
        c.text(810, y+42, 'PIZZA', 0.9, mul(C['red'], 0.8), 3)
    pz = c.emask(810, 1350, 78, 50); c.fill(pz, C['gold']); c.fill(c.emask(810, 1352, 66, 41), C['orange'])
    for x, y in [(780, 1338), (835, 1345), (805, 1370), (845, 1368)]: c.fill(c.emask(x, y, 12, 8), mul(C['red'], 0.7))
    c.stipple(c.emask(810, 1352, 66, 41), C['gold'], density=0.01, alpha=0.7); c.eoutline(810, 1350, 78, 50, 3.5)
    for i in range(5): coin(c, 150, 1600 - i*36, 82, pose, mark=(i == 4))
    c.paper(3)
    return c.out()
def coin(c, x, y, r, pose=0, mark=True):
    edge = c.emask(x, y + r*0.12, r, r*0.42); c.fill(edge, mul(C['gold'], 0.6))
    for k in range(9): a = k/9*math.pi; c.stroke([(x - r*math.cos(a), y + r*0.4*math.sin(a) + 2), (x - r*math.cos(a), y + r*0.4*math.sin(a) + r*0.13)], 1.6, mul(C['brown'], 0.8), taper=(0, 0))
    face = c.emask(x, y, r, r*0.42); c.fill(face, C['gold']); c.rim(face, hx('#FFF1C2'), -0.5, -1, r*0.25, 0.8, soft=max(2, r*0.08))
    c.stipple(face, mul(C['gold'], 0.75), density=0.006, alpha=0.5)
    c.eoutline(x, y, r, r*0.42, max(2.0, r*0.05)); c.eoutline(x, y, r*0.72, r*0.3, max(1.2, r*0.025))
    c.stroke([(x - r, y), (x - r, y + r*0.13)], max(2.0, r*0.05), taper=(0, 0), smooth=False); c.stroke([(x + r, y), (x + r, y + r*0.13)], max(2.0, r*0.05), taper=(0, 0), smooth=False)
    c.eoutline(x, y + r*0.13, r, r*0.42, max(2.0, r*0.05))
    if mark: c.text(x, y, 'B', r*0.012, mul(C['brown'], 0.9), max(1, r*0.03))
# =============================== scene 2: the receipt ===============================
def scene2(pose):
    c = Canvas(C['brown'], seed=200+pose)
    c.grad(full(), mul(C['brown'], 1.0), mul(C['deep'], 0.9), (0, 0), (300, 1920))
    for i in range(30): y = i*70 + c.rng.uniform(-10, 10); c.stroke([(0, y), (500, y + c.rng.uniform(-14, 14)), (1080, y + c.rng.uniform(-10, 10))], 3, mul(C['brown'], 0.7), taper=(0, 0))
    c.fill(c.emask(860, 1500, 150, 150), mul(C['brown'], 0.75)); c.fill(c.emask(860, 1500, 120, 120), mul(C['deep'], 1.1))           # coffee mug from above
    c.blur(4)
    c.airbrush(full(), 540, 900, 600, mul(C['gold'], 0.9), 0.18)                                                                    # warm lamp pool
    pts = [(200, 280), (845, 250), (870, 1500)] + [(870 - i*42, 1505 + (16 if i % 2 else -4)) for i in range(1, 17)]
    shadow = [(x + 26, y + 30) for x, y in pts]; c.comp(cv2.GaussianBlur(c.mask(shadow, smooth=False), (0, 0), 14*K)//2, C['deep'])
    m = c.mask(pts, smooth=False); c.grad(m, hx('#F3E6D8'), C['cream'], (0, 250), (0, 1500))
    for fy in (620, 1060): c.stroke([(205, fy), (520, fy + 8), (862, fy - 4)], 2.0, mul(C['cream'], 0.8), taper=(0, 0)); c.airbrush(m, 530, fy + 30, 120, mul(C['cream'], 0.88), 0.5)   # folds
    c.stipple(m, mul(C['cream'], 0.8), density=0.003, alpha=0.5)
    ring = c.emask(700, 400, 110, 100); inner = c.emask(700, 400, 98, 88); c.comp(cv2.subtract(ring, inner)//3, mul(C['brown'], 1.2))   # coffee ring stain
    c.outline(pts, 4.0, smooth=False)
    tc = mul(C['ink'], 1.6)
    c.text(530, 380, 'PIZZA SHOP', 2.3, tc, 4); c.text(530, 470, 'MAY 22  2010', 1.6, mul(C['brown'], 1.1), 3)
    c.stroke([(260, 540), (800, 540)], 2.5, mul(C['brown'], 1.0), taper=(0, 0), jitter=0)
    c.text(270, 640, 'LARGE PIZZA  x2', 1.55, tc, 3, anchor='l')
    c.text(270, 740, 'PAID IN:', 1.55, tc, 3, anchor='l'); c.text(800, 820, '10,000 BTC', 1.9, C['orange'], 4, anchor='r')
    c.stroke([(260, 900), (800, 900)], 2.5, mul(C['brown'], 1.0), taper=(0, 0), jitter=0)
    c.text(270, 1000, 'VALUE', 2.0, tc, 4, anchor='l'); c.text(810, 1000, '$41', 4.2, C['ink'], 9, anchor='r')
    # rubber stamp: rotated, grungy (stipple knock-out)
    box = [(300, 1140), (790, 1140), (790, 1340), (300, 1340)]; o = c.mask(box, smooth=False); i_ = c.mask([(318, 1158), (772, 1158), (772, 1322), (318, 1322)], smooth=False)
    t = np.zeros((CH, CW), np.uint8); cv2.putText(t, 'PAID', (int(345*K), int(1295*K)), cv2.FONT_HERSHEY_DUPLEX, 5.4*K, 255, int(14*K), cv2.LINE_AA)
    sm = cv2.max(cv2.subtract(o, i_), t)
    M = cv2.getRotationMatrix2D((545*K, 1240*K), 13 + pose*0.6, 1.0); sm = cv2.warpAffine(sm, M, (CW, CH))
    noise = (c.rng.random((CH//6, CW//6)) > 0.25).astype(np.uint8)*255; noise = cv2.resize(noise, (CW, CH), interpolation=cv2.INTER_NEAREST)
    c.comp((cv2.min(sm, noise)*0.85).astype(np.uint8), C['red'])
    c.paper(4)
    return c.out()
# =============================== scene 3: the coin mountain at dusk ===============================
def scene3(pose):
    c = Canvas(C['violet'], seed=400)
    c.grad(full(), mul(C['blue'], 1.0), C['orange'], (0, 0), (0, 1300))
    for i in range(9):                                                                                               # painterly cloud strokes
        y = 150 + i*90; c.stroke([(c.rng.uniform(-100, 300), y), (c.rng.uniform(300, 700), y + c.rng.uniform(-20, 20)), (c.rng.uniform(800, 1200), y)], c.rng.uniform(10, 26), mul(C['violet'], 1.15), taper=(0.4, 0.4), jitter=2)
    c.fill(c.emask(540, 1000, 230, 230), hx('#F2C46B')); c.airbrush(full(), 540, 1000, 420, hx('#F2C46B'), 0.35)
    hills = [(-50, 1240), (250, 1040), (480, 1160), (760, 990), (1130, 1180), (1130, 1350), (-50, 1350)]
    c.fill(c.mask(hills), mul(C['violet'], 0.85)); c.blur(7)
    # coin mountain: base fill + many inked coins, sorted back to front
    mtn = [(-120, 1920), (540, 640), (1200, 1920)]; m = c.mask(mtn, smooth=False); c.fill(m, mul(C['gold'], 0.8))
    c.rim(m, mul(C['skin_sh'], 0.7), 1, 0, 300, 0.5, soft=60)                                                       # shadow side (cool/dark)
    rng = np.random.default_rng(9); pts = []
    for k in range(230):
        y = rng.uniform(700, 1960); half = (y - 640)/1280*660; x = 540 + rng.uniform(-half, half)*0.95; pts.append((y, x))
    for y, x in sorted(pts): coin(c, x, y, 26 + (y - 640)/1280*58, mark=rng.random() < 0.15)
    # pizza slice on the summit (hero prop)
    sl = [(470, 690), (612, 690), (541, 430)]; m = c.mask(sl, smooth=False); c.fill(m, C['gold']); c.fill(c.mask([(486, 676), (598, 676), (541, 470)], smooth=False), C['orange'])
    for x, y in [(528, 600), (560, 560), (540, 650), (515, 660)]: c.fill(c.emask(x, y, 13, 10), mul(C['red'], 0.7))
    c.rim(m, hx('#FFF1C2'), -1, -0.2, 14, 0.7, 3); c.outline(sl, 4.5, smooth=False)
    c.stroke([(470, 690), (541, 708), (612, 690)], 9, mul(C['gold'], 0.7), taper=(0.1, 0.1))
    # tiny figure looking up (silhouette with rim light)
    fy = 1760 + [0, -3, 1, -4][pose]
    fig = [(512, fy + 150), (520, fy + 40), (540, fy + 20), (562, fy + 40), (572, fy + 150)]; m = c.mask(fig); c.fill(m, C['deep']); c.rim(m, C['orange'], 0, -1, 10, 0.8, 3)
    hm = c.emask(542, fy, 24, 26); c.fill(hm, C['deep']); c.rim(hm, C['orange'], 0, -1, 8, 0.8, 2)
    c.text(540, 300, '$$$,$$$,$$$', 2.4, C['ink'], 16); c.text(540, 300, '$$$,$$$,$$$', 2.4, C['gold'], 6)
    c.paper(4)
    return c.out()
SCENES = [scene1, scene2, scene3]
