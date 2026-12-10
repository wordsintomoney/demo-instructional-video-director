#!/usr/bin/env python3
import argparse, json, subprocess
from pathlib import Path
p=argparse.ArgumentParser(description="Mux full narration only; reject insufficient picture duration.")
p.add_argument("video");p.add_argument("voice");p.add_argument("output")
a=p.parse_args()
def duration(path,kind):
    j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",path]))
    stream=next(s for s in j["streams"] if s["codec_type"]==kind)
    return float(stream.get("duration") or j["format"]["duration"])
v=duration(a.video,"video"); s=duration(a.voice,"audio")
if v+0.001<s: p.error(f"Picture {v:.3f}s is shorter than voice {s:.3f}s; extend visuals.")
out=Path(a.output)
if out.exists(): p.error("Output already exists; choose a new revision.")
tmp=out.with_name(out.stem+".partial.mp4")
try:
    subprocess.run(["ffmpeg","-nostdin","-v","error","-xerror","-n","-i",a.video,"-i",a.voice,"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",str(tmp)],check=True)
    subprocess.run(["ffmpeg","-v","error","-xerror","-i",str(tmp),"-f","null","-"],check=True)
    tmp.rename(out)
finally:
    if tmp.exists(): tmp.unlink()
