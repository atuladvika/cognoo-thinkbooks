import sys, json, importlib.util
sys.path.insert(0, "/home/claude/yt"); sys.path.insert(0, "/home/claude/lec/q1")
from yt_pack import *
from PIL import Image, ImageDraw
import lecture_q1 as lq
L = "/home/claude/lec/intro/"
spec = importlib.util.spec_from_file_location("m", L + "intro_demo.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tl = json.load(open(L + "timeline.json"))
n = srt(m.SC, tl, "/home/claude/yt/intro_demo/IGCSE_AddMath_Introduction_Demo_captions_en.srt"); print("captions", n)
for name, st, D, _ in tl: print(name, f"{int(st//60)}:{int(st%60):02d}", round(D, 1))
COVER = Image.open(L + "pages/p-01.png").convert("RGB")
holder = {}
def draw(d):
    holder["d"] = d
thumbnail("/home/claude/yt/intro_demo/IGCSE_AddMath_Introduction_Demo_thumbnail.png", "IGCSE ADD MATHS · THINKBOOK GUIDE", "How this", "book works",
          "Think first. Answer later.", draw, lq.BG, lq.ATUL, lq.END)
# add the real cover, small, at bottom left
im = Image.open("/home/claude/yt/intro_demo/IGCSE_AddMath_Introduction_Demo_thumbnail.png").convert("RGBA")
c = COVER.resize((106, 149), Image.LANCZOS); sh = Image.new("RGBA", (126, 169), (0, 0, 0, 0))
from PIL import ImageFilter
ImageDraw.Draw(sh).rounded_rectangle((10, 14, 116, 163), 8, fill=(0, 0, 0, 140)); sh = sh.filter(ImageFilter.GaussianBlur(6))
im.alpha_composite(sh, (40, 545)); im.paste(c, (50, 550))
im = im.convert("RGB"); im.save("/home/claude/yt/intro_demo/IGCSE_AddMath_Introduction_Demo_thumbnail.png")
im.resize((640, 360), Image.LANCZOS).save("/home/claude/yt/intro_demo/IGCSE_AddMath_Introduction_Demo_thumbnail_640check.png")
