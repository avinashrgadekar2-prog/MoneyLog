# Write STYLE_BIBLE.md, SCRIPT_FORMULA.md, RECREATION_CHECKLIST.md from aggregate.json
import json, sys
OUT = sys.argv[1]; A = json.load(open(f'{OUT}/aggregate.json')); P = A['pooled']; V = A['videos']
L = []
def W(*s): L.extend(s)
def tbl(rows, head):
    W('| ' + ' | '.join(head) + ' |', '|' + '---|'*len(head)); [W('| ' + ' | '.join(str(x) for x in r) + ' |') for r in rows]; W('')
def st(name, s, unit=''):
    return [name + (f' ({unit})' if unit else ''), s.get('n'), s.get('mean'), s.get('sd'), s.get('min'), s.get('p10'), s.get('median'), s.get('p90'), s.get('max')]
SH = ['metric', 'n', 'mean', 'sd', 'min', 'p10', 'median', 'p90', 'max']
def cnt(d): return [[k, x['count'], f"{x['pct']}%"] for k, x in d.items()]
c = P['corpus']
W('# Style bible: 17 videos, every frame measured', '',
  f"Corpus: **{c['videos']} videos, {c['frames']:,} frames, {c['duration_s']} s** ({c['duration_s']/60:.1f} min). {c['shots']} shots, {c['transitions']} transitions and {c['captions']} captions, every one checked. "
  f"Resolutions: {c['resolutions']}. Frame rates: {c['fps']}.", '',
  'How to read this: **pooled** rows treat every frame, shot or caption from all 17 videos as one population. **per-video** rows take one value per video (n = 17), which shows how consistent the channel is. '
  'Transition types and shot size/angle are labels I gave to every transition and shot by looking at the frames. They are not computed measurements. Everything else is computed.', '')
W('## 0. Per-video summary', '')
tbl([[v, x['title'], x['dur_s'], x['shots'], x['shots_per_min'], x['median_shot_s'], x['cut_pct'], x['whip_pct'], x['push_pull_shot_pct'], x['crash_zooms_per_min'], x['luma'], x['contrast'], x['sat'], x['lufs'], x['wpm'], x['caption_cov_pct']] for v, x in V.items()],
    ['#', 'title', 'sec', 'shots', 'shots/min', 'median shot s', 'CUT %', 'WHIP+STREAK %', 'push/pull shots %', 'crash zooms/min', 'luma', 'contrast', 'sat', 'LUFS', 'wpm', 'caption cover %'])
W('## 1. Edit', '')
tbl([st('Video length', c['duration_per_video'], 's'), st('Shot length, pooled', P['shot_len_s'], 's'), st('Shots per minute, per video', P['shots_per_min']),
     st('First shot length', P['first_shot_len_s'], 's'), st('Last shot length', P['last_shot_len_s'], 's'), st('In-shot fast moves per minute (not cuts)', P['in_shot_motion_events_per_min'])], SH)
tbl([[k, f'{x}%'] for k, x in P['shot_len_bins_pct'].items()], ['shot length', '% of all shots'])
W('### Transitions (all labelled)', '')
tbl([[k, x['count'], f"{x['pct']}%", P['videos_using_type'][k], P['transition_type_pct_per_video'][k]['median'], P['transition_type_pct_per_video'][k]['min'], P['transition_type_pct_per_video'][k]['max'], P['transition_len_frames_by_type'][k]['median']] for k, x in P['transition_types'].items()],
    ['type', 'count', '% pooled', 'videos using it (of 17)', 'per-video median %', 'per-video min %', 'per-video max %', 'median length (frames)'])
W('Key: CUT = hard cut, including punch-ins and jump cuts. WHIP = motion-blurred swish pan. STREAK = horizontal smear or glitch. ZOOM = zoom-through. WIPE = an object, cloth or smoke wipes the frame. FGWIPE = a foreground object passes the lens. MORPH = one image transforms into the next. MATCH = match cut. DISSOLVE / FADE = cross-dissolve / fade.', '')
tbl([[k, x] for k, x in P['whip_streak_camera_direction'].items()], ['whip/streak camera direction', 'count'])
tbl([[k] + [d.get(t, 0) for t in P['transition_types']] for k, d in sorted(P['transition_types_by_third'].items())], ['part of video'] + list(P['transition_types']))
W(f"Luma flashes, all videos: {P['flashes_total']}.", '')
W('## 2. Camera', '')
tbl(cnt(P['camera_move_per_shot']), ['dominant move per shot (from feature tracking)', 'shots', '%'])
tbl([st('Total scale change in a shot (x)', P['scale_total_per_shot']), st('Zoom speed per shot (|% per s|)', P['zoom_pct_per_s_per_shot']), st('Crash zooms per minute, per video', P['crash_zooms_per_min']),
     st('Mean image motion per shot (px/frame at 270x480)', P['mean_motion_per_shot']), st('Subject (local) motion per shot', P['subject_motion_per_shot'])] +
    [st(f'Frames that are {k.replace("_frames_pct", "").replace("_pct", "")} (%, per video)', s) for k, s in P['motion_frame_classes_pct'].items()], SH)
cz = P['crash_zooms_total']; W(f"Crash zooms (at least 3 consecutive frames each scaling 4% or more in one direction): **{cz['total']}** in all (**{cz['zoom_in']} in, {cz['zoom_out']} out**).", '',
  'Motion classes: static < 0.3, slow 0.3–1.5, medium 1.5–4, fast ≥ 4 px/frame at 270x480.', '')
W('## 3. Shot design (labels for all shots)', '')
tbl(cnt(P['shot_size']), ['shot size', 'shots', '%']); tbl(cnt(P['camera_angle']), ['camera angle', 'shots', '%'])
tbl([[k, x] for k, x in P['first_shot_size'].items()], ['opening shot size', 'videos']); tbl([[k, x] for k, x in P['last_shot_size'].items()], ['closing shot size', 'videos'])
s = P['shot_size_change_between_consecutive_shots']
W(f"Shot size between consecutive shots: same size {s['same']} ({s['pct_same']}%), one step apart {s['one_step']}, two or more steps apart {s['two_plus_steps']} ({s['pct_two_plus']}%), n = {s['n']}.", '')
tbl([[k, x] for k, x in P['setting_keywords_shots'].items()], ['setting keyword in label', 'shots'])
W('## 4. Light, contrast, shadow (pooled over every frame)', '')
names = dict(luma='Mean luma (0-255)', contrast='Contrast (luma SD)', p1='Black point p1', p5='p5', p50='Median luma p50', p95='p95', p99='White point p99', shadow_pct='% pixels < 50 (shadow)',
             high_pct='% pixels > 200 (highlight)', crushed_pct='% pixels < 8 (crushed)', clipped_pct='% pixels > 248 (clipped)', sharp='Sharpness (Laplacian var)')
tbl([st(n, P['frame_light_colour'][k]) for k, n in names.items()] + [st('Dynamic range p99-p1', P['frame_dynamic_range']), st('Vignette (corner/centre luma)', P['frame_look']['vignette']),
     st('Grain (high-pass SD)', P['frame_look']['grain']), st('Depth of field (centre/top sharpness)', P['frame_look']['dof_ratio'])], SH)
W(f"Dark frames (mean luma < 60): {P['dark_frames_pct']}%. Bright frames (mean luma > 160): {P['bright_frames_pct']}%.", '')
tbl([st('Per-video mean ' + k, x) for k, x in P['per_video_light'].items()], SH)
W('## 5. Colour and grade', '')
tbl([[x['hex'], f"{x['share_pct']}%", x['L'], x['a'], x['b']] for x in P['pooled_palette']], ['pooled palette (12 clusters, frame-weighted)', 'share', 'L*', 'a*', 'b*'])
tbl([[k, f'{x}%'] for k, x in P['hue_distribution_pct'].items()], ['hue (deg)', '% of pixels'])
cn = dict(sat='Saturation (0-255)', warmth='Warmth (R-B)', lab_a='Lab a* (green- / magenta+)', lab_b='Lab b* (blue- / yellow+)', shadow_a='Shadow tint a*', shadow_b='Shadow tint b*', high_a='Highlight tint a*', high_b='Highlight tint b*')
tbl([st(n, P['frame_light_colour'][k]) for k, n in cn.items()] + [st('Colourfulness (Hasler-Süsstrunk)', P['frame_look']['colorfulness']), st('% neutral pixels', P['frame_look']['neutral_pct'])], SH)
W('## 6. Composition (pooled over every frame; caption band excluded)', '')
tbl([st('Visual weight x (0 = left, 1 = right)', P['frame_look']['weight_cx']), st('Visual weight y (0 = top)', P['frame_look']['weight_cy']), st('Brightest region x', P['frame_look']['bright_cx']),
     st('Brightest region y', P['frame_look']['bright_cy']), st('Mirror symmetry (1 = perfect)', P['frame_look']['symmetry']), st('Per-video % frames weighted to the centre third', P['per_video_weight_in_centre_third_pct'])], SH)
W(f"Frames whose visual weight sits in the horizontal centre third: **{P['weight_in_centre_third_pct']}%**.", '')
W('## 7. Sound', '')
au = P['audio']
tbl([st(k, au[k]) for k in ('integrated_LUFS', 'loudness_range_LU', 'true_peak_dBFS', 'rms_dbfs_mean', 'silence_total_s', 'onsets_per_s', 'strong_onsets_per_s', 'tempo_bpm', 'spectral_centroid_hz_mean',
     'verified_transitions_near_onset_pct', 'chance_near_onset_pct', 'verified_transitions_near_strong_onset_pct', 'chance_near_strong_onset_pct')], SH)
tbl([st(k, x) for k, x in au['band_energy_pct'].items()], ['band energy % (per video)'] + SH[1:])
W('"near onset" means a transition starts within 2 frames of an audio onset. The chance rows give the same rate for random times, which is the baseline to compare against.', '')
W('## 8. Pacing across the runtime (mean of 17 videos; each video cut into 10 equal slices)', '')
tbl([[x['slice'], f"{(x['slice']-1)*10}-{x['slice']*10}%", x['new_shots'], x['words_per_min'], x['motion'], x['luma'], x['saturation'], x['rms_dbfs']] for x in P['pacing_curve_mean']],
    ['slice', 'runtime', 'new shots', 'words/min', 'motion', 'luma', 'saturation', 'RMS dBFS'])
h = P['hook_first_3s']
tbl([st('Shots in first 3 s', h['shots']), st('Words in first 3 s', h['words']), st('Motion in first 3 s', h['mean_motion']), st('Motion, whole video', h['motion_whole_video']), st('Time to first full stop', h['time_to_first_full_stop_s'], 's')], SH)
open(f'{OUT}/STYLE_BIBLE.md', 'w').write('\n'.join(L) + '\n')
# ======================= SCRIPT FORMULA =======================
L = []
sp = P['script_per_video']
W('# Script formula (measured from the on-screen captions of all 17 videos)', '',
  f"Source: {P['corpus']['captions']} burned-in captions read by OCR on every frame, then voted across frames and cleaned. Total words: {P['total_words']:,}. The audio was not transcribed (no speech model could be downloaded), so this is the on-screen caption text, which is how the narration is shown.", '')
W('## 1. Delivery numbers', '')
lab = dict(words='Words per video', words_per_min='Words per minute', captions='Captions per video', words_per_caption_mean='Words per caption', caption_dur_median_s='Caption on screen, median (s)',
           gap_median_s='Gap between captions, median (s)', caption_coverage_pct='% of runtime with a caption', first_caption_t='First caption appears (s)', sentences='Sentences per video',
           words_per_sentence_mean='Words per sentence, mean', questions='Questions per video', exclamations='Exclamations per video', numbers='Numerals per video', entrance_frames_to_full_median='Caption entrance, frames to full size',
           caption_box_h_px_median='Caption height (px)', caption_center_y_pct_median='Caption centre, % from top', caption_center_x_pct_median='Caption centre, % from left', mean_ocr_conf='Mean OCR confidence')
tbl([st(n, sp[k]) for k, n in lab.items()] + [st('Silence after last caption', P['script_tail_s'], 's'), st('Caption on screen, pooled', P['caption_dur_s'], 's')], SH)
tbl([[k, f'{x}%'] for k, x in P['words_per_caption_dist_pct'].items()], ['words on screen at once', '% of captions'])
W('## 2. Sentences', '')
tbl([st('Sentence length, pooled (words)', P['sentence_len_words']), st('First sentence (words)', P['first_sentence_words']), st('Last sentence (words)', P['last_sentence_words'])], SH)
tbl([[k, f'{x}%'] for k, x in P['sentence_len_bins_pct'].items()], ['sentence length (words)', '% of sentences'])
tbl([[k, x['count'], f"{x['pct']}%"] for k, x in P['sentence_first_word_top'].items()], ['sentence starts with', 'sentences', '%'])
W('## 3. Voice', '')
tbl([[k, x] for k, x in P['pronoun_share_pct'].items()], ['pronoun', '% of all words'])
t = P['tense_after_subject_pronoun']
W(f"Tense, from every verb right after he/she/it/they: **{t['present_s_form']} present** (\"he tells\") vs **{t['past_form']} past** (\"he told\"). That is **{t['present_pct']}% present tense**. The stories are told in the historical present.", '')
tbl([[k, P['connective_counts'][k], x] for k, x in P['connectives_per_100_words'].items()], ['connective', 'count', 'per 100 words'])
tbl([[k, x] for k, x in list(P['top_content_words'].items())[:30]], ['most frequent content word', 'count'])
W('## 4. Structure markers (position as % of runtime)', '')
tbl([st('First "But"', P['first_but_at_pct_runtime'], '% runtime'), st('First numeral', P['first_number_at_pct_runtime'], '% runtime'), st('First question', P['first_question_at_pct_runtime'], '% runtime')], SH)
W(f"First word of the first sentence: {P['first_sentence_first_word']}. First sentences that open on a pronoun plus a present-tense action (\"He jumps…\", \"He's standing…\"): {P['first_sentence_present_tense']}/17.", '')
W(f"Videos with a \"But\" turn: {P['videos_with_But']}/17. With a numeral: {P['videos_with_number']}/17. With a question: {P['videos_with_question']}/17.", '')
W('## 5. Titles', '')
tbl([st('Title length (words)', P['title_words'])], SH)
W(f"First word of title: {P['title_first_word']}. Titles with a numeral: {P['title_has_number']}/17. Titles with a superlative or absolute (Most, Youngest, Smartest, Dumbest, First, Impossible, Whole, Millions): {P['title_superlative']}/17.", '')
W('## 6. Opening and closing line of every video (verbatim OCR)', '')
tbl([[v, x['title'], x['first_sentence'], x['last_sentence']] for v, x in V.items()], ['#', 'title', 'first sentence', 'last sentence'])
open(f'{OUT}/SCRIPT_FORMULA.md', 'w').write('\n'.join(L) + '\n')
print('bible ok')
# ======================= RECREATION CHECKLIST =======================
L = []
q = lambda s, k='median': s.get(k)
tt = P['transition_types']; cm = P['camera_move_per_shot']; fl = P['frame_light_colour']; fk = P['frame_look']
W('# Recreation checklist (every target is a measured value from the 17 videos)', '',
  'Targets are medians, with p10–p90 as the allowed range, unless marked otherwise. Check off each item against your own edit by running the same measurements.', '')
W('## Format', '',
  f"- [ ] 9:16 vertical, {list(P['corpus']['resolutions'])[0]} (15 of 17 videos; 2 are 480p). Frame rate {P['corpus']['fps']}.",
  f"- [ ] Length {q(P['corpus']['duration_per_video'])} s (range {P['corpus']['duration_per_video']['min']}–{P['corpus']['duration_per_video']['max']} s).", '')
W('## Edit', '',
  f"- [ ] {q(P['shots_per_min'])} shots per minute (p10–p90 {P['shots_per_min']['p10']}–{P['shots_per_min']['p90']}).",
  f"- [ ] Median shot {q(P['shot_len_s'])} s, p10 {P['shot_len_s']['p10']} s, p90 {P['shot_len_s']['p90']} s. " + ', '.join(f'{k}: {x}%' for k, x in P['shot_len_bins_pct'].items()) + '.',
  f"- [ ] First shot {q(P['first_shot_len_s'])} s (median).",
  '- [ ] Transition mix (pooled): ' + ', '.join(f"{k} {x['pct']}%" for k, x in tt.items()) + '.',
  f"- [ ] Whip and streak transitions last {P['transition_len_frames_by_type'].get('WHIP', {}).get('median')} frames (median). Whip direction counts: {P['whip_streak_camera_direction']}.",
  f"- [ ] Do not cut on the beat. Transitions land within 2 frames of an audio onset {q(P['audio']['verified_transitions_near_onset_pct'])}% of the time, against {q(P['audio']['chance_near_onset_pct'])}% for random times.", '')
W('## Camera', '',
  '- [ ] Dominant move per shot: ' + ', '.join(f"{k} {x['pct']}%" for k, x in cm.items()) + '.',
  f"- [ ] Crash zooms (at least 3 frames each scaling 4% or more): {q(P['crash_zooms_per_min'])} per minute (p10–p90 {P['crash_zooms_per_min']['p10']}–{P['crash_zooms_per_min']['p90']}).",
  f"- [ ] Scale change within a shot: median {q(P['scale_total_per_shot'])}x. Zoom speed median {q(P['zoom_pct_per_s_per_shot'])}% per second.",
  '- [ ] Frame-speed mix (per-video medians): ' + ', '.join(f"{k.replace('_frames_pct','').replace('_pct','')} {s['median']}%" for k, s in P['motion_frame_classes_pct'].items()) + '.', '')
W('## Shot design', '',
  '- [ ] Shot sizes: ' + ', '.join(f"{k} {x['pct']}%" for k, x in list(P['shot_size'].items())[:7]) + '.',
  '- [ ] Angles: ' + ', '.join(f"{k} {x['pct']}%" for k, x in list(P['camera_angle'].items())[:6]) + '.',
  f"- [ ] Opening shot size: {P['first_shot_size']}.",
  f"- [ ] Keep the subject in the centre third: visual weight is there in {P['weight_in_centre_third_pct']}% of frames.", '')
W('## Light and contrast', '',
  f"- [ ] Mean luma {q(fl['luma'])} (p10–p90 {fl['luma']['p10']}–{fl['luma']['p90']}). Contrast (luma SD) {q(fl['contrast'])}.",
  f"- [ ] Black point p1 {q(fl['p1'])}, white point p99 {q(fl['p99'])}, dynamic range {q(P['frame_dynamic_range'])}.",
  f"- [ ] Shadow (< 50) {q(fl['shadow_pct'])}% of pixels. Highlight (> 200) {q(fl['high_pct'])}%. Clipped (> 248) {q(fl['clipped_pct'])}%: no blown whites.",
  f"- [ ] Dark frames {P['dark_frames_pct']}%, bright frames {P['bright_frames_pct']}%.", '')
W('## Colour', '',
  '- [ ] Pooled palette: ' + ', '.join(f"{x['hex']} {x['share_pct']}%" for x in P['pooled_palette']) + '.',
  f"- [ ] Saturation {q(fl['sat'])}/255. Colourfulness {q(fk['colorfulness'])}. Neutral pixels {q(fk['neutral_pct'])}%.",
  f"- [ ] Lab a* {q(fl['lab_a'])}, b* {q(fl['lab_b'])}. Shadow tint a*/b* {q(fl['shadow_a'])}/{q(fl['shadow_b'])}. Highlight tint a*/b* {q(fl['high_a'])}/{q(fl['high_b'])}.", '')
W('## Sound', '',
  f"- [ ] Integrated loudness {q(P['audio']['integrated_LUFS'])} LUFS, loudness range {q(P['audio']['loudness_range_LU'])} LU, true peak {q(P['audio']['true_peak_dBFS'])} dBFS.",
  '- [ ] Band energy (per-video medians): ' + ', '.join(f"{k} {s['median']}%" for k, s in P['audio']['band_energy_pct'].items()) + '.', '')
sp = P['script_per_video']
W('## Captions and script', '',
  f"- [ ] One caption at a time, {sp['words_per_caption_mean']['median']} words each on average. Distribution: " + ', '.join(f'{k} word(s) {x}%' for k, x in P['words_per_caption_dist_pct'].items()) + '.',
  f"- [ ] Each caption on screen for {q(P['caption_dur_s'])} s. Gap between captions {sp['gap_median_s']['median']} s. Captions cover {sp['caption_coverage_pct']['median']}% of the runtime.",
  f"- [ ] Caption centred at x {sp['caption_center_x_pct_median']['median']}% and y {sp['caption_center_y_pct_median']['median']}% from the top. Height {sp['caption_box_h_px_median']['median']} px at 1920. Yellow fill with a black outline. Reaches full size in {sp['entrance_frames_to_full_median']['median']} frames.",
  f"- [ ] First caption at {sp['first_caption_t']['median']} s. {sp['words_per_min']['median']} words per minute. {sp['words']['median']} words per video.",
  f"- [ ] Sentence length median {q(P['sentence_len_words'])} words. " + ', '.join(f'{k} words: {x}%' for k, x in P['sentence_len_bins_pct'].items()) + '.',
  f"- [ ] Historical present tense ({P['tense_after_subject_pronoun']['present_pct']}% of subject verbs).",
  f"- [ ] A \"But\" turn in {P['videos_with_But']}/17 videos, first one at {q(P['first_but_at_pct_runtime'])}% of the runtime (median).",
  f"- [ ] Numbers on screen: {sp['numbers']['median']} numerals per video; {P['videos_with_number']}/17 videos use one; the first comes at {q(P['first_number_at_pct_runtime'])}% of the runtime.",
  f"- [ ] Title of {q(P['title_words'])} words. Title first words: {P['title_first_word']}.", '')
open(f'{OUT}/RECREATION_CHECKLIST.md', 'w').write('\n'.join(L) + '\n')
print('checklist ok')
