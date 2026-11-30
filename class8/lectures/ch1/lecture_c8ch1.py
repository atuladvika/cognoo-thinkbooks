"""Atul Sir's guided lecture · CBSE Class 8 Computational Thinking · Chapter 1: A Square and a Cube (v1).
Script: Class8_CT_Ch1_Lecture_v1_script.md (v1, approved 30 Nov 2026); the narration lines, tags and pauses are read
straight from that file, so the video always follows the approved script. Question blocks and Dyna boxes are sliced from
Class 8 ThinkBook v3 (pages/p-NN.png, 150 dpi); each question also has its own animation panel. Nothing shows or says an answer:
every animation stops one step short. Renderer, voice and music: lecture_q1.py / lecture_ex12.py / music.py (IGCSE lectures)."""
import os, sys, re, math, json, asyncio
MY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, MY); os.chdir(MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "Class8_CT_Ch1_Lecture_v1.mp4"
SCRIPT = os.path.join(MY, "Class8_CT_Ch1_Lecture_v1_script.md")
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
QPOS = {"q1": (12, 626, 995, 1202), "q2": (13, 179, 333, 545), "q3": (13, 600, 725, 928), "q4": (13, 981, 1078, 1285),
        "q5": (14, 179, 473, 696), "q6": (14, 751, 876, 1079), "q7": (15, 179, 539, 760), "q8": (15, 815, 1256, 1459),
        "q9": (16, 179, 520, 748), "q10": (16, 803, 1100, 1301), "spot": (17, 190, 725, 928),
        "p1": (18, 470, 711, 909), "p2": (18, 958, 1083, 1288), "p3": (19, 179, 305, 537), "p4": (19, 586, 711, 943),
        "p5": (19, 990, 1115, 1338), "p6": (20, 179, 305, 517), "p7": (20, 565, 690, 887), "p8": (20, 936, 1159, 1356),
        "p9": (21, 179, 276, 498), "p10": (21, 547, 770, 973)}
YT = {"q1": 1180, "q2": 520, "q3": 903, "q4": 1261, "q5": 672, "q6": 1055, "q7": 736, "q8": 1434, "q9": 723, "q10": 1278,
      "spot": 903, "p1": 884, "p2": 1266, "p3": 513, "p4": 919, "p5": 1314, "p6": 492, "p7": 863, "p8": 1331, "p9": 475, "p10": 948}
                                     # top of each YOUR TURN line (150 dpi px), measured from the Class 8 v3 PDF
def crops(key):
    pg, qy, dy, yb = QPOS[key]
    qx0 = 92 if key == "spot" else 90
    q = (pg, (qx0, qy - 14, 1190, dy - 12))
    dx0 = 125 if key == "spot" else 180
    dyn = (pg, (dx0, dy - 26, 1185 if key != "spot" else 1160, yb + 18))
    rows = [r for r in SKROWS[pg] if dy < r[0] < yb and r[2] < 300]
    return q, dyn, rows
CROPS = {"cover": (1, (0, 0, 1278, 1792)), "band10": (10, (0, 170, 1278, 380)), "know": (10, (90, 380, 1200, 600)),
         "routine": (11, (90, 170, 1200, 390)), "strip": (12, (90, 520, 1200, 612)), "dyna1": (12, (180, 970, 1185, 1212)),
         "qrcard": (17, (975, 989, 1145, 1173))}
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

# ---------------- the animation panels (Class 8 Chapter 1) ----------------
FIGDIR = "/home/claude/c8w/class8/assets/ch1/"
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

# ---------------- Class 8 Chapter 1 panels ----------------
SYMF = lambda s: ImageFont.truetype("/home/claude/c7w/class7/fonts/DejaVuSansMono-Bold.ttf", s)
PV = ["L", "TTh", "Th", "H", "T", "O"]
def chips(fr, t, t0, items, x, y, size=20, col=MINT, gap=10, stagger=.4):
    """Row of tag pills; items = strings. Returns nothing."""
    xx = x
    for i, s_ in enumerate(items):
        tagline(fr, t, t0 + stagger * i, (xx, y), s_, size, col); xx += F("Bold", size).getlength(s_) + 24 + gap
def blink_ring(fr, t, t0, box, dur=.9, col=TURQ, r=8):
    if t0 <= t < t0 + dur + .3: ring(fr, box, t, t0, col, a=1 - appear(t, t0 + dur, .2), r=r)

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

def a_q1(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q1", (PX0 + 12, PY0 + 12, PX0 + 330, PY0 + 330))
    circ = {"25": (.25, .25), "106": (.75, .25), "13": (.25, .51), "117": (.75, .51), "85": (.5, .75)}
    def cr(k, t0, t1=None):
        x, y = circ[k]; fring(fr, t, t0, P, (x - .11, y - .11, x + .11, y + .11), t1)
    cr("25", c[1][0], c[3][0])
    for x, y in ((.12, .13), (.37, .38)): fring(fr, t, c[1][0] + 1.0, P, (x - .07, y - .07, x + .07, y + .07), c[3][0], AMBER)
    text(fr, t, c[2][0], (PX0 + 350, PY0 + 30), "25: 4 and 3", 26, WHITE, "Bold")
    text(fr, t, c[2][0] + .4, (PX0 + 350, PY0 + 66), "how?", 26, TURQ, "Bold")
    if t >= c[3][0]:
        cr("13", c[3][0] + .3, c[3][0] + 2.0); cr("106", c[3][0] + 2.0, c[4][0])
        text(fr, t, c[3][0] + .3, (PX0 + 350, PY0 + 120), "13: 3 and 2", 24, WHITE, "Bold")
        text(fr, t, c[3][0] + 2.0, (PX0 + 350, PY0 + 156), "106: 5 and 9", 24, WHITE, "Bold")
    if t >= c[4][0]:
        cr("117", c[4][0], c[5][0] + 1.5); cr("85", c[4][0] + 1.0, c[5][0] + 1.5)
        text(fr, t, c[4][0], (PX0 + 350, PY0 + 220), "117: 9 and B", 24, WHITE, "Bold")
        text(fr, t, c[4][0] + 1.0, (PX0 + 350, PY0 + 256), "85: B and A", 24, WHITE, "Bold")
    text(fr, t, c[5][0], (PX0 + 350, PY0 + 320), "B ?   A ?", 28, TURQ, "Bold")
    text(fr, t, c[5][0] + .6, (PX0 + 30, PY0 + 380), "A + B = ?", 28, TURQ, "Bold")

def a_q2(fr, t, c, L_):
    sq = [1, 4, 9, 16, 25, 36, 49, 64, 81]; cu = [1, 8, 27, 64]
    if t >= c[3][0]:
        text(fr, t, c[3][0], (PX0 + 24, PY0 + 22), "squares up to 99", 20, TURQ, "Bold")
        cards(fr, t, c[3][0] + .3, [str(v) for v in sq], PX0 + 24, PY0 + 54, w=62, h=52, gap=8, cols=9, size=22, stagger=.12)
        text(fr, t, c[3][0] + 2.0, (PX0 + 24, PY0 + 130), "cubes up to 99", 20, TURQ, "Bold")
        cards(fr, t, c[3][0] + 2.3, [str(v) for v in cu], PX0 + 24, PY0 + 162, w=62, h=52, gap=8, cols=9, size=22, fill=(120, 190, 235), stagger=.2)
    tagline(fr, t, c[4][0] + .5, (PX0 + 350, PY0 + 172), "both a square and a cube?", 18, MINT)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0]); a = int(255 * u)
        d.rounded_rectangle((PX0 + 24, PY0 + 250, PX0 + 420, PY0 + 320), 14, outline=TURQ + (a,), width=3)
        d.text((PX0 + 44, PY0 + 285), "3 cubes + 3 squares", font=F("Bold", 24), fill=WHITE + (a,), anchor="lm")
        d.text((PX0 + 440, PY0 + 285), "fewest numbers: ?", font=F("Bold", 22), fill=TURQ + (a,), anchor="lm")
        comp(fr, lay, 1)
    amber(fr, t, c[2][0], "MINIMUM, DISTINCT numbers")

def a_q3(fr, t, c, L_):
    nums = list(range(10, 23))
    cards(fr, t, c[0][0], [str(v) for v in nums], PX0 + 20, PY0 + 24, w=42, h=44, gap=6, cols=13, size=18, stagger=.06,
          hi=set(range(12)) if t >= c[3][0] + 2.5 else None)
    text(fr, t, c[3][0] + .5, (PX0 + 20, PY0 + 84), "10³ = 1000: 4 digits", 20, WHITE, "Bold")
    text(fr, t, c[3][0] + 1.5, (PX0 + 360, PY0 + 84), "22³: 5 digits", 20, WHITE, "Bold")
    text(fr, t, c[0][0] + 1.0, (PX0 + 470, PY0 + 128), "A < C < B", 24, TURQ, "Bold")
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[4][0]); a = int(255 * u); x0, y0 = PX0 + 24, PY0 + 140
        for j, h in enumerate(("AB", "last digit", "cube ends in C")): d.text((x0 + [0, 90, 250][j], y0), h, font=F("Bold", 20), fill=TURQ + (a,))
        for r, (ab, ld) in enumerate((("12", "2"), ("13", "3"), ("14", "4"))):
            if t < c[4][0] + .5 + .5 * r: continue
            yy = y0 + 40 + r * 40
            d.text((x0, yy), ab, font=F("Bold", 22), fill=WHITE); d.text((x0 + 120, yy), ld, font=F("Bold", 22), fill=WHITE)
            d.rounded_rectangle((x0 + 300, yy - 4, x0 + 350, yy + 30), 8, outline=DIM, width=2); d.text((x0 + 325, yy + 13), "?", font=F("Bold", 20), fill=DIM, anchor="mm")
        d.text((x0, y0 + 160), "…", font=F("Bold", 24), fill=WHITE + (a,))
        comp(fr, lay, 1)
    amber(fr, t, c[2][0], "The cube has 4 digits")

def a_q4(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
        def node(x, y, s, col=MINT): d.rounded_rectangle((x - 34, y - 24, x + 34, y + 24), 12, fill=col + (a,)); d.text((x, y), s, font=F("Bold", 24), fill=INK + (a,), anchor="mm")
        node(PX0 + 200, PY0 + 50, "56")
        if t >= c[2][0]:
            for x, s in ((PX0 + 120, "8"), (PX0 + 300, "7")):
                d.line((PX0 + 200, PY0 + 74, x, PY0 + 106), fill=WHITE + (a,), width=3); node(x, PY0 + 130, s)
        if t >= c[2][0] + 1.5:
            for x in (PX0 + 50, PX0 + 120, PX0 + 190):
                d.line((PX0 + 120, PY0 + 154, x, PY0 + 186), fill=WHITE + (a,), width=3); node(x, PY0 + 210, "2", TURQ)
            node(PX0 + 300, PY0 + 210, "7", TURQ)
        comp(fr, lay, 1)
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0])
        d.rounded_rectangle((PX0 + 8, PY0 + 176, PX0 + 232, PY0 + 244), 30, outline=TURQ + (int(255 * u),), width=4)
        tick(d, PX0 + 210, PY0 + 270, 12)
        d.rounded_rectangle((PX0 + 262, PY0 + 176, PX0 + 520, PY0 + 244), 30, outline=AMBER + (int(255 * u),), width=4)
        for k in range(2):
            x = PX0 + 360 + k * 76; d.rounded_rectangle((x, PY0 + 186, x + 62, PY0 + 234), 12, outline=AMBER + (int(255 * u),), width=3)
            d.text((x + 31, PY0 + 210), "?", font=F("Bold", 24), fill=AMBER + (int(255 * u),), anchor="mm")
        comp(fr, lay, 1)
        text(fr, t, c[3][0] + .3, (PX0 + 30, PY0 + 290), "every prime: groups of three", 22, TURQ, "Bold")
    text(fr, t, c[5][0], (PX0 + 400, PY0 + 40), "k = ?", 30, TURQ, "Bold")
    amber(fr, t, c[1][0], "The SMALLEST k")

def a_q5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q5", (PX0 + 12, PY0 + 12, PX0 + 330, PY0 + 200))
    text(fr, t, c[1][0] + .5, (PX0 + 350, PY0 + 30), "square of 16", 22, WHITE, "Bold")
    text(fr, t, c[1][0] + 1.5, (PX0 + 350, PY0 + 62), "16 × 16 = 256", 22, TURQ, "Bold")
    text(fr, t, c[2][0], (PX0 + 350, PY0 + 110), "cube of 15", 22, WHITE, "Bold")
    text(fr, t, c[2][0] + .6, (PX0 + 350, PY0 + 142), "15 × 15 × 15 = 3375", 22, TURQ, "Bold")
    if t >= c[3][0]:
        text(fr, t, c[3][0], (PX0 + 30, PY0 + 236), "square of 14", 24, WHITE, "Bold")
        text(fr, t, c[3][0] + .6, (PX0 + 300, PY0 + 236), "cube of 12", 24, WHITE, "Bold")
        slots(fr, t, c[3][0] + .3, 1, PX0 + 60, PY0 + 280, w=110, h=56, txt=["?"])
        text(fr, t, c[3][0] + .8, (PX0 + 225, PY0 + 290), "+", 34, WHITE, "Bold", "ma")
        slots(fr, t, c[3][0] + .9, 1, PX0 + 320, PY0 + 280, w=110, h=56, txt=["?"])
        text(fr, t, c[4][0], (PX0 + 470, PY0 + 290), "= ?", 34, TURQ, "Bold")

def a_q6(fr, t, c, L_):
    mul = [5, 10, 15, 20, 25, 30, 35]
    cards(fr, t, c[0][0], [str(v) for v in mul], PX0 + 30, PY0 + 24, w=76, h=56, gap=14, cols=7, size=26, stagger=.15,
          hi={1, 2, 3, 4, 5} if t >= c[2][0] + 3.0 else None)
    if t >= c[2][0] + 1.0:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0] + 1.0)
        cross(d, PX0 + 68, PY0 + 52, 22); cross(d, PX0 + 68 + 6 * 90, PY0 + 52, 22); comp(fr, lay, u)
        text(fr, t, c[2][0] + 1.0, (PX0 + 30, PY0 + 96), "5² = 25: 2 digits", 20, WHITE, "Bold")
        text(fr, t, c[2][0] + 1.6, (PX0 + 380, PY0 + 96), "35² = 1225: 4 digits", 20, WHITE, "Bold")
    chips(fr, t, c[3][0] + .8, ["ends in 0: square ends in ?", "ends in 5: square ends in ?"], PX0 + 30, PY0 + 160, 18, MINT, 12, 1.5)
    if t >= c[4][0]:
        text(fr, t, c[4][0], (PX0 + 30, PY0 + 236), "remainder by 100 = last two digits", 22, WHITE, "Bold")
        slots(fr, t, c[4][0] + .4, 3, PX0 + 30, PY0 + 280, w=60, h=56, gap=8, txt=["X", "Y", "Z"], hi=(1, 2), hi_t=c[4][0] + .8)
        text(fr, t, c[4][0] + 1.0, (PX0 + 260, PY0 + 292), "highest: ?", 26, TURQ, "Bold")
    amber(fr, t, c[1][0], "The REMAINDER when divided by 100")

def a_q7(fr, t, c, L_):
    rows = [("2", "1"), ("3", "2"), ("4", "3")]
    for i, (a_, b_) in enumerate(rows):
        y = PY0 + 30 + i * 56
        if t < c[0][0] + .5 * i: continue
        lay = layer(); d = ImageDraw.Draw(lay); x = PX0 + 30; hi = t >= c[2][0] + .8 * i
        for s_, col in ((f"{a_}³ − {b_}³ = 1 + ", WHITE), (a_, TURQ if hi else WHITE), (" × ", WHITE), (b_, (120, 190, 235) if hi else WHITE), (" × ", WHITE), ("3", AMBER if hi else WHITE)):
            d.text((x, y), s_, font=F("Bold", 28), fill=col + (255,)); x += F("Bold", 28).getlength(s_)
        comp(fr, lay, appear(t, c[0][0] + .5 * i))
    if t >= c[3][0]:
        text(fr, t, c[3][0], (PX0 + 30, PY0 + 210), "13³ − 12³ = 1 +", 28, WHITE, "Bold")
        slots(fr, t, c[3][0] + .4, 3, PX0 + 300, PY0 + 204, w=56, h=46, gap=34, txt=["?", "?", "?"])
        for k in range(2): text(fr, t, c[3][0] + .4, (PX0 + 300 + 56 + 17 + k * 90, PY0 + 212), "×", 26, WHITE, "Bold", "ma")
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[4][0]); a = int(255 * u)
        d.text((PX0 + 30, PY0 + 290), "digit", font=F("Bold", 20), fill=TURQ + (a,)); d.text((PX0 + 30, PY0 + 330), "times", font=F("Bold", 20), fill=TURQ + (a,))
        for j in range(4):
            x = PX0 + 140 + j * 90; d.text((x, PY0 + 290), str(j + 1), font=F("Bold", 22), fill=WHITE + (a,), anchor="ma")
            d.text((x, PY0 + 330), "?", font=F("Bold", 22), fill=DIM + (a,), anchor="ma")
        comp(fr, lay, 1)

def a_q8(fr, t, c, L_):
    G = [["64", "", "", "4"], ["27", "125", "", ""], ["8", "", "9", "25"], ["", "", "16", ""]]
    cs = 58; x0, y0 = PX0 + 24, PY0 + 24
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
        for r in range(4):
            for k in range(4):
                x = x0 + k * cs; y = y0 + r * cs; full = r in (0, 2) and t >= c[4][0]
                d.rectangle((x, y, x + cs, y + cs), fill=((40, 80, 105) if full else (255, 255, 255)) + (a,), outline=NAVY + (a,), width=2)
                if G[r][k]: d.text((x + cs / 2, y + cs / 2), G[r][k], font=F("Bold", 20), fill=(WHITE if full else INK) + (a,), anchor="mm")
        comp(fr, lay, 1)
    if t >= c[4][0] + 1.0:
        lay = layer(); d = ImageDraw.Draw(lay); x = x0 + 1 * cs; y = y0 + 2 * cs
        d.text((x + cs / 2, y + cs / 2), "?", font=F("Bold", 26), fill=AMBER, anchor="mm"); comp(fr, lay, appear(t, c[4][0] + 1.0))
    if t >= c[0][0] + 1.0:
        pairs = ["4 · 8", "9 · 27", "16 · 64", "25 · 125"]
        for i, s_ in enumerate(pairs):
            tagline(fr, t, c[0][0] + 1.0 + .4 * i if t < c[5][0] else c[5][0] + 1.0 * i, (PX0 + 300, PY0 + 24 + i * 44), s_ + "  × 2", 18,
                    TURQ if (t >= c[5][0] + 1.0 * i and t < c[6][0]) else MINT)
    if t >= c[6][0]:
        k = int((t - c[6][0]) / 0.9) % 3; r = int((t - c[6][0]) / 2.7) % 3
        lay = layer(); d = ImageDraw.Draw(lay); bx = x0 + k * cs; by = y0 + r * cs
        for (dx, dy) in ((1, 0), (0, 1), (1, 1)): d.rectangle((bx + dx * cs, by + dy * cs, bx + dx * cs + cs, by + dy * cs + cs), outline=TURQ, width=5)
        comp(fr, lay, 1)
        text(fr, t, c[6][0], (PX0 + 300, PY0 + 210), "Shape A sum: ?", 24, TURQ, "Bold")
    amber(fr, t, c[3][0], "Shape A WITHOUT rotation")

def a_q9(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q9", (PX0 + 12, PY0 + 12, PX1 - 12, PY0 + 250))
    fring(fr, t, c[1][0], P, (0, .1, .45, .32), c[2][0])
    tagline(fr, t, c[1][0] + 1.0, (PX0 + 30, PY0 + 270), "red: 4 into 15, how?", 20, MINT)
    for i, fy in enumerate((.32, .52)): fring(fr, t, c[2][0] + .9 * i, P, (0, fy, .45, fy + .2), c[2][0] + .9 * i + .85)
    chips(fr, t, c[3][0] + .6, ["red: rule?", "yellow: rule?", "green: rule?"], PX0 + 30, PY0 + 320, 20, (120, 190, 235), 14, .5)
    if t >= c[4][0]: fring(fr, t, c[4][0], P, (0, .74, 1, .96))
    text(fr, t, c[5][0], (PX0 + 30, PY0 + 380), "A + B + C = ?", 28, TURQ, "Bold")

def a_q10(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q10", (PX0 + 12, PY0 + 12, PX0 + 340, PY0 + 290))
    if t >= c[1][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0]); a = int(255 * u); x, y = PX0 + 400, PY0 + 40
        d.rectangle((x, y, x + 160, y + 160), fill=MINT + (a,), outline=TURQ + (a,), width=4)
        d.text((x + 80, y + 80), "area", font=F("Bold", 22), fill=INK + (a,), anchor="mm"); d.text((x + 80, y + 110), "16 × 9", font=F("Bold", 24), fill=INK + (a,), anchor="mm")
        d.text((x + 80, y + 172), "side = ?", font=F("Bold", 24), fill=TURQ + (a,), anchor="ma")
        comp(fr, lay, 1)
        fring(fr, t, c[1][0], P, (.04, .25, .24, .96), c[2][0])
    if t >= c[2][0]:
        for i, (a_, b_) in enumerate(((.26, .46), (.48, .69))): fring(fr, t, c[2][0] + 1.0 * i, P, (a_, .25, b_, .96), c[2][0] + 1.0 * i + .95)
        text(fr, t, c[2][0] + .3, (PX0 + 30, PY0 + 320), "bottom from the two above: link?", 22, WHITE, "Bold")
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (.71, .25, .93, .96))
        text(fr, t, c[3][0] + .3, (PX0 + 30, PY0 + 370), "12 and 27: ?", 26, TURQ, "Bold")

def a_spot(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "ts_main", (PX0 + 12, PY0 + 12, PX0 + 262, PY0 + 330))
    rules = ["labels 1, 2, 3", "no same neighbours in a column", "no same tops side by side", "top + bottom: the same total"]
    for i, s_ in enumerate(rules):
        t0 = [c[0][0] + 2, c[1][0], c[1][0] + 3.0, c[2][0]][i]
        text(fr, t, t0, (PX0 + 276, PY0 + 24 + i * 34), s_, 18, WHITE, "Medium")
    if t >= c[4][0]:
        fring(fr, t, c[4][0], P, (.5, .35, .7, .92), c[5][0])
        text(fr, t, c[4][0] + .5, (PX0 + 276, PY0 + 180), "C: top 2, bottom ?", 22, TURQ, "Bold")
    tagline(fr, t, c[5][0], (PX0 + 276, PY0 + 222), "top + bottom = ?", 18, MINT)
    for i, fb in enumerate(((.73, .08, .93, .95), (.25, .02, .46, .95), (.02, .2, .22, .95))):
        t0 = c[5][0] + 1.6 + 1.0 * i
        if t0 < c[6][0]: fring(fr, t, t0, P, fb, t0 + .95)
    text(fr, t, c[5][0] + 1.6, (PX0 + 276, PY0 + 262), "D, then B, then A", 22, WHITE, "Bold")
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 380), "shaded:  1s ?   2s ?   3s ?", 26, TURQ, "Bold")

# ---------------- practice ----------------
def a_p1(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s1", (PX0 + 12, PY0 + 12, PX1 - 12, PY0 + 200))
    fring(fr, t, c[1][0], P, (0, 0, .3, 1), c[2][0] + 2.5)
    text(fr, t, c[1][0] + 1.0, (PX0 + 30, PY0 + 230), "3, 4, 5, 2  make 14: how?", 24, WHITE, "Bold")
    if t >= c[2][0] + 2.5: fring(fr, t, c[2][0] + 2.5, P, (.35, 0, .65, 1), c[3][0])
    text(fr, t, c[2][0] + 2.5, (PX0 + 30, PY0 + 274), "same rule for 18?", 24, TURQ, "Bold")
    if t >= c[3][0]: fring(fr, t, c[3][0], P, (.7, 0, 1, 1))
    text(fr, t, c[3][0] + .3, (PX0 + 30, PY0 + 330), "6, 8, 7, 5:  ?", 28, TURQ, "Bold")

def a_p2(fr, t, c, L_):
    cards(fr, t, c[0][0], ["4", "8", "16", "9", "25"], PX0 + 40, PY0 + 30, w=100, h=64, gap=20, cols=5, size=30)
    if t >= c[1][0]:
        for i, (r_, sq) in enumerate(((1, 1), (2, 4), (3, 9), (4, 16), (5, 25), (6, 36))):
            text(fr, t, c[1][0] + .4 * i, (PX0 + 70 + i * 100, PY0 + 150), str(sq), 26, WHITE, "Bold", "ma")
            text(fr, t, c[1][0] + .4 * i, (PX0 + 70 + i * 100, PY0 + 188), f"{r_} × {r_}", 20, DIM, "Medium", "ma")
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 260), "What do four of them share?", 24, TURQ, "Bold")

def a_p3(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); x0, y0 = PX0 + 24, PY0 + 40
        rowsv = [("place", ["1", "2", "3", "4", "5", "6", "7"]), ("term", ["−2", "4", "22", "58", "118", "208", "?"])]
        if t >= c[1][0] + .5: rowsv.append(("cube", ["1", "8", "27", "64", "…", "", ""]))
        if t >= c[1][0] + 3.0: rowsv.append(("how far?", ["?", "?", "?", "?", "?", "?", "?"]))
        for r, (lab, vals) in enumerate(rowsv):
            d.text((x0, y0 + r * 60), lab, font=F("Bold", 22), fill=TURQ)
            for j, v in enumerate(vals): d.text((x0 + 170 + j * 66, y0 + r * 60), v, font=F("Bold", 24), fill=WHITE, anchor="ma")
        comp(fr, lay, u)

def a_p4(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 30), "√1296 ÷ ? = ? ÷ 2.25", 32, WHITE, "Bold")
    text(fr, t, c[1][0] + .6, (PX0 + 30, PY0 + 100), "√1296 ÷ x = x ÷ 2.25", 30, (120, 190, 235), "Bold")
    text(fr, t, c[1][0] + 2.0, (PX0 + 30, PY0 + 160), "x × x = √1296 × 2.25", 30, TURQ, "Bold")
    chips(fr, t, c[2][0] + 1.0, ["34 × 34?", "36 × 36?", "44 × 44?", "46 × 46?"], PX0 + 30, PY0 + 240, 20, MINT, 12, .5)
    text(fr, t, c[3][0], (PX0 + 30, PY0 + 320), "x = ?", 30, TURQ, "Bold")

def a_p5(fr, t, c, L_):
    key = [("×", "÷"), ("−", "×"), ("÷", "+"), ("+", "−")]
    for i, (s_, m_) in enumerate(key):
        x = PX0 + 30 + i * 156
        cards(fr, t, c[0][0] + .8 * i, [s_], x, PY0 + 22, w=56, h=50, size=30)
        cards(fr, t, c[0][0] + .8 * i + .3, [m_], x + 64, PY0 + 22, w=56, h=50, size=30, fill=TURQ)
    raw = "(3 − 15 ÷ 19) × 8 + 6"; real = "(3 × 15 + 19) ÷ 8 − 6"
    text(fr, t, c[0][0] + 1.0, (PX0 + 30, PY0 + 110), raw, 32, WHITE, "Bold")
    text(fr, t, c[1][0] + .8, (PX0 + 30, PY0 + 170), real, 32, TURQ, "Bold")
    if t >= c[2][0]:
        for i, s_ in enumerate(("bracket", "divide", "subtract")):
            text(fr, t, c[2][0] + 1.0 * i, (PX0 + 30 + i * 210, PY0 + 250), s_, 22, WHITE, "Bold")
            slots(fr, t, c[2][0] + 1.0 * i + .3, 1, PX0 + 30 + i * 210, PY0 + 290, w=110, h=50, txt=["?"])

def a_p6(fr, t, c, L_):
    pairs = ["3 : 8", "6 : 35", "7 : 50", "1 : 0", "9 : 80"]
    cards(fr, t, c[0][0], pairs, PX0 + 30, PY0 + 30, w=190, h=56, gap=14, cols=3, size=26)
    tagline(fr, t, c[1][0] + 2.0, (PX0 + 30, PY0 + 190), "3 × 3 = 9", 20, MINT); tagline(fr, t, c[1][0] + 2.6, (PX0 + 190, PY0 + 190), "9 × 9 = 81", 20, MINT)
    text(fr, t, c[1][0] + 3.2, (PX0 + 370, PY0 + 192), "how far?", 24, TURQ, "Bold")
    for i in range(5):
        t0 = c[2][0] + .6 * i; x = PX0 + 30 + (i % 3) * 204; y = PY0 + 30 + (i // 3) * 70
        ring(fr, (x, y, x + 190, y + 56), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)

def a_p7(fr, t, c, L_):
    series(fr, t, c[0][0], [2, 12, 36, 80, 150, "?"], PX0 + 30, PY0 + 30, w=90, h=60, gap=14, size=28)
    text(fr, t, c[1][0] + 1.0, (PX0 + 30 + 104 + 45, PY0 + 104), "8 + 4", 22, TURQ, "Bold", "ma")
    text(fr, t, c[1][0] + 2.5, (PX0 + 30 + 208 + 45, PY0 + 104), "27 + 9", 22, TURQ, "Bold", "ma")
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0]); a = int(255 * u); x0, y0 = PX0 + 30, PY0 + 180
        rows = [("place", ["2", "3", "…", "6"]), ("cube", ["8", "27", "…", "?"]), ("square", ["4", "9", "…", "?"])]
        for r, (lab, vals) in enumerate(rows):
            d.text((x0, y0 + r * 50), lab, font=F("Bold", 22), fill=TURQ + (a,))
            for j, v in enumerate(vals): d.text((x0 + 180 + j * 100, y0 + r * 50), v, font=F("Bold", 24), fill=WHITE + (a,), anchor="ma")
        comp(fr, lay, 1)

def a_p8(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s8", (PX0 + 12, PY0 + 12, PX0 + 300, PY0 + 300))
    fring(fr, t, c[1][0], P, (0, 0, .68, .34), c[2][0])
    text(fr, t, c[1][0] + 1.0, (PX0 + 320, PY0 + 40), "17 − 15 = ?", 24, WHITE, "Bold")
    text(fr, t, c[1][0] + 2.5, (PX0 + 320, PY0 + 80), "? cubed: 8?", 24, TURQ, "Bold")
    if t >= c[2][0]: fring(fr, t, c[2][0] + 1.5, P, (0, .34, 1, .67), c[3][0])
    text(fr, t, c[2][0] + 1.5, (PX0 + 320, PY0 + 140), "99, 95: 64?", 24, WHITE, "Bold")
    if t >= c[3][0]: fring(fr, t, c[3][0], P, (0, .67, 1, 1))
    tagline(fr, t, c[3][0] + .5, (PX0 + 320, PY0 + 200), "36 and 45: watch the order!", 18, MINT)

def a_p9(fr, t, c, L_):
    pairs = ["4 : 63", "1 : 0", "5 : 124", "2 : 15", "3 : 26"]
    cards(fr, t, c[0][0], pairs, PX0 + 30, PY0 + 30, w=190, h=56, gap=14, cols=3, size=26)
    tagline(fr, t, c[1][0] + 1.5, (PX0 + 30, PY0 + 190), "4 × 4 × 4 = 64", 20, MINT); tagline(fr, t, c[1][0] + 3.5, (PX0 + 250, PY0 + 190), "5 × 5 × 5 = 125", 20, MINT)
    text(fr, t, c[1][0] + 4.0, (PX0 + 30, PY0 + 250), "how far from the cube?", 24, TURQ, "Bold")
    for i in range(5):
        t0 = c[2][0] + .6 * i; x = PX0 + 30 + (i % 3) * 204; y = PY0 + 30 + (i // 3) * 70
        ring(fr, (x, y, x + 190, y + 56), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)

def a_p10(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s10", (PX0 + 12, PY0 + 12, PX0 + 300, PY0 + 300))
    fring(fr, t, c[1][0], P, (0, 0, .34, 1), c[2][0] + 3.0)
    text(fr, t, c[2][0], (PX0 + 320, PY0 + 40), "17 and 12 give 25:", 22, WHITE, "Bold")
    text(fr, t, c[2][0] + .3, (PX0 + 320, PY0 + 74), "how?", 22, WHITE, "Bold")
    tagline(fr, t, c[2][0] + 1.2, (PX0 + 320, PY0 + 116), "square of something?", 18, MINT)
    if t >= c[2][0] + 3.0: fring(fr, t, c[2][0] + 3.0, P, (.33, 0, .67, 1), c[3][0])
    if t >= c[3][0]: fring(fr, t, c[3][0], P, (.66, 0, 1, 1))
    text(fr, t, c[3][0] + .3, (PX0 + 320, PY0 + 190), "19 and 16: ?", 26, TURQ, "Bold")
# ---------------- other scenes ----------------
def sc_open(fr, t, D, c):
    show(fr, "cover", 110, 200, 420, appear(t, .1, 1.0), lift=appear(t, .1, 1.0))
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "ATUL SIR'S GUIDED LECTURE · CBSE CLASS 8 · CT":
        d.text((x, 200), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 236), "Chapter 1", font=F("Bold", 60), fill=WHITE); d.text((600, 310), "A Square", font=F("Bold", 60), fill=TURQ); d.text((600, 380), "and a Cube", font=F("Bold", 60), fill=TURQ)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 490
    rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
    if t < c[2][0] - .2:
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this lesson.", font=F("Medium", 30), fill=WHITE)
    else:
        d.text((bx + 30, by + 30), "Squares, cubes,", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 74), "and number machines.", font=F("Medium", 30), fill=WHITE)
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
    # card 1: squares; card 2: cubes (1 and 64 glow); card 3: 216 in groups of three
    def tiles(vals, y, glow=(), u=1.0, w=96):
        lay = layer(); d = ImageDraw.Draw(lay); x0 = (W - len(vals) * (w + 14)) / 2
        for i, v in enumerate(vals):
            x = x0 + i * (w + 14); f = TURQ if v in glow else MINT
            d.rounded_rectangle((x, y, x + w, y + 80), 16, fill=f + (255,)); d.text((x + w / 2, y + 40), str(v), font=F("Bold", 40), fill=INK, anchor="mm")
        comp(fr, lay, u)
    u1 = appear(t, c[1][0] + .8) * (1 - appear(t, c[3][0] - .2, .3))
    if u1 > 0: tiles([1, 4, 9, 16, 25, 36, 49, 64, 81, 100], 660, (1, 64) if t >= c[2][0] + 4 else (), u1)
    u2 = appear(t, c[2][0] + .8) * (1 - appear(t, c[3][0] - .2, .3))
    if u2 > 0: tiles([1, 8, 27, 64, 125, 216], 780, (1, 64) if t >= c[2][0] + 4 else (), u2, 120)
    u3 = appear(t, c[3][0] + .8) * (1 - appear(t, c[4][0] - .2, .3))
    if u3 > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        d.text((W / 2, 690), "216", font=F("Bold", 64), fill=WHITE, anchor="mm")
        for k, (lab, x) in enumerate((("2 × 2 × 2", 700), ("3 × 3 × 3", 1220))):
            if t >= c[3][0] + 2 + k:
                d.rounded_rectangle((x - 190, 760, x + 190, 860), 50, outline=TURQ, width=5)
                d.text((x, 810), lab, font=F("Bold", 50), fill=TURQ, anchor="mm")
        comp(fr, lay, u3)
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
    d.text((W / 2, 560), "Class 8 · Chapter 1 · A Square and a Cube", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 1.8, .5)))
    comp(fr, ENDC.copy(), appear(t, 1.8, .6))

DRAW = dict(open=sc_open, need=sc_need, routine=sc_routine, pintro=sc_pintro, dyna=sc_dyna, bye=sc_bye, end=sc_end)
QT = {"q1": ("Circles in ", "a grid"), "q2": ("The shortest ", "list"), "q3": ("The cube that ", "ends in C"),
      "q4": ("The smallest ", "k"), "q5": ("Squares and cubes ", "as shapes"), "q6": ("The remainder ", "by 100"),
      "q7": ("The teacher's ", "pattern"), "q8": ("The square and ", "cube grid"), "q9": ("The logic ", "machine"),
      "q10": ("The column ", "rule"), "spot": ("The Thinking Spot: ", "stacked boxes"),
      "p1": ("Numbers around ", "a circle"), "p2": ("The odd ", "one out"), "p3": ("The next ", "number"),
      "p4": ("The same missing ", "number twice"), "p5": ("Swapped ", "signs"), "p6": ("Pairs with ", "a rule"),
      "p7": ("Two parts in ", "every term"), "p8": ("A grid ", "of cubes"), "p9": ("The odd ", "pair"),
      "p10": ("A grid ", "of squares")}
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
