import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_4/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex14.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_4/IGCSE_AddMath_Ex1.4_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # |A| = k splitting into two arrows
    d.text((50, 612), "|A| = k", font=F("Bold", 40), fill=WHITE, anchor="lm")
    for y, t_ in ((572, "A = k"), (652, "A = −k")):
        d.line((192, 612, 222, y), fill=WHITE, width=4)
        d.text((228, y), t_, font=F("Bold", 30), fill=TURQ, anchor="lm")
thumbnail("/home/claude/yt/ex1_4/IGCSE_AddMath_Ex1.4_thumbnail.png", "IGCSE ADD MATHS · EX 1.4", "|x| = ?", "Split in two!",
          "4 ideas for modulus equations", draw, lq.BG, lq.ATUL, lq.END)
