"""Atul Sir's guided lecture · CBSE Class 6 Computational Thinking · Chapter 1: Patterns in Mathematics (v1).
Script: Class6_CT_Ch1_Lecture_v1_script.md (v1, approved 30 Nov 2026); the narration lines, tags and pauses are read
straight from that file, so the video always follows the approved script. Question blocks and Dyna boxes are sliced from
Class 6 ThinkBook v3 (pages/p-NN.png, 150 dpi); each question also has its own animation panel. Nothing shows or says an answer:
every animation stops one step short. Renderer, voice and music: lecture_q1.py / lecture_ex12.py / music.py (IGCSE lectures)."""
import os, sys, re, math, json, asyncio
MY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, MY); os.chdir(MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "Class6_CT_Ch1_Lecture_v1.mp4"
SCRIPT = os.path.join(MY, "Class6_CT_Ch1_Lecture_v1_script.md")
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
QPOS = {"q1": (12, 626, 780, 1007), "q2": (12, 1062, 1187, 1410), "q3": (13, 179, 305, 512), "q4": (13, 567, 873, 1096),
        "q5": (14, 179, 478, 685), "q6": (14, 740, 1155, 1382), "q7": (15, 179, 506, 734), "q8": (15, 789, 970, 1173),
        "q9": (16, 179, 450, 682), "q10": (16, 737, 890, 1098), "spot": (17, 190, 587, 795),
        "p1": (18, 470, 623, 851), "p2": (18, 900, 1025, 1252), "p3": (18, 1301, 1426, 1628), "p4": (19, 179, 305, 528),
        "p5": (19, 575, 672, 874), "p6": (19, 923, 1048, 1256), "p7": (19, 1304, 1401, 1623), "p8": (20, 179, 305, 507),
        "p9": (20, 556, 681, 903), "p10": (20, 951, 1076, 1309)}
YT = {"q1": 983, "q2": 1386, "q3": 488, "q4": 1072, "q5": 661, "q6": 1358, "q7": 709, "q8": 1148, "q9": 658, "q10": 1073,
      "spot": 770, "p1": 827, "p2": 1228, "p3": 1605, "p4": 503, "p5": 850, "p6": 1231, "p7": 1598, "p8": 483, "p9": 878, "p10": 1284}
                                     # top of each YOUR TURN line (150 dpi px), so the rings never cut through a two-line YOUR TURN
def crops(key):
    pg, qy, dy, yb = QPOS[key]
    qx0 = 92 if key == "spot" else 90
    q = (pg, (qx0, qy - 14, 1190, dy - 26))
    dx0 = 125 if key == "spot" else 180
    dyn = (pg, (dx0, dy - 26, 1185 if key != "spot" else 1160, yb + 18))
    rows = [r for r in SKROWS[pg] if dy < r[0] < yb and r[2] < 300]
    return q, dyn, rows
CROPS = {"cover": (1, (0, 0, 1278, 1792)), "band10": (10, (0, 170, 1278, 380)), "know": (10, (90, 380, 1200, 600)),
         "routine": (11, (90, 170, 1200, 390)), "strip": (12, (90, 520, 1200, 612)), "dyna1": (12, (180, 754, 1185, 1017)),
         "qrcard": (17, (975, 856, 1145, 1040))}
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

# ---------------- the animation panels (Class 6 Chapter 1) ----------------
FIGDIR = "/home/claude/c6w/class6/assets/ch1/"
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

def a_q1(fr, t, c, L_):
    series(fr, t, c[0][0], [2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6], PX0 + 20, PY0 + 24, w=50, h=50, gap=8, size=24)
    lines_(fr, t, c[2][0], (PX0 + 30, PY0 + 100), ["2: once", "3: twice", "4: three times", "…"], 24, WHITE, "Bold", 34, .6)
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[4][0]); x0, y0, cw = PX0 + 30, PY0 + 270, 29
        for k in range(20): d.rectangle((x0 + k * cw, y0, x0 + k * cw + cw - 4, y0 + 34), outline=WHITE + (int(255 * u),), width=2)
        d.text((x0, y0 - 34), "the NEXT 20 terms", font=F("Bold", 22), fill=TURQ + (int(255 * u),))
        comp(fr, lay, 1)
        for k, s_ in enumerate(("rest of the 6s: ?", "all the 7s: ?", "all the 8s: ?", "9s: ?")):
            tagline(fr, t, c[5][0] + .7 * k, (PX0 + 330 + (k % 2) * 0, PY0 + 96 + k * 40), s_, 18, MINT)
    amber(fr, t, c[3][0], "Count only the NEXT 20 terms")

def a_q2(fr, t, c, L_):
    vals = [2, 3, 6, 11, 18, 25, 38, 51, 66, 83]
    series(fr, t, c[0][0], vals, PX0 + 20, PY0 + 40, w=56, h=56, gap=8, size=24)
    gaps(fr, t, c[2][0], ["1", "3", "5", "7", "?", "?", "?", "?", "?"], PX0 + 20, PY0 + 108, w=56, gap=8, stagger=.4)
    for i in range(len(vals)):
        t0 = c[4][0] + .6 * i
        if t0 < c[6][0]: ring(fr, (PX0 + 20 + i * 64, PY0 + 40, PX0 + 76 + i * 64, PY0 + 96), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=6)
    text(fr, t, c[4][0], (PX0 + 30, PY0 + 200), "Change this one? Do all the gaps fit then?", 24, TURQ, "Bold")
    amber(fr, t, c[1][0], "Exactly one term is wrong")

def a_q3(fr, t, c, L_):
    terms = ["1@3", "#5#", "7@9", "#11#", "13@15", "?", "19@21"]
    cards(fr, t, c[0][0], terms, PX0 + 16, PY0 + 40, w=86, h=56, gap=6, cols=7, size=20, stagger=.1)
    if t >= c[2][0]:
        slots(fr, t, c[2][0], 3, PX0 + 40, PY0 + 150, w=64, h=64, gap=8, txt=["1", "@", "3"], labels=["1", "2", "3"], hi=(1,), hi_t=c[2][0] + 1)
        slots(fr, t, c[3][0], 3, PX0 + 330, PY0 + 150, w=64, h=64, gap=8, txt=["#", "5", "#"], labels=["?", "5", "?"])
    for i in range(7): text(fr, t, c[5][0] + .25 * i, (PX0 + 59 + i * 92, PY0 + 12), ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th"][i], 18, TURQ, "Bold", "ma")
    text(fr, t, c[5][0] + .3, (PX0 + 40, PY0 + 290), "@ or # : does it depend on the place?", 24, TURQ, "Bold")
    amber(fr, t, c[1][0], "Each term is a group, not one number")

def a_q4(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q4", (PX0 + 16, PY0 + 16, PX1 - 16, PY0 + 220))
    for i, (fx, n) in enumerate(((.05, 1), (.19, 3), (.42, 6), (.75, 10))): text(fr, t, c[2][0] + .6 * i, (P(fx, 1.0)[0], P(fx, 1.0)[1] + 18), str(n), 30, TURQ, "Bold", "ma")
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 300), "Add each time: +?", 26, WHITE, "Bold")
    slots(fr, t, c[4][0], 4, PX0 + 330, PY0 + 290, w=60, h=50, gap=10, txt=["?", "?", "?", "?"])
    tagline(fr, t, c[4][0] + .6, (PX0 + 330, PY0 + 355), "more than 20?", 20, MINT)

def a_q5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q5_main", (PX0 + 10, PY0 + 16, PX1 - 10, PY0 + 190))
    for i, fx in enumerate((.04, .25, .46, .67)): fring(fr, t, c[1][0] + .6 * i, P, (fx, .04, fx + .085, .47), c[3][0])
    text(fr, t, c[1][0] + .4, (PX0 + 40, PY0 + 210), "top-left:   1   2   3   4", 26, TURQ, "Bold")
    for k, s_ in enumerate(("top-right:", "bottom-left:", "bottom-right:")): text(fr, t, c[2][0] + .5 * k, (PX0 + 40, PY0 + 250 + 36 * k), s_ + "   ?   ?   ?   ?", 24, WHITE, "Medium")
    text(fr, t, c[4][0], (PX0 + 40, PY0 + 370), "Do the grey squares move?", 24, TURQ, "Bold")

def a_q6(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q6_main", (PX0 + 16, PY0 + 16, PX0 + 420, PY0 + 230))
    fring(fr, t, c[1][0], P, (.02, .08, .82, .34), c[2][0] + 1.5)
    fring(fr, t, c[1][0] + 1.2, P, (.02, .64, .82, .9), c[2][0] + 1.5)
    fring(fr, t, c[1][0] + 2.4, P, (.02, .36, .82, .62), c[2][0] + 1.5)
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 255), "top:      3   6   9   12   15    gaps: ?", 22, WHITE, "Bold")
    text(fr, t, c[2][0] + .8, (PX0 + 40, PY0 + 292), "bottom:  4   5   7   10   14    gaps: ?", 22, WHITE, "Bold")
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (.02, .08, .18, .9))
        text(fr, t, c[3][0] + .4, (PX0 + 440, PY0 + 90), "7 from", 24, TURQ, "Bold"); text(fr, t, c[3][0] + .4, (PX0 + 440, PY0 + 124), "3 and 4: ?", 24, TURQ, "Bold")

def a_q7(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q7", (PX0 + 10, PY0 + 10, PX1 - 10, PY0 + 170))
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0]); x0, y0 = PX0 + 40, PY0 + 190
        heads = ["term", "1", "2", "3", "4", "5", "…", "?"]
        rowsv = [["hexagons", "1", "4", "9", "16", "25", "…", "144"], ["diamonds", "?", "?", "?", "?", "?", "…", "?"]]
        for j, h in enumerate(heads): d.text((x0 + 130 + j * 62 if j else x0, y0), h, font=F("Bold", 20), fill=TURQ + (int(255 * u),))
        for r, row in enumerate(rowsv):
            for j, v in enumerate(row):
                if t >= c[2][0] + .3 * j: d.text((x0 + 130 + j * 62 if j else x0, y0 + 40 + r * 40), v, font=F("Bold" if j else "Medium", 22), fill=WHITE + (255,))
        comp(fr, lay, u)
    text(fr, t, c[4][0], (PX0 + 40, PY0 + 300), "hexagons: n by n.  diamonds: ? by ?", 24, TURQ, "Bold")
    amber(fr, t, c[1][0], "Hexagons and diamonds: different rules")

def a_q8(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 50), "P", 32, TURQ, "Bold"); series(fr, t, c[0][0], [18, 22, 24, 27, 30], PX0 + 80, PY0 + 40, w=80, h=60, gap=16, size=28)
    text(fr, t, c[0][0] + .3, (PX0 + 30, PY0 + 230), "Q", 32, TURQ, "Bold"); series(fr, t, c[0][0] + .3, [21, 24, 27, 31, 36], PX0 + 80, PY0 + 220, w=80, h=60, gap=16, size=28, col=(120, 190, 235))
    gaps(fr, t, c[1][0], ["+?", "+?", "+?", "+?"], PX0 + 80, PY0 + 110, w=80, gap=16, stagger=.4)
    for i in range(5):
        t0 = c[3][0] + .6 * i
        if t0 < c[5][0]: ring(fr, (PX0 + 80 + i * 96, PY0 + 220, PX0 + 160 + i * 96, PY0 + 280), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)
    text(fr, t, c[3][0], (PX0 + 30, PY0 + 320), "Fills P's gap? Q still a pattern?", 24, WHITE, "Bold")

def a_q9(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q9", (PX0 + 10, PY0 + 10, PX1 - 10, PY0 + 200))
    lay_t = c[1][0]
    if t >= lay_t:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, lay_t); x0, y0 = PX0 + 40, PY0 + 230
        for j, h in enumerate(("term", "1", "2", "3", "…", "91")): d.text((x0 + j * 80, y0), h, font=F("Bold", 22), fill=TURQ + (int(255 * u),))
        for j, h in enumerate(("circles", "4", "6", "8", "…", "?")):
            if t >= lay_t + .4 * j: d.text((x0 + j * 80, y0 + 40), h, font=F("Bold" if j else "Medium", 24), fill=WHITE + (255,))
        comp(fr, lay, u)
    for i, (a, b) in enumerate(((.0, .18), (.24, .54), (.59, 1.0))): fring(fr, t, c[2][0] + .7 * i, P, (a, .0, b, .75), c[3][0])
    text(fr, t, c[2][0] + .5, (PX0 + 40, PY0 + 320), "columns:  2,  3,  4 …", 24, WHITE, "Bold")
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 360), "term n: ?", 26, TURQ, "Bold")

def a_q10(fr, t, c, L_):
    u = appear(t, c[2][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); s = 34; cx = PX0 + 200
        for lvl, n in enumerate((1, 3)):
            if t < c[2][0] + 1.2 * lvl: continue
            y = PY0 + 60 + lvl * s
            for k in range(n):
                x = cx - n * s / 2 + k * s; d.rectangle((x, y, x + s - 3, y + s - 3), fill=MINT + (255,), outline=NAVY + (255,), width=2)
        d.text((cx, PY0 + 150), "+2 cubes each level", font=F("Bold", 22), fill=TURQ, anchor="ma")
        comp(fr, lay, u)
    text(fr, t, c[3][0], (PX0 + 380, PY0 + 50), "top level:", 24, WHITE, "Bold"); text(fr, t, c[3][0] + .3, (PX0 + 380, PY0 + 84), "big or small?", 24, TURQ, "Bold")
    if t >= c[4][0]:
        text(fr, t, c[4][0], (PX0 + 40, PY0 + 220), "running total:", 24, WHITE, "Bold")
        slots(fr, t, c[4][0] + .3, 4, PX0 + 230, PY0 + 210, w=70, h=50, gap=10, txt=["1", "?", "?", "?"])
        text(fr, t, c[4][0] + .8, (PX0 + 40, PY0 + 290), "stop before you pass 30", 24, TURQ, "Bold")
    amber(fr, t, c[1][0], "At most 30 cubes")

def a_spot(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "ts_main", (PX0 + 10, PY0 + 10, PX1 - 10, PY0 + 280))
    text(fr, t, c[1][0], (PX0 + 30, PY0 + 300), "1 shot in each box", 22, WHITE, "Bold")
    text(fr, t, c[1][0] + 1.5, (PX0 + 30, PY0 + 334), "same item in the box next to it: removed too", 22, WHITE, "Medium")
    for i, fb in enumerate(((.03, .1, .16, .4), (.5, .1, .63, .4), (.83, .45, .96, .75))): fring(fr, t, c[3][0] + .4 * i, P, fb, c[5][0] + 1)
    for i, fb in enumerate(((.03, .08, .32, .76), (.36, .08, .65, .76), (.69, .08, .98, .76))):
        t0 = c[5][0] + 1.0 * i
        if t0 < c[6][0]: fring(fr, t, t0, P, fb, t0 + .9)
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 380), "items removed: ?", 24, TURQ, "Bold")

def a_p1(fr, t, c, L_):
    u = appear(t, c[1][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); x = PX0 + 30; y = PY0 + 40
        for g in (1, 2, 3):
            if t < c[1][0] + .8 * (g - 1): break
            d.rounded_rectangle((x, y, x + 34, y + 34), 6, fill=TURQ + (255,)); d.text((x + 17, y + 17), "C", font=F("Bold", 20), fill=INK, anchor="mm"); x0 = x; x += 38
            for k in range(g):
                d.ellipse((x, y + 4, x + 26, y + 30), fill=(120, 190, 235, 255)); x += 30
            d.text(((x0 + x) / 2, y + 44), f"{g + 1}", font=F("Bold", 22), fill=WHITE, anchor="ma"); x += 18
        d.text((x, y + 6), "…", font=F("Bold", 30), fill=WHITE)
        comp(fr, lay, u)
    text(fr, t, c[2][0], (PX0 + 30, PY0 + 130), "vehicles in each group", 20, TURQ, "Medium")
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u2 = appear(t, c[3][0]); x0, x1, y = PX0 + 30, PX1 - 30, PY0 + 230
        d.line((x0, y, x1, y), fill=WHITE + (int(255 * u2),), width=4)
        mid = x0 + (x1 - x0) * 18 / 36
        d.line((mid, y - 24, mid, y + 24), fill=TURQ + (int(255 * u2),), width=4)
        for v, xx in ((1, x0), (18, mid - 20), (19, mid + 20), (36, x1)): d.text((xx, y + 34), str(v), font=F("Bold", 20), fill=WHITE, anchor="ma")
        d.text(((mid + x1) / 2, y - 50), "second half", font=F("Bold", 22), fill=TURQ, anchor="ma")
        comp(fr, lay, 1)
    text(fr, t, c[5][0], (PX0 + 30, PY0 + 330), "scooters in 19 to 36: ?", 26, TURQ, "Bold")

def a_p2(fr, t, c, L_):
    series(fr, t, c[0][0], [15, 16, 22, 29, 45, 70], PX0 + 40, PY0 + 50, w=80, h=60, gap=16, size=28)
    gaps(fr, t, c[1][0], ["1", "6", "7", "16", "25"], PX0 + 40, PY0 + 122, w=80, gap=16, stagger=.5)
    tagline(fr, t, c[2][0] + .5, (PX0 + 40, PY0 + 200), "a family of numbers you know?", 22)

def a_p3(fr, t, c, L_):
    vals = [8, 6, 24, 7, 3, 21, 5, 4, 20, "?", 9, 18]
    series(fr, t, c[0][0], vals, PX0 + 14, PY0 + 40, w=46, h=50, gap=7, size=22)
    if t >= c[1][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0])
        for g in range(4):
            x0 = PX0 + 14 + g * 3 * 53; d.line(((x0, PY0 + 100), (x0, PY0 + 112), (x0 + 3 * 53 - 7, PY0 + 112), (x0 + 3 * 53 - 7, PY0 + 100)), fill=TURQ + (int(255 * u),), width=4)
        comp(fr, lay, 1)
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 160), "8 and 6 give 24: how?", 26, WHITE, "Bold")
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 210), "smallest number both divide?", 24, TURQ, "Bold")
    text(fr, t, c[4][0], (PX0 + 40, PY0 + 270), "? and 9 give 18", 26, WHITE, "Bold")

def a_p4(fr, t, c, L_):
    series(fr, t, c[0][0], [1, 3, 6, 10, 15, "?", 28, 36], PX0 + 20, PY0 + 50, w=68, h=60, gap=12, size=28)
    gaps(fr, t, c[1][0], ["2", "3", "4", "5", "?"], PX0 + 20, PY0 + 122, w=68, gap=12, stagger=.6)
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 210), "How do the gaps grow?", 26, TURQ, "Bold")

def a_p5(fr, t, c, L_):
    sets = ["3 (58) 7", "1 (10) 3", "2 (20) 4", "5 (51) 6", "8 (145) 9"]
    cards(fr, t, c[0][0], sets, PX0 + 30, PY0 + 40, w=190, h=56, gap=14, cols=3, size=26)
    if t >= c[1][0]:
        tagline(fr, t, c[1][0] + .5, (PX0 + 30, PY0 + 200), "3 squared?", 22, MINT); tagline(fr, t, c[1][0] + .9, (PX0 + 200, PY0 + 200), "7 squared?", 22, MINT)
        text(fr, t, c[1][0] + 1.3, (PX0 + 370, PY0 + 204), "give 58?", 26, TURQ, "Bold")
    for i in range(5):
        t0 = c[2][0] + .6 * i; x = PX0 + 30 + (i % 3) * 204; y = PY0 + 40 + (i // 3) * 70
        ring(fr, (x, y, x + 190, y + 56), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)

def a_p6(fr, t, c, L_):
    series(fr, t, c[0][0], [25, 36, 49, 81, 121, 169, 225], PX0 + 20, PY0 + 40, w=80, h=56, gap=10, size=24)
    if t >= c[1][0]:
        for i, (r_, sq) in enumerate(((2, 4), (3, 9), (4, 16), (5, 25), (6, 36), (7, 49))):
            text(fr, t, c[1][0] + .4 * i, (PX0 + 60 + i * 100, PY0 + 150), str(sq), 26, WHITE, "Bold", "ma")
            text(fr, t, c[1][0] + .4 * i, (PX0 + 60 + i * 100, PY0 + 188), f"{r_} × {r_}", 20, DIM, "Medium", "ma")
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 260), "squares of odd numbers?", 24, TURQ, "Bold")

def a_p7(fr, t, c, L_):
    u = appear(t, c[1][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); x0, y0 = PX0 + 30, PY0 + 50
        rowsv = [("place", ["1", "2", "3", "4", "5", "6", "7"]), ("term", ["0", "6", "24", "60", "120", "210", "?"])]
        if t >= c[2][0]: rowsv.append(("cube", ["1", "8", "27", "…", "", "", ""]))
        if t >= c[3][0]: rowsv.append(("how far?", ["?", "?", "?", "?", "?", "?", "?"]))
        for r, (lab, vals) in enumerate(rowsv):
            d.text((x0, y0 + r * 60), lab, font=F("Bold", 22), fill=TURQ)
            for j, v in enumerate(vals): d.text((x0 + 150 + j * 66, y0 + r * 60), v, font=F("Bold", 24), fill=WHITE, anchor="ma")
        comp(fr, lay, u)

def a_p8(fr, t, c, L_):
    vals = [1, 5, 5, 9, 7, 11, 11, 15, 12, 17]
    if t < c[1][0] + .5:
        series(fr, t, c[0][0], vals, PX0 + 16, PY0 + 40, w=56, h=56, gap=7, size=24)
    else:
        u = appear(t, c[1][0] + .5); lay = layer(); d = ImageDraw.Draw(lay)
        for i, v in enumerate(vals):
            up = i % 2 == 1; x = PX0 + 16 + i * 63; y = PY0 + 40 + (0 if up else 120) * u
            d.rounded_rectangle((x, y, x + 56, y + 56), 12, fill=((120, 190, 235) if up else MINT) + (255,)); d.text((x + 28, y + 28), str(v), font=F("Bold", 24), fill=INK, anchor="mm")
        comp(fr, lay, 1)
        text(fr, t, c[2][0], (PX0 + 30, PY0 + 250), "each series: +?, then +? …", 24, TURQ, "Bold")

def a_p9(fr, t, c, L_):
    vals = [2, 6, 12, 20, "?", 42, 56, 72, 90]
    series(fr, t, c[0][0], vals, PX0 + 16, PY0 + 40, w=62, h=56, gap=8, size=24)
    for i, s_ in enumerate(("1×2", "2×3", "3×4", "4×5", "?×?")): text(fr, t, c[1][0] + .5 * i, (PX0 + 47 + i * 70, PY0 + 110), s_, 18, TURQ, "Bold", "ma")
    for i in (3, 5): ring(fr, (PX0 + 16 + i * 70, PY0 + 40, PX0 + 78 + i * 70, PY0 + 96), t, c[2][0], TURQ, r=8)

def a_p10(fr, t, c, L_):
    series(fr, t, c[0][0], [7, 28, 63, 124, 215, 342, 511], PX0 + 20, PY0 + 40, w=80, h=56, gap=10, size=24)
    for i, v in enumerate((8, 27, 64, 125, 216, 343, 512)):
        if i < 5: text(fr, t, c[1][0] + .4 * i, (PX0 + 60 + i * 90, PY0 + 150), str(v), 26, WHITE, "Bold", "ma")
    if t >= c[2][0]:
        text(fr, t, c[2][0], (PX0 + 40, PY0 + 210), "7 and 8: how far?", 24, TURQ, "Bold")
        text(fr, t, c[2][0] + .5, (PX0 + 40, PY0 + 250), "the others: ?", 24, WHITE, "Bold")
# ---------------- other scenes ----------------
def sc_open(fr, t, D, c):
    show(fr, "cover", 110, 200, 420, appear(t, .1, 1.0), lift=appear(t, .1, 1.0))
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "ATUL SIR'S GUIDED LECTURE · CBSE CLASS 6 · CT":
        d.text((x, 200), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 240), "Chapter 1", font=F("Bold", 64), fill=WHITE); d.text((600, 320), "Patterns in Mathematics", font=F("Bold", 64), fill=TURQ)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 470
    rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
    if t < c[2][0] - .2:
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this lesson.", font=F("Medium", 30), fill=WHITE)
    else:
        d.text((bx + 30, by + 30), "Number series,", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 74), "and growing shapes.", font=F("Medium", 30), fill=WHITE)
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
    if t >= c[1][0] + .8:   # card 1: 2, 5, 8, 11 as tiles with +3 under each gap
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0] + .8)
        for i, v in enumerate((2, 5, 8, 11)):
            x = 560 + i * 220; d.rounded_rectangle((x, 700, x + 160, 840), 18, fill=MINT + (int(255 * u),))
            d.text((x + 80, 770), str(v), font=F("Bold", 80), fill=INK + (int(255 * u),), anchor="mm")
            if i < 3 and t >= c[1][0] + 1.6 + .5 * i: d.text((x + 190, 880), "+3", font=F("Bold", 44), fill=TURQ + (255,), anchor="mm")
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
    d.text((W / 2, 560), "Class 6 · Chapter 1 · Patterns in Mathematics", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 1.8, .5)))
    comp(fr, ENDC.copy(), appear(t, 1.8, .6))

DRAW = dict(open=sc_open, need=sc_need, routine=sc_routine, pintro=sc_pintro, dyna=sc_dyna, bye=sc_bye, end=sc_end)
QT = {"q1": ("How many ", "nines?"), "q2": ("The incorrect ", "term"), "q3": ("Numbers behind ", "symbols"),
      "q4": ("The block ", "staircase"), "q5": ("The four ", "corners"), "q6": ("Three series ", "in one"),
      "q7": ("Hexagons ", "and diamonds"), "q8": ("A swap between ", "two sets"), "q9": ("Circles in ", "term 91"),
      "q10": ("The tallest ", "pyramid"), "spot": ("The Thinking Spot: ", "three shots"),
      "p1": ("Cars and ", "scooters"), "p2": ("A wrong ", "term"), "p3": ("Groups ", "of three"),
      "p4": ("The missing ", "number"), "p5": ("The set that ", "does not match"), "p6": ("The square that ", "does not belong"),
      "p7": ("The next ", "term"), "p8": ("Two series ", "in one"), "p9": ("Products of ", "neighbours"),
      "p10": ("Close to ", "the cubes")}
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
