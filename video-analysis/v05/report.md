# Video 5: He Scammed The Wrong Cowboy

Measured over all **1969 frames** (82.042 s at 24.0 fps, 1080x1920, video 2722 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 22 |
| Shots per minute | 16.09 |
| Transitions | 21 |
| In-shot motion events (fast moves that are not cuts) | 16 |
| Luma flashes | 1 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.579 | 2.914 | 0.042 | 0.841 | 2.646 | 8.108 | 10.458 |
| Transition length (frames) | 3.762 | 3.308 | 1.0 | 1.0 | 3.0 | 7.0 | 14.0 |

| shot length | shots |
|---|---|
| <1 s | 4 |
| 1-2 s | 4 |
| 2-3 s | 4 |
| 3-5 s | 5 |
| >=5 s | 5 |

| transition type | count | % |
|---|---|---|
| CUT | 8 | 38.1 |
| WHIP | 8 | 38.1 |
| ZOOM | 3 | 14.3 |
| DISSOLVE | 2 | 9.5 |

| whip/streak camera direction | count |
|---|---|
| left | 1 |
| right | 4 |
| down | 1 |
| up | 2 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.228 | 3.481 | 0.004 | 0.165 | 2.08 | 7.983 | 22.522 |

| frames | % |
|---|---|
| Static (<0.3) | 15.5 |
| Slow (0.3-1.5) | 26.0 |
| Medium (1.5-4) | 28.7 |
| Fast (>=4) | 29.8 |
| Frames zooming in | 54.8 |
| Frames zooming out | 34.9 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 13 | 59.1 |
| pull-out | 4 | 18.2 |
| static camera, subject motion | 3 | 13.6 |
| static / subtle drift | 1 | 4.5 |
| pan/truck camera-left | 1 | 4.5 |

Shots with >=15% push-in: **13**; with >=15% pull-out: **4**. Frames where the camera is scaling in: 43.9%, scaling out: 23.8%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **26** (16 in, 10 out) = 19.01 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 10.923 | 7.985 | 3.0 | 3.5 | 8.5 | 25.0 | 31.0 |
| Crash zoom total scale (x) | 3.478 | 6.25 | 0.286 | 0.463 | 1.281 | 8.088 | 31.759 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 4.157 | 8.769 | 0.536 | 0.772 | 1.317 | 7.01 | 42.558 |
| Zoom speed per shot (|%/s|) | 240.523 | 669.833 | 1.3 | 5.42 | 10.45 | 277.26 | 3025.2 |
| Camera roll (|deg| per frame) | 0.05 | 0.153 | 0.0 | 0.0 | 0.005 | 0.134 | 3.398 |
| Tracking inlier fraction | 0.64 | 0.3 | 0.0 | 0.191 | 0.689 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 108.826 | 24.421 | 56.252 | 76.921 | 105.929 | 146.115 | 170.831 |
| Contrast (luma SD) | 45.62 | 9.865 | 4.552 | 33.57 | 45.539 | 57.91 | 74.558 |
| Black point p1 | 16.775 | 15.281 | 0.0 | 2.0 | 11.0 | 39.0 | 106.99 |
| p5 | 37.719 | 25.013 | 0.0 | 4.0 | 36.0 | 71.0 | 142.0 |
| Median p50 | 105.443 | 28.055 | 41.0 | 68.8 | 100.0 | 147.0 | 178.0 |
| p95 | 184.822 | 30.341 | 94.0 | 142.0 | 181.0 | 224.0 | 242.0 |
| White point p99 | 204.149 | 25.685 | 118.0 | 170.0 | 210.0 | 234.0 | 252.0 |
| Dynamic range p99-p1 | 187.374 | 29.619 | 18.0 | 148.0 | 189.0 | 224.0 | 241.0 |
| % pixels in shadow (<50) | 11.04 | 9.893 | 0.0 | 1.692 | 7.671 | 25.661 | 59.903 |
| % pixels in highlight (>200) | 5.993 | 7.9 | 0.0 | 0.002 | 2.166 | 19.386 | 35.451 |
| % crushed (<8) | 2.349 | 4.404 | 0.0 | 0.17 | 0.612 | 8.466 | 41.772 |
| % clipped (>248) | 0.016 | 0.108 | 0.0 | 0.0 | 0.0 | 0.0 | 1.748 |
| Vignette (corner/centre luma) | 0.963 | 0.351 | 0.32 | 0.539 | 0.896 | 1.487 | 2.75 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 1.0 |
| Bright frames (mean luma >160) | 0.8 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top-right | 16.7 |
| left | 16.6 |
| bottom-left | 16.4 |
| bottom-right | 16.3 |
| top | 13.2 |
| bottom | 11.3 |
| right | 6.0 |
| top-left | 3.7 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #29497F | 18.93 | 31.5 | 7.7 | -33.4 |
| #5C658B | 18.9 | 43.7 | 6.1 | -21.7 |
| #E99770 | 11.38 | 69.9 | 27.4 | 33.5 |
| #BB7568 | 8.86 | 56.7 | 26.3 | 20.0 |
| #35323C | 8.85 | 21.8 | 4.3 | -5.6 |
| #814E41 | 7.87 | 38.9 | 20.2 | 17.0 |
| #9E9BB5 | 7.03 | 65.2 | 6.4 | -12.5 |
| #0E1013 | 6.96 | 5.1 | 0.4 | -1.3 |
| #EED0BA | 6.37 | 85.6 | 8.0 | 15.5 |
| #CC6432 | 4.85 | 54.5 | 38.5 | 46.5 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 32.23 |
| 030-060 | 4.04 |
| 060-090 | 0.19 |
| 090-120 | 0.23 |
| 120-150 | 0.72 |
| 150-180 | 1.47 |
| 180-210 | 3.9 |
| 210-240 | 38.15 |
| 240-270 | 3.98 |
| 270-300 | 1.14 |
| 300-330 | 1.15 |
| 330-360 | 5.03 |
| neutral(<40 sat) | 7.78 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 121.846 | 27.536 | 50.392 | 87.335 | 118.515 | 165.366 | 206.845 |
| Colourfulness (Hasler-Susstrunk) | 77.662 | 21.154 | 28.83 | 53.09 | 74.77 | 115.564 | 131.71 |
| Neutral pixels % | 7.767 | 9.647 | 0.0 | 0.35 | 3.45 | 21.172 | 55.41 |
| Warmth R-B | 13.652 | 35.471 | -56.472 | -30.377 | 7.356 | 61.745 | 186.758 |
| Lab a* (green- / magenta+) | 13.059 | 5.919 | -2.956 | 7.033 | 11.891 | 19.878 | 63.073 |
| Lab b* (blue- / yellow+) | -0.08 | 11.826 | -23.636 | -15.209 | -1.505 | 15.257 | 49.017 |
| Shadow tint a* | 5.161 | 4.641 | -7.064 | -0.806 | 5.139 | 10.448 | 38.846 |
| Shadow tint b* | -9.943 | 11.457 | -41.505 | -26.444 | -9.324 | 2.991 | 27.875 |
| Highlight tint a* | 18.11 | 8.622 | -4.614 | 7.453 | 17.502 | 30.818 | 43.424 |
| Highlight tint b* | 20.743 | 11.793 | -24.064 | 6.89 | 20.167 | 36.341 | 46.834 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 2.789 | 1.801 | 0.131 | 0.929 | 2.082 | 5.526 | 8.528 |
| Sharpness (Laplacian var @270w) | 714.516 | 351.629 | 11.39 | 313.724 | 661.865 | 1155.878 | 2068.639 |
| Centre/background sharpness ratio | 76.494 | 249.072 | 0.142 | 2.598 | 10.675 | 148.427 | 2464.68 |
| Visual weight x (0 left, 1 right) | 0.509 | 0.046 | 0.115 | 0.464 | 0.509 | 0.557 | 0.874 |
| Visual weight y (0 top, 1 bottom) | 0.479 | 0.082 | 0.244 | 0.388 | 0.473 | 0.598 | 0.745 |
| Mirror symmetry (-1..1) | 0.335 | 0.256 | -0.538 | 0.029 | 0.36 | 0.644 | 0.895 |

Frames with visual weight in the centre third horizontally: **99.0%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -16.1 |
| Loudness range (LU) | 3.4 |
| True peak (dBFS) | -0.5 |
| RMS mean / p10 / p90 (dBFS) | -19.2 / -27.26 / -11.98 |
| Silences >=150 ms below -40 dBFS | 0 (0 s) |
| Sound onsets per second | 5.042 |
| Strong onsets (top 5%) per second | 1.194 |
| Tempo estimate (BPM) | 126.0 |
| Spectral centroid (Hz) | 2257.4 |
| Verified transitions within 2 frames of a sound onset | 76.2% (chance 72.9%) |
| Verified transitions within 2 frames of a strong onset | 19.0% (chance 19.4%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 1.63 |
| bass_60_250 | 48.22 |
| low_mid_250_500 | 24.05 |
| mid_500_2k | 19.76 |
| upper_mid_2k_4k | 2.39 |
| presence_4k_6k | 1.14 |
| air_6k_11k | 2.78 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 82 |
| Words | 210 |
| Words per minute | 154.0 |
| Words per caption (mean) | 2.56 |
| Caption on-screen time mean / median (s) | 0.865 / 0.833 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 86.5% |
| First caption at (s) | 0.083 |
| Sentences | 23 |
| Words per sentence (mean) | 9.13 |
| Questions / exclamations | 0 / 2 |
| Numerals | 3 |
| Caption height (px at 1080 wide, median) | 67.0 |
| Caption centre (x%, y% of frame) | 50.0 / 78.7 |
| Mean OCR confidence | 94.9 |
| Captions under 75% OCR confidence | 0 |

| words on screen at once | captions |
|---|---|
| 1 | 6 |
| 2 | 34 |
| 3 | 32 |
| 4 | 10 |
| 5 | 0 |
| 6 | 0 |

### Full script

> He jumps out of a moving train and a cowboy jumps right after. Two years earlier, that same cowboy meets a friendly man who shares his secret how to make a lot of money on the stock market. Frank has big dreams, so he borrows $45,000 in cash and hands it to the man. The man takes the money and disappears. Frank panics. He goes straight to the police. do nothing. Now Frank is furious. He grabs a gun and he goes on a manhunt. 18 states, and two years later, Frank walks into a small cafe in Florida. The thief sees him and panics. Frank grabs him. The thief yells, help! He's robbing me! The whole cafe takes Frank down and the thief gets away again. Or so he thinks. Outside. Frank's son is waiting for him with a gun. Frank puts the thief train home to finally get justice, but the thief jumps off the train and Frank jumps with him. He catches him and drags him all the way back to Texas. Frank never sees his money again, so he makes it his life's mission. Take down every thief he can find. He stops over 100 criminals and the man who robbed him. He never walks out.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-8.2 | 3 | 168.2 | 2.645 | 108.5 | 101.8 | -18.16 |
| 2 | 8.2-16.4 | 4 | 168.2 | 2.064 | 110.7 | 120.0 | -19.28 |
| 3 | 16.4-24.6 | 1 | 124.3 | 2.295 | 109.2 | 108.7 | -20.67 |
| 4 | 24.6-32.8 | 4 | 160.9 | 5.637 | 111.4 | 133.2 | -18.85 |
| 5 | 32.8-41.0 | 1 | 146.3 | 4.282 | 111.4 | 123.8 | -20.37 |
| 6 | 41.0-49.2 | 3 | 139.0 | 3.654 | 102.5 | 132.3 | -18.39 |
| 7 | 49.2-57.4 | 2 | 131.6 | 4.26 | 132.9 | 89.2 | -20.24 |
| 8 | 57.4-65.6 | 1 | 175.5 | 3.966 | 100.6 | 114.7 | -18.0 |
| 9 | 65.6-73.8 | 1 | 175.5 | 3.171 | 111.0 | 153.1 | -18.32 |
| 10 | 73.8-82.0 | 2 | 146.3 | 4.342 | 90.1 | 141.6 | -19.52 |

**First 3 seconds:** 1 shot(s), 10 words, mean motion 1.928. First sentence: "He jumps out of a moving train and a cowboy jumps right after." (first full stop at 4.5 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-4.21 | 4.208 | START | push-in | 2.099 | -61.4/32.5 | MCU | eye | conman (afro, moustache) handcuffed, glass shards | freeze-frame, glass shatter | He jumps out of a moving train and a cowboy jumps right after. |
| 2 | 4.25-5.46 | 1.208 | CUT | static camera, subject motion | 0.913 | 12.3/-7.1 | EWS | eye | train across prairie, title "Dallas Texas 191x" | golden prairie | Two years earlier, |
| 3 | 5.54-8.75 | 3.208 | DISSOLVE | push-in | 3.66 | -29.8/1.0 | MS | low | cowboy (blond quiff, bandana) | bank hall, window light shafts | that same cowboy meets a friendly man who shares |
| 4 | 8.79-11.29 | 2.5 | CUT | push-in | 1.245 | -6.3/18.4 | MCU | eye | conman grinning, pinstripe suit | blue hall | his secret how to make a lot of money |
| 5 | 11.33-13.54 | 2.208 | CUT | push-in | 1.39 | 30.2/-2.5 | INS | eye | handshake | chequered floor, warm | on the stock market. |
| 6 | 13.58-14.62 | 1.042 | CUT | static / subtle drift | 0.944 | 8.2/-1.4 | CU | eye | cowboy grinning, big dreams | warm | Frank has big dreams, |
| 7 | 14.79-23.54 | 8.75 | ZOOM | pull-out | 0.771 | -44.0/6.8 | MS | eye | cowboy hands money bag to conman | window light | so he borrows $45,000 in cash and hands it to the man. The man takes the money and disappears. |
| 8 | 23.58-25.25 | 1.667 | CUT | push-in | 7.09 | 2.7/1.7 | MCU | eye | cowboy panics | wall clock | Frank panics. He goes |
| 9 | 25.83-28.62 | 2.792 | WHIP | push-in | 42.558 | -39.2/22.1 | MS | back | cowboy to sheriff | police office | the police. do nothing. |
| 10 | 28.83-30.54 | 1.708 | WHIP | static camera, subject motion | 0.906 | 6.7/-4.5 | CU | eye | cowboy furious, fist raised | jail bars | Now Frank is furious. |
| 11 | 30.67-30.71 | 0.042 | CUT | push-in | 1.156 | 26.8/1.5 | WS | eye | cowboy at workbench | dark blue room |  |
| 12 | 30.96-38.92 | 7.958 | ZOOM | pan/truck camera-left | 1.105 | 74.6/74.3 | MCU | eye | cowboy, "18 states" | night street | He grabs a gun and he goes on a manhunt. 18 states, and two years later, Frank walks into a small cafe in Florida. |
| 13 | 39.00-41.08 | 2.083 | CUT | push-in | 6.291 | 16.0/2.4 | MCU | eye | conman ("the thief") | blue | The thief sees him and panics. |
| 14 | 41.17-47.38 | 6.208 | CUT | pull-out | 0.536 | 42.3/-7.9 | MS | back | conman grabbed by collar, "help!" | café table | Frank grabs him. The thief yells, help! He's robbing me! The whole cafe |
| 15 | 47.54-48.38 | 0.833 | WHIP | static camera, subject motion | 1.08 | 6.9/-4.6 | MS | high | old lady swinging handbag at cowboy | pastel | takes Frank down |
| 16 | 48.54-49.46 | 0.917 | WHIP | pull-out | 0.784 | 4.2/1.5 | WS | top | brawl from above | patterned floor | and the thief |
| 17 | 49.71-53.92 | 4.208 | WHIP | push-in | 1.545 | 21.7/-8.8 | MS | eye | conman adjusting tie | shopfront, awning | Or so he thinks. Outside. |
| 18 | 54.21-58.04 | 3.833 | WHIP | pull-out | 0.668 | -81.5/-2.7 | MS | back | conman with gun at shop door | street, daylight | Frank's son is waiting for him with a gun. Frank puts the thief |
| 19 | 58.08-68.54 | 10.458 | WHIP | push-in | 1.821 | 87.5/56.1 | MS | eye | figure flying through debris | desert, orange | train home to finally get justice, but the thief jumps off the train and Frank jumps with him. He catches him and drags him all the way back to Texas. |
| 20 | 68.67-76.79 | 8.125 | WHIP | push-in | 1.955 | 17.4/4.0 | MS | back | cowboy facing wall of wanted posters | blue, slatted light | Frank never sees his money again, so he makes it his life's mission. Take down every thief he can find. He stops over |
| 21 | 77.21-77.38 | 0.167 | ZOOM | push-in | 1.564 | 0.3/0.3 | CU | eye | conman, aged, red monochrome | red full-frame tint |  |
| 22 | 77.42-82.04 | 4.625 | DISSOLVE | push-in | 11.367 | -11.8/14.5 | MS | eye | conman behind bars | blue jail | 100 criminals and the man who robbed him. He never walks out. |
