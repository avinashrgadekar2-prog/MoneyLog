# script completeness checks per video: gaps between captions where the sentence is still open, words not in dictionary
import json, re, sys
from spellchecker import SpellChecker
SP = SpellChecker(); WF = SP.word_frequency
rows = []
for i in range(1, 18):
    v = f'{i:02d}'; d = json.load(open(f'/tmp/claude-0/s/928145969146/scratchpad/v{v}/script2.json')); c = d['captions']
    open_gaps = [(round(a['t1'], 2), round(b['t0'] - a['t1'], 2)) for a, b in zip(c, c[1:]) if b['t0'] - a['t1'] >= 0.3 and not a['text'].rstrip('"').endswith(('.', '!', '?', ','))]
    toks = re.findall(r"[A-Za-z']+", d['script'])
    rare = sorted({w for w in toks if WF[w.lower().strip("'")] < 100 and not (w[0].isupper() and len(w) > 2) and not w.lower().endswith(("'s", "n't", "'re", "'ll", "'ve", "'d", "'m"))})
    rows.append(dict(video=v, captions=len(c), words=len(toks), open_gaps_ge_0_3s=len(open_gaps), open_gaps=open_gaps, rare_or_unknown_words=rare, low_conf=sum(x.get('conf', 0) < 75 for x in c), junk_removed=len(d.get('dropped_junk', []))))
json.dump(rows, open(sys.argv[1], 'w'), indent=1)
for r in rows: print(r['video'], r['captions'], r['words'], 'open_gaps', r['open_gaps_ge_0_3s'], 'lowconf', r['low_conf'], 'rare', r['rare_or_unknown_words'][:12])
