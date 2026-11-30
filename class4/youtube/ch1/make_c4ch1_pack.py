"""YouTube pack assets for Class4_CT_Ch1_Lecture_v1.mp4: English captions from the approved script lines + timeline.json,
and the 1280 x 720 thumbnail. Run beside lecture_c4ch1.py, lecture_q1.py, yt_pack.py and timeline.json."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/c4ch1/"
sys.argv = [sys.argv[0]]
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_c4ch1 as m, lecture_q1 as lq
P = "Class4_CT_Ch1_Lecture"
tl = json.load(open("timeline.json"))
SC = [(n, ld, [(x[0].replace("Q I D", "Q-ID").replace("S 4", "S4").replace("P 5", "P5").replace("T 3", "T3"), *x[1:]) for x in ls]) for n, ld, ls in m.SC]
print("captions", srt(SC, tl, OUT + P + "_captions_en.srt"))
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # a cube with "6 faces · 12 edges · 8 corners" (from "What you need to know"), left of x 370; no question's answer
    x, y, s = 95, 545, 62; c, h = s * .866, s * .5
    for poly, col in (([(x, y), (x + c, y + h), (x, y + 2 * h), (x - c, y + h)], (0, 207, 180)),
                      ([(x - c, y + h), (x, y + 2 * h), (x, y + 2 * h + s), (x - c, y + h + s)], (0, 160, 150)),
                      ([(x, y + 2 * h), (x + c, y + h), (x + c, y + h + s), (x, y + 2 * h + s)], (0, 127, 163))):
        d.polygon(poly, fill=col, outline=(226, 246, 251), width=3)
    for i, s_ in enumerate(("6 faces", "12 edges", "8 corners")):
        d.text((175, 548 + i * 40), s_, font=F("Bold", 30), fill=(255, 255, 255) if i else (0, 207, 180))
thumbnail(OUT + P + "_thumbnail.png", "CBSE CLASS 4 · CT · CH 1", "Shapes", "Around Us", "Cubes, nets and shape puzzles", draw, lq.BG, lq.ATUL, lq.END)
