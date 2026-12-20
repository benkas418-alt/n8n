#!/bin/bash
set -e
S=/tmp/claude-0/s/190715635837/scratchpad; B=$S/b3d5; HF=$S/lushi_hf5; cd $B
L="s_0 s_75 s_150 s_252 p_30 p_66 p_125"
# one colour grade for every still (founder's rule): stills -> one film -> grade.py -> back to stills
for n in $L; do ffmpeg -loglevel error -y -loop 1 -i st/$n.png -t 0.4 -r 30 -vf "scale=1188:2112,format=yuv444p" -c:v libx264 -crf 8 -pix_fmt yuv444p g_$n.mp4; done
ffmpeg -loglevel error -y $(for n in $L; do echo -i g_$n.mp4; done) -filter_complex "concat=n=7:v=1" -c:v libx264 -crf 8 -pix_fmt yuv444p raw_st.mp4
python3 -I $S/pitup-wt/pitup/tools/grade.py raw_st.mp4 graded_st.mp4
mkdir -p $HF/assets/st; i=0
for n in $L; do ffmpeg -loglevel error -y -ss $(python3 -c "print($i*0.4+0.2)") -i graded_st.mp4 -frames:v 1 -vf "unsharp=5:5:0.35" $HF/assets/st/$n.png; i=$((i+1)); done
cd $HF && npx -y hyperframes@0.8.181 render . --quality high --fps 30 -o render_v5.mp4 > render_v5.log 2>&1
ffmpeg -loglevel error -y -i render_v5.mp4 -i $S/mus3/mix3.wav -map 0:v -map 1:a -c:v libx264 -crf 16 -pix_fmt yuv420p \
  -vf "noise=alls=5:allf=t,vignette=PI/5" \
  -af "loudnorm=I=-14:TP=-2.5:LRA=11,alimiter=limit=0.7:level=false,volume=0.3dB,aresample=48000" -c:a aac -b:a 192k -shortest \
  /home/user/livrables/PitUp-Lubumbashi-vitrines-v5.mp4
echo POST5 OK
