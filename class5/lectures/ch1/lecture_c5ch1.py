"""Atul Sir's guided lecture · CBSE Class 5 Computational Thinking · Chapter 1: We the Travellers – I (v1).
Script: Class5_CT_Ch1_Lecture_v1_script.md (v1, approved 30 Nov 2026); the narration lines, tags and pauses are read
straight from that file, so the video always follows the approved script. Question blocks and Dyna boxes are sliced from
Class 5 ThinkBook v3 (pages/p-NN.png, 150 dpi); each question also has its own animation panel. Nothing shows or says an answer:
every animation stops one step short. Renderer, voice and music: lecture_q1.py / lecture_ex12.py / music.py (IGCSE lectures)."""
import os, sys, re, math, json, asyncio
MY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, MY); os.chdir(MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "Class5_CT_Ch1_Lecture_v1.mp4"
SCRIPT = os.path.join(MY, "Class5_CT_Ch1_Lecture_v1_script.md")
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
QPOS = {"q1": (12, 626, 861, 1068), "q2": (12, 1123, 1414, 1621), "q3": (13, 179, 697, 924), "q4": (13, 978, 1105, 1310),
        "q5": (14, 179, 600, 812), "q6": (14, 867, 1180, 1381), "q7": (15, 179, 411, 637), "q8": (15, 692, 845, 1073),
        "q9": (15, 1128, 1281, 1509), "q10": (16, 179, 305, 517), "spot": (16, 582, 1087, 1315),
        "p1": (17, 470, 567, 795), "p2": (17, 842, 939, 1142), "p3": (17, 1190, 1287, 1485), "p4": (18, 179, 276, 479),
        "p5": (18, 526, 681, 893), "p6": (18, 940, 1095, 1296), "p7": (19, 179, 305, 502), "p8": (19, 550, 922, 1149),
        "p9": (20, 179, 415, 643), "p10": (20, 692, 931, 1134)}
YT = {"q1": 1044, "q2": 1597, "q3": 900, "q4": 1286, "q5": 788, "q6": 1356, "q7": 614, "q8": 1050, "q9": 1484, "q10": 492,
      "spot": 1291, "p1": 770, "p2": 1117, "p3": 1461, "p4": 455, "p5": 869, "p6": 1272, "p7": 478, "p8": 1125, "p9": 619, "p10": 1109}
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
         "routine": (11, (90, 170, 1200, 390)), "strip": (12, (90, 520, 1200, 612)), "dyna1": (12, (180, 835, 1185, 1078)),
         "qrcard": (16, (975, 1376, 1145, 1560))}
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

# ---------------- the animation panels (Class 5 Chapter 1) ----------------
FIGDIR = "/home/claude/c5w/class5/assets/ch1/"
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

def a_q1(fr, t, c, L_):
    slots(fr, t, c[0][0], 5, PX0 + 40, PY0 + 30, w=100, h=60, txt=["odd", "odd", "odd", "odd", "even"], hi=(4,), hi_t=c[1][0])
    claims = ["a) lies between 11111 and 99999", "b) CAN be a multiple of 100", "c) largest one: digit sum is 44", "d) digit sum NOT divisible by 2"]
    for i, s_ in enumerate(claims): text(fr, t, c[2][0] + .4 * i, (PX0 + 40, PY0 + 120 + i * 44), s_, 24, WHITE, "Medium")
    for i in range(4):
        t0 = c[4][0] + 1.2 * i
        if t0 < c[5][0]: ring(fr, (PX0 + 30, PY0 + 116 + i * 44, PX1 - 30, PY0 + 154 + i * 44), t, t0, TURQ, a=1 - appear(t, t0 + 1.1, .2), r=8)
    text(fr, t, c[4][0], (PX0 + 40, PY0 + 305), "Can I build a number that breaks it?", 24, TURQ, "Bold")
    amber(fr, t, c[5][0], "One example can break a claim")

def a_q2(fr, t, c, L_):
    slots(fr, t, c[0][0], 5, PX0 + 40, PY0 + 30, labels=["1st", "2nd", "3rd", "4th", "5th"])
    numstrip(fr, t, c[2][0], list(range(1, 10)), PX0 + 40, PY0 + 150, crosses=[(k, c[3][0] + .2 * (k - 4)) for k in range(4, 10)], size=48)
    if t >= c[4][0]: cards(fr, t, c[4][0], ["Statement 1", "Statement 2"], PX0 + 40, PY0 + 220, w=200, h=46, cols=2, size=22)
    tagline(fr, t, c[5][0] + .5, (PX0 + 40, PY0 + 280), "1st: smallest?", 20, MINT)
    tagline(fr, t, c[5][0] + 1.2, (PX0 + 230, PY0 + 280), "2nd < 3rd?", 20, MINT)
    text(fr, t, c[6][0], (PX0 + 40, PY0 + 330), "Only one password fits?", 26, TURQ, "Bold")
    amber(fr, t, c[1][0], "Sufficient: enough for one password")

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
def a_q3(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 40, PY0 + 30), "Row 1", 22, TURQ, "Bold")
    text(fr, t, c[1][0], (PX0 + 40, PY0 + 75), "number", 22, WHITE); digits_row(fr, t, c[0][0], "83275", PX0 + 170, PY0 + 60)
    text(fr, t, c[1][0], (PX0 + 40, PY0 + 165), "boxes", 22, WHITE); digits_row(fr, t, c[0][0] + .3, "23578", PX0 + 170, PY0 + 150, black=(1, 3))
    tagline(fr, t, c[2][0], (PX0 + 520, PY0 + 160), "order?", 22)
    for i in range(5):
        t0 = c[4][0] + .7 * i
        if t0 < c[5][0]:
            a_ = 1 - appear(t, t0 + .65, .15)
            ring(fr, (PX0 + 170 + i * 66, PY0 + 60, PX0 + 228 + i * 66, PY0 + 118), t, t0, TURQ, a=a_, r=6)
            ring(fr, (PX0 + 170 + i * 66, PY0 + 150, PX0 + 228 + i * 66, PY0 + 208), t, t0, TURQ, a=a_, r=6)
    text(fr, t, c[5][0], (PX0 + 40, PY0 + 270), "82154 :", 34, WHITE, "Bold")
    digits_row(fr, t, c[5][0], "     ", PX0 + 260, PY0 + 262, size=52)

def a_q4(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 40, PY0 + 30), "5 different digits · sum = 10", 26, TURQ, "Bold")
    u = appear(t, c[1][0]); lay = layer(); d = ImageDraw.Draw(lay)
    for i in range(5):
        big = (i == 0) and u > 0; bx = PX0 + 40 + i * 100; hh = 80 + (60 * u if big else 0)
        d.rounded_rectangle((bx, PY0 + 220 - hh, bx + 80, PY0 + 220), 12, fill=(TURQ if big else MINT) + (255,), outline=NAVY + (255,), width=2)
        if u > 0: d.text((bx + 40, PY0 + 232), "big" if i == 0 else "small", font=F("Bold", 20), fill=WHITE + (int(255 * u),), anchor="ma")
    comp(fr, lay, appear(t, c[0][0]))
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for k in range(10):
            bx = PX0 + 40 + k * 56; on = k < 4 and t >= c[3][0] + .5 + .5 * k
            d.rounded_rectangle((bx, PY0 + 290, bx + 48, PY0 + 338), 8, fill=(TURQ if on else CARD) + (255,), outline=DIM + (255,), width=2)
            d.text((bx + 24, PY0 + 314), str(k), font=F("Bold", 24), fill=INK if on else WHITE, anchor="mm")
        comp(fr, lay, appear(t, c[3][0]))
    amber(fr, t, c[4][0], "All the digits must be different")

def a_q5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q5", (PX0 + 16, PY0 + 16, PX0 + 300, PY0 + 240))
    text(fr, t, c[1][0], (PX0 + 320, PY0 + 40), "5-sided figures:", 22, TURQ, "Bold")
    text(fr, t, c[1][0] + .6, (PX0 + 320, PY0 + 72), "7  9  4  2  3  8", 28, WHITE, "Bold")
    text(fr, t, c[1][0] + 1.2, (PX0 + 320, PY0 + 125), "circles:", 22, TURQ, "Bold")
    text(fr, t, c[1][0] + 1.8, (PX0 + 320, PY0 + 157), "1  0  5  6", 28, WHITE, "Bold")
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 262), "largest 5-digit:", 22, TURQ, "Bold"); slots(fr, t, c[3][0], 5, PX0 + 260, PY0 + 252, w=50, h=50, gap=8)
    text(fr, t, c[4][0], (PX0 + 40, PY0 + 332), "smallest 3-digit:", 22, TURQ, "Bold"); slots(fr, t, c[4][0], 3, PX0 + 260, PY0 + 322, w=50, h=50, gap=8)
    tagline(fr, t, c[4][0] + .6, (PX0 + 450, PY0 + 330), "not 0 first", 20, MINT)

def a_q6(fr, t, c, L_):
    top, bot = "58249", "73906"; xs = [PX0 + 110 + i * 110 for i in range(5)]; y0, y1 = PY0 + 70, PY0 + 230
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        d.line((PX0 + 60, (y0 + y1) / 2, PX0 + 600, (y0 + y1) / 2), fill=WHITE + (255,), width=4)
        for i, x in enumerate(xs):
            d.line((x, y0, x, y1), fill=WHITE + (255,), width=4); d.ellipse((x - 9, (y0 + y1) / 2 - 9, x + 9, (y0 + y1) / 2 + 9), fill=WHITE + (255,))
            d.text((x, y0 - 30), top[i], font=F("Bold", 36), fill=WHITE, anchor="mm"); d.text((x, y1 + 30), bot[i], font=F("Bold", 36), fill=WHITE, anchor="mm")
        comp(fr, lay, u)
    ring(fr, (xs[4] - 35, y0 - 60, xs[4] + 35, y1 + 60), t, c[1][0], TURQ, a=1 - appear(t, c[3][0], .3), r=10)
    if t >= c[2][0]:
        text(fr, t, c[2][0], (xs[4] + 30, y0 - 60), "?", 30, AMBER, "Bold"); text(fr, t, c[2][0], (xs[4] + 30, y1 + 10), "?", 30, AMBER, "Bold")
        text(fr, t, c[2][0], (PX0 + 40, PY0 + 320), "Units digit: must be even", 24, TURQ, "Bold")
    for i in range(4):
        t0 = c[3][0] + .8 * i
        ring(fr, (xs[i] - 35, y0 - 60, xs[i] + 35, y1 + 60), t, t0, TURQ, a=1 - appear(t, t0 + .75, .15), r=10)
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 360), "Each line: the bigger end?", 24, WHITE, "Bold")

def a_q7(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 40, PY0 + 30), "Left", 20, DIM); cards(fr, t, c[0][0], list("07365"), PX0 + 110, PY0 + 20, w=70, h=70, gap=12, cols=5, size=40, stagger=.1)
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 120), "second largest:", 22, TURQ, "Bold"); slots(fr, t, c[3][0], 5, PX0 + 110, PY0 + 150, w=70, h=70, gap=12)
    if t >= c[5][0]:   # a generic swap and a loop of three (not the question's digits)
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0])
        for i, ch in enumerate("AB"):
            bx = PX0 + 60 + i * 110; d.rounded_rectangle((bx, PY0 + 262, bx + 70, PY0 + 326), 10, fill=MINT + (int(255 * u),)); d.text((bx + 35, PY0 + 294), ch, font=F("Bold", 34), fill=INK, anchor="mm")
        d.arc((PX0 + 95, PY0 + 232, PX0 + 205, PY0 + 282), 190, 350, fill=TURQ + (255,), width=5)
        d.text((PX0 + 150, PY0 + 334), "1 swap fixes 2", font=F("Bold", 20), fill=TURQ, anchor="ma")
        comp(fr, lay, u)
    if t >= c[6][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[6][0]); cx, cy = PX0 + 470, PY0 + 290
        pts = [(cx, cy - 50), (cx + 60, cy + 35), (cx - 60, cy + 35)]
        for k, (p, ch) in enumerate(zip(pts, "XYZ")):
            q = pts[(k + 1) % 3]; d.line((p, q), fill=TURQ + (255,), width=4)
            d.ellipse((p[0] - 26, p[1] - 26, p[0] + 26, p[1] + 26), fill=MINT + (255,)); d.text(p, ch, font=F("Bold", 26), fill=INK, anchor="mm")
        d.text((cx + 90, cy - 20), "a loop", font=F("Bold", 20), fill=TURQ); comp(fr, lay, u)
    amber(fr, t, c[2][0], "A swap may join digits far apart")

def a_q8(fr, t, c, L_):
    cols = [(0, 207, 180), (0, 127, 163), (242, 163, 58), (214, 247, 243), (120, 190, 235), (232, 90, 80), (255, 222, 0)]
    u = appear(t, c[1][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i in range(7):
            x = PX0 + 60 + i * 80; d.ellipse((x - 26, PY0 + 40, x + 26, PY0 + 92), fill=cols[i] + (255,)); d.text((x, PY0 + 66), "★", font=DJ(26), fill=INK, anchor="mm")
        for r, nm in enumerate("YZ"):
            y = PY0 + 140 + r * 100; d.text((PX0 + 40, y + 22), nm, font=F("Bold", 34), fill=WHITE)
            for k in range(5):
                bx = PX0 + 100 + k * 90; d.rounded_rectangle((bx, y, bx + 74, y + 74), 12, outline=WHITE + (255,), width=3)
        comp(fr, lay, u)
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        fills = [(0, i) for i in range(5)] + [(1, 0), (1, 1)]
        for j, (r, k) in enumerate(fills):
            tt = c[2][0] + .35 * j
            if t >= tt:
                bx = PX0 + 100 + k * 90; y = PY0 + 140 + r * 100; col = cols[j % 7]
                d.ellipse((bx + 11, y + 11, bx + 63, y + 63), fill=col + (int(255 * appear(t, tt)),))
        comp(fr, lay, 1)
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 360), "5 + 5 = 10 slots", 28, TURQ, "Bold")
    text(fr, t, c[4][0], (PX0 + 340, PY0 + 360), "7 stickers", 28, WHITE, "Bold")

def a_q9(fr, t, c, L_):
    x0, y0, w, g = PX0 + 60, PY0 + 140, 90, 22
    slots(fr, t, c[1][0], 5, x0, y0, w=w, h=w, gap=g, labels=["1st", "2nd", "3rd", "4th", "5th"], lab_size=20, hi=(2,), hi_t=c[3][0])
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0])
        X = lambda i: x0 + i * (w + g)
        d.line(((X(0), y0 - 20), (X(0), y0 - 40), (X(2) + w, y0 - 40), (X(2) + w, y0 - 20)), fill=TURQ + (int(255 * u),), width=4)
        d.line(((X(2), y0 + w + 50), (X(2), y0 + w + 70), (X(4) + w, y0 + w + 70), (X(4) + w, y0 + w + 50)), fill=OCEAN + (int(255 * u),), width=4)
        d.text((X(1) + w / 2, y0 - 80), "first three", font=F("Bold", 22), fill=TURQ, anchor="ma"); d.text((X(3) + w / 2, y0 + w + 80), "last three", font=F("Bold", 22), fill=(120, 190, 235), anchor="ma")
        comp(fr, lay, u)
    for k, s_ in enumerate(("1st = 3rd", "2nd = 4th", "3rd = 5th")): text(fr, t, c[4][0] + 1.0 * k, (PX0 + 40 + k * 190, PY0 + 400), s_, 24, WHITE, "Bold")

def a_q10(fr, t, c, L_):
    cards(fr, t, c[0][0], ["1", "5", "7"], PX0 + 40, PY0 + 24, w=70, h=70, cols=3, size=40)
    slots(fr, t, c[2][0], 5, PX0 + 40, PY0 + 140, w=86, h=86, gap=14, labels=["10 000s", "1000s", "100s", "10s", "1s"], lab_size=18)
    tagline(fr, t, c[2][0] + .8, (PX0 + 300, PY0 + 40), "7: biggest digit first", 22)
    tagline(fr, t, c[3][0], (PX0 + 40, PY0 + 270), "room for one 5", 20, MINT); tagline(fr, t, c[3][0] + .6, (PX0 + 260, PY0 + 270), "room for one 1", 20, MINT)
    text(fr, t, c[4][0], (PX0 + 40, PY0 + 330), "largest, then second largest: ?", 24, TURQ, "Bold")
    amber(fr, t, c[1][0], "Each digit is used at least once")

def a_spot(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "ts_main", (PX0 + 16, PY0 + 16, PX0 + 230, PY0 + 210))
    labs = ["top", "", "", "bottom"]
    for i in range(4):
        y = PY0 + 30 + i * 80
        u = appear(t, c[3][0] + .3 * i)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay)
            d.rounded_rectangle((PX0 + 270, y, PX0 + 470, y + 64), 12, fill=MINT + (int(255 * u),))
            d.text((PX0 + 370, y + 32), "Circle" if i == 3 else "?", font=F("Bold", 26), fill=INK, anchor="mm")
            if labs[i]: d.text((PX0 + 490, y + 20), labs[i], font=F("Medium", 20), fill=WHITE)
            comp(fr, lay, 1)
    cards(fr, t, c[1][0], ["P", "Q", "R", "S"], PX0 + 40, PY0 + 250, w=48, h=48, gap=10, cols=4, size=26, fill=(120, 190, 235))
    tagline(fr, t, c[5][0], (PX0 + 30, PY0 + 330), "R: exactly 2 above", 20, TURQ)
    tagline(fr, t, c[6][0], (PX0 + 30, PY0 + 385), "S just above P", 20, MINT)

def a_p1(fr, t, c, L_):
    cards(fr, t, c[0][0], ["2437", "2419", "5407", "1459"], PX0 + 40, PY0 + 40, w=135, h=70, cols=4, size=34)
    if t >= c[1][0]:
        text(fr, t, c[1][0] + .3, (PX0 + 40, PY0 + 150), "2 + 4 + 3 + 7 = ?", 30, TURQ, "Bold")
        for i in range(4): text(fr, t, c[1][0] + 1 + .3 * i, (PX0 + 107 + i * 149, PY0 + 210), "= ?", 26, WHITE, "Bold", "ma")
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 300), "What do three of them share?", 26, TURQ, "Bold")

def a_p2(fr, t, c, L_):
    nums = ["751", "734", "981", "853", "532"]
    cards(fr, t, c[0][0], nums, PX0 + 30, PY0 + 40, w=110, h=66, gap=12, cols=5, size=32)
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0]); x, y = PX0 + 40, PY0 + 160
        for i, ch in enumerate(("7", "?", "5", "1")):
            d.rounded_rectangle((x + i * 90, y, x + i * 90 + 70, y + 70), 10, fill=(MINT if ch != "?" else CARD) + (int(255 * u),))
            d.text((x + i * 90 + 35, y + 35), ch, font=F("Bold", 36), fill=INK if ch != "?" else AMBER, anchor="mm")
        d.text((x + 380, y + 20), "first digit and the other two?", font=F("Medium", 22), fill=WHITE + (int(255 * u),)); comp(fr, lay, 1)
    for i in range(5):
        t0 = c[3][0] + .6 * i
        ring(fr, (PX0 + 30 + i * 122, PY0 + 40, PX0 + 140 + i * 122, PY0 + 106), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)

def a_p3(fr, t, c, L_):
    nums = ["7654", "4567", "9876", "4321"]
    for i, n in enumerate(nums):
        y = PY0 + 30 + i * 95; t0 = c[0][0] + .2 * i
        cards(fr, t, t0, list(n), PX0 + 40, y, w=64, h=64, gap=40, cols=4, size=34, stagger=0)
        if t >= c[2][0] + .5 * i:
            lay = layer(); d = ImageDraw.Draw(lay)
            for k in range(3):
                xa = PX0 + 40 + 64 + k * 104 + 8; d.line((xa, y + 32, xa + 24, y + 32), fill=TURQ + (255,), width=4)
                d.polygon([(xa + 24, y + 24), (xa + 34, y + 32), (xa + 24, y + 40)], fill=TURQ + (255,))
            comp(fr, lay, appear(t, c[2][0] + .5 * i))
    text(fr, t, c[1][0], (PX0 + 470, PY0 + 60), "up or", 26, TURQ, "Bold"); text(fr, t, c[1][0], (PX0 + 470, PY0 + 95), "down?", 26, TURQ, "Bold")

def a_p4(fr, t, c, L_):
    pairs = ["147 : 741", "253 : 352", "518 : 816", "303 : 303", "419 : 914"]
    for i, s_ in enumerate(pairs): text(fr, t, c[0][0] + .2 * i, (PX0 + 60, PY0 + 30 + i * 70), s_, 36, WHITE, "Bold")
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", 36); u = appear(t, c[2][0])
        x0 = PX0 + 60; xa = [x0 + f.getlength("147 : 7"[:k]) + f.getlength("147 : 741"[k]) / 2 for k in range(9)]
        for k in range(3):
            p = (xa[k], PY0 + 78); q = (xa[6 + k], PY0 + 78)
            d.line((p, (p[0], p[1] + 14), (q[0], q[1] + 14), q), fill=TURQ + (int(255 * u),), width=3)
        comp(fr, lay, 1)
    for i in range(5):
        t0 = c[3][0] + .6 * i
        lay = layer(); d = ImageDraw.Draw(lay)
        if t >= t0: d.rounded_rectangle((PX0 + 360, PY0 + 34 + i * 70, PX0 + 396, PY0 + 70 + i * 70), 6, outline=TURQ + (255,), width=3); comp(fr, lay, appear(t, t0))

def a_p5(fr, t, c, L_):
    nums = ["745", "657", "825", "475", "692", "612", "735"]
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0]); hi = t >= c[2][0]
    for i, n in enumerate(nums):
        x = PX0 + 30 + i * 88
        d.rounded_rectangle((x, PY0 + 30, x + 78, PY0 + 90), 10, fill=MINT + (int(255 * u),))
        d.text((x + 39, PY0 + 60), n, font=F("Bold", 28), fill=INK + (int(255 * u),), anchor="mm")
        if hi: d.rounded_rectangle((x + 8, PY0 + 40, x + 28, PY0 + 80), 6, outline=TURQ + (255,), width=3)
    if u > 0: comp(fr, lay, 1)
    text(fr, t, c[1][0], (PX0 + 30, PY0 + 130), "smallest to largest", 24, TURQ, "Bold")
    slots(fr, t, c[1][0], 7, PX0 + 30, PY0 + 170, w=74, h=60, gap=14, hi=(3,), hi_t=c[3][0])
    text(fr, t, c[3][0], (PX0 + 30 + 3 * 88 + 37, PY0 + 248), "middle", 22, TURQ, "Bold", "ma")

P6S = "73295741364954652724167213"
def a_p6(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); cell = 44
    pos = lambda i: (PX0 + 30 + (i % 13) * cell, PY0 + 40 + (i // 13) * 80)
    for i, ch in enumerate(P6S):
        x, y = pos(i); d.rounded_rectangle((x, y, x + cell - 6, y + cell + 6), 8, fill=MINT + (int(255 * u),))
        d.text((x + (cell - 6) / 2, y + (cell + 6) / 2), ch, font=F("Bold", 26), fill=INK, anchor="mm")
    comp(fr, lay, 1)
    if t >= c[3][0]:    # the window rests on the 2nd digit (an odd digit) and asks about its two neighbours
        x, y = pos(0); ring(fr, (x - 2, y - 4, x + 3 * cell - 4, y + cell + 10), t, c[3][0], TURQ, r=8)
        for k in (0, 2):
            xx, yy = pos(k); text(fr, t, c[3][0] + .4, (xx + (cell - 6) / 2, yy - 24), "even?", 18, AMBER, "Bold", "mm")
    text(fr, t, c[1][0], (PX0 + 30, PY0 + 250), "odd digit with an even digit on both sides", 22, TURQ, "Bold")

def a_p7(fr, t, c, L_):
    terms = ["1236", "2346", "3456", "4566", "5686"]
    for i, s_ in enumerate(terms):
        y = PY0 + 30 + i * 74; u = appear(t, c[0][0] + .2 * i)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        for k, ch in enumerate(s_):
            x = PX0 + 60 + k * 66 + (14 if k == 3 else 0); g = (i == 0 and t >= c[1][0])
            f = (TURQ if k < 3 else (120, 190, 235)) if g else MINT
            d.rounded_rectangle((x, y, x + 56, y + 56), 8, fill=f + (int(255 * u),)); d.text((x + 28, y + 28), ch, font=F("Bold", 30), fill=INK, anchor="mm")
        comp(fr, lay, 1)
    for i in range(5):
        t0 = c[2][0] + .6 * i
        if t >= t0:
            lay = layer(); d = ImageDraw.Draw(lay); d.rounded_rectangle((PX0 + 360, PY0 + 40 + i * 74, PX0 + 396, PY0 + 76 + i * 74), 6, outline=TURQ + (255,), width=3); comp(fr, lay, appear(t, t0))
    lines_(fr, t, c[1][0], (PX0 + 430, PY0 + 60), ["first three?", "last digit?"], 24, TURQ, "Bold", 40)

MULT5 = ["      9 b c", "      3 5 d", "    -------", "    3 a 4 b", "  4 a 3 5", "2 9 6 1", "-----------", "3 4 a 3 9 b"]
def a_p8(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); f = DJ(30)
        for i, s_ in enumerate(MULT5):
            col = TURQ if (i == 5 and t >= c[1][0]) else WHITE
            d.text((PX0 + 40, PY0 + 24 + i * 40), s_, font=f, fill=col + (int(255 * u),))
        comp(fr, lay, 1)
    if t >= c[2][0]:
        f = DJ(30); x3 = PX0 + 40 + f.getlength("      ") + f.getlength("3") / 2
        ring(fr, (x3 - 20, PY0 + 60, x3 + 20, PY0 + 104), t, c[2][0], AMBER, r=6)
    text(fr, t, c[3][0], (PX0 + 330, PY0 + 60), "9 b c × 3 = 2961", 30, TURQ, "Bold")
    slots(fr, t, c[4][0], 3, PX0 + 330, PY0 + 130, w=70, h=70, txt=["9", None, None], labels=["9", "b", "c"])

def a_p9(fr, t, c, L_):
    n = 18; xs = [PX0 + 40 + i * 33 for i in range(n)]; y = PY0 + 120; u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, x in enumerate(xs):
            col = TURQ if i == 6 else ((120, 190, 235) if i == 12 else MINT)
            d.ellipse((x, y, x + 24, y + 24), fill=col + (int(255 * u),)); d.rectangle((x + 6, y + 26, x + 18, y + 60), fill=col + (int(255 * u),))
        d.text((xs[6] + 12, y - 40), "Deepak: 7th from left", font=F("Bold", 18), fill=TURQ, anchor="mm")
        d.text((xs[12] + 12, y + 90), "Madhu: 12th from right", font=F("Bold", 18), fill=(120, 190, 235), anchor="mm")
        d.text((PX0 + 30 + 33 * n, y + 30), "…", font=F("Bold", 30), fill=WHITE, anchor="lm")
        comp(fr, lay, 1)
    if t >= c[1][0]: text(fr, t, c[1][0], (PX0 + 40, PY0 + 260), "Swap!  Deepak now stands in Madhu's place.", 22, WHITE, "Medium")
    if t >= c[2][0]: text(fr, t, c[2][0], (PX0 + 40, PY0 + 300), "Madhu's place: 22nd from left, 12th from right", 22, TURQ, "Bold")
    text(fr, t, c[3][0], (PX0 + 40, PY0 + 350), "Boys in the row: ?", 26, WHITE, "Bold")

def a_p10(fr, t, c, L_):
    u = appear(t, c[0][0]); x0, y0, w = PX0 + 60, PY0 + 140, 100
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        d.rounded_rectangle((x0 - 20, y0 + 70, x0 + 5 * w + 10, y0 + 95), 8, fill=(120, 90, 60, int(255 * u)))
        for i in range(5):
            d.rounded_rectangle((x0 + i * w, y0, x0 + i * w + 80, y0 + 70), 10, outline=WHITE + (255,), width=3)
            d.text((x0 + i * w + 40, y0 + 110), str(i + 1), font=F("Medium", 20), fill=WHITE, anchor="ma")
        d.text((x0 - 20, y0 + 140), "left", font=F("Medium", 20), fill=DIM); d.text((x0 + 5 * w - 30, y0 + 140), "right", font=F("Medium", 20), fill=DIM)
        comp(fr, lay, 1)
    for k, (nm, seat) in enumerate((("E", 0), ("C", 3))):
        tt = c[1][0] + 1 + 1.2 * k
        if t >= tt:
            lay = layer(); d = ImageDraw.Draw(lay); uu = appear(t, tt); yy = y0 - 60 * (1 - uu)
            d.rounded_rectangle((x0 + seat * w + 8, yy + 8, x0 + seat * w + 72, yy + 62), 10, fill=TURQ + (255,)); d.text((x0 + seat * w + 40, yy + 35), nm, font=F("Bold", 30), fill=INK, anchor="mm")
            comp(fr, lay, uu)
    cards(fr, t, c[0][0], ["A", "B", "D"], PX0 + 60, PY0 + 30, w=60, h=60, gap=16, cols=3, size=30, fill=(120, 190, 235))
    text(fr, t, c[3][0], (PX0 + 330, PY0 + 50), "next to C?  left of A?", 22, TURQ, "Bold")

# ---------------- other scenes ----------------
def sc_open(fr, t, D, c):
    show(fr, "cover", 110, 200, 420, appear(t, .1, 1.0), lift=appear(t, .1, 1.0))
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "ATUL SIR'S GUIDED LECTURE · CBSE CLASS 5 · CT":
        d.text((x, 200), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 240), "Chapter 1", font=F("Bold", 64), fill=WHITE); d.text((600, 320), "We the Travellers – I", font=F("Bold", 64), fill=TURQ)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 470
    rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
    if t < c[2][0] - .2:
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this lesson.", font=F("Medium", 30), fill=WHITE)
    else:
        d.text((bx + 30, by + 30), "Digits, place value,", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 74), "and number puzzles.", font=F("Medium", 30), fill=WHITE)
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
    if t >= c[1][0] + .8:   # card 1: 47253 in place-value boxes; the 4 and the 3 glow with their values
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0] + .8)
        labs = ["ten thousands", "thousands", "hundreds", "tens", "ones"]
        for i, ch in enumerate("47253"):
            x = 460 + i * 205; hi = i in (0, 4) and t >= c[1][0] + 2.2
            d.rounded_rectangle((x, 700, x + 180, 860), 16, fill=(TURQ if hi else MINT) + (int(255 * u),))
            d.text((x + 90, 780), ch, font=F("Bold", 90), fill=INK + (int(255 * u),), anchor="mm")
            d.text((x + 90, 885), labs[i], font=F("Medium", 24), fill=WHITE + (int(255 * u),), anchor="mm")
        if t >= c[1][0] + 2.2:
            d.text((550, 940), "40000", font=F("Bold", 36), fill=TURQ + (255,), anchor="mm"); d.text((1370, 940), "3 ones", font=F("Bold", 36), fill=TURQ + (255,), anchor="mm")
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
    d.text((W / 2, 560), "Class 5 · Chapter 1 · We the Travellers – I", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 1.8, .5)))
    comp(fr, ENDC.copy(), appear(t, 1.8, .6))

DRAW = dict(open=sc_open, need=sc_need, routine=sc_routine, pintro=sc_pintro, dyna=sc_dyna, bye=sc_bye, end=sc_end)
QT = {"q1": ("What CAN ", "be true?"), "q2": ("Cracking the ", "password"), "q3": ("Numbers ", "into boxes"),
      "q4": ("The highest ", "digit"), "q5": ("Two instructions, ", "two numbers"), "q6": ("Digits at the ends ", "of the lines"),
      "q7": ("The fewest ", "swaps"), "q8": ("Digits ", "in common"), "q9": ("First three, ", "last three"),
      "q10": ("One, five ", "and seven"), "spot": ("The Thinking Spot: ", "the stack of shapes"),
      "p1": ("The different ", "number"), "p2": ("Five three-digit ", "numbers"), "p3": ("Up ", "or down?"),
      "p4": ("Number ", "pairs"), "p5": ("The middle ", "term"), "p6": ("Odd between ", "evens"),
      "p7": ("The wrong ", "term"), "p8": ("Letters in a ", "multiplication"), "p9": ("Deepak ", "and Madhu"),
      "p10": ("Five friends ", "on a bench")}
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
