"""YouTube pack assets for CBSE_CT_Classes3-8_Introduction_Demo_v2.mp4 (page 4 QR video, Classes 3 to 8):
English captions from the narration lines + timeline.json, and the 1280 x 720 thumbnail (three small covers, Classes 3, 6, 8).
Run beside intro_demo_c3.py, lecture_q1.py, yt_pack.py and the lecture's timeline.json."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
sys.argv = [sys.argv[0]]
from yt_pack import *
from PIL import Image, ImageDraw, ImageFilter
import intro_demo_c3 as m, lecture_q1 as lq
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/yt/cbse_intro/"
P = "CBSE_CT_Classes3-8_Introduction_Demo"
tl = json.load(open("timeline.json"))
# captions: written forms for the screen (quotes instead of commas, CT, Dyna, AI)
SC = []
for name, lead, lines in m.SC:
    L2 = []
    for (txt, *rest) in lines:
        txt = txt.replace("It turns, what is the answer, into, how did I work it out?", "It turns “What is the answer?” into “How did I work it out?”").replace("C T", "CT")
        L2.append((txt, *rest))
    SC.append((name, lead, L2))
n = srt(SC, tl, OUT + P + "_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
thumbnail(OUT + P + "_thumbnail.png", "CBSE CT · CLASSES 3 TO 8", "How this", "book works",
          "Think first. Answer later.", lambda d: None, lq.BG, lq.ATUL, lq.END)
im = Image.open(OUT + P + "_thumbnail.png").convert("RGBA")
for i, cls in enumerate((3, 6, 8)):          # a small fan of real covers, kept left of x 370
    c = m.page(f"cover{cls}").convert("RGB").resize((106, 149), Image.LANCZOS)
    x, y = 50 + i * 62, 550 - i * 6
    sh = Image.new("RGBA", (126, 169), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((10, 14, 116, 163), 8, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (x - 10, y - 5)); im.paste(c, (x, y))
im = im.convert("RGB"); im.save(OUT + P + "_thumbnail.png")
im.resize((640, 360), Image.LANCZOS).save(OUT + P + "_thumbnail_640check.png")
print("ok")
