# Video 11: How He Won the Impossible Medal Twice

Measured over all **2047 frames** (85.377 s at 23.976 fps, 1080x1920, video 3300 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 27 |
| Shots per minute | 18.97 |
| Transitions | 26 |
| In-shot motion events (fast moves that are not cuts) | 24 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.039 | 2.569 | 0.125 | 0.459 | 2.628 | 6.69 | 9.468 |
| Transition length (frames) | 3.077 | 2.111 | 1.0 | 1.0 | 3.0 | 6.5 | 7.0 |

| shot length | shots |
|---|---|
| <1 s | 8 |
| 1-2 s | 2 |
| 2-3 s | 5 |
| 3-5 s | 7 |
| >=5 s | 5 |

| transition type | count | % |
|---|---|---|
| WHIP | 12 | 46.2 |
| CUT | 9 | 34.6 |
| FGWIPE | 4 | 15.4 |
| ZOOM | 1 | 3.8 |

| whip/streak camera direction | count |
|---|---|
| up | 2 |
| right | 6 |
| down | 2 |
| left | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.649 | 4.024 | 0.005 | 0.358 | 2.106 | 9.452 | 23.46 |

| frames | % |
|---|---|
| Static (<0.3) | 6.6 |
| Slow (0.3-1.5) | 35.2 |
| Medium (1.5-4) | 26.2 |
| Fast (>=4) | 32.0 |
| Frames zooming in | 65.7 |
| Frames zooming out | 30.4 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 15 | 55.6 |
| pull-out | 5 | 18.5 |
| static camera, subject motion | 3 | 11.1 |
| pan/truck camera-right | 2 | 7.4 |
| tilt/crane camera-up | 1 | 3.7 |
| static / subtle drift | 1 | 3.7 |

Shots with >=15% push-in: **15**; with >=15% pull-out: **5**. Frames where the camera is scaling in: 55.4%, scaling out: 23.7%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **22** (15 in, 7 out) = 15.46 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 12.0 | 5.776 | 3.0 | 3.3 | 11.5 | 19.0 | 22.0 |
| Crash zoom total scale (x) | 2.54 | 1.933 | 0.265 | 0.627 | 2.252 | 5.271 | 7.351 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 3.714 | 6.002 | 0.375 | 0.655 | 1.284 | 6.065 | 26.947 |
| Zoom speed per shot (|%/s|) | 50.489 | 63.912 | 1.6 | 7.42 | 30.3 | 108.94 | 255.1 |
| Camera roll (|deg| per frame) | 0.04 | 0.087 | 0.0 | 0.0 | 0.007 | 0.102 | 0.762 |
| Tracking inlier fraction | 0.663 | 0.307 | 0.0 | 0.199 | 0.763 | 0.998 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 103.369 | 20.251 | 47.818 | 79.014 | 101.794 | 130.638 | 156.331 |
| Contrast (luma SD) | 47.401 | 9.717 | 14.236 | 32.752 | 47.83 | 58.062 | 68.631 |
| Black point p1 | 9.741 | 11.934 | 0.0 | 0.0 | 6.0 | 27.0 | 82.0 |
| p5 | 32.511 | 18.799 | 0.0 | 7.0 | 32.0 | 54.0 | 113.0 |
| Median p50 | 100.041 | 27.543 | 40.0 | 70.0 | 96.0 | 141.0 | 180.0 |
| p95 | 179.322 | 28.379 | 91.0 | 142.0 | 180.0 | 213.0 | 226.0 |
| White point p99 | 198.294 | 22.492 | 96.0 | 175.0 | 204.0 | 223.0 | 252.0 |
| Dynamic range p99-p1 | 188.553 | 24.14 | 70.0 | 163.0 | 188.0 | 215.0 | 252.0 |
| % pixels in shadow (<50) | 13.122 | 10.015 | 0.397 | 3.992 | 10.438 | 27.142 | 63.951 |
| % pixels in highlight (>200) | 4.232 | 6.308 | 0.0 | 0.009 | 1.424 | 14.468 | 38.404 |
| % crushed (<8) | 2.575 | 3.656 | 0.0 | 0.325 | 1.296 | 5.174 | 23.985 |
| % clipped (>248) | 0.007 | 0.063 | 0.0 | 0.0 | 0.0 | 0.001 | 1.261 |
| Vignette (corner/centre luma) | 0.989 | 0.318 | 0.303 | 0.647 | 0.935 | 1.377 | 2.379 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 0.4 |
| Bright frames (mean luma >160) | 0.0 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom-right | 24.8 |
| top | 20.0 |
| bottom | 17.1 |
| left | 11.2 |
| right | 10.6 |
| top-right | 8.2 |
| bottom-left | 6.8 |
| top-left | 1.2 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #2F477A | 23.01 | 30.7 | 8.7 | -31.6 |
| #5A6F9E | 13.54 | 47.1 | 5.2 | -27.5 |
| #8C97BB | 11.42 | 62.8 | 4.3 | -19.7 |
| #2A3242 | 11.28 | 21.2 | 2.0 | -10.3 |
| #E98C83 | 9.13 | 68.2 | 34.4 | 20.4 |
| #574E4F | 8.69 | 34.2 | 4.7 | 1.5 |
| #EBBC99 | 7.8 | 79.9 | 12.3 | 24.6 |
| #0F0F19 | 6.95 | 4.9 | 2.4 | -5.5 |
| #A65D5F | 4.88 | 48.2 | 30.2 | 12.8 |
| #7A754A | 3.31 | 48.7 | -5.0 | 24.7 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 15.33 |
| 030-060 | 3.1 |
| 060-090 | 2.1 |
| 090-120 | 0.19 |
| 120-150 | 1.66 |
| 150-180 | 1.68 |
| 180-210 | 5.13 |
| 210-240 | 48.15 |
| 240-270 | 3.42 |
| 270-300 | 1.21 |
| 300-330 | 1.38 |
| 330-360 | 9.25 |
| neutral(<40 sat) | 7.41 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 119.45 | 17.831 | 37.487 | 98.454 | 119.055 | 143.024 | 175.884 |
| Colourfulness (Hasler-Susstrunk) | 69.616 | 14.252 | 26.4 | 52.914 | 68.76 | 91.68 | 107.35 |
| Neutral pixels % | 7.31 | 7.515 | 0.0 | 1.24 | 4.8 | 15.112 | 66.14 |
| Warmth R-B | -10.525 | 23.525 | -66.236 | -41.183 | -9.886 | 19.019 | 88.592 |
| Lab a* (green- / magenta+) | 9.279 | 5.605 | -17.75 | 3.041 | 9.034 | 16.079 | 32.239 |
| Lab b* (blue- / yellow+) | -8.133 | 7.833 | -27.266 | -18.713 | -7.286 | 1.256 | 17.311 |
| Shadow tint a* | 4.764 | 4.584 | -20.569 | -1.912 | 5.299 | 9.246 | 20.737 |
| Shadow tint b* | -14.077 | 7.376 | -31.848 | -24.724 | -14.088 | -5.713 | 4.689 |
| Highlight tint a* | 17.951 | 10.962 | -15.625 | 4.24 | 16.381 | 34.361 | 42.932 |
| Highlight tint b* | 23.948 | 15.665 | -10.71 | 4.671 | 22.813 | 42.827 | 76.857 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.959 | 1.921 | 0.094 | 0.953 | 2.527 | 6.011 | 11.769 |
| Sharpness (Laplacian var @270w) | 1854.703 | 1031.931 | 1.752 | 644.815 | 1701.422 | 3339.724 | 4833.307 |
| Centre/background sharpness ratio | 743.45 | 4764.042 | 0.026 | 1.434 | 8.36 | 867.436 | 80647.902 |
| Visual weight x (0 left, 1 right) | 0.499 | 0.047 | 0.212 | 0.446 | 0.496 | 0.55 | 0.795 |
| Visual weight y (0 top, 1 bottom) | 0.502 | 0.081 | 0.229 | 0.406 | 0.501 | 0.604 | 0.801 |
| Mirror symmetry (-1..1) | 0.332 | 0.253 | -0.397 | 0.01 | 0.358 | 0.667 | 0.907 |

Frames with visual weight in the centre third horizontally: **99.3%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -17.1 |
| Loudness range (LU) | 3.8 |
| True peak (dBFS) | -0.9 |
| RMS mean / p10 / p90 (dBFS) | -20.33 / -29.33 / -12.74 |
| Silences >=150 ms below -40 dBFS | 1 (0.542 s) |
| Sound onsets per second | 4.892 |
| Strong onsets (top 5%) per second | 1.24 |
| Tempo estimate (BPM) | 120.2 |
| Spectral centroid (Hz) | 2085.0 |
| Verified transitions within 2 frames of a sound onset | 50.0% (chance 70.9%) |
| Verified transitions within 2 frames of a strong onset | 3.8% (chance 19.8%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 2.85 |
| bass_60_250 | 47.84 |
| low_mid_250_500 | 24.27 |
| mid_500_2k | 19.85 |
| upper_mid_2k_4k | 1.72 |
| presence_4k_6k | 1.04 |
| air_6k_11k | 2.4 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 89 |
| Words | 233 |
| Words per minute | 165.0 |
| Words per caption (mean) | 2.62 |
| Caption on-screen time mean / median (s) | 0.872 / 0.875 |
| Gap between captions (median s) | 0.083 |
| Runtime covered by captions | 91.0% |
| First caption at (s) | 0.083 |
| Sentences | 27 |
| Words per sentence (mean) | 8.63 |
| Questions / exclamations | 0 / 0 |
| Numerals | 4 |
| Caption height (px at 1080 wide, median) | 63.0 |
| Caption centre (x%, y% of frame) | 49.9 / 80.4 |
| Mean OCR confidence | 92.9 |
| Captions under 75% OCR confidence | 3 |

| words on screen at once | captions |
|---|---|
| 1 | 7 |
| 2 | 35 |
| 3 | 35 |
| 4 | 9 |
| 5 | 3 |
| 6 | 0 |

### Full script

> He walks straight toward a gunman while everyone else runs the other way. Inside a classroom, a 16 year old with a rifle 1s holding 15 kids. The boy has already shot two students. The man walking in 1s the principal. No plan and no weapon. The rifle points right at his head. If you need a hostage, you have the principal now. Please let the kids go. Fine. Go. Go now. It's just him and the gunman. For 40 minutes, the principal talks with the rifle aimed at him. want a boombox. And my friend. I'll tell. Them. He wants a boom box And his friend. The boy turns to watch and the police chief bursts in behind him. An officer crawling on the floor rips the rifle away. All15 kids are safe, but it's not the first time he risked his life 28 years earlier in college, he sees a wave drag a man out to sea. Another student tries to save him and get swept away to his girlfriend, begs him not to go. He ties a rope around his waist and goes He grabs the man and his friends drag them back over sharp rocks. The man lives. The other student doesn't. For that, he gets a medal for heroes for the classroom, a second one. Only six people have ever won it Twice. His name was Dan Stockwell.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-8.5 | 2 | 189.7 | 5.742 | 88.5 | 124.0 | -18.17 |
| 2 | 8.5-17.1 | 1 | 133.5 | 3.423 | 99.5 | 117.2 | -19.19 |
| 3 | 17.1-25.6 | 1 | 168.7 | 2.74 | 108.2 | 115.7 | -22.66 |
| 4 | 25.6-34.2 | 8 | 161.6 | 5.122 | 95.7 | 113.4 | -20.94 |
| 5 | 34.2-42.7 | 1 | 133.5 | 3.635 | 111.1 | 128.9 | -22.09 |
| 6 | 42.7-51.2 | 3 | 168.7 | 3.51 | 90.5 | 142.9 | -19.37 |
| 7 | 51.2-59.8 | 2 | 175.7 | 3.67 | 124.3 | 112.2 | -18.85 |
| 8 | 59.8-68.3 | 5 | 203.8 | 5.334 | 113.6 | 113.3 | -18.71 |
| 9 | 68.3-76.8 | 4 | 168.7 | 2.814 | 103.0 | 106.0 | -20.23 |
| 10 | 76.8-85.4 | 0 | 133.5 | 3.868 | 99.3 | 120.9 | -22.63 |

**First 3 seconds:** 1 shot(s), 10 words, mean motion 3.55. First sentence: "He walks straight toward a gunman while everyone else runs the other way." (first full stop at 4.296 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-5.30 | 5.297 | START | push-in | 4.572 | 58.8/47.5 | WS | high | principal walking corridor, students fleeing | school corridor | He walks straight toward a gunman while everyone else runs the other way. Inside a classroom, |
| 2 | 5.34-9.63 | 4.296 | ZOOM | push-in | 1.574 | 119.9/-36.1 | MCU | low | student gunman with rifle | corridor | a 16 year old with a rifle 1s holding 15 kids. The boy has |
| 3 | 9.93-19.39 | 9.468 | WHIP | push-in | 26.947 | -78.3/18.3 | MCU | eye | principal (moustache, tie), "no plan" | classroom | already shot two students. The man walking in 1s the principal. No plan and no weapon. The rifle points right at his head. |
| 4 | 19.44-25.61 | 6.173 | CUT | push-in | 2.503 | 71.0/-0.1 | MCU | eye | principal, rifle barrel in frame | classroom | If you need a hostage, you have the principal now. Please let the kids go. Fine. Go. |
| 5 | 25.73-26.44 | 0.709 | FGWIPE | push-in | 2.437 | -12.3/2.2 | MS | eye | girl walking out, "go now" | corridor, low sun | Go now. |
| 6 | 26.61-27.19 | 0.584 | WHIP | pull-out | 0.375 | -19.2/-1.9 | MS | back | girl from behind | corridor |  |
| 7 | 27.24-27.69 | 0.459 | FGWIPE | static camera, subject motion | 0.873 | -6.6/-1.2 | MS | back | students leaving through door | doorway | It's just him |
| 8 | 27.82-28.32 | 0.5 | FGWIPE | pull-out | 0.785 | -14.0/-1.3 | MS | eye | classroom door | corridor | and the gunman. |
| 9 | 28.61-29.49 | 0.876 | WHIP | push-in | 1.161 | -23.2/2.7 | WS | eye | principal and gunman in classroom | window light |  |
| 10 | 29.78-30.82 | 1.043 | WHIP | push-in | 3.75 | -3.5/-23.1 | INS | eye | wall clock, "40 minutes" | classroom, hard sun |  |
| 11 | 30.99-33.62 | 2.628 | WHIP | pull-out | 0.459 | -5.0/-22.4 | MS | eye | principal seated, palm out | classroom | talks with the rifle aimed at him. |
| 12 | 33.66-36.08 | 2.419 | CUT | push-in | 1.284 | -2.7/-2.4 | MCU | low | gunman aiming rifle | classroom | want a boombox. And my friend. |
| 13 | 36.29-43.75 | 7.466 | WHIP | push-in | 7.212 | -12.4/6.3 | WS | eye | principal at window, gunman behind | window frame | I'll tell. Them. He wants a boom box And his friend. The boy turns to watch and the police chief bursts |
| 14 | 43.92-47.09 | 3.17 | FGWIPE | push-in | 1.535 | -8.9/36.5 | MS | low | gunman, officer crouched | classroom | in behind him. An officer crawling on the floor |
| 15 | 47.34-50.68 | 3.337 | WHIP | push-in | 1.929 | -33.2/0.6 | WS | eye | 15 hostages hugging outside | autumn trees | away. All15 kids are safe, |
| 16 | 50.72-54.14 | 3.42 | CUT | push-in | 4.163 | 2.9/-1.0 | CU | eye | principal, "not the first time" | - | but it's not the first time he risked his life |
| 17 | 54.18-58.98 | 4.796 | CUT | push-in | 5.301 | 129.4/31.6 | MS | back | young principal watching sea | beach, flashback | 28 years earlier in college, he sees a wave drag a man out to sea. |
| 18 | 59.14-60.27 | 1.126 | WHIP | tilt/crane camera-up | 1.131 | -24.1/76.3 | MS | eye | student sinking underwater | underwater light shafts | Another student tries to save him |
| 19 | 60.35-62.52 | 2.169 | WHIP | pan/truck camera-right | 0.966 | -45.5/-12.1 | WS | high | man swept by wave | sea | and get swept away to |
| 20 | 62.69-65.11 | 2.419 | WHIP | push-in | 5.228 | 50.6/-1.7 | MS | eye | girlfriend begs, tearful | beach, dusk | his girlfriend, begs him not to go. He ties |
| 21 | 65.15-65.31 | 0.167 | CUT | static camera, subject motion | 1.145 | 2.6/-2.0 | MS | eye | tying rope round waist | beach |  |
| 22 | 65.36-68.15 | 2.794 | CUT | pull-out | 0.391 | -33.2/-16.2 | WS | eye | walking into surf with rope | beach, dusk | a rope around his waist and goes He grabs the man |
| 23 | 68.19-68.65 | 0.459 | CUT | pull-out | 0.846 | -0.6/-6.5 | MS | eye | swimming underwater, reaching | underwater |  |
| 24 | 68.69-72.41 | 3.712 | CUT | static / subtle drift | 1.072 | -9.5/9.4 | MS | eye | dragging man back underwater | underwater | and his friends drag them back over sharp rocks. The man lives. |
| 25 | 72.45-72.57 | 0.125 | CUT | static camera, subject motion | 0.906 | 0.0/7.0 | INS | eye | wave texture, rope | water |  |
| 26 | 72.78-76.28 | 3.503 | WHIP | pan/truck camera-right | 1.08 | -153.0/2.7 | WS | eye | three sitting on beach | sunset | The other student doesn't. For that, he gets a medal for heroes |
| 27 | 76.45-85.38 | 8.926 | WHIP | push-in | 20.646 | -171.7/84.7 | MS | eye | principal with medals at podium | stage spotlight | for the classroom, a second one. Only six people have ever won it Twice. His name was Dan Stockwell. |
