"""YouTube pack assets for Class7_CT_Ch1_Lecture_v1.mp4: English captions from the approved script lines + timeline.json,
and the 1280 x 720 thumbnail. Run beside lecture_c7ch1.py, lecture_q1.py, yt_pack.py and timeline.json."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/c7ch1/"
sys.argv = [sys.argv[0]]
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_c7ch1 as m, lecture_q1 as lq
P = "Class7_CT_Ch1_Lecture"
tl = json.load(open("timeline.json"))
SC = [(n, ld, [(x[0].replace("Q I D", "Q-ID"), *x[1:]) for x in ls]) for n, ld, ls in m.SC]
print("captions", srt(SC, tl, OUT + P + "_captions_en.srt"))
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # one lakh and one crore as place-value numbers (from "What you need to know"), left of x 370; no question's answer
    for k, (num, name) in enumerate((("1,00,000", "one lakh"), ("1,00,00,000", "one crore"))):
        y = 548 + k * 62
        d.rounded_rectangle((50, y, 360, y + 52), 10, fill=(214, 247, 243))
        d.text((64, y + 26), num, font=F("Bold", 28), fill=(6, 30, 48), anchor="lm")
        d.text((348, y + 26), name, font=F("Bold", 20), fill=(30, 67, 109), anchor="rm")
thumbnail(OUT + P + "_thumbnail.png", "CBSE CLASS 7 · CT · CH 1", "How big is", "a crore?", "Large Numbers Around Us", draw, lq.BG, lq.ATUL, lq.END)
