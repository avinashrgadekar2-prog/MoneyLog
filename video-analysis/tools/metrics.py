# compute all numeric metrics for one video -> metrics.json
import sys, json, csv, subprocess, numpy as np
n = sys.argv[1]; S = '/tmp/claude-0/s/928145969146/scratchpad'; V = f'{S}/v{n}'
rd = lambda p: list(csv.DictReader(open(p)))
F = rd(f'{V}/frames.csv'); Lk = rd(f'{V}/look.csv')
col = lambda R, k: np.array([float(x[k]) for x in R])
ver = json.load(open(f'{V}/verified.json')); aud = json.load(open(f'{V}/audio.json')); pal = json.load(open(f'{V}/palette.json'))
scr = json.load(open(f'{V}/script2.json'))
fps = ver['fps']; N = ver['n_frames']; dur = N / fps
probe = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=bit_rate,size:stream=codec_name,width,height,avg_frame_rate,sample_rate,channels,bit_rate','-of','json',f'{V}/v{n}.mp4']))
st = lambda a: dict(mean=round(float(np.nanmean(a)),3), sd=round(float(np.nanstd(a)),3), min=round(float(np.nanmin(a)),3), p10=round(float(np.nanpercentile(a,10)),3), median=round(float(np.nanmedian(a)),3), p90=round(float(np.nanpercentile(a,90)),3), max=round(float(np.nanmax(a)),3))
M = dict(video=f'v{n}')
vs = [s for s in probe['streams'] if s['codec_name'] == 'h264'][0]
M['technical'] = dict(width=vs['width'], height=vs['height'], fps=round(fps,3), frames=N, duration_s=round(dur,3), video_bitrate_kbps=round(int(vs.get('bit_rate',0))/1000), total_bitrate_kbps=round(int(probe['format']['bit_rate'])/1000))
# ---------- edit ----------
sd = np.array([s['dur_s'] for s in ver['shots']])
labels = [t['label'] for t in ver['transitions']]
lab_counts = {k: labels.count(k) for k in sorted(set(labels))}
tf = np.array([t['frames'] for t in ver['transitions']]) if ver['transitions'] else np.array([0])
whip_dirs = {}
for t in ver['transitions']:
    if t['label'] in ('WHIP','STREAK'):
        # flow direction -> camera direction is opposite
        cam = {'left':'right','right':'left','up':'down','down':'up'}.get(t['direction'], t['direction'])
        whip_dirs[cam] = whip_dirs.get(cam, 0) + 1
M['edit'] = dict(shots=len(sd), shots_per_min=round(len(sd)/dur*60,2), shot_dur_s=st(sd), transitions=len(labels), transition_types=lab_counts,
    transition_types_pct={k: round(v/len(labels)*100,1) for k, v in lab_counts.items()} if labels else {},
    transition_len_frames=st(tf), whip_camera_direction=whip_dirs, in_shot_motion_events=len(ver['in_shot_events']), flashes=len(ver['flashes']),
    shots_under_1s=int((sd < 1).sum()), shots_1_2s=int(((sd>=1)&(sd<2)).sum()), shots_2_3s=int(((sd>=2)&(sd<3)).sum()), shots_3_5s=int(((sd>=3)&(sd<5)).sum()), shots_over_5s=int((sd>=5).sum()))
# ---------- camera / motion (px per frame at 270x480 analysis size; x4 for 1080p) ----------
mo, px, py, zm, rt, lm = [col(F,k) for k in ('motion','pan_x','pan_y','zoom','rot','local_motion')]
inshot = np.zeros(N, bool)
for s in ver['shots']: inshot[s['start']+1:s['end']+1] = True
m_in = mo[inshot]
M['motion'] = dict(units='pixels per frame measured at 270x480 (multiply by 4 for 1080x1920)', motion_mag=st(m_in),
    static_frames_pct=round(float((m_in < 0.3).mean()*100),1), slow_pct=round(float(((m_in>=0.3)&(m_in<1.5)).mean()*100),1),
    medium_pct=round(float(((m_in>=1.5)&(m_in<4)).mean()*100),1), fast_pct=round(float((m_in>=4).mean()*100),1),
    zoom_in_frames_pct=round(float((zm[inshot] > 0.05).mean()*100),1), zoom_out_frames_pct=round(float((zm[inshot] < -0.05).mean()*100),1),
    global_vs_local_ratio=round(float(np.mean(np.hypot(px[inshot],py[inshot])) / max(np.mean(lm[inshot]),1e-6)),3))
moves = {}; shot_rows = []
C = rd(f'{V}/camera.csv')
csc, ctx, cty, cinl = col(C,'scale'), col(C,'tx'), col(C,'ty'), col(C,'inlier_frac')
csc = np.clip(csc, 0.6, 1.6); crot = np.where(cinl >= 0.5, col(C,'rot_deg'), 0.0)
lzf = np.log(csc)
# crash zooms: runs of >=3 consecutive frames each changing scale by >=4% in the same direction, inside shots
crash = []; i = 1
while i < N:
    if abs(lzf[i]) >= np.log(1.04):
        sg = np.sign(lzf[i]); j = i
        while j + 1 < N and abs(lzf[j+1]) >= np.log(1.04) and np.sign(lzf[j+1]) == sg: j += 1
        if j - i + 1 >= 3 and inshot[i:j+1].mean() > 0.5:
            crash.append(dict(t=round(i/fps,3), frames=j-i+1, direction='in' if sg > 0 else 'out', total_scale=round(float(np.exp(lzf[i:j+1].sum())),3)))
        i = j + 1
    else: i += 1
CW, CH = 360.0, 640.0
for s in ver['shots']:
    a, b = s['start']+1, s['end']+1
    if b <= a: a, b = s['start'], s['end']+1
    seg = slice(a, b)
    S_ = float(np.prod(csc[seg])); X_ = float(ctx[seg].sum())/CW*100; Y_ = float(cty[seg].sum())/CH*100
    lz = float(np.log(S_)); dur_ = max(s['dur_s'], 1/fps)
    mmo, mlm = float(mo[seg].mean()), float(lm[seg].mean())
    # image translation +x means content moved right -> camera moved left
    if abs(lz) >= np.log(1.15): mv = 'push-in' if lz > 0 else 'pull-out'
    elif max(abs(X_), abs(Y_)) >= 15:
        mv = ('pan/truck camera-left' if X_ > 0 else 'pan/truck camera-right') if abs(X_) >= abs(Y_) else ('tilt/crane camera-up' if Y_ > 0 else 'tilt/crane camera-down')
    elif mlm >= 1.0: mv = 'static camera, subject motion'
    else: mv = 'static / subtle drift'
    moves[mv] = moves.get(mv, 0) + 1
    shot_rows.append(dict(s, camera_move=mv, scale_total=round(S_,3), zoom_pct_per_s=round((np.exp(lz/dur_)-1)*100,1),
        pan_x_pct_frame=round(X_,1), pan_y_pct_frame=round(Y_,1), tracking_inlier_median=round(float(np.median(cinl[seg])),2),
        mean_motion=round(mmo,3), subject_motion=round(mlm,3)))
sc_tot = np.array([r['scale_total'] for r in shot_rows])
M['camera_scale_per_shot'] = dict(push_in_shots=int((sc_tot>=1.15).sum()), pull_out_shots=int((sc_tot<=1/1.15).sum()),
    scale_total=st(sc_tot), abs_zoom_pct_per_s=st(np.abs([r['zoom_pct_per_s'] for r in shot_rows])),
    frames_scaling_up_pct=round(float((csc[1:]>1.002).mean()*100),1), frames_scaling_down_pct=round(float((csc[1:]<0.998).mean()*100),1),
    rotation_deg_per_frame_abs=st(np.abs(crot[1:])), tracking_inlier_frac=st(cinl[1:]),
    crash_zooms=len(crash), crash_zooms_in=sum(c['direction']=='in' for c in crash), crash_zooms_out=sum(c['direction']=='out' for c in crash),
    crash_zooms_per_min=round(len(crash)/dur*60,2), crash_zoom_frames=st(np.array([c['frames'] for c in crash])) if crash else None,
    crash_zoom_scale=st(np.array([c['total_scale'] for c in crash])) if crash else None, crash_zoom_list=crash)
M['camera_moves_per_shot'] = moves
M['camera_moves_pct'] = {k: round(v/len(shot_rows)*100,1) for k, v in moves.items()}
# ---------- light / contrast ----------
lu = col(F,'luma'); ct = col(F,'contrast')
M['light'] = dict(luma_0_255=st(lu), contrast_sd=st(ct), p1=st(col(F,'p1')), p5=st(col(F,'p5')), p50=st(col(F,'p50')), p95=st(col(F,'p95')), p99=st(col(F,'p99')),
    dynamic_range_p99_minus_p1=st(col(F,'p99')-col(F,'p1')), shadow_pct_under50=st(col(F,'shadow_pct')), highlight_pct_over200=st(col(F,'high_pct')),
    crushed_pct_under8=st(col(F,'crushed_pct')), clipped_pct_over248=st(col(F,'clipped_pct')), vignette_corner_over_centre=st(col(Lk,'vignette')),
    dark_frames_pct_luma_under60=round(float((lu<60).mean()*100),1), bright_frames_pct_luma_over160=round(float((lu>160).mean()*100),1))
ang = col(Lk,'light_angle'); stren = col(Lk,'light_strength'); strong = stren > np.median(stren)
bins = {'top':(67.5,112.5),'top-right':(22.5,67.5),'right':(-22.5,22.5),'bottom-right':(-67.5,-22.5),'bottom':(-112.5,-67.5),'bottom-left':(-157.5,-112.5),'top-left':(112.5,157.5)}
dist = {k: round(float(((ang>=a)&(ang<b)&strong).sum()/max(strong.sum(),1)*100),1) for k,(a,b) in bins.items()}
dist['left'] = round(float((((ang>=157.5)|(ang<-157.5))&strong).sum()/max(strong.sum(),1)*100),1)
M['light']['brighter_side_direction_pct'] = dist
M['light']['bright_region_centroid'] = dict(x=st(col(Lk,'bright_cx')), y=st(col(Lk,'bright_cy')))
# ---------- colour ----------
M['colour'] = dict(palette=pal['palette'], hue_distribution_pct=pal['hue_distribution_pct'], saturation_0_255=st(col(F,'sat')),
    colourfulness=st(col(Lk,'colorfulness')), neutral_pixels_pct=st(col(Lk,'neutral_pct')), warmth_R_minus_B=st(col(F,'warmth')),
    lab_a_green_magenta=st(col(F,'lab_a')), lab_b_blue_yellow=st(col(F,'lab_b')),
    shadow_tint_a=st(col(F,'shadow_a')), shadow_tint_b=st(col(F,'shadow_b')), highlight_tint_a=st(col(F,'high_a')), highlight_tint_b=st(col(F,'high_b')))
# ---------- texture / optics / composition ----------
M['texture'] = dict(grain_highpass_sd=st(col(Lk,'grain')), sharpness_laplacian_var=st(col(F,'sharp')), dof_centre_vs_top_sharpness=st(col(Lk,'dof_ratio')))
M['composition'] = dict(visual_weight_x=st(col(Lk,'weight_cx')), visual_weight_y=st(col(Lk,'weight_cy')), mirror_symmetry=st(col(Lk,'symmetry')),
    weight_in_centre_third_pct=round(float(((col(Lk,'weight_cx')>1/3)&(col(Lk,'weight_cx')<2/3)).mean()*100),1))
# ---------- audio ----------
a = {k: v for k, v in aud.items() if k not in ('rms_dbfs_per_frame','strong_onsets','silences')}
a['silences'] = aud['silences']
ons = np.array(aud.get('onsets', [])); strg = np.array(aud['strong_onsets']); tt = [t['t'] for t in ver['transitions']]
def near(ts, arr):
    if len(ts) == 0 or len(arr) == 0: return 0.0
    return float(np.mean([np.min(np.abs(arr - x)) <= 2/fps for x in ts])*100)
rng = np.random.default_rng(1)
a['verified_transitions_near_onset_pct'] = round(near(tt, ons),1)
a['verified_transitions_near_strong_onset_pct'] = round(near(tt, strg),1)
a['chance_near_onset_pct'] = round(float(np.mean([near(rng.uniform(0.5,dur-0.5,len(tt)), ons) for _ in range(300)])),1) if tt else 0
a['chance_near_strong_onset_pct'] = round(float(np.mean([near(rng.uniform(0.5,dur-0.5,len(tt)), strg) for _ in range(300)])),1) if tt else 0
a.pop('onsets', None)
M['audio'] = a
# ---------- script ----------
M['script'] = scr['stats']
# ---------- pacing curve: 10 equal slices ----------
curve = []
words_t = [(c['t0'], c['words']) for c in scr['captions']]
for k in range(10):
    a0, a1 = k*dur/10, (k+1)*dur/10; fa, fb = int(a0*fps), int(a1*fps)
    nsh = sum(1 for s in ver['shots'] if a0 <= s['t0'] < a1)
    w = sum(wc for t, wc in words_t if a0 <= t < a1)
    curve.append(dict(slice=k+1, t0=round(a0,1), t1=round(a1,1), new_shots=nsh, words=w, words_per_min=round(w/(a1-a0)*60,1),
        motion=round(float(mo[fa:fb].mean()),3), luma=round(float(lu[fa:fb].mean()),1), saturation=round(float(col(F,'sat')[fa:fb].mean()),1),
        rms_dbfs=round(float(np.mean(aud['rms_dbfs_per_frame'][fa:fb])),2)))
M['pacing_curve'] = curve
h = [s for s in ver['shots'] if s['t0'] < 3]
M['hook_first_3s'] = dict(shots=len(h), words=sum(wc for t, wc in words_t if t < 3), mean_motion=round(float(mo[:int(3*fps)].mean()),3),
    first_sentence=scr['sentences'][0] if scr['sentences'] else '', time_to_first_full_stop_s=next((c['t1'] for c in scr['captions'] if c['text'].rstrip().endswith(('.','!','?'))), None))
json.dump(dict(metrics=M, shots=shot_rows), open(f'{V}/metrics.json','w'), indent=1)
print('metrics ok', n)
