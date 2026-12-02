import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
for f in sys.argv[1:]:
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,info=m.transcribe(a,vad_filter=True)
    t=" ".join(s.text.strip() for s in segs)
    print("=== %s [%s %.2f] %s\n"%(f.split('/')[-1],info.language,info.language_probability,t),flush=True)
