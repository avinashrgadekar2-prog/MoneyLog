# Video 10: How He Became California's First Millionaire

Measured over all **2404 frames** (100.167 s at 24.0 fps, 480x854, video 910 kbps). Every number below comes from every frame unless stated. Transition types and shot-content labels were assigned by inspecting every candidate/shot frame by frame; they are labels, not measurements.

## 1. Edit and pacing

| measure | value |
|---|---|
| Shots | 30 |
| Shots per minute | 17.97 |
| Transitions | 29 |
| In-shot motion events (fast moves that are not cuts) | 33 |
| Luma flashes | 0 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Shot length (s) | 3.174 | 1.583 | 0.458 | 1.429 | 2.812 | 5.587 | 7.292 |
| Transition length (frames) | 4.103 | 2.551 | 1.0 | 1.0 | 4.0 | 6.4 | 11.0 |

| shot length | shots |
|---|---|
| <1 s | 2 |
| 1-2 s | 6 |
| 2-3 s | 8 |
| 3-5 s | 10 |
| >=5 s | 4 |

| transition type | count | % |
|---|---|---|
| WHIP | 17 | 58.6 |
| CUT | 7 | 24.1 |
| ZOOM | 5 | 17.2 |

| whip/streak camera direction | count |
|---|---|
| up | 4 |
| right | 4 |
| left | 3 |
| down | 6 |

Transition key: CUT hard cut (incl. punch-ins) · WHIP motion-blurred whip/swish · STREAK horizontal smear/glitch · ZOOM zoom-through into next shot · WIPE object or cloth/smoke wipe · FGWIPE foreground occluder wipe · MORPH in-shot transformation · MATCH match cut (same framing, changed time/state) · DISSOLVE cross-dissolve.

## 2. Camera movement

Units: pixels per frame measured at 270x480 (multiply by 4 for 1080x1920). Image-flow direction is opposite to camera direction; the table below already states camera direction.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Motion magnitude inside shots | 4.109 | 4.788 | 0.001 | 0.144 | 2.01 | 11.598 | 26.253 |

| frames | % |
|---|---|
| Static (<0.3) | 15.1 |
| Slow (0.3-1.5) | 29.3 |
| Medium (1.5-4) | 20.4 |
| Fast (>=4) | 35.2 |
| Frames zooming in | 56.7 |
| Frames zooming out | 31.0 |

| dominant camera move per shot (robust feature-tracking fit) | shots | % |
|---|---|---|
| push-in | 19 | 63.3 |
| pull-out | 9 | 30.0 |
| tilt/crane camera-down | 2 | 6.7 |

Shots with >=15% push-in: **19**; with >=15% pull-out: **9**. Frames where the camera is scaling in: 50.8%, scaling out: 27.2%.

**Crash zooms** (>=3 consecutive frames each scaling >=4% in one direction): **40** (22 in, 18 out) = 23.96 per minute.

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Crash zoom length (frames) | 9.6 | 6.704 | 3.0 | 3.0 | 8.0 | 19.0 | 35.0 |
| Crash zoom total scale (x) | 1.585 | 1.626 | 0.025 | 0.127 | 1.295 | 3.659 | 6.388 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Total scale change per shot (x) | 2.948 | 8.336 | 0.005 | 0.128 | 1.317 | 3.212 | 47.455 |
| Zoom speed per shot (|%/s|) | 38.123 | 64.769 | 2.1 | 4.02 | 22.65 | 63.0 | 368.3 |
| Camera roll (|deg| per frame) | 0.031 | 0.106 | 0.0 | 0.0 | 0.003 | 0.071 | 1.981 |
| Tracking inlier fraction | 0.666 | 0.318 | 0.013 | 0.175 | 0.739 | 1.0 | 1.0 |

## 3. Light, contrast, shadow

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 132.441 | 22.962 | 67.641 | 103.401 | 134.297 | 160.541 | 195.617 |
| Contrast (luma SD) | 49.399 | 9.234 | 19.751 | 38.309 | 48.279 | 61.894 | 82.762 |
| Black point p1 | 23.048 | 16.855 | 3.0 | 9.0 | 19.0 | 49.0 | 159.0 |
| p5 | 43.93 | 28.334 | 4.0 | 11.0 | 39.0 | 82.7 | 169.0 |
| Median p50 | 138.343 | 32.733 | 62.0 | 99.0 | 139.0 | 181.0 | 201.0 |
| p95 | 196.613 | 13.343 | 129.0 | 180.0 | 196.0 | 217.0 | 232.0 |
| White point p99 | 210.322 | 13.441 | 159.0 | 194.0 | 211.0 | 225.0 | 247.0 |
| Dynamic range p99-p1 | 187.273 | 22.435 | 72.0 | 157.0 | 188.0 | 213.0 | 225.0 |
| % pixels in shadow (<50) | 9.506 | 9.08 | 0.0 | 1.029 | 6.681 | 23.397 | 48.08 |
| % pixels in highlight (>200) | 4.652 | 5.654 | 0.0 | 0.319 | 2.605 | 11.486 | 50.458 |
| % crushed (<8) | 0.619 | 1.776 | 0.0 | 0.007 | 0.203 | 0.495 | 12.659 |
| % clipped (>248) | 0.02 | 0.108 | 0.0 | 0.0 | 0.0 | 0.005 | 0.947 |
| Vignette (corner/centre luma) | 1.031 | 0.303 | 0.356 | 0.663 | 1.007 | 1.344 | 3.509 |

| frames | % |
|---|---|
| Dark frames (mean luma <60) | 0.0 |
| Bright frames (mean luma >160) | 11.4 |

| side of frame that is brighter (low-frequency shading, strongest 50% of frames) | % frames |
|---|---|
| top | 26.0 |
| top-right | 19.2 |
| bottom | 15.3 |
| top-left | 11.1 |
| right | 11.0 |
| bottom-right | 9.8 |
| bottom-left | 4.4 |
| left | 3.2 |

## 4. Colour and grade

| palette colour | % of pixels | L* | a* | b* |
|---|---|---|---|---|
| #F59693 | 19.55 | 72.1 | 35.7 | 17.5 |
| #EEB6C1 | 14.59 | 79.6 | 22.9 | 2.7 |
| #375CA5 | 13.67 | 40.3 | 11.8 | -42.4 |
| #9DADD9 | 9.94 | 71.0 | 4.9 | -23.4 |
| #17171A | 8.96 | 8.0 | 1.8 | -1.5 |
| #C76E56 | 8.4 | 56.3 | 33.8 | 29.3 |
| #4E434C | 8.1 | 29.8 | 7.2 | -3.3 |
| #428366 | 6.98 | 50.2 | -27.9 | 9.6 |
| #737DAF | 6.77 | 53.4 | 9.4 | -27.7 |
| #DFAD56 | 3.04 | 73.9 | 9.1 | 51.4 |

| hue range (deg) | % of pixels |
|---|---|
| 000-030 | 23.45 |
| 030-060 | 5.17 |
| 060-090 | 0.65 |
| 090-120 | 0.48 |
| 120-150 | 1.6 |
| 150-180 | 7.25 |
| 180-210 | 2.15 |
| 210-240 | 27.16 |
| 240-270 | 3.32 |
| 270-300 | 1.29 |
| 300-330 | 2.35 |
| 330-360 | 19.01 |
| neutral(<40 sat) | 6.14 |

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 116.38 | 17.58 | 67.466 | 96.516 | 115.35 | 138.868 | 194.745 |
| Colourfulness (Hasler-Susstrunk) | 87.329 | 11.334 | 38.67 | 72.645 | 86.905 | 99.25 | 127.0 |
| Neutral pixels % | 5.93 | 6.246 | 0.01 | 0.813 | 3.995 | 14.087 | 38.6 |
| Warmth R-B | 15.294 | 39.375 | -115.699 | -32.785 | 12.606 | 72.098 | 175.558 |
| Lab a* (green- / magenta+) | 14.371 | 9.03 | -11.089 | 2.669 | 14.554 | 25.125 | 36.189 |
| Lab b* (blue- / yellow+) | -0.185 | 12.423 | -35.448 | -15.521 | -0.326 | 15.781 | 64.708 |
| Shadow tint a* | 4.003 | 5.816 | -13.548 | -3.054 | 3.951 | 11.386 | 22.048 |
| Shadow tint b* | -3.661 | 8.736 | -33.963 | -15.311 | -3.026 | 6.224 | 20.093 |
| Highlight tint a* | 25.592 | 7.988 | -2.062 | 14.576 | 27.518 | 33.663 | 43.244 |
| Highlight tint b* | 11.133 | 10.775 | -21.571 | -5.545 | 12.213 | 22.444 | 66.578 |

## 5. Texture, focus, composition

| metric | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|
| Grain (high-pass SD in flat areas) | 3.961 | 2.976 | 0.252 | 0.934 | 3.243 | 8.201 | 14.36 |
| Sharpness (Laplacian var @270w) | 2123.427 | 1375.016 | 8.845 | 823.066 | 1839.307 | 3734.921 | 8310.924 |
| Centre/background sharpness ratio | 667.258 | 3670.382 | 0.065 | 1.256 | 6.965 | 538.654 | 45778.4 |
| Visual weight x (0 left, 1 right) | 0.497 | 0.043 | 0.303 | 0.458 | 0.5 | 0.543 | 0.764 |
| Visual weight y (0 top, 1 bottom) | 0.45 | 0.067 | 0.289 | 0.369 | 0.448 | 0.542 | 0.665 |
| Mirror symmetry (-1..1) | 0.357 | 0.216 | -0.436 | 0.081 | 0.367 | 0.621 | 0.861 |

Frames with visual weight in the centre third horizontally: **99.3%**

## 6. Sound

| measure | value |
|---|---|
| Integrated loudness (LUFS) | -15.7 |
| Loudness range (LU) | 3.4 |
| True peak (dBFS) | 0.1 |
| RMS mean / p10 / p90 (dBFS) | -18.63 / -27.14 / -12.39 |
| Silences >=150 ms below -40 dBFS | 1 (0.916 s) |
| Sound onsets per second | 3.423 |
| Strong onsets (top 5%) per second | 1.557 |
| Tempo estimate (BPM) | 114.8 |
| Spectral centroid (Hz) | 2283.9 |
| Verified transitions within 2 frames of a sound onset | 51.7% (chance 53.8%) |
| Verified transitions within 2 frames of a strong onset | 17.2% (chance 24.5%) |

| frequency band | % of energy |
|---|---|
| sub_bass_20_60 | 3.84 |
| bass_60_250 | 33.53 |
| low_mid_250_500 | 26.16 |
| mid_500_2k | 25.15 |
| upper_mid_2k_4k | 3.66 |
| presence_4k_6k | 1.81 |
| air_6k_11k | 5.83 |

## 7. Script (recovered from on-screen captions by OCR)

| measure | value |
|---|---|
| Captions | 96 |
| Words | 250 |
| Words per minute | 151.3 |
| Words per caption (mean) | 2.6 |
| Caption on-screen time mean / median (s) | 0.865 / 0.833 |
| Gap between captions (median s) | 0.125 |
| Runtime covered by captions | 82.9% |
| First caption at (s) | 0.125 |
| Sentences | 17 |
| Words per sentence (mean) | 14.71 |
| Questions / exclamations | 2 / 1 |
| Numerals | 4 |
| Caption height (px at 1080 wide, median) | 72.0 |
| Caption centre (x%, y% of frame) | 49.95 / 82.8 |
| Mean OCR confidence | 93.1 |
| Captions under 75% OCR confidence | 2 |

| words on screen at once | captions |
|---|---|
| 1 | 3 |
| 2 | 45 |
| 3 | 36 |
| 4 | 11 |
| 5 | 1 |
| 6 | 0 |

### Full script

> He bought every shovel in town, but there's nothing to dig His store is packed with pans and pickaxes that nobody is buying Everyone in town thinks he's going crazy. He just pulls a little bottle out of his pocket and smiles. So what's in the bottle? Up the river at his other store. Customers have started for whiskey with something that is definitely not money One morning he marches into the middle of the street, holds up the bottle and yells, gold, gold, gold from the American River. The whole town laughs at him. A neighbor yells, Sam! The only gold in this town is my grandma's tooth and she's still using it, What's in the bottle? He tips it and gold dust pours into his hand Here's the catch. It's 1848, in San Francisco News crawls in on horseback and gold. Rumors come and Nobody moves fora rumor They move for And that bottle is the proof Upriver men are digging gold out with kitchen And the only store on the road to the gold is his. The neighbor is still laughing when the first man runs for the river. Then ten more, then the neighbor. Within days, the town is empty and almost everyone stops at his store on the way out They pay 15 for a pan that cost him $0.20. That's 75 times what he paid. He becomes California's first millionaire The real gold the river. It was in selling the tools to find it.

## 8. Pacing curve (runtime split into 10 equal slices)

| slice | seconds | new shots | words/min | motion | luma | saturation | audio RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0.0-10.0 | 4 | 167.7 | 6.34 | 114.9 | 131.6 | -18.34 |
| 2 | 10.0-20.0 | 2 | 167.7 | 3.897 | 110.0 | 125.2 | -19.08 |
| 3 | 20.0-30.1 | 3 | 167.7 | 6.328 | 134.8 | 115.7 | -17.47 |
| 4 | 30.1-40.1 | 4 | 149.8 | 4.863 | 154.2 | 111.2 | -17.67 |
| 5 | 40.1-50.1 | 3 | 113.8 | 2.565 | 132.6 | 107.5 | -19.88 |
| 6 | 50.1-60.1 | 2 | 131.8 | 3.462 | 138.3 | 109.7 | -18.8 |
| 7 | 60.1-70.1 | 4 | 173.7 | 4.694 | 137.0 | 113.5 | -18.15 |
| 8 | 70.1-80.1 | 3 | 149.8 | 5.47 | 155.0 | 109.8 | -16.48 |
| 9 | 80.1-90.2 | 3 | 143.8 | 4.502 | 128.9 | 116.8 | -18.85 |
| 10 | 90.2-100.2 | 2 | 131.8 | 4.095 | 118.6 | 122.9 | -21.4 |

**First 3 seconds:** 1 shot(s), 8 words, mean motion 6.199. First sentence: "He bought every shovel in town, but there's nothing to dig His store is packed with pans and pickaxes that nobody is buying Everyone in town thinks he's going crazy." (first full stop at 11.5 s).

## 9. Shot list

| # | time (s) | dur | in | camera move (measured) | scale x | image shift x/y % | shot size | angle | subject / props | setting / light | narration over shot |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-2.71 | 2.708 | START | pull-out | 0.118 | 10.4/-24.7 | CU | eye | storekeeper (top hat, green coat) smug | blue planks, pink | He bought every shovel in town, but there's |
| 2 | 3.12-4.71 | 1.583 | ZOOM | push-in | 1.692 | 5.1/-21.4 | WS | eye | miner digging empty holes outside General Store | pink street, day | nothing to dig His store is packed |
| 3 | 4.92-9.00 | 4.083 | WHIP | push-in | 5.431 | -197.8/39.2 | MS | eye | rack of shovels and pickaxes | shop wall, hard shadows | with pans and pickaxes that nobody is buying Everyone in town |
| 4 | 9.08-11.46 | 2.375 | WHIP | push-in | 1.308 | -36.5/-0.4 | MS | eye | townsfolk peering through window | shop window | thinks he's going crazy. |
| 5 | 11.67-17.25 | 5.583 | WHIP | push-in | 3.17 | 43.4/30.6 | MS | eye | storekeeper's torso, hand in pocket | green coat | He just pulls a little bottle out of his pocket and smiles. So what's in the bottle? |
| 6 | 17.29-21.50 | 4.208 | CUT | tilt/crane camera-down | 0.902 | 1.1/-45.2 | WS | high | empty store, a few customers | interior, hard shadows | Up the river at his other store. Customers have started for whiskey |
| 7 | 21.67-24.58 | 2.917 | WHIP | push-in | 1.805 | -85.7/65.7 | INS | top | gold flake on table, bottle | wooden counter | that is definitely not money |
| 8 | 24.67-29.42 | 4.75 | ZOOM | pull-out | 0.129 | 41.3/12.6 | WS | eye | storekeeper bursts out of store | pink street | he marches into the middle of the street, holds up the bottle and yells, gold, gold, |
| 9 | 29.46-29.92 | 0.458 | CUT | push-in | 1.16 | -0.4/0.8 | CU | eye | storekeeper screaming "gold!" | - |  |
| 10 | 30.17-30.92 | 0.75 | WHIP | push-in | 1.176 | 0.4/-0.0 | INS | eye | hand holding bottle of gold dust | street |  |
| 11 | 31.00-35.58 | 4.583 | CUT | pull-out | 0.529 | -325.5/-4.5 | WS | eye | storekeeper waving bottle, crowd | street | gold from the American River. The whole town laughs at him. |
| 12 | 35.62-39.71 | 4.083 | CUT | pull-out | 0.838 | -90.7/-26.0 | CU | eye | miner shouting, hand cupped | pink | A neighbor yells, Sam! The only gold in this town is my grandma's tooth |
| 13 | 39.88-42.46 | 2.583 | WHIP | pull-out | 0.783 | 2.8/0.0 | CU | eye | old woman with chicken leg | - | and she's still using it, |
| 14 | 42.92-45.29 | 2.375 | WHIP | push-in | 1.506 | 14.8/-0.9 | MS | eye | boy in cap | crowd | What's in |
| 15 | 45.50-48.96 | 3.458 | WHIP | push-in | 2.263 | 10.7/-11.9 | INS | eye | hand tipping gold from bottle | green coat | the bottle? He tips it and gold dust pours |
| 16 | 49.00-54.62 | 5.625 | CUT | pull-out | 0.005 | -27.9/32.9 | WS | eye | storekeeper in crowd, "It's 1848" | street crowd | into his hand Here's the catch. It's 1848, in San Francisco News crawls in |
| 17 | 54.67-58.17 | 3.5 | CUT | pull-out | 0.098 | -25.2/-29.1 | WS | eye | rider on horse, "and gold" | street | on horseback and gold. Rumors come and |
| 18 | 58.42-60.25 | 1.833 | WHIP | push-in | 1.42 | 5.0/1.0 | MS | eye | townsfolk motionless | street | Nobody moves fora rumor |
| 19 | 60.38-64.17 | 3.792 | WHIP | push-in | 1.302 | 73.9/-11.5 | MS | eye | storekeeper holding bottle | street | They move for And that bottle is the proof |
| 20 | 64.42-66.71 | 2.292 | ZOOM | push-in | 3.592 | -1.2/43.0 | WS | eye | men panning in river | river valley, glints | Upriver men are digging gold out |
| 21 | 66.79-68.25 | 1.458 | CUT | push-in | 1.328 | 0.1/6.1 | CU | eye | bearded miner with spoon of gold | - | with kitchen And the only |
| 22 | 68.38-70.88 | 2.5 | WHIP | push-in | 47.455 | -11.7/68.2 | EWS | eye | lone store on river road | valley | store on the road to the gold is his. |
| 23 | 71.08-73.04 | 1.958 | ZOOM | push-in | 1.596 | -5.3/1.7 | CU | eye | neighbour grinning | - | The neighbor is still laughing |
| 24 | 73.38-79.04 | 5.667 | WHIP | push-in | 1.502 | 15.8/12.0 | EWS | high | miners walking out of town | empty street | man runs for the river. Then ten more, then the neighbor. Within days, |
| 25 | 79.17-82.88 | 3.708 | WHIP | push-in | 1.325 | -53.7/-3.2 | EWS | eye | empty town | day | the town is empty and almost everyone stops |
| 26 | 83.08-84.25 | 1.167 | WHIP | push-in | 1.994 | -0.8/4.0 | MS | eye | storekeeper at counter, pan "$15" | shop | on the way out |
| 27 | 84.38-86.67 | 2.292 | WHIP | push-in | 1.604 | 83.1/18.9 | CU | eye | storekeeper holding pan "$15" | - | They pay 15 for a pan |
| 28 | 86.88-94.17 | 7.292 | WHIP | pull-out | 0.849 | -45.8/11.9 | INS | eye | coin stack "x75" graphic | shop front | that cost him $0.20. That's 75 times what he paid. He becomes California's first millionaire |
| 29 | 94.42-96.25 | 1.833 | WHIP | tilt/crane camera-down | 1.04 | -0.0/-37.8 | MS | eye | miner holding empty pan | forest river | The real gold the river. |
| 30 | 96.38-100.17 | 3.792 | ZOOM | pull-out | 0.508 | 9.5/22.9 | MS | eye | storekeeper holding pan, smiling | shop | It was in selling the tools to find it. |
