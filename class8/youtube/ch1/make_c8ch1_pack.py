"""YouTube pack assets for Class8_CT_Ch1_Lecture_v1.mp4: English captions from the approved script lines + timeline.json,
and the 1280 x 720 thumbnail. Run beside lecture_c8ch1.py, lecture_q1.py, yt_pack.py and timeline.json."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/c8ch1/"
sys.argv = [sys.argv[0]]
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_c8ch1 as m, lecture_q1 as lq
P = "Class8_CT_Ch1_Lecture"
tl = json.load(open("timeline.json"))
SC = [(n, ld, [(x[0].replace("Q I D", "Q-ID"), *x[1:]) for x in ls]) for n, ld, ls in m.SC]
print("captions", srt(SC, tl, OUT + P + "_captions_en.srt"))
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # squares and cubes tiles (from "What you need to know"), left of x 370; no question's answer
    for k, (lab, vals) in enumerate((("squares", (1, 4, 9, 16)), ("cubes", (1, 8, 27, 64)))):
        y = 548 + k * 62
        for i, v in enumerate(vals):
            x = 50 + i * 78
            d.rounded_rectangle((x, y, x + 66, y + 52), 10, fill=(214, 247, 243) if v != 1 else (0, 207, 180))
            d.text((x + 33, y + 26), str(v), font=F("Bold", 26), fill=(6, 30, 48), anchor="mm")
thumbnail(OUT + P + "_thumbnail.png", "CBSE CLASS 8 · CT · CH 1", "Square, cube", "or both?", "A Square and a Cube", draw, lq.BG, lq.ATUL, lq.END)
