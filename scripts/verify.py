#!/usr/bin/env python3
import argparse,json,subprocess
p=argparse.ArgumentParser(description="Probe and fully decode a video; does not replace human review.")
p.add_argument("file");p.add_argument("--width",type=int);p.add_argument("--height",type=int);p.add_argument("--voice-only",action="store_true")
a=p.parse_args()
j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",a.file]))
v=[s for s in j["streams"] if s["codec_type"]=="video"]; audio=[s for s in j["streams"] if s["codec_type"]=="audio"]
if len(v)!=1: p.error("Expected one video stream")
if a.width and v[0]["width"]!=a.width: p.error("Width mismatch")
if a.height and v[0]["height"]!=a.height: p.error("Height mismatch")
if a.voice_only and len(audio)!=1: p.error("Expected one audio stream; content must also be reviewed")
subprocess.run(["ffmpeg","-v","error","-xerror","-i",a.file,"-f","null","-"],check=True)
print(json.dumps({"width":v[0]["width"],"height":v[0]["height"],"fps":v[0]["avg_frame_rate"],"duration":j["format"]["duration"],"audio_streams":len(audio),"decode":"passed","visual_audio_review":"not performed by script"},indent=2))
