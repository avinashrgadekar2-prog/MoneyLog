# Video 13: The Most Dangerous Man Is A Dad

Measured over all **2844 frames** (118.618 s at 23.976 fps, 1080x1920, video 2660 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 31 |
| Shots per minute | 15.68 |
| Transitions | 30 |
| In-shot motion events (fast moves that are not cuts) | 34 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.658 | 2.218 | 0.876 | 1.126 | 3.378 | 6.048 | 11.053 |
| Transition length (frames) | 4.167 | 3.76 | 1.0 | 1.0 | 2.5 | 9.0 | 15.0 |

| shot length | shots |
|---|---|
| <1 s | 1 |
| 1-2 s | 7 |
| 2-3 s | 6 |
| 3-5 s | 8 |
| >=5 s | 9 |

| transition type | count | % |
|---|---|---|
| WHIP | 14 | 46.7 |
| CUT | 13 | 43.3 |
| DISSOLVE | 1 | 3.3 |
| FGWIPE | 1 | 3.3 |
| ZOOM | 1 | 3.3 |

| whip/streak camera direction | count |
|---|---|
| left | 6 |
| right | 6 |
| down | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 2.763 | 3.064 | 0.004 | 0.223 | 1.527 | 7.078 | 20.876 |

| frames | % |
|---|---|
| Static (<0.3) | 12.2 |
| Slow (0.3-1.5) | 37.4 |
| Medium (1.5-4) | 25.7 |
| Fast (>=4) | 24.7 |
| Frames zooming in | 51.6 |
| Frames zooming out | 29.2 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 20 | 64.5 |
| pull-out | 5 | 16.1 |
| static camera, subject motion | 3 | 9.7 |
| static / subtle drift | 2 | 6.5 |
| pan/truck camera-right | 1 | 3.2 |

Shots with >=15% push-in: **20**; with >=15% pull-out: **5**. Frames where the camera is scaling in: 40.8%, scaling out: 19.5%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **37** (28 in, 9 out) = 18.72 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 9.054 | 4.964 | 3.0 | 3.0 | 8.0 | 14.8 | 25.0 |
| Crash zoom total scale (x) | 2.103 | 1.519 | 0.074 | 0.426 | 1.766 | 3.884 | 7.149 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 10.718 | 43.836 | 0.03 | 0.487 | 2.042 | 5.535 | 250.418 |
| Zoom speed per shot (|%/s|) | 42.055 | 57.377 | 0.3 | 3.1 | 27.5 | 65.2 | 319.3 |
| Camera roll (|deg| per frame) | 0.07 | 0.186 | 0.0 | 0.0 | 0.009 | 0.209 | 3.391 |
| Tracking inlier fraction | 0.653 | 0.289 | 0.0 | 0.198 | 0.688 | 0.996 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 85.642 | 23.772 | 14.752 | 57.433 | 84.833 | 110.607 | 166.572 |
| Contrast (luma SD) | 47.369 | 11.732 | 6.238 | 33.818 | 45.457 | 64.003 | 83.517 |
| Black point p1 | 11.751 | 13.653 | 0.0 | 0.0 | 7.0 | 28.0 | 105.0 |
| p5 | 20.259 | 19.611 | 0.0 | 4.0 | 14.0 | 50.0 | 119.0 |
| Median p50 | 82.537 | 31.95 | 3.0 | 37.65 | 86.0 | 124.0 | 185.0 |
| p95 | 166.765 | 30.867 | 28.0 | 127.0 | 168.0 | 209.0 | 251.0 |
| White point p99 | 193.596 | 27.794 | 66.0 | 163.0 | 192.0 | 233.0 | 253.0 |
| Dynamic range p99-p1 | 181.845 | 30.305 | 11.0 | 149.0 | 182.0 | 221.0 | 250.0 |
| % pixels in shadow (<50) | 29.717 | 18.458 | 0.0 | 4.895 | 27.175 | 55.711 | 98.927 |
| % pixels in highlight (>200) | 2.05 | 3.551 | 0.0 | 0.002 | 0.594 | 7.518 | 21.146 |
| % crushed (<8) | 4.06 | 6.284 | 0.0 | 0.244 | 1.099 | 12.256 | 73.615 |
| % clipped (>248) | 0.098 | 0.57 | 0.0 | 0.0 | 0.0 | 0.006 | 5.968 |
| Vignette (corner/centre luma) | 0.98 | 0.536 | 0.11 | 0.421 | 0.877 | 1.508 | 4.517 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 11.3 |
| Bright frames (mean luma >160) | 0.7 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom-right | 19.8 |
| top | 19.1 |
| right | 16.5 |
| top-left | 14.2 |
| bottom | 10.8 |
| left | 7.2 |
| bottom-left | 6.5 |
| top-right | 5.9 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #405D99 | 18.49 | 40.3 | 8.2 | -35.4 |
| #16243A | 14.38 | 14.2 | 2.6 | -15.2 |
| #061110 | 13.36 | 4.6 | -2.4 | -0.1 |
| #28406F | 13.27 | 27.6 | 7.4 | -29.6 |
| #697AAD | 8.64 | 51.9 | 7.4 | -28.8 |
| #A26D67 | 7.89 | 51.5 | 20.9 | 12.5 |
| #E28D6C | 7.43 | 66.9 | 29.4 | 31.9 |
| #5A4740 | 7.12 | 32.1 | 7.8 | 7.6 |
| #E7C5A2 | 4.76 | 81.9 | 7.3 | 22.0 |
| #A29EB7 | 4.65 | 66.4 | 6.8 | -11.7 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 15.91 |
| 030-060 | 4.32 |
| 060-090 | 0.7 |
| 090-120 | 1.65 |
| 120-150 | 3.44 |
| 150-180 | 2.52 |
| 180-210 | 6.7 |
| 210-240 | 50.62 |
| 240-270 | 2.16 |
| 270-300 | 0.83 |
| 300-330 | 1.12 |
| 330-360 | 4.87 |
| neutral(<40 sat) | 5.15 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 135.649 | 25.281 | 50.188 | 104.302 | 133.796 | 167.51 | 230.446 |
| Colourfulness (Hasler-Susstrunk) | 65.293 | 15.426 | 17.18 | 44.402 | 67.385 | 84.17 | 101.2 |
| Neutral pixels % | 5.121 | 5.2 | 0.0 | 0.73 | 3.175 | 13.08 | 46.63 |
| Warmth R-B | -16.729 | 33.305 | -121.197 | -54.039 | -21.335 | 26.53 | 70.277 |
| Lab a* (green- / magenta+) | 7.976 | 4.21 | -4.69 | 3.063 | 7.334 | 13.169 | 21.794 |
| Lab b* (blue- / yellow+) | -9.281 | 11.405 | -46.593 | -22.418 | -10.251 | 5.596 | 19.317 |
| Shadow tint a* | 2.564 | 4.216 | -8.898 | -2.075 | 2.193 | 8.114 | 17.222 |
| Shadow tint b* | -11.05 | 10.206 | -43.013 | -25.472 | -8.824 | 0.099 | 14.773 |
| Highlight tint a* | 12.72 | 10.315 | -16.269 | 0.768 | 10.229 | 27.46 | 35.263 |
| Highlight tint b* | 24.03 | 19.17 | -23.01 | -0.893 | 22.734 | 49.119 | 77.213 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.36 | 1.208 | 0.08 | 0.958 | 2.226 | 3.996 | 7.861 |
| Sharpness (Laplacian var @270w) | 1170.412 | 750.524 | 1.333 | 325.497 | 1012.63 | 2261.542 | 3479.449 |
| Centre/background sharpness ratio | 148.807 | 612.793 | 0.008 | 1.799 | 12.097 | 361.631 | 8375.082 |
| Visual weight x (0 left, 1 right) | 0.504 | 0.071 | 0.072 | 0.437 | 0.506 | 0.568 | 0.924 |
| Visual weight y (0 top, 1 bottom) | 0.477 | 0.067 | 0.089 | 0.4 | 0.473 | 0.56 | 0.966 |
| Mirror symmetry (-1..1) | 0.361 | 0.261 | -0.364 | 0.036 | 0.366 | 0.716 | 0.966 |

Frames with visual weight in the centre third horizontally: **95.9%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -17.4 |
| Loudness range (LU) | 4.7 |
| True peak (dBFS) | 0.1 |
| RMS mean / p10 / p90 (dBFS) | -19.54 / -27.37 / -12.89 |
| Silences >=150 ms below -40 dBFS | 1 (0.417 s) |
| Sound onsets per second | 5.309 |
| Strong onsets (top 5%) per second | 1.314 |
| Tempo estimate (BPM) | 136.0 |
| Spectral centroid (Hz) | 2052.2 |
| Verified transitions within 2 frames of a sound onset | 70.0% (chance 74.5%) |
| Verified transitions within 2 frames of a strong onset | 10.0% (chance 21.2%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 14.21 |
| bass_60_250 | 50.46 |
| low_mid_250_500 | 17.61 |
| mid_500_2k | 12.9 |
| upper_mid_2k_4k | 1.54 |
| presence_4k_6k | 1.02 |
| air_6k_11k | 2.15 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 126 |
| Words | 316 |
| Words per minute | 161.0 |
| Words per caption (mean) | 2.51 |
| Caption on-screen time mean / median (s) | 0.811 / 0.751 |
| Gap between captions (median s) | 0.084 |
| Runtime covered by captions | 86.2% |
| First caption at (s) | 0.125 |
| Sentences | 44 |
| Words per sentence (mean) | 7.18 |
| Questions / exclamations | 2 / 2 |
| Numerals | 7 |
| Caption height (px at 1080 wide, median) | 78.5 |
| Caption centre (x%, y% of frame) | 50.0 / 79.1 |
| Mean OCR confidence | 94.3 |
| Captions under 75% OCR confidence | 3 |

| words on screen at once | captions |
|---|---|
| 1 | 6 |
| 2 | 60 |
| 3 | 51 |
| 4 | 8 |
| 5 | 1 |
| 6 | 0 |

### Full script

> He jumps onto a stranger's yacht and smashes his shoulder into the door. Over and over. if the owners come back now, he's not walking off this boat alive. 26 days earlier, a 14 year old girl steps outside her house. A strange car pulls up. A grown man is at the wheel. He drives off with her. She's gone. Frank Gervasi is. Her dad is terrified. Every day he drives up and down the island with her picture, begging for help. He offers $15,000 to anyone who brings her home. Meanwhile, police say that man trades her to other men for money and drugs. They keep her drugged. They do terrible things to her. Now she's hidden on a yacht behind a net, and the owner is about to sail away with the dad's little girl on board. Then on day 26, a woman calls. Your daughter boat. I'm too scared to go near it. Those are very dangerous men. He calls the police, but he gets there first. He is furious. He does not wait. He hits the door. It bursts open. Dark. Silent. Every room is empty. Then at the very back, behind the net, something moves. Oh my God! Dad! What are you doing here? She throws her arms around him. He doesn't let go. Minutes later, the police pull up. So does the yacht's owner. Drunk. , Right into their arms. But how did the woman on the phone know she is one of them? The night before, she traded his daughter to a drug dealer. Then she called for the $15,000. She doesn't get a She gets 12 years in prison. 13 people end up in handcuffs. The yacht owner and the man accused of taking her now face life in prison. She said they were very dangerous men. But the most dangerous man on that dock was a dad.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-11.9 | 3 | 161.9 | 3.895 | 84.0 | 148.3 | -17.86 |
| 2 | 11.9-23.7 | 5 | 166.9 | 1.855 | 103.2 | 119.5 | -18.66 |
| 3 | 23.7-35.6 | 4 | 141.6 | 2.479 | 99.4 | 121.2 | -18.63 |
| 4 | 35.6-47.4 | 2 | 187.2 | 3.049 | 77.9 | 130.9 | -19.5 |
| 5 | 47.4-59.3 | 3 | 156.8 | 2.816 | 88.6 | 138.4 | -16.03 |
| 6 | 59.3-71.2 | 3 | 146.7 | 4.104 | 72.5 | 150.8 | -18.35 |
| 7 | 71.2-83.0 | 2 | 146.7 | 2.999 | 76.2 | 131.8 | -23.25 |
| 8 | 83.0-94.9 | 3 | 172.0 | 2.572 | 80.6 | 159.0 | -20.9 |
| 9 | 94.9-106.8 | 4 | 151.7 | 3.497 | 91.7 | 130.6 | -20.32 |
| 10 | 106.8-118.6 | 2 | 166.9 | 2.787 | 82.3 | 126.0 | -21.77 |

**First 3 seconds:** 1 shot(s), 10 words, mean motion 6.38. First sentence: "He jumps onto a stranger's yacht and smashes his shoulder into the door." (first full stop at 4.421 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-6.17 | 6.173 | START | push-in | 2.089 | -38.4/-14.5 | MCU | low | biker dad (shaved head, grey beard, leather jacket) leaping | harbour, dusk | He jumps onto a stranger's yacht and smashes his shoulder into the door. Over and over. |
| 2 | 6.30-10.51 | 4.213 | WHIP | pull-out | 0.487 | -51.0/-1.7 | WS | high | yacht at dock under moon | night harbour | come back now, he's not walking off this boat alive. 26 days earlier, |
| 3 | 10.55-16.02 | 5.464 | DISSOLVE | push-in | 4.592 | -124.5/-4.8 | WS | eye | teen girl outside house, Christmas lights | winter evening | a 14 year old girl steps outside her house. A strange car |
| 4 | 16.06-18.73 | 2.669 | CUT | push-in | 2.669 | -6.2/-1.6 | MS | eye | girl walking to car | street, fog | pulls up. A grown man is at the wheel. |
| 5 | 18.77-20.69 | 1.919 | CUT | static camera, subject motion | 0.988 | 11.3/6.2 | MS | back | girl at car | house lights | He drives off with her. She's gone. |
| 6 | 20.73-21.61 | 0.876 | CUT | static camera, subject motion | 0.901 | 3.8/-1.6 | MS | eye | girl in car with man | car interior |  |
| 7 | 21.77-22.90 | 1.126 | WHIP | pull-out | 0.452 | 43.9/4.1 | WS | eye | car tail lights driving off | foggy road | Frank Gervasi is. |
| 8 | 22.94-24.02 | 1.084 | CUT | push-in | 4.73 | -0.9/11.0 | WS | eye | pickup on empty road | dawn, fog | Her dad |
| 9 | 24.07-27.07 | 3.003 | CUT | push-in | 4.513 | 2.7/30.0 | MCU | eye | dad gripping wheel | truck cab | is terrified. Every day he drives up |
| 10 | 27.40-29.53 | 2.127 | WHIP | push-in | 2.008 | 31.4/-9.1 | WS | eye | blue pickup by sea | sunset | the island with her picture, begging for help. |
| 11 | 29.66-33.03 | 3.378 | FGWIPE | push-in | 1.496 | -17.7/2.4 | MS | eye | dad holding missing poster | truck window, night | He offers $15,000 to anyone |
| 12 | 33.08-35.99 | 2.92 | CUT | static / subtle drift | 1.092 | 0.7/0.9 | MS | eye | old couple, police | night street | who brings her home. Meanwhile, police say that |
| 13 | 36.04-42.83 | 6.798 | CUT | push-in | 8.574 | 13.1/-0.8 | MS | eye | drug handoff, girl in background | night, rain | man trades her to other men for money and drugs. They keep her drugged. They do terrible things to her. |
| 14 | 43.29-48.72 | 5.422 | WHIP | push-in | 3.73 | -159.4/117.2 | CU | eye | girl behind net | pink net foreground | Now she's hidden on a yacht behind a net, and the owner is about to sail away with the dad's |
| 15 | 48.84-52.39 | 3.545 | CUT | pull-out | 0.03 | -11.3/16.6 | MS | eye | drunk yacht captain at wheel | moon | little girl on board. Then on day 26, |
| 16 | 52.47-53.68 | 1.21 | ZOOM | pull-out | 0.727 | -3.1/-5.7 | MS | eye | dad's fist on table, phone | diner | a woman calls. |
| 17 | 54.01-60.02 | 6.006 | WHIP | push-in | 3.389 | -38.1/2.3 | MS | eye | woman on phone in diner | neon diner | Your daughter boat. I'm too scared to go near it. Those are very dangerous men. He calls |
| 18 | 60.06-63.77 | 3.712 | CUT | pan/truck camera-right | 1.111 | -192.9/42.0 | MS | eye | dad running | street, night | the police, but he gets there first. He is furious. |
| 19 | 64.15-70.11 | 5.964 | WHIP | push-in | 3.516 | 11.9/5.4 | MS | eye | dad bursting through door | doorway | He does not wait. He hits the door. It bursts open. Dark. Silent. Every room |
| 20 | 70.15-81.21 | 11.053 | CUT | push-in | 250.418 | 45.8/-25.5 | CU | eye | girl behind net, eyes | net blur | is empty. Then at the very back, behind the net, something moves. Oh my God! Dad! What are you doing here? She throws her |
| 21 | 81.29-82.37 | 1.084 | WHIP | push-in | 1.35 | -1.8/17.6 | MS | eye | girl hugs dad | cabin | arms around him. |
| 22 | 82.46-83.67 | 1.21 | CUT | static camera, subject motion | 1.043 | 3.8/-1.0 | CU | eye | dad crying, holding daughter | - | He doesn't let go. |
| 23 | 83.71-85.84 | 2.127 | CUT | push-in | 5.535 | 38.5/5.5 | WS | eye | police car arrives | dock, moon | Minutes later, the police pull up. |
| 24 | 86.04-91.26 | 5.214 | WHIP | push-in | 2.81 | 16.6/3.8 | MS | eye | captain drunk with bottle | dock | So does the yacht's owner. Drunk. , Right into their arms. But how did the woman on |
| 25 | 91.59-95.43 | 3.837 | WHIP | push-in | 3.869 | -10.6/25.5 | MS | eye | woman informant | diner, lamp | the phone know she is one of them? The night before, |
| 26 | 95.80-97.76 | 1.96 | WHIP | static / subtle drift | 0.993 | -2.2/-0.4 | WS | eye | man, girl, woman outside motel | night | his daughter to a drug dealer. |
| 27 | 98.10-100.64 | 2.544 | WHIP | push-in | 3.216 | -0.9/18.1 | MCU | eye | informant wiping tear | diner | Then she called for the $15,000. |
| 28 | 100.68-104.86 | 4.171 | CUT | push-in | 1.426 | 41.0/-0.7 | MCU | eye | informant behind bars | cell | She doesn't get a She gets 12 years in prison. |
| 29 | 105.48-107.73 | 2.252 | WHIP | pull-out | 0.208 | -221.2/-4.1 | MS | eye | three suspects handcuffed | jail | end up in handcuffs. The yacht owner |
| 30 | 108.07-114.11 | 6.048 | WHIP | push-in | 2.042 | -58.1/0.4 | MS | eye | captain behind bars | cell | and the man accused of taking her now face life in prison. She said they were very dangerous men. |
| 31 | 114.32-118.62 | 4.296 | WHIP | push-in | 12.269 | -158.3/53.4 | MCU | eye | dad holding daughter | sunset dock | But the most dangerous man on that dock was a dad. |
