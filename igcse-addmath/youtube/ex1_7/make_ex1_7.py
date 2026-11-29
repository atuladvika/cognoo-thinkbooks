import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_7/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex17.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_7/IGCSE_AddMath_Ex1.7_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # a curve and its mirror image in the dashed line y = x
    ox, oy, s = 70, 700, 33
    P = lambda x, y: (ox + x * s, oy - y * s)
    d.line((*P(-.3, 0), *P(4.6, 0)), fill=WHITE, width=3); d.line((*P(0, -.3), *P(0, 4.6)), fill=WHITE, width=3)
    k = 0
    while k < 4.4:
        d.line((*P(k, k), *P(min(k + .25, 4.4), min(k + .25, 4.4))), fill=WHITE, width=3); k += .45
    d.line([P(x / 20, (x / 20) ** 2 / 4) for x in range(0, 81)], fill=(70, 190, 235), width=5)
    d.line([P((x / 20) ** 2 / 4, x / 20) for x in range(0, 81)], fill=TURQ, width=5)
thumbnail("/home/claude/yt/ex1_7/IGCSE_AddMath_Ex1.7_thumbnail.png", "IGCSE ADD MATHS · EX 1.7", "Inverse graph?", "Use a mirror!",
          "3 ideas for inverse graphs", draw, lq.BG, lq.ATUL, lq.END)
