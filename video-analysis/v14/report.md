# Video 14: The World's Youngest Soldier of WWII

Measured over all **2517 frames** (104.875 s at 24.0 fps, 1080x1920, video 3336 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 21 |
| Shots per minute | 12.01 |
| Transitions | 20 |
| In-shot motion events (fast moves that are not cuts) | 14 |
| Luma flashes | 1 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 4.903 | 3.436 | 0.417 | 1.25 | 3.375 | 10.125 | 11.125 |
| Transition length (frames) | 2.3 | 2.238 | 1.0 | 1.0 | 1.0 | 5.3 | 8.0 |

| shot length | shots |
|---|---|
| <1 s | 1 |
| 1-2 s | 4 |
| 2-3 s | 3 |
| 3-5 s | 5 |
| >=5 s | 8 |

| transition type | count | % |
|---|---|---|
| CUT | 12 | 60.0 |
| WHIP | 3 | 15.0 |
| FGWIPE | 2 | 10.0 |
| MATCH | 2 | 10.0 |
| MORPH | 1 | 5.0 |

| whip/streak camera direction | count |
|---|---|
| right | 1 |
| left | 1 |
| up | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.78 | 3.633 | 0.013 | 0.511 | 2.55 | 9.31 | 22.221 |

| frames | % |
|---|---|
| Static (<0.3) | 3.4 |
| Slow (0.3-1.5) | 32.1 |
| Medium (1.5-4) | 30.4 |
| Fast (>=4) | 34.1 |
| Frames zooming in | 45.6 |
| Frames zooming out | 49.3 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| pull-out | 9 | 42.9 |
| push-in | 8 | 38.1 |
| static camera, subject motion | 2 | 9.5 |
| pan/truck camera-right | 1 | 4.8 |
| static / subtle drift | 1 | 4.8 |

Shots with >=15% push-in: **8**; with >=15% pull-out: **9**. Frames where the camera is scaling in: 38.6%, scaling out: 42.1%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **42** (19 in, 23 out) = 24.03 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 10.024 | 6.292 | 3.0 | 3.0 | 10.0 | 18.7 | 26.0 |
| Crash zoom total scale (x) | 2.042 | 3.938 | 0.057 | 0.292 | 0.859 | 4.1 | 25.127 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 1.554 | 1.955 | 0.051 | 0.238 | 0.953 | 2.915 | 8.787 |
| Zoom speed per shot (|%/s|) | 27.852 | 31.021 | 1.1 | 3.1 | 23.5 | 59.7 | 142.5 |
| Camera roll (|deg| per frame) | 0.064 | 0.197 | 0.0 | 0.0 | 0.008 | 0.152 | 2.445 |
| Tracking inlier fraction | 0.592 | 0.288 | 0.0 | 0.183 | 0.606 | 0.98 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 100.287 | 28.807 | 9.088 | 62.703 | 102.733 | 136.925 | 194.026 |
| Contrast (luma SD) | 47.152 | 10.438 | 10.988 | 33.604 | 47.615 | 60.81 | 75.721 |
| Black point p1 | 17.696 | 11.953 | 0.0 | 5.0 | 16.0 | 31.0 | 121.0 |
| p5 | 35.794 | 15.77 | 1.0 | 17.0 | 33.0 | 58.0 | 137.0 |
| Median p50 | 95.341 | 35.523 | 4.0 | 51.0 | 93.0 | 150.0 | 207.0 |
| p95 | 181.289 | 37.481 | 27.0 | 123.0 | 187.0 | 227.0 | 247.0 |
| White point p99 | 203.945 | 26.859 | 45.0 | 171.0 | 206.0 | 236.0 | 251.0 |
| Dynamic range p99-p1 | 186.249 | 25.644 | 13.0 | 157.0 | 189.0 | 216.0 | 241.0 |
| % pixels in shadow (<50) | 20.972 | 18.844 | 0.0 | 2.927 | 15.628 | 47.171 | 99.123 |
| % pixels in highlight (>200) | 5.385 | 6.901 | 0.0 | 0.024 | 2.211 | 16.861 | 60.137 |
| % crushed (<8) | 0.669 | 3.312 | 0.0 | 0.009 | 0.292 | 1.235 | 86.363 |
| % clipped (>248) | 0.031 | 0.221 | 0.0 | 0.0 | 0.0 | 0.0 | 2.492 |
| Vignette (corner/centre luma) | 0.958 | 0.315 | 0.12 | 0.604 | 0.956 | 1.356 | 2.458 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 8.2 |
| Bright frames (mean luma >160) | 0.4 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top | 37.7 |
| top-left | 20.1 |
| left | 13.8 |
| right | 8.1 |
| top-right | 7.6 |
| bottom | 6.0 |
| bottom-left | 3.5 |
| bottom-right | 3.3 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #443D3D | 14.86 | 26.9 | 3.3 | 1.6 |
| #292B3A | 13.64 | 18.2 | 3.1 | -9.3 |
| #695742 | 13.02 | 38.3 | 4.7 | 15.6 |
| #7F7388 | 9.62 | 50.4 | 9.1 | -9.5 |
| #D9A97C | 9.47 | 72.8 | 12.4 | 30.5 |
| #A49CAC | 8.73 | 65.7 | 6.7 | -6.4 |
| #14151D | 8.56 | 7.4 | 2.2 | -5.1 |
| #A2805D | 7.69 | 56.4 | 8.3 | 24.9 |
| #DCD3BF | 7.58 | 84.7 | 0.4 | 11.4 |
| #4C5A7B | 6.83 | 38.8 | 3.2 | -19.6 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 13.81 |
| 030-060 | 25.76 |
| 060-090 | 1.11 |
| 090-120 | 0.25 |
| 120-150 | 0.29 |
| 150-180 | 1.0 |
| 180-210 | 5.67 |
| 210-240 | 19.3 |
| 240-270 | 6.26 |
| 270-300 | 1.77 |
| 300-330 | 2.19 |
| 330-360 | 7.93 |
| neutral(<40 sat) | 14.67 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 90.547 | 25.345 | 40.658 | 69.62 | 85.56 | 112.919 | 229.67 |
| Colourfulness (Hasler-Susstrunk) | 48.206 | 13.254 | 16.76 | 36.382 | 44.97 | 64.27 | 104.49 |
| Neutral pixels % | 14.746 | 12.585 | 0.0 | 1.424 | 12.42 | 32.298 | 71.9 |
| Warmth R-B | 16.236 | 23.597 | -64.086 | -14.057 | 19.46 | 45.55 | 82.087 |
| Lab a* (green- / magenta+) | 4.929 | 3.564 | -5.282 | 0.863 | 4.971 | 9.001 | 22.399 |
| Lab b* (blue- / yellow+) | 4.248 | 9.027 | -22.676 | -6.95 | 4.817 | 16.628 | 27.261 |
| Shadow tint a* | 2.342 | 2.74 | -4.948 | -1.509 | 2.601 | 5.603 | 16.045 |
| Shadow tint b* | -1.993 | 7.089 | -22.853 | -9.985 | -3.573 | 6.722 | 19.424 |
| Highlight tint a* | 8.262 | 7.643 | -9.978 | 0.151 | 5.985 | 18.76 | 35.198 |
| Highlight tint b* | 26.146 | 16.215 | -16.809 | 6.691 | 25.045 | 45.543 | 76.39 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.536 | 1.428 | 0.019 | 0.814 | 2.478 | 4.158 | 8.74 |
| Sharpness (Laplacian var @270w) | 933.35 | 574.148 | 2.121 | 365.494 | 781.883 | 1711.374 | 3827.582 |
| Centre/background sharpness ratio | 274.267 | 1417.008 | 0.001 | 1.009 | 7.358 | 316.974 | 16640.652 |
| Visual weight x (0 left, 1 right) | 0.509 | 0.061 | 0.122 | 0.439 | 0.507 | 0.58 | 0.963 |
| Visual weight y (0 top, 1 bottom) | 0.454 | 0.082 | 0.045 | 0.342 | 0.454 | 0.567 | 0.71 |
| Mirror symmetry (-1..1) | 0.347 | 0.307 | -0.428 | -0.117 | 0.372 | 0.727 | 0.907 |

Frames with visual weight in the centre third horizontally: **98.2%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.5 |
| Loudness range (LU) | 4.5 |
| True peak (dBFS) | -1.2 |
| RMS mean / p10 / p90 (dBFS) | -19.77 / -28.98 / -12.37 |
| Silences >=150 ms below -40 dBFS | 1 (0.708 s) |
| Sound onsets per second | 4.659 |
| Strong onsets (top 5%) per second | 1.181 |
| Tempo estimate (BPM) | 126.0 |
| Spectral centroid (Hz) | 2116.2 |
| Verified transitions within 2 frames of a sound onset | 65.0% (chance 66.2%) |
| Verified transitions within 2 frames of a strong onset | 5.0% (chance 19.1%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 5.02 |
| bass_60_250 | 51.6 |
| low_mid_250_500 | 22.25 |
| mid_500_2k | 15.33 |
| upper_mid_2k_4k | 1.74 |
| presence_4k_6k | 1.15 |
| air_6k_11k | 2.87 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 110 |
| Words | 288 |
| Words per minute | 168.0 |
| Words per caption (mean) | 2.62 |
| Caption on-screen time mean / median (s) | 0.815 / 0.792 |
| Gap between captions (median s) | 0.084 |
| Runtime covered by captions | 85.5% |
| First caption at (s) | 0.083 |
| Sentences | 30 |
| Words per sentence (mean) | 9.6 |
| Questions / exclamations | 0 / 0 |
| Numerals | 0 |
| Caption height (px at 1080 wide, median) | 72.5 |
| Caption centre (x%, y% of frame) | 50.0 / 80.3 |
| Mean OCR confidence | 94.2 |
| Captions under 75% OCR confidence | 2 |

| words on screen at once | captions |
|---|---|
| 1 | 6 |
| 2 | 44 |
| 3 | 48 |
| 4 | 10 |
| 5 | 2 |
| 6 | 0 |

### Full script

> The youngest soldier of World War Two, is only six years old. He's digging through a fallen bunker until his fingers bleed. Buried under the logs is the only family he has left. Months earlier, German soldiers storm his village. The boy watches in horror as they hang his big brother, then shoot his mother dead as she tries to save him. A neighbor pushes him out a window. Run into the forest as fast as you can. For weeks he hides there, starving, freezing, and covered in bug bites until soldiers find him. They wrap him in a horse blanket and carry him to their major. When they ask about his mom, he can't stop crying. The major should send him to an orphanage. Instead, he kneels down next to him. I've got nobody back home either, kid. So from now on, we're family. And this. Is your home. They sell him uniform with shiny officer straps. Every morning he salutes. He runs letters and bullets to the trenches and even catches two German spies hiding in a haystack. Three times the war almost kills him. He knew he drowns crossing a river. His car hits and German pilots spot his shiny straps and shoot him in the heel. Then a bomb hits the major's bunker and the roof falls in on top of him. Only the boy sees It. He digs until his fingers bleed, but the logs won't move. So he runs through the explosions for help. They pull the major out alive for saving his life. The boy gets the medal for Combat Merit. He's seven. He lost his whole family to the war and found a new one in the middle of it.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-10.5 | 2 | 171.6 | 3.591 | 66.1 | 93.2 | -19.01 |
| 2 | 10.5-21.0 | 3 | 148.7 | 3.702 | 120.6 | 83.4 | -19.5 |
| 3 | 21.0-31.5 | 2 | 177.4 | 4.93 | 94.9 | 102.0 | -18.89 |
| 4 | 31.5-42.0 | 2 | 200.2 | 4.339 | 88.9 | 90.6 | -21.16 |
| 5 | 42.0-52.4 | 1 | 143.0 | 3.081 | 102.1 | 73.6 | -21.69 |
| 6 | 52.4-62.9 | 3 | 131.6 | 4.157 | 95.8 | 86.8 | -18.74 |
| 7 | 62.9-73.4 | 1 | 154.5 | 3.561 | 131.2 | 93.7 | -18.39 |
| 8 | 73.4-83.9 | 1 | 194.5 | 3.376 | 102.8 | 95.5 | -17.11 |
| 9 | 83.9-94.4 | 6 | 165.9 | 4.309 | 81.9 | 99.8 | -18.26 |
| 10 | 94.4-104.9 | 0 | 160.2 | 3.513 | 118.4 | 87.0 | -24.56 |

**First 3 seconds:** 1 shot(s), 9 words, mean motion 3.461. First sentence: "The youngest soldier of World War Two, is only six years old." (first full stop at 4.292 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-8.12 | 8.125 | START | static camera, subject motion | 1.089 | -1.4/-4.2 | MS | high | 6-year-old in uniform digging logs | burning bunker | The youngest soldier of World War Two, is only six years old. He's digging through a fallen bunker until his fingers bleed. |
| 2 | 8.33-12.33 | 4.0 | WHIP | push-in | 2.601 | 2.5/0.7 | MS | eye | boy seen through hole, hand foreground | dark rubble | the logs is the only family he has left. Months earlier, |
| 3 | 12.67-16.04 | 3.375 | MORPH | pull-out | 0.299 | 7.9/-3.1 | WS | back | boy watching soldiers march into village | village, day | German soldiers storm his village. The boy watches |
| 4 | 16.08-17.67 | 1.583 | CUT | pull-out | 0.238 | 35.4/14.2 | CU | eye | boy horrified, mother's hand on shoulder | house interior | in horror as they hang |
| 5 | 17.71-27.83 | 10.125 | CUT | push-in | 4.395 | 14.4/27.7 | CU | eye | boy crying, hands on face | - | his big brother, then shoot his mother dead as she tries to save him. A neighbor pushes him out a window. Run into the forest as fast as you can. |
| 6 | 27.88-30.00 | 2.125 | CUT | pull-out | 0.3 | 7.7/-10.3 | MS | eye | boy hiding at tree base | forest | For weeks he hides there, starving, freezing, |
| 7 | 30.04-31.58 | 1.542 | MATCH | static camera, subject motion | 0.952 | -14.2/2.8 | WS | high | boy curled up at night | blue night forest | and covered |
| 8 | 31.62-38.08 | 6.458 | MATCH | push-in | 1.421 | -37.4/35.4 | MS | eye | soldiers wrapping boy in blanket | forest, dawn | in bug bites until soldiers find him. They wrap him in a horse blanket and carry him to their major. When they ask |
| 9 | 38.25-46.50 | 8.25 | FGWIPE | pull-out | 0.607 | -118.2/7.2 | MS | eye | major (moustache) | bunker, dusk | about his mom, he can't stop crying. The major should send him to an orphanage. Instead, he kneels down next to him. |
| 10 | 46.54-56.79 | 10.25 | CUT | push-in | 8.787 | -21.7/-17.2 | MS | eye | major kneeling to boy | forest light | I've got nobody back home either, kid. So from now on, we're family. And this. Is your home. They sell him uniform with shiny |
| 11 | 56.83-59.92 | 3.083 | CUT | pull-out | 0.265 | 80.6/39.8 | MS | eye | boy saluting in tiny uniform | bunker logs | officer straps. Every morning he salutes. |
| 12 | 60.00-62.75 | 2.75 | WHIP | pan/truck camera-right | 0.964 | -226.7/-14.6 | MS | eye | boy carrying ammo to trenches | trench | He runs letters and bullets to the trenches |
| 13 | 62.92-66.54 | 3.625 | WHIP | push-in | 1.218 | -262.5/22.9 | WS | eye | boy at haystack, spies | wheat field | and even catches two German spies hiding in a haystack. |
| 14 | 66.58-75.33 | 8.75 | CUT | pull-out | 0.102 | 191.9/34.3 | MS | eye | boy drowning underwater | river, bubbles | Three times the war almost kills him. He knew he drowns crossing a river. His car hits and German pilots spot his shiny |
| 15 | 75.38-84.38 | 9.0 | CUT | pull-out | 0.662 | 9.5/-6.6 | MS | eye | boy crawling, shoulder straps glint | dusk field | straps and shoot him in the heel. Then a bomb hits the major's bunker and the roof falls in on top of him. Only the boy sees It. |
| 16 | 84.42-84.83 | 0.417 | CUT | static / subtle drift | 0.953 | 1.8/-1.3 | CU | eye | boy watching bunker burn | fire behind | He digs |
| 17 | 84.88-87.42 | 2.542 | CUT | push-in | 1.873 | -0.8/5.4 | MS | high | boy digging logs, fingers bleed | bunker, fire | until his fingers bleed, but the logs |
| 18 | 87.75-89.00 | 1.25 | FGWIPE | pull-out | 0.296 | 8.3/-29.8 | WS | high | boy on collapsed bunker | logs | So he runs |
| 19 | 89.04-90.25 | 1.208 | CUT | push-in | 2.915 | 37.7/23.9 | MS | eye | boy running through explosions | fire | through the explosions |
| 20 | 90.29-93.67 | 3.375 | CUT | push-in | 2.646 | -83.7/19.5 | MS | eye | major pulled out alive | smoke | for help. They pull the major out alive for saving |
| 21 | 93.75-104.88 | 11.125 | CUT | pull-out | 0.051 | -29.6/1.2 | MS | eye | boy with medal among soldiers | forest, backlight | his life. The boy gets the medal for Combat Merit. He's seven. He lost his whole family to the war and found a new one in the middle of it. |
