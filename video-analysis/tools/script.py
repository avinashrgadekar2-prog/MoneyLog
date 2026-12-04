import sys, json, re, difflib, numpy as np
cj, out = sys.argv[1:3]
d = json.load(open(cj)); fps = d['fps']; H = d['H']; W = d['W']
segs = d['segments']
def clean(t):
    t = t.replace('‘',"'").replace('’',"'").replace('“','"').replace('”','"')
    t = re.sub(r"^[^A-Za-z0-9\"']+", '', t); t = re.sub(r"[^A-Za-z0-9.,!?'\"%$-]+$", '', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t
def norm(t): return re.sub(r'[^a-z0-9]', '', t.lower())
def sim(a, b): return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
def is_text(t): return bool(re.search(r'[A-Za-z]{2,}', t))
groups = []; cur = None
for s in segs:
    t = clean(s.get('text', ''))
    empty = not s.get('px') or s.get('px', 0) < 120
    if empty:
        if cur: groups.append(cur); cur = None
        continue
    read = dict(text=t, conf=s.get('conf', 0), n=s['n_frames'], t0=s['t0'], t1=s['t1'], box=s.get('box'), px=s.get('px', 0))
    if cur is None: cur = [read]; continue
    # split inside a run when two confident reads disagree
    strong_prev = [r for r in cur if r['conf'] >= 75 and is_text(r['text'])]
    if read['conf'] >= 75 and is_text(t) and strong_prev and sim(strong_prev[-1]['text'], t) < 0.6:
        groups.append(cur); cur = [read]
    else: cur.append(read)
if cur: groups.append(cur)
caps = []
for g in groups:
    cand = [r for r in g if is_text(r['text'])]
    if not cand: continue
    best = max(cand, key=lambda r: (round(r['conf']/3), r['n']))
    if best['conf'] < 50:
        from spellchecker import SpellChecker
        global _SP
        try: _SP
        except NameError: _SP = SpellChecker()
        tk = re.findall(r"[A-Za-z]+", best['text'])
        if not tk or sum(1 for w in tk if _SP.known([w.lower()])) / len(tk) < 0.99 or best['conf'] < 20: continue
    short_ok = {'a','i','in','to','is','it','of','on','at','an','as','be','by','he','me','my','no','or','so','up','us','we','go','do','if','oh','ok'}
    toks = best['text'].split()
    if len(toks) == 1 and len(norm(toks[0])) <= 2 and norm(toks[0]) not in short_ok and best['conf'] < 90: continue
    t0, t1 = g[0]['t0'], g[-1]['t1']
    b = best['box']
    caps.append(dict(t0=t0, t1=t1, dur=round(t1-t0,3), text=best['text'], conf=round(best['conf'],1), low_conf=best['conf'] < 75,
        words=len(best['text'].split()), chars=len(best['text']),
        box_h_px=(b[3]-b[1]) if b else None, box_w_px=(b[2]-b[0]) if b else None,
        center_x_pct=round((b[0]+b[2])/2/1080*100,1) if b else None, center_y_pct=round((b[1]+b[3])/2/(1080*H/W)*100,1) if b else None))
# merge consecutive identical captions split by flicker
m = []
for c in caps:
    if m and sim(m[-1]['text'], c['text']) > 0.85 and c['t0'] - m[-1]['t1'] < 0.25:
        p = m[-1]; p['t1'] = c['t1']; p['dur'] = round(p['t1']-p['t0'],3)
        if c['conf'] > p['conf']: p.update(text=c['text'], conf=c['conf'], words=c['words'], chars=c['chars'], low_conf=c['low_conf'])
    else: m.append(c)
caps = [c for c in m if c['dur'] > 2.5/fps or (c['dur'] > 1.5/fps and c['conf'] >= 90)]
# caption entrance animation, measured on per-frame caption mask size
FR = d['frames']
def anim(c):
    fa = int(round(c['t0']*fps)); fb = int(round(c['t1']*fps))
    hs = [(f['box'][3]-f['box'][1]) if f['box'] else 0 for f in FR[fa:fb]]
    ws = [(f['box'][2]-f['box'][0]) if f['box'] else 0 for f in FR[fa:fb]]
    px = [f['px'] for f in FR[fa:fb]]
    if not px or max(px) == 0: return None
    full = max(px); k = next((i for i, v in enumerate(px) if v >= 0.9*full), 0)
    h0 = hs[0] / max(max(hs), 1)
    return dict(frames_to_full=k, first_frame_height_ratio=round(h0,3), first_frame_px_ratio=round(px[0]/full,3), first_frame_width_ratio=round(ws[0]/max(max(ws),1),3))
for c in caps: c['entrance'] = anim(c)
script = ' '.join(c['text'] for c in caps)
words = script.split()
sent = [s.strip() for s in re.split(r'(?<=[.!?])\s+', script) if s.strip()]
dur_span = caps[-1]['t1'] - caps[0]['t0'] if caps else 0
gaps = [round(b['t0'] - a['t1'], 3) for a, b in zip(caps, caps[1:])]
arr = lambda k: np.array([c[k] for c in caps if c[k] is not None], float)
st = dict(captions=len(caps), words=len(words), words_per_min=round(len(words)/dur_span*60,1) if dur_span else 0,
    words_per_caption_mean=round(float(arr('words').mean()),2), words_per_caption_dist={str(k): int((arr('words')==k).sum()) for k in range(1,7)},
    caption_dur_mean_s=round(float(arr('dur').mean()),3), caption_dur_median_s=round(float(np.median(arr('dur'))),3),
    gap_median_s=round(float(np.median(gaps)),3) if gaps else None, caption_coverage_pct=round(float(arr('dur').sum()/d['frames'][-1]['t']*100),1),
    first_caption_t=caps[0]['t0'] if caps else None, sentences=len(sent), words_per_sentence_mean=round(float(np.mean([len(s.split()) for s in sent])),2) if sent else 0,
    questions=sum(s.endswith('?') for s in sent), exclamations=sum(s.endswith('!') for s in sent),
    numbers=len(re.findall(r'\b\d[\d,.]*\b', script)), low_conf_captions=sum(c['low_conf'] for c in caps),
    mean_ocr_conf=round(float(arr('conf').mean()),1),
    entrance_frames_to_full_median=float(np.median([c['entrance']['frames_to_full'] for c in caps if c['entrance']])),
    entrance_frames_to_full_mean=round(float(np.mean([c['entrance']['frames_to_full'] for c in caps if c['entrance']])),2),
    entrance_first_frame_height_ratio_median=float(np.median([c['entrance']['first_frame_height_ratio'] for c in caps if c['entrance']])),
    entrance_first_frame_px_ratio_median=float(np.median([c['entrance']['first_frame_px_ratio'] for c in caps if c['entrance']])),
    caption_box_h_px_median=float(np.median(arr('box_h_px'))) if len(arr('box_h_px')) else None,
    caption_center_y_pct_median=float(np.median(arr('center_y_pct'))) if len(arr('center_y_pct')) else None,
    caption_center_x_pct_median=float(np.median(arr('center_x_pct'))) if len(arr('center_x_pct')) else None)
json.dump(dict(stats=st, sentences=sent, captions=caps, script=script), open(out, 'w'), indent=1)
print(json.dumps(st))
