import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_3/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex13.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_3/IGCSE_AddMath_Ex1.3_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # two machines on a belt: g first, then f
    y = 630
    d.line((55, y, 360, y), fill=(40, 80, 105), width=5)
    for x, lt in ((150, "g"), (280, "f")):
        d.rounded_rectangle((x - 48, y - 40, x + 48, y + 40), 14, fill=(11, 47, 70), outline=TURQ, width=3)
        d.text((x, y - 2), lt, font=F("BoldItalic", 44), fill=TURQ, anchor="mm")
    d.ellipse((5, y - 25, 55, y + 25), fill=(214, 247, 243)); d.text((30, y), "x", font=F("BoldItalic", 28), fill=NAVY, anchor="mm")
    d.line((205, y, 228, y), fill=WHITE, width=4); d.polygon([(232, y), (222, y - 7), (222, y + 7)], fill=WHITE)
thumbnail("/home/claude/yt/ex1_3/IGCSE_AddMath_Ex1.3_thumbnail.png", "IGCSE ADD MATHS · EX 1.3", "fg or gf?", "Which first?",
          "4 ideas for composite functions", draw, lq.BG, lq.ATUL, lq.END)
