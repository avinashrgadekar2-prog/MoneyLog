# Cross-video aggregate: pooled every-frame / every-shot / every-caption numbers for all 17 videos.
import json, csv, re, sys, collections, numpy as np, cv2
S = '/tmp/claude-0/s/928145969146/scratchpad'; OUT = sys.argv[1]
TITLES = json.load(open(f'{S}/titles.json'))
VIDS = [f'{i:02d}' for i in range(1, 18)]
def stats(a):
    a = np.asarray([x for x in a if x is not None and not (isinstance(x, float) and np.isnan(x))], float)
    if not len(a): return dict(n=0)
    return dict(n=int(len(a)), mean=round(float(a.mean()), 3), sd=round(float(a.std()), 3), min=round(float(a.min()), 3), p10=round(float(np.percentile(a, 10)), 3),
                median=round(float(np.median(a)), 3), p90=round(float(np.percentile(a, 90)), 3), max=round(float(a.max()), 3))
def rcsv(p):
    with open(p) as fh: return list(csv.DictReader(fh))
A = dict(videos={}, pooled={})
M, SH, VER, CON, SCR, FR, LK, AUD = {}, {}, {}, {}, {}, {}, {}, {}
for v in VIDS:
    d = json.load(open(f'{S}/v{v}/metrics.json')); M[v] = d['metrics']; SH[v] = d['shots']
    VER[v] = json.load(open(f'{S}/v{v}/verified.json')); CON[v] = json.load(open(f'{S}/content/v{v}.json'))
    SCR[v] = json.load(open(f'{S}/v{v}/script2.json')); FR[v] = rcsv(f'{S}/v{v}/frames.csv'); LK[v] = rcsv(f'{S}/v{v}/look.csv')
    AUD[v] = json.load(open(f'{S}/v{v}/audio.json'))
P = A['pooled']
# ---------------- corpus ----------------
P['corpus'] = dict(videos=len(VIDS), frames=sum(M[v]['technical']['frames'] for v in VIDS), duration_s=round(sum(M[v]['technical']['duration_s'] for v in VIDS), 2),
    duration_per_video=stats([M[v]['technical']['duration_s'] for v in VIDS]),
    resolutions=dict(collections.Counter(f"{M[v]['technical']['width']}x{M[v]['technical']['height']}" for v in VIDS)),
    fps=dict(collections.Counter(str(M[v]['technical']['fps']) for v in VIDS)), shots=sum(len(SH[v]) for v in VIDS),
    transitions=sum(len(VER[v]['transitions']) for v in VIDS), captions=sum(len(SCR[v]['captions']) for v in VIDS))
# ---------------- edit ----------------
allsh = [s for v in VIDS for s in SH[v]]
P['shot_len_s'] = stats([s['dur_s'] for s in allsh])
bins = [(0, 1, '<1 s'), (1, 2, '1-2 s'), (2, 3, '2-3 s'), (3, 5, '3-5 s'), (5, 99, '>=5 s')]
P['shot_len_bins_pct'] = {n: round(100*sum(a <= s['dur_s'] < b for s in allsh)/len(allsh), 1) for a, b, n in bins}
P['shots_per_min'] = stats([M[v]['edit']['shots_per_min'] for v in VIDS])
P['first_shot_len_s'] = stats([SH[v][0]['dur_s'] for v in VIDS]); P['last_shot_len_s'] = stats([SH[v][-1]['dur_s'] for v in VIDS])
tr = [t for v in VIDS for t in VER[v]['transitions']]
tc = collections.Counter(t['label'] for t in tr)
P['transition_types'] = {k: dict(count=c, pct=round(100*c/len(tr), 1)) for k, c in tc.most_common()}
P['transition_type_pct_per_video'] = {k: stats([100*sum(t['label'] == k for t in VER[v]['transitions'])/max(len(VER[v]['transitions']), 1) for v in VIDS]) for k in tc}
P['videos_using_type'] = {k: sum(any(t['label'] == k for t in VER[v]['transitions']) for v in VIDS) for k in tc}
P['transition_len_frames_by_type'] = {k: stats([t['frames'] for t in tr if t['label'] == k]) for k in tc}
P['whip_streak_camera_direction'] = dict(collections.Counter(t.get('direction') for t in tr if t['label'] in ('WHIP', 'STREAK') and t.get('direction')).most_common())
P['in_shot_motion_events_per_min'] = stats([M[v]['edit']['in_shot_motion_events']/M[v]['technical']['duration_s']*60 if isinstance(M[v]['edit']['in_shot_motion_events'], (int, float)) else len(M[v]['edit']['in_shot_motion_events'])/M[v]['technical']['duration_s']*60 for v in VIDS])
P['flashes_total'] = sum((M[v]['edit']['flashes'] if isinstance(M[v]['edit']['flashes'], (int, float)) else len(M[v]['edit']['flashes'])) for v in VIDS)
# transitions by position in the video (thirds)
pos = collections.defaultdict(collections.Counter)
for v in VIDS:
    D = M[v]['technical']['duration_s']
    for t in VER[v]['transitions']: pos[['first third', 'middle third', 'last third'][min(int(3*t['t']/D), 2)]][t['label']] += 1
P['transition_types_by_third'] = {k: dict(c.most_common()) for k, c in pos.items()}
# ---------------- camera ----------------
cm = collections.Counter(s['camera_move'] for s in allsh)
P['camera_move_per_shot'] = {k: dict(count=c, pct=round(100*c/len(allsh), 1)) for k, c in cm.most_common()}
P['scale_total_per_shot'] = stats([s['scale_total'] for s in allsh])
P['zoom_pct_per_s_per_shot'] = stats([abs(s['zoom_pct_per_s']) for s in allsh])
P['crash_zooms_per_min'] = stats([M[v]['camera_scale_per_shot']['crash_zooms_per_min'] for v in VIDS])
P['crash_zooms_total'] = dict(total=sum(M[v]['camera_scale_per_shot']['crash_zooms'] if isinstance(M[v]['camera_scale_per_shot']['crash_zooms'], int) else len(M[v]['camera_scale_per_shot']['crash_zooms']) for v in VIDS),
    zoom_in=sum(M[v]['camera_scale_per_shot']['crash_zooms_in'] for v in VIDS), zoom_out=sum(M[v]['camera_scale_per_shot']['crash_zooms_out'] for v in VIDS))
P['motion_frame_classes_pct'] = {k: stats([M[v]['motion'][k] for v in VIDS]) for k in ('static_frames_pct', 'slow_pct', 'medium_pct', 'fast_pct')}
P['mean_motion_per_shot'] = stats([s['mean_motion'] for s in allsh]); P['subject_motion_per_shot'] = stats([s['subject_motion'] for s in allsh])
# ---------------- content labels ----------------
cl = [c for v in VIDS for c in CON[v].values()]
P['shot_size'] = {k: dict(count=c, pct=round(100*c/len(cl), 1)) for k, c in collections.Counter(c['size'] for c in cl).most_common()}
P['camera_angle'] = {k: dict(count=c, pct=round(100*c/len(cl), 1)) for k, c in collections.Counter(c['angle'] for c in cl).most_common()}
P['first_shot_size'] = dict(collections.Counter(CON[v]['1']['size'] for v in VIDS).most_common())
P['last_shot_size'] = dict(collections.Counter(CON[v][str(len(CON[v]))]['size'] for v in VIDS).most_common())
sz_order = ['ECU', 'CU', 'MCU', 'MS', 'MWS', 'WS', 'EWS']
def szi(s):
    s = s.split('/')[0].strip().upper(); return sz_order.index(s) if s in sz_order else None
steps = []
for v in VIDS:
    seq = [szi(CON[v][str(i)]['size']) for i in range(1, len(CON[v]) + 1)]
    steps += [b - a for a, b in zip(seq, seq[1:]) if a is not None and b is not None]
P['shot_size_change_between_consecutive_shots'] = dict(same=sum(s == 0 for s in steps), one_step=sum(abs(s) == 1 for s in steps), two_plus_steps=sum(abs(s) >= 2 for s in steps), n=len(steps),
    pct_same=round(100*sum(s == 0 for s in steps)/len(steps), 1), pct_two_plus=round(100*sum(abs(s) >= 2 for s in steps)/len(steps), 1))
setkw = collections.Counter()
for c in cl:
    s = c['setting'].lower()
    for k in ('night', 'day', 'dusk', 'sunset', 'dawn', 'interior', 'exterior'):
        if k in s: setkw[k] += 1
P['setting_keywords_shots'] = dict(setkw.most_common())
# ---------------- light / colour / look (pooled over every frame) ----------------
fcols = ['luma', 'contrast', 'p1', 'p5', 'p50', 'p95', 'p99', 'shadow_pct', 'high_pct', 'crushed_pct', 'clipped_pct', 'sat', 'warmth', 'lab_a', 'lab_b', 'shadow_a', 'shadow_b', 'high_a', 'high_b', 'sharp']
P['frame_light_colour'] = {k: stats([float(r[k]) for v in VIDS for r in FR[v] if r[k] not in ('', 'nan')]) for k in fcols}
P['frame_dynamic_range'] = stats([float(r['p99']) - float(r['p1']) for v in VIDS for r in FR[v]])
lcols = ['vignette', 'grain', 'colorfulness', 'neutral_pct', 'weight_cx', 'weight_cy', 'symmetry', 'dof_ratio', 'bright_cx', 'bright_cy']
P['frame_look'] = {k: stats([float(r[k]) for v in VIDS for r in LK[v] if r[k] not in ('', 'nan')]) for k in lcols}
wc = [float(r['weight_cx']) for v in VIDS for r in LK[v] if r['weight_cx'] not in ('', 'nan')]
P['weight_in_centre_third_pct'] = round(100*np.mean([(1/3 <= x <= 2/3) for x in wc]), 1)
P['dark_frames_pct'] = round(100*np.mean([float(r['luma']) < 60 for v in VIDS for r in FR[v]]), 1)
P['bright_frames_pct'] = round(100*np.mean([float(r['luma']) > 160 for v in VIDS for r in FR[v]]), 1)
P['per_video_light'] = {k: stats([M[v]['light'][k]['mean'] for v in VIDS]) for k in ('luma_0_255', 'contrast_sd', 'shadow_pct_under50', 'highlight_pct_over200')}
# hue distribution weighted by frame count
hue = collections.defaultdict(float); tot = 0
for v in VIDS:
    n = M[v]['technical']['frames']; tot += n
    for k, x in M[v]['colour']['hue_distribution_pct'].items(): hue[k] += x*n
P['hue_distribution_pct'] = {k: round(x/tot, 2) for k, x in hue.items()}
# pooled palette: weighted k-means over every video's 10 Lab clusters
pts, wts = [], []
for v in VIDS:
    for c in M[v]['colour']['palette']: pts.append([c['L'], c['a'], c['b']]); wts.append(c['share_pct']*M[v]['technical']['frames'])
pts = np.array(pts, np.float32); wts = np.array(wts)
rep = np.repeat(pts, np.maximum(1, (wts/wts.sum()*20000).astype(int)), axis=0)
_, lab, cen = cv2.kmeans(rep, 12, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.1), 8, cv2.KMEANS_PP_CENTERS)
cnt = np.bincount(lab.ravel(), minlength=12)/len(lab)
def lab2hex(L, a, b):
    px = np.array([[[L*255/100, a + 128, b + 128]]], np.uint8); r = cv2.cvtColor(px, cv2.COLOR_Lab2RGB)[0, 0]
    return '#%02X%02X%02X' % tuple(int(x) for x in r)
P['pooled_palette'] = sorted([dict(hex=lab2hex(*c), share_pct=round(100*w, 1), L=round(float(c[0]), 1), a=round(float(c[1]), 1), b=round(float(c[2]), 1)) for c, w in zip(cen, cnt)], key=lambda x: -x['share_pct'])
for k in ('saturation_0_255', 'colourfulness', 'neutral_pixels_pct', 'warmth_R_minus_B'):
    P.setdefault('per_video_colour', {})[k] = stats([M[v]['colour'][k]['mean'] if isinstance(M[v]['colour'][k], dict) else M[v]['colour'][k] for v in VIDS])
# ---------------- composition ----------------
P['per_video_weight_in_centre_third_pct'] = stats([M[v]['composition']['weight_in_centre_third_pct'] for v in VIDS])
# ---------------- audio ----------------
au = {k: stats([M[v]['audio']['loudness'][k] for v in VIDS]) for k in ('integrated_LUFS', 'loudness_range_LU', 'true_peak_dBFS')}
for k in ('rms_dbfs_mean', 'silence_total_s', 'onsets_per_s', 'strong_onsets_per_s', 'tempo_bpm', 'spectral_centroid_hz_mean',
          'verified_transitions_near_onset_pct', 'chance_near_onset_pct', 'verified_transitions_near_strong_onset_pct', 'chance_near_strong_onset_pct'):
    au[k] = stats([M[v]['audio'][k] for v in VIDS])
au['band_energy_pct'] = {k: stats([M[v]['audio']['band_energy_pct'][k] for v in VIDS]) for k in M['01']['audio']['band_energy_pct']}
P['audio'] = au
# ---------------- pacing curve ----------------
P['pacing_curve_mean'] = [dict(slice=k + 1, **{f: round(float(np.mean([M[v]['pacing_curve'][k][f] for v in VIDS])), 2) for f in ('new_shots', 'words_per_min', 'motion', 'luma', 'saturation', 'rms_dbfs')}) for k in range(10)]
P['hook_first_3s'] = dict(shots=stats([M[v]['hook_first_3s']['shots'] for v in VIDS]), words=stats([M[v]['hook_first_3s']['words'] for v in VIDS]),
    mean_motion=stats([M[v]['hook_first_3s']['mean_motion'] for v in VIDS]), time_to_first_full_stop_s=stats([M[v]['hook_first_3s']['time_to_first_full_stop_s'] for v in VIDS]),
    motion_whole_video=stats([M[v]['motion']['motion_mag']['mean'] for v in VIDS]))
# ---------------- script ----------------
sk = ['captions', 'words', 'words_per_min', 'words_per_caption_mean', 'caption_dur_mean_s', 'caption_dur_median_s', 'gap_median_s', 'caption_coverage_pct', 'first_caption_t',
      'sentences', 'words_per_sentence_mean', 'questions', 'exclamations', 'numbers', 'mean_ocr_conf', 'entrance_frames_to_full_median', 'caption_box_h_px_median',
      'caption_center_y_pct_median', 'caption_center_x_pct_median']
P['script_per_video'] = {k: stats([SCR[v]['stats'].get(k) for v in VIDS]) for k in sk}
P['script_tail_s'] = stats([SCR[v]['stats']['video_end_t'] - SCR[v]['stats']['last_caption_end_t'] for v in VIDS])
allcap = [c for v in VIDS for c in SCR[v]['captions']]
P['words_per_caption_dist_pct'] = {str(k): round(100*sum(c['words'] == k for c in allcap)/len(allcap), 1) for k in range(1, 7)}
P['caption_dur_s'] = stats([c['dur'] for c in allcap])
allsent = [(v, i, s) for v in VIDS for i, s in enumerate(SCR[v]['sentences'])]
sl = [len(s.split()) for _, _, s in allsent]
P['sentence_len_words'] = stats(sl)
P['sentence_len_bins_pct'] = {n: round(100*sum(a <= x <= b for x in sl)/len(sl), 1) for a, b, n in [(1, 3, '1-3'), (4, 6, '4-6'), (7, 10, '7-10'), (11, 15, '11-15'), (16, 99, '16+')]}
fw = collections.Counter((re.sub(r'[^A-Za-z0-9\']', '', s.split()[0]).capitalize() or '(quote mark)') for _, _, s in allsent if s.split())
P['sentence_first_word_top'] = {k: dict(count=c, pct=round(100*c/len(allsent), 1)) for k, c in fw.most_common(20)}
words = [w.lower() for v in VIDS for w in re.findall(r"[A-Za-z']+", SCR[v]['script'])]
P['total_words'] = len(words)
STOP = set('the a an and of to in his her he she it is was for on at that with as by but so they them their this be or from him who had has have are were then not you your i'.split())
P['top_content_words'] = dict(collections.Counter(w for w in words if w not in STOP and len(w) > 2).most_common(40))
P['connective_counts'] = {w: sum(1 for x in words if x == w) for w in ('but', 'so', 'then', 'now', 'until', 'because', 'and', 'when', 'while', 'after', 'just', 'only', 'even', 'still')}
P['connectives_per_100_words'] = {w: round(100*c/len(words), 2) for w, c in P['connective_counts'].items()}
P['pronoun_share_pct'] = {w: round(100*sum(x == w for x in words)/len(words), 2) for w in ('he', 'his', 'him', 'she', 'her', 'they', 'you', 'i', 'we')}
P['quotes_direct_speech'] = dict(videos_with_quotes=sum('"' in SCR[v]['script'] or re.search(r'\byou\b', SCR[v]['script'], re.I) is not None for v in VIDS))
# tense: count past-tense -ed vs present 3rd person -s verbs after he/she/they
pres = sum(len(re.findall(r"\b(?:he|she|it|they)\s+(?:\w+ly\s+)?(\w+s)\b", SCR[v]['script'], re.I)) for v in VIDS)
past = sum(len(re.findall(r"\b(?:he|she|it|they)\s+(?:\w+ly\s+)?(\w+ed|was|were|had|went|got|made|took|came|saw|said|told|gave|knew|found|ran|left|became|began)\b", SCR[v]['script'], re.I)) for v in VIDS)
P['tense_after_subject_pronoun'] = dict(present_s_form=pres, past_form=past, present_pct=round(100*pres/max(pres + past, 1), 1))
# turn markers: where the first "But" sentence and the last sentence sit
def first_pos(v, pat):
    for c in SCR[v]['captions']:
        if re.search(pat, c['text']): return round(100*c['t0']/SCR[v]['stats']['video_end_t'], 1)
    return None
P['first_but_at_pct_runtime'] = stats([first_pos(v, r'\bBut\b') for v in VIDS]); P['videos_with_But'] = sum(first_pos(v, r'\bBut\b') is not None for v in VIDS)
P['first_number_at_pct_runtime'] = stats([first_pos(v, r'\d') for v in VIDS]); P['videos_with_number'] = sum(first_pos(v, r'\d') is not None for v in VIDS)
P['first_question_at_pct_runtime'] = stats([first_pos(v, r'\?') for v in VIDS]); P['videos_with_question'] = sum(first_pos(v, r'\?') is not None for v in VIDS)
P['first_sentence_first_word'] = dict(collections.Counter(SCR[v]['sentences'][0].split()[0] for v in VIDS).most_common())
P['first_sentence_present_tense'] = sum(bool(re.match(r"^(He|She|They|It)('s)?\s+(\w+ly\s+)?\w+s\b", SCR[v]['sentences'][0])) or bool(re.match(r"^(He|She|They)'s\s", SCR[v]['sentences'][0])) for v in VIDS)
P['first_sentence_words'] = stats([len(SCR[v]['sentences'][0].split()) for v in VIDS]); P['last_sentence_words'] = stats([len(SCR[v]['sentences'][-1].split()) for v in VIDS])
tw = [len(TITLES[v].split()) if isinstance(TITLES, dict) else len(TITLES[int(v) - 1].split()) for v in VIDS]
P['title_words'] = stats(tw)
tt = [TITLES[v] if isinstance(TITLES, dict) else TITLES[int(v) - 1] for v in VIDS]
P['title_first_word'] = dict(collections.Counter(t.split()[0].replace("'s", '') for t in tt).most_common())
P['title_has_number'] = sum(bool(re.search(r'\d', t)) for t in tt)
P['title_superlative'] = sum(bool(re.search(r'\b(Most|Youngest|Smartest|Dumbest|First|Impossible|Whole|Millions)\b', t)) for t in tt)
# ---------------- per-video table ----------------
for v in VIDS:
    m = M[v]; s = SCR[v]['stats']; tt_ = collections.Counter(t['label'] for t in VER[v]['transitions']); nt = max(len(VER[v]['transitions']), 1)
    A['videos'][v] = dict(title=tt[int(v) - 1], dur_s=m['technical']['duration_s'], res=f"{m['technical']['width']}x{m['technical']['height']}", shots=m['edit']['shots'],
        shots_per_min=m['edit']['shots_per_min'], median_shot_s=m['edit']['shot_dur_s']['median'], cut_pct=round(100*tt_['CUT']/nt, 1), whip_pct=round(100*(tt_['WHIP'] + tt_['STREAK'])/nt, 1),
        other_tr_pct=round(100*(nt - tt_['CUT'] - tt_['WHIP'] - tt_['STREAK'])/nt, 1), push_pull_shot_pct=round(100*sum(x['camera_move'] in ('push-in', 'pull-out') for x in SH[v])/len(SH[v]), 1),
        crash_zooms_per_min=m['camera_scale_per_shot']['crash_zooms_per_min'], luma=m['light']['luma_0_255']['mean'], contrast=m['light']['contrast_sd']['mean'],
        sat=m['colour']['saturation_0_255']['mean'] if isinstance(m['colour']['saturation_0_255'], dict) else m['colour']['saturation_0_255'],
        lufs=m['audio']['loudness']['integrated_LUFS'], words=s['words'], wpm=s['words_per_min'], caption_cov_pct=s['caption_coverage_pct'], sentences=s['sentences'],
        first_sentence=SCR[v]['sentences'][0], last_sentence=SCR[v]['sentences'][-1])
json.dump(A, open(f'{OUT}/aggregate.json', 'w'), indent=1)
with open(f'{OUT}/per_video_summary.csv', 'w', newline='') as fh:
    w = csv.writer(fh); keys = [k for k in A['videos']['01'] if k not in ('first_sentence', 'last_sentence')]
    w.writerow(['video'] + keys)
    for v in VIDS: w.writerow([v] + [A['videos'][v][k] for k in keys])
print('aggregate ok')
