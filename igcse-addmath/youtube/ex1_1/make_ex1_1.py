import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/ex1_1v2/"
spec = importlib.util.spec_from_file_location("m", L + "lecture_ex11_v2.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/ex1_1/IGCSE_AddMath_Ex1.1_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):
    for cx in (110, 300): d.ellipse((cx - 45, 525, cx + 45, 675), outline=TURQ, width=4)
    for y in (560, 640): d.ellipse((100, y - 10, 120, y + 10), fill=WHITE)
    d.ellipse((290, 590, 310, 610), fill=TURQ)
    for y in (560, 640): d.line((122, y, 286, 600), fill=WHITE, width=4)
thumbnail("/home/claude/yt/ex1_1/IGCSE_AddMath_Ex1.1_thumbnail.png", "IGCSE ADD MATHS · EX 1.1", "One-one or", "many-one?",
          "5 ideas to tell mappings apart", draw, lq.BG, lq.ATUL, lq.END)
