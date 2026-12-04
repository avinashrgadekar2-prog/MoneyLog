#!/bin/bash
n=$1; S=/tmp/claude-0/s/928145969146/scratchpad; T=$S/tools; cd $S/v$n; export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1
[ -f camera.csv ] || python3 -I $T/camera.py v$n.mp4 camera.csv >/dev/null; python3 -I $T/shots.py v$n.mp4 frames.csv struct.npz shots.json && rm -f $S/qa/v${n}_ev_*.jpg && python3 -I $T/eventstrips.py v$n.mp4 shots.json $S/qa/v${n}_ev >/dev/null &&
python3 -I $T/audio.py v$n.mp4 shots.json audio.json >/dev/null 2>&1 && python3 -I $T/script.py captions.json script.json >/dev/null &&
python3 -I $T/verify.py shots.json $( [ -f $S/labels/v$n.json ] && echo $S/labels/v$n.json || echo - ) verified.json
