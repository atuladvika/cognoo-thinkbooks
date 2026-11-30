"""Parallel render of lecture_c4ch1 (same frames as lecture_q1.render), then music and mux."""
import os, sys, json, math, subprocess
from multiprocessing import Process
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import lecture_c4ch1 as m
import lecture_q1 as lq
from PIL import Image
tl = json.load(open("timeline.json")); total = tl[-1][1] + tl[-1][2]
FPS = lq.FPS; n = int(math.ceil(total * FPS)); K = int(sys.argv[1]) if len(sys.argv) > 1 else 6
def work(k):
    a, b = n * k // K, n * (k + 1) // K
    p = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{lq.W}x{lq.H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", f"seg{k}.mp4"],
                         stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(a, b):
        T = i / FPS
        for name, st, D, cues in tl:
            if st <= T < st + D or name == tl[-1][0]: break
        t = T - st; fr = lq.BG.copy(); m.DRAW[name](fr, t, D, cues)
        out_a = 1 - lq.ease((t - (D - lq.FADE)) / lq.FADE) if name != "end" else 1
        in_a = lq.ease(t / lq.FADE) if name not in ("open",) else 1
        al = min(out_a, in_a)
        if al < 1: fr = Image.blend(lq.BG, fr, al)
        p.stdin.write(fr.convert("RGB").tobytes())
        if (i - a) % 900 == 0: print(k, i - a, b - a, flush=True)
    p.stdin.close(); p.wait()
ps = [Process(target=work, args=(k,)) for k in range(K)]
[p.start() for p in ps]; [p.join() for p in ps]
open("segs.txt", "w").write("".join(f"file 'seg{k}.mp4'\n" for k in range(K)))
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "segs.txt", "-c", "copy", "video.mp4"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run(["python3", "music_lowmem.py", "voice.wav", "mix.wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", m.OUT], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("done", flush=True)
