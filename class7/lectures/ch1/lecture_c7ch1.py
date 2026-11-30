"""Atul Sir's guided lecture · CBSE Class 7 Computational Thinking · Chapter 1: Large Numbers Around Us (v1).
Script: Class7_CT_Ch1_Lecture_v1_script.md (v1, approved 30 Nov 2026); the narration lines, tags and pauses are read
straight from that file, so the video always follows the approved script. Question blocks and Dyna boxes are sliced from
Class 7 ThinkBook v3 (pages/p-NN.png, 150 dpi); each question also has its own animation panel. Nothing shows or says an answer:
every animation stops one step short. Renderer, voice and music: lecture_q1.py / lecture_ex12.py / music.py (IGCSE lectures)."""
import os, sys, re, math, json, asyncio
MY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, MY); os.chdir(MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "Class7_CT_Ch1_Lecture_v1.mp4"
SCRIPT = os.path.join(MY, "Class7_CT_Ch1_Lecture_v1_script.md")
AMBER = (242, 163, 58); CREAM = (255, 244, 224); RED = (224, 69, 58)

# ---------------- narration from the approved script ----------------
TAGS = {"K": ("-12%", "-2Hz"), "Q": ("-10%", "+3Hz"), "A": ("+6%", "+1Hz"), "O": ("-4%", "+0Hz"), "W": ("+2%", "+3Hz")}
def parse(md):
    sc, cur = [], None
    for ln in open(md, encoding="utf-8"):
        m = re.match(r"## \d+\. (\w+) ·", ln) or re.match(r"### \d+\.(\d+) Practice", ln)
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
QPOS = {"q1": (12, 626, 780, 987), "q2": (12, 1042, 1139, 1346), "q3": (13, 179, 447, 648), "q4": (13, 703, 1125, 1348),
        "q5": (14, 179, 550, 756), "q6": (14, 811, 1200, 1407), "q7": (15, 179, 417, 624), "q8": (15, 679, 947, 1174),
        "q9": (16, 179, 487, 715), "q10": (16, 770, 923, 1146), "spot": (17, 190, 680, 892),
        "p1": (18, 470, 617, 849), "p2": (18, 897, 1022, 1245), "p3": (19, 179, 305, 528), "p4": (19, 575, 701, 912),
        "p5": (19, 961, 1212, 1440), "p6": (20, 179, 403, 631), "p7": (20, 679, 805, 1032), "p8": (20, 1079, 1333, 1559),
        "p9": (21, 179, 389, 617), "p10": (21, 665, 847, 1045)}
YT = {"q1": 963, "q2": 1322, "q3": 625, "q4": 1323, "q5": 733, "q6": 1383, "q7": 602, "q8": 1150, "q9": 691, "q10": 1122,
      "spot": 867, "p1": 825, "p2": 1220, "p3": 503, "p4": 889, "p5": 1416, "p6": 606, "p7": 1008, "p8": 1536, "p9": 592, "p10": 1020}
                                     # top of each YOUR TURN line (150 dpi px), measured from the Class 7 v3 PDF
def crops(key):
    pg, qy, dy, yb = QPOS[key]
    qx0 = 92 if key == "spot" else 90
    q = (pg, (qx0, qy - 14, 1190, dy - 12))
    dx0 = 125 if key == "spot" else 180
    dyn = (pg, (dx0, dy - 26, 1185 if key != "spot" else 1160, yb + 18))
    rows = [r for r in SKROWS[pg] if dy < r[0] < yb and r[2] < 300]
    return q, dyn, rows
CROPS = {"cover": (1, (0, 0, 1278, 1792)), "band10": (10, (0, 170, 1278, 380)), "know": (10, (90, 380, 1200, 600)),
         "routine": (11, (90, 170, 1200, 390)), "strip": (12, (90, 520, 1200, 612)), "dyna1": (12, (180, 754, 1185, 997)),
         "qrcard": (17, (975, 953, 1145, 1137))}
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
                r2 = (110 + 8, dyy + (rows[1][0] - 10 - dy0) * ds, 110 + dw - 8, dyy + (YT[key] - 10 - dy0) * ds)
                ring(fr, r1, t, t1, TURQ, a=1 - appear(t, t2 - .2, .3))
                ring(fr, r2, t, t2, TURQ, a=1 - appear(t, (ty or D) - .2, .3))
            if ty is not None:
                ring(fr, (110 + 8, dyy + (YT[key] - 8 - dy0) * ds, 110 + dw - 8, dyy + (dy1 - 10 - dy0) * ds), t, ty, TURQ)
        if tp is not None: pause_pill(fr, t, tp - .1)
    return draw

# ---------------- the animation panels (Class 7 Chapter 1) ----------------
FIGDIR = "/home/claude/c7w/class7/assets/ch1/"
YEL = (255, 222, 0); GREY = (204, 204, 204)
_fig = {}
def fig(fr, t, t0, name, box, a=1.0):
    """Book figure on a white card, fitted into box; returns P(fx, fy) -> screen point."""
    x0, y0, x1, y1 = box
    if name not in _fig:
        im = Image.open(FIGDIR + name + ".png").convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); _fig[name] = bg
    im = _fig[name]; pad = 14
    s = min((x1 - x0 - 2 * pad) / im.width, (y1 - y0 - 2 * pad) / im.height)
    w, h = int(im.width * s), int(im.height * s)
    ix, iy = x0 + (x1 - x0 - w) // 2, y0 + (y1 - y0 - h) // 2
    u = appear(t, t0) * a
    if u > 0:
        k = (name, w, h)
        if k not in _fig: _fig[k] = im.resize((w, h), Image.LANCZOS)
        lay = layer(); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((ix - pad, iy - pad, ix + w + pad, iy + h + pad), 16, fill=(255, 255, 255, 255))
        lay.alpha_composite(_fig[k], (ix, iy)); comp(fr, lay, u)
    return lambda fx, fy: (ix + fx * w, iy + fy * h)
def fring(fr, t, t0, P, fb, t1=None, col=TURQ):
    if t1 is not None and t > t1 + .4: return
    a0 = P(fb[0], fb[1]); a1 = P(fb[2], fb[3])
    ring(fr, (a0[0], a0[1], a1[0], a1[1]), t, t0, col, a=1 - (appear(t, t1, .3) if t1 is not None else 0), r=10)
def lines_(fr, t, t0, xy, rows, size=26, col=WHITE, w="Medium", gap=36, stagger=0.0):
    for i, s in enumerate(rows): text(fr, t, t0 + i * stagger, (xy[0], xy[1] + i * gap), s, size, col, w)
def dot(fr, t, t0, p, r=16, col=TURQ, label=None):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col + (255,))
    if label is not None: d.text(p, str(label), font=F("Bold", int(r * 1.15)), fill=INK, anchor="mm")
    comp(fr, lay, u)
def badge_num(fr, t, t0, p, n): dot(fr, t, t0, p, 17, NAVY, None); text(fr, t, t0, p, str(n), 22, WHITE, "Bold", "mm")
def cube(d, x, y, s, top=None, left=None, right=None, col=(255, 255, 255), a=255, line=NAVY, font=28):
    """Isometric cube; (x, y) = top corner of the top face; s = edge length. Optional labels on top/left/right faces."""
    c, h = s * 0.866, s * 0.5
    T = [(x, y), (x + c, y + h), (x, y + 2 * h), (x - c, y + h)]
    Lf = [(x - c, y + h), (x, y + 2 * h), (x, y + 2 * h + s), (x - c, y + h + s)]
    Rf = [(x, y + 2 * h), (x + c, y + h), (x + c, y + h + s), (x, y + 2 * h + s)]
    for poly, sh in ((T, 1.0), (Lf, .9), (Rf, .8)):
        d.polygon(poly, fill=tuple(int(v * sh) for v in col) + (a,), outline=line + (a,), width=3)
    f = F("Bold", font)
    if top is not None: d.text((x, y + h), str(top), font=f, fill=INK + (a,), anchor="mm")
    if left is not None: d.text((x - c / 2, y + 1.5 * h + s / 2), str(left), font=f, fill=INK + (a,), anchor="mm")
    if right is not None: d.text((x + c / 2, y + 1.5 * h + s / 2), str(right), font=f, fill=INK + (a,), anchor="mm")
def dice_row(fr, t, t0, views, x, y, s=62, gap=150, hl=(), hl_t=None):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, t0)
    if u <= 0: return
    for i, (tp, lf, rt) in enumerate(views):
        cube(d, x + i * gap, y, s, tp, lf, rt, a=int(255 * u))
        if hl_t is not None and i in hl and t >= hl_t:
            cx = x + i * gap; d.rounded_rectangle((cx - s - 8, y - 10, cx + s + 8, y + 2 * s + 12), 14, outline=TURQ + (int(255 * appear(t, hl_t)),), width=5)
    comp(fr, lay, 1)
def numstrip(fr, t, t0, nums, x, y, crosses=(), size=54):
    """Number boxes 1..6 with red crosses [(number, t_on)]."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i, n in enumerate(nums):
        bx = x + i * (size + 12); d.rounded_rectangle((bx, y, bx + size, y + size), 10, fill=MINT + (255,))
        d.text((bx + size / 2, y + size / 2), str(n), font=F("Bold", 30), fill=INK, anchor="mm")
    for n, ton in crosses:
        if t >= ton and n in nums:
            i = nums.index(n); bx = x + i * (size + 12); cross(d, bx + size / 2, y + size / 2, 18)
    comp(fr, lay, u)
def opp_rule(fr, t, t0, x, y, s=64):
    """Folding rule on three plain squares: the end squares end up opposite (no question's own net)."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i in range(3):
        f = TURQ if i != 1 else WHITE
        d.rectangle((x + i * s, y, x + (i + 1) * s, y + s), fill=f + (255,), outline=NAVY + (255,), width=3)
    d.arc((x + s / 2, y - 60, x + 2.5 * s, y + 50), 200, 340, fill=TURQ + (255,), width=5)
    d.text((x + 1.5 * s, y + s + 14), "one square between", font=F("Medium", 22), fill=WHITE, anchor="ma")
    d.text((x + 1.5 * s, y + s + 44), "= opposite faces", font=F("Bold", 24), fill=TURQ, anchor="ma")
    comp(fr, lay, u)
def poly_pts(cx, cy, r, n, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]

def slots(fr, t, t0, n, x, y, w=78, h=78, gap=14, labels=None, fill=MINT, txt=None, lab_size=18, hi=None, hi_t=None):
    """n empty boxes (optional text inside, labels under, highlight set hi from hi_t)."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i in range(n):
        bx = x + i * (w + gap); f = TURQ if (hi and i in hi and hi_t is not None and t >= hi_t) else fill
        d.rounded_rectangle((bx, y, bx + w, y + h), 12, fill=f + (255,), outline=NAVY + (255,), width=2)
        if txt and txt[i] is not None: d.text((bx + w / 2, y + h / 2), str(txt[i]), font=F("Bold", int(h * .45)), fill=INK, anchor="mm")
        if labels: d.text((bx + w / 2, y + h + 8), labels[i], font=F("Medium", lab_size), fill=WHITE, anchor="ma")
    comp(fr, lay, u)
def tagline(fr, t, t0, xy, s, size=22, col=TURQ):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", size); w = f.getlength(s) + 24
    d.rounded_rectangle((xy[0], xy[1], xy[0] + w, xy[1] + size + 16), (size + 16) // 2, fill=col + (255,))
    d.text((xy[0] + 12, xy[1] + 8), s, font=f, fill=INK); comp(fr, lay, u)

def digits_row(fr, t, t0, s, x, y, size=58, gap=8, black=(), ring_i=None, ring_t=None):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i, ch in enumerate(s):
        bx = x + i * (size + gap)
        if i in black: d.ellipse((bx, y, bx + size, y + size), fill=INK + (255,), outline=NAVY + (255,), width=2); col = WHITE
        else: d.rectangle((bx, y, bx + size, y + size), fill=(255, 255, 255, 255), outline=NAVY + (255,), width=2); col = INK
        if ch != " ": d.text((bx + size / 2, y + size / 2), ch, font=F("Bold", int(size * .62)), fill=col, anchor="mm")
    comp(fr, lay, u)
def series(fr, t, t0, vals, x, y, w=62, h=56, gap=10, size=26, stagger=.08, col=MINT):
    cards(fr, t, t0, [str(v) for v in vals], x, y, w=w, h=h, gap=gap, cols=len(vals), size=size, fill=col, stagger=stagger)
def gaps(fr, t, t0, labels, x, y, w=62, gap=10, size=22, stagger=.5, col=TURQ):
    for i, s_ in enumerate(labels): text(fr, t, t0 + stagger * i, (x + (i + 1) * (w + gap) - gap / 2, y), s_, size, col, "Bold", "ma")

# ---------------- Class 7 Chapter 1 panels ----------------
SYMF = lambda s: ImageFont.truetype("/home/claude/c7w/class7/fonts/DejaVuSansMono-Bold.ttf", s)
PV = ["L", "TTh", "Th", "H", "T", "O"]
def chips(fr, t, t0, items, x, y, size=20, col=MINT, gap=10, stagger=.4):
    """Row of tag pills; items = strings. Returns nothing."""
    xx = x
    for i, s_ in enumerate(items):
        tagline(fr, t, t0 + stagger * i, (xx, y), s_, size, col); xx += F("Bold", size).getlength(s_) + 24 + gap
def blink_ring(fr, t, t0, box, dur=.9, col=TURQ, r=8):
    if t0 <= t < t0 + dur + .3: ring(fr, box, t, t0, col, a=1 - appear(t, t0 + dur, .2), r=r)

def a_q1(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 22), "X", 30, TURQ, "Bold")
    slots(fr, t, c[0][0], 6, PX0 + 90, PY0 + 18, w=72, h=64, gap=10, labels=PV, lab_size=16)
    chips(fr, t, c[0][0] + 2.0, ["once", "twice", "three times"], PX0 + 90, PY0 + 118, 18)
    if t >= c[3][0]:   # Starter: a 9, then an 8, try the first box of X
        k = int((t - c[3][0]) / 1.4) % 2; dig = "9" if k == 0 else "8"
        slots(fr, t, c[3][0], 1, PX0 + 90, PY0 + 18, w=72, h=64, txt=[dig], fill=TURQ)
    text(fr, t, c[1][0], (PX0 + 90, PY0 + 168), "+ 2,00,000", 30, WHITE, "Bold")
    text(fr, t, c[1][0] + .4, (PX0 + 30, PY0 + 222), "Y", 30, TURQ, "Bold")
    slots(fr, t, c[1][0] + .4, 6, PX0 + 90, PY0 + 218, w=72, h=64, gap=10, txt=["?"] * 6, labels=PV, lab_size=16)
    tagline(fr, t, c[1][0] + 1.2, (PX0 + 90, PY0 + 318), "still 6 digits?", 20, MINT)
    text(fr, t, c[4][0] + .4, (PX0 + 300, PY0 + 168), "first digit 8 or 9: then?", 24, TURQ, "Bold")
    text(fr, t, c[5][0], (PX0 + 300, PY0 + 320), "3 times? 2 times? 1 time?", 22, WHITE, "Bold")
    amber(fr, t, c[2][0], "Y must still have 6 digits")

def a_q2(fr, t, c, L_):
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "?", "#"]
    lay = layer(); d = ImageDraw.Draw(lay); any_ = False
    for i, k in enumerate(keys):
        u = appear(t, c[0][0] + .15 * i)
        if u <= 0: continue
        any_ = True; x = PX0 + 40 + (i % 3) * 84; y = PY0 + 22 + (i // 3) * 66
        f = TURQ if (k == "?" and t >= c[3][0]) else MINT
        d.rounded_rectangle((x, y, x + 74, y + 56), 14, fill=f + (int(255 * u),))
        d.text((x + 37, y + 28), k, font=F("Bold", 28), fill=INK + (int(255 * u),), anchor="mm")
    if any_: comp(fr, lay, 1)
    if t >= c[3][0]: ring(fr, (PX0 + 124, PY0 + 220, PX0 + 198, PY0 + 276), t, c[3][0], TURQ, a=1 - appear(t, c[4][0], .3), r=10)
    text(fr, t, c[2][0] + .5, (PX0 + 330, PY0 + 40), "Which numbers", 24, WHITE, "Bold"); text(fr, t, c[2][0] + .5, (PX0 + 330, PY0 + 74), "are on the pad?", 24, WHITE, "Bold")
    text(fr, t, c[3][0], (PX0 + 330, PY0 + 140), "One at the bottom?", 24, TURQ, "Bold")
    text(fr, t, c[4][0], (PX0 + 330, PY0 + 210), "any number × 0 = ?", 26, TURQ, "Bold")
    text(fr, t, c[2][0] + 1.5, (PX0 + 40, PY0 + 284), "1 × 2 × 3 × … = ?", 30, WHITE, "Bold")
    tagline(fr, t, c[5][0], (PX0 + 40, PY0 + 328), "c) 362880: which number is missing?", 20, MINT)
    amber(fr, t, c[1][0], "ALL the numbers on the dial-pad")

def a_q3(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 34), "X", 30, TURQ, "Bold")
    slots(fr, t, c[0][0], 6, PX0 + 90, PY0 + 28, w=70, h=60, gap=10)
    text(fr, t, c[0][0] + .3, (PX0 + 30, PY0 + 134), "Y", 30, TURQ, "Bold")
    ytx = ["odd"] * 5 + ["0"] if t >= c[3][0] + .6 else None
    slots(fr, t, c[0][0] + .3, 6, PX0 + 90, PY0 + 128, w=70, h=60, gap=10, txt=ytx)
    for i in range(4): badge_num(fr, t, c[1][0] + .5 + .4 * i, (PX0 + 110 + i * 60, PY0 + 262), i + 1)
    text(fr, t, c[1][0] + 2.2, (PX0 + 360, PY0 + 246), "clues", 26, WHITE, "Bold")
    if t >= c[3][0] + 1.4:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0] + 1.4)
        d.line((PX0 + 90, PY0 + 206, PX0 + 560, PY0 + 206), fill=TURQ + (int(255 * u),), width=4)
        d.polygon([(PX0 + 572, PY0 + 206), (PX0 + 556, PY0 + 197), (PX0 + 556, PY0 + 215)], fill=TURQ + (int(255 * u),))
        d.text((PX0 + 90, PY0 + 214), "descending: biggest first", font=F("Bold", 18), fill=TURQ + (int(255 * u),)); comp(fr, lay, 1)
    tagline(fr, t, c[5][0], (PX0 + 30, PY0 + 300), "9: same place in X and Y", 18, MINT)
    tagline(fr, t, c[5][0] + 1.0, (PX0 + 300, PY0 + 300), "6: evens left = evens right", 18, MINT)
    amber(fr, t, c[2][0], "2 common digits · Y: one even digit")

def a_q4(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q4_main", (PX0 + 16, PY0 + 12, PX1 - 16, PY0 + 230))
    fring(fr, t, c[1][0], P, (0, 0, .73, .24), c[3][0])
    if t >= c[2][0]:
        text(fr, t, c[2][0], (PX0 + 30, PY0 + 250), "with 7:  178727 > 177827", 26, WHITE, "Bold")
        text(fr, t, c[2][0] + 1.2, (PX0 + 30, PY0 + 292), "with 8:  188828 > 188828", 26, WHITE, "Bold")
        tagline(fr, t, c[2][0] + 1.8, (PX0 + 430, PY0 + 292), "still true?", 20, MINT)
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (.79, 0, 1, .24), c[4][0])
        text(fr, t, c[3][0] + .4, (PX0 + 30, PY0 + 340), "box = the largest digit that works", 22, TURQ, "Bold")
    if t >= c[4][0]:
        fring(fr, t, c[4][0], P, (0, .78, .73, 1.0))
        chips(fr, t, c[4][0] + .5, ["try 5", "try 6"], PX0 + 30, PY0 + 384, 20, MINT)
        text(fr, t, c[4][0] + 1.2, (PX0 + 230, PY0 + 386), "is  <  still true?", 22, WHITE, "Bold")

def a_q5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q5", (PX0 + 12, PY0 + 12, PX0 + 330, PY0 + 330))
    names = [("crore", "7"), ("million", "6"), ("thousand", "3"), ("billion", "9"), ("lakh", "5")]
    for i, (n_, z) in enumerate(names):
        text(fr, t, c[1][0] + .6 + .6 * i, (PX0 + 360, PY0 + 30 + 44 * i), n_, 24, WHITE, "Medium")
        text(fr, t, c[1][0] + .6 + .6 * i, (PX0 + 520, PY0 + 30 + 44 * i), z + " zeros", 24, TURQ, "Bold")
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (0, 0, 1, .17), c[4][0])
        text(fr, t, c[3][0] + .5, (PX0 + 30, PY0 + 350), "Crore − re:  7 − 2 = 5 zeros", 26, WHITE, "Bold")
    if t >= c[4][0]:
        fring(fr, t, c[4][0], P, (0, .83, 1, 1.0))
        text(fr, t, c[4][0] + .4, (PX0 + 30, PY0 + 394), "Lakh − kh:  ?", 26, TURQ, "Bold")

def a_q6(fr, t, c, L_):
    cards(fr, t, c[0][0], ["2", "5", "8", "1", "4", "7"], PX0 + 40, PY0 + 16, w=70, h=56, gap=26, cols=6, size=30, fill=(140, 230, 140), stagger=.2)
    hd = ["", "", "1", "2", "", ""] if t >= c[4][0] else None
    slots(fr, t, c[0][0] + 1.5, 6, PX0 + 40, PY0 + 92, w=70, h=56, gap=26, labels=PV, lab_size=16, txt=hd, hi=(2, 3), hi_t=c[3][0])
    chips(fr, t, c[3][0] + 1.0, ["1 and 2", "2 and 4", "4 and 8"], PX0 + 40, PY0 + 190, 20, MINT, 14, .6)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0]); x = PX0 + 40
        for i, v in enumerate(("4", "5")):
            d.rounded_rectangle((x + i * 70, PY0 + 244, x + i * 70 + 60, PY0 + 290), 10, fill=MINT + (int(255 * u),)); d.text((x + i * 70 + 30, PY0 + 267), v, font=F("Bold", 26), fill=INK, anchor="mm")
        cross(d, x + 65, PY0 + 267, 26); d.text((x + 150, PY0 + 252), "no neighbours", font=F("Bold", 22), fill=RED + (int(255 * u),)); comp(fr, lay, 1)
    if t >= c[6][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[6][0]); y = PY0 + 312
        d.rounded_rectangle((PX0 + 40, y, PX1 - 40, y + 24), 12, fill=DIM + (int(255 * u),))
        d.rounded_rectangle((PX0 + 140, y, PX1 - 140, y + 24), 12, fill=TURQ + (int(255 * u),))
        d.text((PX0 + 140, y + 30), "2,00,000", font=F("Bold", 20), fill=WHITE + (int(255 * u),), anchor="ma")
        d.text((PX1 - 140, y + 30), "8,00,000", font=F("Bold", 20), fill=WHITE + (int(255 * u),), anchor="ma")
        comp(fr, lay, 1)
        text(fr, t, c[6][0] + .6, (PX1 - 40, PY0 + 252), "how many?", 24, TURQ, "Bold", "ra")
    amber(fr, t, c[2][0], "Only between 2 lakhs and 8 lakhs")

def a_q7(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 30), "Number 1", 22, TURQ, "Bold")
    slots(fr, t, c[0][0], 5, PX0 + 160, PY0 + 20, w=62, h=56, gap=10, txt=[None, "1", None, "9", None])
    text(fr, t, c[0][0] + .4, (PX0 + 30, PY0 + 112), "Number 2", 22, TURQ, "Bold")
    slots(fr, t, c[0][0] + .4, 5, PX0 + 160, PY0 + 102, w=62, h=56, gap=10, txt=[None, "4", None, "6", None])
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0]); y = PY0 + 220
        for v in range(10):
            used = v in (1, 4, 6, 9); x = PX0 + 30 + v * 60; a = int(255 * u)
            f = (70, 95, 115) if (used and t >= c[2][0] + .8) else (TURQ if t >= c[2][0] + .8 else MINT)
            d.rounded_rectangle((x, y, x + 50, y + 50), 10, fill=f + (a,)); d.text((x + 25, y + 25), str(v), font=F("Bold", 24), fill=INK + (a,), anchor="mm")
        comp(fr, lay, 1)
    for v in (0, 2, 8):
        text(fr, t, c[3][0] + .4, (PX0 + 55 + v * 60, PY0 + 280), "?", 26, AMBER, "Bold", "ma")
    text(fr, t, c[3][0] + .8, (PX0 + 30, PY0 + 320), "next to 1 or 9 in counting order?", 22, WHITE, "Bold")
    tagline(fr, t, c[4][0] + .6, (PX0 + 540, PY0 + 26), "big?", 20, MINT); tagline(fr, t, c[4][0] + 1.0, (PX0 + 540, PY0 + 108), "small?", 20, MINT)
    text(fr, t, c[5][0], (PX0 + 30, PY0 + 380), "difference: ?", 26, TURQ, "Bold")

def a_q8(fr, t, c, L_):
    names = ["100", "1,000", "10,000", "1 lakh", "10 lakh"]; zs = ["2", "3", "4", "5", "6"]
    cards(fr, t, c[0][0], names, PX0 + 20, PY0 + 24, w=114, h=56, gap=14, cols=5, size=22, stagger=.3)
    for i, z in enumerate(zs): text(fr, t, c[2][0] + .5 * i, (PX0 + 77 + i * 128, PY0 + 92), z + " zeros", 20, TURQ, "Bold", "ma")
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0]); y = PY0 + 190
        d.text((PX0 + 20, y - 34), "zeros", font=F("Bold", 20), fill=WHITE + (int(255 * u),))
        for i, z in enumerate(zs):
            x = PX0 + 120 + i * 100; d.rounded_rectangle((x, y, x + 80, y + 44), 10, outline=TURQ + (int(255 * u),), width=3)
            d.text((x + 40, y + 22), z, font=F("Bold", 22), fill=WHITE + (int(255 * u),), anchor="mm")
        comp(fr, lay, 1)
        chips(fr, t, c[3][0] + 1.0, ["A and D: 4 apart", "C: 2 above A"], PX0 + 20, PY0 + 270, 20, MINT, 14, 1.2)
        chips(fr, t, c[3][0] + .6, ["A ?", "C ?", "D ?"], PX0 + 20, PY0 + 330, 20, (120, 190, 235), 14, .3)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0]); x, y = PX0 + 400, PY0 + 320
        d.rounded_rectangle((x, y, x + 200, y + 70), 12, fill=NAVY + (int(255 * u),), outline=TURQ + (int(255 * u),), width=3)
        d.text((x + 100, y + 35), "E: ?", font=F("Bold", 30), fill=WHITE + (int(255 * u),), anchor="mm"); comp(fr, lay, 1)

def table(fr, t, t0, heads, rows, x, y, cw, rh=44, size=22, fills=None, glow_row=None, glow_t=None):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u); xx = x
    for j, h in enumerate(heads): d.text((xx + 8, y), h, font=F("Bold", size), fill=TURQ + (a,)); xx += cw[j]
    for r, name in enumerate(rows):
        yy = y + (r + 1) * rh; xx = x
        if glow_row == r and glow_t is not None and t >= glow_t:
            d.rounded_rectangle((x - 4, yy - 6, x + sum(cw), yy + rh - 10), 10, outline=TURQ + (int(255 * appear(t, glow_t)),), width=4)
        d.text((xx + 8, yy), name, font=F("Bold", size), fill=WHITE + (a,)); xx += cw[0]
        for j in range(1, len(heads)):
            d.rounded_rectangle((xx + 4, yy - 4, xx + cw[j] - 8, yy + rh - 12), 8, outline=DIM + (a,), width=2)
            v = (fills or {}).get((r, j))
            if v and t >= v[1]: d.text((xx + 12, yy), v[0], font=F("Bold", size - 2), fill=MINT + (int(255 * appear(t, v[1])),))
            xx += cw[j]
    comp(fr, lay, 1)

def a_q9(fr, t, c, L_):
    fills = {(1, 1): ("Lawyer", c[4][0] + .4), (3, 1): ("Engineer", c[4][0] + 1.2)}
    table(fr, t, c[3][0], ["", "Job", "Salary"], ["Alex", "Bob", "Calvin", "David"], PX0 + 30, PY0 + 24, [150, 220, 220], 56, 24, fills, 2, c[6][0])
    if t < c[3][0]: cards(fr, t, c[0][0], ["Alex", "Bob", "Calvin", "David"], PX0 + 30, PY0 + 60, w=140, h=56, gap=14, cols=4, size=24)
    chips(fr, t, c[5][0], ["Bob: not ₹50,000", "David: not ₹50,000"], PX0 + 30, PY0 + 330, 18, MINT, 12, .6)
    amber(fr, t, c[2][0], "Calvin: job AND salary")

def a_q10(fr, t, c, L_):
    clues = ["35 tens", "31 thousands", "25 ones", "423 hundreds", "14 ten thousands"]
    vals = ["350", "31,000", "?", "?", "?"]
    for i, s_ in enumerate(clues):
        x = PX0 + 24 + (i % 3) * 210; y = PY0 + 20 + (i // 3) * 70
        t_on = c[1][0] + .8 + 1.2 * i if i < 2 else c[2][0] + .3 * (i - 2)
        show_v = t >= t_on
        cards(fr, t, c[0][0] + .3 * i, [vals[i] if show_v else s_], x, y, w=200, h=56, size=20 if not show_v else 26, fill=TURQ if show_v else MINT)
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0]); a = int(255 * u); x0 = PX0 + 120; y0 = PY0 + 170
        for j, h in enumerate(PV): d.text((x0 + 30 + j * 70, y0), h, font=F("Bold", 18), fill=TURQ + (a,), anchor="ma")
        rows = [("", "", "", "3", "5", "0"), ("", "3", "1", "0", "0", "0"), ("?",) * 6, ("?",) * 6, ("?",) * 6]
        for r, row in enumerate(rows):
            if t < c[3][0] + .4 * r: continue
            for j, v in enumerate(row):
                if v: d.text((x0 + 30 + j * 70, y0 + 34 + r * 34), v, font=F("Bold", 24), fill=(DIM if v == "?" else WHITE) + (255,), anchor="ma")
        d.text((x0 - 20, y0 + 34 + 4 * 34), "+", font=F("Bold", 28), fill=WHITE + (a,), anchor="ma")
        d.line((x0, y0 + 210, x0 + 420, y0 + 210), fill=WHITE + (a,), width=3)
        d.text((x0 - 90, y0 + 222), "total", font=F("Bold", 22), fill=TURQ + (a,))
        for j in range(6): d.rounded_rectangle((x0 + 8 + j * 70, y0 + 218, x0 + 52 + j * 70, y0 + 256), 8, outline=TURQ + (a,), width=2)
        comp(fr, lay, 1)

def a_spot(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "ts_main", (PX0 + 12, PY0 + 12, PX0 + 300, PY0 + 270))
    text(fr, t, c[1][0], (PX0 + 320, PY0 + 30), "each number appears", 21, WHITE, "Medium")
    text(fr, t, c[1][0], (PX0 + 320, PY0 + 60), "as many times as its value", 21, WHITE, "Medium")
    text(fr, t, c[1][0] + 2.5, (PX0 + 320, PY0 + 100), "every column: at least", 21, WHITE, "Medium")
    text(fr, t, c[1][0] + 2.5, (PX0 + 320, PY0 + 130), "2 different numbers", 21, WHITE, "Medium")
    fring(fr, t, c[2][0], P, (0, .1, .3, 1), c[3][0])
    text(fr, t, c[3][0] + .3, (PX0 + 320, PY0 + 180), "9 circles", 26, TURQ, "Bold")
    chips(fr, t, c[3][0] + 1.5, ["4: four times"], PX0 + 320, PY0 + 222, 20, MINT)
    chips(fr, t, c[4][0], ["3: ?", "2: ?"], PX0 + 320, PY0 + 270, 20, (120, 190, 235), 14, .5)
    if t >= c[5][0]: fring(fr, t, c[5][0], P, (0, .1, .3, 1), c[6][0])
    text(fr, t, c[5][0] + .3, (PX0 + 320, PY0 + 330), "A: 3 different numbers", 22, WHITE, "Bold")
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 390), "sums:   A ?    B ?    C ?", 26, TURQ, "Bold")

# ---------------- practice ----------------
def a_p1(fr, t, c, L_):
    syms = ["□", "∧", "Z", "∑", "★", "S", "a", "<", "X", "Θ"]
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
        for i in range(10):
            x = PX0 + 28 + i * 61
            d.rounded_rectangle((x, PY0 + 24, x + 54, PY0 + 70), 8, fill=MINT + (a,)); d.text((x + 27, PY0 + 47), str(i), font=F("Bold", 24), fill=INK + (a,), anchor="mm")
            d.rounded_rectangle((x, PY0 + 78, x + 54, PY0 + 124), 8, fill=(255, 255, 255, a)); d.text((x + 27, PY0 + 101), syms[i], font=SYMF(26), fill=INK + (a,), anchor="mm")
        comp(fr, lay, 1)
    text(fr, t, c[1][0], (PX0 + 30, PY0 + 170), "10² = 10 × 10 = ?", 32, WHITE, "Bold")
    if t >= c[2][0]:
        text(fr, t, c[2][0], (PX0 + 30, PY0 + 250), "in symbols:", 24, TURQ, "Bold")
        slots(fr, t, c[2][0] + .4, 3, PX0 + 220, PY0 + 236, w=64, h=60, gap=12, txt=["?", "?", "?"])

def code_key(fr, t, t0, pairs, x, y, step=.35, w=46):
    """pairs: list of (top, bottom); draws the top row, then each bottom letter linked under it."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i, (a_, b_) in enumerate(pairs):
        xx = x + i * (w + 8)
        d.rounded_rectangle((xx, y, xx + w, y + 44), 8, fill=MINT + (int(255 * u),)); d.text((xx + w / 2, y + 22), a_, font=F("Bold", 24), fill=INK + (int(255 * u),), anchor="mm")
        ub = appear(t, t0 + .6 + step * i)
        if ub > 0:
            d.line((xx + w / 2, y + 46, xx + w / 2, y + 62), fill=TURQ + (int(255 * ub),), width=3)
            d.rounded_rectangle((xx, y + 64, xx + w, y + 108), 8, fill=TURQ + (int(255 * ub),)); d.text((xx + w / 2, y + 86), b_, font=F("Bold", 24), fill=INK + (int(255 * ub),), anchor="mm")
    comp(fr, lay, 1)

def a_p2(fr, t, c, L_):
    if t < c[1][0]:
        cards(fr, t, c[0][0], ["943 = BED", "12448 = SWEET"], PX0 + 30, PY0 + 30, w=280, h=60, gap=20, cols=2, size=26)
    code_key(fr, t, c[1][0], list(zip("943", "BED")), PX0 + 30, PY0 + 24)
    code_key(fr, t, c[2][0], list(zip("12448", "SWEET")), PX0 + 230, PY0 + 24)
    if t >= c[3][0]:
        slots(fr, t, c[3][0], 6, PX0 + 30, PY0 + 190, w=60, h=54, gap=10, txt=list("492311"))
        slots(fr, t, c[3][0] + .5, 6, PX0 + 30, PY0 + 262, w=60, h=54, gap=10, txt=["?"] * 6, fill=(120, 190, 235))

def a_p3(fr, t, c, L_):
    if t < c[1][0]:
        cards(fr, t, c[0][0], ["13479 = AQFJL", "5268 = DMPN"], PX0 + 30, PY0 + 30, w=280, h=60, gap=20, cols=2, size=26)
    code_key(fr, t, c[1][0], list(zip("13479", "AQFJL")), PX0 + 30, PY0 + 24)
    code_key(fr, t, c[1][0] + 3.0, list(zip("5268", "DMPN")), PX0 + 330, PY0 + 24)
    if t >= c[2][0]:
        slots(fr, t, c[2][0], 6, PX0 + 30, PY0 + 190, w=60, h=54, gap=10, txt=list("396824"))
        slots(fr, t, c[2][0] + .5, 6, PX0 + 30, PY0 + 262, w=60, h=54, gap=10, txt=["?"] * 6, fill=(120, 190, 235))

def a_p4(fr, t, c, L_):
    words = [("ROSE", "6821"), ("CHAIR", "73456"), ("PREACH", "961473")]
    if t < c[1][0]:
        cards(fr, t, c[0][0], [f"{a_} = {b_}" for a_, b_ in words], PX0 + 30, PY0 + 30, w=290, h=56, gap=16, cols=2, size=24)
    code_key(fr, t, c[1][0], list(zip(*words[0])), PX0 + 24, PY0 + 20, w=40)
    code_key(fr, t, c[1][0] + 3.5, list(zip(*words[1])), PX0 + 230, PY0 + 20, w=40)
    if t >= c[2][0]:
        for xx in (PX0 + 24, PX0 + 230 + 4 * 48):
            ring(fr, (xx, PY0 + 20, xx + 40, PY0 + 64), t, c[2][0], AMBER, a=1 - appear(t, c[3][0], .3), r=8)
        tagline(fr, t, c[2][0] + .6, (PX0 + 24, PY0 + 150), "R: the same digit every time?", 20, MINT)
    if t >= c[3][0]:
        slots(fr, t, c[3][0], 6, PX0 + 30, PY0 + 220, w=60, h=54, gap=10, txt=list("SEARCH"))
        slots(fr, t, c[3][0] + .5, 6, PX0 + 30, PY0 + 290, w=60, h=54, gap=10, txt=["?"] * 6, fill=(120, 190, 235))

def a_p5(fr, t, c, L_):
    key = [("©", ">"), ("®", "≥"), ("=", "="), ("*", "<"), ("$", "≤")]
    for i, (s_, m_) in enumerate(key):
        x = PX0 + 28 + i * 124
        cards(fr, t, c[0][0] + .3 * i, [s_], x, PY0 + 22, w=52, h=48, size=26)
        if t >= c[2][0] + .3 * i: cards(fr, t, c[2][0] + .3 * i, [m_], x + 58, PY0 + 22, w=52, h=48, size=26, fill=TURQ)
    st = [("U = V", "U = V"), ("V * N", "V < N"), ("R $ U", "R ≤ U")]
    for i, (raw, sig) in enumerate(st):
        s_ = sig if t >= c[2][0] + 1.8 + .5 * i else raw
        cards(fr, t, c[1][0] + .4 * i, [s_], PX0 + 28 + i * 200, PY0 + 110, w=180, h=56, size=26, fill=MINT if s_ == raw else (120, 190, 235))
    if t >= c[3][0]:
        text(fr, t, c[3][0] + .4, (PX0 + 40, PY0 + 210), "R  ≤  U  =  V  <  N", 34, WHITE, "Bold")
        text(fr, t, c[3][0] + 2.0, (PX0 + 40, PY0 + 280), "I.  R  ?  N", 30, TURQ, "Bold")
        text(fr, t, c[3][0] + 2.6, (PX0 + 330, PY0 + 280), "II.  U  ?  N", 30, TURQ, "Bold")

def countbar(fr, t, t0, y, label, a_txt, b_txt, x0=None, x1=None):
    u = appear(t, t0)
    if u <= 0: return
    x0 = x0 or PX0 + 30; x1 = x1 or PX1 - 30
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
    d.text((x0, y), label, font=F("Bold", 20), fill=TURQ + (a,))
    d.rounded_rectangle((x0, y + 30, x1, y + 56), 13, fill=(70, 95, 115, a))
    d.text((x0 + 6, y + 62), a_txt, font=F("Bold", 18), fill=WHITE + (a,)); d.text((x1 - 6, y + 62), b_txt, font=F("Bold", 18), fill=WHITE + (a,), anchor="ra")
    comp(fr, lay, 1)

def a_p6(fr, t, c, L_):
    countbar(fr, t, c[0][0], PY0 + 16, "whole class", "Meeta: 8th from the front", "52nd from the back")
    countbar(fr, t, c[0][0] + 3.0, PY0 + 116, "boys", "Amar: 6th", "26th from the back")
    if t >= c[3][0]:
        text(fr, t, c[3][0] + .4, (PX0 + 30, PY0 + 216), "front + back − 1 = how many", 24, TURQ, "Bold")
        text(fr, t, c[3][0] + 1.4, (PX0 + 30, PY0 + 254), "class: ?     boys: ?", 24, WHITE, "Bold")
    countbar(fr, t, c[1][0], PY0 + 300, "girls", "Meeta: 3rd", "? from the other end")

def a_p7(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u); cw = 29; x0 = PX0 + 25; y = PY0 + 120
    old = 8 - 1
    for i in range(21):
        x = x0 + i * cw; f = MINT
        if i == 11 and t >= c[0][0] + .8: f = TURQ
        d.rounded_rectangle((x, y, x + cw - 5, y + 40), 6, fill=f + (a,))
    d.text((x0, y - 34), "left", font=F("Bold", 20), fill=WHITE + (a,)); d.text((x0 + 21 * cw - 5, y - 34), "right", font=F("Bold", 20), fill=WHITE + (a,), anchor="ra")
    if t >= c[0][0] + .8: d.text((x0 + 11 * cw + 12, y + 50), "12th", font=F("Bold", 18), fill=TURQ, anchor="ma")
    comp(fr, lay, 1)
    text(fr, t, c[1][0] + 1.0, (PX0 + 30, PY0 + 220), "she moved 4 places to the right", 22, AMBER, "Bold")
    text(fr, t, c[2][0] + .3, (PX0 + 30, PY0 + 260), "old place from the left: ?", 24, WHITE, "Bold")
    text(fr, t, c[2][0] + 2.0, (PX0 + 30, PY0 + 304), "from the right end: ?", 26, TURQ, "Bold")

def a_p8(fr, t, c, L_):
    u = appear(t, c[1][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u); y = PY0 + 90
        for i in range(10):
            x = PX0 + 30 + i * 60; d.rounded_rectangle((x, y, x + 50, y + 50), 10, outline=WHITE + (a,), width=3)
        d.text((PX0 + 30, y + 60), "North end?", font=F("Bold", 18), fill=TURQ + (a,)); d.text((PX0 + 620, y + 60), "South end?", font=F("Bold", 18), fill=TURQ + (a,), anchor="ra")
        d.text((PX0 + 330, y - 60), "all face West", font=F("Bold", 22), fill=WHITE + (a,), anchor="ma")
        comp(fr, lay, 1)
    if t < c[1][0]: cards(fr, t, c[0][0], list("ABCDEFGHIJ"), PX0 + 30, PY0 + 60, w=50, h=50, gap=10, cols=10, size=24, stagger=.1)
    if t >= c[2][0]:
        text(fr, t, c[2][0] + .3, (PX0 + 30, PY0 + 240), "E", 26, TURQ, "Bold")
        slots(fr, t, c[2][0] + .3, 4, PX0 + 66, PY0 + 236, w=34, h=34, gap=6)
        text(fr, t, c[2][0] + .3, (PX0 + 236, PY0 + 240), "A", 26, TURQ, "Bold")
        chips(fr, t, c[2][0] + 2.0, ["A  J  D", "E  G  F"], PX0 + 300, PY0 + 238, 20, MINT, 14, 1.0)
        tagline(fr, t, c[3][0], (PX0 + 30, PY0 + 320), "at an end for sure?", 20, (120, 190, 235))

def a_p9(fr, t, c, L_):
    fills = {(0, 1): ("pink", c[2][0] + .6), (0, 2): ("white", c[2][0] + 1.0), (3, 1): ("blue", c[2][0] + 1.8), (2, 2): ("green", c[2][0] + 2.6)}
    table(fr, t, c[1][0], ["", "Shirt", "Shorts"], list("ABCDE"), PX0 + 40, PY0 + 18, [100, 220, 220], 52, 22, fills, 1, c[3][0])
    if t < c[1][0]: cards(fr, t, c[0][0], list("ABCDE"), PX0 + 40, PY0 + 60, w=80, h=60, gap=16, cols=5, size=28)
    tagline(fr, t, c[1][0] + .8, (PX0 + 40, PY0 + 340), "shirt and shorts: never the same colour", 18, MINT)

def a_p10(fr, t, c, L_):
    cards(fr, t, c[0][0], list("PQRST"), PX0 + 30, PY0 + 24, w=100, h=64, gap=24, cols=5, size=32, stagger=.2)
    chips(fr, t, c[0][0] + 2.5, ["football", "chess", "hockey"], PX0 + 30, PY0 + 280, 22, (120, 190, 235), 16, .4)
    for x in (0, 3):
        tagline(fr, t, c[1][0] + .6 + .3 * x, (PX0 + 30 + x * 124, PY0 + 106), "no game", 18, MINT)
    tagline(fr, t, c[0][0] + 4.0, (PX0 + 30 + 124, PY0 + 150), "not chess, not hockey", 18, MINT)
    for x in (2, 4): text(fr, t, c[2][0] + .5, (PX0 + 80 + x * 124, PY0 + 100), "?", 34, AMBER, "Bold", "ma")
    text(fr, t, c[3][0], (PX0 + 30, PY0 + 350), "football: ?", 28, TURQ, "Bold")
# ---------------- other scenes ----------------
def sc_open(fr, t, D, c):
    show(fr, "cover", 110, 200, 420, appear(t, .1, 1.0), lift=appear(t, .1, 1.0))
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "ATUL SIR'S GUIDED LECTURE · CBSE CLASS 7 · CT":
        d.text((x, 200), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 236), "Chapter 1", font=F("Bold", 60), fill=WHITE); d.text((600, 310), "Large Numbers", font=F("Bold", 60), fill=TURQ); d.text((600, 380), "Around Us", font=F("Bold", 60), fill=TURQ)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 490
    rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
    if t < c[2][0] - .2:
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this lesson.", font=F("Medium", 30), fill=WHITE)
    else:
        d.text((bx + 30, by + 30), "Lakhs, crores, codes,", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 74), "and clue puzzles.", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 124), "Ready? Let's go!", font=F("Bold", 32), fill=TURQ)
    comp(fr, lay, appear(t, c[0][0] - .2, .35))
def sc_need(fr, t, D, c):
    kick(fr, t, "BEFORE WE START", [B("What you "), BT("need to know")])
    W1 = 1500; s = W1 / 1110; x0, y0 = 210, 240
    show(fr, "know", x0, y0, W1, appear(t, 0), lift=appear(t, 0, .8))
    boxes = [(102, 441, 633, 510), (644, 441, 1175, 510), (102, 521, 633, 590), (644, 521, 1175, 590)]
    for k_ in range(4):
        t0 = c[1 + k_][0]; t1 = c[2 + k_][0]
        b = boxes[k_]; bb = (x0 + (b[0] - 90) * s, y0 + (b[1] - 380) * s, x0 + (b[2] - 90) * s, y0 + (b[3] - 380) * s)
        ring(fr, bb, t, t0, TURQ, a=1 - appear(t, t1 - .1, .3))
        if t >= t0 + .8:   # a tick in the box
            lay = layer(); d = ImageDraw.Draw(lay); tick(d, bb[0] + 32, (bb[1] + bb[3]) / 2, 14); comp(fr, lay, appear(t, t0 + .8))
    # card 1 and 2: the big names as place-value numbers; card 3: 423 hundreds
    rows = [(1, "1,00,000", "one lakh"), (1, "1,00,00,000", "one crore"), (2, "1,000,000", "one million"), (3, "423 × 100", "= 42,300")]
    for k_, (ci, num, name) in enumerate(rows):
        if ci > 3: continue
        t0 = c[ci][0] + .8 + (1.2 if k_ == 1 else 0)
        if ci == 1 and k_ == 1: t0 = c[1][0] + 2.6
        t1 = c[ci + 1][0] - .2
        u = appear(t, t0) * (1 - appear(t, t1, .3))
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); y = 720 + (100 if k_ == 1 else 0)
        d.rounded_rectangle((520, y, 1400, y + 86), 18, fill=MINT + (255,))
        d.text((560, y + 43), num, font=F("Bold", 54), fill=INK, anchor="lm"); d.text((1360, y + 43), name, font=F("Bold", 44), fill=NAVY, anchor="rm")
        comp(fr, lay, u)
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
    d.text((W / 2, 560), "Class 7 · Chapter 1 · Large Numbers Around Us", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 1.8, .5)))
    comp(fr, ENDC.copy(), appear(t, 1.8, .6))

DRAW = dict(open=sc_open, need=sc_need, routine=sc_routine, pintro=sc_pintro, dyna=sc_dyna, bye=sc_bye, end=sc_end)
QT = {"q1": ("The biggest ", "Y"), "q2": ("The telephone ", "dial-pad"), "q3": ("Two numbers, ", "two common digits"),
      "q4": ("The grey ", "circles"), "q5": ("Taking ", "zeros away"), "q6": ("Six number ", "tokens"),
      "q7": ("The biggest ", "difference"), "q8": ("Cards and ", "zeros"), "q9": ("Jobs and ", "salaries"),
      "q10": ("Nisha's ", "password"), "spot": ("The Thinking Spot: ", "three columns"),
      "p1": ("A symbol ", "number system"), "p2": ("BED and ", "SWEET"), "p3": ("A digit-to-letter ", "code"),
      "p4": ("ROSE, CHAIR ", "and PREACH"), "p5": ("Greater and ", "smaller"), "p6": ("Amar and ", "Meeta's ranks"),
      "p7": ("Monika moves ", "four places"), "p8": ("Ten students ", "in a row"), "p9": ("Shirts and ", "shorts"),
      "p10": ("Who plays ", "football?")}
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
