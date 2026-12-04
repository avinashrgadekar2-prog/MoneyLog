# Style bible: 17 videos, every frame measured

Corpus: **17 videos, 38,547 frames, 1606.81 s** (26.8 min). 438 shots, 422 transitions and 1684 captions, every one checked. Resolutions: {'1080x1920': 15, '480x854': 2}. Frame rates: {'24.0': 10, '23.976': 7}.

How to read this: **pooled** rows treat every frame, shot or caption from all 17 videos as one population. **per-video** rows take one value per video (n = 17), which shows how consistent the channel is. Transition types and shot size/angle are labels I gave to every transition and shot by looking at the frames. They are not computed measurements. Everything else is computed.

## 0. Per-video summary

| # | title | sec | shots | shots/min | median shot s | CUT % | WHIP+STREAK % | push/pull shots % | crash zooms/min | luma | contrast | sat | LUFS | wpm | caption cover % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | He Built The Monster That Killed Him | 76.375 | 26 | 20.43 | 2.312 | 36.0 | 44.0 | 84.6 | 14.14 | 114.723 | 48.839 | 141.55 | -16.1 | 170.4 | 85.9 |
| 02 | He Burned Alive To Save 400 Strangers | 97.014 | 33 | 20.41 | 2.419 | 36.4 | 33.3 | 84.8 | 22.88 | 96.523 | 52.847 | 121.14 | -16.5 | 158.7 | 85.8 |
| 03 | He Paid To Feed His Killers | 90.542 | 35 | 23.19 | 2.042 | 32.4 | 52.9 | 80.0 | 15.9 | 115.867 | 41.073 | 140.062 | -15.5 | 156.2 | 83.7 |
| 04 | He Planted Flowers For His Blind Wife | 91.125 | 26 | 17.12 | 2.833 | 24.0 | 56.0 | 92.3 | 26.34 | 110.643 | 47.829 | 123.242 | -17.1 | 149.3 | 84.4 |
| 05 | He Scammed The Wrong Cowboy | 82.042 | 22 | 16.09 | 2.646 | 38.1 | 38.1 | 77.3 | 19.01 | 108.826 | 45.62 | 121.846 | -16.1 | 154.0 | 86.5 |
| 06 | History's Most Shameless Gold Digger | 80.33 | 22 | 16.43 | 3.441 | 38.1 | 19.0 | 100.0 | 27.64 | 97.529 | 53.307 | 134.217 | -17.4 | 155.9 | 88.3 |
| 07 | How 22 Orphans Saved Millions of Lives | 87.125 | 22 | 15.15 | 3.521 | 61.9 | 28.6 | 86.4 | 21.35 | 121.139 | 50.124 | 102.948 | -16.6 | 159.8 | 86.1 |
| 08 | How a Chinese Spy Destroyed An Empire | 104.771 | 21 | 12.03 | 4.838 | 35.0 | 25.0 | 95.2 | 17.75 | 99.621 | 50.734 | 130.626 | -9.1 | 160.1 | 91.3 |
| 09 | How A Whole Town Got Away With Murder | 101.875 | 29 | 17.08 | 2.542 | 42.9 | 50.0 | 82.8 | 20.61 | 106.715 | 49.699 | 120.369 | -16.2 | 154.1 | 86.0 |
| 10 | How He Became California's First Millionaire | 100.167 | 30 | 17.97 | 2.812 | 24.1 | 58.6 | 93.3 | 23.96 | 132.441 | 49.399 | 116.38 | -15.7 | 151.3 | 82.9 |
| 11 | How He Won the Impossible Medal Twice | 85.377 | 27 | 18.97 | 2.628 | 34.6 | 46.2 | 74.1 | 15.46 | 103.369 | 47.401 | 119.45 | -17.1 | 165.0 | 91.0 |
| 12 | She Ate Toothpaste for 39 Days | 91.049 | 17 | 11.2 | 4.379 | 62.5 | 18.8 | 100.0 | 25.7 | 95.742 | 46.433 | 123.521 | -16.9 | 148.1 | 85.4 |
| 13 | The Most Dangerous Man Is A Dad | 118.618 | 31 | 15.68 | 3.378 | 43.3 | 46.7 | 80.6 | 18.72 | 85.642 | 47.369 | 135.649 | -17.4 | 161.0 | 86.2 |
| 14 | The World's Youngest Soldier of WWII | 104.875 | 21 | 12.01 | 3.375 | 60.0 | 15.0 | 81.0 | 24.03 | 100.287 | 47.152 | 90.547 | -16.5 | 168.0 | 85.5 |
| 15 | They Sent Divers Into A Desert Mine | 105.147 | 26 | 14.84 | 4.13 | 40.0 | 44.0 | 84.6 | 28.53 | 86.882 | 44.261 | 120.075 | -17.7 | 158.5 | 85.4 |
| 16 | Why Millions Cheer A Real Killer | 105.542 | 25 | 14.21 | 3.833 | 41.7 | 12.5 | 84.0 | 28.42 | 102.254 | 50.906 | 117.965 | -15.9 | 161.9 | 85.7 |
| 17 | The Smartest Man on Earth's Dumbest Mistake | 84.833 | 25 | 17.68 | 2.75 | 33.3 | 29.2 | 80.0 | 12.02 | 97.758 | 56.415 | 117.494 | -16.5 | 144.3 | 90.6 |

## 1. Edit

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Video length (s) | 17 | 94.518 | 11.055 | 76.375 | 81.357 | 91.125 | 105.305 | 118.618 |
| Shot length, pooled (s) | 438 | 3.52 | 2.664 | 0.042 | 0.863 | 2.792 | 7.072 | 16.516 |
| Shots per minute, per video | 17 | 16.499 | 3.113 | 11.2 | 12.022 | 16.43 | 20.418 | 23.19 |
| First shot length (s) | 17 | 4.862 | 2.42 | 0.875 | 1.685 | 4.671 | 8.278 | 9.875 |
| Last shot length (s) | 17 | 5.35 | 2.884 | 1.0 | 2.609 | 4.504 | 9.806 | 11.553 |
| In-shot fast moves per minute (not cuts) | 17 | 10.513 | 4.181 | 5.267 | 6.366 | 9.736 | 16.999 | 19.767 |

| shot length | % of all shots |
|---|---|
| <1 s | 13.0% |
| 1-2 s | 20.8% |
| 2-3 s | 18.7% |
| 3-5 s | 23.7% |
| >=5 s | 23.7% |

### Transitions (all labelled)

| type | count | % pooled | videos using it (of 17) | per-video median % | per-video min % | per-video max % | median length (frames) |
|---|---|---|---|---|---|---|---|
| CUT | 165 | 39.1% | 17 | 38.095 | 24.0 | 62.5 | 1.0 |
| WHIP | 159 | 37.7% | 17 | 36.0 | 12.5 | 58.621 | 5.0 |
| ZOOM | 50 | 11.8% | 16 | 11.765 | 0.0 | 30.0 | 5.5 |
| FGWIPE | 18 | 4.3% | 8 | 0.0 | 0.0 | 16.667 | 3.5 |
| MATCH | 10 | 2.4% | 4 | 0.0 | 0.0 | 16.667 | 1.0 |
| WIPE | 7 | 1.7% | 5 | 0.0 | 0.0 | 8.333 | 2.0 |
| DISSOLVE | 6 | 1.4% | 5 | 0.0 | 0.0 | 9.524 | 1.5 |
| MORPH | 4 | 0.9% | 4 | 0.0 | 0.0 | 5.0 | 9.0 |
| STREAK | 2 | 0.5% | 1 | 0.0 | 0.0 | 8.0 | 8.0 |
| FADE | 1 | 0.2% | 1 | 0.0 | 0.0 | 3.03 | 1.0 |

Key: CUT = hard cut, including punch-ins and jump cuts. WHIP = motion-blurred swish pan. STREAK = horizontal smear or glitch. ZOOM = zoom-through. WIPE = an object, cloth or smoke wipes the frame. FGWIPE = a foreground object passes the lens. MORPH = one image transforms into the next. MATCH = match cut. DISSOLVE / FADE = cross-dissolve / fade.

| whip/streak camera direction | count |
|---|---|
| left | 71 |
| right | 39 |
| down | 26 |
| up | 25 |

| part of video | CUT | WHIP | ZOOM | FGWIPE | MATCH | WIPE | DISSOLVE | MORPH | STREAK | FADE |
|---|---|---|---|---|---|---|---|---|---|---|
| first third | 54 | 48 | 17 | 6 | 6 | 3 | 2 | 4 | 0 | 0 |
| last third | 54 | 53 | 15 | 7 | 2 | 3 | 3 | 0 | 2 | 1 |
| middle third | 57 | 58 | 18 | 5 | 2 | 1 | 1 | 0 | 0 | 0 |

Luma flashes, all videos: 12.

## 2. Camera

| dominant move per shot (from feature tracking) | shots | % |
|---|---|---|
| push-in | 230 | 52.5% |
| pull-out | 144 | 32.9% |
| static camera, subject motion | 24 | 5.5% |
| pan/truck camera-right | 16 | 3.7% |
| static / subtle drift | 10 | 2.3% |
| pan/truck camera-left | 6 | 1.4% |
| tilt/crane camera-up | 5 | 1.1% |
| tilt/crane camera-down | 3 | 0.7% |

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Total scale change in a shot (x) | 438 | 3.641 | 14.878 | 0.005 | 0.296 | 1.206 | 5.385 | 250.418 |
| Zoom speed per shot (|% per s|) | 438 | 69.942 | 254.621 | 0.0 | 3.9 | 22.85 | 88.65 | 3025.2 |
| Crash zooms per minute, per video | 17 | 21.321 | 5.033 | 12.02 | 14.932 | 21.35 | 27.952 | 28.53 |
| Mean image motion per shot (px/frame at 270x480) | 438 | 3.518 | 2.019 | 0.031 | 1.505 | 3.168 | 5.995 | 14.464 |
| Subject (local) motion per shot | 438 | 3.276 | 1.914 | 0.031 | 1.407 | 3.013 | 5.541 | 14.199 |
| Frames that are static (%, per video) | 17 | 8.235 | 4.695 | 0.8 | 2.2 | 8.7 | 14.44 | 15.5 |
| Frames that are slow (%, per video) | 17 | 34.335 | 6.131 | 25.5 | 26.66 | 34.0 | 41.54 | 47.0 |
| Frames that are medium (%, per video) | 17 | 27.994 | 4.866 | 20.4 | 21.02 | 26.5 | 34.98 | 36.7 |
| Frames that are fast (%, per video) | 17 | 29.441 | 5.849 | 17.7 | 22.84 | 29.8 | 36.32 | 41.5 |

Crash zooms (at least 3 consecutive frames each scaling 4% or more in one direction): **576** in all (**320 in, 256 out**).

Motion classes: static < 0.3, slow 0.3–1.5, medium 1.5–4, fast ≥ 4 px/frame at 270x480.

## 3. Shot design (labels for all shots)

| shot size | shots | % |
|---|---|---|
| MS | 192 | 43.8% |
| WS | 99 | 22.6% |
| MCU | 51 | 11.6% |
| CU | 46 | 10.5% |
| INS | 23 | 5.3% |
| EWS | 20 | 4.6% |
| ECU | 7 | 1.6% |

| camera angle | shots | % |
|---|---|---|
| eye | 330 | 75.3% |
| high | 35 | 8.0% |
| back | 31 | 7.1% |
| low | 30 | 6.8% |
| top | 12 | 2.7% |

| opening shot size | videos |
|---|---|
| MS | 5 |
| MCU | 4 |
| CU | 3 |
| WS | 3 |
| ECU | 1 |
| EWS | 1 |

| closing shot size | videos |
|---|---|
| MS | 10 |
| WS | 5 |
| EWS | 1 |
| MCU | 1 |

Shot size between consecutive shots: same size 110 (29.3%), one step apart 50, two or more steps apart 215 (57.3%), n = 375.

| setting keyword in label | shots |
|---|---|
| night | 29 |
| day | 24 |
| dusk | 22 |
| sunset | 13 |
| interior | 12 |
| dawn | 2 |

## 4. Light, contrast, shadow (pooled over every frame)

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Mean luma (0-255) | 38547 | 103.956 | 30.669 | 0.0 | 64.101 | 104.476 | 144.134 | 244.088 |
| Contrast (luma SD) | 38547 | 48.733 | 11.325 | 0.0 | 34.501 | 48.661 | 63.255 | 99.28 |
| Black point p1 | 38547 | 13.813 | 14.256 | 0.0 | 1.0 | 10.0 | 31.0 | 159.0 |
| p5 | 38547 | 30.748 | 22.676 | 0.0 | 5.0 | 27.0 | 61.0 | 235.0 |
| Median luma p50 | 38547 | 102.903 | 40.282 | 0.0 | 52.0 | 99.0 | 160.0 | 248.0 |
| p95 | 38547 | 180.632 | 32.986 | 0.0 | 136.0 | 186.0 | 217.0 | 253.0 |
| White point p99 | 38547 | 200.57 | 26.716 | 0.0 | 169.0 | 204.0 | 230.0 | 255.0 |
| % pixels < 50 (shadow) | 38547 | 20.543 | 19.312 | 0.0 | 2.74 | 14.454 | 46.894 | 100.0 |
| % pixels > 200 (highlight) | 38547 | 4.543 | 6.883 | 0.0 | 0.008 | 1.436 | 14.062 | 98.394 |
| % pixels < 8 (crushed) | 38547 | 2.784 | 5.429 | 0.0 | 0.13 | 0.654 | 7.783 | 100.0 |
| % pixels > 248 (clipped) | 38547 | 0.049 | 0.746 | 0.0 | 0.0 | 0.0 | 0.003 | 49.19 |
| Sharpness (Laplacian var) | 38547 | 1537.192 | 1179.891 | 0.0 | 437.32 | 1215.87 | 3015.862 | 8583.678 |
| Dynamic range p99-p1 | 38547 | 186.757 | 28.046 | 0.0 | 153.0 | 189.0 | 218.0 | 252.0 |
| Vignette (corner/centre luma) | 38547 | 0.944 | 0.498 | 0.0 | 0.502 | 0.885 | 1.4 | 38.469 |
| Grain (high-pass SD) | 38543 | 2.973 | 2.039 | 0.018 | 0.909 | 2.564 | 5.601 | 19.593 |
| Depth of field (centre/top sharpness) | 38547 | 303.941 | 4987.225 | 0.0 | 1.369 | 10.256 | 358.939 | 901402.771 |

Dark frames (mean luma < 60): 7.5%. Bright frames (mean luma > 160): 2.3%.

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Per-video mean luma_0_255 | 17 | 104.468 | 11.634 | 85.642 | 92.198 | 102.254 | 117.976 | 132.441 |
| Per-video mean contrast_sd | 17 | 48.789 | 3.51 | 41.073 | 45.076 | 48.839 | 53.031 | 56.415 |
| Per-video mean shadow_pct_under50 | 17 | 20.182 | 7.999 | 6.804 | 10.426 | 19.36 | 28.551 | 38.924 |
| Per-video mean highlight_pct_over200 | 17 | 4.614 | 1.569 | 2.05 | 2.534 | 4.427 | 6.756 | 7.676 |

## 5. Colour and grade

| pooled palette (12 clusters, frame-weighted) | share | L* | a* | b* |
|---|---|---|---|---|
| #2A2F45 | 12.2% | 20.2 | 4.5 | -13.9 |
| #101218 | 11.6% | 5.7 | 1.2 | -3.4 |
| #364B7D | 11.2% | 32.8 | 8.8 | -30.5 |
| #737090 | 9.6% | 48.9 | 8.6 | -16.7 |
| #54443E | 9.4% | 30.5 | 6.6 | 6.2 |
| #E69281 | 9.3% | 68.8 | 30.6 | 22.2 |
| #936355 | 8.4% | 46.9 | 18.8 | 16.9 |
| #A1A9C4 | 7.8% | 69.4 | 4.0 | -14.6 |
| #E7C5B6 | 6.6% | 82.1 | 10.5 | 12.2 |
| #D76D4E | 6.0% | 58.1 | 39.7 | 36.3 |
| #3962B0 | 4.4% | 42.7 | 12.3 | -45.5 |
| #E0AC5C | 3.6% | 73.9 | 10.7 | 49.0 |

| hue (deg) | % of pixels |
|---|---|
| 000-030 | 23.46% |
| 030-060 | 8.6% |
| 060-090 | 0.81% |
| 090-120 | 0.62% |
| 120-150 | 1.33% |
| 150-180 | 1.56% |
| 180-210 | 5.19% |
| 210-240 | 32.66% |
| 240-270 | 4.12% |
| 270-300 | 1.74% |
| 300-330 | 2.33% |
| 330-360 | 9.89% |
| neutral(<40 sat) | 7.7% |

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Saturation (0-255) | 38547 | 121.919 | 27.091 | 0.0 | 88.877 | 120.747 | 156.686 | 254.289 |
| Warmth (R-B) | 38547 | 11.858 | 38.506 | -121.197 | -37.459 | 11.127 | 60.977 | 218.727 |
| Lab a* (green- / magenta+) | 38547 | 11.765 | 6.983 | -20.615 | 3.744 | 11.158 | 21.026 | 63.073 |
| Lab b* (blue- / yellow+) | 38547 | -0.353 | 12.767 | -48.625 | -17.085 | -0.749 | 16.131 | 77.791 |
| Shadow tint a* | 38547 | 4.723 | 4.914 | -20.569 | -1.402 | 4.802 | 10.354 | 38.846 |
| Shadow tint b* | 38547 | -7.893 | 10.785 | -54.621 | -22.381 | -6.879 | 4.598 | 29.382 |
| Highlight tint a* | 38547 | 14.138 | 9.611 | -20.863 | 2.306 | 13.544 | 27.255 | 45.671 |
| Highlight tint b* | 38547 | 22.755 | 19.191 | -27.941 | -0.561 | 20.464 | 47.763 | 81.511 |
| Colourfulness (Hasler-Süsstrunk) | 38547 | 73.637 | 21.85 | 0.0 | 45.0 | 72.74 | 102.14 | 146.62 |
| % neutral pixels | 38547 | 7.741 | 8.661 | 0.0 | 0.69 | 4.62 | 19.374 | 100.0 |

## 6. Composition (pooled over every frame; caption band excluded)

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Visual weight x (0 = left, 1 = right) | 38547 | 0.501 | 0.056 | 0.021 | 0.441 | 0.5 | 0.558 | 0.963 |
| Visual weight y (0 = top) | 38547 | 0.48 | 0.079 | 0.045 | 0.381 | 0.478 | 0.579 | 0.992 |
| Brightest region x | 38547 | 0.5 | 0.131 | 0.094 | 0.325 | 0.501 | 0.668 | 0.923 |
| Brightest region y | 38547 | 0.506 | 0.18 | 0.041 | 0.258 | 0.51 | 0.745 | 0.943 |
| Mirror symmetry (1 = perfect) | 38547 | 0.367 | 0.26 | -0.688 | 0.029 | 0.379 | 0.7 | 0.978 |
| Per-video % frames weighted to the centre third | 17 | 98.282 | 1.404 | 94.7 | 96.02 | 98.9 | 99.38 | 99.8 |

Frames whose visual weight sits in the horizontal centre third: **98.3%**.

## 7. Sound

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| integrated_LUFS | 17 | -16.135 | 1.861 | -17.7 | -17.4 | -16.5 | -15.62 | -9.1 |
| loudness_range_LU | 17 | 3.547 | 0.62 | 2.1 | 2.78 | 3.6 | 4.26 | 4.7 |
| true_peak_dBFS | 17 | -0.647 | 0.501 | -1.5 | -1.14 | -0.7 | 0.1 | 0.4 |
| rms_dbfs_mean | 17 | -19.315 | 2.123 | -21.06 | -20.678 | -19.78 | -18.59 | -11.31 |
| silence_total_s | 17 | 0.375 | 0.348 | 0.0 | 0.0 | 0.375 | 0.791 | 1.292 |
| onsets_per_s | 17 | 4.575 | 0.472 | 3.423 | 4.117 | 4.659 | 5.052 | 5.309 |
| strong_onsets_per_s | 17 | 1.292 | 0.129 | 1.089 | 1.186 | 1.24 | 1.501 | 1.557 |
| tempo_bpm | 17 | 120.776 | 7.16 | 110.0 | 110.0 | 120.2 | 127.28 | 136.0 |
| spectral_centroid_hz_mean | 17 | 2179.024 | 97.905 | 1992.3 | 2070.08 | 2189.2 | 2284.62 | 2361.5 |
| verified_transitions_near_onset_pct | 17 | 59.718 | 9.754 | 44.0 | 50.0 | 56.2 | 72.48 | 80.0 |
| chance_near_onset_pct | 17 | 66.406 | 5.222 | 53.8 | 61.28 | 66.2 | 72.06 | 74.5 |
| verified_transitions_near_strong_onset_pct | 17 | 14.888 | 5.802 | 3.8 | 6.98 | 16.7 | 20.0 | 25.0 |
| chance_near_strong_onset_pct | 17 | 20.712 | 1.974 | 17.1 | 19.22 | 19.8 | 23.92 | 24.5 |

| band energy % (per video) | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| sub_bass_20_60 | 17 | 3.454 | 2.904 | 1.26 | 1.654 | 2.76 | 4.912 | 14.21 |
| bass_60_250 | 17 | 49.652 | 5.326 | 33.53 | 46.676 | 49.84 | 53.432 | 61.9 |
| low_mid_250_500 | 17 | 23.431 | 2.989 | 15.82 | 19.692 | 24.27 | 26.268 | 27.08 |
| mid_500_2k | 17 | 17.129 | 2.907 | 12.9 | 13.612 | 17.22 | 19.796 | 25.15 |
| upper_mid_2k_4k | 17 | 2.045 | 0.514 | 1.52 | 1.552 | 1.97 | 2.562 | 3.66 |
| presence_4k_6k | 17 | 1.208 | 0.265 | 0.85 | 0.978 | 1.11 | 1.612 | 1.81 |
| air_6k_11k | 17 | 3.048 | 0.831 | 2.15 | 2.328 | 2.88 | 3.67 | 5.83 |

"near onset" means a transition starts within 2 frames of an audio onset. The chance rows give the same rate for random times, which is the baseline to compare against.

## 8. Pacing across the runtime (mean of 17 videos; each video cut into 10 equal slices)

| slice | runtime | new shots | words/min | motion | luma | saturation | RMS dBFS |
|---|---|---|---|---|---|---|---|
| 1 | 0-10% | 2.88 | 173.56 | 4.14 | 102.46 | 121.22 | -18.91 |
| 2 | 10-20% | 2.88 | 151.98 | 3.5 | 101.29 | 124.61 | -18.79 |
| 3 | 20-30% | 2.53 | 154.08 | 3.68 | 103.1 | 122.33 | -19.51 |
| 4 | 30-40% | 2.53 | 157.38 | 3.94 | 109.15 | 120.69 | -19.47 |
| 5 | 40-50% | 2.41 | 155.76 | 3.48 | 107.49 | 119.22 | -19.57 |
| 6 | 50-60% | 2.65 | 158.21 | 3.97 | 104.39 | 123.06 | -18.97 |
| 7 | 60-70% | 2.71 | 150.86 | 4.19 | 105.49 | 121.59 | -19.1 |
| 8 | 70-80% | 2.59 | 162.04 | 3.84 | 105.47 | 122.22 | -18.56 |
| 9 | 80-90% | 2.76 | 157.25 | 3.36 | 94.44 | 125.75 | -19.12 |
| 10 | 90-100% | 1.82 | 136.46 | 3.28 | 111.35 | 121.15 | -20.98 |

| metric | n | mean | sd | min | p10 | median | p90 | max |
|---|---|---|---|---|---|---|---|---|
| Shots in first 3 s | 17 | 1.176 | 0.381 | 1.0 | 1.0 | 1.0 | 2.0 | 2.0 |
| Words in first 3 s | 17 | 10.118 | 1.49 | 8.0 | 8.0 | 10.0 | 12.0 | 13.0 |
| Motion in first 3 s | 17 | 3.985 | 1.526 | 1.376 | 1.772 | 4.436 | 6.192 | 6.38 |
| Motion, whole video | 17 | 3.4 | 0.572 | 2.32 | 2.715 | 3.393 | 4.109 | 4.598 |
| Time to first full stop (s) | 17 | 5.301 | 2.059 | 2.92 | 3.543 | 4.458 | 7.428 | 11.5 |

