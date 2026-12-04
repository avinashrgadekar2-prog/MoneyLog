# Video 15: They Sent Divers Into A Desert Mine

Measured over all **2521 frames** (105.147 s at 23.976 fps, 1080x1920, video 3330 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 26 |
| Shots per minute | 14.84 |
| Transitions | 25 |
| In-shot motion events (fast moves that are not cuts) | 21 |
| Luma flashes | 4 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.895 | 2.567 | 0.292 | 0.938 | 4.13 | 6.84 | 11.553 |
| Transition length (frames) | 3.72 | 3.412 | 1.0 | 1.0 | 3.0 | 6.6 | 16.0 |

| shot length | shots |
|---|---|
| <1 s | 3 |
| 1-2 s | 5 |
| 2-3 s | 2 |
| 3-5 s | 7 |
| >=5 s | 9 |

| transition type | count | % |
|---|---|---|
| WHIP | 11 | 44.0 |
| CUT | 10 | 40.0 |
| ZOOM | 2 | 8.0 |
| FGWIPE | 1 | 4.0 |
| MORPH | 1 | 4.0 |

| whip/streak camera direction | count |
|---|---|
| down | 1 |
| left | 1 |
| right | 8 |
| up | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.562 | 3.524 | 0.005 | 0.627 | 2.199 | 8.568 | 29.587 |

| frames | % |
|---|---|
| Static (<0.3) | 3.9 |
| Slow (0.3-1.5) | 30.2 |
| Medium (1.5-4) | 36.3 |
| Fast (>=4) | 29.6 |
| Frames zooming in | 56.5 |
| Frames zooming out | 38.3 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 13 | 50.0 |
| pull-out | 9 | 34.6 |
| static camera, subject motion | 2 | 7.7 |
| tilt/crane camera-down | 1 | 3.8 |
| static / subtle drift | 1 | 3.8 |

Shots with >=15% push-in: **13**; with >=15% pull-out: **9**. Frames where the camera is scaling in: 53.0%, scaling out: 32.4%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **50** (25 in, 25 out) = 28.53 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 11.1 | 6.949 | 3.0 | 4.0 | 9.5 | 20.1 | 32.0 |
| Crash zoom total scale (x) | 2.236 | 3.932 | 0.084 | 0.219 | 1.009 | 4.852 | 24.092 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 3.399 | 5.687 | 0.101 | 0.275 | 1.118 | 10.944 | 24.39 |
| Zoom speed per shot (|%/s|) | 40.215 | 60.137 | 0.2 | 3.0 | 18.1 | 102.05 | 269.5 |
| Camera roll (|deg| per frame) | 0.073 | 0.173 | 0.0 | 0.0 | 0.011 | 0.211 | 3.703 |
| Tracking inlier fraction | 0.576 | 0.289 | 0.0 | 0.157 | 0.601 | 0.965 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 86.882 | 42.462 | 1.109 | 33.49 | 82.113 | 148.228 | 244.088 |
| Contrast (luma SD) | 44.261 | 14.36 | 6.066 | 25.844 | 45.129 | 63.238 | 90.84 |
| Black point p1 | 13.849 | 14.495 | 0.0 | 0.0 | 11.0 | 30.0 | 135.0 |
| p5 | 26.806 | 22.112 | 0.0 | 1.0 | 24.0 | 56.0 | 235.0 |
| Median p50 | 86.03 | 53.284 | 0.0 | 24.0 | 78.0 | 169.0 | 248.0 |
| p95 | 159.171 | 51.478 | 0.0 | 91.0 | 170.0 | 221.0 | 253.0 |
| White point p99 | 181.981 | 44.053 | 4.0 | 124.0 | 190.0 | 230.0 | 255.0 |
| Dynamic range p99-p1 | 168.132 | 41.437 | 4.0 | 114.0 | 174.0 | 217.0 | 249.0 |
| % pixels in shadow (<50) | 38.924 | 31.142 | 0.0 | 3.601 | 31.137 | 88.084 | 100.0 |
| % pixels in highlight (>200) | 4.296 | 9.365 | 0.0 | 0.0 | 0.334 | 14.127 | 98.394 |
| % crushed (<8) | 5.284 | 10.321 | 0.0 | 0.155 | 0.715 | 18.377 | 99.124 |
| % clipped (>248) | 0.403 | 2.778 | 0.0 | 0.0 | 0.0 | 0.014 | 49.19 |
| Vignette (corner/centre luma) | 0.856 | 0.559 | 0.0 | 0.373 | 0.806 | 1.331 | 15.551 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 29.8 |
| Bright frames (mean luma >160) | 2.3 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top-right | 16.8 |
| top | 15.7 |
| bottom-right | 15.4 |
| bottom | 14.8 |
| left | 13.3 |
| right | 9.2 |
| top-left | 8.9 |
| bottom-left | 5.9 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #1A2C43 | 19.26 | 17.9 | 1.8 | -16.2 |
| #0B1018 | 18.15 | 4.8 | 0.1 | -4.0 |
| #414F64 | 10.9 | 33.4 | 0.6 | -13.7 |
| #98BCD2 | 9.26 | 74.6 | -6.4 | -14.7 |
| #777A88 | 8.42 | 51.4 | 2.8 | -7.6 |
| #CA6C54 | 7.77 | 56.4 | 35.3 | 30.3 |
| #362525 | 7.71 | 17.1 | 8.3 | 3.8 |
| #7B493B | 7.21 | 36.8 | 20.4 | 17.5 |
| #E29D79 | 6.96 | 70.8 | 22.8 | 29.5 |
| #E0DEDE | 4.37 | 89.0 | 1.5 | 1.0 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 21.26 |
| 030-060 | 5.18 |
| 060-090 | 0.19 |
| 090-120 | 0.05 |
| 120-150 | 0.15 |
| 150-180 | 1.27 |
| 180-210 | 21.73 |
| 210-240 | 27.77 |
| 240-270 | 3.05 |
| 270-300 | 1.66 |
| 300-330 | 1.55 |
| 330-360 | 7.65 |
| neutral(<40 sat) | 8.48 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 120.075 | 30.232 | 3.886 | 83.727 | 119.741 | 160.885 | 242.178 |
| Colourfulness (Hasler-Susstrunk) | 58.94 | 20.797 | 5.43 | 31.12 | 58.65 | 86.42 | 117.29 |
| Neutral pixels % | 8.484 | 10.403 | 0.0 | 0.94 | 4.09 | 22.46 | 98.84 |
| Warmth R-B | 8.206 | 26.634 | -76.269 | -19.28 | 6.368 | 41.07 | 118.228 |
| Lab a* (green- / magenta+) | 7.249 | 7.633 | -20.615 | -1.877 | 8.049 | 14.738 | 38.525 |
| Lab b* (blue- / yellow+) | 0.346 | 7.477 | -19.793 | -8.006 | -0.964 | 10.756 | 28.54 |
| Shadow tint a* | 3.34 | 4.817 | -16.044 | -1.872 | 3.871 | 8.2 | 23.488 |
| Shadow tint b* | -5.739 | 6.64 | -23.633 | -14.169 | -5.78 | 2.577 | 18.988 |
| Highlight tint a* | 9.519 | 10.446 | -20.863 | -2.684 | 6.746 | 25.274 | 40.923 |
| Highlight tint b* | 22.039 | 24.168 | -17.804 | -4.392 | 15.852 | 72.081 | 75.604 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.455 | 1.551 | 0.051 | 0.726 | 2.272 | 4.369 | 9.716 |
| Sharpness (Laplacian var @270w) | 1244.862 | 870.45 | 3.324 | 290.083 | 1080.138 | 2384.883 | 4609.567 |
| Centre/background sharpness ratio | 651.372 | 17984.684 | 0.0 | 1.688 | 11.598 | 399.83 | 901402.771 |
| Visual weight x (0 left, 1 right) | 0.5 | 0.078 | 0.025 | 0.402 | 0.5 | 0.597 | 0.863 |
| Visual weight y (0 top, 1 bottom) | 0.501 | 0.082 | 0.1 | 0.41 | 0.503 | 0.599 | 0.992 |
| Mirror symmetry (-1..1) | 0.346 | 0.253 | -0.404 | 0.018 | 0.358 | 0.682 | 0.97 |

Frames with visual weight in the centre third horizontally: **96.1%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -17.7 |
| Loudness range (LU) | 3.5 |
| True peak (dBFS) | -1.1 |
| RMS mean / p10 / p90 (dBFS) | -20.72 / -30.25 / -13.64 |
| Silences >=150 ms below -40 dBFS | 2 (0.417 s) |
| Sound onsets per second | 5.066 |
| Strong onsets (top 5%) per second | 1.198 |
| Tempo estimate (BPM) | 117.5 |
| Spectral centroid (Hz) | 2129.6 |
| Verified transitions within 2 frames of a sound onset | 80.0% (chance 71.5%) |
| Verified transitions within 2 frames of a strong onset | 20.0% (chance 20.1%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 3.57 |
| bass_60_250 | 49.84 |
| low_mid_250_500 | 24.67 |
| mid_500_2k | 16.73 |
| upper_mid_2k_4k | 1.52 |
| presence_4k_6k | 1.08 |
| air_6k_11k | 2.56 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 107 |
| Words | 272 |
| Words per minute | 158.5 |
| Words per caption (mean) | 2.54 |
| Caption on-screen time mean / median (s) | 0.839 / 0.751 |
| Gap between captions (median s) | 0.084 |
| Runtime covered by captions | 85.4% |
| First caption at (s) | 0.083 |
| Sentences | 33 |
| Words per sentence (mean) | 8.24 |
| Questions / exclamations | 0 / 1 |
| Numerals | 1 |
| Caption height (px at 1080 wide, median) | 66.0 |
| Caption centre (x%, y% of frame) | 50.0 / 78.8 |
| Mean OCR confidence | 95.1 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 6 |
| 2 | 51 |
| 3 | 36 |
| 4 | 14 |
| 5 | 0 |
| 6 | 0 |

### Full script

> He taps on the rock again and again. 1000ft under the ground. The gold mine is full of water. And everyone up top thinks he's dead. A crazy storm dumped a whole year of rain in one afternoon. He's stuck in a tiny bubble of air in total darkness. Back home in Italy. He has five kids and they only have him the next day. The miners bang on the rock from under the water. Tap tap tap. He's alive! They start the pumps. By night, the water has dropped a few centimeters. Then the boss's seven year old son asks. Dad, why don't use a diver? in a gold mine in the desert. They send for divers and even for a young mining engineer named Herbert Hoover. Yes. The future president of the United States. But the only air hose long enough is 560km away. So a special train races to bring it. Day six A diver ina heavy metal helmet sinks into the black tunnel and feels his way along a pipe. He taps the pipe four times. A tap comes back. He brings food and a lamp. Day nine. The miner is getting weaker and they can't wait anymore. The diver goes in without his suit. Ties a rope around the miners waist and walks him out through freezing water and thick mud. At one point, only the miners mouth and nose are above the water. Then his legs give out so the diver carries him. After 206 hours under the ground, he sees the sky. A week later he says. feel great. I'm going back to the mine.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-10.5 | 4 | 165.5 | 5.281 | 102.8 | 119.1 | -20.66 |
| 2 | 10.5-21.0 | 3 | 159.8 | 3.878 | 67.8 | 103.7 | -19.92 |
| 3 | 21.0-31.5 | 3 | 142.7 | 3.809 | 77.6 | 113.0 | -20.65 |
| 4 | 31.5-42.1 | 1 | 142.7 | 2.5 | 88.5 | 121.3 | -21.98 |
| 5 | 42.1-52.6 | 2 | 165.5 | 3.676 | 140.6 | 104.2 | -20.42 |
| 6 | 52.6-63.1 | 4 | 148.4 | 5.503 | 97.9 | 120.9 | -20.19 |
| 7 | 63.1-73.6 | 3 | 171.2 | 3.388 | 59.9 | 156.2 | -21.12 |
| 8 | 73.6-84.1 | 4 | 176.9 | 4.03 | 84.7 | 121.4 | -20.05 |
| 9 | 84.1-94.6 | 2 | 165.5 | 2.06 | 36.2 | 137.4 | -21.54 |
| 10 | 94.6-105.1 | 0 | 114.1 | 3.585 | 112.8 | 103.7 | -20.61 |

**First 3 seconds:** 1 shot(s), 8 words, mean motion 1.376. First sentence: "He taps on the rock again and again." (first full stop at 2.92 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-3.13 | 3.128 | START | pull-out | 0.633 | 16.7/8.6 | MCU | eye | miner (moustache, curls) wiping face | dark mine | He taps on the rock again and again. |
| 2 | 3.25-4.46 | 1.21 | WHIP | pull-out | 0.796 | 451.8/131.0 | WS | eye | flooded mine shaft | green underwater |  |
| 3 | 4.50-5.34 | 0.834 | CUT | push-in | 2.351 | 1.5/132.6 | WS | top | mine ladder going down | shaft | the ground. |
| 4 | 5.76-10.93 | 5.172 | WHIP | pull-out | 0.807 | 59.1/-45.2 | MS | eye | officials at mine head | daylight, headframe | is full of water. And everyone up top thinks he's dead. A crazy storm |
| 5 | 10.97-13.72 | 2.753 | CUT | push-in | 2.503 | 3.2/-25.2 | WS | eye | mine headframe, storm clouds | desert, storm | dumped a whole year of rain in one afternoon. |
| 6 | 13.97-17.89 | 3.921 | ZOOM | push-in | 1.279 | 6.9/-3.0 | WS | eye | man in tiny air bubble | black mine | He's stuck in a tiny bubble of air in total darkness. |
| 7 | 18.02-22.90 | 4.88 | MORPH | pull-out | 0.123 | -28.1/-19.9 | MS | eye | five children at table | kitchen, window light | Back home in Italy. He has five kids and they only have him |
| 8 | 23.57-28.57 | 5.005 | WHIP | tilt/crane camera-down | 0.94 | -18.1/-197.1 | WS | eye | light shafts in flooded tunnel | underwater | The miners bang on the rock from under the water. Tap tap tap. |
| 9 | 28.70-30.95 | 2.252 | WHIP | pull-out | 0.637 | 6.3/231.7 | MS | eye | miners kneeling, lantern | mine | He's alive! |
| 10 | 30.99-36.08 | 5.088 | CUT | push-in | 2.537 | 15.3/25.4 | MS | low | man at water pump | desert | They start the pumps. By night, the water has dropped a few centimeters. |
| 11 | 36.12-43.25 | 7.132 | CUT | push-in | 16.053 | 82.8/41.8 | MS | eye | boy, "Dad" | interior | Then the boss's seven year old son asks. Dad, why don't use a diver? in a gold mine |
| 12 | 43.42-49.97 | 6.548 | ZOOM | pull-out | 0.399 | 31.8/3.3 | WS | eye | divers in yellow suits with officials | red desert | in the desert. They send for divers and even for a young mining engineer named Herbert Hoover. |
| 13 | 50.01-54.39 | 4.379 | CUT | push-in | 2.777 | -24.3/10.0 | MS | eye | official saluting, divers | headframe | Yes. The future president of the United States. But the only air hose |
| 14 | 54.64-56.43 | 1.793 | WHIP | static / subtle drift | 0.996 | 0.4/1.2 | MCU | eye | official (bowler, beard) holding hose | - | is 560km away. |
| 15 | 56.47-57.52 | 1.043 | CUT | static camera, subject motion | 0.98 | 13.3/1.2 | WS | high | equipment at mine head | red desert |  |
| 16 | 57.81-62.15 | 4.338 | WHIP | push-in | 24.39 | -170.4/23.1 | INS | eye | coil of black hose | desert | train races to bring it. Day six A diver |
| 17 | 62.35-67.61 | 5.255 | WHIP | push-in | 1.522 | -35.5/-3.1 | MS | eye | diver on ladder | underwater | metal helmet sinks into the black tunnel and feels his way along a pipe. He taps the pipe |
| 18 | 67.65-68.94 | 1.293 | CUT | push-in | 1.192 | -56.4/-33.6 | MCU | eye | diver in brass helmet | underwater | four times. |
| 19 | 69.11-71.03 | 1.919 | WHIP | push-in | 12.282 | -177.2/109.9 | WS | eye | dark tunnel | underwater | A tap comes back. |
| 20 | 71.15-76.37 | 5.214 | WHIP | push-in | 2.384 | -29.4/-7.1 | MCU | eye | miner holding bag, "Day nine" | mine | He brings food and a lamp. Day nine. The miner is getting weaker and they can't |
| 21 | 76.41-79.66 | 3.253 | CUT | pull-out | 0.232 | -35.1/-10.9 | MS | back | diver going in | mine head | wait anymore. The diver goes in without his suit. |
| 22 | 79.83-80.12 | 0.292 | FGWIPE | static camera, subject motion | 1.044 | 0.7/-7.6 | MS | eye | miner climbing rope | shaft light | Ties a rope around |
| 23 | 80.29-80.66 | 0.375 | WHIP | pull-out | 0.318 | 93.2/-39.1 | INS | eye | darkness | black |  |
| 24 | 80.71-85.63 | 4.922 | CUT | push-in | 1.499 | -5.5/-0.1 | MS | eye | diver and miner | dark tunnel | the miners waist and walks him out through freezing water and thick mud. |
| 25 | 85.67-93.39 | 7.716 | CUT | pull-out | 0.101 | 58.9/-12.6 | MS | eye | miner's head above water | black water | At one point, only the miners mouth and nose are above the water. Then his legs give out so the diver carries him. |
| 26 | 93.59-105.15 | 11.553 | WHIP | push-in | 9.607 | 151.4/24.4 | MS | eye | miner rescued in doorway | bright doorway | under the ground, he sees the sky. A week later he says. feel great. I'm going back to the mine. |
