#!/bin/bash
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
S=/tmp/claude-0/s/928145969146/scratchpad; R=/home/user/MoneyLog/video-analysis
redo(){ cd $S/v$1 && python3 -I ../tools/script.py captions2.json script2.json >/dev/null && python3 -I ../tools/revote.py script2.json v$1.mp4 >/dev/null; echo "redo v$1 $?"; }
export -f redo; export S
printf "%s\n" 01 02 03 04 05 | xargs -P 4 -I{} bash -c 'redo {}'
cd $S
for i in $(seq -w 1 17); do python3 -I tools/restats.py v$i && python3 -I tools/metrics.py $i && python3 -I tools/report.py $i $R/v$i "$(python3 -I -c "import json;print(json.load(open('$S/titles.json'))['$i'])")"; done
python3 -I tools/aggregate.py $R && python3 -I tools/bible.py $R && python3 -I tools/scriptqa.py $R/script_qa.json
echo FINALDONE
