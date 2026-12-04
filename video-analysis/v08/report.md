# Video 8: How a Chinese Spy Destroyed An Empire

Measured over all **2512 frames** (104.771 s at 23.976 fps, 1080x1920, video 3436 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 21 |
| Shots per minute | 12.03 |
| Transitions | 20 |
| In-shot motion events (fast moves that are not cuts) | 17 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 4.882 | 3.273 | 0.584 | 0.709 | 4.838 | 9.718 | 12.221 |
| Transition length (frames) | 2.7 | 2.1 | 1.0 | 1.0 | 2.0 | 6.1 | 8.0 |

| shot length | shots |
|---|---|
| <1 s | 3 |
| 1-2 s | 2 |
| 2-3 s | 3 |
| 3-5 s | 3 |
| >=5 s | 10 |

| transition type | count | % |
|---|---|---|
| CUT | 7 | 35.0 |
| ZOOM | 6 | 30.0 |
| WHIP | 5 | 25.0 |
| MATCH | 2 | 10.0 |

| whip/streak camera direction | count |
|---|---|
| down | 1 |
| up | 1 |
| right | 2 |
| left | 1 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 3.04 | 3.309 | 0.006 | 0.348 | 2.029 | 7.185 | 22.112 |

| frames | % |
|---|---|
| Static (<0.3) | 8.0 |
| Slow (0.3-1.5) | 31.6 |
| Medium (1.5-4) | 36.7 |
| Fast (>=4) | 23.8 |
| Frames zooming in | 59.3 |
| Frames zooming out | 34.1 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 10 | 47.6 |
| pull-out | 10 | 47.6 |
| pan/truck camera-left | 1 | 4.8 |

Shots with >=15% push-in: **10**; with >=15% pull-out: **10**. Frames where the camera is scaling in: 51.3%, scaling out: 27.2%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **31** (14 in, 17 out) = 17.75 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 13.903 | 9.348 | 3.0 | 4.0 | 12.0 | 24.0 | 45.0 |
| Crash zoom total scale (x) | 2.281 | 3.594 | 0.045 | 0.203 | 0.808 | 5.478 | 18.514 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 3.472 | 7.157 | 0.105 | 0.189 | 0.975 | 5.585 | 33.898 |
| Zoom speed per shot (|%/s|) | 34.629 | 31.239 | 3.9 | 7.4 | 24.8 | 82.8 | 118.9 |
| Camera roll (|deg| per frame) | 0.056 | 0.087 | 0.0 | 0.0 | 0.021 | 0.166 | 0.926 |
| Tracking inlier fraction | 0.731 | 0.243 | 0.012 | 0.37 | 0.787 | 0.998 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 99.621 | 19.88 | 54.95 | 76.599 | 100.29 | 121.96 | 167.158 |
| Contrast (luma SD) | 50.734 | 10.09 | 8.573 | 38.68 | 50.543 | 64.781 | 83.533 |
| Black point p1 | 4.994 | 6.706 | 0.0 | 0.0 | 3.0 | 13.0 | 125.0 |
| p5 | 18.684 | 17.43 | 0.0 | 0.0 | 12.0 | 44.0 | 142.0 |
| Median p50 | 99.804 | 29.823 | 5.0 | 66.0 | 97.0 | 141.0 | 188.0 |
| p95 | 179.765 | 23.544 | 67.0 | 149.0 | 180.0 | 206.0 | 234.0 |
| White point p99 | 199.965 | 20.871 | 76.0 | 177.0 | 201.005 | 222.0 | 247.0 |
| Dynamic range p99-p1 | 194.971 | 21.521 | 41.0 | 170.0 | 197.0 | 218.0 | 243.0 |
| % pixels in shadow (<50) | 19.36 | 11.264 | 0.576 | 7.27 | 17.963 | 32.683 | 61.949 |
| % pixels in highlight (>200) | 2.778 | 4.274 | 0.0 | 0.012 | 1.095 | 7.167 | 31.053 |
| % crushed (<8) | 5.273 | 5.626 | 0.0 | 0.674 | 3.314 | 13.1 | 50.653 |
| % clipped (>248) | 0.014 | 0.08 | 0.0 | 0.0 | 0.0 | 0.004 | 0.754 |
| Vignette (corner/centre luma) | 0.811 | 0.265 | 0.011 | 0.52 | 0.792 | 1.117 | 2.716 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 3.3 |
| Bright frames (mean luma >160) | 0.4 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| bottom-right | 19.2 |
| bottom | 18.9 |
| left | 15.9 |
| bottom-left | 15.5 |
| right | 10.1 |
| top-right | 9.9 |
| top | 7.0 |
| top-left | 3.5 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #323654 | 21.07 | 23.5 | 7.2 | -18.3 |
| #535F95 | 12.06 | 41.8 | 10.7 | -30.2 |
| #0B1115 | 11.3 | 4.9 | -0.0 | -3.0 |
| #783932 | 10.8 | 32.5 | 27.2 | 17.4 |
| #E78378 | 9.88 | 65.6 | 37.4 | 23.4 |
| #986D64 | 8.84 | 50.6 | 16.6 | 12.5 |
| #D84D45 | 7.67 | 52.4 | 54.8 | 34.6 |
| #8094B2 | 7.25 | 60.8 | 0.7 | -18.0 |
| #CDBAAF | 6.93 | 77.2 | 5.9 | 8.7 |
| #E8B550 | 4.18 | 76.8 | 8.5 | 57.8 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 24.78 |
| 030-060 | 7.84 |
| 060-090 | 0.48 |
| 090-120 | 0.99 |
| 120-150 | 3.3 |
| 150-180 | 1.19 |
| 180-210 | 3.67 |
| 210-240 | 29.72 |
| 240-270 | 4.55 |
| 270-300 | 2.05 |
| 300-330 | 2.3 |
| 330-360 | 13.13 |
| neutral(<40 sat) | 6.0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 130.626 | 26.527 | 30.447 | 92.657 | 136.574 | 161.962 | 180.628 |
| Colourfulness (Hasler-Susstrunk) | 83.871 | 20.152 | 17.05 | 58.007 | 83.765 | 110.47 | 120.7 |
| Neutral pixels % | 6.179 | 8.477 | 0.02 | 0.461 | 2.185 | 15.222 | 89.16 |
| Warmth R-B | 24.969 | 30.443 | -67.055 | -21.125 | 29.179 | 58.797 | 120.781 |
| Lab a* (green- / magenta+) | 15.512 | 7.403 | -5.401 | 5.99 | 16.653 | 24.938 | 33.016 |
| Lab b* (blue- / yellow+) | 2.571 | 9.515 | -29.823 | -9.244 | 3.482 | 13.77 | 37.396 |
| Shadow tint a* | 5.855 | 4.609 | -7.349 | -0.41 | 5.663 | 12.558 | 17.842 |
| Shadow tint b* | -8.489 | 8.042 | -33.773 | -19.216 | -8.578 | 3.319 | 7.508 |
| Highlight tint a* | 14.14 | 8.175 | -12.652 | 4.406 | 14.454 | 23.69 | 41.761 |
| Highlight tint b* | 33.037 | 18.349 | -19.537 | 5.873 | 33.728 | 56.894 | 74.836 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 4.413 | 2.447 | 0.187 | 1.849 | 3.567 | 7.732 | 12.784 |
| Sharpness (Laplacian var @270w) | 1912.826 | 1084.577 | 44.05 | 729.816 | 1664.267 | 3569.231 | 5218.452 |
| Centre/background sharpness ratio | 206.241 | 708.565 | 0.019 | 1.711 | 8.858 | 418.253 | 5813.519 |
| Visual weight x (0 left, 1 right) | 0.495 | 0.034 | 0.315 | 0.454 | 0.497 | 0.532 | 0.654 |
| Visual weight y (0 top, 1 bottom) | 0.475 | 0.079 | 0.12 | 0.385 | 0.472 | 0.571 | 0.738 |
| Mirror symmetry (-1..1) | 0.354 | 0.235 | -0.354 | 0.065 | 0.351 | 0.66 | 0.915 |

Frames with visual weight in the centre third horizontally: **99.8%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -9.1 |
| Loudness range (LU) | 2.1 |
| True peak (dBFS) | 0.4 |
| RMS mean / p10 / p90 (dBFS) | -11.31 / -20.32 / -5.65 |
| Silences >=150 ms below -40 dBFS | 0 (0 s) |
| Sound onsets per second | 4.197 |
| Strong onsets (top 5%) per second | 1.307 |
| Tempo estimate (BPM) | 117.5 |
| Spectral centroid (Hz) | 2082.0 |
| Verified transitions within 2 frames of a sound onset | 50.0% (chance 63.0%) |
| Verified transitions within 2 frames of a strong onset | 20.0% (chance 20.4%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 3.85 |
| bass_60_250 | 53.42 |
| low_mid_250_500 | 21.08 |
| mid_500_2k | 13.6 |
| upper_mid_2k_4k | 2.82 |
| presence_4k_6k | 1.69 |
| air_6k_11k | 3.46 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 118 |
| Words | 279 |
| Words per minute | 160.1 |
| Words per caption (mean) | 2.36 |
| Caption on-screen time mean / median (s) | 0.81 / 0.751 |
| Gap between captions (median s) | 0.083 |
| Runtime covered by captions | 91.3% |
| First caption at (s) | 0.083 |
| Sentences | 42 |
| Words per sentence (mean) | 6.64 |
| Questions / exclamations | 0 / 1 |
| Numerals | 0 |
| Caption height (px at 1080 wide, median) | 79.0 |
| Caption centre (x%, y% of frame) | 49.9 / 79.6 |
| Mean OCR confidence | 94.9 |
| Captions under 75% OCR confidence | 1 |

| words on screen at once | captions |
|---|---|
| 1 | 7 |
| 2 | 64 |
| 3 | 44 |
| 4 | 3 |
| 5 | 0 |
| 6 | 0 |

### Full script

> They couldn't beat an empire with an army, so they trained a village girl to destroy it with love. One mistake and she's dead. Her king had just lost a war and become the Conqueror's servant. The Conqueror's old general warned. Kill him now! He didn't. When the conqueror fell sick, her king actually tasted his poop to diagnose him. Good news. You'll live. Grossed out yet strangely moved. The conqueror set him free. Back home, her king slept on bare sticks and licked a bitter gallbladder every morning. So he'd never forget his rage. Then he found his weapon. A silk washer' So beautiful. Legend says fish forgot to swim when they saw her. Three years of training. Dance, music walking like she floated. Her trainer fell in love with her. She loved him back. Mission. First he handed her to the Conqueror himself. One look and,the Conqueror was hooked. He built her a palace over giant hollow jars. So every step she took rang like music. He stopped ruling. The old general warned one last time. That girl will destroy us. The Conqueror handed him a sword and ordered him to end his life, his dying wish. Cut out my eyes. Hang them on. The city gates so can watch our enemies march. In years later. They marched right through that gate. Cornered, the conqueror covered his face and ended his life. Too ashamed to meet his general in death. And the girl who brought down an empire. Some say her own king drowned her. Too dangerous to keep alive. Others say her trainer came back and they vanished by boat forever. Her name was. Xi Shi.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-10.5 | 2 | 177.5 | 2.503 | 90.2 | 140.4 | -12.42 |
| 2 | 10.5-21.0 | 4 | 148.9 | 3.978 | 102.8 | 143.9 | -10.36 |
| 3 | 21.0-31.4 | 2 | 137.4 | 4.275 | 88.4 | 114.1 | -11.54 |
| 4 | 31.4-41.9 | 2 | 148.9 | 2.944 | 109.5 | 112.6 | -10.88 |
| 5 | 41.9-52.4 | 3 | 160.3 | 2.918 | 95.9 | 115.0 | -11.89 |
| 6 | 52.4-62.9 | 2 | 160.3 | 4.777 | 102.1 | 142.6 | -10.81 |
| 7 | 62.9-73.3 | 1 | 166.1 | 2.38 | 86.3 | 150.1 | -10.69 |
| 8 | 73.3-83.8 | 2 | 171.8 | 2.537 | 104.1 | 149.4 | -11.57 |
| 9 | 83.8-94.3 | 1 | 189.0 | 3.407 | 84.5 | 141.5 | -10.65 |
| 10 | 94.3-104.8 | 2 | 137.4 | 2.867 | 132.3 | 96.8 | -12.23 |

**First 3 seconds:** 1 shot(s), 11 words, mean motion 2.563. First sentence: "They couldn't beat an empire with an army, so they trained a village girl to destroy it with love." (first full stop at 6.048 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-8.51 | 8.508 | START | push-in | 2.406 | -10.2/-5.6 | EWS | high | palace hall, ranks of soldiers, girl in centre | red pillars, deep perspective | They couldn't beat an empire with an army, so they trained a village girl to destroy it with love. One mistake and she's dead. |
| 2 | 8.55-11.68 | 3.128 | CUT | pull-out | 0.399 | 23.4/21.5 | MS | eye | defeated king, conqueror enthroned behind | red/gold throne, depth staging | Her king had just lost a war and become the Conqueror's |
| 3 | 11.76-14.47 | 2.711 | WHIP | push-in | 2.042 | 58.5/27.7 | MCU | low | conqueror (bead crown, moustache) | gold robe | servant. The Conqueror's old general warned. |
| 4 | 14.60-16.27 | 1.668 | WHIP | pull-out | 0.786 | 18.2/5.6 | MCU | eye | old general pointing, "kill him now" | dark armour | Kill him now! |
| 5 | 16.43-17.14 | 0.709 | WHIP | push-in | 1.743 | -0.8/-0.4 | MS | eye | conqueror enthroned, king foreground | red hall | He didn't. |
| 6 | 17.18-24.52 | 7.341 | ZOOM | pull-out | 0.165 | -21.2/-44.8 | CU | eye | king tasting stool sample | blue | When the conqueror fell sick, her king actually tasted his poop to diagnose him. Good news. You'll live. |
| 7 | 24.65-30.16 | 5.505 | WHIP | push-in | 5.585 | 150.5/-0.2 | MS | back | king beside sick conqueror's bed | red bedroom | Grossed out yet strangely moved. The conqueror set him free. Back home, |
| 8 | 30.49-36.41 | 5.923 | ZOOM | push-in | 4.711 | 2.8/9.0 | CU | eye | king licking gallbladder | blue | her king slept on bare sticks and licked a bitter gallbladder every morning. So he'd never forget his rage. |
| 9 | 36.58-41.67 | 5.088 | ZOOM | pull-out | 0.239 | -22.7/-71.6 | MS | eye | girl in red silk, trainer behind | river at sunset | Then he found his weapon. A silk washer' So beautiful. Legend says |
| 10 | 41.71-43.50 | 1.793 | CUT | push-in | 1.693 | 20.1/-37.0 | MS | eye | fish staring | underwater, blue light | fish forgot to swim |
| 11 | 43.63-46.00 | 2.377 | WHIP | pull-out | 0.832 | 51.0/75.1 | MS | eye | girl dancing with silk ribbons | rainy courtyard | when they saw her. Three years of training. |
| 12 | 46.05-46.67 | 0.626 | MATCH | pan/truck camera-left | 0.975 | 18.9/0.0 | MS | eye | girl dancing, flute | rain, pink light | Dance, music |
| 13 | 46.71-56.43 | 9.718 | MATCH | pull-out | 0.444 | -114.2/1.8 | MS | eye | girl and trainer face to face | rain, bamboo | walking like she floated. Her trainer fell in love with her. She loved him back. Mission. First he handed her to the Conqueror himself. |
| 14 | 56.47-59.18 | 2.711 | CUT | push-in | 3.369 | -0.5/-1.2 | CU | eye | conqueror blushing | bead crown | One look and,the Conqueror was hooked. |
| 15 | 59.23-71.45 | 12.221 | CUT | pull-out | 0.575 | 178.5/20.5 | WS | eye | girl walking corridor over jars, lanterns | night, warm lanterns | He built her a palace over giant hollow jars. So every step she took rang like music. He stopped ruling. The old general warned one last time. That girl will destroy us. |
| 16 | 71.49-81.54 | 10.052 | CUT | push-in | 9.28 | 36.2/13.1 | MS | eye | old general holding sword | red pillars | The Conqueror handed him a sword and ordered him to end his life, his dying wish. Cut out my eyes. Hang them on. The city gates so can watch our enemies march. In years later. |
| 17 | 81.79-82.37 | 0.584 | ZOOM | pull-out | 0.357 | -2.4/-5.7 | INS | eye | two eyeballs hung on gate | blue wall |  |
| 18 | 82.67-89.42 | 6.757 | ZOOM | pull-out | 0.189 | -65.9/-53.6 | WS | eye | city gate, army marching through | fog, fire glow | They marched right through that gate. Cornered, the conqueror covered his face and ended his life. Too ashamed |
| 19 | 89.46-94.30 | 4.838 | CUT | push-in | 33.898 | 197.1/1.8 | WS | eye | empty gate, red pillars | dusk blue | to meet his general in death. And the girl who brought down an empire. Some say her own king |
| 20 | 94.39-98.10 | 3.712 | CUT | pull-out | 0.105 | 0.5/-26.0 | WS | eye | king, guards, girl in sack on water | dock | drowned her. Too dangerous to keep alive. Others say |
| 21 | 98.22-104.77 | 6.548 | ZOOM | push-in | 3.128 | -99.8/8.7 | MS | eye | girl and trainer in boat | misty lake, mountains | her trainer came back and they vanished by boat forever. Her name was. Xi Shi. |
