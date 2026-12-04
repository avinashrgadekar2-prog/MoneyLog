# Video 2: He Burned Alive To Save 400 Strangers

Measured over all **2326 frames** (97.014 s at 23.976 fps, 1080x1920, video 3449 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 33 |
| Shots per minute | 20.41 |
| Transitions | 33 |
| In-shot motion events (fast moves that are not cuts) | 23 |
| Luma flashes | 2 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 2.781 | 1.893 | 0.083 | 1.076 | 2.419 | 5.28 | 8.717 |
| Transition length (frames) | 3.818 | 3.389 | 1.0 | 1.0 | 3.0 | 7.8 | 17.0 |

| shot length | shots |
|---|---|
| <1 s | 2 |
| 1-2 s | 11 |
| 2-3 s | 9 |
| 3-5 s | 7 |
| >=5 s | 4 |

| transition type | count | % |
|---|---|---|
| CUT | 12 | 36.4 |
| WHIP | 11 | 33.3 |
| FGWIPE | 4 | 12.1 |
| ZOOM | 3 | 9.1 |
| WIPE | 2 | 6.1 |
| FADE | 1 | 3.0 |

| whip/streak camera direction | count |
|---|---|
| left | 3 |
| right | 6 |
| up | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 4.598 | 4.247 | 0.015 | 0.677 | 3.167 | 10.871 | 23.854 |

| frames | % |
|---|---|
| Static (<0.3) | 1.9 |
| Slow (0.3-1.5) | 25.5 |
| Medium (1.5-4) | 31.1 |
| Fast (>=4) | 41.5 |
| Frames zooming in | 59.7 |
| Frames zooming out | 35.1 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 15 | 45.5 |
| pull-out | 13 | 39.4 |
| static camera, subject motion | 4 | 12.1 |
| pan/truck camera-left | 1 | 3.0 |

Shots with >=15% push-in: **15**; with >=15% pull-out: **13**. Frames where the camera is scaling in: 48.0%, scaling out: 35.5%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **37** (19 in, 18 out) = 22.88 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 8.514 | 5.801 | 3.0 | 3.0 | 7.0 | 16.4 | 28.0 |
| Crash zoom total scale (x) | 1.224 | 0.937 | 0.132 | 0.24 | 1.172 | 2.218 | 4.123 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 1.33 | 1.389 | 0.08 | 0.2 | 1.114 | 1.998 | 7.897 |
| Zoom speed per shot (|%/s|) | 29.136 | 19.83 | 1.3 | 5.88 | 26.5 | 56.78 | 74.5 |
| Camera roll (|deg| per frame) | 0.1 | 0.368 | 0.0 | 0.0 | 0.006 | 0.201 | 5.371 |
| Tracking inlier fraction | 0.565 | 0.31 | 0.0 | 0.125 | 0.58 | 0.979 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 96.523 | 27.217 | 0.0 | 63.284 | 100.225 | 130.835 | 211.178 |
| Contrast (luma SD) | 52.847 | 11.603 | 0.0 | 38.113 | 53.395 | 65.277 | 99.28 |
| Black point p1 | 10.204 | 9.117 | 0.0 | 0.0 | 10.0 | 19.0 | 138.0 |
| p5 | 21.21 | 15.385 | 0.0 | 0.0 | 20.0 | 40.0 | 159.0 |
| Median p50 | 94.081 | 37.426 | 0.0 | 51.0 | 91.0 | 148.0 | 227.0 |
| p95 | 183.135 | 33.242 | 0.0 | 136.0 | 190.0 | 222.0 | 247.0 |
| White point p99 | 201.194 | 22.742 | 0.0 | 173.0 | 204.0 | 227.0 | 249.0 |
| Dynamic range p99-p1 | 190.991 | 24.632 | 0.0 | 161.0 | 192.0 | 222.0 | 249.0 |
| % pixels in shadow (<50) | 27.773 | 16.607 | 0.018 | 8.247 | 24.829 | 48.407 | 100.0 |
| % pixels in highlight (>200) | 5.648 | 8.31 | 0.0 | 0.079 | 1.627 | 16.064 | 68.805 |
| % crushed (<8) | 3.575 | 7.008 | 0.0 | 0.196 | 0.544 | 12.236 | 100.0 |
| % clipped (>248) | 0.014 | 0.119 | 0.0 | 0.0 | 0.0 | 0.002 | 1.667 |
| Vignette (corner/centre luma) | 1.156 | 1.147 | 0.0 | 0.602 | 1.016 | 1.746 | 38.469 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 7.1 |
| Bright frames (mean luma >160) | 0.9 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom | 33.8 |
| right | 14.9 |
| top-left | 13.6 |
| top-right | 12.2 |
| bottom-right | 10.5 |
| bottom-left | 7.2 |
| top | 4.5 |
| left | 3.4 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #302B37 | 18.25 | 18.8 | 5.7 | -6.9 |
| #101218 | 16.23 | 5.7 | 1.3 | -3.5 |
| #F48447 | 13.34 | 66.9 | 38.3 | 51.5 |
| #69463C | 12.11 | 33.7 | 14.4 | 12.0 |
| #374871 | 9.29 | 31.4 | 6.8 | -25.6 |
| #5D6E9C | 9.02 | 46.9 | 6.9 | -26.2 |
| #EEC6AB | 6.8 | 82.8 | 11.0 | 19.6 |
| #B46144 | 6.38 | 50.4 | 32.0 | 31.7 |
| #9B8D92 | 4.6 | 60.1 | 7.0 | -0.1 |
| #FBB938 | 3.98 | 79.5 | 13.3 | 70.8 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 34.49 |
| 030-060 | 8.0 |
| 060-090 | 0.24 |
| 090-120 | 0.31 |
| 120-150 | 1.19 |
| 150-180 | 2.11 |
| 180-210 | 3.45 |
| 210-240 | 26.9 |
| 240-270 | 5.57 |
| 270-300 | 2.1 |
| 300-330 | 2.06 |
| 330-360 | 5.35 |
| neutral(<40 sat) | 8.23 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 121.14 | 22.852 | 0.039 | 91.616 | 121.723 | 149.227 | 221.974 |
| Colourfulness (Hasler-Susstrunk) | 79.915 | 23.98 | 0.01 | 48.815 | 81.43 | 110.575 | 134.83 |
| Neutral pixels % | 8.362 | 9.388 | 0.0 | 0.77 | 3.9 | 24.64 | 100.0 |
| Warmth R-B | 37.379 | 43.196 | -51.513 | -29.526 | 38.101 | 89.988 | 218.727 |
| Lab a* (green- / magenta+) | 12.728 | 6.882 | -11.843 | 2.972 | 13.79 | 21.723 | 27.818 |
| Lab b* (blue- / yellow+) | 8.806 | 14.508 | -22.945 | -12.678 | 9.739 | 26.136 | 77.791 |
| Shadow tint a* | 4.948 | 3.052 | -3.312 | 0.796 | 4.942 | 8.998 | 16.132 |
| Shadow tint b* | -4.295 | 5.942 | -23.659 | -12.173 | -3.897 | 2.712 | 10.535 |
| Highlight tint a* | 12.715 | 5.755 | -3.517 | 5.626 | 13.709 | 19.542 | 27.179 |
| Highlight tint b* | 39.111 | 22.261 | -24.343 | 13.985 | 38.218 | 65.621 | 81.511 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.973 | 1.544 | 0.075 | 1.246 | 2.629 | 5.067 | 8.08 |
| Sharpness (Laplacian var @270w) | 1431.543 | 923.662 | 0.0 | 411.668 | 1239.218 | 2720.999 | 6012.498 |
| Centre/background sharpness ratio | 39.584 | 103.939 | 0.0 | 1.455 | 8.869 | 104.484 | 1499.152 |
| Visual weight x (0 left, 1 right) | 0.504 | 0.067 | 0.132 | 0.427 | 0.503 | 0.573 | 0.951 |
| Visual weight y (0 top, 1 bottom) | 0.453 | 0.058 | 0.27 | 0.384 | 0.454 | 0.517 | 0.963 |
| Mirror symmetry (-1..1) | 0.336 | 0.236 | -0.688 | 0.024 | 0.342 | 0.621 | 0.935 |

Frames with visual weight in the centre third horizontally: **97.4%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.5 |
| Loudness range (LU) | 4.1 |
| True peak (dBFS) | -0.9 |
| RMS mean / p10 / p90 (dBFS) | -19.78 / -28.87 / -12.59 |
| Silences >=150 ms below -40 dBFS | 1 (0.292 s) |
| Sound onsets per second | 4.666 |
| Strong onsets (top 5%) per second | 1.215 |
| Tempo estimate (BPM) | 129.2 |
| Spectral centroid (Hz) | 2277.1 |
| Verified transitions within 2 frames of a sound onset | 69.7% (chance 67.8%) |
| Verified transitions within 2 frames of a strong onset | 15.2% (chance 19.3%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 3.11 |
| bass_60_250 | 49.1 |
| low_mid_250_500 | 22.74 |
| mid_500_2k | 19.02 |
| upper_mid_2k_4k | 1.97 |
| presence_4k_6k | 1.11 |
| air_6k_11k | 2.91 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 100 |
| Words | 255 |
| Words per minute | 158.7 |
| Words per caption (mean) | 2.55 |
| Caption on-screen time mean / median (s) | 0.833 / 0.792 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 85.8% |
| First caption at (s) | 0.083 |
| Sentences | 33 |
| Words per sentence (mean) | 7.73 |
| Questions / exclamations | 0 / 1 |
| Numerals | 1 |
| Caption height (px at 1080 wide, median) | 65.0 |
| Caption centre (x%, y% of frame) | 50.0 / 78.35 |
| Mean OCR confidence | 94.1 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 7 |
| 2 | 40 |
| 3 | 44 |
| 4 | 9 |
| 5 | 0 |
| 6 | 0 |

### Full script

> He's standing in fire on a speeding train and he refuses to jump behind him. 400 people are fast asleep. It's the middle of the night. A huge burst of fire blasts out of the engine's furnace right into the driver's cabin. The driver and his two helpers are trapped in the flames. He tries to slam the furnace door shut. It won't close. The driver grabs the brake lever. It won't move It's stuck Now burning train with no brakes. Jump! Jump with us. The driver is scared too. He has a wife and a little son at home. But first he shows his helpers how to jump off a moving train without breaking their necks. Right before they jump, one of the masks. And you forget that. Maybe in. My next life, if | jump, the train crashes into the next station and everyone dies. I'm staying. The two helpers leap into the dark. The fire eats his clothes, his his face. Fight this fire till my last breath. Up ahead. The next station is getting closer. He throws his whole body onto the stuck brake. Pulls, pulls. It moves just a little. The train slows and it stops just before the station in the back. People have no clue. Not one of them knows a man just burned for them. His name was Johannes. He never leaves the hospital. A year later, his wife and little son stand before the President of India to receive the medal he earned with his life.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-9.7 | 3 | 160.8 | 5.483 | 82.1 | 102.9 | -19.89 |
| 2 | 9.7-19.4 | 3 | 185.5 | 5.626 | 108.4 | 137.1 | -18.39 |
| 3 | 19.4-29.1 | 3 | 136.1 | 5.603 | 117.9 | 141.0 | -18.48 |
| 4 | 29.1-38.8 | 4 | 173.2 | 4.843 | 95.5 | 118.7 | -19.3 |
| 5 | 38.8-48.5 | 4 | 142.2 | 4.464 | 85.7 | 137.6 | -19.88 |
| 6 | 48.5-58.2 | 2 | 167.0 | 4.879 | 97.5 | 125.4 | -18.51 |
| 7 | 58.2-67.9 | 3 | 160.8 | 5.713 | 92.0 | 122.8 | -19.89 |
| 8 | 67.9-77.6 | 3 | 129.9 | 5.792 | 87.2 | 127.6 | -20.47 |
| 9 | 77.6-87.3 | 3 | 148.4 | 3.473 | 75.9 | 102.8 | -21.28 |
| 10 | 87.3-97.0 | 5 | 173.2 | 4.022 | 122.9 | 95.6 | -21.65 |

**First 3 seconds:** 2 shot(s), 11 words, mean motion 4.838. First sentence: "He's standing in fire on a speeding train and he refuses to jump behind him." (first full stop at 5.547 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-1.92 | 1.919 | START | static camera, subject motion | 1.025 | -1.2/0.9 | MCU | low | train driver (cap, moustache) showing burned hands | cab, fire frame-right, dusk | He's standing in fire on a speeding train |
| 2 | 1.96-9.01 | 7.049 | CUT | pull-out | 0.568 | -213.8/-47.8 | WS | eye | passenger carriage, deep perspective | warm ceiling lamp | and he refuses to jump behind him. 400 people are fast asleep. It's the middle |
| 3 | 9.38-13.10 | 3.712 | ZOOM | push-in | 7.897 | 74.0/21.0 | MS | eye | driver at controls, two helpers | engine cab, dusk blue | A huge burst of fire blasts out of the engine's furnace |
| 4 | 13.18-16.02 | 2.836 | WIPE | pull-out | 0.463 | 95.4/-4.1 | MCU | back | driver over-shoulder facing fire | fire | right into the driver's cabin. The driver |
| 5 | 16.06-17.48 | 1.418 | CUT | pull-out | 0.725 | 14.0/-22.7 | CU | eye | driver sweating | fire behind | and his two helpers are trapped |
| 6 | 17.60-19.89 | 2.294 | WHIP | pan/truck camera-left | 0.967 | 40.1/21.5 | MS | high | helpers trapped in coal bunker | fire, coal | in the flames. He tries to slam the furnace |
| 7 | 20.02-22.40 | 2.377 | CUT | pull-out | 0.859 | 2.0/18.5 | MS | eye | driver at door | fire | door shut. It won't close. |
| 8 | 22.44-23.90 | 1.46 | WIPE | push-in | 1.858 | -27.8/1.2 | MS | eye | driver grabbing, shouting | fire | The driver grabs the brake lever. |
| 9 | 24.02-30.99 | 6.965 | WHIP | pull-out | 0.08 | 47.8/19.2 | MCU | eye | driver red-faced, straining | fire | It won't move It's stuck Now burning train with no brakes. |
| 10 | 31.03-33.45 | 2.419 | CUT | pull-out | 0.169 | 0.0/-10.4 | MS | eye | helper (afro) shouting "jump with us" | dark cab | Jump! Jump with us. The driver is |
| 11 | 33.49-36.79 | 3.295 | CUT | push-in | 1.203 | 38.6/12.0 | INS | eye | hand holding photo of wife | fire edge | scared too. He has a wife and a little son at home. |
| 12 | 36.83-38.08 | 1.251 | CUT | pull-out | 0.8 | 11.8/3.2 | ECU | eye | driver face, wide-lens distortion | warm | But first he shows |
| 13 | 38.29-40.12 | 1.835 | WHIP | static camera, subject motion | 1.137 | -13.1/-13.6 | MS | back | driver facing helpers, palms outside | dusk | his helpers how to jump off |
| 14 | 40.46-42.46 | 2.002 | FGWIPE | push-in | 1.477 | 9.0/18.1 | MS | low | driver, hands behind head | fire behind | without breaking their necks. |
| 15 | 42.54-45.17 | 2.628 | CUT | push-in | 1.965 | -13.4/30.1 | MS | eye | helpers leaping from door | fire | Right before they jump, one of the masks. |
| 16 | 45.34-46.80 | 1.46 | FGWIPE | push-in | 1.528 | -4.2/2.2 | MCU | eye | helper grimacing | dusk | And you |
| 17 | 46.84-55.55 | 8.717 | CUT | pull-out | 0.273 | -111.1/-54.1 | MS | eye | driver 3/4 | fire | forget that. Maybe in. My next life, if | jump, the train crashes into the next station and everyone dies. I'm staying. |
| 18 | 55.72-57.39 | 1.668 | WHIP | pull-out | 0.187 | -122.8/-26.3 | WS | high | train exterior, helpers running in field | night | The two helpers leap into the dark. |
| 19 | 57.60-60.10 | 2.502 | WHIP | push-in | 3.544 | 14.9/52.8 | MCU | eye | driver with burns | fire | The fire eats his clothes, |
| 20 | 60.14-63.31 | 3.17 | CUT | push-in | 2.811 | -34.6/30.1 | MS | eye | driver pushing through fire | fire | his his face. Fight this fire |
| 21 | 63.44-66.40 | 2.961 | WHIP | push-in | 2.006 | -83.4/39.9 | WS | eye | train seen past blurred flames | dusk, flame foreground | breath. Up ahead. The next station |
| 22 | 67.11-72.70 | 5.589 | WHIP | push-in | 1.36 | -123.0/4.3 | MCU | eye | driver straining on lever | fire | He throws his whole body onto the stuck brake. Pulls, pulls. It moves |
| 23 | 72.95-73.24 | 0.292 | WHIP | static camera, subject motion | 1.114 | 12.1/0.2 | INS | eye | flames | fire |  |
| 24 | 73.36-77.16 | 3.795 | WHIP | pull-out | 0.518 | 189.9/58.6 | WS | eye | locomotive slowing at station | dusk, headlamp | just a little. The train slows and it stops |
| 25 | 77.20-81.25 | 4.046 | CUT | pull-out | 0.505 | -85.1/-6.0 | MS | eye | passengers: man in glasses, old woman | rear carriage | just before the station in the back. People have no clue. |
| 26 | 81.42-82.62 | 1.21 | WHIP | push-in | 1.404 | -50.6/-12.7 | MS | back | man watching from behind | dusk | Not one of them knows a man |
| 27 | 82.75-86.13 | 3.378 | CUT | push-in | 1.83 | -48.1/33.1 | WS | eye | burning train, crowd, moon | night | just burned for them. His name was |
| 28 | 86.42-89.55 | 3.128 | ZOOM | push-in | 1.56 | -5.1/0.6 | MCU | eye | driver eyes closed, peaceful | fire | Johannes. He never leaves the hospital. |
| 29 | 89.59-91.34 | 1.752 | CUT | pull-out | 0.254 | -28.2/-32.5 | MS | eye | widow in green with son | warm window light | A year later, his wife and little son |
| 30 | 91.76-91.84 | 0.083 | WHIP | static camera, subject motion | 0.959 | 10.0/2.3 | MS | eye | official in black coat holding medal | soft focus, warm |  |
| 31 | 91.97-93.01 | 1.043 | FGWIPE | push-in | 1.406 | -34.5/-3.5 | MS | back | official over-shoulder holding medal | warm hall | stand before the President |
| 32 | 93.26-94.30 | 1.043 | FGWIPE | push-in | 1.313 | -4.9/-2.9 | MS | eye | official hands medal to widow, son | bright hall | of India to receive |
| 33 | 94.51-96.97 | 2.461 | ZOOM | pull-out | 0.123 | -69.2/-47.0 | MS | eye | widow clutching medal, son | bright hall | the medal he earned with his life. |
