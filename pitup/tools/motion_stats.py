# motion energy per frame: cuts, holds, smoothness, speed profile
import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    p=subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip().split(",")
    w,h=96,int(96*int(p[1])/int(p[0]))//2*2
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf",f"fps=30,scale={w}:{h},format=gray","-f","rawvideo","-"],capture_output=True).stdout
    v=np.frombuffer(raw,np.uint8).reshape(-1,h,w).astype(np.float32)
    d=np.abs(np.diff(v,axis=0)).mean(axis=(1,2))
    cut=d>25; hold=d<0.15
    n=len(d); dur=n/30
    # bursts: runs of motion; mean run length
    mov=(d>=0.15)&~cut
    runs=[];r=0
    for x in mov:
        if x:r+=1
        elif r:runs.append(r);r=0
    if r:runs.append(r)
    sm=d[mov]
    jerk=np.abs(np.diff(d))[mov[1:]&mov[:-1]].mean() if mov.sum()>2 else 0
    print(f"{f.split('/')[-1]:16s} {dur:5.1f}s coupes:{cut.sum():3d} ({cut.sum()/dur:.2f}/s) immobile:{hold.mean()*100:4.0f}% mouvement moyen:{sm.mean() if len(sm) else 0:5.2f} saccade:{jerk:5.2f} ratio saccade/mvt:{(jerk/sm.mean()) if len(sm) else 0:4.2f} durée moy. d'un mouvement:{np.mean(runs)/30 if runs else 0:4.2f}s")
