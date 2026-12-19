cd /tmp/claude-0/s/190715635837/scratchpad/b3d4
find anim phone -size -1k -delete
[ "$(find anim -size +1k | wc -l)" -ge 253 ] || FRAMES=0-252 PCT=50 /home/user/ext/bpyvenv/bin/python -I scene_v4.py $PWD/anim/f_#### 18 > anim_run.log 2>&1
find phone -size -1k -delete
[ "$(find phone -size +1k | wc -l)" -ge 136 ] || SHOT=phone FRAMES=0-135 PCT=55 /home/user/ext/bpyvenv/bin/python -I scene_v4.py $PWD/phone/p_#### 18 > phone_run.log 2>&1
echo RENDER DONE > render_done.txt
