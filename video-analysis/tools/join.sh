#!/bin/bash
# usage: join.sh NN part1 part2 ...
S=/tmp/claude-0/s/928145969146/scratchpad; n=$1; shift
mkdir -p $S/v$n/in && cat "$@" > $S/v$n/in/v$n.zip && cd $S/v$n/in && unzip -o -q v$n.zip || exit 1
f=$(find . -maxdepth 2 -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.mkv' -o -iname '*.webm' \) | head -1)
echo "$f"; mv "$f" ../v$n.mp4 && ffprobe -v error -show_entries format=duration:stream=width,height,avg_frame_rate -of csv=p=0 ../v$n.mp4
