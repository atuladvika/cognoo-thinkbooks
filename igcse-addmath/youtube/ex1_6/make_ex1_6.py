import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_6/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex16.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_6/IGCSE_AddMath_Ex1.6_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # 3 -> f -> 7 -> f^-1 -> 3
    y = 668
    def ball(x, t_):
        d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=(214, 247, 243)); d.text((x, y), t_, font=F("Bold", 26), fill=NAVY, anchor="mm")
    def box(x, t_, sup=None):
        d.rounded_rectangle((x - 36, y - 30, x + 36, y + 30), 12, fill=(11, 47, 70), outline=TURQ, width=3)
        d.text((x - (8 if sup else 0), y - 2), t_, font=F("BoldItalic", 34), fill=TURQ, anchor="mm")
        if sup: d.text((x + 6, y - 18), sup, font=F("Medium", 18), fill=TURQ, anchor="lm")
    def arr(x0, x1):
        d.line((x0, y, x1 - 6, y), fill=WHITE, width=3); d.polygon([(x1, y), (x1 - 9, y - 6), (x1 - 9, y + 6)], fill=WHITE)
    ball(40, "3"); arr(66, 88); box(126, "f"); arr(164, 186); ball(212, "7"); arr(238, 260); box(298, "f", "−1"); arr(336, 358); ball(384, "3")
d0 = draw
thumbnail("/home/claude/yt/ex1_6/IGCSE_AddMath_Ex1.6_thumbnail.png", "IGCSE ADD MATHS · EX 1.6", "Undo a", "function?",
          "4 ideas for inverse functions", draw, lq.BG, lq.ATUL, lq.END)
