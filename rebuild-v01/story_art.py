# Original art for the rebuild of video 1's story (Basil I, 867). Drawn in code with the ink toolkit in ../test10/art.py.
import sys, math, numpy as np, cv2
sys.path.insert(0, '/tmp/claude-0/s/928145969146/scratchpad/test10')
from art import Canvas, C, hx, mul, mix, catmull, full, INK, W, H, K
C = dict(C); C.update(purple=hx('#5B3A78'), purple_d=hx('#3A2452'), crimson=hx('#9E2B3A'), teal=hx('#2F6F73'), green=hx('#4E6B3A'), grey=hx('#8C8A9A'),
                      white=hx('#E9E2D6'), horse=hx('#6B3E2E'), night=hx('#141A2E'), torch=hx('#F0A04B'))
# ------------------------------------------------------------------ characters
SPEC = {
 'basil':   dict(skin=C['skin'], hair='curly', hair_col=C['ink'], beard='short', beard_col=C['ink'], robe=C['brown'], trim=None, jaw=1.12, brow=1.3),
 'basil_r': dict(skin=C['skin'], hair='curly', hair_col=C['ink'], beard='short', beard_col=C['ink'], robe=C['crimson'], trim=C['gold'], jaw=1.12, brow=1.3),
 'basil_k': dict(skin=C['skin'], hair='curly', hair_col=C['ink'], beard='short', beard_col=C['ink'], robe=C['purple'], trim=C['gold'], jaw=1.12, brow=1.3, crown=True),
 'michael': dict(skin=hx('#EFA08E'), hair='curls', hair_col=hx('#6E3F24'), beard=None, robe=C['purple'], trim=C['gold'], jaw=0.92, brow=0.9, crown=True),
 'bardas':  dict(skin=hx('#D98C7C'), hair='short', hair_col=C['grey'], beard='full', beard_col=C['grey'], robe=C['teal'], trim=C['gold'], jaw=1.05, brow=1.1, old=True),
 'eudokia': dict(skin=hx('#F0A894'), hair='veil', hair_col=C['ink'], beard=None, robe=C['crimson'], trim=C['gold'], jaw=0.88, brow=0.8),
 'fav':     dict(skin=hx('#E8957F'), hair='short', hair_col=C['brown'], beard=None, robe=C['green'], trim=C['gold'], jaw=0.95, brow=0.9),
}
def person(c, who, cx, cy, u, face=1, expr='neutral', pose=0, body='bust', gesture='down', light=(-1, 0), rim=None):
    """cx, cy = head centre (design px); u = half head-height in px; face = +1 looks right, -1 looks left."""
    sp = SPEC[who]; rim = rim or C['red']; j = sp['jaw']
    T = lambda pts: [(cx + face*x*u, cy + y*u) for x, y in pts]
    bob = [0, -0.03, 0.01, -0.04][pose % 4]; cy = cy + bob*u
    lw = max(1.6, u*0.028)
    # ---------------- body
    if body == 'bust':
        sh = T([(-2.1, 3.6), (-1.95, 2.0), (-1.2, 1.3), (-0.35, 1.05), (0.45, 1.05), (1.25, 1.3), (2.0, 2.0), (2.15, 3.6)])
        m = c.mask(sh); c.fill(m, sp['robe']); c.flecks(m, mul(sp['robe'], 1.35), n=int(u*2), alpha=0.35)
        c.rim(m, rim, light[0], light[1], u*0.25, 0.55, soft=u*0.05); c.outline(sh, lw*1.3)
        if sp.get('trim'):
            band = T([(-0.95, 1.18), (0.95, 1.18), (1.05, 1.55), (0.2, 1.75), (-0.2, 1.75), (-1.05, 1.55)])
            mb = c.mask(band); c.fill(mb, sp['trim']); c.stipple(mb, C['crimson'], density=0.004, r=(2, 4), alpha=0.9); c.outline(band, lw)
            for k in range(5): x = -0.7 + k*0.35; c.fill(c.emask(cx + face*x*u, cy + 1.42*u, u*0.06, u*0.06), C['white'])
        else:
            c.stroke(T([(-0.6, 1.2), (0, 1.75), (0.6, 1.2)]), lw)
        for fx in ([(-1.6, 2.4), (-1.3, 3.2)], [(1.5, 2.2), (1.25, 3.0)]): c.stroke(T(fx), lw*0.9, taper=(0.4, 0.4))
    else:  # full figure, robe to the feet; u small
        robe = T([(-0.95, 1.2), (0.95, 1.2), (1.5, 4.6), (1.85, 7.6), (-1.85, 7.6), (-1.5, 4.6)])
        if body == 'kneel': robe = T([(-0.95, 1.2), (0.95, 1.2), (1.6, 3.6), (2.2, 5.0), (-1.9, 5.0), (-1.5, 3.6)])
        m = c.mask(robe); c.fill(m, sp['robe']); c.flecks(m, mul(sp['robe'], 1.35), n=int(u*3), alpha=0.35); c.rim(m, rim, light[0], light[1], u*0.35, 0.5, soft=u*0.08)
        if sp.get('trim'):
            st = T([(-0.25, 1.25), (0.25, 1.25), (0.3, 7.5), (-0.3, 7.5)] if body != 'kneel' else [(-0.25, 1.25), (0.25, 1.25), (0.3, 4.9), (-0.3, 4.9)])
            ms = c.mask(st, smooth=False); c.fill(ms, sp['trim']); c.stipple(ms, C['crimson'], density=0.006, r=(1.5, 3), alpha=0.8)
        c.outline(robe, lw*1.2)
        for fx in ([(-0.9, 3.0), (-1.2, 6.8)], [(0.8, 3.4), (1.0, 7.0)]): c.stroke(T(fx), lw*0.8, taper=(0.4, 0.4))
        arm = {'down': [(0.9, 1.4), (1.35, 3.2), (1.25, 4.4)], 'point': [(0.9, 1.4), (2.0, 1.9), (3.1, 2.0)], 'reach': [(0.9, 1.4), (1.9, 2.2), (2.8, 1.6)],
               'sword': [(0.9, 1.4), (1.7, 0.4), (1.9, -0.9)], 'cup': [(0.9, 1.4), (1.3, 2.4), (0.6, 0.9)], 'kneel': [(0.9, 1.4), (1.5, 2.6), (1.7, 3.4)]}[gesture]
        q = T(arm); c.stroke(q, u*0.55, sp['robe'], taper=(0, 0.2), jitter=0); c.stroke(q, lw, taper=(0, 0))
        hxp, hyp = q[-1]; hm = c.emask(hxp, hyp, u*0.24, u*0.22); c.fill(hm, sp['skin']); c.eoutline(hxp, hyp, u*0.24, u*0.22, lw*0.8)
        if gesture == 'sword':
            c.stroke([(hxp, hyp), (hxp + face*u*0.5, hyp - u*3.2)], u*0.16, C['white'], taper=(0, 0.6), jitter=0); c.stroke([(hxp, hyp), (hxp + face*u*0.5, hyp - u*3.2)], lw*0.7, taper=(0, 0.6))
            c.stroke([(hxp - u*0.4, hyp + u*0.05), (hxp + u*0.4, hyp - u*0.05)], u*0.12, C['gold'], taper=(0, 0))
        if gesture == 'cup':
            cup = [(hxp - u*0.25, hyp - u*0.45), (hxp + u*0.25, hyp - u*0.45), (hxp + u*0.12, hyp - u*0.05), (hxp - u*0.12, hyp - u*0.05)]
            c.fill(c.mask(cup, smooth=False), C['gold']); c.outline(cup, lw*0.8, smooth=False)
    # ---------------- neck + head
    nk = T([(-0.35, 0.7), (0.4, 0.7), (0.38, 1.25), (-0.3, 1.25)]); c.fill(c.mask(nk, smooth=False), mul(sp['skin'], 0.72))
    head = T([(-0.78, -0.3), (-0.6, -0.85), (0, -1.02), (0.52, -0.9), (0.8, -0.5), (0.84, 0.05), (0.74*j, 0.55), (0.42*j, 0.95*j), (0, 1.02*j), (-0.42, 0.88*j), (-0.72, 0.45)])
    m = c.mask(head); c.fill(m, sp['skin'])
    c.airbrush(m, cx - face*0.3*u, cy + 0.6*u, u*0.6, mul(sp['skin'], 0.78), 0.35)
    c.rim(m, rim, light[0]*face if False else light[0], light[1], u*0.22, 0.8, soft=u*0.05)
    if sp.get('beard') is None and not sp.get('old'):
        pass
    else:
        wt = cv2.GaussianBlur(c.emask(cx + face*0.2*u, cy + 0.6*u, u*0.7, u*0.45), (0, 0), u*0.12*K)
        c.stipple(m, mul(sp['skin'], 0.62), density=0.012, alpha=0.5, weight=wt)
    ear = T([(-0.72, -0.12), (-1.0, -0.2), (-1.05, 0.2), (-0.78, 0.42)]); me = c.mask(ear); c.fill(me, sp['skin']); c.outline(ear, lw, closed=False)
    c.stroke(T([(-0.86, -0.05), (-0.95, 0.12), (-0.84, 0.28)]), lw*0.7)
    if sp.get('beard'):
        bd = T([(-0.72, 0.2), (-0.55, 0.65), (-0.1, 1.1*j), (0.35, 1.05*j), (0.72*j, 0.65), (0.8, 0.3), (0.6, 0.55), (0.35, 0.8), (-0.1, 0.78), (-0.45, 0.5)] if sp['beard'] == 'short'
               else [(-0.74, 0.1), (-0.65, 0.8), (-0.25, 1.55), (0.25, 1.65), (0.7, 1.1), (0.84, 0.3), (0.6, 0.55), (0.35, 0.8), (-0.1, 0.78), (-0.45, 0.5)])
        mb = c.mask(bd); c.fill(mb, sp['beard_col']); c.flecks(mb, mul(sp['beard_col'], 1.6), n=int(u*1.2), ln=(3, 8), alpha=0.6); c.outline(bd, lw)
    c.outline(head, lw*1.2)
    # ---------------- face
    eye_y = -0.02; near, far = 0.36, -0.14
    shock = expr == 'shock'; sleep = expr == 'sleep' or (pose == 3 and expr in ('neutral', 'smirk'))
    for ex, sc_ in ((near, 1.0), (far, 0.85)):
        X, Y = cx + face*ex*u, cy + eye_y*u; rx, ry = u*0.15*sc_, u*(0.13 if shock else 0.09)*sc_
        by = Y - u*(0.28 if shock else 0.2); tilt = {'angry': 0.1, 'smirk': -0.03, 'whisper': 0.05}.get(expr, 0)*u*sp['brow']
        c.stroke([(X - face*rx*1.3, by - tilt*face*0), (X, by - u*0.04 + (tilt if face > 0 else 0)), (X + face*rx*1.3, by + tilt)], lw*1.6*sp['brow'], taper=(0.3, 0.5))
        if sleep:
            c.stroke([(X - rx, Y), (X, Y + ry*0.6), (X + rx, Y)], lw*1.1)
        else:
            c.fill(c.emask(X, Y, rx, ry), hx('#D9D6EE')); pr = u*(0.035 if shock else 0.055)*sc_
            c.fill(c.emask(X + face*rx*0.25, Y + ry*0.1, pr, pr), INK)
            lid = 0.25 if expr in ('smirk', 'whisper', 'angry') else 0
            c.stroke([(X - rx*1.2, Y - ry*(0.1 - lid*3)), (X, Y - ry*(1.15 - lid*4)), (X + rx*1.2, Y - ry*(0.2 - lid*3))], lw*1.15, taper=(0.2, 0.3))
            c.stroke([(X - rx*0.8, Y + ry*1.2), (X + rx*0.8, Y + ry*1.1)], lw*0.6, taper=(0.4, 0.4))
            if sp.get('old'): c.hatch(X + face*rx*1.6, Y + ry*0.2, 90, n=3, length=u*0.12, gap=u*0.05, w=lw*0.6)
    nose = T([(0.42, 0.14), (0.55, 0.3), (0.64, 0.44), (0.5, 0.53), (0.36, 0.5)]); mn = c.mask(nose); c.fill(mn, mul(sp['skin'], 1.04))
    c.stroke(nose[1:4], lw*1.1, taper=(0.6, 0.1)); c.fill(c.emask(cx + face*0.45*u, cy + 0.5*u, u*0.04, u*0.025), INK)
    mx, my = cx + face*0.32*u, cy + 0.72*u
    if expr == 'shock' or expr == 'sleep':
        mo = c.emask(mx, my, u*0.13, u*(0.16 if shock else 0.06)); c.fill(mo, INK); c.flecks(mo, C['grey'], n=10, alpha=0.4)
    elif expr == 'smirk':
        c.stroke([(mx - face*u*0.2, my + u*0.02), (mx + face*u*0.05, my + u*0.03), (mx + face*u*0.2, my - u*0.07)], lw*1.2)
    elif expr == 'whisper':
        mo = c.emask(mx + face*u*0.05, my, u*0.06, u*0.05); c.fill(mo, INK)
    elif expr == 'angry':
        c.stroke([(mx - face*u*0.2, my + u*0.03), (mx, my - u*0.01), (mx + face*u*0.2, my + u*0.05)], lw*1.3)
    else:
        c.stroke([(mx - face*u*0.18, my), (mx, my + u*0.03 + (0.01*u if pose % 2 else 0)), (mx + face*u*0.18, my)], lw*1.1)
    if sp.get('old') or who.startswith('basil'): c.hatch(cx + face*0.05*u, cy - 0.65*u, 5, n=3, length=u*0.35, gap=u*0.08, w=lw*0.7, curve=0.05)
    # ---------------- hair / crown / veil
    hc = sp['hair_col']
    if sp['hair'] == 'curly':
        for k, (x, y) in enumerate([(-0.75, -0.25), (-0.6, -0.7), (-0.25, -0.95), (0.15, -1.0), (0.5, -0.85), (0.72, -0.55), (-0.85, 0.15)]):
            r = u*0.26; X, Y = cx + face*x*u, cy + y*u; mm = c.emask(X, Y, r, r*0.85); c.fill(mm, hc); c.flecks(mm, C['violet'], n=6, alpha=0.5); c.eoutline(X, Y, r, r*0.85, lw*0.9)
    elif sp['hair'] == 'curls':
        for k, (x, y) in enumerate([(-0.78, -0.2), (-0.62, -0.62), (-0.3, -0.88), (0.1, -0.95), (0.45, -0.8), (-0.88, 0.2), (-0.75, 0.55)]):
            r = u*0.17; X, Y = cx + face*x*u, cy + y*u; mm = c.emask(X, Y, r, r); c.fill(mm, hc); c.rim(mm, hx('#B9744A'), -0.5, -1, r*0.4, 0.7, 2); c.eoutline(X, Y, r, r, lw*0.8)
            c.stroke([(X - r*0.4, Y), (X, Y + r*0.4), (X + r*0.3, Y)], lw*0.6)
    elif sp['hair'] == 'short':
        hr = T([(-0.8, 0.0), (-0.82, -0.55), (-0.45, -0.98), (0.1, -1.08), (0.6, -0.92), (0.82, -0.5), (0.6, -0.62), (0.1, -0.7), (-0.4, -0.55), (-0.62, -0.1)])
        mh = c.mask(hr); c.fill(mh, hc); c.flecks(mh, mul(hc, 1.4), n=int(u*0.8), alpha=0.6); c.outline(hr, lw)
    elif sp['hair'] == 'veil':
        vl = T([(-1.25, 1.6), (-1.05, -0.4), (-0.55, -1.05), (0.15, -1.15), (0.75, -0.85), (0.95, -0.3), (0.78, -0.2), (0.3, -0.72), (-0.35, -0.6), (-0.75, 0.2), (-0.7, 1.4)])
        mv = c.mask(vl); c.fill(mv, C['white']); c.rim(mv, C['gold'], -1, 0, u*0.15, 0.4, 3); c.outline(vl, lw)
        c.stroke(T([(-0.62, -0.62), (0.3, -0.8)]), u*0.08, C['ink'], taper=(0.3, 0.3))
    if sp.get('crown'):
        cr = T([(-0.82, -0.62), (0.82, -0.62), (0.86, -1.0), (0.4, -1.18), (0, -1.38), (-0.4, -1.18), (-0.86, -1.0)])
        mc = c.mask(cr); c.fill(mc, C['gold']); c.rim(mc, hx('#FFF1C2'), -0.5, -1, u*0.1, 0.8, 2); c.stipple(mc, mul(C['gold'], 0.7), density=0.006, alpha=0.6); c.outline(cr, lw)
        for k, x in enumerate((-0.5, 0, 0.5)): c.fill(c.emask(cx + face*x*u, cy - 0.82*u, u*0.08, u*0.1), [C['crimson'], C['blue2'], C['crimson']][k]); c.eoutline(cx + face*x*u, cy - 0.82*u, u*0.08, u*0.1, lw*0.6)
        for x in (-0.86, 0.86):                                                                                   # pendilia
            for k in range(3): c.fill(c.emask(cx + face*x*u, cy + (-0.45 + k*0.22)*u, u*0.05, u*0.05), C['white']); c.eoutline(cx + face*x*u, cy + (-0.45 + k*0.22)*u, u*0.05, u*0.05, lw*0.5)
def horse(c, x0, y0, s, pose=0):
    """rearing horse, facing left; (x0, y0) = hindquarters on the ground; s = scale"""
    T = lambda pts: [(x0 + x*s, y0 + y*s) for x, y in pts]
    lift = [0, -0.06, 0.02, -0.08][pose % 4]
    body = T([(0, -1.2), (-0.5, -2.0), (-1.3, -2.8 + lift), (-1.9, -3.0 + lift), (-2.0, -2.5 + lift), (-1.2, -1.6), (-0.4, -0.8), (0.3, -0.7), (0.45, -1.0)])
    m = c.mask(body); c.fill(m, C['horse']); c.rim(m, C['gold'], 0, -1, s*0.18, 0.55, soft=s*0.05); c.flecks(m, mul(C['horse'], 1.4), n=int(s*1.2), alpha=0.35)
    neck = T([(-1.6, -2.9 + lift), (-2.0, -3.6 + lift), (-2.25, -4.3 + lift), (-2.0, -4.4 + lift), (-1.55, -3.7 + lift), (-1.3, -2.8 + lift)]); mn = c.mask(neck); c.fill(mn, C['horse']); c.rim(mn, C['gold'], 0, -1, s*0.12, 0.5, s*0.04)
    hd = T([(-2.25, -4.3 + lift), (-2.75, -4.0 + lift), (-2.95, -3.75 + lift), (-2.75, -3.6 + lift), (-2.2, -3.9 + lift), (-1.95, -4.35 + lift)]); mh = c.mask(hd); c.fill(mh, C['horse'])
    c.outline(body, s*0.05); c.outline(neck, s*0.045); c.outline(hd, s*0.045)
    c.fill(c.emask(x0 - 2.35*s, y0 + (-4.08 + lift)*s, s*0.07, s*0.06), hx('#D9D6EE')); c.fill(c.emask(x0 - 2.37*s, y0 + (-4.08 + lift)*s, s*0.035, s*0.035), INK)
    c.fill(c.emask(x0 - 2.85*s, y0 + (-3.72 + lift)*s, s*0.06, s*0.04), INK)
    for k in range(7): b = -2.0 - k*0.13; c.stroke(T([(b + 0.1, -4.35 + lift + k*0.2), (b + 0.55, -4.1 + lift + k*0.22), (b + 0.75, -3.7 + lift + k*0.24)]), s*0.07, C['ink'], taper=(0.2, 0.6))   # mane
    for leg in ([(-1.7, -2.6 + lift), (-2.3, -2.3 + lift), (-2.2, -1.9 + lift)], [(-1.5, -2.3 + lift), (-2.0, -1.8 + lift), (-1.85, -1.45 + lift)],
                [(0.2, -0.8), (0.25, -0.35), (0.15, 0.0)], [(-0.3, -0.85), (-0.45, -0.4), (-0.4, 0.0)]):
        c.stroke(T(leg), s*0.2, C['horse'], taper=(0, 0.2), jitter=0); c.stroke(T(leg), s*0.04, taper=(0, 0))
    c.stroke(T([(0.4, -1.0), (0.9, -0.6), (1.0, 0.0)]), s*0.12, C['ink'], taper=(0.1, 0.7))   # tail
# ------------------------------------------------------------------ backgrounds
def bg_courtyard(c):
    c.grad(full(), hx('#3E63B8'), hx('#8FA8DE'), (0, 0), (0, 1300))
    for k in range(5):
        x = 60 + k*240; arch = [(x, 1500), (x, 700), (x + 90, 600), (x + 180, 700), (x + 180, 1500)]
        c.fill(c.mask(arch, smooth=False), mul(C['blue'], 0.75)); c.fill(c.mask([(x - 30, 1500), (x - 30, 560), (x, 560), (x, 1500)], smooth=False), C['cream'])
    c.fill(c.mask([(0, 520), (1080, 520), (1080, 600), (0, 600)], smooth=False), C['cream']); c.streaks(full(), C['white'], n=40, alpha=0.15); c.blur(5)
    c.grad(c.mask([(0, 1500), (1080, 1500), (1080, 1920), (0, 1920)], smooth=False), hx('#C9A27A'), hx('#8A6A52'), (0, 1500), (0, 1920))
    c.stipple(c.mask([(0, 1500), (1080, 1500), (1080, 1920), (0, 1920)], smooth=False), mul(C['brown'], 0.9), density=0.002, alpha=0.5)
def bg_night(c, torch=True):
    c.grad(full(), C['night'], mul(C['navy'], 0.9), (0, 0), (0, 1920)); c.streaks(full(), C['blue'], n=70, alpha=0.2)
    if torch:
        for x in (140, 940): c.airbrush(full(), x, 700, 260, C['torch'], 0.45); c.fill(c.emask(x, 700, 22, 40), hx('#FFE0A0'))
    c.blur(4)
def bg_mosaic(c):
    c.fill(full(), mul(C['gold'], 0.75)); c.stipple(full(), mul(C['gold'], 1.15), density=0.0015, r=(3, 7), alpha=0.6); c.stipple(full(), mul(C['brown'], 0.9), density=0.0008, r=(2, 5), alpha=0.5)
    arch = [(240, 1920), (240, 700), (540, 380), (840, 700), (840, 1920)]; c.fill(c.mask(arch), mul(C['purple_d'], 0.9)); c.blur(4)
def bg_tent(c):
    c.grad(full(), hx('#B7834F'), hx('#6E4A33'), (0, 0), (0, 1920))
    for k in range(9): x = k*135; c.stroke([(x, 0), (x + 40, 900), (x + 10, 1920)], 6, mul(C['brown'], 0.8), taper=(0, 0))
    c.streaks(full(), C['cream'], n=50, alpha=0.18); c.airbrush(full(), 540, 600, 500, C['torch'], 0.3); c.blur(5)
# ------------------------------------------------------------------ scenes (each returns BGR at 2x)
def S_horse(p):        # WS courtyard: horse rears, groom grabs the reins
    c = Canvas(C['blue'], seed=10 + p); bg_courtyard(c)
    horse(c, 1040, 1760, 250, p)
    person(c, 'basil', 190, 1150, 72, face=1, expr='angry', pose=p, body='full', gesture='reach', light=(1, -1), rim=C['gold'])
    c.stroke([(190 + 2.8*72, 1150 + 1.6*72), (300, 1000), (1040 - 2.7*250, 1760 - 3.9*250)], 5, C['ink'], taper=(0, 0))   # reins
    c.paper(4); return c.out()
def S_emperor_cu(p, expr='neutral', dark=False):
    c = Canvas(C['blue'], seed=20 + p)
    if dark: bg_night(c)
    else: bg_courtyard(c); c.blur(6)
    person(c, 'michael', 540, 860, 330, face=-1, expr=expr, pose=p, light=(1, -0.4) if not dark else (-1, 0.3), rim=C['gold'] if not dark else C['torch'])
    c.paper(4); return c.out()
def S_hire(p):         # emperor points, groom kneels
    c = Canvas(C['blue'], seed=30 + p); bg_courtyard(c)
    person(c, 'michael', 760, 930, 82, face=-1, expr='smirk', pose=p, body='full', gesture='point', light=(-1, -1), rim=C['gold'])
    person(c, 'basil', 330, 1250, 82, face=1, expr='neutral', pose=p, body='kneel', gesture='kneel', light=(1, -1), rim=C['gold'])
    c.paper(4); return c.out()
def S_basil_cu(p, who='basil', expr='smirk', dark=False):
    c = Canvas(C['blue'], seed=40 + p)
    if dark: bg_night(c)
    else: bg_mosaic(c)
    person(c, who, 540, 880, 320, face=1, expr=expr, pose=p, light=(-1, -0.2), rim=C['red'] if not dark else C['torch'])
    if dark: c.comp((cv2.GaussianBlur(c.mask([(0, 0), (520, 0), (380, 1920), (0, 1920)], smooth=False), (0, 0), 60*K)*0.75).astype(np.uint8), C['night'])
    c.paper(4); return c.out()
def S_door(p):         # night corridor: Basil sleeps outside the emperor's door
    c = Canvas(C['night'], seed=50 + p); bg_night(c)
    door = [(330, 1650), (330, 560), (540, 430), (750, 560), (750, 1650)]; md = c.mask(door, smooth=False); c.fill(md, mul(C['brown'], 0.8))
    for x in (400, 540, 680): c.stroke([(x, 600), (x, 1640)], 4, mul(C['brown'], 0.5), taper=(0, 0))
    c.outline(door, 5, smooth=False); c.fill(c.emask(700, 1120, 18, 18), C['gold'])
    c.fill(c.mask([(0, 1650), (1080, 1650), (1080, 1920), (0, 1920)], smooth=False), mul(C['navy'], 0.7))
    person(c, 'basil_r', 520, 1500, 72, face=1, expr='sleep', pose=p, body='full', gesture='down', light=(-1, 0), rim=C['torch'])
    c.paper(4); return c.out()
def S_wedding(p):
    c = Canvas(C['gold'], seed=60 + p); bg_mosaic(c)
    person(c, 'michael', 540, 640, 120, face=1, expr='smirk', pose=p, body='full', gesture='down', light=(0, -1), rim=hx('#FFF1C2'))
    person(c, 'basil_r', 300, 1000, 120, face=1, expr='neutral', pose=p, body='full', gesture='down', light=(1, 0), rim=C['gold'])
    person(c, 'eudokia', 780, 1010, 115, face=-1, expr='neutral', pose=p, body='full', gesture='down', light=(-1, 0), rim=C['gold'])
    c.paper(4); return c.out()
def S_throne(p):       # Bardas on the throne, really running the empire
    c = Canvas(C['gold'], seed=70 + p); bg_mosaic(c)
    th = [(360, 1650), (360, 900), (540, 760), (720, 900), (720, 1650)]; mt = c.mask(th, smooth=False); c.fill(mt, C['gold']); c.stipple(mt, C['crimson'], density=0.002, r=(3, 6)); c.outline(th, 6, smooth=False)
    person(c, 'bardas', 540, 1010, 95, face=1, expr='angry', pose=p, body='full', gesture='down', light=(-1, -1), rim=hx('#FFF1C2'))
    c.fill(c.mask([(0, 1650), (1080, 1650), (1080, 1920), (0, 1920)], smooth=False), mul(C['purple_d'], 1.0)); c.paper(4); return c.out()
def S_bardas_cu(p):
    c = Canvas(C['gold'], seed=80 + p); bg_mosaic(c); c.blur(4)
    person(c, 'bardas', 540, 860, 330, face=-1, expr='angry', pose=p, light=(1, -0.3), rim=C['red']); c.paper(4); return c.out()
def S_whisper(p):      # two-shot: Basil whispers into the emperor's ear
    c = Canvas(C['night'], seed=90 + p); bg_night(c)
    person(c, 'michael', 650, 900, 250, face=-1, expr='shock' if p % 2 else 'neutral', pose=p, light=(1, 0), rim=C['torch'])
    person(c, 'basil_r', 250, 820, 250, face=1, expr='whisper', pose=p, light=(-1, 0), rim=C['red'])
    c.paper(4); return c.out()
def S_tent(p):         # campaign tent: Basil strikes Bardas down in front of the emperor
    c = Canvas(C['brown'], seed=100 + p); bg_tent(c)
    person(c, 'michael', 840, 900, 78, face=-1, expr='shock', pose=p, body='full', gesture='down', light=(-1, 0), rim=C['torch'])
    person(c, 'basil_r', 300, 980, 82, face=1, expr='angry', pose=p, body='full', gesture='sword', light=(1, -1), rim=C['torch'])
    person(c, 'bardas', 560, 1360, 78, face=-1, expr='shock', pose=p, body='kneel', gesture='kneel', light=(-1, -1), rim=C['torch'])
    c.paper(4); return c.out()
def S_crown(p):        # low angle: Basil crowned
    c = Canvas(C['gold'], seed=110 + p); bg_mosaic(c)
    for k in range(10): a = -math.pi/2 + (k - 4.5)*0.16; c.stroke([(540, 600), (540 + 1400*math.cos(a), 600 + 1400*math.sin(a))], 40, hx('#FFE7A8'), taper=(0.9, 0), jitter=0)
    c.blur(2); person(c, 'basil_k', 540, 900, 300, face=1, expr='smirk', pose=p, light=(0, -1), rim=hx('#FFF1C2')); c.paper(4); return c.out()
def S_drinking(p):     # emperor drinks, new favourite at his side
    c = Canvas(C['night'], seed=120 + p); bg_night(c)
    table = [(0, 1450), (1080, 1450), (1080, 1920), (0, 1920)]; c.fill(c.mask(table, smooth=False), mul(C['brown'], 0.8))
    person(c, 'fav', 790, 880, 92, face=-1, expr='smirk', pose=p, body='full', gesture='down', light=(-1, 0), rim=C['torch'])
    person(c, 'michael', 360, 860, 100, face=1, expr='smirk', pose=p, body='full', gesture='cup', light=(1, 0), rim=C['torch'])
    for x in (200, 520, 860): c.fill(c.emask(x, 1500, 70, 22), C['gold']); c.eoutline(x, 1500, 70, 22, 3)
    c.paper(4); return c.out()
def S_feast(p):        # WS: feast over, emperor slumped asleep at the table
    c = Canvas(C['night'], seed=130 + p); bg_night(c)
    table = [(80, 1350), (1000, 1350), (1060, 1560), (20, 1560)]; c.fill(c.mask(table, smooth=False), C['white']); c.outline(table, 5, smooth=False)
    c.fill(c.mask([(20, 1560), (1060, 1560), (1060, 1640), (20, 1640)], smooth=False), mul(C['crimson'], 0.8))
    person(c, 'michael', 540, 1200, 95, face=1, expr='sleep', pose=p, light=(0, -1), rim=C['torch'])
    for x, y in [(200, 1420), (330, 1460), (800, 1430), (920, 1470), (660, 1490)]: c.fill(c.emask(x, y, 38, 14), C['gold']); c.eoutline(x, y, 38, 14, 3)
    c.stroke([(700, 1400), (760, 1470)], 12, C['gold'], taper=(0, 0)); c.paper(4); return c.out()
def S_lock(p):         # INS: the broken bolt on the bedroom door
    c = Canvas(C['brown'], seed=140 + p)
    c.grad(full(), mul(C['brown'], 0.9), mul(C['brown'], 0.45), (0, 0), (0, 1920))
    for k in range(9): y = 150 + k*200; c.stroke([(0, y), (540, y + 20), (1080, y - 10)], 5, mul(C['brown'], 0.4), taper=(0, 0))
    plate = [(260, 700), (820, 700), (820, 1220), (260, 1220)]; m = c.mask(plate, smooth=False); c.fill(m, C['grey']); c.rim(m, C['white'], -1, -1, 30, 0.5, 6); c.outline(plate, 6, smooth=False)
    bolt = [(300, 900), (700 + p*4, 860), (760 + p*4, 980), (310, 1010)]; mb = c.mask(bolt, smooth=False); c.fill(mb, mul(C['grey'], 0.7)); c.outline(bolt, 5, smooth=False)
    for x, y in [(330, 760), (750, 760), (330, 1160), (750, 1160)]: c.fill(c.emask(x, y, 18, 18), mul(C['grey'], 0.5)); c.eoutline(x, y, 18, 18, 3)
    c.stroke([(560, 840), (590, 900), (570, 950), (600, 1020)], 6, C['ink'], taper=(0.2, 0.2))   # crack
    c.airbrush(full(), 300, 500, 400, C['torch'], 0.25); c.paper(5); return c.out()
def S_bed(p):          # WS: emperor wakes; figures in the lit doorway
    c = Canvas(C['night'], seed=150 + p); bg_night(c, torch=False)
    door = [(620, 1400), (620, 500), (980, 500), (980, 1400)]; c.fill(c.mask(door, smooth=False), C['torch']); c.airbrush(full(), 800, 900, 450, C['torch'], 0.35)
    c.comp(c.mask([(620, 1400), (980, 1400), (1080, 1920), (300, 1920)], smooth=False)//3, C['torch'])                                       # light spill
    for x, s_ in ((700, 1.0), (790, 1.15), (900, 1.0)):
        fig = [(x - 55*s_, 1400), (x - 45*s_, 900), (x, 860), (x + 45*s_, 900), (x + 55*s_, 1400)]; c.fill(c.mask(fig), C['ink']); c.fill(c.emask(x, 820 - 40*(s_ - 1), 40*s_, 46*s_), C['ink'])
    c.stroke([(930, 880), (960, 620)], 8, C['ink'], taper=(0, 0.5))
    bed = [(0, 1500), (560, 1450), (600, 1700), (0, 1760)]; c.fill(c.mask(bed, smooth=False), C['white']); c.outline(bed, 5, smooth=False)
    person(c, 'michael', 230, 1380, 110, face=1, expr='shock', pose=p, light=(1, 0), rim=C['torch'])
    c.paper(4); return c.out()
def S_doorway(p):      # POV from the bed: Basil in the doorway, men behind him
    c = Canvas(C['torch'], seed=160 + p); c.grad(full(), hx('#F7B562'), hx('#C86A3A'), (0, 0), (0, 1920))
    for x in (230, 850): c.fill(c.mask([(x - 120, 1920), (x - 90, 1000), (x, 900), (x + 90, 1000), (x + 120, 1920)]), mul(C['night'], 1.0)); c.fill(c.emask(x, 860, 85, 95), C['night'])
    c.blur(5)
    person(c, 'basil_k', 540, 760, 210, face=-1, expr='neutral', pose=p, light=(0, -1), rim=hx('#FFE0A0'))
    c.comp((c.mask([(0, 0), (1080, 0), (1080, 1920), (0, 1920)], smooth=False)*0.35).astype(np.uint8), mul(C['night'], 1.0))   # backlit: darken figure
    c.paper(4); return c.out()
def S_shadow(p):       # swords come down: only shadows on the wall
    c = Canvas(C['torch'], seed=170 + p); c.grad(full(), hx('#E8964F'), hx('#7A3A2A'), (0, 0), (0, 1920))
    c.airbrush(full(), 540, 700, 500, hx('#FFD08A'), 0.4)
    for k, (x, a) in enumerate([(380, -0.6 - p*0.08), (700, 0.5 + p*0.08)]):
        c.fill(c.mask([(x - 90, 1920), (x - 70, 1100), (x, 1000), (x + 70, 1100), (x + 90, 1920)]), mul(C['night'], 1.1)); c.fill(c.emask(x, 950, 70, 80), mul(C['night'], 1.1))
        c.stroke([(x, 1080), (x + 600*math.sin(a), 1080 - 600*math.cos(a))], 26, mul(C['night'], 1.1), taper=(0, 0.3))
    c.blur(3); c.paper(5); return c.out()
def S_dawn(p):         # morning: Basil alone on the throne
    c = Canvas(C['gold'], seed=180 + p); bg_mosaic(c)
    for k in range(7): x = 100 + k*150; c.stroke([(x, 0), (x + 260, 1920)], 60, hx('#FFE7A8'), taper=(0, 0.6), jitter=0)
    c.blur(3)
    th = [(360, 1650), (360, 900), (540, 760), (720, 900), (720, 1650)]; mt = c.mask(th, smooth=False); c.fill(mt, C['gold']); c.stipple(mt, C['crimson'], density=0.002, r=(3, 6)); c.outline(th, 6, smooth=False)
    person(c, 'basil_k', 540, 1000, 95, face=1, expr='smirk', pose=p, body='full', gesture='down', light=(0, -1), rim=hx('#FFF1C2'))
    c.fill(c.mask([(0, 1650), (1080, 1650), (1080, 1920), (0, 1920)], smooth=False), mul(C['purple_d'], 1.0)); c.paper(4); return c.out()
def S_dynasty(p):      # 867 -> 1056: a row of crowned coin portraits
    c = Canvas(C['purple_d'], seed=190); c.grad(full(), C['purple_d'], C['night'], (0, 0), (0, 1920)); c.stipple(full(), C['gold'], density=0.0005, r=(1, 3), alpha=0.5)
    for k in range(9):
        x, y = 180 + (k % 3)*360, 560 + (k//3)*420; m = c.emask(x, y, 150, 150); c.fill(m, C['gold']); c.rim(m, hx('#FFF1C2'), -0.6, -1, 30, 0.8, 4)
        c.stipple(m, mul(C['gold'], 0.7), density=0.004, alpha=0.6); c.eoutline(x, y, 150, 150, 5); c.eoutline(x, y, 125, 125, 2.5)
        c.fill(c.emask(x, y - 10, 55, 70), mul(C['gold'], 0.72)); c.fill(c.mask([(x - 60, y - 70), (x + 60, y - 70), (x + 50, y - 110), (x - 50, y - 110)], smooth=False), mul(C['gold'], 0.72))
        c.fill(c.mask([(x - 95, y + 120), (x - 70, y + 50), (x + 70, y + 50), (x + 95, y + 120)], smooth=False), mul(C['gold'], 0.72))
    c.text(540, 250, '867', 4.0, C['ink'], 22); c.text(540, 250, '867', 4.0, C['gold'], 8)
    c.text(540, 1850, '1056', 4.0, C['ink'], 22); c.text(540, 1850, '1056', 4.0, C['gold'], 8)
    c.paper(4); return c.out()
SCENES = dict(horse=S_horse, emp_cu=S_emperor_cu, hire=S_hire, basil_cu=S_basil_cu, door=S_door, wedding=S_wedding, throne=S_throne, bardas_cu=S_bardas_cu,
              whisper=S_whisper, tent=S_tent, crown=S_crown, drinking=S_drinking, feast=S_feast, lock=S_lock, bed=S_bed, doorway=S_doorway, shadow=S_shadow, dawn=S_dawn, dynasty=S_dynasty,
              emp_shock=lambda p: S_emperor_cu(p, 'shock', dark=True), basil_dark=lambda p: S_basil_cu(p, 'basil_r', 'angry', dark=True))
