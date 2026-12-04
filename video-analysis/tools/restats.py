# recompute script stats from the final (voted + junk-filtered) captions in script2.json
import sys, json, re, numpy as np, csv
V = sys.argv[1]; p = f'{V}/script2.json'; d = json.load(open(p))
caps = d['captions']
from spellchecker import SpellChecker
_WF = SpellChecker().word_frequency
def _fix(w):   # split OCR-joined words ("alittle" -> "a little"); fix l/I confusion; record every change
    core = re.sub(r"[^A-Za-z]", "", w)
    if core[:1] == 'l' and len(core) > 2 and _WF[core.lower()] == 0 and _WF[('i' + core[1:]).lower()] >= 100: return w.replace(core, 'I' + core[1:])
    if len(core) < 3 or _WF[core.lower()] > 0 or core[0].isupper(): return w   # only unknown, lower-case tokens
    best = None
    for k in range(1, len(core)):
        a, b = core[:k], core[k:]
        if (len(a) > 1 or a.lower() in ('a', 'i')) and (len(b) > 1 or b.lower() in ('a', 'i')):
            f = min(_WF[a.lower()], _WF[b.lower()]) * (1000 if a.lower() == 'a' else 1)   # article + noun first
            if f >= 1000 and (best is None or f > best[0]): best = (f, a, b)
    return w.replace(core, best[1] + ' ' + best[2]) if best else w
if 'ocr_raw_text' not in d: d['ocr_raw_text'] = [c['text'] for c in caps]
for c, raw in zip(caps, d['ocr_raw_text']): c['text'] = raw      # always start from the raw voted OCR text
fixes = []
for c in caps:
    nt = ' '.join('is' if w == 'ts' else _fix(w) for w in c['text'].split())
    if nt != c['text']: fixes.append(dict(t0=c['t0'], before=c['text'], after=nt)); c['text'] = nt
d['ocr_word_fixes'] = fixes
with open(f'{V}/frames.csv') as fh: rows = list(csv.DictReader(fh))
total = float(rows[-1]['t'])
for c in caps:
    c['dur'] = round(c['t1'] - c['t0'], 3); c['words'] = len(c['text'].split()); c['low_conf'] = bool(c.get('conf', 0) < 75)
script = ' '.join(c['text'] for c in caps); words = script.split()
sent = [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=["A-Z0-9])', script) if s.strip()]
span = caps[-1]['t1'] - caps[0]['t0'] if caps else 0
gaps = [round(b['t0'] - a['t1'], 3) for a, b in zip(caps, caps[1:])]
arr = lambda k: np.array([c[k] for c in caps if c.get(k) is not None], float)
ent = [c['entrance'] for c in caps if c.get('entrance')]
st = dict(captions=len(caps), words=len(words), words_per_min=round(len(words)/span*60, 1) if span else 0,
    words_per_caption_mean=round(float(arr('words').mean()), 2), words_per_caption_dist={str(k): int((arr('words') == k).sum()) for k in range(1, 7)},
    caption_dur_mean_s=round(float(arr('dur').mean()), 3), caption_dur_median_s=round(float(np.median(arr('dur'))), 3),
    gap_median_s=round(float(np.median(gaps)), 3) if gaps else None, caption_coverage_pct=round(float(arr('dur').sum()/total*100), 1),
    first_caption_t=caps[0]['t0'] if caps else None, last_caption_end_t=caps[-1]['t1'] if caps else None, video_end_t=round(total, 3),
    sentences=len(sent), words_per_sentence_mean=round(float(np.mean([len(s.split()) for s in sent])), 2) if sent else 0,
    words_per_sentence_median=float(np.median([len(s.split()) for s in sent])) if sent else 0,
    questions=sum(s.rstrip('"').endswith('?') for s in sent), exclamations=sum(s.rstrip('"').endswith('!') for s in sent),
    numbers=len(re.findall(r'\b\d[\d,.]*\b', script)), low_conf_captions=sum(c['low_conf'] for c in caps),
    mean_ocr_conf=round(float(arr('conf').mean()), 1), junk_reads_removed=len(d.get('dropped_junk', [])),
    entrance_frames_to_full_median=float(np.median([e['frames_to_full'] for e in ent])) if ent else None,
    entrance_frames_to_full_mean=round(float(np.mean([e['frames_to_full'] for e in ent])), 2) if ent else None,
    entrance_first_frame_height_ratio_median=float(np.median([e['first_frame_height_ratio'] for e in ent])) if ent else None,
    entrance_first_frame_px_ratio_median=float(np.median([e['first_frame_px_ratio'] for e in ent])) if ent else None,
    caption_box_h_px_median=float(np.median(arr('box_h_px'))) if len(arr('box_h_px')) else None,
    caption_center_y_pct_median=float(np.median(arr('center_y_pct'))) if len(arr('center_y_pct')) else None,
    caption_center_x_pct_median=float(np.median(arr('center_x_pct'))) if len(arr('center_x_pct')) else None)
d.update(stats=st, sentences=sent, script=script); json.dump(d, open(p, 'w'), indent=1)
print(V, st['captions'], st['words'], st['words_per_min'])
