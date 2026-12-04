# Video 16: Why Millions Cheer A Real Killer

Measured over all **2533 frames** (105.542 s at 24.0 fps, 480x854, video 872 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 25 |
| Shots per minute | 14.21 |
| Transitions | 24 |
| In-shot motion events (fast moves that are not cuts) | 13 |
| Luma flashes | 1 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 4.09 | 2.686 | 0.292 | 0.6 | 3.833 | 8.117 | 9.875 |
| Transition length (frames) | 3.292 | 2.965 | 1.0 | 1.0 | 3.0 | 7.0 | 13.0 |

| shot length | shots |
|---|---|
| <1 s | 4 |
| 1-2 s | 1 |
| 2-3 s | 7 |
| 3-5 s | 4 |
| >=5 s | 9 |

| transition type | count | % |
|---|---|---|
| CUT | 10 | 41.7 |
| MATCH | 4 | 16.7 |
| ZOOM | 4 | 16.7 |
| WHIP | 3 | 12.5 |
| WIPE | 2 | 8.3 |
| DISSOLVE | 1 | 4.2 |

| whip/streak camera direction | count |
|---|---|
| up | 2 |
| down | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.525 | 3.681 | 0.01 | 0.479 | 2.024 | 9.231 | 21.345 |

| frames | % |
|---|---|
| Static (<0.3) | 4.5 |
| Slow (0.3-1.5) | 35.0 |
| Medium (1.5-4) | 30.7 |
| Fast (>=4) | 29.8 |
| Frames zooming in | 63.2 |
| Frames zooming out | 33.4 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 12 | 48.0 |
| pull-out | 9 | 36.0 |
| static camera, subject motion | 2 | 8.0 |
| pan/truck camera-left | 1 | 4.0 |
| static / subtle drift | 1 | 4.0 |

Shots with >=15% push-in: **12**; with >=15% pull-out: **9**. Frames where the camera is scaling in: 55.3%, scaling out: 32.6%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **50** (28 in, 22 out) = 28.42 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 9.12 | 4.236 | 3.0 | 3.9 | 9.0 | 15.0 | 24.0 |
| Crash zoom total scale (x) | 1.811 | 1.878 | 0.102 | 0.208 | 1.188 | 3.939 | 9.934 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 6.516 | 22.073 | 0.101 | 0.264 | 1.115 | 6.201 | 113.98 |
| Zoom speed per shot (|%/s|) | 27.7 | 25.129 | 1.7 | 5.76 | 26.8 | 43.48 | 125.4 |
| Camera roll (|deg| per frame) | 0.05 | 0.15 | 0.0 | 0.0 | 0.006 | 0.115 | 2.119 |
| Tracking inlier fraction | 0.614 | 0.289 | 0.0 | 0.186 | 0.635 | 0.982 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 102.254 | 31.15 | 30.189 | 61.919 | 105.879 | 140.817 | 178.803 |
| Contrast (luma SD) | 50.906 | 10.539 | 15.523 | 38.103 | 50.799 | 63.469 | 92.646 |
| Black point p1 | 11.325 | 13.332 | 0.0 | 1.0 | 6.0 | 29.0 | 105.0 |
| p5 | 28.208 | 21.449 | 0.0 | 2.0 | 25.0 | 56.0 | 144.0 |
| Median p50 | 99.709 | 41.948 | 10.0 | 45.0 | 98.0 | 159.0 | 187.0 |
| p95 | 182.825 | 30.225 | 56.0 | 140.0 | 188.0 | 214.0 | 237.0 |
| White point p99 | 202.874 | 23.377 | 70.0 | 170.0 | 205.0 | 228.0 | 250.0 |
| Dynamic range p99-p1 | 191.549 | 22.735 | 66.0 | 162.0 | 194.0 | 218.0 | 240.0 |
| % pixels in shadow (<50) | 23.085 | 20.715 | 0.381 | 3.423 | 14.042 | 55.731 | 92.986 |
| % pixels in highlight (>200) | 4.427 | 6.152 | 0.0 | 0.029 | 1.816 | 12.552 | 42.052 |
| % crushed (<8) | 3.474 | 5.776 | 0.0 | 0.113 | 1.245 | 9.689 | 49.587 |
| % clipped (>248) | 0.023 | 0.119 | 0.0 | 0.0 | 0.0 | 0.012 | 1.589 |
| Vignette (corner/centre luma) | 0.878 | 0.548 | 0.128 | 0.308 | 0.832 | 1.321 | 4.368 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 8.6 |
| Bright frames (mean luma >160) | 1.6 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top | 31.4 |
| bottom | 17.6 |
| top-right | 16.0 |
| bottom-right | 11.4 |
| top-left | 11.0 |
| left | 4.4 |
| right | 4.3 |
| bottom-left | 3.9 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #2D283A | 14.2 | 17.3 | 7.1 | -10.7 |
| #110C13 | 11.44 | 4.2 | 3.3 | -2.2 |
| #96AED2 | 11.3 | 70.6 | 0.9 | -20.1 |
| #344678 | 10.99 | 30.6 | 9.7 | -30.8 |
| #5E3E37 | 9.98 | 29.9 | 13.8 | 10.4 |
| #D7955B | 9.75 | 67.3 | 19.0 | 40.9 |
| #E7C3B1 | 9.02 | 81.7 | 10.5 | 14.2 |
| #A15E47 | 8.22 | 47.1 | 25.1 | 25.4 |
| #646F93 | 7.83 | 47.3 | 6.0 | -20.8 |
| #CE8890 | 7.26 | 64.1 | 28.7 | 7.0 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 26.65 |
| 030-060 | 7.74 |
| 060-090 | 0.4 |
| 090-120 | 0.24 |
| 120-150 | 0.81 |
| 150-180 | 0.62 |
| 180-210 | 1.98 |
| 210-240 | 33.48 |
| 240-270 | 4.12 |
| 270-300 | 2.02 |
| 300-330 | 3.37 |
| 330-360 | 10.71 |
| neutral(<40 sat) | 7.85 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 117.965 | 22.717 | 56.389 | 90.908 | 116.48 | 147.792 | 199.015 |
| Colourfulness (Hasler-Susstrunk) | 68.749 | 14.919 | 25.7 | 50.652 | 68.03 | 88.298 | 107.02 |
| Neutral pixels % | 7.493 | 7.125 | 0.01 | 0.68 | 5.37 | 18.222 | 48.46 |
| Warmth R-B | 13.968 | 28.983 | -67.023 | -20.597 | 11.61 | 51.746 | 113.51 |
| Lab a* (green- / magenta+) | 10.997 | 4.665 | -3.019 | 5.364 | 10.666 | 17.242 | 33.394 |
| Lab b* (blue- / yellow+) | 0.784 | 9.868 | -23.783 | -12.331 | 0.078 | 13.643 | 33.723 |
| Shadow tint a* | 6.758 | 3.635 | -6.976 | 2.649 | 6.836 | 11.027 | 15.241 |
| Shadow tint b* | -6.727 | 10.602 | -38.883 | -21.885 | -4.798 | 6.233 | 17.039 |
| Highlight tint a* | 11.638 | 7.113 | -5.463 | 2.829 | 11.253 | 22.633 | 43.196 |
| Highlight tint b* | 18.343 | 18.557 | -22.897 | -5.822 | 15.731 | 44.492 | 72.26 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.741 | 1.63 | 0.227 | 0.947 | 2.419 | 4.779 | 9.61 |
| Sharpness (Laplacian var @270w) | 1633.174 | 1110.393 | 14.943 | 476.312 | 1254.201 | 3244.508 | 6541.461 |
| Centre/background sharpness ratio | 669.934 | 1734.792 | 0.162 | 1.928 | 20.541 | 2271.643 | 14363.649 |
| Visual weight x (0 left, 1 right) | 0.493 | 0.047 | 0.281 | 0.437 | 0.498 | 0.539 | 0.728 |
| Visual weight y (0 top, 1 bottom) | 0.499 | 0.066 | 0.276 | 0.416 | 0.495 | 0.589 | 0.711 |
| Mirror symmetry (-1..1) | 0.434 | 0.268 | -0.333 | 0.054 | 0.459 | 0.746 | 0.958 |

Frames with visual weight in the centre third horizontally: **99.0%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -15.9 |
| Loudness range (LU) | 3.6 |
| True peak (dBFS) | -0.1 |
| RMS mean / p10 / p90 (dBFS) | -19.3 / -29.27 / -11.66 |
| Silences >=150 ms below -40 dBFS | 0 (0 s) |
| Sound onsets per second | 5.038 |
| Strong onsets (top 5%) per second | 1.089 |
| Tempo estimate (BPM) | 110.0 |
| Spectral centroid (Hz) | 2285.7 |
| Verified transitions within 2 frames of a sound onset | 66.7% (chance 71.1%) |
| Verified transitions within 2 frames of a strong onset | 8.3% (chance 17.1%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 2.57 |
| bass_60_250 | 47.48 |
| low_mid_250_500 | 24.93 |
| mid_500_2k | 18.7 |
| upper_mid_2k_4k | 2.23 |
| presence_4k_6k | 1.14 |
| air_6k_11k | 2.88 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 126 |
| Words | 284 |
| Words per minute | 161.9 |
| Words per caption (mean) | 2.25 |
| Caption on-screen time mean / median (s) | 0.718 / 0.667 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 85.7% |
| First caption at (s) | 0.083 |
| Sentences | 43 |
| Words per sentence (mean) | 6.6 |
| Questions / exclamations | 0 / 0 |
| Numerals | 1 |
| Caption height (px at 1080 wide, median) | 65.0 |
| Caption centre (x%, y% of frame) | 49.9 / 80.1 |
| Mean OCR confidence | 94.2 |
| Captions under 75% OCR confidence | 2 |

| words on screen at once | captions |
|---|---|
| 1 | 12 |
| 2 | 76 |
| 3 | 32 |
| 4 | 6 |
| 5 | 0 |
| 6 | 0 |

### Full script

> Six men ride up to the farm and shoot a man dead. His eight year old son watches it happen. An old neighbor puts a revolver in the boy's hands. May an old man's curse rest on you if you don't avenge your father. The boy is scared and furious. His dad's only crime. Speaking out against slavery. The gun is so heavy. He needs both hands. But he practices every day for years. At 15, he walks info an army fort. The soldiers laugh. Go home kid. He outshoot every one of them. The Colonel calls him Pistol Pete. Now he goes hunting. Two of the killers are hiding ina cabin. The kid rides up slowly. One of them runs out to the porch and grabs a rifle. Too slow. Kid shoots first. The second one reaches for his gun and the kid drops him too. Two down, four to go. He rides for days to find the third one, but someone shot him the night before. For cheating at poker, the kid goes to the funeral anyway, just make sure. Three down. Next are two brothers. He calls them outside. Both draw at once. Both drop five down, one left. The last one runs far out west. Years later, the kid walks into his saloon. The killer laughs with gunmen at his side. You came all this way to die, kid. Five shots. Three men hit the floor. The kid 1s bleeding, but he's still standing. All six are dead. Years later, a college makes the old gunfighter its mascot. Today, millions cheer for Pistol Pete at Oklahoma State games. Almost none. No. Those guns were bought to bury his father's killers.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-10.6 | 2 | 187.6 | 4.069 | 83.2 | 108.6 | -18.67 |
| 2 | 10.6-21.1 | 3 | 142.1 | 3.18 | 117.5 | 92.0 | -19.17 |
| 3 | 21.1-31.7 | 5 | 147.8 | 3.865 | 118.9 | 110.7 | -19.47 |
| 4 | 31.7-42.2 | 1 | 159.2 | 3.99 | 105.7 | 131.2 | -20.09 |
| 5 | 42.2-52.8 | 2 | 181.9 | 4.052 | 76.2 | 128.6 | -18.85 |
| 6 | 52.8-63.3 | 3 | 193.3 | 4.081 | 85.4 | 133.5 | -18.77 |
| 7 | 63.3-73.9 | 3 | 136.4 | 3.777 | 139.9 | 107.7 | -20.25 |
| 8 | 73.9-84.4 | 2 | 176.2 | 3.443 | 89.8 | 121.9 | -18.03 |
| 9 | 84.4-95.0 | 2 | 153.5 | 3.298 | 98.9 | 109.3 | -21.02 |
| 10 | 95.0-105.5 | 2 | 136.4 | 4.221 | 106.9 | 136.0 | -18.58 |

**First 3 seconds:** 1 shot(s), 12 words, mean motion 4.556. First sentence: "Six men ride up to the farm and shoot a man dead." (first full stop at 3.667 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-9.88 | 9.875 | START | push-in | 113.98 | -37.4/14.6 | MS | eye | boy hands to face, watching | dark barn doorway | Six men ride up to the farm and shoot a man dead. His eight year old son watches it happen. An old neighbor puts a revolver in the boy's hands. |
| 2 | 10.08-12.96 | 2.875 | ZOOM | push-in | 1.978 | 15.7/6.2 | CU | low | dying father (hat, overalls) | sunset | May an old man's curse rest on you if you don't |
| 3 | 13.08-13.96 | 0.875 | CUT | pull-out | 0.593 | 29.0/-6.2 | WS | high | father lying shot, killer walking off | ranch yard, dusk | avenge |
| 4 | 14.08-17.04 | 2.958 | CUT | push-in | 2.577 | -3.7/4.8 | MS | low | boy holding revolver toward camera | barn | The boy is scared and furious. |
| 5 | 17.08-21.00 | 3.917 | CUT | pull-out | 0.607 | -2.3/-1.7 | WS | eye | crowd at outdoor trial, man on stand | town, day | His dad's only crime. Speaking out against slavery. |
| 6 | 21.54-26.12 | 4.583 | ZOOM | pull-out | 0.236 | -5.1/-19.4 | MS | eye | boy gripping pistol in both hands | sunset | The gun is so heavy. He needs both hands. But he practices every day |
| 7 | 26.17-26.58 | 0.417 | MATCH | pan/truck camera-left | 1.033 | 20.7/3.6 | WS | eye | young man shooting bottles | night |  |
| 8 | 26.62-26.92 | 0.292 | MATCH | static camera, subject motion | 1.016 | -0.8/4.6 | WS | eye | man practising shooting at fence | prairie, day |  |
| 9 | 26.96-27.25 | 0.292 | MATCH | static camera, subject motion | 0.995 | -1.5/5.0 | WS | eye | man shooting at dusk | prairie, dusk | for years. |
| 10 | 27.29-36.08 | 8.792 | MATCH | push-in | 1.333 | -14.6/17.6 | MS | eye | man among soldiers in gateway | fort, moon | At 15, he walks info an army fort. The soldiers laugh. Go home kid. He outshoot every one of them. |
| 11 | 36.12-42.79 | 6.667 | CUT | push-in | 3.667 | -19.3/8.5 | CU | low | grown man, cold stare, hat | blue sky | The Colonel calls him Pistol Pete. Now he goes hunting. Two of the killers are hiding ina cabin. The kid |
| 12 | 42.92-48.83 | 5.917 | CUT | push-in | 5.167 | -3.0/65.6 | MS | low | outlaw with rifle | cabin, orange | rides up slowly. One of them runs out to the porch and grabs a rifle. Too slow. |
| 13 | 49.17-53.00 | 3.833 | WIPE | pull-out | 0.146 | -26.7/42.4 | WS | eye | man in doorway, body on floor | cabin, backlit | The second one reaches for his gun and the kid drops him too. |
| 14 | 53.04-54.92 | 1.875 | CUT | static / subtle drift | 1.115 | -0.6/-0.6 | MS | low | man holding smoking pistol | forest | Two down, |
| 15 | 54.96-57.33 | 2.375 | CUT | push-in | 6.891 | -12.9/34.2 | WS | eye | man riding horse | sunset prairie | four to go. He rides for days |
| 16 | 57.62-63.21 | 5.583 | ZOOM | pull-out | 0.101 | -55.0/23.9 | MS | eye | figure slumped over | orange interior | the third one, but someone shot him the night before. For cheating at poker, the kid goes to the funeral |
| 17 | 63.33-68.67 | 5.333 | WHIP | push-in | 1.525 | -111.2/20.2 | WS | back | man in street, "three down" | western town | anyway, just make sure. Three down. Next are two brothers. He calls them |
| 18 | 68.71-71.50 | 2.792 | CUT | pull-out | 0.736 | 7.5/-7.6 | WS | eye | two men outside saloon | western street | outside. Both draw at once. Both drop |
| 19 | 71.79-73.96 | 2.167 | WHIP | push-in | 2.112 | -7.5/9.6 | MCU | low | man in blue shirt | sky | five down, one left. |
| 20 | 74.00-76.62 | 2.625 | CUT | pull-out | 0.305 | -100.6/-19.5 | MS | eye | last outlaw fleeing on horse | sunset | The last one runs far out west. |
| 21 | 76.75-84.79 | 8.042 | DISSOLVE | push-in | 11.239 | 0.7/-16.7 | MS | eye | killer laughing at poker table | saloon, chandelier | Years later, the kid walks into his saloon. The killer laughs with gunmen at his side. You came all this way to die, kid. |
| 22 | 85.00-91.00 | 6.0 | ZOOM | push-in | 1.799 | 112.4/5.2 | MS | eye | man in long coat, smoke | saloon | Five shots. Three men hit the floor. The kid 1s bleeding, but he's still standing. |
| 23 | 91.04-94.96 | 3.917 | CUT | push-in | 2.78 | -10.1/23.5 | MS | eye | man shaking hands with rich man | street, years later | All six are dead. Years later, a college makes the old gunfighter |
| 24 | 95.17-97.25 | 2.083 | WIPE | pull-out | 0.567 | -11.0/-0.0 | MS | low | cartoon cowboy mascot, pistols up | stadium floodlights | its mascot. Today, millions |
| 25 | 97.38-105.54 | 8.167 | WHIP | pull-out | 0.395 | -119.9/7.2 | MS | eye | mascot, pistols forward | stadium night | cheer for Pistol Pete at Oklahoma State games. Almost none. No. Those guns were bought to bury his father's killers. |
