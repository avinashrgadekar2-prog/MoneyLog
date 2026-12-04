# Video 4: He Planted Flowers For His Blind Wife

Measured over all **2187 frames** (91.125 s at 24.0 fps, 1080x1920, video 3256 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 26 |
| Shots per minute | 17.12 |
| Transitions | 25 |
| In-shot motion events (fast moves that are not cuts) | 8 |
| Luma flashes | 2 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.32 | 2.18 | 0.167 | 0.916 | 2.833 | 6.708 | 8.458 |
| Transition length (frames) | 4.6 | 3.406 | 1.0 | 1.0 | 4.0 | 10.2 | 12.0 |

| shot length | shots |
|---|---|
| <1 s | 3 |
| 1-2 s | 4 |
| 2-3 s | 7 |
| 3-5 s | 7 |
| >=5 s | 5 |

| transition type | count | % |
|---|---|---|
| WHIP | 14 | 56.0 |
| CUT | 6 | 24.0 |
| ZOOM | 3 | 12.0 |
| MATCH | 2 | 8.0 |

| whip/streak camera direction | count |
|---|---|
| right | 5 |
| left | 4 |
| up | 4 |
| down | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.393 | 3.704 | 0.001 | 0.218 | 2.036 | 8.673 | 23.356 |

| frames | % |
|---|---|
| Static (<0.3) | 13.4 |
| Slow (0.3-1.5) | 29.0 |
| Medium (1.5-4) | 26.5 |
| Fast (>=4) | 31.1 |
| Frames zooming in | 50.4 |
| Frames zooming out | 40.0 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 14 | 53.8 |
| pull-out | 10 | 38.5 |
| pan/truck camera-right | 2 | 7.7 |

Shots with >=15% push-in: **14**; with >=15% pull-out: **10**. Frames where the camera is scaling in: 46.2%, scaling out: 35.6%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **40** (23 in, 17 out) = 26.34 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 12.575 | 8.441 | 3.0 | 4.0 | 11.5 | 24.1 | 36.0 |
| Crash zoom total scale (x) | 3.962 | 9.991 | 0.014 | 0.146 | 1.421 | 6.809 | 62.426 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 1.784 | 1.977 | 0.189 | 0.36 | 1.272 | 4.159 | 7.85 |
| Zoom speed per shot (|%/s|) | 64.292 | 154.723 | 1.6 | 3.7 | 17.8 | 109.45 | 817.3 |
| Camera roll (|deg| per frame) | 0.041 | 0.088 | 0.0 | 0.0 | 0.006 | 0.119 | 0.922 |
| Tracking inlier fraction | 0.64 | 0.307 | 0.0 | 0.163 | 0.683 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 110.643 | 28.526 | 38.485 | 71.095 | 107.28 | 148.291 | 188.695 |
| Contrast (luma SD) | 47.829 | 11.159 | 10.317 | 34.983 | 47.433 | 61.02 | 80.107 |
| Black point p1 | 20.453 | 21.836 | 0.0 | 1.0 | 11.0 | 54.0 | 130.0 |
| p5 | 40.266 | 27.224 | 0.0 | 4.0 | 43.0 | 80.0 | 173.0 |
| Median p50 | 111.098 | 37.394 | 31.0 | 65.6 | 100.0 | 163.0 | 197.0 |
| p95 | 182.595 | 29.156 | 75.0 | 142.0 | 184.0 | 223.0 | 239.0 |
| White point p99 | 200.447 | 22.932 | 101.0 | 171.0 | 203.0 | 229.0 | 249.0 |
| Dynamic range p99-p1 | 179.994 | 30.111 | 25.0 | 141.0 | 183.0 | 215.0 | 245.0 |
| % pixels in shadow (<50) | 15.707 | 15.486 | 0.0 | 0.865 | 9.441 | 38.925 | 81.587 |
| % pixels in highlight (>200) | 4.68 | 6.841 | 0.0 | 0.0 | 1.492 | 15.036 | 38.637 |
| % crushed (<8) | 2.482 | 4.111 | 0.0 | 0.261 | 0.698 | 8.252 | 26.333 |
| % clipped (>248) | 0.025 | 0.13 | 0.0 | 0.0 | 0.0 | 0.0 | 1.667 |
| Vignette (corner/centre luma) | 0.942 | 0.379 | 0.333 | 0.504 | 0.872 | 1.486 | 2.792 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 4.7 |
| Bright frames (mean luma >160) | 1.9 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom | 38.7 |
| top | 23.6 |
| bottom-right | 12.3 |
| top-right | 11.4 |
| top-left | 5.9 |
| right | 5.1 |
| bottom-left | 3.0 |
| left | 0.0 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #B9BCD9 | 14.19 | 76.9 | 5.8 | -14.6 |
| #313828 | 12.08 | 22.5 | -5.3 | 9.7 |
| #EA978C | 11.7 | 71.0 | 30.4 | 19.6 |
| #3B69C3 | 11.2 | 45.6 | 15.7 | -51.4 |
| #0A0F19 | 9.97 | 4.4 | 1.1 | -6.3 |
| #5E5360 | 9.38 | 37.0 | 7.4 | -5.4 |
| #99799C | 9.24 | 55.0 | 19.7 | -13.6 |
| #263A73 | 8.67 | 26.0 | 12.7 | -34.2 |
| #EE6E67 | 8.07 | 62.3 | 49.8 | 29.0 |
| #8E6D56 | 5.5 | 48.9 | 10.2 | 18.3 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 20.07 |
| 030-060 | 3.33 |
| 060-090 | 4.21 |
| 090-120 | 3.21 |
| 120-150 | 2.08 |
| 150-180 | 1.89 |
| 180-210 | 6.01 |
| 210-240 | 29.22 |
| 240-270 | 4.78 |
| 270-300 | 2.39 |
| 300-330 | 4.09 |
| 330-360 | 10.55 |
| neutral(<40 sat) | 8.17 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 123.242 | 27.705 | 57.518 | 88.115 | 119.977 | 164.09 | 198.044 |
| Colourfulness (Hasler-Susstrunk) | 86.842 | 24.285 | 25.09 | 61.124 | 79.95 | 126.678 | 146.62 |
| Neutral pixels % | 7.632 | 7.566 | 0.0 | 0.602 | 5.44 | 20.014 | 55.1 |
| Warmth R-B | -4.156 | 36.599 | -103.808 | -55.078 | -5.116 | 44.62 | 70.531 |
| Lab a* (green- / magenta+) | 14.702 | 7.453 | -8.923 | 6.852 | 14.335 | 24.219 | 42.894 |
| Lab b* (blue- / yellow+) | -6.995 | 12.049 | -48.625 | -23.141 | -5.808 | 7.686 | 19.523 |
| Shadow tint a* | 1.427 | 7.032 | -17.607 | -6.773 | 2.06 | 9.521 | 20.661 |
| Shadow tint b* | -5.173 | 13.46 | -45.867 | -24.612 | -1.204 | 9.409 | 22.211 |
| Highlight tint a* | 17.801 | 11.221 | -5.558 | 4.226 | 16.604 | 35.426 | 45.671 |
| Highlight tint b* | 11.358 | 20.967 | -22.767 | -9.692 | 6.48 | 36.987 | 76.986 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.187 | 1.332 | 0.16 | 0.647 | 1.819 | 3.958 | 8.219 |
| Sharpness (Laplacian var @270w) | 1148.518 | 688.078 | 5.309 | 435.771 | 1046.962 | 1885.016 | 4154.343 |
| Centre/background sharpness ratio | 299.557 | 894.605 | 0.228 | 1.621 | 19.041 | 774.192 | 10484.619 |
| Visual weight x (0 left, 1 right) | 0.501 | 0.043 | 0.159 | 0.457 | 0.502 | 0.545 | 0.94 |
| Visual weight y (0 top, 1 bottom) | 0.524 | 0.077 | 0.273 | 0.424 | 0.528 | 0.614 | 0.97 |
| Mirror symmetry (-1..1) | 0.502 | 0.239 | -0.419 | 0.175 | 0.531 | 0.788 | 0.925 |

Frames with visual weight in the centre third horizontally: **99.3%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -17.1 |
| Loudness range (LU) | 3.9 |
| True peak (dBFS) | -0.5 |
| RMS mean / p10 / p90 (dBFS) | -21.06 / -30.99 / -13.2 |
| Silences >=150 ms below -40 dBFS | 1 (1.292 s) |
| Sound onsets per second | 4.222 |
| Strong onsets (top 5%) per second | 1.481 |
| Tempo estimate (BPM) | 126.0 |
| Spectral centroid (Hz) | 2154.1 |
| Verified transitions within 2 frames of a sound onset | 44.0% (chance 62.6%) |
| Verified transitions within 2 frames of a strong onset | 20.0% (chance 23.8%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 1.26 |
| bass_60_250 | 53.45 |
| low_mid_250_500 | 22.48 |
| mid_500_2k | 15.62 |
| upper_mid_2k_4k | 1.91 |
| presence_4k_6k | 1.56 |
| air_6k_11k | 3.7 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 89 |
| Words | 223 |
| Words per minute | 149.3 |
| Words per caption (mean) | 2.51 |
| Caption on-screen time mean / median (s) | 0.864 / 0.833 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 84.4% |
| First caption at (s) | 0.125 |
| Sentences | 30 |
| Words per sentence (mean) | 7.43 |
| Questions / exclamations | 1 / 0 |
| Numerals | 5 |
| Caption height (px at 1080 wide, median) | 79.0 |
| Caption centre (x%, y% of frame) | 49.9 / 81.5 |
| Mean OCR confidence | 94.9 |
| Captions under 75% OCR confidence | 1 |

| words on screen at once | captions |
|---|---|
| 1 | 10 |
| 2 | 35 |
| 3 | 33 |
| 4 | 11 |
| 5 | 0 |
| 6 | 0 |

### Full script

> He spent two years planting thousands of flowers for a wife who can't see a single one. She won't even leave the house for 30 years. They milk 60 cows together. The plan, retire and finally travel the country together. Then at 52, diabetes attacks her eyes. One week later, she's completely blind. The trip is gone. She stops going out. She just sits inside, alone in the dark. And he feels helpless. Then he notices something. People walking by keeps stopping to look at one small patch of pink flowers by the house. And they smell sweet. Really sweet. She can't see flowers, but she can smell them. And if enough people come to look, she'll never be alone again. If she can't go to the world, he'll bring the world to her. He sells all 60 cows. The cows don't get a vote. He chops down the trees with his own hands, and he plants every day for two years. Then spring comes. The whole farm turns pink. He walks her outside. She breathes in and stops. What is that? Your garden. And she smiles. Then the people come up to 7000 a day in spring. And she's out there every day, walking the chatting with strangers. He couldn't fix her eyes, so he gave her a reason to go outside.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-9.1 | 3 | 171.2 | 5.189 | 131.6 | 115.5 | -20.75 |
| 2 | 9.1-18.2 | 1 | 125.1 | 2.421 | 76.5 | 141.7 | -20.53 |
| 3 | 18.2-27.3 | 2 | 131.7 | 2.952 | 79.1 | 135.6 | -21.36 |
| 4 | 27.3-36.5 | 3 | 138.3 | 3.601 | 106.3 | 143.2 | -22.75 |
| 5 | 36.5-45.6 | 1 | 151.4 | 3.488 | 121.9 | 127.4 | -21.24 |
| 6 | 45.6-54.7 | 3 | 197.5 | 4.012 | 108.2 | 114.2 | -20.48 |
| 7 | 54.7-63.8 | 6 | 151.4 | 5.726 | 95.8 | 131.5 | -18.71 |
| 8 | 63.8-72.9 | 2 | 131.7 | 3.8 | 127.4 | 109.6 | -21.53 |
| 9 | 72.9-82.0 | 3 | 131.7 | 3.45 | 119.2 | 105.3 | -19.57 |
| 10 | 82.0-91.1 | 2 | 138.3 | 3.267 | 140.5 | 108.6 | -23.55 |

**First 3 seconds:** 1 shot(s), 8 words, mean motion 4.556. First sentence: "He spent two years planting thousands of flowers for a wife who can't see a single one." (first full stop at 6.125 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-4.25 | 4.25 | START | pull-out | 0.438 | -111.3/16.2 | MS | high | old farmer (headband, blue jacket) kneeling, planting flowers | pink flowers, daylight | He spent two years planting thousands of flowers for a wife |
| 2 | 4.46-8.17 | 3.708 | ZOOM | pan/truck camera-right | 0.918 | -53.8/-3.1 | ECU | low | wife in dark glasses, wide-lens face | warm | who can't see a single one. She won't even leave the house |
| 3 | 8.67-16.04 | 7.375 | WHIP | pull-out | 0.319 | 48.4/-13.8 | EWS | high | cow barn, 60 cows in rows | barn interior, centre light | They milk 60 cows together. The plan, retire and finally travel the country together. |
| 4 | 16.08-23.21 | 7.125 | CUT | pull-out | 0.864 | 13.9/-0.3 | CU | eye | wife, eyes wide (going blind) | warm | Then at 52, diabetes attacks her eyes. One week later, she's completely blind. |
| 5 | 23.58-26.54 | 2.958 | WHIP | push-in | 1.631 | -28.0/-5.1 | MS | high | farmer at table with map | blue interior | She stops going out. She just |
| 6 | 27.00-30.29 | 3.292 | WHIP | pull-out | 0.772 | -39.6/11.9 | WS | eye | wife alone on sofa | dark blue room | alone in the dark. And he feels |
| 7 | 30.67-33.67 | 3.0 | WHIP | push-in | 1.601 | -37.5/4.2 | MCU | eye | farmer noticing | barn wall, orange | helpless. Then he notices something. |
| 8 | 33.83-36.08 | 2.25 | WHIP | push-in | 5.022 | -119.6/-5.5 | WS | eye | couple walking past house | dusk | People walking by keeps stopping |
| 9 | 36.17-42.29 | 6.125 | CUT | push-in | 1.353 | 91.1/12.1 | INS | top | flower bed by house steps, top-down | dirt yard | to look at one small patch of pink flowers by the house. And they smell sweet. Really sweet. |
| 10 | 42.54-45.79 | 3.25 | WHIP | push-in | 1.4 | -20.8/11.8 | MCU | eye | farmer hand to chin, wife in window behind | depth staging | She can't see flowers, but she can smell them. And if enough |
| 11 | 45.92-47.42 | 1.5 | WHIP | pan/truck camera-right | 1.024 | -27.4/21.2 | MS | back | over farmer's head, visitors arriving | pastel | people come to look, |
| 12 | 47.54-53.83 | 6.292 | WHIP | pull-out | 0.189 | -82.2/3.9 | WS | eye | farmhouse in landscape | daylight, cypress trees | she'll never be alone again. If she can't go to the world, he'll bring the world to her. |
| 13 | 53.88-56.25 | 2.375 | CUT | push-in | 7.509 | 15.5/5.9 | WS | high | barn, cows led out | dusk, long shadows | He sells all 60 cows. The cows don't |
| 14 | 56.54-57.88 | 1.333 | WHIP | push-in | 1.191 | 7.5/-0.1 | MS | eye | cow framed in doorway | sunset | get a vote. He chops |
| 15 | 58.33-60.58 | 2.25 | WHIP | push-in | 1.733 | 45.3/-17.4 | WS | low | farmer under tree planting | sunset | down the trees with his own hands, and he plants |
| 16 | 60.67-62.50 | 1.833 | WHIP | pull-out | 0.4 | -128.3/-6.9 | MCU | eye | farmer holding flower | pink dusk | every day |
| 17 | 62.54-62.71 | 0.167 | MATCH | pull-out | 0.798 | -1.6/0.7 | WS | high | farmer planting in dark field | night mist |  |
| 18 | 62.75-63.33 | 0.583 | CUT | pull-out | 0.694 | -0.3/-15.6 | EWS | back | farmer from behind in ploughed field | sunset | for two years. |
| 19 | 63.58-63.79 | 0.208 | MATCH | push-in | 1.586 | -1.6/0.7 | MS | eye | farmer kneeling at night | night, blue |  |
| 20 | 63.83-72.29 | 8.458 | CUT | push-in | 2.257 | -6.5/-1.7 | EWS | high | farmhouse amid pink flower sea | daylight haze | Then spring comes. The whole farm turns pink. He walks her outside. She breathes in and stops. |
| 21 | 72.33-74.75 | 2.417 | CUT | push-in | 3.295 | -0.1/6.6 | MS | eye | wife and farmer, "what is that?" | barn door | What is that? Your garden. |
| 22 | 74.92-76.17 | 1.25 | WHIP | push-in | 1.503 | 9.9/-0.4 | ECU | eye | wife smiling in dark glasses | soft | And she smiles. |
| 23 | 76.38-81.04 | 4.667 | ZOOM | pull-out | 0.466 | 25.0/-2.8 | EWS | high | flower fields and farm buildings, visitors | daylight | Then the people come up to 7000 a day in spring. |
| 24 | 81.21-85.46 | 4.25 | ZOOM | push-in | 1.368 | -16.4/7.1 | MS | eye | wife walking garden with cane | pink fields | And she's out there every day, walking the chatting with strangers. |
| 25 | 85.54-88.25 | 2.708 | WHIP | push-in | 7.85 | 20.7/19.7 | CU | eye | farmer, single tear | pink | He couldn't fix her eyes, so he gave her |
| 26 | 88.42-91.12 | 2.708 | WHIP | pull-out | 0.196 | 156.7/-25.6 | MS | eye | couple walking path together | pink fields, sun haze | go outside. |
