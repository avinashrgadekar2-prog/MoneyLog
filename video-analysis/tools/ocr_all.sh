#!/bin/bash
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
S=/tmp/claude-0/s/928145969146/scratchpad
one(){ cd $S/v$1 && python3 -I ../tools/captions2.py v$1.mp4 captions.json captions2.json >ocr2.log 2>&1 && python3 -I ../tools/script.py captions2.json script2.json >>ocr2.log 2>&1 && python3 -I ../tools/revote.py script2.json v$1.mp4 >>ocr2.log 2>&1; echo "v$1 done $?"; }
export -f one; export S
printf "%s\n" 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 | xargs -P 4 -I{} bash -c 'one {}'
echo ALLDONE
