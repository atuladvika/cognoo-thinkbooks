"""YouTube pack assets for Class3_CT_Ch1_Lecture_v6.mp4: English captions from the approved script lines + timeline.json,
and the 1280 x 720 thumbnail. Run beside lecture_ch1.py, lecture_q1.py, yt_pack.py and timeline.json."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/ch1/"
sys.argv = [sys.argv[0]]
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_ch1 as m, lecture_q1 as lq
P = "Class3_CT_Ch1_Lecture"
tl = json.load(open("timeline.json"))
SC = [(n, ld, [(x[0].replace("C T", "CT").replace("Q I D", "Q-ID"), *x[1:]) for x in ls]) for n, ld, ls in m.SC]
print("captions", srt(SC, tl, OUT + P + "_captions_en.srt"))
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # N-I-N-E with a letter count (from "What you need to know"), left of x 370; no question's answer
    x0, y0 = 50, 548
    for i, ch in enumerate("NINE"):
        x = x0 + i * 74
        d.rounded_rectangle((x, y0, x + 62, y0 + 70), 12, fill=(0, 207, 180))
        d.text((x + 31, y0 + 35), ch, font=F("Bold", 42), fill=(6, 30, 48), anchor="mm")
        d.ellipse((x + 15, y0 + 84, x + 47, y0 + 116), fill=(255, 200, 60)); d.text((x + 31, y0 + 100), str(i + 1), font=F("Bold", 22), fill=(6, 30, 48), anchor="mm")
thumbnail(OUT + P + "_thumbnail.png", "CBSE CLASS 3 · CT · CH 1", "What's in", "a Name?", "Number names, letters and puzzles", draw, lq.BG, lq.ATUL, lq.END)
