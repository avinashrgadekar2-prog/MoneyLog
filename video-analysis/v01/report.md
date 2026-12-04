# Video 1: He Built The Monster That Killed Him

Measured over all **1833 frames** (76.375 s at 24.0 fps, 1080x1920, video 3666 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 26 |
| Shots per minute | 20.43 |
| Transitions | 25 |
| In-shot motion events (fast moves that are not cuts) | 10 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 2.75 | 1.799 | 0.208 | 0.792 | 2.312 | 5.021 | 7.792 |
| Transition length (frames) | 4.68 | 3.608 | 1.0 | 1.0 | 4.0 | 10.6 | 12.0 |

| shot length | shots |
|---|---|
| <1 s | 4 |
| 1-2 s | 7 |
| 2-3 s | 4 |
| 3-5 s | 8 |
| >=5 s | 3 |

| transition type | count | % |
|---|---|---|
| CUT | 9 | 36.0 |
| WHIP | 9 | 36.0 |
| STREAK | 2 | 8.0 |
| ZOOM | 2 | 8.0 |
| FGWIPE | 1 | 4.0 |
| MORPH | 1 | 4.0 |
| WIPE | 1 | 4.0 |

| whip/streak camera direction | count |
|---|---|
| down | 3 |
| left | 3 |
| right | 4 |
| up | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 2.643 | 3.355 | 0.002 | 0.216 | 1.295 | 6.978 | 22.396 |

| frames | % |
|---|---|
| Static (<0.3) | 14.0 |
| Slow (0.3-1.5) | 40.2 |
| Medium (1.5-4) | 24.5 |
| Fast (>=4) | 21.4 |
| Frames zooming in | 53.1 |
| Frames zooming out | 38.3 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 12 | 46.2 |
| pull-out | 10 | 38.5 |
| tilt/crane camera-up | 2 | 7.7 |
| pan/truck camera-left | 1 | 3.8 |
| pan/truck camera-right | 1 | 3.8 |

Shots with >=15% push-in: **12**; with >=15% pull-out: **10**. Frames where the camera is scaling in: 40.4%, scaling out: 30.3%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **18** (10 in, 8 out) = 14.14 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 9.389 | 4.901 | 3.0 | 3.7 | 9.0 | 17.3 | 19.0 |
| Crash zoom total scale (x) | 2.861 | 3.472 | 0.078 | 0.404 | 1.276 | 7.646 | 12.661 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 2.191 | 2.568 | 0.097 | 0.202 | 1.081 | 5.026 | 11.584 |
| Zoom speed per shot (|%/s|) | 104.019 | 332.373 | 1.7 | 4.45 | 24.15 | 104.15 | 1756.0 |
| Camera roll (|deg| per frame) | 0.052 | 0.177 | 0.0 | 0.0 | 0.005 | 0.095 | 3.555 |
| Tracking inlier fraction | 0.672 | 0.321 | 0.0 | 0.164 | 0.774 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 114.723 | 29.455 | 40.715 | 61.132 | 120.958 | 151.402 | 164.604 |
| Contrast (luma SD) | 48.839 | 11.653 | 8.253 | 33.167 | 49.34 | 63.313 | 78.084 |
| Black point p1 | 8.826 | 8.737 | 0.0 | 2.0 | 8.0 | 15.0 | 119.0 |
| p5 | 29.372 | 24.62 | 0.0 | 5.0 | 19.0 | 68.0 | 130.0 |
| Median p50 | 117.996 | 40.145 | 18.0 | 56.0 | 116.0 | 171.0 | 187.0 |
| p95 | 180.567 | 27.095 | 57.0 | 149.0 | 187.0 | 207.8 | 225.0 |
| White point p99 | 193.301 | 18.27 | 100.0 | 173.0 | 193.0 | 211.0 | 234.0 |
| Dynamic range p99-p1 | 184.474 | 21.618 | 17.0 | 161.0 | 185.0 | 207.0 | 232.0 |
| % pixels in shadow (<50) | 15.874 | 15.997 | 0.0 | 2.812 | 8.871 | 44.08 | 72.577 |
| % pixels in highlight (>200) | 2.169 | 4.421 | 0.0 | 0.006 | 0.258 | 11.488 | 18.848 |
| % crushed (<8) | 3.712 | 6.151 | 0.0 | 0.25 | 0.997 | 9.624 | 30.129 |
| % clipped (>248) | 0.005 | 0.025 | 0.0 | 0.0 | 0.0 | 0.004 | 0.281 |
| Vignette (corner/centre luma) | 0.986 | 0.409 | 0.281 | 0.608 | 0.931 | 1.301 | 3.789 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 8.8 |
| Bright frames (mean luma >160) | 1.9 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom | 35.8 |
| bottom-left | 16.3 |
| right | 15.4 |
| bottom-right | 13.5 |
| top-right | 8.6 |
| top | 6.0 |
| left | 3.8 |
| top-left | 0.5 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #4A6FB7 | 20.4 | 47.8 | 9.1 | -42.0 |
| #ED8D87 | 14.98 | 68.9 | 36.1 | 19.4 |
| #111018 | 14.34 | 5.5 | 2.7 | -5.0 |
| #ECBE59 | 9.25 | 79.3 | 6.2 | 56.5 |
| #30427C | 8.58 | 29.6 | 12.3 | -34.1 |
| #C06746 | 7.4 | 53.6 | 33.2 | 34.2 |
| #BFABC6 | 6.99 | 72.9 | 12.5 | -10.7 |
| #7F504A | 6.8 | 39.5 | 19.9 | 12.7 |
| #4B2F2B | 6.45 | 23.1 | 12.1 | 8.7 |
| #C9953E | 4.83 | 65.4 | 11.6 | 52.5 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 23.14 |
| 030-060 | 17.53 |
| 060-090 | 0.25 |
| 090-120 | 0.34 |
| 120-150 | 2.66 |
| 150-180 | 0.82 |
| 180-210 | 1.3 |
| 210-240 | 30.68 |
| 240-270 | 3.22 |
| 270-300 | 3.97 |
| 300-330 | 1.36 |
| 330-360 | 9.78 |
| neutral(<40 sat) | 4.94 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 141.55 | 16.053 | 101.784 | 121.293 | 140.727 | 160.932 | 226.946 |
| Colourfulness (Hasler-Susstrunk) | 92.914 | 19.013 | 27.69 | 61.314 | 96.8 | 113.268 | 135.68 |
| Neutral pixels % | 5.183 | 5.931 | 0.0 | 0.4 | 1.67 | 14.29 | 23.59 |
| Warmth R-B | 24.568 | 48.95 | -117.086 | -44.426 | 27.187 | 93.347 | 124.873 |
| Lab a* (green- / magenta+) | 16.162 | 5.073 | 5.397 | 10.337 | 15.591 | 23.031 | 34.506 |
| Lab b* (blue- / yellow+) | 2.96 | 17.605 | -45.099 | -19.419 | 2.71 | 27.466 | 43.213 |
| Shadow tint a* | 5.426 | 4.185 | -6.781 | -0.936 | 6.079 | 10.03 | 23.513 |
| Shadow tint b* | -4.159 | 9.747 | -37.947 | -19.818 | -2.952 | 6.59 | 29.382 |
| Highlight tint a* | 17.427 | 9.901 | -4.366 | 3.341 | 17.386 | 30.568 | 39.197 |
| Highlight tint b* | 22.853 | 19.259 | -21.134 | -4.632 | 22.933 | 47.684 | 79.046 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 3.7 | 3.107 | 0.034 | 0.755 | 2.913 | 7.254 | 19.593 |
| Sharpness (Laplacian var @270w) | 2514.788 | 2066.936 | 13.047 | 664.893 | 1638.869 | 6248.098 | 8583.678 |
| Centre/background sharpness ratio | 121.305 | 454.656 | 0.002 | 0.713 | 7.038 | 260.566 | 4773.665 |
| Visual weight x (0 left, 1 right) | 0.499 | 0.051 | 0.044 | 0.457 | 0.498 | 0.552 | 0.856 |
| Visual weight y (0 top, 1 bottom) | 0.462 | 0.091 | 0.068 | 0.338 | 0.475 | 0.575 | 0.956 |
| Mirror symmetry (-1..1) | 0.331 | 0.261 | -0.509 | -0.009 | 0.356 | 0.635 | 0.946 |

Frames with visual weight in the centre third horizontally: **98.3%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.1 |
| Loudness range (LU) | 2.9 |
| True peak (dBFS) | -0.9 |
| RMS mean / p10 / p90 (dBFS) | -18.93 / -27.96 / -12.05 |
| Silences >=150 ms below -40 dBFS | 2 (0.542 s) |
| Sound onsets per second | 4.147 |
| Strong onsets (top 5%) per second | 1.531 |
| Tempo estimate (BPM) | 117.5 |
| Spectral centroid (Hz) | 2096.7 |
| Verified transitions within 2 frames of a sound onset | 56.0% (chance 62.6%) |
| Verified transitions within 2 frames of a strong onset | 12.0% (chance 24.1%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 1.85 |
| bass_60_250 | 49.64 |
| low_mid_250_500 | 25.52 |
| mid_500_2k | 17.91 |
| upper_mid_2k_4k | 1.56 |
| presence_4k_6k | 1.01 |
| air_6k_11k | 2.5 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 93 |
| Words | 216 |
| Words per minute | 170.4 |
| Words per caption (mean) | 2.32 |
| Caption on-screen time mean / median (s) | 0.705 / 0.625 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 85.9% |
| First caption at (s) | 0.125 |
| Sentences | 17 |
| Words per sentence (mean) | 12.71 |
| Questions / exclamations | 0 / 0 |
| Numerals | 1 |
| Caption height (px at 1080 wide, median) | 80.0 |
| Caption centre (x%, y% of frame) | 49.9 / 79.6 |
| Mean OCR confidence | 94.5 |
| Captions under 75% OCR confidence | 1 |

| words on screen at once | captions |
|---|---|
| 1 | 9 |
| 2 | 49 |
| 3 | 32 |
| 4 | 2 |
| 5 | 1 |
| 6 | 0 |

### Full script

> A wild horse charges at the young emperor, and a poor stable boy jumps in and stops it to thank him. The Emperor makes him his best friend, then his top adviser, then a noble, then head of the whole army. The Emperor even gives him his own girlfriend to marry. Not bad for a guy who used to clean up horse poop, but the stable boy always wants more. Only one man is in his way. The Emperor's uncle, who really runs the empire. So he tells the emperor your uncle is planning to kill you. Then he stabs the uncle to death right in front of him. Now the stable boy has more money and more soldiers than the Emperor, so the Emperor asks for some of his money back. The stable boy looks him in the eye "and and says no. Now the Emperor is scared, but it's too late. One night, while the emperor is passed out drunk, the stable boy's soldiers surround his bed. The emperor wakes up and sees his best friend at the door. Thank God you're here. But the stable boy doesn't move. He just watches as they kill him. The next day, he crowns himself Emperor and his family rules the Empire for the next 190 years.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-7.6 | 2 | 180.7 | 4.319 | 122.9 | 136.8 | -18.99 |
| 2 | 7.6-15.3 | 4 | 157.1 | 3.998 | 116.3 | 147.7 | -19.2 |
| 3 | 15.3-22.9 | 2 | 196.4 | 2.748 | 98.6 | 151.7 | -19.96 |
| 4 | 22.9-30.6 | 1 | 157.1 | 3.202 | 120.1 | 134.6 | -19.9 |
| 5 | 30.6-38.2 | 4 | 172.8 | 4.046 | 127.9 | 139.2 | -18.97 |
| 6 | 38.2-45.8 | 3 | 212.1 | 2.575 | 129.2 | 134.8 | -17.66 |
| 7 | 45.8-53.5 | 4 | 141.4 | 4.025 | 128.5 | 143.6 | -20.59 |
| 8 | 53.5-61.1 | 2 | 180.7 | 2.148 | 72.8 | 145.3 | -18.59 |
| 9 | 61.1-68.7 | 3 | 180.7 | 3.451 | 91.3 | 140.9 | -16.9 |
| 10 | 68.7-76.4 | 1 | 117.8 | 1.249 | 139.6 | 140.8 | -18.09 |

**First 3 seconds:** 2 shot(s), 11 words, mean motion 4.671. First sentence: "A wild horse charges at the young emperor, and a poor stable boy jumps in and stops it to thank him." (first full stop at 6.958 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-1.33 | 1.333 | START | push-in | 1.275 | -1.1/-0.9 | CU | eye | young emperor (crown, curls) screaming, mouth open | palace courtyard, cobalt sky, day | A wild horse charges at the |
| 2 | 1.71-9.50 | 7.792 | WHIP | pull-out | 0.797 | -47.5/-26.9 | WS | eye | stable boy hauling rearing horse by reins | courtyard colonnade, day | young emperor, and a poor stable boy jumps in and stops it to thank him. The Emperor makes him his best friend, |
| 3 | 9.71-9.92 | 0.208 | WHIP | pull-out | 0.812 | -42.0/4.6 | MS | back | stable boy from behind | blue palace wall |  |
| 4 | 9.96-11.17 | 1.208 | CUT | push-in | 1.16 | -0.9/-2.4 | MCU | eye | boy as adviser: fur collar, gold medallion | domed palace, day | top adviser, |
| 5 | 11.67-13.00 | 1.333 | MORPH | pull-out | 0.856 | -9.8/-6.3 | MS | low | boy as noble in blue robe, gold embroidery | court crowd behind | then a noble, then head |
| 6 | 13.25-19.04 | 5.792 | WIPE | push-in | 2.053 | -23.0/24.8 | MS | eye | 3-shot: emperor hand on boy, bride beside | throne room | of the whole army. The Emperor even gives him his own girlfriend to marry. Not bad for a guy |
| 7 | 19.08-22.08 | 3.0 | CUT | push-in | 11.584 | 18.8/57.1 | WS | eye | boy shovelling horse dung (flashback) | barn, warm top-light shafts | who used to clean up horse poop, but the stable |
| 8 | 22.12-26.83 | 4.708 | CUT | pull-out | 0.343 | -30.0/30.4 | MCU | eye | boy smirking foreground, uncle on throne deep background | gold throne room, depth staging | boy always wants more. Only one man is in his way. The Emperor's |
| 9 | 27.00-30.46 | 3.458 | WHIP | push-in | 3.939 | -15.2/-4.5 | MCU | low | uncle: grey beard, black robe, gold collar | dark blue interior | uncle, who really runs the empire. So he tells |
| 10 | 30.67-34.21 | 3.542 | WHIP | push-in | 3.289 | 6.6/5.7 | MS | eye | boy whispering into emperor's ear, goblet | gold wall | the emperor your uncle is planning to kill you. |
| 11 | 34.50-35.42 | 0.917 | WHIP | pan/truck camera-left | 1.047 | 19.5/-0.9 | MS | back | boy stabbing uncle, over-shoulder | colonnade |  |
| 12 | 35.58-38.08 | 2.5 | WHIP | pull-out | 0.804 | 67.8/9.4 | MS | eye | uncle collapsing in black robe | colonnade | the uncle to death right in front of him. Now |
| 13 | 38.12-40.12 | 2.0 | CUT | pull-out | 0.153 | 1.1/-9.6 | CU | eye | boy smiling, gold glitter bokeh behind | gold glitter | the stable boy has more money |
| 14 | 40.17-43.00 | 2.833 | CUT | push-in | 5.365 | -49.7/12.7 | EWS | top | throne room red carpet, tiny figures, gold flying | throne hall | and more soldiers than the Emperor, so the Emperor asks |
| 15 | 43.04-45.17 | 2.125 | CUT | tilt/crane camera-up | 1.108 | 3.1/39.1 | MS | eye | emperor laughing, offering hand | guards behind | for some of his money back. |
| 16 | 45.38-49.00 | 3.625 | WHIP | push-in | 3.641 | -1.6/0.6 | MCU | eye | boy before pile of gold, refuses | gold mound | boy looks him in the eye "and and says no. |
| 17 | 49.17-50.75 | 1.583 | WHIP | pull-out | 0.805 | -51.1/14.0 | CU | eye | emperor laughing, eyes shut | gold | Now the Emperor is scared, |
| 18 | 51.17-51.75 | 0.583 | ZOOM | push-in | 1.418 | 0.3/-0.1 | EWS | top | boy in centre ringed by guards | gold glitter edge | but it's |
| 19 | 51.96-52.62 | 0.667 | ZOOM | push-in | 7.017 | 4.9/-9.2 | INS | top | crown seen from above | - | too late. |
| 20 | 52.79-58.12 | 5.333 | CUT | pull-out | 0.132 | -64.8/-5.9 | MS | high | emperor sick in bed | dark blue bedroom | One night, while the emperor is passed out drunk, the stable boy's soldiers surround his bed. |
| 21 | 58.17-59.50 | 1.333 | CUT | pan/truck camera-right | 1.054 | -112.9/-1.1 | CU | eye | emperor lying, eyes wide | bed | The emperor |
| 22 | 59.71-61.50 | 1.792 | STREAK | push-in | 4.687 | 32.4/7.7 | WS | eye | boy in doorway, backlit | warm door light, dark room | and sees his best friend |
| 23 | 61.96-63.92 | 1.958 | STREAK | pull-out | 0.097 | 65.2/-30.3 | CU | eye | emperor crying, tears | bed | Thank God you're here. |
| 24 | 63.96-68.08 | 4.125 | FGWIPE | push-in | 2.331 | 41.5/14.7 | ECU | eye | boy in profile, cold stare | warm wall | But the stable boy doesn't move. He just watches as they kill him. |
| 25 | 68.12-71.17 | 3.042 | CUT | tilt/crane camera-up | 0.951 | -0.4/16.9 | MCU | eye | boy placing crown on own head | gold glow | The next day, he crowns himself Emperor |
| 26 | 71.67-76.38 | 4.708 | WHIP | pull-out | 0.251 | 17.2/-13.0 | EWS | eye | boy in red cape walking long hall | deep one-point perspective | family rules the Empire for the next 190 years. |
