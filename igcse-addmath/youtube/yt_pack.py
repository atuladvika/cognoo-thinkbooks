"""Cognoo YouTube upload assets: captions (.srt) from a lecture's SC lines + timeline.json, and a 1280x720 thumbnail."""
import json, sys, os, importlib.util
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONTS = "/home/claude/jeebook/fonts/"
def F(w, s): return ImageFont.truetype(FONTS + f"Poppins-{w}.ttf", s)
TURQ = (0, 207, 180); WHITE = (226, 246, 251); GOLD = (255, 200, 60); NAVY = (30, 67, 109); INK = (6, 30, 48)

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}".replace(",1000", ",999")
def srt(sc, timeline, out):
    rows = []; i = 1
    for (name, lead, lines), (n2, start, D, cues) in zip(sc, timeline):
        for (txt, *_), (off, dur) in zip(lines, cues):
            a = start + off; b = a + dur + .15
            txt = txt.replace("Die-na", "Dyna").replace("A I", "AI").replace("Men tor", "Mentor")
            rows.append(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n"); i += 1
    open(out, "w").write("\n".join(rows))
    return i - 1

def thumbnail(out, badge, line1, line2, sub, drawing, bg, atul, endcard):
    im = bg.copy().convert("RGBA").resize((1280, 720))
    a = atul.copy(); sc = 640 / a.height; a = a.resize((int(a.width * sc), 640), Image.LANCZOS)
    im.alpha_composite(a, (1280 - a.width + 20, 720 - a.height))
    d = ImageDraw.Draw(im)
    logo = endcard.convert("RGB").crop((470, 312, 1450, 545))
    px = logo.load()
    for yy in range(logo.height):
        for xx in range(logo.width):
            r, g, b = px[xx, yy]
            if min(r, g, b) > 200: px[xx, yy] = (255, 255, 255)
    logo = logo.resize((int(logo.width * 56 / logo.height), 56), Image.LANCZOS)
    d.rounded_rectangle((48, 44, 48 + logo.width + 60, 44 + 74 + 0), 37, fill=(255, 255, 255))
    lm = Image.new("L", logo.size, 0); lm.paste(255, (0, 0, logo.width, logo.height))
    im.paste(logo, (78, 53))
    f = F("Bold", 26); w = f.getlength(badge) + 76
    d.rounded_rectangle((48, 150, 48 + w, 200), 25, fill=TURQ); d.text((48 + w / 2, 175), badge, font=f, fill=INK, anchor="mm")
    d.text((44, 220), line1, font=F("Bold", 92), fill=WHITE); d.text((44, 322), line2, font=F("Bold", 92), fill=TURQ)
    d.text((48, 466), sub, font=F("Medium", 36), fill=WHITE)
    drawing(d)
    d.text((380, 600), "Guided by Atul Sir", font=F("Bold", 32), fill=GOLD, anchor="lm")
    im.convert("RGB").save(out)
    im.convert("RGB").resize((640, 360), Image.LANCZOS).save(out.replace(".png", "_640check.png"))
