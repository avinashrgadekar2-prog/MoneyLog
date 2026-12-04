# Video 17: The Smartest Man on Earth's Dumbest Mistake

Measured over all **2036 frames** (84.833 s at 24.0 fps, 1080x1920, video 2683 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 25 |
| Shots per minute | 17.68 |
| Transitions | 24 |
| In-shot motion events (fast moves that are not cuts) | 10 |
| Luma flashes | 1 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.242 | 2.285 | 0.458 | 0.833 | 2.75 | 6.292 | 9.75 |
| Transition length (frames) | 3.792 | 3.379 | 1.0 | 1.0 | 3.0 | 8.7 | 13.0 |

| shot length | shots |
|---|---|
| <1 s | 4 |
| 1-2 s | 7 |
| 2-3 s | 2 |
| 3-5 s | 6 |
| >=5 s | 6 |

| transition type | count | % |
|---|---|---|
| CUT | 8 | 33.3 |
| WHIP | 7 | 29.2 |
| FGWIPE | 4 | 16.7 |
| ZOOM | 4 | 16.7 |
| WIPE | 1 | 4.2 |

| whip/streak camera direction | count |
|---|---|
| right | 5 |
| left | 1 |
| down | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 2.32 | 2.738 | 0.003 | 0.308 | 1.234 | 5.777 | 21.334 |

| frames | % |
|---|---|
| Static (<0.3) | 9.3 |
| Slow (0.3-1.5) | 47.0 |
| Medium (1.5-4) | 26.0 |
| Fast (>=4) | 17.7 |
| Frames zooming in | 59.8 |
| Frames zooming out | 35.5 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 11 | 44.0 |
| pull-out | 9 | 36.0 |
| static camera, subject motion | 4 | 16.0 |
| pan/truck camera-right | 1 | 4.0 |

Shots with >=15% push-in: **11**; with >=15% pull-out: **9**. Frames where the camera is scaling in: 48.2%, scaling out: 24.9%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **17** (10 in, 7 out) = 12.02 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 7.882 | 4.269 | 3.0 | 3.0 | 8.0 | 13.6 | 17.0 |
| Crash zoom total scale (x) | 1.276 | 0.945 | 0.238 | 0.404 | 1.178 | 2.354 | 3.937 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 1.444 | 1.402 | 0.339 | 0.444 | 1.016 | 2.851 | 7.221 |
| Zoom speed per shot (|%/s|) | 30.788 | 49.77 | 0.0 | 2.08 | 13.6 | 74.98 | 246.1 |
| Camera roll (|deg| per frame) | 0.075 | 0.163 | 0.0 | 0.0 | 0.023 | 0.192 | 1.784 |
| Tracking inlier fraction | 0.748 | 0.269 | 0.0 | 0.334 | 0.85 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 97.758 | 24.838 | 0.0 | 68.345 | 97.108 | 131.739 | 175.609 |
| Contrast (luma SD) | 56.415 | 11.596 | 0.0 | 42.479 | 56.666 | 70.935 | 84.598 |
| Black point p1 | 8.404 | 12.967 | 0.0 | 1.0 | 4.0 | 20.0 | 155.0 |
| p5 | 19.582 | 15.763 | 0.0 | 5.0 | 14.0 | 40.0 | 164.0 |
| Median p50 | 90.907 | 36.091 | 0.0 | 49.0 | 79.0 | 140.0 | 182.0 |
| p95 | 192.005 | 28.486 | 0.0 | 154.0 | 198.0 | 223.0 | 235.0 |
| White point p99 | 213.561 | 23.793 | 0.0 | 181.0 | 218.0 | 236.0 | 245.0 |
| Dynamic range p99-p1 | 205.157 | 28.255 | 0.0 | 170.0 | 214.0 | 234.0 | 241.0 |
| % pixels in shadow (<50) | 26.764 | 16.163 | 0.0 | 8.573 | 22.672 | 50.175 | 100.0 |
| % pixels in highlight (>200) | 6.928 | 7.15 | 0.0 | 0.161 | 4.157 | 17.711 | 34.441 |
| % crushed (<8) | 2.886 | 3.57 | 0.0 | 0.306 | 2.057 | 6.092 | 100.0 |
| % clipped (>248) | 0.015 | 0.055 | 0.0 | 0.0 | 0.0 | 0.025 | 0.441 |
| Vignette (corner/centre luma) | 0.875 | 0.554 | 0.0 | 0.453 | 0.752 | 1.395 | 4.086 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 3.9 |
| Bright frames (mean luma >160) | 0.4 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top | 24.3 |
| top-right | 20.4 |
| bottom | 15.0 |
| right | 14.1 |
| bottom-right | 11.4 |
| bottom-left | 8.0 |
| top-left | 4.3 |
| left | 2.5 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #111217 | 14.03 | 5.5 | 1.1 | -2.3 |
| #252C45 | 13.54 | 18.5 | 5.9 | -16.4 |
| #264482 | 13.5 | 30.2 | 11.2 | -37.6 |
| #564851 | 12.17 | 32.3 | 8.9 | -2.8 |
| #E49E78 | 11.43 | 71.0 | 22.4 | 30.9 |
| #9B7377 | 9.34 | 52.7 | 16.1 | 4.6 |
| #EBCEBF | 8.53 | 85.0 | 9.0 | 11.5 |
| #6B79A8 | 8.03 | 51.7 | 7.5 | -26.3 |
| #AAA4BD | 6.06 | 69.0 | 7.3 | -11.0 |
| #BD5935 | 3.38 | 49.9 | 38.1 | 39.2 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 25.67 |
| 030-060 | 5.45 |
| 060-090 | 0.7 |
| 090-120 | 0.53 |
| 120-150 | 1.11 |
| 150-180 | 0.74 |
| 180-210 | 3.02 |
| 210-240 | 37.52 |
| 240-270 | 5.71 |
| 270-300 | 1.39 |
| 300-330 | 1.69 |
| 330-360 | 7.48 |
| neutral(<40 sat) | 9.02 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 117.494 | 24.698 | 0.0 | 85.759 | 115.193 | 153.502 | 183.827 |
| Colourfulness (Hasler-Susstrunk) | 66.134 | 15.467 | 0.0 | 46.72 | 67.87 | 83.38 | 117.77 |
| Neutral pixels % | 8.497 | 7.696 | 0.03 | 0.885 | 6.24 | 19.83 | 100.0 |
| Warmth R-B | 4.963 | 34.648 | -100.198 | -37.014 | 2.922 | 46.679 | 136.2 |
| Lab a* (green- / magenta+) | 10.488 | 3.841 | 0.0 | 6.347 | 9.987 | 15.103 | 25.482 |
| Lab b* (blue- / yellow+) | -2.924 | 11.978 | -40.487 | -17.906 | -3.469 | 12.258 | 45.938 |
| Shadow tint a* | 5.274 | 4.365 | -7.11 | 1.191 | 4.434 | 10.639 | 27.122 |
| Shadow tint b* | -10.86 | 10.938 | -43.783 | -27.306 | -9.584 | 1.071 | 19.987 |
| Highlight tint a* | 13.057 | 6.935 | -3.656 | 4.782 | 13.034 | 22.771 | 33.038 |
| Highlight tint b* | 19.426 | 14.317 | -24.271 | 4.891 | 16.506 | 35.217 | 79.184 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.767 | 2.157 | 0.021 | 0.856 | 2.21 | 5.163 | 13.293 |
| Sharpness (Laplacian var @270w) | 1600.606 | 1040.882 | 0.0 | 571.707 | 1411.65 | 2754.708 | 6153.466 |
| Centre/background sharpness ratio | 103.938 | 269.919 | 0.0 | 1.247 | 10.599 | 219.921 | 2046.244 |
| Visual weight x (0 left, 1 right) | 0.504 | 0.075 | 0.021 | 0.417 | 0.506 | 0.596 | 0.821 |
| Visual weight y (0 top, 1 bottom) | 0.459 | 0.084 | 0.063 | 0.348 | 0.467 | 0.557 | 0.983 |
| Mirror symmetry (-1..1) | 0.417 | 0.263 | -0.525 | 0.069 | 0.442 | 0.759 | 0.971 |

Frames with visual weight in the centre third horizontally: **94.7%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.5 |
| Loudness range (LU) | 3.6 |
| True peak (dBFS) | -0.6 |
| RMS mean / p10 / p90 (dBFS) | -20.22 / -30.68 / -12.46 |
| Silences >=150 ms below -40 dBFS | 1 (0.209 s) |
| Sound onsets per second | 4.864 |
| Strong onsets (top 5%) per second | 1.189 |
| Tempo estimate (BPM) | 110.0 |
| Spectral centroid (Hz) | 2361.5 |
| Verified transitions within 2 frames of a sound onset | 54.2% (chance 69.9%) |
| Verified transitions within 2 frames of a strong onset | 16.7% (chance 19.7%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 2.05 |
| bass_60_250 | 51.15 |
| low_mid_250_500 | 21.85 |
| mid_500_2k | 17.97 |
| upper_mid_2k_4k | 1.84 |
| presence_4k_6k | 1.47 |
| air_6k_11k | 3.65 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 90 |
| Words | 201 |
| Words per minute | 144.3 |
| Words per caption (mean) | 2.23 |
| Caption on-screen time mean / median (s) | 0.854 / 0.875 |
| Gap between captions (median s) | 0.083 |
| Runtime covered by captions | 90.6% |
| First caption at (s) | 0.083 |
| Sentences | 35 |
| Words per sentence (mean) | 5.74 |
| Questions / exclamations | 1 / 0 |
| Numerals | 2 |
| Caption height (px at 1080 wide, median) | 70.0 |
| Caption centre (x%, y% of frame) | 49.95 / 80.4 |
| Mean OCR confidence | 94.9 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 13 |
| 2 | 48 |
| 3 | 24 |
| 4 | 5 |
| 5 | 0 |
| 6 | 0 |

### Full script

> One of the smartest men on earth, is about to lose a fortune over one dumb decision. His math still sends rockets to space today. His name? Isaac Newton. And right now, he can't stop staring stock he already sold. He doubled his money. Smart move. But the price won't stop climbing. The stock is the South Sea Company. Everyone in London is buying. Lords, shopkeepers. Even the King himself. Every day, someone he knows gets rich. He can't stand watching everyone else win. So he buys back in at double the price he sold for. And this time he goes big. A huge part of his life savings. At 77 years old. Now he's part of the madness for a few weeks. It feels perfect. Then it cracks. People realize the company barely makes any money. No ships full of treasure. Just big promises. The price falls. Then it falls faster. People run through the streets begging anyone to buy their shares. Nobody will. Thousands of families lose everything. And Newton loses 20,000 pounds. That's millions of dollars in today's money. Newton is crushed. He sighs. I can. Calculate the motion of the stars, but not the madness of people.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-8.5 | 2 | 176.8 | 2.805 | 103.8 | 122.2 | -19.51 |
| 2 | 8.5-17.0 | 2 | 120.2 | 2.467 | 88.6 | 129.3 | -19.83 |
| 3 | 17.0-25.4 | 4 | 155.6 | 3.14 | 103.6 | 102.5 | -21.37 |
| 4 | 25.4-33.9 | 2 | 120.2 | 2.873 | 103.5 | 117.2 | -19.9 |
| 5 | 33.9-42.4 | 3 | 176.8 | 3.236 | 102.0 | 104.5 | -20.86 |
| 6 | 42.4-50.9 | 1 | 141.5 | 2.288 | 105.5 | 109.0 | -20.71 |
| 7 | 50.9-59.4 | 4 | 134.4 | 1.941 | 94.7 | 123.5 | -20.63 |
| 8 | 59.4-67.9 | 1 | 141.5 | 2.631 | 82.4 | 126.6 | -18.38 |
| 9 | 67.9-76.3 | 4 | 120.2 | 3.074 | 102.5 | 117.0 | -20.07 |
| 10 | 76.3-84.8 | 2 | 134.4 | 2.34 | 90.9 | 123.2 | -20.9 |

**First 3 seconds:** 1 shot(s), 13 words, mean motion 2.606. First sentence: "One of the smartest men on earth, is about to lose a fortune over one dumb decision." (first full stop at 6.25 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-6.17 | 6.167 | START | pull-out | 0.454 | 29.7/17.3 | MS | eye | scientist (white wig) handing money bag | window grid, warm | One of the smartest men on earth, is about to lose a fortune over one dumb decision. |
| 2 | 6.62-9.67 | 3.042 | ZOOM | pull-out | 0.642 | 3.8/7.9 | WS | low | rocket on launch pad | night, smoke | sends rockets to space today. |
| 3 | 10.00-16.38 | 6.375 | ZOOM | push-in | 1.565 | -23.0/1.3 | MS | back | scientist from behind | office, window light | Isaac Newton. And right now, he can't stop staring stock he already sold. |
| 4 | 16.50-19.00 | 2.5 | WHIP | static camera, subject motion | 0.951 | -1.9/2.1 | MS | eye | scientist with money bags | window, backlit | his money. Smart move. |
| 5 | 19.04-20.88 | 1.833 | CUT | push-in | 1.283 | -41.9/15.9 | INS | eye | share price board 640/510/420/350 | blue board | But the price won't stop climbing. |
| 6 | 21.00-24.17 | 3.167 | WHIP | push-in | 1.557 | 13.9/4.5 | MS | eye | scientist holding apple | window light | The stock is the South Sea Company. Everyone |
| 7 | 24.21-24.67 | 0.458 | FGWIPE | pull-out | 0.438 | 4.0/3.8 | WS | eye | crowd queuing in street | London street, sun |  |
| 8 | 24.83-28.88 | 4.042 | WHIP | push-in | 7.221 | -101.3/13.2 | MS | eye | shopkeeper (tricorn) with money bag | street | is buying. Lords, shopkeepers. Even the King himself. |
| 9 | 29.04-30.50 | 1.458 | WHIP | push-in | 1.281 | -6.2/-0.9 | MS | eye | king with charter, glow | gold light | Every day, |
| 10 | 30.54-36.04 | 5.5 | FGWIPE | push-in | 3.112 | -48.7/6.7 | MCU | eye | scientist holding apple | window | someone he knows gets rich. He can't stand watching everyone else win. So he buys |
| 11 | 36.08-39.33 | 3.25 | CUT | pan/truck camera-right | 1.073 | -82.8/29.2 | MS | eye | scientist seated | window, silhouettes | back in at double the price he sold for. |
| 12 | 39.46-40.29 | 0.833 | WHIP | push-in | 1.383 | 12.2/5.0 | MS | eye | scientist at desk, fist | window |  |
| 13 | 40.50-46.88 | 6.375 | WHIP | push-in | 1.274 | 15.0/8.2 | MS | eye | scientist with money bags, coins | backlit | A huge part of his life savings. At 77 years old. Now he's |
| 14 | 47.08-52.08 | 5.0 | ZOOM | pull-out | 0.52 | 12.5/28.3 | MS | eye | scientist, coins | window | part of the madness for a few weeks. It feels perfect. Then it cracks. |
| 15 | 52.12-53.88 | 1.75 | CUT | push-in | 2.876 | 1.9/0.9 | INS | eye | price board 1000, crash line | blue board | People realize |
| 16 | 54.42-57.17 | 2.75 | ZOOM | pull-out | 0.868 | 2.0/-1.6 | MS | eye | three investors with ledger | board | barely makes any money. No ships full of treasure. |
| 17 | 57.42-59.17 | 1.75 | FGWIPE | pull-out | 0.6 | 19.1/2.9 | WS | eye | sailing ship at harbour | city, daylight | Just big promises. |
| 18 | 59.21-64.08 | 4.875 | CUT | push-in | 1.958 | -23.8/-28.5 | MS | back | man at board, price falls | blue board | The price falls. Then it falls faster. People run through the streets |
| 19 | 64.46-68.92 | 4.458 | FGWIPE | pull-out | 0.563 | 10.5/-6.8 | MS | eye | ruined man in street | alley | begging anyone to buy their shares. Nobody will. Thousands of families |
| 20 | 68.96-69.62 | 0.667 | CUT | static camera, subject motion | 0.926 | -2.3/-1.8 | MS | eye | man in tricorn at door | brick, lamp | lose everything. |
| 21 | 69.83-71.75 | 1.917 | WHIP | pull-out | 0.339 | -23.6/-13.9 | WS | high | street, people walking | dusk | And Newton loses |
| 22 | 71.79-72.62 | 0.833 | CUT | push-in | 2.813 | -8.4/-26.6 | INS | eye | candles, "20,000 pounds" | candlelight | 20,000 pounds. |
| 23 | 72.67-82.42 | 9.75 | CUT | pull-out | 0.384 | 51.7/46.3 | MCU | eye | scientist face in hands | dark | That's millions of dollars in today's money. Newton is crushed. He sighs. I can. Calculate the motion of the stars, but not the madness |
| 24 | 82.46-83.75 | 1.292 | CUT | static camera, subject motion | 0.999 | -0.1/-9.4 | MS | low | space shuttle launching | night sky | of people. |
| 25 | 83.83-84.83 | 1.0 | WIPE | static camera, subject motion | 1.016 | -0.2/1.2 | WS | eye | shuttle above Earth | space |  |
