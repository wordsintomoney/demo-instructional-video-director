#!/usr/bin/env python3
import shutil, subprocess
for name in ("python3","ffmpeg","ffprobe","node","npm","npx","hyperframes"):
    path=shutil.which(name)
    print(f"{name}: {path or 'not installed'}")
    if path and name in ("ffmpeg","ffprobe","node"):
        result=subprocess.run([path,"-version" if name.startswith("ff") else "--version"],capture_output=True,text=True)
        print(result.stdout.splitlines()[0] if result.stdout else result.stderr[:120])
print("Check browser, GSAP and HyperFrames availability in your project. No paid calls performed.")
