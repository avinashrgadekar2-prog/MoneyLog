# Video 3: He Paid To Feed His Killers

Measured over all **2173 frames** (90.542 s at 24.0 fps, 1080x1920, video 3947 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 35 |
| Shots per minute | 23.19 |
| Transitions | 34 |
| In-shot motion events (fast moves that are not cuts) | 17 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 2.413 | 1.61 | 0.167 | 0.933 | 2.042 | 4.108 | 8.208 |
| Transition length (frames) | 4.294 | 2.966 | 1.0 | 1.0 | 4.0 | 8.7 | 11.0 |

| shot length | shots |
|---|---|
| <1 s | 6 |
| 1-2 s | 11 |
| 2-3 s | 9 |
| 3-5 s | 7 |
| >=5 s | 2 |

| transition type | count | % |
|---|---|---|
| WHIP | 18 | 52.9 |
| CUT | 11 | 32.4 |
| ZOOM | 4 | 11.8 |
| DISSOLVE | 1 | 2.9 |

| whip/streak camera direction | count |
|---|---|
| right | 9 |
| up | 2 |
| left | 5 |
| down | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 2.908 | 3.457 | 0.005 | 0.326 | 1.522 | 7.736 | 24.043 |

| frames | % |
|---|---|
| Static (<0.3) | 8.7 |
| Slow (0.3-1.5) | 40.9 |
| Medium (1.5-4) | 25.6 |
| Fast (>=4) | 24.8 |
| Frames zooming in | 57.5 |
| Frames zooming out | 35.0 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 17 | 48.6 |
| pull-out | 11 | 31.4 |
| pan/truck camera-right | 3 | 8.6 |
| static / subtle drift | 2 | 5.7 |
| tilt/crane camera-up | 1 | 2.9 |
| pan/truck camera-left | 1 | 2.9 |

Shots with >=15% push-in: **17**; with >=15% pull-out: **11**. Frames where the camera is scaling in: 50.1%, scaling out: 26.2%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **24** (15 in, 9 out) = 15.9 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 7.75 | 5.19 | 3.0 | 3.0 | 6.5 | 13.8 | 22.0 |
| Crash zoom total scale (x) | 1.732 | 1.855 | 0.178 | 0.269 | 1.309 | 3.282 | 9.055 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 1.603 | 1.807 | 0.245 | 0.479 | 1.126 | 2.305 | 10.743 |
| Zoom speed per shot (|%/s|) | 100.357 | 404.228 | 0.1 | 3.14 | 20.5 | 75.32 | 2445.1 |
| Camera roll (|deg| per frame) | 0.048 | 0.118 | 0.0 | 0.0 | 0.006 | 0.144 | 1.856 |
| Tracking inlier fraction | 0.707 | 0.299 | 0.0 | 0.236 | 0.802 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 115.867 | 24.566 | 42.368 | 88.261 | 114.589 | 151.146 | 167.375 |
| Contrast (luma SD) | 41.073 | 6.747 | 11.803 | 33.302 | 40.422 | 50.31 | 59.179 |
| Black point p1 | 19.285 | 13.471 | 0.0 | 6.0 | 16.0 | 36.0 | 89.0 |
| p5 | 52.327 | 19.997 | 1.0 | 22.0 | 52.0 | 78.0 | 116.0 |
| Median p50 | 114.775 | 32.72 | 28.0 | 76.0 | 103.0 | 162.0 | 186.0 |
| p95 | 176.892 | 24.827 | 88.0 | 151.0 | 174.0 | 208.0 | 245.0 |
| White point p99 | 197.052 | 21.758 | 114.0 | 171.0 | 199.0 | 222.0 | 252.0 |
| Dynamic range p99-p1 | 177.767 | 23.377 | 72.0 | 153.0 | 178.0 | 203.0 | 247.0 |
| % pixels in shadow (<50) | 6.804 | 9.424 | 0.0 | 1.533 | 4.161 | 13.619 | 67.152 |
| % pixels in highlight (>200) | 3.598 | 6.09 | 0.0 | 0.043 | 0.85 | 13.739 | 37.424 |
| % crushed (<8) | 0.58 | 1.324 | 0.0 | 0.025 | 0.164 | 1.448 | 32.582 |
| % clipped (>248) | 0.032 | 0.264 | 0.0 | 0.0 | 0.0 | 0.0 | 4.192 |
| Vignette (corner/centre luma) | 0.867 | 0.263 | 0.414 | 0.574 | 0.838 | 1.19 | 3.292 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 1.5 |
| Bright frames (mean luma >160) | 6.3 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom | 37.2 |
| bottom-left | 17.5 |
| bottom-right | 16.0 |
| top | 11.3 |
| right | 5.9 |
| top-right | 5.1 |
| left | 4.2 |
| top-left | 2.8 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #3A67B1 | 19.01 | 44.2 | 9.7 | -43.4 |
| #E47064 | 13.95 | 61.1 | 44.9 | 28.8 |
| #0E4AA1 | 11.87 | 33.1 | 17.1 | -51.8 |
| #62626D | 10.89 | 42.3 | 2.5 | -5.5 |
| #32405A | 9.61 | 27.3 | 2.9 | -16.8 |
| #AA829C | 9.3 | 59.2 | 20.7 | -7.2 |
| #D0BECD | 8.23 | 79.0 | 9.0 | -4.3 |
| #E4B65F | 6.58 | 76.8 | 7.8 | 50.6 |
| #A88C65 | 5.71 | 60.2 | 5.3 | 25.5 |
| #13171F | 4.85 | 8.2 | 0.2 | -5.3 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 13.56 |
| 030-060 | 10.79 |
| 060-090 | 0.67 |
| 090-120 | 0.14 |
| 120-150 | 0.91 |
| 150-180 | 0.56 |
| 180-210 | 8.75 |
| 210-240 | 40.6 |
| 240-270 | 1.98 |
| 270-300 | 0.62 |
| 300-330 | 4.47 |
| 330-360 | 11.64 |
| neutral(<40 sat) | 5.31 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 140.062 | 24.417 | 74.933 | 102.358 | 142.086 | 176.691 | 208.164 |
| Colourfulness (Hasler-Susstrunk) | 93.851 | 20.622 | 25.07 | 68.474 | 97.56 | 118.394 | 141.63 |
| Neutral pixels % | 6.041 | 8.997 | 0.0 | 0.21 | 2.16 | 19.16 | 46.42 |
| Warmth R-B | -6.666 | 53.862 | -100.275 | -64.347 | -17.145 | 94.069 | 123.714 |
| Lab a* (green- / magenta+) | 13.203 | 7.884 | -2.43 | 3.329 | 12.376 | 24.43 | 31.43 |
| Lab b* (blue- / yellow+) | -5.957 | 17.384 | -39.552 | -24.149 | -8.249 | 25.719 | 35.755 |
| Shadow tint a* | 4.505 | 7.106 | -10.248 | -2.979 | 2.682 | 16.195 | 20.727 |
| Shadow tint b* | -16.486 | 17.933 | -54.621 | -42.443 | -14.807 | 8.776 | 18.272 |
| Highlight tint a* | 6.603 | 9.613 | -7.012 | -4.036 | 4.423 | 15.934 | 39.324 |
| Highlight tint b* | 22.646 | 18.89 | -27.941 | 0.141 | 21.101 | 46.775 | 76.593 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 3.226 | 2.059 | 0.018 | 0.958 | 2.8 | 6.244 | 12.483 |
| Sharpness (Laplacian var @270w) | 2282.818 | 1740.882 | 10.386 | 711.88 | 1656.459 | 5205.918 | 8116.809 |
| Centre/background sharpness ratio | 426.542 | 4443.379 | 0.107 | 0.985 | 6.135 | 141.146 | 130363.258 |
| Visual weight x (0 left, 1 right) | 0.499 | 0.048 | 0.166 | 0.458 | 0.495 | 0.548 | 0.892 |
| Visual weight y (0 top, 1 bottom) | 0.484 | 0.07 | 0.205 | 0.387 | 0.488 | 0.563 | 0.941 |
| Mirror symmetry (-1..1) | 0.405 | 0.218 | -0.447 | 0.125 | 0.421 | 0.694 | 0.944 |

Frames with visual weight in the centre third horizontally: **98.8%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -15.5 |
| Loudness range (LU) | 3.9 |
| True peak (dBFS) | -0.9 |
| RMS mean / p10 / p90 (dBFS) | -18.53 / -27.91 / -11.34 |
| Silences >=150 ms below -40 dBFS | 0 (0 s) |
| Sound onsets per second | 4.403 |
| Strong onsets (top 5%) per second | 1.214 |
| Tempo estimate (BPM) | 110.0 |
| Spectral centroid (Hz) | 1992.3 |
| Verified transitions within 2 frames of a sound onset | 52.9% (chance 64.1%) |
| Verified transitions within 2 frames of a strong onset | 8.8% (chance 19.8%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 4.84 |
| bass_60_250 | 45.47 |
| low_mid_250_500 | 27.08 |
| mid_500_2k | 17.77 |
| upper_mid_2k_4k | 1.74 |
| presence_4k_6k | 0.85 |
| air_6k_11k | 2.22 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 92 |
| Words | 235 |
| Words per minute | 156.2 |
| Words per caption (mean) | 2.55 |
| Caption on-screen time mean / median (s) | 0.823 / 0.792 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 83.7% |
| First caption at (s) | 0.125 |
| Sentences | 30 |
| Words per sentence (mean) | 7.83 |
| Questions / exclamations | 1 / 0 |
| Numerals | 3 |
| Caption height (px at 1080 wide, median) | 80.0 |
| Caption centre (x%, y% of frame) | 49.9 / 78.8 |
| Mean OCR confidence | 94.6 |
| Captions under 75% OCR confidence | 1 |

| words on screen at once | captions |
|---|---|
| 1 | 4 |
| 2 | 47 |
| 3 | 28 |
| 4 | 12 |
| 5 | 1 |
| 6 | 0 |

### Full script

> He's being dragged toward a pit full of starving hunting dogs. The man who ordered it is the Sultan. He has served faithfully for 30 years. Jealous rivals whispered lies about him, and the Sultan believed every word. Throw him to the dogs. The old advisor doesn't beg. He asks for one thing. Give me ten days to put my affairs in order. The Sultan shrugs. Ten days. So the old man takes 100 gold coins and walks straight to the man who keeps the dogs. Let me take care of them. Just for ten days. The dog keeper thinks he's crazy, but he takes the gold every morning. The old man feeds the dogs. He washes them. He talks to them softly. The dogs stop growling. Then they start wagging. Day The whole court gathers to watch. His rivals are smiling. The guards throw him in. The dogs rush at him and start licking his face, jumping all over him like he's their best friend. The Sultan can't believe his eyes. What did you do to my dogs? The old man looks up. for 30 years and you threw me away over rumor. I served these dogs for ten days and they'll never forget it. The Sultan is ashamed. He pulls him out and hands over the men who lied about him and the old advisor. He lets every one of them go free.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-9.1 | 4 | 185.5 | 3.383 | 117.0 | 140.1 | -17.01 |
| 2 | 9.1-18.1 | 5 | 145.8 | 3.036 | 132.5 | 145.0 | -17.87 |
| 3 | 18.1-27.2 | 2 | 159.0 | 3.395 | 125.2 | 148.7 | -18.28 |
| 4 | 27.2-36.2 | 3 | 172.3 | 2.606 | 125.0 | 130.3 | -18.83 |
| 5 | 36.2-45.3 | 2 | 152.4 | 4.025 | 112.6 | 112.8 | -21.03 |
| 6 | 45.3-54.3 | 3 | 112.7 | 2.744 | 103.3 | 125.3 | -20.41 |
| 7 | 54.3-63.4 | 6 | 152.4 | 4.763 | 119.8 | 139.6 | -16.16 |
| 8 | 63.4-72.4 | 3 | 139.2 | 3.54 | 123.5 | 140.7 | -18.83 |
| 9 | 72.4-81.5 | 4 | 159.0 | 3.039 | 95.6 | 151.7 | -17.77 |
| 10 | 81.5-90.5 | 3 | 178.9 | 4.853 | 104.2 | 166.4 | -18.99 |

**First 3 seconds:** 1 shot(s), 11 words, mean motion 4.153. First sentence: "He's being dragged toward a pit full of starving hunting dogs." (first full stop at 3.958 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-4.29 | 4.292 | START | pull-out | 0.551 | -1.2/27.6 | WS | high | old adviser at pit edge, dogs below | stone pit, night | He's being dragged toward a pit full of starving hunting dogs. The man |
| 2 | 4.58-5.50 | 0.917 | WHIP | push-in | 1.614 | -19.1/15.0 | WS | back | adviser from behind facing Sultan's balcony | moon, night | who ordered it is the Sultan. |
| 3 | 5.58-7.25 | 1.667 | CUT | push-in | 1.375 | -2.5/6.1 | MS | low | Sultan (turban, moustache) on throne | gold throne | He has served faithfully |
| 4 | 7.54-9.62 | 2.083 | WHIP | push-in | 2.307 | 2.9/12.0 | CU | eye | adviser's lined face | blue | Jealous rivals |
| 5 | 9.79-10.75 | 0.958 | WHIP | tilt/crane camera-up | 1.126 | -2.8/19.5 | WS | back | back of head, Sultan on balcony | moon | whispered lies |
| 6 | 10.83-12.21 | 1.375 | CUT | push-in | 2.301 | 0.5/11.9 | MS | eye | Sultan with whispering rivals | throne | and the Sultan believed |
| 7 | 12.25-13.42 | 1.167 | CUT | push-in | 1.556 | -0.0/5.7 | ECU | eye | Sultan's eyes and moustache | - | every word. |
| 8 | 13.46-15.50 | 2.042 | CUT | push-in | 1.515 | -12.4/0.0 | MS | eye | Sultan ordering | throne | Throw him to the dogs. |
| 9 | 15.88-22.54 | 6.667 | WHIP | push-in | 1.703 | 1.8/11.4 | CU | eye | adviser raising one finger | blue | The old advisor doesn't beg. He asks for one thing. Give me ten days to put my affairs in order. |
| 10 | 22.67-25.46 | 2.792 | WHIP | push-in | 5.143 | -25.5/32.4 | MS | eye | Sultan shrugging | throne | The Sultan shrugs. Ten days. |
| 11 | 25.67-29.33 | 3.667 | WHIP | pull-out | 0.512 | -44.4/50.7 | MS | eye | adviser holding coin purse | blue room | So the old man takes 100 gold coins and walks straight to |
| 12 | 29.50-31.33 | 1.833 | WHIP | push-in | 1.624 | -17.9/4.9 | MS | back | dog keeper with dogs, over-shoulder | kennel bars | the man who keeps the dogs. |
| 13 | 31.38-34.50 | 3.125 | CUT | push-in | 1.792 | -6.1/2.1 | CU | eye | hand with glinting gold coin | bokeh | Let me take care of them. Just for ten days. |
| 14 | 34.79-36.83 | 2.042 | WHIP | static / subtle drift | 1.088 | -0.2/1.6 | MCU | eye | dog keeper's face | blue | The dog keeper thinks he's crazy, but |
| 15 | 36.96-38.67 | 1.708 | WHIP | push-in | 1.998 | -36.7/24.3 | WS | eye | adviser at kennel gate with keeper | stone yard | he takes the gold |
| 16 | 38.71-46.92 | 8.208 | DISSOLVE | push-in | 1.322 | -9.8/-4.7 | MS | eye | adviser washing a dog | kennel, night | every morning. The old man feeds the dogs. He washes them. He talks to them softly. The dogs stop growling. |
| 17 | 47.00-49.79 | 2.792 | CUT | pull-out | 0.779 | -22.6/-1.7 | MS | eye | dogs wagging, adviser arms open | gate, warm grille light | Then they start wagging. |
| 18 | 49.83-51.33 | 1.5 | CUT | pull-out | 0.79 | -0.7/-7.4 | MCU | eye | adviser, "Day 11" | moon | Day |
| 19 | 51.71-54.12 | 2.417 | ZOOM | pull-out | 0.468 | -3.8/-17.2 | EWS | high | arena pit packed with crowd | night | gathers to watch. His rivals |
| 20 | 54.58-55.92 | 1.333 | WHIP | pan/truck camera-right | 1.024 | -156.6/-0.1 | MCU | eye | rival smiling | orange | are smiling. |
| 21 | 56.00-56.83 | 0.833 | CUT | pan/truck camera-right | 1.001 | -25.0/-0.0 | MCU | low | rival in tall hat grinning | orange | The guards |
| 22 | 57.12-58.08 | 0.958 | WHIP | pan/truck camera-left | 0.952 | 33.1/13.6 | MS | eye | adviser held by guards | moon |  |
| 23 | 58.17-60.08 | 1.917 | WHIP | push-in | 1.8 | 82.5/-4.3 | WS | low | dogs charging at camera | pit, dust | The dogs rush at him and start |
| 24 | 60.42-62.08 | 1.667 | ZOOM | pull-out | 0.765 | 1.2/-12.4 | CU | eye | adviser laughing as dogs lick him | pit | jumping |
| 25 | 62.33-65.42 | 3.083 | ZOOM | push-in | 1.169 | -0.2/-0.9 | MS | top | dogs rolling playfully | pit floor | like he's their best friend. The Sultan can't |
| 26 | 65.83-69.62 | 3.792 | WHIP | pull-out | 0.426 | -0.5/-5.2 | CU | eye | Sultan shocked | throne | believe his eyes. What did you do to my dogs? |
| 27 | 69.96-71.29 | 1.333 | WHIP | static / subtle drift | 1.039 | 0.6/-0.9 | WS | back | Sultan looking down into pit | crowd, torches | The old man looks up. |
| 28 | 71.33-74.04 | 2.708 | CUT | pull-out | 0.685 | -0.4/-0.8 | CU | eye | adviser among dogs | blue | for 30 years |
| 29 | 74.21-76.33 | 2.125 | ZOOM | pull-out | 0.389 | -1.5/-0.9 | WS | high | pit with dogs, crowd rim | night | threw me away over rumor. |
| 30 | 76.38-76.54 | 0.167 | CUT | push-in | 1.717 | 2.0/-0.7 | WS | high | pit, dogs | night |  |
| 31 | 76.62-80.75 | 4.125 | CUT | push-in | 3.029 | -9.9/22.0 | MCU | eye | adviser smiling | blue | I served these dogs for ten days and they'll never forget it. |
| 32 | 80.92-82.88 | 1.958 | WHIP | push-in | 10.743 | 1.2/48.5 | MCU | eye | Sultan | throne | The Sultan is ashamed. |
| 33 | 83.08-84.00 | 0.917 | WHIP | pull-out | 0.496 | 27.9/-1.9 | MS | eye | Sultan pulling adviser out | pit edge | He pulls him out |
| 34 | 84.17-86.38 | 2.208 | WHIP | pan/truck camera-right | 1.052 | -149.5/9.3 | MS | eye | liars handed over, guard | stone wall | and hands over the men who lied about him |
| 35 | 86.46-90.54 | 4.083 | WHIP | pull-out | 0.245 | 25.2/-22.0 | WS | eye | adviser walking free with dogs | moon, night | and the old advisor. He lets every one of them go free. |
