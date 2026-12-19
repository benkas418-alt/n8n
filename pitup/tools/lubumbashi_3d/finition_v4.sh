#!/usr/bin/env bash
# v3 finishing: both Blender shots -> one film -> ONE colour grade for all of it (founder's rule) -> split back
# -> HyperFrames montage (words, logo, signature ending) -> mix at -14 LUFS -> deliverable.
set -euo pipefail
S=/tmp/claude-0/s/190715635837/scratchpad; B=$S/b3d4; HF=$S/lushi_hf4
cd $B
ffmpeg -loglevel error -y -framerate 30 -start_number 0 -i anim/f_%04d.jpg -frames:v 253 \
  -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -c:v libx264 -crf 14 -pix_fmt yuv420p raw_street.mp4
ffmpeg -loglevel error -y -framerate 30 -start_number 0 -i phone/p_%04d.jpg -frames:v 136 \
  -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,tpad=stop_mode=clone:stop=1" -c:v libx264 -crf 14 -pix_fmt yuv420p raw_phone.mp4
ffmpeg -loglevel error -y -i raw_street.mp4 -i raw_phone.mp4 -filter_complex "[0][1]concat=n=2:v=1" -c:v libx264 -crf 14 -pix_fmt yuv420p raw_all.mp4
python3 -I $S/pitup-wt/pitup/tools/grade.py raw_all.mp4 graded_all.mp4
ffmpeg -loglevel error -y -i graded_all.mp4 -t 8.4333 -c:v libx264 -crf 15 -pix_fmt yuv420p $HF/assets/street.mp4
ffmpeg -loglevel error -y -ss 8.4333 -i graded_all.mp4 -c:v libx264 -crf 15 -pix_fmt yuv420p $HF/assets/phone.mp4
cd $HF && npx -y hyperframes@0.8.181 render . --quality high --fps 30 -o render_v4.mp4 > render_v4.log 2>&1
ffmpeg -loglevel error -y -i render_v4.mp4 -i $S/mus3/mix3.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-14:TP=-2.5:LRA=11,alimiter=limit=0.7:level=false,volume=0.3dB,aresample=48000" -c:a aac -b:a 192k -shortest \
  /home/user/livrables/PitUp-Lubumbashi-vitrines-v4.mp4
echo POST3 OK
