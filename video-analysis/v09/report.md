# Video 9: How A Whole Town Got Away With Murder

Measured over all **2445 frames** (101.875 s at 24.0 fps, 1080x1920, video 3628 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 29 |
| Shots per minute | 17.08 |
| Transitions | 28 |
| In-shot motion events (fast moves that are not cuts) | 11 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.345 | 2.423 | 0.667 | 1.117 | 2.542 | 6.808 | 10.708 |
| Transition length (frames) | 4.179 | 3.402 | 1.0 | 1.0 | 3.0 | 9.6 | 11.0 |

| shot length | shots |
|---|---|
| <1 s | 2 |
| 1-2 s | 9 |
| 2-3 s | 7 |
| 3-5 s | 4 |
| >=5 s | 7 |

| transition type | count | % |
|---|---|---|
| WHIP | 14 | 50.0 |
| CUT | 12 | 42.9 |
| ZOOM | 2 | 7.1 |

| whip/streak camera direction | count |
|---|---|
| right | 5 |
| left | 5 |
| up | 2 |
| down | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.056 | 3.655 | 0.004 | 0.313 | 1.385 | 8.356 | 19.903 |

| frames | % |
|---|---|
| Static (<0.3) | 9.1 |
| Slow (0.3-1.5) | 42.5 |
| Medium (1.5-4) | 20.9 |
| Fast (>=4) | 27.4 |
| Frames zooming in | 60.9 |
| Frames zooming out | 32.1 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 17 | 58.6 |
| pull-out | 7 | 24.1 |
| pan/truck camera-right | 4 | 13.8 |
| static camera, subject motion | 1 | 3.4 |

Shots with >=15% push-in: **17**; with >=15% pull-out: **7**. Frames where the camera is scaling in: 49.1%, scaling out: 26.5%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **35** (18 in, 17 out) = 20.61 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 9.771 | 5.667 | 3.0 | 3.0 | 9.0 | 18.0 | 24.0 |
| Crash zoom total scale (x) | 2.923 | 5.679 | 0.154 | 0.253 | 1.135 | 5.576 | 28.888 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 2.916 | 5.015 | 0.094 | 0.537 | 1.226 | 7.432 | 25.142 |
| Zoom speed per shot (|%/s|) | 37.531 | 54.522 | 0.4 | 3.18 | 13.0 | 99.58 | 222.8 |
| Camera roll (|deg| per frame) | 0.041 | 0.097 | 0.0 | 0.0 | 0.01 | 0.111 | 2.189 |
| Tracking inlier fraction | 0.682 | 0.302 | 0.0 | 0.21 | 0.762 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 106.715 | 27.681 | 24.795 | 69.895 | 107.424 | 142.672 | 189.227 |
| Contrast (luma SD) | 49.699 | 9.318 | 19.964 | 37.878 | 50.305 | 61.342 | 73.533 |
| Black point p1 | 16.675 | 11.503 | 0.0 | 3.0 | 14.0 | 32.0 | 73.0 |
| p5 | 33.08 | 17.774 | 1.0 | 9.0 | 33.0 | 55.0 | 101.0 |
| Median p50 | 106.742 | 38.873 | 9.0 | 59.0 | 105.0 | 163.0 | 189.0 |
| p95 | 185.351 | 25.02 | 69.0 | 150.0 | 190.0 | 210.0 | 252.0 |
| White point p99 | 205.537 | 21.783 | 72.0 | 184.0 | 207.0 | 229.0 | 252.0 |
| Dynamic range p99-p1 | 188.862 | 23.188 | 70.0 | 167.0 | 188.0 | 218.0 | 237.0 |
| % pixels in shadow (<50) | 18.043 | 15.5 | 0.0 | 3.332 | 11.647 | 43.983 | 86.554 |
| % pixels in highlight (>200) | 4.045 | 5.653 | 0.0 | 0.314 | 2.199 | 10.08 | 46.039 |
| % crushed (<8) | 1.618 | 4.018 | 0.0 | 0.072 | 0.438 | 3.238 | 48.934 |
| % clipped (>248) | 0.013 | 0.284 | 0.0 | 0.0 | 0.0 | 0.002 | 13.341 |
| Vignette (corner/centre luma) | 0.889 | 0.383 | 0.111 | 0.391 | 0.899 | 1.413 | 2.258 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 6.5 |
| Bright frames (mean luma >160) | 2.5 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom | 26.8 |
| top | 18.9 |
| right | 18.7 |
| bottom-left | 11.5 |
| top-right | 6.6 |
| top-left | 6.5 |
| bottom-right | 5.6 |
| left | 5.2 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #96ABCF | 12.91 | 69.8 | 1.4 | -20.9 |
| #374F85 | 12.59 | 34.3 | 8.3 | -32.4 |
| #17171E | 12.17 | 7.9 | 2.7 | -4.8 |
| #DE8274 | 11.7 | 64.0 | 34.1 | 23.9 |
| #5E3830 | 10.54 | 27.8 | 16.7 | 12.9 |
| #283253 | 10.18 | 21.6 | 6.6 | -20.3 |
| #945D4C | 9.37 | 45.3 | 21.1 | 20.0 |
| #7F7190 | 9.07 | 50.1 | 12.5 | -14.9 |
| #E6BFB7 | 7.18 | 80.5 | 13.9 | 9.1 |
| #DBAD5F | 4.28 | 73.6 | 8.5 | 46.1 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 26.58 |
| 030-060 | 7.83 |
| 060-090 | 0.44 |
| 090-120 | 0.57 |
| 120-150 | 0.61 |
| 150-180 | 0.54 |
| 180-210 | 3.27 |
| 210-240 | 33.96 |
| 240-270 | 4.32 |
| 270-300 | 1.93 |
| 300-330 | 3.55 |
| 330-360 | 10.53 |
| neutral(<40 sat) | 5.86 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 120.369 | 19.833 | 66.917 | 98.035 | 118.724 | 146.827 | 210.122 |
| Colourfulness (Hasler-Susstrunk) | 74.177 | 16.768 | 30.81 | 53.14 | 74.31 | 93.484 | 121.27 |
| Neutral pixels % | 6.281 | 6.747 | 0.03 | 1.37 | 4.11 | 14.718 | 59.34 |
| Warmth R-B | 11.092 | 31.293 | -78.298 | -35.934 | 17.522 | 48.452 | 89.707 |
| Lab a* (green- / magenta+) | 12.717 | 4.84 | -0.468 | 6.244 | 12.763 | 18.488 | 33.015 |
| Lab b* (blue- / yellow+) | -1.177 | 10.271 | -30.33 | -15.99 | 0.453 | 11.277 | 28.502 |
| Shadow tint a* | 7.546 | 3.989 | -9.213 | 3.388 | 7.04 | 11.416 | 28.067 |
| Shadow tint b* | -9.058 | 9.559 | -35.586 | -21.761 | -7.379 | 2.176 | 19.823 |
| Highlight tint a* | 11.616 | 6.555 | -6.733 | 2.37 | 11.135 | 21.111 | 36.161 |
| Highlight tint b* | 17.3 | 19.298 | -21.728 | -4.198 | 17.402 | 39.485 | 78.124 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 3.394 | 2.13 | 0.109 | 1.168 | 2.867 | 6.068 | 10.863 |
| Sharpness (Laplacian var @270w) | 1694.633 | 951.105 | 3.996 | 639.112 | 1547.553 | 2986.95 | 4751.924 |
| Centre/background sharpness ratio | 121.785 | 347.935 | 0.012 | 1.406 | 14.609 | 266.47 | 3084.138 |
| Visual weight x (0 left, 1 right) | 0.508 | 0.042 | 0.235 | 0.463 | 0.502 | 0.559 | 0.806 |
| Visual weight y (0 top, 1 bottom) | 0.475 | 0.07 | 0.15 | 0.383 | 0.473 | 0.567 | 0.808 |
| Mirror symmetry (-1..1) | 0.375 | 0.249 | -0.432 | 0.052 | 0.369 | 0.712 | 0.879 |

Frames with visual weight in the centre third horizontally: **99.5%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.2 |
| Loudness range (LU) | 3.1 |
| True peak (dBFS) | -0.7 |
| RMS mean / p10 / p90 (dBFS) | -20.1 / -31.03 / -12.25 |
| Silences >=150 ms below -40 dBFS | 1 (0.417 s) |
| Sound onsets per second | 4.964 |
| Strong onsets (top 5%) per second | 1.236 |
| Tempo estimate (BPM) | 126.0 |
| Spectral centroid (Hz) | 2229.9 |
| Verified transitions within 2 frames of a sound onset | 53.6% (chance 69.9%) |
| Verified transitions within 2 frames of a strong onset | 25.0% (chance 19.7%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 1.8 |
| bass_60_250 | 48.2 |
| low_mid_250_500 | 25.92 |
| mid_500_2k | 17.22 |
| upper_mid_2k_4k | 2.03 |
| presence_4k_6k | 1.38 |
| air_6k_11k | 3.45 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 111 |
| Words | 259 |
| Words per minute | 154.1 |
| Words per caption (mean) | 2.33 |
| Caption on-screen time mean / median (s) | 0.789 / 0.75 |
| Gap between captions (median s) | 0.083 |
| Runtime covered by captions | 86.0% |
| First caption at (s) | 0.083 |
| Sentences | 37 |
| Words per sentence (mean) | 7.0 |
| Questions / exclamations | 4 / 0 |
| Numerals | 4 |
| Caption height (px at 1080 wide, median) | 67.0 |
| Caption centre (x%, y% of frame) | 50.0 / 81.7 |
| Mean OCR confidence | 95.2 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 10 |
| 2 | 62 |
| 3 | 31 |
| 4 | 8 |
| 5 | 0 |
| 6 | 0 |

### Full script

> He shoots a 70 year old grocer in the neck over some candy. The old man survives, but the whole town knows the shooter will walk free again because he's the town bully. He steals cattle. He shoots a family's dogs. He burns down a family's house. And if you're a witness, he parks outside your house and just sits there. So witnesses get too scared to talk. He's been charged 21 times. Convicted? Never. This time, a jury finally says guilty. But he walks right out on bail and straight into the town bar with a rifle, swearing he'll finish the job. The grocer is terrified. The town is furious. And the court? It delays his hearing again. So one morning, the townspeople meet at the Legion Hall to figure out how to protect themselves. Then word comes in. He's at the bar right now. The sheriff's advice? Maybe start a neighborhood watch. Then the sheriff gets in his car and drives out of town. So the whole meeting walks over to the bar. It's morning and the place is suddenly packed. Nobody says a word. He finishes his drink and climbs into his red pickup with his young wife. He lights a cigarette. Shots from at least two guns right out of the crowd. He slumps over the wheel. His wife stumbles out. Covered in blood. Nobody calls an ambulance. 46 people are standing right there on the street. So the police ask. Who fired? Nobody talks. 45 years later, not one person has ever been charged.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-10.2 | 6 | 164.9 | 3.739 | 111.9 | 115.8 | -19.99 |
| 2 | 10.2-20.4 | 4 | 170.8 | 2.396 | 90.4 | 131.1 | -19.77 |
| 3 | 20.4-30.6 | 3 | 129.6 | 3.851 | 100.4 | 132.5 | -20.32 |
| 4 | 30.6-40.8 | 2 | 164.9 | 4.659 | 108.4 | 108.3 | -17.98 |
| 5 | 40.8-50.9 | 3 | 170.8 | 3.81 | 92.0 | 130.0 | -19.76 |
| 6 | 50.9-61.1 | 3 | 147.2 | 3.811 | 107.8 | 127.2 | -20.75 |
| 7 | 61.1-71.3 | 2 | 176.7 | 3.69 | 106.0 | 109.1 | -19.45 |
| 8 | 71.3-81.5 | 1 | 159.0 | 3.327 | 108.0 | 112.0 | -20.39 |
| 9 | 81.5-91.7 | 2 | 159.0 | 3.138 | 111.2 | 129.2 | -19.67 |
| 10 | 91.7-101.9 | 3 | 82.5 | 2.593 | 131.0 | 108.4 | -22.68 |

**First 3 seconds:** 2 shot(s), 10 words, mean motion 4.745. First sentence: "He shoots a 70 year old grocer in the neck over some candy." (first full stop at 4.458 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-0.88 | 0.875 | START | push-in | 1.409 | 95.9/0.3 | MS | eye | bully (mullet, plaid) aiming rifle | sunset, pickup truck | He shoots a 70 year |
| 2 | 1.04-3.12 | 2.083 | WHIP | push-in | 1.256 | 1.4/4.3 | CU | low | old grocer clutching bleeding neck | warm | old grocer in the neck |
| 3 | 3.29-4.42 | 1.125 | WHIP | push-in | 1.593 | 261.6/6.5 | MS | eye | bully holding candy jar | sunset | over some candy. |
| 4 | 4.75-6.71 | 1.958 | ZOOM | pull-out | 0.232 | -10.5/12.6 | MS | eye | bully in store, grocer at counter | shop interior | The old man survives, but the whole |
| 5 | 6.79-8.08 | 1.292 | WHIP | pan/truck camera-right | 0.89 | -106.3/0.4 | WS | eye | townsfolk gathered on street | bright day | town knows the shooter |
| 6 | 8.33-12.46 | 4.125 | WHIP | push-in | 6.926 | 0.7/24.2 | MS | low | bully walking with rifle | street, telegraph pole | will walk free again because he's the town bully. |
| 7 | 12.62-13.88 | 1.25 | WHIP | pan/truck camera-right | 0.917 | -86.2/-0.7 | WS | eye | bully on hill, stolen cattle | night, moon | He shoots |
| 8 | 13.96-15.42 | 1.458 | CUT | pan/truck camera-right | 1.047 | -31.1/-0.2 | WS | eye | farmhouse, dogs, family | night porch light | a family's dogs. |
| 9 | 15.54-18.04 | 2.5 | WHIP | push-in | 1.434 | -27.6/-1.1 | WS | eye | house burning | night fire | He burns down a family's house. And if you're |
| 10 | 18.08-20.67 | 2.583 | CUT | push-in | 1.209 | 0.0/0.2 | CU | eye | woman terrified | plaid wallpaper | a witness, he parks outside your house |
| 11 | 20.71-23.92 | 3.208 | CUT | push-in | 25.142 | -8.5/19.5 | WS | eye | red pickup parked under streetlight | night | and just sits there. So witnesses get too scared |
| 12 | 24.38-25.46 | 1.083 | ZOOM | pull-out | 0.576 | -9.0/-2.8 | MS | eye | young woman at witness stand | courtroom | He's been charged |
| 13 | 25.50-33.08 | 7.583 | CUT | push-in | 4.878 | -223.0/31.1 | MS | eye | bully grinning, papers | courtroom | 21 times. Convicted? Never. This time, a jury finally says guilty. But he walks |
| 14 | 33.12-39.54 | 6.417 | CUT | push-in | 1.375 | 78.2/12.2 | MS | eye | bully in doorway with rifle | bar doorway | right out on bail and straight into the town bar with a rifle, swearing he'll finish the job. The grocer |
| 15 | 39.67-41.58 | 1.917 | WHIP | push-in | 9.454 | 146.5/62.0 | MS | eye | grocer peeking through door | dark doorway | is terrified. The town is |
| 16 | 41.88-43.71 | 1.833 | WHIP | push-in | 3.112 | -5.2/25.2 | WS | eye | furious crowd in front of courthouse | daylight | furious. And the court? |
| 17 | 43.75-46.42 | 2.667 | CUT | push-in | 12.101 | 0.1/6.2 | MS | eye | judge at bench | courtroom | It delays his hearing again. So one morning, |
| 18 | 46.46-51.88 | 5.417 | CUT | pull-out | 0.598 | -155.1/-4.6 | WS | eye | town meeting in Legion Hall | hall, daylight | the townspeople meet at the Legion Hall to figure out how to protect themselves. Then word |
| 19 | 52.25-54.79 | 2.542 | WHIP | push-in | 1.226 | -0.1/1.4 | MS | eye | bearded man in overalls entering | exit sign | comes in. He's at the bar |
| 20 | 55.25-56.50 | 1.25 | WHIP | pan/truck camera-right | 1.004 | -20.7/-2.3 | MS | back | man in overalls facing hall | hall | The sheriff's |
| 21 | 56.67-63.38 | 6.708 | WHIP | pull-out | 0.38 | -190.0/-13.6 | MS | eye | sheriff (moustache, hat) | office | advice? Maybe start a neighborhood watch. Then the sheriff gets in his car and drives out of town. So the whole |
| 22 | 63.67-65.79 | 2.125 | WHIP | pull-out | 0.826 | 15.0/-3.6 | WS | eye | men walking along brick wall | daylight | meeting walks over to the bar. It's morning |
| 23 | 65.83-76.54 | 10.708 | CUT | push-in | 1.153 | 10.4/2.5 | MS | low | bully drinking | bar, backlit | and the place is suddenly packed. Nobody says a word. He finishes his drink and climbs into his red pickup with his young wife. He lights a cigarette. |
| 24 | 76.62-83.83 | 7.208 | CUT | push-in | 1.242 | -14.1/-4.2 | EWS | high | crowd surrounds red pickup | town street | Shots from at least two guns right out of the crowd. He slumps over the wheel. His wife stumbles out. |
| 25 | 83.88-88.54 | 4.667 | CUT | push-in | 1.239 | -9.1/10.8 | MS | eye | wife with blood on hands | truck | Covered in blood. Nobody calls an ambulance. 46 people are standing |
| 26 | 88.88-91.75 | 2.875 | WHIP | pull-out | 0.786 | -22.5/-5.5 | EWS | top | crowd ringed round red pickup | town street | right there on the street. So the police ask. |
| 27 | 92.21-95.75 | 3.542 | WHIP | push-in | 1.547 | 35.0/1.3 | MCU | eye | sheriff asking "who fired?" | street | Who fired? Nobody talks. |
| 28 | 95.83-96.50 | 0.667 | CUT | static camera, subject motion | 0.911 | 5.2/-1.0 | CU | eye | farmer in hat, silent | - |  |
| 29 | 96.54-101.88 | 5.333 | CUT | pull-out | 0.094 | -2.3/-26.5 | WS | eye | townsfolk standing together | street, daylight | 45 years later, not one person has ever been charged. |
