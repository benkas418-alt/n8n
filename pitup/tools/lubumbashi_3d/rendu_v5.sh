#!/bin/bash
cd /tmp/claude-0/s/190715635837/scratchpad/b3d5; mkdir -p st
P=/home/user/ext/bpyvenv/bin/python
for f in 252 0 75 150; do [ -s st/s_$f.png ] || PCT=110 FRAME=$f $P -I scene_v5.py $PWD/st/s_$f.png 96 > st/log_s$f.txt 2>&1; done
for f in 30 66 125; do [ -s st/p_$f.png ] || SHOT=phone PLENS=68 PCT=110 FRAME=$f $P -I scene_v5.py $PWD/st/p_$f.png 96 > st/log_p$f.txt 2>&1; done
touch st/done.txt
