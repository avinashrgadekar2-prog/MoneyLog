# write markdown report for one video from metrics.json, script.json, verified.json, content.json
import sys, json, os
n, outdir, title = sys.argv[1], sys.argv[2], sys.argv[3]
S = '/tmp/claude-0/s/928145969146/scratchpad'; V = f'{S}/v{n}'
J = json.load(open(f'{V}/metrics.json')); M = J['metrics']; SH = J['shots']
scr = json.load(open(f'{V}/script2.json')); ver = json.load(open(f'{V}/verified.json'))
content = json.load(open(f'{S}/content/v{n}.json')) if os.path.exists(f'{S}/content/v{n}.json') else {}
L = []; P = L.append
def tbl(rows, head):
    P('| ' + ' | '.join(head) + ' |'); P('|' + '---|'*len(head))
    for r in rows: P('| ' + ' | '.join(str(x) for x in r) + ' |')
    P('')
def stl(name, d, unit=''):
    return [name, d['mean'], d['sd'], d['min'], d['p10'], d['median'], d['p90'], d['max']]
SH_HEAD = ['metric','mean','sd','min','p10','median','p90','max']
t = M['technical']
P(f"# Video {int(n)}: {title}\n")
P(f"Measured over all **{t['frames']} frames** ({t['duration_s']} s at {t['fps']} fps, {t['width']}x{t['height']}, video {t['video_bitrate_kbps']} kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.\n")
P("## 1. Edit and pacing\n")
e = M['edit']
tbl([['Shots', e['shots']], ['Shots per minute', e['shots_per_min']], ['Transitions', e['transitions']],
     ['In-shot motion events (fast moves that are not cuts)', e['in_shot_motion_events']], ['Luma flashes', e['flashes']]], ['measure','value'])
tbl([stl('Shot length (s)', e['shot_dur_s']), stl('Transition length (frames)', e['transition_len_frames'])], SH_HEAD)
tbl([['<1 s', e['shots_under_1s']], ['1-2 s', e['shots_1_2s']], ['2-3 s', e['shots_2_3s']], ['3-5 s', e['shots_3_5s']], ['>=5 s', e['shots_over_5s']]], ['shot length','shots'])
tbl([[k, v, e['transition_types_pct'][k]] for k, v in sorted(e['transition_types'].items(), key=lambda x: -x[1])], ['transition type','count','%'])
if e['whip_camera_direction']: tbl([[k, v] for k, v in e['whip_camera_direction'].items()], ['whip/streak camera direction','count'])
P("Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.\n")
P("## 2. Camera movement\n")
m = M['motion']
P(f"Units: {m['units']}. Image-flow direction is opposite to camera direction; the table below already states camera direction.\n")
tbl([stl('Motion magnitude inside shots', m['motion_mag'])], SH_HEAD)
tbl([['Static (<0.3)', m['static_frames_pct']], ['Slow (0.3-1.5)', m['slow_pct']], ['Medium (1.5-4)', m['medium_pct']], ['Fast (>=4)', m['fast_pct']],
     ['Frames zooming in', m['zoom_in_frames_pct']], ['Frames zooming out', m['zoom_out_frames_pct']]], ['frames','%'])
tbl([[k, v, M['camera_moves_pct'][k]] for k, v in sorted(M['camera_moves_per_shot'].items(), key=lambda x: -x[1])], ['dominant camera move per shot (robust feature-tracking fit)','shots','%'])
cs = M['camera_scale_per_shot']
P(f"Shots with >=15% push-in: **{cs['push_in_shots']}**; with >=15% pull-out: **{cs['pull_out_shots']}**. Frames where the camera is scaling in: {cs['frames_scaling_up_pct']}%, scaling out: {cs['frames_scaling_down_pct']}%.\n")
P(f"**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **{cs['crash_zooms']}** ({cs['crash_zooms_in']} in, {cs['crash_zooms_out']} out) = {cs['crash_zooms_per_min']} per minute.\n")
if cs['crash_zooms']: tbl([stl('Crash zoom length (frames)', cs['crash_zoom_frames']), stl('Crash zoom total scale (x)', cs['crash_zoom_scale'])], SH_HEAD)
tbl([stl('Total scale change per shot (x)', cs['scale_total']), stl('Zoom speed per shot (|%/s|)', cs['abs_zoom_pct_per_s']), stl('Camera roll (|deg| per frame)', cs['rotation_deg_per_frame_abs']), stl('Tracking inlier fraction', cs['tracking_inlier_frac'])], SH_HEAD)
P("## 3. Light, contrast, shadow\n")
l = M['light']
tbl([stl('Mean luma (0-255)', l['luma_0_255']), stl('Contrast (luma SD)', l['contrast_sd']), stl('Black point p1', l['p1']), stl('p5', l['p5']), stl('Median p50', l['p50']),
     stl('p95', l['p95']), stl('White point p99', l['p99']), stl('Dynamic range p99-p1', l['dynamic_range_p99_minus_p1']), stl('% pixels in shadow (<50)', l['shadow_pct_under50']),
     stl('% pixels in highlight (>200)', l['highlight_pct_over200']), stl('% crushed (<8)', l['crushed_pct_under8']), stl('% clipped (>248)', l['clipped_pct_over248']),
     stl('Vignette (corner/centre luma)', l['vignette_corner_over_centre'])], SH_HEAD)
tbl([['Dark frames (mean luma <60)', l['dark_frames_pct_luma_under60']], ['Bright frames (mean luma >160)', l['bright_frames_pct_luma_over160']]], ['frames','%'])
tbl([[k, v] for k, v in sorted(l['brighter_side_direction_pct'].items(), key=lambda x: -x[1])], ['side of frame that is brighter (low-frequency shading, strongest 50% of frames)','% frames'])
P("## 4. Colour and grade\n")
c = M['colour']
tbl([[p['hex'], p['share_pct'], p['L'], p['a'], p['b']] for p in c['palette']], ['palette colour','% of pixels','L*','a*','b*'])
tbl([[k, v] for k, v in c['hue_distribution_pct'].items()], ['hue range (deg)','% of pixels'])
tbl([stl('Saturation (0-255)', c['saturation_0_255']), stl('Colourfulness (Hasler-Susstrunk)', c['colourfulness']), stl('Neutral pixels %', c['neutral_pixels_pct']),
     stl('Warmth R-B', c['warmth_R_minus_B']), stl('Lab a* (green- / magenta+)', c['lab_a_green_magenta']), stl('Lab b* (blue- / yellow+)', c['lab_b_blue_yellow']),
     stl('Shadow tint a*', c['shadow_tint_a']), stl('Shadow tint b*', c['shadow_tint_b']), stl('Highlight tint a*', c['highlight_tint_a']), stl('Highlight tint b*', c['highlight_tint_b'])], SH_HEAD)
P("## 5. Texture, focus, composition\n")
x = M['texture']; k = M['composition']
tbl([stl('Grain (high-pass SD in flat areas)', x['grain_highpass_sd']), stl('Sharpness (Laplacian var @270w)', x['sharpness_laplacian_var']), stl('Centre/background sharpness ratio', x['dof_centre_vs_top_sharpness']),
     stl('Visual weight x (0 left, 1 right)', k['visual_weight_x']), stl('Visual weight y (0 top, 1 bottom)', k['visual_weight_y']), stl('Mirror symmetry (-1..1)', k['mirror_symmetry'])], SH_HEAD)
P(f"Frames with visual weight in the centre third horizontally: **{k['weight_in_centre_third_pct']}%**\n")
P("## 6. Sound\n")
a = M['audio']
tbl([['Integrated loudness (LUFS)', a['loudness']['integrated_LUFS']], ['Loudness range (LU)', a['loudness']['loudness_range_LU']], ['True peak (dBFS)', a['loudness']['true_peak_dBFS']],
     ['RMS mean / p10 / p90 (dBFS)', f"{a['rms_dbfs_mean']} / {a['rms_dbfs_p10']} / {a['rms_dbfs_p90']}"], ['Silences >=150 ms below -40 dBFS', f"{len(a['silences'])} ({a['silence_total_s']} s)"],
     ['Sound onsets per second', a['onsets_per_s']], ['Strong onsets (top 5%) per second', a['strong_onsets_per_s']], ['Tempo estimate (BPM)', a['tempo_bpm']],
     ['Spectral centroid (Hz)', a['spectral_centroid_hz_mean']],
     ['Verified transitions within 2 frames of a sound onset', f"{a['verified_transitions_near_onset_pct']}% (chance {a['chance_near_onset_pct']}%)"],
     ['Verified transitions within 2 frames of a strong onset', f"{a['verified_transitions_near_strong_onset_pct']}% (chance {a['chance_near_strong_onset_pct']}%)"]], ['measure','value'])
tbl([[kk, v] for kk, v in a['band_energy_pct'].items()], ['frequency band','% of energy'])
P("## 7. Script (recovered from on-screen captions by OCR)\n")
s = M['script']
tbl([['Captions', s['captions']], ['Words', s['words']], ['Words per minute', s['words_per_min']], ['Words per caption (mean)', s['words_per_caption_mean']],
     ['Caption on-screen time mean / median (s)', f"{s['caption_dur_mean_s']} / {s['caption_dur_median_s']}"], ['Gap between captions (median s)', s['gap_median_s']],
     ['Runtime covered by captions', f"{s['caption_coverage_pct']}%"], ['First caption at (s)', s['first_caption_t']], ['Sentences', s['sentences']],
     ['Words per sentence (mean)', s['words_per_sentence_mean']], ['Questions / exclamations', f"{s['questions']} / {s['exclamations']}"], ['Numerals', s['numbers']],
     ['Caption height (px at 1080 wide, median)', s['caption_box_h_px_median']], ['Caption centre (x%, y% of frame)', f"{s['caption_center_x_pct_median']} / {s['caption_center_y_pct_median']}"],
     ['Mean OCR confidence', s['mean_ocr_conf']], ['Captions under 75% OCR confidence', s['low_conf_captions']]], ['measure','value'])
tbl([[kk, v] for kk, v in s['words_per_caption_dist'].items()], ['words on screen at once','captions'])
P("### Full script\n"); P('> ' + scr['script'] + '\n')
P("## 8. Pacing curve (runtime split into 10 equal slices)\n")
tbl([[p['slice'], f"{p['t0']}-{p['t1']}", p['new_shots'], p['words_per_min'], p['motion'], p['luma'], p['saturation'], p['rms_dbfs']] for p in M['pacing_curve']],
    ['slice','seconds','new shots','words/min','motion','luma','saturation','audio RMS dBFS'])
h = M['hook_first_3s']
P(f"**First 3 seconds:** {h['shots']} shot(s), {h['words']} words, mean motion {h['mean_motion']}. First sentence: \"{h['first_sentence']}\" (first full stop at {h['time_to_first_full_stop_s']} s).\n")
P("## 9. Shot list\n")
rows = []
for sh in SH:
    cn = content.get(str(sh['shot']), {})
    words = ' '.join(c['text'] for c in scr['captions'] if sh['t0'] - 0.05 <= c['t0'] < sh['t1'])
    rows.append([sh['shot'], f"{sh['t0']:.2f}-{sh['t1']:.2f}", sh['dur_s'], sh['in_transition'], sh['camera_move'], sh['scale_total'], f"{sh['pan_x_pct_frame']}/{sh['pan_y_pct_frame']}",
                 cn.get('size',''), cn.get('angle',''), cn.get('subject',''), cn.get('setting',''), words])
tbl(rows, ['#','time (s)','dur','in','camera move (measured)','scale x','image shift x/y %','shot size','angle','subject / props','setting / light','narration over shot'])
os.makedirs(outdir, exist_ok=True)
open(f'{outdir}/report.md','w').write('\n'.join(L))
# timed transcript
T = ['# Timed transcript (from on-screen captions)\n', '| start (s) | end (s) | caption | OCR conf |', '|---|---|---|---|']
for c in scr['captions']: T.append(f"| {c['t0']:.2f} | {c['t1']:.2f} | {c['text']} | {c['conf']}{' (low)' if c['low_conf'] else ''} |")
open(f'{outdir}/transcript.md','w').write('\n'.join(T))
print('report', n)
