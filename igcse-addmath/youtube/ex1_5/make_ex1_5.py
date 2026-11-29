import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_5/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex15.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_5/IGCSE_AddMath_Ex1.5_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # a line whose lower part flips up into a V
    ox, oy = 60, 640
    d.line((ox, oy, ox + 290, oy), fill=WHITE, width=3)
    cx = ox + 140
    d.line((cx, oy, ox + 20, oy + 55), fill=(90, 110, 130), width=4)            # the part below (grey)
    d.line((ox + 20, oy - 55, cx, oy), fill=(70, 190, 235), width=5); d.line((cx, oy, ox + 270, oy - 60), fill=(70, 190, 235), width=5)
    d.ellipse((cx - 8, oy - 8, cx + 8, oy + 8), fill=TURQ)
    d.line((ox + 40, oy + 30, ox + 40, oy - 20), fill=TURQ, width=3); d.polygon([(ox + 40, oy - 30), (ox + 33, oy - 18), (ox + 47, oy - 18)], fill=TURQ)
thumbnail("/home/claude/yt/ex1_5/IGCSE_AddMath_Ex1.5_thumbnail.png", "IGCSE ADD MATHS · EX 1.5", "Draw |f(x)|?", "Flip it up!",
          "3 ideas for modulus graphs", draw, lq.BG, lq.ATUL, lq.END)
