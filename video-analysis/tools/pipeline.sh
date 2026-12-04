#!/bin/bash
# full per-video pipeline: every frame
n=$1; S=/tmp/claude-0/s/928145969146/scratchpad; T=$S/tools; cd $S/v$n
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
{
python3 -I $T/struct.py v$n.mp4 struct.npz &&
python3 -I $T/shots.py v$n.mp4 frames.csv struct.npz shots.json &&
python3 -I $T/eventstrips.py v$n.mp4 shots.json $S/qa/v${n}_ev &&
python3 -I $T/audio.py v$n.mp4 shots.json audio.json &&
python3 -I $T/look.py v$n.mp4 look.csv palette.json &&
python3 -I $T/captions.py v$n.mp4 captions.json
} > pipeline.log 2>&1 && echo "v$n ok" || echo "v$n FAILED"
