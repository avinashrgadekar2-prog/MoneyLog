# 10-second test built from the measured style

`test10.mp4`: 1080x1920, 24 fps, 10.0 s, 3.7 Mbps. Everything in it is original: the art is drawn in code, and the script and sound were made for this test.

**Art (version 2, `art.py`)**: drawn in code with an ink-and-texture toolkit modelled on traits seen in the source frames:
- Thin, tapered dark-plum ink lines, also used inside shapes (brows, lids, lash ticks, wrinkles, hatching).
- Flat fills with airbrushed light and a saturated rim light.
- Dry-brush stipple in patches.
- Light flecks on dark cloth.
- Paper grain.
- Soft-focus painterly backgrounds behind sharp foregrounds.
- Animation on twos with line boil.

The detail measures moved toward the originals (table at the end of `measured_vs_target.md`). Distinct colours per frame are still about 20% below the originals.

**Story**: Bitcoin Pizza Day. On 22 May 2010, 10,000 BTC paid for two pizzas, worth about $41 at the time. Check the current value before publishing.

**Narration**: a placeholder voice, the offline Flite text-to-speech built into ffmpeg. Swap in a real voice-over; the caption timings in `captions.json` assume speech at 158 words per minute.

## Built to the numbers

| element | target from the 17 videos | used here |
|---|---|---|
| Shots | 2.9 new shots in the first ~10% of runtime | 3 shots, each starting on its sentence |
| Transitions | CUT 39%, WHIP 38% | 1 whip pan (5 frames, camera left), 1 hard cut on "But" |
| Camera | push-in 52%, pull-out 33%; 21 crash zooms per minute | push/pull in every shot; 3 crash zooms on key words |
| Motion | static 8.7%, slow 34%, medium 26.5%, fast 29.8% of frames | constant drift; animation on twos; coin particles; final 0.6 s hold |
| Captions | fill #E2B602 with black outline; 70 px tall; centred at y 80%; 2–3 words; ~0.8 s; first at 0.083 s | same |
| Script | historical present; opens with "He" plus a verb; a numeral early; a "But" turn | "He pays 10,000 bitcoin for two pizzas. In 2010, that's about 41 dollars. But today, those same two pizzas are worth hundreds of millions." |
| Grade | luma 104, contrast 49, cool shadows (b* −7), warm highlights, vignette 0.885, grain | Lab grade, vignette, grain; palette taken from the pooled 12 colours |
| Sound | −16.5 LUFS, LRA 3.6 LU, bass-heavy | voice, a 120 BPM bass bed, whooshes and an impact, loudness-normalised |

## Result, measured with the same tools as the originals

All 28 checked metrics fall inside the p10–p90 range of the 17 videos. See [measured_vs_target.md](measured_vs_target.md).

## Rebuild

```
python3 make.py
```
`art.py` draws the scenes, cached in `art_cache.npy`. Then run `tools/frames.py`, `tools/look.py` and `tools/camera.py` on `test10.mp4`, followed by `python3 compare.py`.
