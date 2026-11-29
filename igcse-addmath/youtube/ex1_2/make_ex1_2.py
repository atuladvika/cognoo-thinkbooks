import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_2/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex12.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_2/IGCSE_AddMath_Ex1.2_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # a small parabola with its range shaded on the y-axis
    ox, oy = 90, 670
    d.line((ox - 20, oy, ox + 260, oy), fill=WHITE, width=3); d.line((ox + 30, oy + 15, ox + 30, oy - 150), fill=WHITE, width=3)
    pts = [(ox + 30 + 25 * (x / 10), oy - 18 - 2.2 * ((x / 10 - 4) ** 2) * 6) for x in range(0, 81)]
    pts = [(ox + 30 + 2.6 * x, oy - 20 - 1.2 * ((x - 40) / 4) ** 2) for x in range(0, 81)]
    d.line([p for p in pts if p[1] > oy - 145], fill=(70, 190, 235), width=5)
    d.rounded_rectangle((ox + 23, oy - 145, ox + 37, oy - 20), 7, fill=TURQ)
    d.ellipse((ox + 30 + 104 - 9, oy - 20 - 9, ox + 30 + 104 + 9, oy - 20 + 9), fill=TURQ, outline=WHITE, width=2)
thumbnail("/home/claude/yt/ex1_2/IGCSE_AddMath_Ex1.2_thumbnail.png", "IGCSE ADD MATHS · EX 1.2", "Which outputs", "can f give?",
          "5 ideas to find the range", draw, lq.BG, lq.ATUL, lq.END)
