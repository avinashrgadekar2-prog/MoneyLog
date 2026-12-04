import sys, json, subprocess, re, numpy as np, librosa
vid, sj, out = sys.argv[1:4]
sr = 22050
raw = subprocess.check_output(['ffmpeg','-v','error','-i',vid,'-vn','-ac','1','-ar',str(sr),'-f','f32le','-'])
y = np.frombuffer(raw, np.float32).copy()
dur = len(y)/sr
eb = subprocess.run(['ffmpeg','-nostats','-i',vid,'-vn','-af','ebur128=peak=true','-f','null','-'], capture_output=True, text=True).stderr
summ = eb[eb.rfind('Summary:'):]
grab = lambda k: float(re.search(k + r':\s+(-?[\d.]+)', summ).group(1)) if re.search(k + r':\s+(-?[\d.]+)', summ) else None
lufs = dict(integrated_LUFS=grab('I'), loudness_range_LU=grab('LRA'), true_peak_dBFS=grab('Peak'))
# per-video-frame RMS
d = json.load(open(sj)); fps = d['fps']
hop = int(round(sr/fps))
rms = librosa.feature.rms(y=y, frame_length=hop*2, hop_length=hop)[0]
db = 20*np.log10(rms + 1e-9)
# silences: below -40 dBFS for >= 150 ms
quiet = db < -40; sil = []; i = 0
while i < len(quiet):
    if quiet[i]:
        j = i
        while j+1 < len(quiet) and quiet[j+1]: j += 1
        if (j-i+1)/fps >= 0.15: sil.append([round(i/fps,3), round((j+1)/fps,3)])
        i = j+1
    else: i += 1
# onsets
oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=256)
on = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, hop_length=256, units='time', backtrack=False)
strong_thr = np.percentile(oenv, 95)
onf = librosa.onset.onset_detect(onset_envelope=oenv, sr=sr, hop_length=256, units='frames')
strong = [round(float(librosa.frames_to_time(f, sr=sr, hop_length=256)),3) for f in onf if oenv[f] >= strong_thr]
tempo = librosa.feature.tempo(onset_envelope=oenv, sr=sr, hop_length=256)
# spectrum balance per second
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))**2
freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
band = lambda lo, hi: S[(freqs>=lo)&(freqs<hi)].sum()
tot = S.sum()
bands = {'sub_bass_20_60': band(20,60)/tot*100, 'bass_60_250': band(60,250)/tot*100, 'low_mid_250_500': band(250,500)/tot*100,
         'mid_500_2k': band(500,2000)/tot*100, 'upper_mid_2k_4k': band(2000,4000)/tot*100, 'presence_4k_6k': band(4000,6000)/tot*100, 'air_6k_11k': band(6000,11025)/tot*100}
cent = librosa.feature.spectral_centroid(S=np.sqrt(S), sr=sr)[0]
# cut-to-sound sync
cuts = [e['t'] for e in d['events'] if e['type'] in ('hard_cut','blur_transition')]
ons = np.array(on)
def near(ts, tol):
    if len(ts) == 0 or len(ons) == 0: return 0.0
    return float(np.mean([np.min(np.abs(ons - t)) <= tol for t in ts])*100)
rng = np.random.default_rng(1)
base = np.mean([near(rng.uniform(0.5, dur-0.5, len(cuts)), 2/fps) for _ in range(200)]) if cuts else 0
sstrong = np.array(strong)
def near_s(ts, tol):
    if len(ts) == 0 or len(sstrong) == 0: return 0.0
    return float(np.mean([np.min(np.abs(sstrong - t)) <= tol for t in ts])*100)
base_strong = np.mean([near_s(rng.uniform(0.5, dur-0.5, len(cuts)), 2/fps) for _ in range(200)]) if cuts else 0
near_strong = float(np.mean([np.min(np.abs(sstrong - t)) <= 2/fps for t in cuts])*100) if len(cuts) and len(sstrong) else 0
res = dict(duration_s=round(dur,3), loudness=lufs, rms_dbfs_mean=round(float(db.mean()),2), rms_dbfs_p10=round(float(np.percentile(db,10)),2), rms_dbfs_p90=round(float(np.percentile(db,90)),2),
    silences=sil, onsets=[round(float(x),3) for x in on], silence_total_s=round(sum(b-a for a,b in sil),3), onsets_count=int(len(on)), onsets_per_s=round(len(on)/dur,3), strong_onsets=strong,
    strong_onsets_per_s=round(len(strong)/dur,3), tempo_bpm=round(float(np.atleast_1d(tempo)[0]),1),
    spectral_centroid_hz_mean=round(float(cent.mean()),1), band_energy_pct={k: round(float(v),2) for k,v in bands.items()},
    cuts_within_2f_of_onset_pct=round(near(cuts, 2/fps),1), chance_baseline_pct=round(float(base),1), cuts_within_2f_of_strong_onset_pct=round(near_strong,1), strong_chance_baseline_pct=round(float(base_strong),1),
    rms_dbfs_per_frame=[round(float(x),2) for x in db])
json.dump(res, open(out, 'w'))
print('audio ok', lufs)
