import sys, json, re, collections, difflib, cv2, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/928145969146/scratchpad/tools')
import capmask
from spellchecker import SpellChecker
SP = SpellChecker()
sj, vid = sys.argv[1], sys.argv[2]
d = json.load(open(sj))
if 'captions_pre_vote' in d: d['captions'] = d['captions_pre_vote']
d['captions_pre_vote'] = json.loads(json.dumps(d['captions']))
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)); capmask.setup(W, H)
want = {}
for k, c in enumerate(d['captions']):
    fa, fb = int(round(c['t0']*fps)), int(round(c['t1']*fps)) - 1
    for f in range(fa, fb + 1, 2): want.setdefault(f, []).append(k)   # every 2nd frame of every caption
reads = collections.defaultdict(list); i = 0; prev = None; prev_res = None
while True:
    ok, f = cap.read()
    if not ok: break
    if i in want:
        keep, box, nc = capmask.caption_mask(f)
        if keep.sum() >= 120:
            if prev is not None and prev.shape == keep.shape and (keep & prev).sum() / max((keep | prev).sum(), 1) > 0.97: res = prev_res
            else: res = capmask.ocr(keep)
            prev, prev_res = keep, res
            for k in want[i]: reads[k].append((i, res[0], res[1]))
    i += 1
def clean(t):
    t = t.replace('‘',"'").replace('’',"'").replace('“','"').replace('”','"')
    t = re.sub(r"^[^A-Za-z0-9\"']+", '', t); t = re.sub(r"[^A-Za-z0-9.,!?'\"%$-]+$", '', t)
    return re.sub(r'\s+', ' ', t).strip()
def toks(t): return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|\d[\d,.]*", t)
def quality(t):
    tk = toks(t)
    if not tk: return 0.0
    ok = sum(1 for w in tk if w[0].isdigit() or SP.known([w.lower()]) or (w[0].isupper() and len(w) > 2))
    junk = len(re.findall(r"[^A-Za-z0-9 .,!?'\"$%-]", t))
    return ok / len(tk) - 0.15 * junk
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
sim = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
out = []
for k, c in enumerate(d['captions']):
    rs = [(fi, clean(t), cf) for fi, t, cf in reads.get(k, []) if clean(t)]
    # split into sequential clusters of similar text
    cl = []
    for fi, t, cf in rs:
        if quality(t) < 0.5: continue
        if cl and sim(cl[-1]['rep'], t) >= 0.6: cl[-1]['items'].append((fi, t, cf))
        else: cl.append(dict(rep=t, items=[(fi, t, cf)]))
    # merge clusters that are similar to an earlier one (flicker)
    merged = []
    for x in cl:
        tgt = next((m for m in merged if sim(m['rep'], x['rep']) >= 0.6), None)
        if tgt: tgt['items'] += x['items']
        else: merged.append(x)
    real = [m for m in merged if len(m['items']) >= 2]
    if not real:
        out.append(c); continue
    for j, m in enumerate(real):
        cnt = collections.Counter(t for _, t, _ in m['items'])
        best = max(cnt, key=lambda t: (round(quality(t), 2), cnt[t], max(cf for _, tt, cf in m['items'] if tt == t)))
        if j == 0 and quality(c['text']) > quality(best): best = c['text']
        nc = dict(c) if j == 0 else dict(c, t0=round(min(fi for fi, _, _ in m['items'])/fps, 3))
        nc.update(text=best, conf=round(max(cf for _, tt, cf in m['items'] if tt == best), 1) if best != c['text'] else c['conf'],
                  vote_share=round(cnt.get(best, 0)/len(m['items']), 2), n_reads=len(m['items']), quality=round(quality(best), 2))
        if len(m['items']) >= 4:   # token-level vote: drop tokens seen in < 40% of this caption's reads
            sets = [set(norm(w) for w in t.split()) for _, t, _ in m['items']]
            kept = [w for w in best.split() if not norm(w) or sum(norm(w) in st for st in sets) / len(sets) >= 0.4]
            if kept and len(kept) < len(best.split()): best = ' '.join(kept); nc['text'] = best; nc['token_vote_trimmed'] = True
        nc['words'] = len(best.split()); nc['chars'] = len(best)
        out.append(nc)
    # fix t1 of split captions
for a, b in zip(out, out[1:]):
    if b['t0'] < a['t1']: a['t1'] = b['t0']; a['dur'] = round(a['t1'] - a['t0'], 3)
# ---- junk filter (all rules recorded) ----
WF = SP.word_frequency
def strict_ok(w): return w[0].isdigit() or WF[w.lower()] >= 100
dropped = []
def drop(c, why): dropped.append(dict(t0=c['t0'], t1=c['t1'], text=c['text'], conf=c.get('conf'), rule=why))
o2 = []
for c in out:
    tk = toks(c['text'])
    bad1 = [w for w in tk if len(w) == 1 and w not in ('a', 'A', 'I') and not w.isdigit()]
    if not tk: drop(c, 'no tokens'); continue
    if bad1 and len(bad1) / len(tk) >= 0.3: drop(c, 'single-letter tokens >=30%'); continue
    if bad1:   # a lone letter other than a/I is never an English word: strip it, keep the rest
        c = dict(c, text=' '.join(w for w in c['text'].split() if not (len(norm(w)) == 1 and norm(w) not in 'ai0123456789' and w.strip('.,!?"\'') in bad1)), stripped_letters=bad1)
        tk = toks(c['text'])
    if c.get('conf', 0) < 60 and not all(strict_ok(w) or (w[0].isupper() and c.get('n_reads', 0) >= 4 and c.get('vote_share', 0) >= 0.5) for w in tk):
        drop(c, 'conf<60 and a token not a common word'); continue
    o2.append(c)
o3 = []
for k, c in enumerate(o2):
    nb = [x for x in (o2[k-1] if k else None, o2[k+1] if k+1 < len(o2) else None) if x]
    if c['t1'] - c['t0'] <= 0.15 and any(norm(c['text']) in norm(x['text']) and abs(x['t0'] - c['t0']) < 0.6 for x in nb):
        drop(c, '<=0.15 s fragment of neighbour'); continue
    o3.append(c)
o4 = []   # merge consecutive re-reads of the same caption
for c in o3:
    if o4:
        a = o4[-1]; na, nb_ = norm(a['text']), norm(c['text'])
        if c['t0'] - a['t1'] <= 0.2 and sim(a['text'], c['text']) >= 0.8:
            keep_c = (round(quality(c['text']), 2), c.get('n_reads', 0)) > (round(quality(a['text']), 2), a.get('n_reads', 0))
            m_ = dict(c if keep_c else a); m_['t0'] = a['t0']; m_['t1'] = c['t1']; m_['dur'] = round(m_['t1'] - m_['t0'], 3)
            m_['n_reads'] = a.get('n_reads', 0) + c.get('n_reads', 0); m_['merged_rereads'] = True
            drop(c if keep_c else a, 'merged into neighbour (same caption re-read)'); o4[-1] = m_; continue
    o4.append(c)
for c in o4: c['dur'] = round(c['t1'] - c['t0'], 3); c['words'] = len(c['text'].split()); c['chars'] = len(c['text'])
out = o4; d['dropped_junk'] = dropped
d['captions'] = out
d['script'] = ' '.join(c['text'] for c in out)
d['unknown_words'] = sorted({w for c in out for w in toks(c['text']) if not w[0].isdigit() and not SP.known([w.lower()]) and not (w[0].isupper() and len(w) > 2)})
json.dump(d, open(sj, 'w'), indent=1)
print('captions', len(out), 'unknown', d['unknown_words'])
