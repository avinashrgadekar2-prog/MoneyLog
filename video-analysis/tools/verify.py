# merge human-verified event labels into shots: produces verified.json, lists unlabeled events
import sys, json, numpy as np
sj, lj, out = sys.argv[1:4]
d = json.load(open(sj)); lab = json.load(open(lj)) if lj != '-' else {}
fps = d['fps']; N = d['n_frames']
ev = [e for e in d['events'] if e['type'] != 'flash']
unl = []
def label_for(e):
    for k in (e['start'], e['start']-1, e['start']+1, e['start']-2, e['start']+2):
        if str(k) in lab: return lab[str(k)]
    return None
for e in ev:
    e['label'] = label_for(e)
    if e['label'] is None: unl.append(e['start'])
chg = [e for e in ev if e['label'] and e['label'] not in ('SAME', 'FX')]
starts = [0] + [e['end']+1 for e in chg]; stops = [e['start']-1 for e in chg] + [N-1]
shots = []
for k, (s, t) in enumerate(zip(starts, stops)):
    if t < s: continue
    shots.append(dict(shot=len(shots)+1, start=s, end=t, t0=round(s/fps,3), t1=round((t+1)/fps,3), frames=t-s+1, dur_s=round((t-s+1)/fps,3),
        in_transition=chg[k-1]['label'] if k > 0 else 'START', out_transition=chg[k]['label'] if k < len(chg) else 'END'))
trans = [dict(t=e['t'], start=e['start'], end=e['end'], frames=e['frames'], label=e['label'], direction=e.get('direction'), min_sharp_ratio=e.get('min_sharp_ratio')) for e in chg]
fx = [dict(t=e['t'], start=e['start'], label=e['label']) for e in ev if e['label'] in ('SAME','FX')]
flashes = [e for e in d['events'] if e['type'] == 'flash']
json.dump(dict(fps=fps, n_frames=N, shots=shots, transitions=trans, in_shot_events=fx, flashes=flashes, unlabeled=unl), open(out, 'w'), indent=1)
print(f"shots {len(shots)} transitions {len(trans)} unlabeled {unl}")
