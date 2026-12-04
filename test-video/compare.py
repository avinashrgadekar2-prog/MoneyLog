import csv, json, re, subprocess, numpy as np
P = json.load(open('/home/user/MoneyLog/video-analysis/aggregate.json'))['pooled']
F = list(csv.DictReader(open('frames.csv'))); L = list(csv.DictReader(open('look.csv'))); C = list(csv.DictReader(open('camera.csv')))
col = lambda R, k: np.array([float(r[k]) for r in R if r[k] not in ('', 'nan')])
eb = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', 'test10.mp4', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', eb)[-1]); LRA = float(re.findall(r'LRA:\s+([\d.]+) LU', eb)[-1])
rows = []
def add(name, mine, tgt, lo=None, hi=None):
    ok = '' if lo is None else ('in range' if lo <= mine <= hi else 'OUT')
    rows.append((name, round(float(mine), 2), tgt, f'{lo}–{hi}' if lo is not None else '', ok))
fl = P['frame_light_colour']; fk = P['frame_look']
for k, n in [('luma', 'Mean luma'), ('contrast', 'Contrast (luma SD)'), ('p1', 'Black point p1'), ('p99', 'White point p99'), ('shadow_pct', '% shadow <50'), ('high_pct', '% highlight >200'), ('sat', 'Saturation'),
             ('lab_a', 'Lab a*'), ('lab_b', 'Lab b*'), ('shadow_b', 'Shadow tint b*'), ('high_b', 'Highlight tint b*'), ('high_a', 'Highlight tint a*')]:
    add(n, np.median(col(F, k)), fl[k]['median'], fl[k]['p10'], fl[k]['p90'])
for k, n in [('vignette', 'Vignette'), ('grain', 'Grain'), ('colorfulness', 'Colourfulness'), ('weight_cx', 'Visual weight x')]:
    add(n, np.median(col(L, k)), fk[k]['median'], fk[k]['p10'], fk[k]['p90'])
wc = col(L, 'weight_cx'); add('% frames weight in centre third', 100*np.mean((wc >= 1/3) & (wc <= 2/3)), P['weight_in_centre_third_pct'])
mo = col(F, 'motion'); mc = P['motion_frame_classes_pct']
for (lo_, hi_), k in [((0, .3), 'static_frames_pct'), ((.3, 1.5), 'slow_pct'), ((1.5, 4), 'medium_pct'), ((4, 1e9), 'fast_pct')]:
    add(f'% frames {k.split("_")[0]}', 100*np.mean((mo >= lo_) & (mo < hi_)), mc[k]['median'], mc[k]['p10'], mc[k]['p90'])
sc = np.clip(col(C, 'scale'), 0.6, 1.6); run = 0; d = 0; cz = 0
for x in list(sc) + [1.0]:
    dd = 1 if x >= 1.04 else (-1 if x <= 1/1.04 else 0)
    if dd and dd == d: run += 1
    else:
        if run >= 3: cz += 1
        run = 1 if dd else 0; d = dd
add('Crash zooms per minute', cz/10*60, P['crash_zooms_per_min']['median'], P['crash_zooms_per_min']['p10'], P['crash_zooms_per_min']['p90'])
add('Shots per minute', 3/10*60, P['shots_per_min']['median'], P['shots_per_min']['p10'], P['shots_per_min']['p90'])
add('New shots in first ~9.4 s', 3, P['pacing_curve_mean'][0]['new_shots'])
caps = json.load(open('captions.json'))['captions']; dur = [c['t1']-c['t0'] for c in caps]; w = sum(len(c['text'].split()) for c in caps)
sp = P['script_per_video']
add('Words per minute', w/(caps[-1]['t1']-caps[0]['t0'])*60, sp['words_per_min']['median'], sp['words_per_min']['p10'], sp['words_per_min']['p90'])
add('Words per caption', w/len(caps), sp['words_per_caption_mean']['median'], sp['words_per_caption_mean']['p10'], sp['words_per_caption_mean']['p90'])
add('Caption on screen (s, median)', np.median(dur), P['caption_dur_s']['median'], P['caption_dur_s']['p10'], P['caption_dur_s']['p90'])
add('First caption (s)', caps[0]['t0'], sp['first_caption_t']['median'])
add('% runtime with caption', 100*sum(dur)/10, sp['caption_coverage_pct']['median'], sp['caption_coverage_pct']['p10'], sp['caption_coverage_pct']['p90'])
add('Integrated loudness (LUFS)', I, P['audio']['integrated_LUFS']['median'], P['audio']['integrated_LUFS']['p10'], P['audio']['integrated_LUFS']['p90'])
add('Loudness range (LU)', LRA, P['audio']['loudness_range_LU']['median'], P['audio']['loudness_range_LU']['p10'], P['audio']['loudness_range_LU']['p90'])
out = ['| metric | test video | target (median of 17) | target p10–p90 | check |', '|---|---|---|---|---|'] + [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in rows]
open('measured_vs_target.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(r for r in out if 'OUT' in r or 'metric' in r)); print(sum('in range' in r for r in out), 'in range,', sum('OUT' in r for r in out), 'out')
