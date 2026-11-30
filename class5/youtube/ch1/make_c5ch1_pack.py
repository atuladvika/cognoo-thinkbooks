"""YouTube pack assets for Class5_CT_Ch1_Lecture_v1.mp4: English captions from the approved script lines + timeline.json,
and the 1280 x 720 thumbnail. Run beside lecture_c5ch1.py, lecture_q1.py, yt_pack.py and timeline.json."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/c5ch1/"
sys.argv = [sys.argv[0]]
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_c5ch1 as m, lecture_q1 as lq
P = "Class5_CT_Ch1_Lecture"
tl = json.load(open("timeline.json"))
SC = [(n, ld, [(x[0].replace("Q I D", "Q-ID"), *x[1:]) for x in ls]) for n, ld, ls in m.SC]
print("captions", srt(SC, tl, OUT + P + "_captions_en.srt"))
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
def draw(d):   # 47253 in place-value boxes (from "What you need to know"), left of x 370; no question's answer
    for i, ch in enumerate("47253"):
        x = 50 + i * 62
        d.rounded_rectangle((x, 560, x + 54, 626), 10, fill=(0, 207, 180) if i in (0, 4) else (214, 247, 243))
        d.text((x + 27, 593), ch, font=F("Bold", 40), fill=(6, 30, 48), anchor="mm")
    d.text((50, 640), "place value", font=F("Bold", 28), fill=(255, 255, 255))
thumbnail(OUT + P + "_thumbnail.png", "CBSE CLASS 5 · CT · CH 1", "We the", "Travellers – I", "Digits, place value and number puzzles", draw, lq.BG, lq.ATUL, lq.END)
