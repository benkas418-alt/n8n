#!/usr/bin/env bash
# v2 finishing chain: frames -> 1080x1920 -> one colour grade (pitup grade.py) -> vibrance + blue sky grad on sky shots
# -> HyperFrames montage (unchanged) -> mux with the v1 mix -> deliverable.
set -euo pipefail
S=/tmp/claude-0/s/190715635837/scratchpad; B=$S/b3d2; HF=$S/lushi_hf
cd $B
ffmpeg -loglevel error -y -framerate 30 -start_number 0 -i anim/f_%04d.jpg -frames:v 376 \
  -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -c:v libx264 -crf 14 -pix_fmt yuv420p raw.mp4
python3 -I $S/pitup-wt/pitup/tools/grade.py raw.mp4 graded.mp4
ffmpeg -loglevel error -y -f lavfi -i "color=white:s=1080x1920,format=rgb24,geq=r='if(lt(Y,H*0.55),255-105*pow(1-Y/(H*0.55),1.4),255)':g='if(lt(Y,H*0.55),255-65*pow(1-Y/(H*0.55),1.4),255)':b='if(lt(Y,H*0.55),255-17*pow(1-Y/(H*0.55),1.4),255)'" -frames:v 1 grad.png
K="0.75*(if(lt(T,1.2),1,if(lt(T,1.8),(1.8-T)/0.6,if(lt(T,9.0),0,if(lt(T,10.0),(T-9.0),1)))))"
ffmpeg -loglevel error -y -i graded.mp4 -loop 1 -i grad.png -filter_complex \
  "[0]format=gbrp,vibrance=intensity=0.3:bbal=1.4:rbal=0.8,format=gbrp[a];[1]format=gbrp[g];[a][g]blend=c0_expr='A*(1-$K)+A*B/255*$K':c1_expr='A*(1-$K)+A*B/255*$K':c2_expr='A*(1-$K)+A*B/255*$K':shortest=1,format=yuv420p" \
  -c:v libx264 -crf 15 -pix_fmt yuv420p b3d.mp4
[ -f $HF/assets/b3d_v1.mp4 ] || { cp $HF/assets/b3d.mp4 $HF/assets/b3d_v1.mp4; cp $HF/assets/b3d_last.jpg $HF/assets/b3d_last_v1.jpg; }
cp b3d.mp4 $HF/assets/b3d.mp4
ffmpeg -loglevel error -y -sseof -0.05 -i b3d.mp4 -frames:v 1 -q:v 2 $HF/assets/b3d_last.jpg
cd $HF && npx -y hyperframes@0.8.181 render . --quality high --fps 30 -o render_v2.mp4 > render_v2.log 2>&1
ffmpeg -loglevel error -y -i render_v2.mp4 -i $S/mus/mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84,aresample=48000" -c:a aac -b:a 192k -shortest /home/user/livrables/PitUp-Lubumbashi-3D-v2.mp4
echo POST OK
