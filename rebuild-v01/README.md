# Rebuild of video 1 (Basil I story)

The same story as sample video 1 (76.4 s), with my own script, code-drawn art and edit. It was built from the measured style in `video-analysis/` and measured with the same tools as the original.

- `rebuild01.mp4`: the rebuild (1080×1920, 24 fps, 76.375 s)
- `script.json`: 18 sentences, 198 words
- `shots.json`: 22-shot edit plan (scene, start, transition, camera move)
- `story_art.py`: scenes and characters, drawn in code (uses `test-video/` toolkit)
- `make01.py`: voice, captions, camera, transitions, grade, sound mix
- `compare01.py` → `comparison.md`: original vs rebuild, same measurement functions
- `contact_sheet.jpg`: one frame every 4 s

The side-by-side video is not committed because it contains the original footage.

## Where the rebuild is close (within 10%)
Duration, first caption time, words per caption, % runtime captioned, loudness (−16.1 LUFS), contrast, black point, WHIP share of transitions, composition weight in the centre.

## Where it is off
| metric | original | rebuild |
|---|---|---|
| Shots per minute | 20.4 | 17.3 |
| Crash zooms per minute | 25.1 | 14.1 |
| Fast-motion frames % | 26.1 | 9.8 |
| Mean luma | 114.7 | 78.9 |
| Shadow pixels % | 15.9 | 41.9 |
| Sharpness | 1639 | 817 |
| Edge density % | 9.45 | 5.81 |
| Distinct colours per frame | 3629 | 2336 |
| Words per minute | 170 | 156 |

See `comparison.md` for all 39 metrics.
