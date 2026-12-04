# Video 6: History's Most Shameless Gold Digger

Measured over all **1926 frames** (80.33 s at 23.976 fps, 1080x1920, video 3532 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 22 |
| Shots per minute | 16.43 |
| Transitions | 21 |
| In-shot motion events (fast moves that are not cuts) | 14 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.498 | 2.516 | 0.209 | 0.963 | 3.441 | 5.969 | 11.845 |
| Transition length (frames) | 3.857 | 2.816 | 1.0 | 1.0 | 3.0 | 8.0 | 10.0 |

| shot length | shots |
|---|---|
| <1 s | 3 |
| 1-2 s | 4 |
| 2-3 s | 3 |
| 3-5 s | 8 |
| >=5 s | 4 |

| transition type | count | % |
|---|---|---|
| CUT | 8 | 38.1 |
| ZOOM | 6 | 28.6 |
| WHIP | 4 | 19.0 |
| DISSOLVE | 1 | 4.8 |
| FGWIPE | 1 | 4.8 |
| MORPH | 1 | 4.8 |

| whip/streak camera direction | count |
|---|---|
| down | 1 |
| left | 1 |
| right | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.846 | 3.805 | 0.009 | 0.607 | 2.471 | 10.07 | 24.773 |

| frames | % |
|---|---|
| Static (<0.3) | 2.4 |
| Slow (0.3-1.5) | 34.0 |
| Medium (1.5-4) | 31.0 |
| Fast (>=4) | 32.6 |
| Frames zooming in | 60.8 |
| Frames zooming out | 34.7 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 15 | 68.2 |
| pull-out | 7 | 31.8 |

Shots with >=15% push-in: **15**; with >=15% pull-out: **7**. Frames where the camera is scaling in: 56.0%, scaling out: 32.5%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **37** (23 in, 14 out) = 27.64 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 12.27 | 6.158 | 3.0 | 5.0 | 12.0 | 20.0 | 30.0 |
| Crash zoom total scale (x) | 2.992 | 4.98 | 0.059 | 0.169 | 1.633 | 5.273 | 28.358 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 3.97 | 6.074 | 0.122 | 0.587 | 1.623 | 12.959 | 25.917 |
| Zoom speed per shot (|%/s|) | 189.25 | 489.466 | 3.5 | 7.57 | 27.5 | 123.18 | 1980.9 |
| Camera roll (|deg| per frame) | 0.081 | 0.181 | 0.0 | 0.0 | 0.019 | 0.187 | 1.758 |
| Tracking inlier fraction | 0.653 | 0.278 | 0.0 | 0.237 | 0.693 | 0.991 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 97.529 | 33.209 | 12.914 | 55.514 | 97.135 | 140.104 | 193.569 |
| Contrast (luma SD) | 53.307 | 12.529 | 10.842 | 35.715 | 55.935 | 66.631 | 77.286 |
| Black point p1 | 8.66 | 10.635 | 0.0 | 1.0 | 5.0 | 20.0 | 84.0 |
| p5 | 22.728 | 18.683 | 0.0 | 5.0 | 21.0 | 48.0 | 160.0 |
| Median p50 | 94.586 | 43.98 | 10.0 | 43.0 | 85.0 | 166.0 | 206.0 |
| p95 | 184.338 | 39.893 | 16.0 | 125.0 | 200.0 | 216.0 | 237.0 |
| White point p99 | 201.862 | 31.976 | 21.0 | 154.5 | 213.0 | 227.0 | 253.0 |
| Dynamic range p99-p1 | 193.202 | 31.444 | 14.0 | 143.5 | 205.0 | 219.0 | 242.0 |
| % pixels in shadow (<50) | 27.107 | 21.817 | 0.004 | 5.232 | 22.761 | 56.818 | 99.404 |
| % pixels in highlight (>200) | 6.642 | 7.278 | 0.0 | 0.025 | 4.944 | 14.262 | 52.566 |
| % crushed (<8) | 4.207 | 5.735 | 0.0 | 0.473 | 1.694 | 14.289 | 28.745 |
| % clipped (>248) | 0.026 | 0.134 | 0.0 | 0.0 | 0.0 | 0.009 | 2.317 |
| Vignette (corner/centre luma) | 0.823 | 0.443 | 0.079 | 0.446 | 0.734 | 1.201 | 3.656 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 11.8 |
| Bright frames (mean luma >160) | 2.2 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom | 24.5 |
| bottom-right | 23.6 |
| bottom-left | 19.1 |
| left | 17.1 |
| right | 11.5 |
| top | 4.0 |
| top-left | 0.1 |
| top-right | 0.0 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #3C486D | 21.17 | 31.1 | 6.8 | -22.8 |
| #262838 | 15.68 | 16.7 | 4.8 | -10.3 |
| #060F16 | 14.43 | 4.0 | -0.3 | -4.4 |
| #E29D9A | 10.92 | 71.6 | 25.6 | 12.8 |
| #806F82 | 10.28 | 49.3 | 10.0 | -7.6 |
| #E6BE44 | 6.2 | 78.4 | 2.1 | 64.2 |
| #BB763F | 6.13 | 56.3 | 22.6 | 41.3 |
| #DCCAD5 | 5.98 | 83.5 | 8.4 | -2.0 |
| #6D462D | 5.44 | 33.9 | 14.8 | 22.8 |
| #3D5FB4 | 3.78 | 42.0 | 16.4 | -48.4 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 16.88 |
| 030-060 | 13.44 |
| 060-090 | 0.89 |
| 090-120 | 0.41 |
| 120-150 | 1.14 |
| 150-180 | 0.6 |
| 180-210 | 6.91 |
| 210-240 | 35.28 |
| 240-270 | 5.25 |
| 270-300 | 1.37 |
| 300-330 | 1.36 |
| 330-360 | 7.49 |
| neutral(<40 sat) | 8.99 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 134.217 | 30.952 | 53.504 | 101.288 | 130.022 | 167.225 | 254.289 |
| Colourfulness (Hasler-Susstrunk) | 71.757 | 20.842 | 18.1 | 41.565 | 71.095 | 97.915 | 135.61 |
| Neutral pixels % | 10.028 | 8.447 | 0.06 | 1.48 | 8.15 | 22.72 | 51.83 |
| Warmth R-B | 11.464 | 32.436 | -82.148 | -27.828 | 6.734 | 55.652 | 135.645 |
| Lab a* (green- / magenta+) | 9.387 | 4.496 | -1.038 | 4.251 | 9.253 | 13.685 | 35.966 |
| Lab b* (blue- / yellow+) | 0.298 | 11.192 | -33.217 | -12.28 | -1.67 | 15.473 | 49.064 |
| Shadow tint a* | 3.469 | 4.155 | -6.149 | -0.992 | 3.395 | 8.487 | 20.773 |
| Shadow tint b* | -9.803 | 7.63 | -31.75 | -19.495 | -10.702 | 1.565 | 22.176 |
| Highlight tint a* | 13.128 | 5.408 | -0.722 | 5.732 | 13.627 | 19.328 | 36.072 |
| Highlight tint b* | 25.785 | 17.361 | -21.548 | 7.486 | 22.734 | 46.945 | 75.896 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 3.633 | 1.769 | 0.065 | 1.261 | 3.521 | 5.572 | 12.411 |
| Sharpness (Laplacian var @270w) | 1749.088 | 1282.013 | 2.422 | 388.996 | 1454.647 | 3616.659 | 7434.871 |
| Centre/background sharpness ratio | 146.558 | 364.368 | 0.222 | 1.526 | 15.523 | 345.681 | 3419.159 |
| Visual weight x (0 left, 1 right) | 0.485 | 0.057 | 0.114 | 0.412 | 0.49 | 0.546 | 0.832 |
| Visual weight y (0 top, 1 bottom) | 0.503 | 0.077 | 0.251 | 0.394 | 0.505 | 0.599 | 0.736 |
| Mirror symmetry (-1..1) | 0.338 | 0.29 | -0.496 | -0.052 | 0.337 | 0.718 | 0.928 |

Frames with visual weight in the centre third horizontally: **98.1%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -17.4 |
| Loudness range (LU) | 3.7 |
| True peak (dBFS) | -1.1 |
| RMS mean / p10 / p90 (dBFS) | -20.65 / -30.96 / -13.18 |
| Silences >=150 ms below -40 dBFS | 0 (0 s) |
| Sound onsets per second | 4.628 |
| Strong onsets (top 5%) per second | 1.256 |
| Tempo estimate (BPM) | 123.0 |
| Spectral centroid (Hz) | 2189.2 |
| Verified transitions within 2 frames of a sound onset | 61.9% (chance 65.8%) |
| Verified transitions within 2 frames of a strong onset | 19.0% (chance 19.6%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 1.83 |
| bass_60_250 | 52.09 |
| low_mid_250_500 | 25.46 |
| mid_500_2k | 14.97 |
| upper_mid_2k_4k | 2.06 |
| presence_4k_6k | 1.05 |
| air_6k_11k | 2.53 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 78 |
| Words | 207 |
| Words per minute | 155.9 |
| Words per caption (mean) | 2.65 |
| Caption on-screen time mean / median (s) | 0.909 / 0.876 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 88.3% |
| First caption at (s) | 0.167 |
| Sentences | 16 |
| Words per sentence (mean) | 12.94 |
| Questions / exclamations | 0 / 0 |
| Numerals | 1 |
| Caption height (px at 1080 wide, median) | 79.0 |
| Caption centre (x%, y% of frame) | 50.0 / 79.95 |
| Mean OCR confidence | 94.5 |
| Captions under 75% OCR confidence | 1 |

| words on screen at once | captions |
|---|---|
| 1 | 6 |
| 2 | 29 |
| 3 | 29 |
| 4 | 14 |
| 5 | 0 |
| 6 | 0 |

### Full script

> She turned down princes and kings, then handed a scrap of paper to a penniless manipulator, asking him to marry her. At 43, she was Europe's richest heiress and the king's cousin. But he was only money and status was a cruel player, pulling women in, then going cold. He went after her slowly, not as a lover but as her 'honest friend. He listened to her for hours, gave her advice and swore he wanted nothing for himself. he showed her no interest while charming other women right in front of her, and she fell head over heels for him. So she proposed. The king said yes until the court snapped, and he' canceled it three days before the wedding. A year later, the king locked him in an alpine prison. His crime insulting the king's mistress and being bait for his cousin's fortune. Outside, she fought ten years trading royal lands to free him. He walked out, gambled her money and cheated on her. She threw him out, made him crawl the castle hall on his knees, then banned him forever on her deathbed. He came knocking for her fortune. The door never opened. He walked away with a castle. She walked away from him.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-8.0 | 2 | 156.9 | 5.158 | 105.0 | 123.4 | -20.36 |
| 2 | 8.0-16.1 | 3 | 134.4 | 4.382 | 114.4 | 150.5 | -19.46 |
| 3 | 16.1-24.1 | 1 | 179.3 | 3.098 | 90.9 | 122.6 | -20.41 |
| 4 | 24.1-32.1 | 0 | 141.9 | 3.954 | 113.2 | 132.0 | -21.3 |
| 5 | 32.1-40.2 | 2 | 164.3 | 3.208 | 119.6 | 115.1 | -20.47 |
| 6 | 40.2-48.2 | 4 | 209.1 | 7.037 | 106.6 | 135.6 | -18.83 |
| 7 | 48.2-56.2 | 2 | 134.4 | 6.181 | 78.2 | 128.4 | -18.89 |
| 8 | 56.2-64.3 | 4 | 149.4 | 4.61 | 121.0 | 107.4 | -20.24 |
| 9 | 64.3-72.3 | 2 | 156.9 | 2.071 | 76.6 | 152.0 | -21.13 |
| 10 | 72.3-80.3 | 2 | 119.5 | 1.854 | 50.0 | 174.9 | -25.28 |

**First 3 seconds:** 1 shot(s), 8 words, mean motion 6.187. First sentence: "She turned down princes and kings, then handed a scrap of paper to a penniless manipulator, asking him to marry her." (first full stop at 8.133 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-4.67 | 4.671 | START | push-in | 2.715 | -64.3/-19.2 | WS | eye | princess in ermine before throne, suitor | throne room, window shafts | She turned down princes and kings, then handed a scrap of paper to a penniless |
| 2 | 4.75-8.76 | 4.004 | CUT | push-in | 25.917 | 81.0/41.7 | MS | eye | princess, hands folded | ermine, throne | manipulator, asking him to marry her. At 43, |
| 3 | 9.18-13.30 | 4.129 | MORPH | pull-out | 0.122 | -36.1/-17.5 | MS | eye | princess and king behind gold pile | gold foreground | she was Europe's richest heiress and the king's cousin. But he was |
| 4 | 13.64-16.02 | 2.377 | ZOOM | push-in | 3.881 | -2.5/-0.7 | CU | eye | suitor (tricorn, long hair) behind gold | gold coins foreground | money and status |
| 5 | 16.06-20.44 | 4.379 | CUT | push-in | 1.359 | 17.7/0.3 | MS | eye | suitor pulling woman close | court | was a cruel player, pulling women in, then going cold. He went after her |
| 6 | 20.48-32.32 | 11.845 | FGWIPE | push-in | 3.745 | -70.2/-14.4 | MS | back | princess and suitor in gallery | tall windows, pink light | slowly, not as a lover but as her 'honest friend. He listened to her for hours, gave her advice and swore he wanted nothing for himself. he showed her |
| 7 | 32.37-38.37 | 6.006 | CUT | push-in | 2.152 | -11.8/7.7 | MCU | eye | suitor grinning, courtiers behind | court | no interest while charming other women right in front of her, and she fell head over heels for him. |
| 8 | 38.62-41.38 | 2.753 | ZOOM | pull-out | 0.675 | 2.8/29.9 | WS | eye | king on throne, princess, suitor | throne dais | So she proposed. The king said yes |
| 9 | 41.54-42.92 | 1.376 | ZOOM | pull-out | 0.469 | -1.6/-40.9 | EWS | high | throne room, red carpet, court | bright | until the court snapped, |
| 10 | 43.34-45.96 | 2.628 | ZOOM | pull-out | 0.588 | 39.0/-23.9 | MS | eye | princess, wedding dress, suitor | throne | and he' canceled it three days before the wedding. |
| 11 | 46.13-47.01 | 0.876 | WHIP | pull-out | 0.636 | 1.8/4.0 | MCU | low | suitor in chair, shocked | interior |  |
| 12 | 47.13-53.39 | 6.256 | ZOOM | pull-out | 0.587 | -282.9/-64.9 | MS | eye | suitor behind prison bars | cell, shadow bars | in an alpine prison. His crime insulting the king's mistress and being bait |
| 13 | 53.59-54.60 | 1.001 | ZOOM | pull-out | 0.742 | 0.3/-3.2 | MS | eye | dark figure crouched, candle | dungeon, candle light | for his cousin's fortune. |
| 14 | 54.80-58.31 | 3.503 | DISSOLVE | push-in | 2.453 | 135.9/-0.5 | MS | high | princess writing letters by candelabra | study, candle | Outside, she fought ten years trading royal |
| 15 | 58.43-58.64 | 0.209 | WHIP | push-in | 1.886 | 9.8/14.0 | INS | eye | dark wooden panel | dark | lands to free him. |
| 16 | 58.68-59.64 | 0.959 | CUT | push-in | 13.795 | -0.2/1.6 | WS | eye | palace façade in snow | winter daylight |  |
| 17 | 59.73-63.60 | 3.879 | CUT | push-in | 14.222 | 28.5/29.2 | MS | eye | suitor old, with two women | blue interior | He walked out, gambled her money and cheated on her. |
| 18 | 63.65-69.28 | 5.631 | CUT | push-in | 5.437 | -1.4/5.1 | WS | eye | old suitor kneeling, princess in doorway | corridor, chandelier | She threw him out, made him crawl the castle hall on his knees, then banned him forever |
| 19 | 69.53-70.95 | 1.418 | WHIP | push-in | 1.225 | 15.4/0.7 | WS | eye | princess on deathbed, canopy bed | dark room, candle | on her deathbed. |
| 20 | 71.15-72.32 | 1.168 | WHIP | push-in | 2.289 | -38.8/1.1 | MS | back | old suitor knocking on door | dark | He came knocking for her |
| 21 | 72.41-75.78 | 3.378 | CUT | push-in | 1.279 | -25.0/1.5 | CU | high | princess dying, eyes closed | bed, blue night | fortune. The door never opened. He walked away |
| 22 | 75.83-80.33 | 4.504 | CUT | push-in | 1.166 | 21.9/-0.4 | WS | eye | old suitor walking away down corridor | dark, light pool | with a castle. She walked away from him. |
