# Video 7: How 22 Orphans Saved Millions of Lives

Measured over all **2091 frames** (87.125 s at 24.0 fps, 1080x1920, video 3014 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 22 |
| Shots per minute | 15.15 |
| Transitions | 21 |
| In-shot motion events (fast moves that are not cuts) | 9 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.877 | 2.871 | 0.625 | 1.008 | 3.521 | 6.55 | 13.833 |
| Transition length (frames) | 2.095 | 1.688 | 1.0 | 1.0 | 1.0 | 4.0 | 8.0 |

| shot length | shots |
|---|---|
| <1 s | 3 |
| 1-2 s | 4 |
| 2-3 s | 3 |
| 3-5 s | 6 |
| >=5 s | 6 |

| transition type | count | % |
|---|---|---|
| CUT | 13 | 61.9 |
| WHIP | 6 | 28.6 |
| WIPE | 1 | 4.8 |
| ZOOM | 1 | 4.8 |

| whip/streak camera direction | count |
|---|---|
| right | 3 |
| up | 1 |
| left | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.271 | 4.054 | 0.006 | 0.287 | 1.364 | 8.885 | 24.198 |

| frames | % |
|---|---|
| Static (<0.3) | 11.2 |
| Slow (0.3-1.5) | 40.7 |
| Medium (1.5-4) | 21.1 |
| Fast (>=4) | 27.0 |
| Frames zooming in | 54.3 |
| Frames zooming out | 41.3 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 11 | 50.0 |
| pull-out | 8 | 36.4 |
| pan/truck camera-right | 1 | 4.5 |
| tilt/crane camera-up | 1 | 4.5 |
| static / subtle drift | 1 | 4.5 |

Shots with >=15% push-in: **11**; with >=15% pull-out: **8**. Frames where the camera is scaling in: 54.3%, scaling out: 33.3%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **31** (17 in, 14 out) = 21.35 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 11.548 | 8.265 | 3.0 | 4.0 | 9.0 | 22.0 | 42.0 |
| Crash zoom total scale (x) | 7.997 | 31.573 | 0.032 | 0.229 | 1.248 | 4.623 | 178.765 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 6.81 | 23.876 | 0.137 | 0.255 | 1.356 | 5.392 | 116.005 |
| Zoom speed per shot (|%/s|) | 36.218 | 42.244 | 3.4 | 13.02 | 28.35 | 63.47 | 206.0 |
| Camera roll (|deg| per frame) | 0.064 | 0.122 | 0.0 | 0.0 | 0.014 | 0.19 | 2.356 |
| Tracking inlier fraction | 0.703 | 0.294 | 0.0 | 0.218 | 0.801 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 121.139 | 33.816 | 33.896 | 63.696 | 131.817 | 153.939 | 213.288 |
| Contrast (luma SD) | 50.124 | 10.763 | 19.363 | 35.675 | 52.877 | 62.428 | 73.716 |
| Black point p1 | 21.717 | 13.765 | 4.0 | 9.0 | 18.0 | 37.0 | 119.0 |
| p5 | 39.221 | 20.764 | 8.0 | 16.0 | 36.0 | 69.0 | 139.0 |
| Median p50 | 127.632 | 44.748 | 25.0 | 55.0 | 144.0 | 178.0 | 236.0 |
| p95 | 192.055 | 34.963 | 84.0 | 129.0 | 199.0 | 224.0 | 247.0 |
| White point p99 | 210.755 | 27.332 | 111.0 | 180.0 | 219.0 | 236.0 | 248.0 |
| Dynamic range p99-p1 | 189.038 | 25.529 | 104.0 | 153.0 | 196.0 | 212.0 | 231.0 |
| % pixels in shadow (<50) | 16.742 | 19.597 | 0.0 | 1.73 | 8.387 | 46.363 | 86.162 |
| % pixels in highlight (>200) | 7.676 | 8.707 | 0.0 | 0.278 | 4.711 | 21.573 | 77.681 |
| % crushed (<8) | 0.304 | 0.412 | 0.0 | 0.0 | 0.232 | 0.425 | 3.294 |
| % clipped (>248) | 0.009 | 0.052 | 0.0 | 0.0 | 0.0 | 0.004 | 0.85 |
| Vignette (corner/centre luma) | 0.999 | 0.344 | 0.204 | 0.545 | 0.983 | 1.338 | 3.678 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 6.6 |
| Bright frames (mean luma >160) | 4.1 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top | 37.7 |
| top-right | 22.8 |
| top-left | 12.8 |
| right | 7.8 |
| left | 7.1 |
| bottom | 4.8 |
| bottom-left | 4.0 |
| bottom-right | 3.1 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #ED9C92 | 20.27 | 72.4 | 29.8 | 18.5 |
| #F0CCAB | 11.44 | 84.4 | 8.1 | 21.3 |
| #17171F | 9.84 | 8.3 | 3.0 | -4.6 |
| #4F3D3F | 9.56 | 28.0 | 8.6 | 2.7 |
| #9BA1B5 | 9.34 | 66.6 | 2.9 | -10.9 |
| #242E4A | 9.28 | 19.5 | 5.8 | -18.7 |
| #C27B59 | 8.89 | 58.7 | 24.3 | 30.3 |
| #847688 | 8.3 | 51.5 | 9.9 | -7.5 |
| #7E544F | 7.32 | 40.3 | 17.9 | 10.4 |
| #394F89 | 5.77 | 34.7 | 11.0 | -34.4 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 30.16 |
| 030-060 | 12.17 |
| 060-090 | 0.17 |
| 090-120 | 0.23 |
| 120-150 | 0.38 |
| 150-180 | 0.68 |
| 180-210 | 1.16 |
| 210-240 | 24.95 |
| 240-270 | 2.52 |
| 270-300 | 1.01 |
| 300-330 | 2.27 |
| 330-360 | 13.62 |
| neutral(<40 sat) | 10.68 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 102.948 | 12.742 | 46.34 | 89.356 | 101.71 | 119.777 | 158.039 |
| Colourfulness (Hasler-Susstrunk) | 66.228 | 14.903 | 25.08 | 44.16 | 67.41 | 83.95 | 103.19 |
| Neutral pixels % | 10.74 | 7.633 | 0.1 | 3.17 | 8.81 | 21.89 | 48.46 |
| Warmth R-B | 29.26 | 31.911 | -62.077 | -15.927 | 33.435 | 68.747 | 96.343 |
| Lab a* (green- / magenta+) | 13.537 | 5.249 | -3.967 | 6.42 | 13.898 | 19.372 | 32.165 |
| Lab b* (blue- / yellow+) | 4.107 | 10.468 | -23.519 | -10.807 | 4.371 | 17.773 | 27.095 |
| Shadow tint a* | 6.149 | 3.303 | -4.915 | 2.988 | 5.498 | 9.518 | 20.258 |
| Shadow tint b* | -8.331 | 10.882 | -41.731 | -24.309 | -7.22 | 3.515 | 18.858 |
| Highlight tint a* | 16.084 | 7.712 | -1.296 | 5.703 | 16.123 | 25.274 | 36.164 |
| Highlight tint b* | 21.413 | 15.068 | -14.491 | 2.235 | 19.44 | 37.925 | 76.058 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.458 | 1.743 | 0.125 | 0.877 | 2.032 | 5.349 | 11.169 |
| Sharpness (Laplacian var @270w) | 1550.731 | 932.217 | 56.469 | 561.47 | 1373.332 | 2885.364 | 4725.14 |
| Centre/background sharpness ratio | 249.91 | 774.832 | 0.058 | 1.459 | 9.424 | 501.121 | 6033.005 |
| Visual weight x (0 left, 1 right) | 0.499 | 0.058 | 0.279 | 0.42 | 0.502 | 0.557 | 0.953 |
| Visual weight y (0 top, 1 bottom) | 0.482 | 0.076 | 0.201 | 0.386 | 0.478 | 0.588 | 0.797 |
| Mirror symmetry (-1..1) | 0.352 | 0.261 | -0.435 | 0.008 | 0.361 | 0.685 | 0.978 |

Frames with visual weight in the centre third horizontally: **98.9%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.6 |
| Loudness range (LU) | 3.5 |
| True peak (dBFS) | -1.5 |
| RMS mean / p10 / p90 (dBFS) | -20.43 / -30.78 / -12.38 |
| Silences >=150 ms below -40 dBFS | 2 (0.375 s) |
| Sound onsets per second | 4.175 |
| Strong onsets (top 5%) per second | 1.353 |
| Tempo estimate (BPM) | 117.5 |
| Spectral centroid (Hz) | 2253.1 |
| Verified transitions within 2 frames of a sound onset | 57.1% (chance 61.8%) |
| Verified transitions within 2 frames of a strong onset | 14.3% (chance 21.5%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 1.67 |
| bass_60_250 | 50.7 |
| low_mid_250_500 | 26.43 |
| mid_500_2k | 15.07 |
| upper_mid_2k_4k | 2.06 |
| presence_4k_6k | 1.11 |
| air_6k_11k | 2.95 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 85 |
| Words | 224 |
| Words per minute | 159.8 |
| Words per caption (mean) | 2.64 |
| Caption on-screen time mean / median (s) | 0.882 / 0.875 |
| Gap between captions (median s) | 0.083 |
| Runtime covered by captions | 86.1% |
| First caption at (s) | 0.083 |
| Sentences | 32 |
| Words per sentence (mean) | 7.0 |
| Questions / exclamations | 0 / 0 |
| Numerals | 6 |
| Caption height (px at 1080 wide, median) | 66.0 |
| Caption centre (x%, y% of frame) | 49.9 / 80.5 |
| Mean OCR confidence | 95.1 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 5 |
| 2 | 37 |
| 3 | 29 |
| 4 | 12 |
| 5 | 2 |
| 6 | 0 |

### Full script

> He cuts a crying 3 year olds arm with a tiny blade. If that cut doesn't blister in ten days, millions could die there in the middle of the open ocean below deck. 21 more orphan boys. Wait their turn. It's 1803. Smallpox is wiping out the Americas. There's a cure in Spain, but with no fridges, it dies on the long trip. So a doctor has a crazy idea. Keep the cure alive inside the boys. Scratch it into one arm. Wait for the blister. Then pass it to the next boy. A chain of little arms across the ocean. 22 boys. A 70 day trip. The only woman on board runs their orphanage. Her own son is in the chain too. Don't touch it. But it itches One scratch and the chain can break. Storms hit. The little ones cry. For moms, they don't have. She holds every one of them. The line of boys gets shorter and shorter. Then land. The doctor peels back the last bandage. The blister is there. The cure is alive. He leaves people in every city to keep the chain going. Then he does it all again with 26 Mexican orphans all the way to Asia for years. The cure spreads from arm to arm. It crossed the world in the arms of brave little orphans.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-8.7 | 3 | 192.8 | 3.457 | 135.2 | 110.8 | -21.44 |
| 2 | 8.7-17.4 | 1 | 137.7 | 4.31 | 78.2 | 104.7 | -20.24 |
| 3 | 17.4-26.1 | 4 | 179.1 | 3.469 | 100.8 | 111.4 | -20.5 |
| 4 | 26.1-34.9 | 3 | 165.3 | 3.119 | 141.5 | 98.6 | -19.92 |
| 5 | 34.9-43.6 | 0 | 151.5 | 1.714 | 141.2 | 94.9 | -20.16 |
| 6 | 43.6-52.3 | 2 | 137.7 | 3.061 | 117.1 | 93.7 | -21.59 |
| 7 | 52.3-61.0 | 1 | 158.4 | 3.988 | 69.9 | 110.3 | -20.17 |
| 8 | 61.0-69.7 | 4 | 144.6 | 3.681 | 142.2 | 105.9 | -18.43 |
| 9 | 69.7-78.4 | 3 | 165.3 | 5.037 | 133.3 | 96.0 | -19.66 |
| 10 | 78.4-87.1 | 1 | 110.2 | 3.206 | 151.9 | 103.1 | -22.05 |

**First 3 seconds:** 1 shot(s), 12 words, mean motion 4.436. First sentence: "He cuts a crying 3 year olds arm with a tiny blade." (first full stop at 3.625 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-5.71 | 5.708 | START | push-in | 5.828 | -66.5/-53.6 | ECU | eye | blade cutting skin, glint | warm skin, macro | He cuts a crying 3 year olds arm with a tiny blade. If that cut doesn't blister in ten |
| 2 | 5.83-8.04 | 2.208 | WHIP | pull-out | 0.569 | -136.0/67.9 | MCU | low | doctor (grey wig, blue coat) | ship deck | could die there |
| 3 | 8.08-15.04 | 6.958 | CUT | push-in | 2.585 | -13.9/-6.5 | MS | eye | two orphan boys sitting | dark ship hold | in the middle of the open ocean below deck. 21 more orphan boys. Wait their turn. It's 1803. |
| 4 | 15.08-19.54 | 4.458 | CUT | pull-out | 0.137 | -33.9/31.2 | WS | high | orphans lying on straw mats | courtyard at dusk | Smallpox is wiping out the Americas. There's a cure in Spain, |
| 5 | 19.62-20.25 | 0.625 | WHIP | pan/truck camera-right | 0.87 | -74.7/11.4 | EWS | eye | open sea, island on horizon | bright day |  |
| 6 | 20.29-21.12 | 0.833 | CUT | push-in | 1.77 | 42.3/-5.2 | MS | eye | doctor holding vial | ship deck | but with no fridges, |
| 7 | 21.21-24.96 | 3.75 | WHIP | push-in | 1.584 | 51.0/-19.9 | INS | high | vial in wooden chest | chest interior | it dies on the long trip. So a doctor has a crazy idea. |
| 8 | 25.00-26.79 | 1.792 | CUT | tilt/crane camera-up | 1.061 | 0.2/75.0 | MCU | eye | doctor eyes closed, thinking | sails | Keep the cure alive |
| 9 | 26.88-27.83 | 0.958 | CUT | static / subtle drift | 1.141 | 1.7/5.2 | CU | eye | doctor excited, finger up | - | inside the boys. |
| 10 | 27.88-34.46 | 6.583 | CUT | push-in | 2.525 | 95.1/-42.3 | MS | back | boy's arm with blister | ship | Scratch it into one arm. Wait for the blister. Then pass it to the next boy. A chain of little arms |
| 11 | 34.50-48.33 | 13.833 | CUT | pull-out | 0.569 | -79.1/-27.0 | WS | eye | woman and boys on deck at sunset | sun on horizon | across the ocean. 22 boys. A 70 day trip. The only woman on board runs their orphanage. Her own son is in the chain too. Don't touch it. But it itches |
| 12 | 48.38-51.04 | 2.667 | CUT | push-in | 2.067 | -9.7/-17.1 | INS | eye | bandaged arm | warm | One scratch and the chain can break. |
| 13 | 51.08-57.33 | 6.25 | CUT | pull-out | 0.411 | -5.2/24.8 | MS | eye | woman with orphans, lantern | dark hold, lantern | Storms hit. The little ones cry. For moms, they don't have. She holds every one of them. The line of |
| 14 | 57.67-61.92 | 4.25 | WHIP | push-in | 116.005 | -285.6/79.6 | MS | eye | boy alone in hold | single top light | boys gets shorter and shorter. Then land. |
| 15 | 62.08-63.96 | 1.875 | ZOOM | push-in | 1.571 | 0.9/12.8 | MS | back | sailor over-shoulder, coast at sunset | sea glitter | peels back the last bandage. |
| 16 | 64.04-67.46 | 3.417 | WIPE | push-in | 5.704 | -35.6/-12.4 | MCU | eye | boy pulling back sleeve | deck | The blister is there. The cure is alive. |
| 17 | 67.62-69.08 | 1.458 | WHIP | pull-out | 0.566 | 6.3/17.8 | MS | eye | doctor and boy cheering | deck, sails | He leaves people in every city |
| 18 | 69.12-71.04 | 1.917 | CUT | pull-out | 0.513 | -34.8/-35.1 | MCU | eye | doctor smiling | port town | to keep the chain going. |
| 19 | 71.12-73.38 | 2.25 | CUT | push-in | 1.818 | -129.6/8.6 | WS | eye | line of people at harbour | bright day | Then he does it all again with 26 |
| 20 | 73.54-78.25 | 4.708 | WHIP | pull-out | 0.145 | -159.0/65.8 | WS | high | galleon packed with children | harbour | Mexican orphans all the way to Asia for years. The cure |
| 21 | 78.29-83.46 | 5.167 | CUT | push-in | 2.142 | -79.3/-5.2 | WS | eye | boys walking in tropical town | palms, daylight | spreads from arm to arm. It crossed the world in the arms of brave little |
| 22 | 83.50-87.12 | 3.625 | CUT | pull-out | 0.238 | -9.5/21.5 | MS | eye | crowd of healthy children | tropical town | orphans. |
