# Frame-by-frame analysis of 17 videos

Every one of the **38,547 frames** (26.8 min) was measured. Each transition candidate and each shot was also checked by eye and labelled.

## Files

| file | what it holds |
|---|---|
| [STYLE_BIBLE.md](STYLE_BIBLE.md) | Numbers pooled across all 17 videos: edit, transitions, camera, shot design, light, colour, composition, sound, pacing curve, hook |
| [SCRIPT_FORMULA.md](SCRIPT_FORMULA.md) | Caption and narration numbers: delivery speed, caption size and position, sentence lengths, tense, connectives, structure markers, titles, every opening and closing line |
| [RECREATION_CHECKLIST.md](RECREATION_CHECKLIST.md) | One checkbox per target value, each a measured median with its range |
| `vNN/report.md` | One video: shot-by-shot table (camera move, scale, shift, shot size, angle, subject, setting, narration over the shot) plus every metric |
| `vNN/transcript.md` | One video: the timed caption transcript with OCR confidence |
| [per_video_summary.csv](per_video_summary.csv) | One row per video with the headline numbers |
| [aggregate.json](aggregate.json) | Every pooled number, machine-readable |
| [script_qa.json](script_qa.json) | Transcript quality per video: open gaps, low-confidence captions, words not in the dictionary |
| `tools/` | The scripts that produced all of the above |

## What is measured and what is labelled

- **Measured, every frame**:
  - Light: luma percentiles, contrast, shadow, highlight, crushed and clipped percentages.
  - Colour: saturation, Lab tint overall and in shadows and highlights, colourfulness, palette (k-means in Lab), hue histogram.
  - Texture and framing: sharpness, grain, vignette, visual-weight centroid, symmetry.
  - Motion: optical flow (motion, pan, zoom) and a feature-tracked camera fit (scale, shift, roll).
  - Captions: OCR of the burned-in captions.
- **Measured, audio**: EBU R128 loudness, RMS per video frame, onsets, tempo, band energy, and how close transitions land to onsets compared with chance.
- **Labelled by eye, all items (not samples)**:
  - The type of each of the 422 transitions.
  - The size, angle, subject and setting of each of the 438 shots.

## Limits

- **Narration**: the audio was not run through speech recognition, because the speech model's download host was not allowed in this environment. The script is the burned-in caption text, which shows the narration word for word. OCR errors were reduced in three ways:
  - Voting across every other frame of each caption.
  - Dictionary checks.
  - Splitting joined words (all 18 splits are listed in each video's `script2.json` under `ocr_word_fixes`).

  `script_qa.json` lists what may still be wrong.
- **Camera scale**: per-shot scale comes from feature tracking on flat, drawn art. Medians are reliable; the extreme maxima (for example 250x in one shot) are tracking failures during crash zooms.
- **Depth-of-field ratio**: meaningless when the top of the frame is a flat colour, so read only the median.
