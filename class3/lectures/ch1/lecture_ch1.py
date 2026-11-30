"""Atul Sir's guided lecture · CBSE Class 3 Computational Thinking · Chapter 1: What's in a Name? (v6).
Script: Class3_CT_Ch1_Lecture_v6_script.md (v6.1, approved 30 Nov 2026); the narration lines, tags and pauses are read
straight from that file, so the video always follows the approved script. Question blocks and Dyna boxes are sliced from
ThinkBook v14 (pages/p-NN.png, 150 dpi); each question also has its own animation panel. Nothing shows or says an answer:
every animation stops one step short. Renderer, voice and music: lecture_q1.py / lecture_ex12.py / music.py (IGCSE lectures)."""
import os, sys, re, math, json, asyncio
MY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, MY); os.chdir(MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "Class3_CT_Ch1_Lecture_v6.mp4"
SCRIPT = os.path.join(MY, "Class3_CT_Ch1_Lecture_v6_script.md")
AMBER = (242, 163, 58); CREAM = (255, 244, 224); RED = (224, 69, 58)

# ---------------- narration from the approved script ----------------
TAGS = {"K": ("-12%", "-2Hz"), "Q": ("-10%", "+3Hz"), "A": ("+6%", "+1Hz"), "O": ("-4%", "+0Hz"), "W": ("+2%", "+3Hz")}
def parse(md):
    sc, cur = [], None
    for ln in open(md, encoding="utf-8"):
        m = re.match(r"## \d+\. (\w+) ·", ln) or re.match(r"### 18\.(\d+) Practice", ln)
        if m:
            key = m.group(1) if ln.startswith("## ") else f"p{m.group(1)}"
            if key == "practice": key = "pintro"
            cur = [key, 0.4, []]; sc.append(cur); continue
        m = re.match(r"\| (\d+) \| (.+) \| ([KQAOW])[^|]* \| ([\d.]+) \|", ln)
        if m and cur:
            cur[2].append(L(m.group(2).strip(), TAGS[m.group(3)], int(float(m.group(4)) * 1000)))
    sc[0][1] = 1.5
    return [tuple(s) for s in sc] + [("end", 0.0, [])]
SC = parse(SCRIPT)
lq.END_LEN = 4.0

# ---------------- page slices ----------------
_pages = {}
def page(n):
    if n not in _pages: _pages[n] = Image.open(os.path.join(MY, "pages", f"p-{n:02d}.png")).convert("RGBA")
    return _pages[n]
SKROWS = {int(k): v for k, v in json.load(open(os.path.join(MY, "skillrows.json"))).items()}
# question number badge top, Dyna title top, YOUR TURN bottom (150 dpi page px), from the v14 PDF text
QPOS = {"q1": (12, 628, 795, 1041), "q2": (12, 1101, 1281, 1504), "q3": (13, 175, 398, 616), "q4": (13, 678, 931, 1155),
        "q5": (14, 175, 492, 738), "q6": (14, 800, 1019, 1219), "q7": (15, 175, 294, 510), "q8": (15, 572, 850, 1049),
        "q9": (15, 1111, 1306, 1527), "q10": (16, 175, 450, 674), "q11": (16, 735, 1019, 1240), "q12": (16, 1302, 1421, 1637),
        "q13": (17, 175, 345, 561), "spot": (17, 644, 1012, 1230),
        "p1": (18, 462, 598, 826), "p2": (18, 883, 1019, 1227), "p3": (19, 167, 303, 511), "p4": (19, 567, 703, 907),
        "p5": (19, 964, 1072, 1299), "p6": (20, 167, 354, 566), "p7": (20, 623, 765, 974), "p8": (20, 1029, 1137, 1346),
        "p9": (21, 167, 303, 510), "p10": (21, 567, 675, 874)}
def crops(key):
    pg, qy, dy, yb = QPOS[key]
    qx0 = 120 if key == "spot" else 90
    q = (pg, (qx0, qy - 14, 1190, dy - 26))
    dx0 = 150 if key == "spot" else 180
    dyn = (pg, (dx0, dy - 26, 1185 if key != "spot" else 1160, yb + 18))
    rows = [r for r in SKROWS[pg] if dy < r[0] < yb and r[2] < 300]
    return q, dyn, rows
CROPS = {"cover": (1, (0, 0, 1278, 1792)), "band10": (10, (0, 170, 1278, 380)), "know": (10, (90, 380, 1200, 600)),
         "routine": (11, (90, 170, 1200, 390)), "strip": (12, (90, 520, 1200, 612)), "dyna1": (12, (180, 769, 1185, 1059)),
         "qrcard": (17, (1180, 1690, 1450, 1990))}
for key in QPOS:
    q, dyn, rows = crops(key); CROPS[key + "_q"] = q; CROPS[key + "_d"] = dyn
_cache = {}
def slice_(name, w):
    k = (name, int(w))
    if k not in _cache:
        n, b = CROPS[name]; im = page(n).crop(b); h = int(im.height * w / im.width)
        im = im.resize((int(w), h), Image.LANCZOS)
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 16, fill=255)
        im.putalpha(m); _cache[k] = im
    return _cache[k]
def show(fr, name, x, y, w, a=1.0, lift=1.0):
    if a <= 0: return (0, 0)
    im = slice_(name, w); y = y + 40 * (1 - ease(lift))
    lay = layer()
    sh = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 36, im.width + 30, im.height + 36), 20, fill=(0, 0, 0, 120))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (int(x) - 30, int(y) - 30)); lay.alpha_composite(im, (int(x), int(y)))
    comp(fr, lay, a); return im.size
def ring(fr, box, t, t0, col=TURQ, a=1.0, r=14):
    u = appear(t, t0) * a
    if u <= 0: return
    pul = .5 + .5 * math.sin((t - t0) * 5)
    lay = layer(); d = ImageDraw.Draw(lay); x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 - 7, y0 - 7, x1 + 7, y1 + 7), r, outline=col + (int(150 + 100 * pul),), width=5)
    comp(fr, lay, u)
def kick(fr, t, k, runs): lay = layer(); d = ImageDraw.Draw(lay); header(d, k, runs); comp(fr, lay, appear(t, 0))

# ---------------- small drawing helpers for the animation panels ----------------
PX0, PY0, PX1, PY1 = 1170, 190, 1830, 640      # animation panel (right of the question)
def panel(fr, t):
    lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (PX0, PY0, PX1, PY1), fill=CARD + (235,), outline=TEAL + (140,), w=2, r=24); comp(fr, lay, appear(t, 0))
def cards(fr, t, t0, words, x, y, w=150, h=62, gap=14, cols=4, size=28, fill=MINT, col=NAVY, stagger=.25, hi=None):
    lay = layer(); d = ImageDraw.Draw(lay); any_ = False
    for i, s in enumerate(words):
        u = appear(t, t0 + i * stagger)
        if u <= 0: continue
        any_ = True; cx = x + (i % cols) * (w + gap); cy = y + (i // cols) * (h + gap) + 14 * (1 - u)
        f = fill if not (hi and i in hi) else TURQ
        d.rounded_rectangle((cx, cy, cx + w, cy + h), 14, fill=f + (int(255 * u),))
        d.text((cx + w / 2, cy + h / 2), s, font=F("Bold", size), fill=col + (int(255 * u),), anchor="mm")
    if any_: comp(fr, lay, 1)
def text(fr, t, t0, xy, s, size=30, col=WHITE, w="Medium", anchor="la"):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); ImageDraw.Draw(lay).text(xy, s, font=F(w, size), fill=col + (255,), anchor=anchor); comp(fr, lay, u)
def tick(d, x, y, s=18, col=TURQ): d.line((x - s, y, x - s / 3, y + s * .7, x + s, y - s * .7), fill=col, width=6, joint="curve")
def cross(d, x, y, s=14, col=RED): d.line((x - s, y - s, x + s, y + s), fill=col, width=6); d.line((x - s, y + s, x + s, y - s), fill=col, width=6)
def strip(fr, t, t0, s, x, y, cell=24, per=24, hl=(), slash=(), qmark=()):
    """Letter strip in rows of `per`; hl: [(i0, i1, colour, t_on)] boxes letters; slash: [(i0, i1, t_on)]; qmark: [(i, t_on)]."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", int(cell * .9))
    pos = lambda i: (x + (i % per) * cell, y + (i // per) * (cell + 22))
    for i0, i1, col, ton in hl:
        if t >= ton:
            a = appear(t, ton)
            for i in range(i0, i1 + 1):
                px, py = pos(i); d.rounded_rectangle((px - 1, py - 4, px + cell - 1, py + cell + 4), 5, fill=col + (int(200 * a),))
    for i, ch in enumerate(s):
        px, py = pos(i); d.text((px + cell / 2, py + cell / 2), ch, font=f, fill=WHITE + (255,), anchor="mm")
    for i0, i1, ton in slash:
        if t >= ton:
            a0 = pos(i0); a1 = pos(i1); d.line((a0[0], a0[1] + cell + 6, a1[0] + cell, a1[1] - 6), fill=RED + (255,), width=5)
    for i, ton in qmark:
        if t >= ton:
            px, py = pos(i); d.text((px + cell / 2, py - 22), "?", font=F("Bold", 30), fill=AMBER + (255,), anchor="mm")
    comp(fr, lay, u)
def amber(fr, t, t0, s):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", 28); w = f.getlength(s) + 130
    x0, y0 = PX0, PY1 - 78
    d.rounded_rectangle((x0, y0, x0 + w, y0 + 62), 31, fill=CREAM + (255,)); d.rounded_rectangle((x0, y0, x0 + 10, y0 + 62), 5, fill=AMBER + (255,))
    d.ellipse((x0 + 24, y0 + 9, x0 + 68, y0 + 53), fill=AMBER + (255,))
    d.ellipse((x0 + 32, y0 + 22, x0 + 60, y0 + 40), outline=NAVY + (255,), width=3); d.ellipse((x0 + 41, y0 + 26, x0 + 51, y0 + 36), fill=NAVY + (255,))
    d.text((x0 + 84, y0 + 31), s, font=f, fill=NAVY + (255,), anchor="lm"); comp(fr, lay, u)
def pause_pill(fr, t, t0, s="Pause the video and try!"):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); x0, y0, x1, y1 = 1250, 985, 1830, 1055
    d.rounded_rectangle((x0, y0, x1, y1), 35, fill=TURQ + (255,))
    d.rectangle((x0 + 40, y0 + 20, x0 + 49, y1 - 20), fill=INK); d.rectangle((x0 + 58, y0 + 20, x0 + 67, y1 - 20), fill=INK)
    d.text(((x0 + x1) / 2 + 30, (y0 + y1) / 2), s, font=F("Bold", 30), fill=INK, anchor="mm"); comp(fr, lay, u)

def find(c, lines, pred, after=0):
    for i, (txt, *_r) in enumerate(lines):
        if i >= after and pred(txt): return c[i][0]
    return None

# ---------------- question scene (chapter, Thinking Spot and practice) ----------------
SKN = ("Bridge", "Starter", "Slicer", "Echo", "Vault", "Roots", "Translator")
def q_scene(key, kicker, title, anim):
    lines = dict((n, l) for n, _, l in SC)[key]
    def draw(fr, t, D, c):
        kick(fr, t, kicker, [B(title[0]), BT(title[1])])
        qw = 1000; qs = qw / (CROPS[key + "_q"][1][2] - CROPS[key + "_q"][1][0])
        qsz = show(fr, key + "_q", 110, 190, qw, appear(t, 0), lift=appear(t, 0, .8))
        panel(fr, t)
        anim(fr, t, c, lines)
        # Dyna box: appears with the first skill line, rows ringed as each skill / YOUR TURN is spoken
        _, dyn, rows = crops(key); (pg, (dx0, dy0, dx1, dy1)) = dyn
        sks = [r[1] for r in rows]
        t1 = find(c, lines, lambda s: sks and sks[0] in s) or c[1][0]
        t2 = find(c, lines, lambda s: len(sks) > 1 and sks[1] in s)
        ty = find(c, lines, lambda s: s.lower().startswith("your turn"))
        if t2 is None: t2 = (find(c, lines, lambda s: s.startswith("Watch out")) or (t1 + (ty or D)) / 2)
        ty = find(c, lines, lambda s: s.lower().startswith("your turn"))
        tp = find(c, lines, lambda s: s.startswith("Pause the video"))
        dw = 1060; ds = dw / (dx1 - dx0); dyy = min(1080 - (dy1 - dy0) * ds - 22, 190 + qsz[1] + 30)
        if t >= t1 - .3:
            show(fr, key + "_d", 110, dyy, dw, appear(t, t1 - .3), lift=appear(t, t1 - .3, .7))
            if len(rows) >= 2:
                r1 = (110 + 8, dyy + (rows[0][0] - 10 - dy0) * ds, 110 + dw - 8, dyy + (rows[1][0] - 10 - dy0) * ds)
                r2 = (110 + 8, dyy + (rows[1][0] - 10 - dy0) * ds, 110 + dw - 8, dyy + (dy1 - 18 - 46 - dy0) * ds)
                ring(fr, r1, t, t1, TURQ, a=1 - appear(t, t2 - .2, .3))
                ring(fr, r2, t, t2, TURQ, a=1 - appear(t, (ty or D) - .2, .3))
            if ty is not None:
                ring(fr, (110 + 8, dyy + (dy1 - 18 - 44 - dy0) * ds, 110 + dw - 8, dyy + (dy1 - 10 - dy0) * ds), t, ty, TURQ)
        if tp is not None: pause_pill(fr, t, tp - .1)
    return draw

# ---------------- the animation panels ----------------
def a_q1(fr, t, c, L_):
    s = "FORHLKJLTEMELEVENDSKLFOURSDGSTWENTYSJLSIXTKSEVENL"
    i7 = s.rfind("SEVEN")
    strip(fr, t, c[0][0], s, PX0 + 34, PY0 + 40, cell=24, per=25,
          hl=[(i7, i7 + 4, OCEAN, c[5][0] + .8)])
    text(fr, t, c[5][0] + 1.6, (PX0 + 34, PY0 + 128), "SEVEN found. Next two letters: T, Y?", 24, AMBER, "Bold")
    cards(fr, t, c[2][0], ["SIXTY", "SIX", "TWENTY", "SEVENTY"], PX0 + 34, PY0 + 175, w=140, size=24)
    text(fr, t, c[3][0], (PX0 + 34, PY0 + 270), "Biggest first:  SEVENTY, SIXTY, TWENTY, SIX", 24, TURQ, "Bold")
    amber(fr, t, c[4][0], "Letters sit together, side by side")
def a_q2(fr, t, c, L_):
    text(fr, t, c[2][0], (PX0 + 34, PY0 + 30), "Check 1: three letters?", 28, TURQ, "Bold")
    cards(fr, t, c[2][0] + .3, ["TWO", "SIX", "TEN", "ONE"], PX0 + 34, PY0 + 80, w=140, size=30)
    if t >= c[2][0] + 2.0:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i in range(4): tick(d, PX0 + 34 + i * 154 + 120, PY0 + 90)
        comp(fr, lay, appear(t, c[2][0] + 2.0))
    text(fr, t, c[4][0], (PX0 + 34, PY0 + 175), "Check 2: vowels = 2 × consonants", 28, TURQ, "Bold")
    text(fr, t, c[4][0] + 1.5, (PX0 + 34, PY0 + 220), "3 letters: 2 vowels + 1 consonant", 28, WHITE)
    if t >= c[5][0] + 1.0:   # watch me: only TWO is circled, as an example
        lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", 54); x = PX0 + 60; y = PY0 + 290
        for ch in "TWO":
            d.text((x, y), ch, font=f, fill=WHITE); w = f.getlength(ch)
            if ch == "O": d.ellipse((x - 8, y - 2, x + w + 8, y + 66), outline=TURQ, width=5)
            x += w + 18
        d.text((x + 30, y + 30), "1 vowel", font=F("Medium", 30), fill=DIM, anchor="lm")
        comp(fr, lay, appear(t, c[5][0] + 1.0))
def balloon(d, cx, cy, n, black, r=42):
    d.line((cx, cy + r, cx + 8, cy + r + 50), fill=WHITE, width=3)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(20, 24, 30) if black else WHITE, outline=WHITE, width=3)
    d.text((cx, cy), str(n), font=F("Bold", 40), fill=WHITE if black else NAVY, anchor="mm")
def a_q3(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay)
    if t >= c[1][0]:
        balloon(d, PX0 + 110, PY0 + 90, 8, False); balloon(d, PX0 + 210, PY0 + 90, 5, True)
        d.rounded_rectangle((PX0 + 80, PY0 + 190, PX0 + 250, PY0 + 245), 10, fill=MINT); d.text((PX0 + 165, PY0 + 217), "FIVE8", font=F("Bold", 32), fill=NAVY, anchor="mm")
        if t >= c[2][0] + .8:
            u = ease((t - c[2][0] - .8) / 1.0); d.line((PX0 + 210, PY0 + 135, PX0 + 210 - 60 * u, PY0 + 135 + 50 * u), fill=TURQ, width=4)
        comp(fr, lay, appear(t, c[1][0]))
    text(fr, t, c[4][0], (PX0 + 300, PY0 + 70), "Rule:", 28, TURQ, "Bold")
    text(fr, t, c[4][0] + .5, (PX0 + 300, PY0 + 110), "black balloon in words", 26, WHITE)
    text(fr, t, c[4][0] + 1.0, (PX0 + 300, PY0 + 145), "+ white balloon as a digit", 26, WHITE)
    cards(fr, t, c[5][0], ["FOUR2", "SIX7"], PX0 + 300, PY0 + 200, w=150, size=24, cols=2)
    if t >= c[5][0] + 1.2:
        lay = layer(); d = ImageDraw.Draw(lay); tick(d, PX0 + 436, PY0 + 230, 11); tick(d, PX0 + 600, PY0 + 230, 11); comp(fr, lay, appear(t, c[5][0] + 1.2))
    text(fr, t, c[6][0], (PX0 + 34, PY0 + 320), "Last box: find the black balloon first.", 28, TURQ, "Bold")
def a_q4(fr, t, c, L_):
    text(fr, t, c[1][0], (PX0 + 34, PY0 + 30), "One-3  gives  1  2  3", 36, WHITE, "Bold")
    text(fr, t, c[3][0], (PX0 + 34, PY0 + 100), "Step 1: start at the word's number", 26, TURQ, "Bold")
    text(fr, t, c[4][0], (PX0 + 34, PY0 + 140), "Step 2: count on, as many as the digit", 26, TURQ, "Bold")
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); d.text((PX0 + 34, PY0 + 210), "Six-4 gives", font=F("Bold", 32), fill=WHITE)
        for i, n in enumerate((6, 7, 8, 9)):
            u = appear(t, c[5][0] + .5 + .45 * i)
            if u <= 0: continue
            x = PX0 + 250 + i * 70; d.text((x, PY0 + 210), str(n), font=F("Bold", 36), fill=WHITE + (int(255 * u),))
            d.ellipse((x + 2, PY0 + 270, x + 34, PY0 + 302), fill=TURQ + (int(255 * u),)); d.text((x + 18, PY0 + 286), str(i + 1), font=F("Bold", 20), fill=INK, anchor="mm")
        comp(fr, lay, 1)
    text(fr, t, c[6][0], (PX0 + 34, PY0 + 340), "Now: Four-3. Count what you write.", 28, TURQ, "Bold")
def shape(d, kind, cx, cy, r=22, col=WHITE):
    if kind == "sq": d.rectangle((cx - r, cy - r, cx + r, cy + r), fill=col)
    elif kind == "tri": d.polygon([(cx, cy - r), (cx + r, cy + r), (cx - r, cy + r)], outline=col, width=4); d.ellipse((cx - 5, cy + 3, cx + 5, cy + 13), fill=col)
    elif kind == "pent": d.regular_polygon((cx, cy, r), 5, fill=col)
    elif kind == "circ": d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=4); d.polygon([(cx, cy - 9), (cx + 9, cy + 7), (cx - 9, cy + 7)], fill=col)
    elif kind == "dia": d.regular_polygon((cx, cy, r), 4, rotation=45, fill=col)
def a_q5(fr, t, c, L_):
    if t >= c[1][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, (kind, n) in enumerate((("sq", 2), ("tri", 3), ("pent", 1))):
            u = appear(t, c[1][0] + .6 * i)
            if u <= 0: continue
            x = PX0 + 80 + i * 200; shape(d, kind, x, PY0 + 70); d.text((x + 40, PY0 + 70), f"× {n}", font=F("Bold", 34), fill=WHITE, anchor="lm")
        comp(fr, lay, 1)
    text(fr, t, c[2][0], (PX0 + 34, PY0 + 140), "Which comes out: the most, or the least?", 27, TURQ, "Bold")
    cards(fr, t, c[3][0], ["Box 2", "Box 3"], PX0 + 34, PY0 + 200, w=170, size=26, cols=2)
    if t >= c[3][0] + 1.0:
        lay = layer(); d = ImageDraw.Draw(lay); tick(d, PX0 + 175, PY0 + 230, 12); tick(d, PX0 + 359, PY0 + 230, 12); comp(fr, lay, appear(t, c[3][0] + 1.0))
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); d.text((PX0 + 34, PY0 + 285), "Box 4 groups:", font=F("Bold", 26), fill=TURQ)
        for i, kind in enumerate(("circ", "pent", "dia")):
            u = appear(t, c[4][0] + 1.0 + .5 * i)
            if u <= 0: continue
            x = PX0 + 90 + i * 200; shape(d, kind, x, PY0 + 370); d.text((x + 40, PY0 + 370), "× ?", font=F("Bold", 32), fill=WHITE, anchor="lm")
        comp(fr, lay, 1)
def a_q6(fr, t, c, L_):
    lanes = [("ROAD", (90, 90, 100)), ("WATER", (40, 110, 170)), ("AIR", (120, 170, 210))]
    if t >= c[3][0] - .2:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, (nm, col) in enumerate(lanes):
            u = appear(t, c[3][0] + .5 * i)
            if u <= 0: continue
            y = PY0 + 40 + i * 85; d.rounded_rectangle((PX0 + 34, y, PX1 - 34, y + 70), 14, fill=col + (int(220 * u),))
            d.text((PX0 + 60, y + 35), nm, font=F("Bold", 30), fill=WHITE + (int(255 * u),), anchor="lm")
            d.text((PX1 - 70, y + 35), "?", font=F("Bold", 40), fill=AMBER + (int(255 * u),), anchor="mm")
        comp(fr, lay, 1)
    text(fr, t, c[3][0] + 1.5, (PX0 + 34, PY0 + 320), "Where does each one travel?", 28, TURQ, "Bold")
def a_q7(fr, t, c, L_):
    cards(fr, t, c[0][0], ["5", "6", "8", "9"], PX0 + 34, PY0 + 40, w=140, size=34)
    cards(fr, t, c[3][0], ["FIVE", "SIX", "EIGHT", "NINE"], PX0 + 34, PY0 + 120, w=140, size=30, fill=WHITE)
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", 22)
        for i, ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            x = PX0 + 34 + i * 23.5; d.text((x, PY0 + 330), ch, font=f, fill=DIM)
        for i, ch in enumerate("FSEN"):
            u = appear(t, c[4][0] + .4 * i); x = PX0 + 94 + i * 154
            d.ellipse((x - 26, PY0 + 210, x + 26, PY0 + 262), fill=TURQ + (int(255 * u),)); d.text((x, PY0 + 236), ch, font=F("Bold", 32), fill=INK + (int(255 * u),), anchor="mm")
        comp(fr, lay, appear(t, c[4][0]))
    text(fr, t, c[5][0], (PX0 + 34, PY0 + 380), "Which is 2nd? Then back to a number.", 26, TURQ, "Bold")
def a_q8(fr, t, c, L_):
    text(fr, t, c[2][0], (PX0 + 34, PY0 + 40), "True circle?", 30, TURQ, "Bold")
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); y = PY0 + 120
        d.ellipse((PX0 + 60, y, PX0 + 140, y + 80), outline=WHITE, width=5); tick(d, PX0 + 100, y + 120)
        d.regular_polygon((PX0 + 270, y + 40, 44), 8, outline=WHITE, width=5); cross(d, PX0 + 270, y + 120)
        d.rounded_rectangle((PX0 + 400, y, PX0 + 480, y + 80), 8, outline=WHITE, width=5); cross(d, PX0 + 440, y + 120)
        comp(fr, lay, appear(t, c[3][0]))
    cards(fr, t, c[5][0], ["ONE", "FIVE", "NINE", "SIX"], PX0 + 34, PY0 + 290, w=140, size=28)
    amber(fr, t, c[4][0], "Only the letters in the circles")
def a_q9(fr, t, c, L_):
    s = "TWLVETOWELEVENSVENTHREEIFEIHGT"
    strip(fr, t, c[0][0], s, PX0 + 34, PY0 + 40, cell=28, per=20, slash=[(0, 4, c[4][0] + .5)])
    text(fr, t, c[4][0] + .8, (PX0 + 34, PY0 + 150), "a letter missing", 24, RED, "Bold")
    cards(fr, t, c[1][0], ["TWO", "SEVEN", "THREE", "EIGHT"], PX0 + 34, PY0 + 210, w=140, size=26)
    amber(fr, t, c[2][0], "Whole name, same order")
def a_q10(fr, t, c, L_):
    text(fr, t, c[1][0], (PX0 + 34, PY0 + 40), "Letters hiding inside letters:", 28, TURQ, "Bold")
    cards(fr, t, c[2][0] + .8, ["F", "L", "V", "I"], PX0 + 34, PY0 + 100, w=100, size=40, stagger=.5)
    cards(fr, t, c[4][0], ["FIFTY", "THIRTY", "EIGHTY-FIVE", "ELEVEN"], PX0 + 34, PY0 + 210, w=290, size=26, cols=2)
    amber(fr, t, c[3][0], "Use a letter again and again")
def a_q11(fr, t, c, L_):
    text(fr, t, c[1][0], (PX0 + 34, PY0 + 30), "1 and TWO:  1 + 2 = 3", 34, WHITE, "Bold")
    for i, (s, k) in enumerate((("1  Boxes: 1 TWO, 3 FOUR, 5 SIX, 7 EIGHT …", 4), ("2  Diamond = the sum: digit or word?", 5), ("3  Diamond place: below, above, below …", 6))):
        if c[k][0] is not None: cards(fr, t, c[k][0], [s], PX0 + 34, PY0 + 110 + i * 85, w=592, h=66, size=22, fill=MINT)
    text(fr, t, c[7][0], (PX0 + 34, PY0 + 380), "Cross out any option that breaks a rule.", 25, TURQ, "Bold")
def a_q12(fr, t, c, L_):
    cards(fr, t, c[0][0], ["1", "2", "5", "9"], PX0 + 34, PY0 + 40, w=140, size=34)
    cards(fr, t, c[1][0], ["ONE", "TWO", "FIVE", "NINE"], PX0 + 34, PY0 + 120, w=140, size=30, fill=WHITE)
    text(fr, t, c[2][0], (PX0 + 34, PY0 + 230), "Vowels: A  E  I  O  U", 34, TURQ, "Bold")
    text(fr, t, c[3][0], (PX0 + 34, PY0 + 300), "Exactly one = one circle, not two.", 28, WHITE, "Bold")
def a_q13(fr, t, c, L_):
    names = ["ZERO", "ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX", "SEVEN", "EIGHT", "NINE"]
    cards(fr, t, c[2][0], names, PX0 + 34, PY0 + 30, w=110, h=46, gap=10, cols=5, size=20, stagger=.15, hi=[0] if t < c[3][0] else None)
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, s in enumerate(("3 letters", "4 letters", "5 letters")):
            u = appear(t, c[3][0] + .4 * i); x = PX0 + 34 + i * 200
            d.rounded_rectangle((x, PY0 + 170, x + 185, PY0 + 330), 14, outline=TURQ + (int(255 * u),), width=3)
            d.text((x + 92, PY0 + 195), s, font=F("Bold", 24), fill=TURQ + (int(255 * u),), anchor="mm")
        comp(fr, lay, 1)
    amber(fr, t, c[4][0], "Count a repeated letter each time")
DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
def a_spot(fr, t, c, L_):
    if t < c[2][0]: return
    lay = layer(); d = ImageDraw.Draw(lay); x0, y0, cw_, rh = PX0 + 120, PY0 + 50, 72, 70
    for j, dd in enumerate(DAYS): d.text((x0 + j * cw_ + cw_ / 2, y0 - 22), dd, font=F("Bold", 20), fill=TURQ, anchor="mm")
    for i, nm in enumerate(("Raj", "Aryan", "Rahul")):
        d.text((PX0 + 30, y0 + i * rh + rh / 2), nm, font=F("Bold", 24), fill=WHITE, anchor="lm")
        for j in range(7): d.rectangle((x0 + j * cw_, y0 + i * rh, x0 + (j + 1) * cw_, y0 + (i + 1) * rh), outline=DIM, width=2)
    cell = lambda i, j: (x0 + j * cw_ + cw_ / 2, y0 + i * rh + rh / 2)
    if t >= c[4][0]:
        for j in (1, 3, 4): cross(d, *cell(0, j))
    if t >= c[5][0]:
        tick(d, *cell(1, 5)); tick(d, *cell(2, 0))
    comp(fr, lay, appear(t, c[2][0]))
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 290), "Different days: Raj can't go when", 26, TURQ, "Bold")
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 325), "Aryan or Rahul went.", 26, TURQ, "Bold")
def a_p1(fr, t, c, L_):
    if t >= c[1][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            x = PX0 + 34 + (i % 13) * 46; y = PY0 + 40 + (i // 13) * 90
            if ch == "F": d.rounded_rectangle((x - 4, y - 4, x + 42, y + 74), 8, fill=TURQ)
            d.text((x + 19, y + 15), ch, font=F("Bold", 28), fill=INK if ch == "F" else WHITE, anchor="mm")
            d.text((x + 19, y + 52), str(i + 1), font=F("Medium", 20), fill=INK if ch == "F" else DIM, anchor="mm")
        comp(fr, lay, appear(t, c[1][0]))
    cards(fr, t, c[3][0], ["F 6", "L ?", "O ?", "W ?", "E ?", "R ?"], PX0 + 34, PY0 + 260, w=92, size=24, cols=6, gap=6)
def a_p2(fr, t, c, L_):
    cards(fr, t, c[3][0], ["1 A", "5 X", "7 B", "8 T", "9 C", "2 M", "3 P", "4 D", "6 U"], PX0 + 34, PY0 + 40, w=108, h=54, gap=10, cols=5, size=24, stagger=.2)
    cards(fr, t, c[4][0], ["2 ?", "3 ?", "5 ?", "4 ?", "9 ?"], PX0 + 34, PY0 + 230, w=108, size=26, cols=5, gap=10, fill=WHITE)
def a_p3(fr, t, c, L_):
    rows = [("everything is fine", "knr lin hen"), ("there is something", "nso ons lin"), ("ask something now", "ksa nso wno")]
    if t >= c[0][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, (a, b) in enumerate(rows):
            y = PY0 + 40 + i * 80
            on = (t >= c[1][0] and i in (0, 1) and t < c[3][0]) or (t >= c[3][0] and i in (1, 2))
            d.rounded_rectangle((PX0 + 34, y, PX1 - 34, y + 64), 12, fill=(TURQ if on else MINT) + (255,))
            d.text((PX0 + 54, y + 32), a, font=F("Medium", 26), fill=NAVY, anchor="lm"); d.text((PX1 - 54, y + 32), b, font=F("Bold", 26), fill=NAVY, anchor="rm")
        comp(fr, lay, appear(t, c[0][0]))
    text(fr, t, c[5][0], (PX0 + 34, PY0 + 300), "there = ?", 34, TURQ, "Bold")
def a_p4(fr, t, c, L_):
    cards(fr, t, c[1][0], ["TR", "AI", "NS"], PX0 + 34, PY0 + 40, w=120, size=34, cols=3)
    cards(fr, t, c[2][0], ["RT", "IA", "SN"], PX0 + 34, PY0 + 130, w=120, size=34, cols=3, fill=WHITE)
    text(fr, t, c[2][0] + .5, (PX0 + 450, PY0 + 90), "each pair?", 28, TURQ, "Bold")
    cards(fr, t, c[3][0], ["PI", "ST", "OL"], PX0 + 34, PY0 + 260, w=120, size=34, cols=3)
def a_p5(fr, t, c, L_):
    text(fr, t, c[1][0], (PX0 + 34, PY0 + 40), "A = 1:  R 18 + A 1 + T 20 = 39, not 42", 28, WHITE, "Bold")
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, ch in enumerate("ZYXWVUTSRQPON"):
            x = PX0 + 34 + i * 46; d.text((x + 19, PY0 + 130), ch, font=F("Bold", 28), fill=WHITE, anchor="mm"); d.text((x + 19, PY0 + 168), str(i + 1), font=F("Medium", 20), fill=TURQ, anchor="mm")
        comp(fr, lay, appear(t, c[2][0]))
    cards(fr, t, c[4][0], ["L ?", "A ?", "T ?", "E ?"], PX0 + 34, PY0 + 240, w=130, size=30)
def a_p6(fr, t, c, L_):
    words = ["Precede", "Precision", "Precise", "Precept", "Preach", "Prelude"]
    if t >= c[0][0]:
        lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", 28)
        for i, w_ in enumerate(words):
            x = PX0 + 34 + (i % 2) * 310; y = PY0 + 40 + (i // 2) * 80; d.rounded_rectangle((x, y, x + 290, y + 62), 12, fill=MINT)
            xx = x + 20
            for j, ch in enumerate(w_):
                col = NAVY
                if j < 3: col = (150, 170, 180)
                if j == 3 and t >= c[2][0]: d.rounded_rectangle((xx - 3, y + 8, xx + f.getlength(ch) + 3, y + 54), 6, fill=TURQ)
                d.text((xx, y + 31), ch, font=f, fill=col, anchor="lm"); xx += f.getlength(ch)
        comp(fr, lay, appear(t, c[0][0]))
    text(fr, t, c[3][0], (PX0 + 34, PY0 + 300), "PREC… words: compare the next letter.", 26, TURQ, "Bold")
def a_p7(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 34, PY0 + 30), "RATIONALISATION", 40, WHITE, "Bold")
    cards(fr, t, c[1][0], ["R 1", "A 3", "T 2", "I 3", "O 2", "N 2", "L 1", "S 1"], PX0 + 34, PY0 + 110, w=138, h=54, gap=12, cols=4, size=26, stagger=.2)
    text(fr, t, c[3][0], (PX0 + 34, PY0 + 270), "Cross out an option that needs a letter", 26, TURQ, "Bold")
    text(fr, t, c[3][0], (PX0 + 34, PY0 + 305), "that is missing, or used up.", 26, TURQ, "Bold")
def a_p8(fr, t, c, L_):
    cards(fr, t, c[1][0], ["Fruit shop", "Vegetable shop"], PX0 + 34, PY0 + 40, w=290, h=70, size=28, cols=2, fill=WHITE)
    cards(fr, t, c[1][0] + .8, ["Apple ?", "Carrot ?", "Orange ?", "Guava ?"], PX0 + 34, PY0 + 170, w=140, size=24)
def a_p9(fr, t, c, L_):
    cards(fr, t, c[0][0], ["27", "18", "15", "14"], PX0 + 34, PY0 + 40, w=140, size=36)
    cards(fr, t, c[1][0], ["2s table?", "3s table?", "5s table?", "9s table?"], PX0 + 34, PY0 + 150, w=140, size=22, fill=WHITE)
    text(fr, t, c[2][0], (PX0 + 34, PY0 + 270), "A rule for three… test the fourth.", 26, TURQ, "Bold")
def a_p10(fr, t, c, L_):
    nums = [7, 12, 19, 28, 39]
    if t >= c[0][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, n in enumerate(nums + ["?"]):
            x = PX0 + 70 + i * 105; d.ellipse((x - 36, PY0 + 210, x + 36, PY0 + 282), fill=(MINT if n != "?" else WHITE))
            d.text((x, PY0 + 246), str(n), font=F("Bold", 30), fill=NAVY, anchor="mm")
            if i and t >= c[1][0] + .4 * i:
                d.arc((x - 105, PY0 + 140, x, PY0 + 250), 200, 340, fill=TURQ, width=4); d.text((x - 52, PY0 + 140), "?", font=F("Bold", 28), fill=AMBER, anchor="mm")
        comp(fr, lay, appear(t, c[0][0]))
    text(fr, t, c[2][0], (PX0 + 34, PY0 + 330), "How do the gaps grow?", 28, TURQ, "Bold")

# ---------------- other scenes ----------------
def sc_open(fr, t, D, c):
    show(fr, "cover", 110, 200, 420, appear(t, .1, 1.0), lift=appear(t, .1, 1.0))
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "ATUL SIR'S GUIDED LECTURE · CBSE CLASS 3 · CT":
        d.text((x, 200), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 240), "Chapter 1", font=F("Bold", 64), fill=WHITE); d.text((600, 320), "What's in a Name?", font=F("Bold", 64), fill=TURQ)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 470
    rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
    if t < c[2][0] - .2:
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this lesson.", font=F("Medium", 30), fill=WHITE)
    else:
        d.text((bx + 30, by + 30), "Number names, letters,", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 74), "and clever puzzles.", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 124), "Ready? Let's go!", font=F("Bold", 32), fill=TURQ)
    comp(fr, lay, appear(t, c[0][0] - .2, .35))
def sc_need(fr, t, D, c):
    kick(fr, t, "BEFORE WE START", [B("What you "), BT("need to know")])
    W1 = 1500; s = W1 / 1110; x0, y0 = 210, 240
    show(fr, "know", x0, y0, W1, appear(t, 0), lift=appear(t, 0, .8))
    boxes = [(120, 432, 655, 500), (665, 432, 1190, 500), (120, 512, 655, 584), (665, 512, 1190, 584)]
    for k_ in range(4):
        t0 = c[1 + k_][0]; t1 = c[2 + k_][0]
        b = boxes[k_]; bb = (x0 + (b[0] - 90) * s, y0 + (b[1] - 380) * s, x0 + (b[2] - 90) * s, y0 + (b[3] - 380) * s)
        ring(fr, bb, t, t0, TURQ, a=1 - appear(t, t1 - .1, .3))
        if t >= t0 + .8:   # a tick in the box
            lay = layer(); d = ImageDraw.Draw(lay); tick(d, bb[0] + 32, (bb[1] + bb[3]) / 2, 14); comp(fr, lay, appear(t, t0 + .8))
    if t >= c[4][0] + 2.5:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, ch in enumerate("NINE"):
            u = appear(t, c[4][0] + 2.5 + .4 * i); x = 560 + i * 120
            d.text((x, 720), ch, font=F("Bold", 80), fill=WHITE + (int(255 * u),)); d.ellipse((x + 10, 830, x + 58, 878), fill=TURQ + (int(255 * u),))
            d.text((x + 34, 854), str(i + 1), font=F("Bold", 26), fill=INK, anchor="mm")
        comp(fr, lay, 1)
def sc_routine(fr, t, D, c):
    kick(fr, t, "MY STARTING ROUTINE", [B("Four steps for "), BT("every question")])
    W1 = 1500; s = W1 / 1110; x0, y0 = 210, 220
    if t < c[5][0] + .2:
        show(fr, "routine", x0, y0, W1, appear(t, 0) * (1 - appear(t, c[5][0] - .2, .4)), lift=appear(t, 0, .8))
        for k_, (a, b) in enumerate(((101, 360), (373, 632), (645, 904), (917, 1176))):
            t0 = c[1 + k_][0]; t1 = c[2 + k_][0]
            ring(fr, (x0 + (a - 90) * s, y0 + (228 - 170) * s, x0 + (b - 90) * s, y0 + (384 - 170) * s), t, t0, TURQ, a=1 - appear(t, t1 - .1, .3))
    else:
        show(fr, "strip", 210, 200, 1500, appear(t, c[5][0]), lift=appear(t, c[5][0], .8))
        show(fr, "dyna1", 300, 400, 1320, appear(t, c[5][0] + .3), lift=appear(t, c[5][0] + .3, .8))
        s2 = 1500 / 1110
        for k_, (a, b) in enumerate(((104, 352), (376, 624), (648, 896), (920, 1176))):
            tt = [c[6][0], c[6][0] + 2.2, c[7][0], c[7][0] + 2.3][k_]
            ring(fr, (210 + (a - 90) * s2, 200 + (532 - 520) * s2, 210 + (b - 90) * s2, 200 + (604 - 520) * s2), t, tt, TURQ, a=1 - appear(t, tt + 2.0, .3))
def sc_pintro(fr, t, D, c):
    kick(fr, t, "MORE THINKING PRACTICE", [B("Ten more "), BT("questions to practise")])
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 520), "10 questions · each with Dyna's two skills", font=F("Bold", 48), fill=WHITE, anchor="mm")
    d.text((W / 2, 600), "and a YOUR TURN line", font=F("Bold", 48), fill=TURQ, anchor="mm"); comp(fr, lay, appear(t, .3))
QR = Image.open(os.path.join(MY, "dummy_qr.png")).convert("RGBA")
ENDC = Image.open(os.path.join(MY, "endcard_cbse.png")).convert("RGBA")   # CBSE disclaimer line (the IGCSE end card names Cambridge)
def sc_dyna(fr, t, D, c):
    kick(fr, t, "STILL STUCK?", [B("Ask "), BT("Dyna online")])
    lay = layer(); d = ImageDraw.Draw(lay); x = 360
    d.rounded_rectangle((x, 230, x + 250, 670), 36, fill=(16, 32, 48), outline=WHITE, width=4); d.rounded_rectangle((x + 16, 270, x + 234, 630), 18, fill=(245, 252, 253))
    lay.alpha_composite(QR.resize((180, 180)), (x + 35, 330)); d.text((x + 125, 540), "DEMO CODE", font=F("Bold", 20), fill=NAVY, anchor="mm")
    s_ = (t - c[0][0]) / 1.2
    if 0 < s_ < 1.5: yy = 330 + 180 * (s_ % 1); d.line((x + 30, yy, x + 220, yy), fill=TURQ, width=5)
    comp(fr, lay, appear(t, 0))
    lay = layer(); d = ImageDraw.Draw(lay)
    lay.alpha_composite(lq.DYNA.resize((300, 300)), (1000, 260)); d.ellipse((994, 254, 1306, 566), outline=TURQ, width=6)
    comp(fr, lay, appear(t, c[1][0]))
    pill(fr, c[2][0], t, (900, 640, 1600, 710), "The last step is yours.", TURQ, INK, 32)
def sc_bye(fr, t, D, c):
    cov = slice_("cover", 380); show(fr, "cover", (W - 380) / 2, 110, 380, appear(t, 0, .8))
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 110 + cov.height + 70), "Read · Mark · Write · Check", font=F("Bold", 44), fill=WHITE, anchor="mm")
    comp(fr, lay, appear(t, c[1][0], .6))
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 110 + cov.height + 150), "Think first. Answer later.", font=F("Bold", 60), fill=TURQ, anchor="mm"); comp(fr, lay, appear(t, c[2][0], .6))
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Class 3 · Chapter 1 · What's in a Name?", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 1.8, .5)))
    comp(fr, ENDC.copy(), appear(t, 1.8, .6))

DRAW = dict(open=sc_open, need=sc_need, routine=sc_routine, pintro=sc_pintro, dyna=sc_dyna, bye=sc_bye, end=sc_end)
QT = {"q1": ("The largest hidden ", "number name"), "q2": ("Roy's ", "favourite number"), "q3": ("Balloons ", "and tags"),
      "q4": ("Words and numbers ", "together"), "q5": ("The shape that ", "comes out"), "q6": ("Find the ", "odd one out"),
      "q7": ("Dictionary ", "order"), "q8": ("Letters in ", "the circles"), "q9": ("The whole name, ", "in order"),
      "q10": ("Letters hiding ", "inside letters"), "q11": ("Three rules in ", "one series"), "q12": ("Exactly ", "one vowel"),
      "q13": ("Five-letter ", "names"), "spot": ("The Thinking Spot: ", "movie days"),
      "p1": ("FLOWER in a ", "number code"), "p2": ("A ", "digit code"), "p3": ("A ", "sentence code"), "p4": ("TRAINS becomes ", "RTIASN"),
      "p5": ("RAT = 42, ", "CAT = 57"), "p6": ("Dictionary order ", "of six words"), "p7": ("Words from ", "RATIONALISATION"),
      "p8": ("Least like ", "the others"), "p9": ("The ", "different number"), "p10": ("Complete ", "the series")}
for key, tt in QT.items():
    kk = ("CHAPTER 1 · QUESTION " + key[1:]) if key.startswith("q") else "CHAPTER 1 · THE THINKING SPOT" if key == "spot" else ("MORE THINKING PRACTICE · " + key[1:])
    DRAW[key] = q_scene(key, kk, tt, globals()["a_" + key])
lq.SCENES = SC; lq.DRAW = DRAW

if __name__ == "__main__":
    timeline, total = asyncio.run(lq.narration())
    json.dump(timeline, open("timeline.json", "w"), indent=1)
    print("total", round(total, 1), [(n, round(s, 1), round(d, 1)) for n, s, d, _ in timeline], flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        fr_ = [float(v) for v in sys.argv[2:]] or [0.5, 0.97]
        for name, st, D, cues in timeline:
            for f_ in fr_:
                fr = BG.copy(); DRAW[name](fr, D * f_, D, cues); fr.convert("RGB").save(f"stills/{name}_{int(f_*100)}.png")
        sys.exit()
    lq.render(timeline, total)
    lq.sh("python3", os.path.join(MY, "music_lowmem.py"), "voice.wav", "mix.wav")   # float32 version: fits a 20-min lecture in memory
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", OUT)
    print("done", flush=True)
