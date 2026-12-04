# Video 12: She Ate Toothpaste for 39 Days

Measured over all **2183 frames** (91.049 s at 23.976 fps, 1080x1920, video 2884 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 17 |
| Shots per minute | 11.2 |
| Transitions | 16 |
| In-shot motion events (fast moves that are not cuts) | 11 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 5.24 | 4.965 | 0.334 | 0.475 | 4.379 | 13.455 | 16.516 |
| Transition length (frames) | 2.938 | 2.882 | 1.0 | 1.0 | 1.0 | 7.5 | 10.0 |

| shot length | shots |
|---|---|
| <1 s | 4 |
| 1-2 s | 3 |
| 2-3 s | 0 |
| 3-5 s | 2 |
| >=5 s | 8 |

| transition type | count | % |
|---|---|---|
| CUT | 10 | 62.5 |
| WHIP | 3 | 18.8 |
| ZOOM | 3 | 18.8 |

| whip/streak camera direction | count |
|---|---|
| down | 1 |
| up | 1 |
| right | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 4.11 | 3.513 | 0.046 | 0.811 | 2.908 | 9.646 | 19.175 |

| frames | % |
|---|---|
| Static (<0.3) | 0.8 |
| Slow (0.3-1.5) | 27.1 |
| Medium (1.5-4) | 34.1 |
| Fast (>=4) | 38.0 |
| Frames zooming in | 51.6 |
| Frames zooming out | 45.6 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| pull-out | 9 | 52.9 |
| push-in | 8 | 47.1 |

Shots with >=15% push-in: **8**; with >=15% pull-out: **9**. Frames where the camera is scaling in: 46.7%, scaling out: 42.2%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **39** (18 in, 21 out) = 25.7 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 13.615 | 7.547 | 3.0 | 3.8 | 14.0 | 25.0 | 30.0 |
| Crash zoom total scale (x) | 8.226 | 34.715 | 0.028 | 0.094 | 0.842 | 12.123 | 220.371 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 3.775 | 8.334 | 0.058 | 0.154 | 0.7 | 5.779 | 36.164 |
| Zoom speed per shot (|%/s|) | 165.506 | 328.602 | 6.2 | 10.06 | 28.0 | 487.18 | 1258.6 |
| Camera roll (|deg| per frame) | 0.085 | 0.203 | 0.0 | 0.0 | 0.022 | 0.214 | 4.328 |
| Tracking inlier fraction | 0.683 | 0.261 | 0.0 | 0.295 | 0.732 | 0.987 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 95.742 | 28.494 | 26.341 | 52.62 | 97.241 | 130.344 | 172.497 |
| Contrast (luma SD) | 46.433 | 9.861 | 17.282 | 34.433 | 45.493 | 59.756 | 74.326 |
| Black point p1 | 10.742 | 12.302 | 0.0 | 0.0 | 6.0 | 29.0 | 94.0 |
| p5 | 24.584 | 17.693 | 0.0 | 2.0 | 23.0 | 47.0 | 115.0 |
| Median p50 | 93.522 | 36.825 | 16.0 | 48.0 | 92.0 | 142.0 | 195.0 |
| p95 | 170.067 | 31.833 | 62.0 | 126.0 | 173.0 | 209.0 | 230.0 |
| White point p99 | 193.912 | 24.954 | 97.0 | 164.0 | 196.0 | 230.0 | 251.0 |
| Dynamic range p99-p1 | 183.17 | 22.953 | 78.0 | 156.2 | 187.0 | 208.0 | 236.0 |
| % pixels in shadow (<50) | 22.553 | 19.919 | 0.381 | 5.621 | 15.347 | 54.248 | 91.262 |
| % pixels in highlight (>200) | 3.24 | 7.183 | 0.0 | 0.002 | 0.546 | 10.85 | 39.697 |
| % crushed (<8) | 3.188 | 4.429 | 0.0 | 0.291 | 1.295 | 8.911 | 30.748 |
| % clipped (>248) | 0.019 | 0.125 | 0.0 | 0.0 | 0.0 | 0.001 | 1.062 |
| Vignette (corner/centre luma) | 1.052 | 0.409 | 0.273 | 0.632 | 0.975 | 1.574 | 5.299 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 10.9 |
| Bright frames (mean luma >160) | 0.7 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top | 21.4 |
| top-left | 21.4 |
| bottom-left | 14.6 |
| left | 12.8 |
| bottom | 9.9 |
| top-right | 9.6 |
| right | 7.9 |
| bottom-right | 2.4 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #474A6A | 14.79 | 32.9 | 7.4 | -18.3 |
| #141217 | 14.39 | 6.0 | 2.3 | -2.1 |
| #242E4A | 10.63 | 19.6 | 5.8 | -18.9 |
| #BA8984 | 10.24 | 61.7 | 19.0 | 10.1 |
| #79697B | 9.56 | 46.7 | 10.6 | -7.6 |
| #F4895D | 9.54 | 68.0 | 37.6 | 41.8 |
| #E1BDAE | 9.0 | 79.3 | 12.0 | 12.7 |
| #834F3D | 7.92 | 39.6 | 20.3 | 20.2 |
| #B94734 | 7.25 | 46.0 | 45.5 | 35.1 |
| #552B28 | 6.68 | 23.5 | 19.9 | 11.3 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 37.11 |
| 030-060 | 5.63 |
| 060-090 | 0.58 |
| 090-120 | 0.4 |
| 120-150 | 0.25 |
| 150-180 | 0.79 |
| 180-210 | 0.85 |
| 210-240 | 21.72 |
| 240-270 | 6.1 |
| 270-300 | 3.1 |
| 300-330 | 3.16 |
| 330-360 | 14.06 |
| neutral(<40 sat) | 6.24 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 123.521 | 27.752 | 49.519 | 90.207 | 123.835 | 159.972 | 189.601 |
| Colourfulness (Hasler-Susstrunk) | 68.68 | 18.812 | 25.19 | 42.914 | 66.87 | 94.838 | 108.75 |
| Neutral pixels % | 6.004 | 8.548 | 0.16 | 0.78 | 3.33 | 12.074 | 52.78 |
| Warmth R-B | 33.913 | 38.499 | -56.484 | -19.312 | 32.642 | 85.278 | 122.095 |
| Lab a* (green- / magenta+) | 16.1 | 7.61 | 1.403 | 6.479 | 15.481 | 27.41 | 33.625 |
| Lab b* (blue- / yellow+) | 5.508 | 12.229 | -24.268 | -11.669 | 6.257 | 20.882 | 33.304 |
| Shadow tint a* | 7.328 | 3.664 | 0.019 | 4.341 | 6.3 | 11.795 | 22.39 |
| Shadow tint b* | -5.718 | 10.445 | -27.275 | -21.548 | -3.459 | 6.34 | 16.991 |
| Highlight tint a* | 16.668 | 7.428 | 0.0 | 6.093 | 17.696 | 27.67 | 33.664 |
| Highlight tint b* | 26.629 | 15.874 | -5.881 | 5.523 | 26.66 | 44.449 | 75.026 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.135 | 1.115 | 0.187 | 0.792 | 1.902 | 3.711 | 6.008 |
| Sharpness (Laplacian var @270w) | 807.437 | 499.563 | 16.534 | 296.922 | 662.347 | 1645.002 | 2609.41 |
| Centre/background sharpness ratio | 118.263 | 342.17 | 0.213 | 1.096 | 14.163 | 247.882 | 3520.43 |
| Visual weight x (0 left, 1 right) | 0.504 | 0.055 | 0.336 | 0.438 | 0.501 | 0.579 | 0.751 |
| Visual weight y (0 top, 1 bottom) | 0.477 | 0.084 | 0.23 | 0.377 | 0.475 | 0.574 | 0.777 |
| Mirror symmetry (-1..1) | 0.312 | 0.264 | -0.501 | -0.009 | 0.315 | 0.636 | 0.898 |

Frames with visual weight in the centre third horizontally: **99.2%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.9 |
| Loudness range (LU) | 2.6 |
| True peak (dBFS) | -0.7 |
| RMS mean / p10 / p90 (dBFS) | -19.86 / -29.68 / -12.68 |
| Silences >=150 ms below -40 dBFS | 1 (0.251 s) |
| Sound onsets per second | 4.073 |
| Strong onsets (top 5%) per second | 1.405 |
| Tempo estimate (BPM) | 126.0 |
| Spectral centroid (Hz) | 2197.5 |
| Verified transitions within 2 frames of a sound onset | 56.2% (chance 60.5%) |
| Verified transitions within 2 frames of a strong onset | 18.8% (chance 23.0%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 2.76 |
| bass_60_250 | 61.9 |
| low_mid_250_500 | 15.82 |
| mid_500_2k | 13.62 |
| upper_mid_2k_4k | 1.97 |
| presence_4k_6k | 0.93 |
| air_6k_11k | 2.97 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 92 |
| Words | 222 |
| Words per minute | 148.1 |
| Words per caption (mean) | 2.41 |
| Caption on-screen time mean / median (s) | 0.845 / 0.772 |
| Gap between captions (median s) | 0.084 |
| Runtime covered by captions | 85.4% |
| First caption at (s) | 0.125 |
| Sentences | 41 |
| Words per sentence (mean) | 5.41 |
| Questions / exclamations | 0 / 1 |
| Numerals | 5 |
| Caption height (px at 1080 wide, median) | 67.0 |
| Caption centre (x%, y% of frame) | 49.9 / 78.2 |
| Mean OCR confidence | 95.1 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 8 |
| 2 | 42 |
| 3 | 38 |
| 4 | 4 |
| 5 | 0 |
| 6 | 0 |

### Full script

> She squeezes a tiny bit of toothpaste onto her tongue. That's dinner. Her plane crashed on a frozen mountain. Now she and the pilot are stuck in the middle of nowhere. Her arm is broken. Her foot is turning black. It's 40 below. No winter coats. No sleeping bags. Just a few cans of food. Gone in ten days. Now all they have left is two tubes of toothpaste. They pretend to eat tonight. Tomato soup. I'll have cram chowder. More than 40 planes fly over. Not one sees them. Then the search stops. She's only 21. Some nights she wants to die, but she can't stand her mom, never knowing where she is. The pilot has no choice. He has to leave her behind. Now she's alone and she can't walk. After 39 days living on toothpaste, it's all gone. And a plane flies over below. Three giant letters in a frozen pond. That's why he left. She throws branches on the fire. Black smoke. The plane waves its wings, but it's too dark to land. One more night. Alone. Starving. Toes black. She might not make it at sunrise. A rescue pilot climbs up to her. She's so happy. She shouts. Come here! I'll give you a big kiss. She loses her toes and 40 pounds, but they both survive.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-9.1 | 2 | 171.3 | 2.745 | 94.1 | 126.2 | -20.17 |
| 2 | 9.1-18.2 | 1 | 171.3 | 4.826 | 84.5 | 126.4 | -19.01 |
| 3 | 18.2-27.3 | 1 | 145.0 | 3.65 | 104.8 | 132.5 | -21.02 |
| 4 | 27.3-36.4 | 1 | 131.8 | 5.722 | 110.2 | 124.5 | -20.08 |
| 5 | 36.4-45.5 | 6 | 164.7 | 4.225 | 66.0 | 145.2 | -19.1 |
| 6 | 45.5-54.6 | 1 | 145.0 | 3.884 | 114.5 | 107.3 | -20.08 |
| 7 | 54.6-63.7 | 0 | 98.8 | 6.515 | 120.8 | 103.8 | -19.28 |
| 8 | 63.7-72.8 | 3 | 158.2 | 4.977 | 97.3 | 117.6 | -17.84 |
| 9 | 72.8-81.9 | 0 | 138.4 | 3.382 | 63.8 | 148.3 | -19.75 |
| 10 | 81.9-91.0 | 2 | 138.4 | 3.157 | 101.3 | 103.7 | -22.21 |

**First 3 seconds:** 1 shot(s), 10 words, mean motion 1.537. First sentence: "She squeezes a tiny bit of toothpaste onto her tongue." (first full stop at 3.42 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-5.42 | 5.422 | START | pull-out | 0.595 | -14.9/-10.5 | CU | eye | young woman, eyes shut, scarf | warm, snow | She squeezes a tiny bit of toothpaste onto her tongue. That's dinner. Her plane |
| 2 | 5.55-12.22 | 6.673 | ZOOM | push-in | 1.97 | 24.1/-26.9 | EWS | top | snowy forest, title "Northern Canada" | sunlit snow | frozen mountain. Now she and the pilot are stuck in the middle of nowhere. Her arm is broken. |
| 3 | 12.26-18.27 | 6.006 | CUT | pull-out | 0.296 | 17.4/16.2 | MS | eye | pilot and woman sitting in wreck, breath fog | plane wreck, cold | Her foot is turning black. It's 40 below. No winter coats. No sleeping bags. Just a few |
| 4 | 18.31-31.11 | 12.804 | CUT | push-in | 7.564 | -106.2/32.7 | INS | eye | toothpaste tubes on stump | snow | cans of food. Gone in ten days. Now all they have left is two tubes of toothpaste. They pretend to eat tonight. Tomato soup. I'll have cram chowder. More than 40 |
| 5 | 31.16-37.29 | 6.131 | CUT | pull-out | 0.058 | 57.3/30.8 | EWS | top | plane flying over forest | snow, tree shadows | planes fly over. Not one sees them. Then the search stops. She's only 21. |
| 6 | 37.33-41.71 | 4.379 | CUT | pull-out | 0.268 | -20.8/-17.6 | MS | eye | woman in red coat, bandaged | dusk forest | Some nights she wants to die, but she can't stand her mom, |
| 7 | 41.96-42.54 | 0.584 | ZOOM | push-in | 4.589 | -1.2/5.3 | ECU | eye | mother's eye with reflection | - | never knowing |
| 8 | 42.58-42.92 | 0.334 | CUT | pull-out | 0.601 | -0.1/-0.1 | CU | eye | mother worried | soft |  |
| 9 | 43.09-44.17 | 1.084 | ZOOM | pull-out | 0.7 | -0.3/0.3 | WS | eye | mother at lit window | blue house, snow | where she is. The pilot |
| 10 | 44.25-44.80 | 0.542 | CUT | push-in | 3.238 | 0.6/0.1 | CU | eye | mother, "the pilot" | soft | has no choice. |
| 11 | 44.84-52.30 | 7.466 | CUT | pull-out | 0.621 | -76.4/-17.5 | MS | eye | pilot walking away, woman by fire | snow camp | He has to leave her behind. Now she's alone and she can't walk. After 39 days |
| 12 | 52.34-68.86 | 16.516 | CUT | push-in | 36.164 | -277.3/36.0 | INS | top | SOS letter stamped in snow | frozen pond | living on toothpaste, it's all gone. And a plane flies over below. Three giant letters in a frozen pond. That's why he left. She throws branches on the fire. Black smoke. The plane waves |
| 13 | 69.24-70.40 | 1.168 | WHIP | push-in | 1.607 | 0.2/13.4 | CU | eye | woman crying-laughing | plane wreck | its wings, but it's too dark |
| 14 | 70.57-72.24 | 1.668 | WHIP | push-in | 3.918 | -42.4/37.3 | EWS | eye | plane over mountains | dusk | to land. One more night. |
| 15 | 72.28-86.71 | 14.431 | CUT | pull-out | 0.137 | 134.3/52.7 | WS | eye | plane wreck in snow | snow, sun | Alone. Starving. Toes black. She might not make it at sunrise. A rescue pilot climbs up to her. She's so happy. She shouts. Come here! I'll give you a big kiss. She loses her toes |
| 16 | 87.13-87.50 | 0.375 | WHIP | push-in | 1.676 | -8.3/-1.0 | INS | eye | lost toe/frostbite object, "40 pounds" | warm bokeh | and 40 pounds, |
| 17 | 87.55-91.05 | 3.503 | CUT | pull-out | 0.165 | -82.4/20.1 | WS | eye | both in hospital beds | hospital, window light | but they both survive. |
