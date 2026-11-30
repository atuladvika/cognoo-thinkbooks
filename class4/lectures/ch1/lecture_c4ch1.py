"""Atul Sir's guided lecture · CBSE Class 4 Computational Thinking · Chapter 1: Shapes Around Us (v1).
Script: Class4_CT_Ch1_Lecture_v1_script.md (v1, approved 30 Nov 2026); the narration lines, tags and pauses are read
straight from that file, so the video always follows the approved script. Question blocks and Dyna boxes are sliced from
Class 4 ThinkBook v3 (pages/p-NN.png, 150 dpi); each question also has its own animation panel. Nothing shows or says an answer:
every animation stops one step short. Renderer, voice and music: lecture_q1.py / lecture_ex12.py / music.py (IGCSE lectures)."""
import os, sys, re, math, json, asyncio
MY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, MY); os.chdir(MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "Class4_CT_Ch1_Lecture_v1.mp4"
SCRIPT = os.path.join(MY, "Class4_CT_Ch1_Lecture_v1_script.md")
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
QPOS = {"q1": (12, 626, 1000, 1207), "q2": (13, 179, 595, 851), "q3": (13, 904, 1030, 1237), "q4": (14, 179, 447, 654),
        "q5": (14, 709, 876, 1084), "q6": (15, 179, 645, 871), "q7": (15, 926, 1076, 1284), "q8": (16, 179, 656, 863),
        "q9": (16, 918, 1308, 1535), "q10": (17, 179, 550, 762), "spot": (17, 828, 1189, 1396),
        "p1": (18, 470, 689, 890), "p2": (18, 939, 1230, 1460), "p3": (19, 179, 644, 871), "p4": (19, 920, 1133, 1340),
        "p5": (20, 179, 586, 837), "p6": (20, 886, 1198, 1424), "p7": (21, 179, 361, 568), "p8": (21, 617, 776, 978),
        "p9": (22, 179, 342, 554), "p10": (22, 603, 869, 1076)}
YT = {"q1": 1183, "q2": 803, "q3": 1214, "q4": 630, "q5": 1059, "q6": 848, "q7": 1259, "q8": 839, "q9": 1511, "q10": 738,
      "spot": 1372, "p1": 866, "p2": 1438, "p3": 847, "p4": 1316, "p5": 789, "p6": 1402, "p7": 544, "p8": 955, "p9": 530, "p10": 1053}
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
         "routine": (11, (90, 170, 1200, 390)), "strip": (12, (90, 520, 1200, 612)), "dyna1": (12, (180, 974, 1185, 1225)),
         "qrcard": (17, (975, 1458, 1145, 1640))}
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

# ---------------- the animation panels (Class 4 Chapter 1) ----------------
FIGDIR = "/home/claude/c4w/class4/assets/ch1/"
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

def a_q1(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q1_main", (PX0 + 20, PY0 + 16, PX1 - 20, PY0 + 270))
    fring(fr, t, c[1][0], P, (.48, .28, .73, .84), c[3][0])
    if t >= c[2][0]:
        for i, (fx, fy) in enumerate(((.55, .72), (.66, .62), (.66, .36))): dot(fr, t, c[2][0] + .5 * i, P(fx, fy), 15, TURQ, i + 1)
    fring(fr, t, c[3][0], P, (.04, .06, .36, .86), c[5][0])
    lines_(fr, t, c[3][0], (PX0 + 30, PY0 + 285), ["Find the same 3 cubes in the big shape."], 24, TURQ, "Bold")
    lines_(fr, t, c[5][0], (PX0 + 30, PY0 + 322), ["Cover them. Which cubes are left?"], 24, WHITE, "Bold")
    amber(fr, t, c[6][0], "You cannot rotate the images")

Q2SQ = [(.38, .18), (.14, .50), (.38, .50), (.62, .50), (.86, .50), (.38, .82)]
def a_q2(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q2_net", (PX0 + 16, PY0 + 16, PX0 + 360, PY0 + 290))
    for i, (fx, fy) in enumerate(Q2SQ): badge_num(fr, t, c[3][0] + .45 * i, P(fx, fy), i + 1)
    opp_rule(fr, t, c[5][0], PX0 + 400, PY0 + 90)
    if t >= c[6][0]:
        lines_(fr, t, c[6][0], (PX0 + 30, PY0 + 320), ["Opposite pairs in my net:"], 26, TURQ, "Bold")
        cards(fr, t, c[6][0] + .4, ["_ and _", "_ and _", "_ and _"], PX0 + 30, PY0 + 365, w=180, h=56, cols=3, size=26)

def a_q3(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0])
    if u > 0:
        x0, y0 = PX0 + 40, PY0 + 30; d.rectangle((x0, y0, x0 + 180, y0 + 110), fill=(255, 255, 255, int(255 * u)), outline=NAVY + (255,), width=3)
        comp(fr, lay, u)
        for i, p in enumerate(((x0, y0), (x0 + 180, y0), (x0 + 180, y0 + 110), (x0, y0 + 110))): dot(fr, t, c[1][0] + .8 + .4 * i, p, 14, TURQ, i + 1)
        text(fr, t, c[2][0], (x0 + 230, y0 + 10), "One straight cut.", 26, WHITE, "Bold")
        text(fr, t, c[2][0] + .6, (x0 + 230, y0 + 50), "Count the corners of", 24, WHITE)
        text(fr, t, c[2][0] + .6, (x0 + 230, y0 + 82), "the piece you keep.", 24, WHITE)
    kinds = [("corner to corner", lambda x, y: [(x, y), (x + 140, y + 80)]), ("side to side", lambda x, y: [(x + 50, y), (x + 90, y + 80)]),
             ("across a corner", lambda x, y: [(x + 92, y), (x + 140, y + 36)])]
    for i, (lab, cut) in enumerate(kinds):
        t0 = c[5][0] + 1.0 * i; uu = appear(t, t0)
        if uu <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); x, y = PX0 + 45 + i * 205, PY0 + 175
        d.rectangle((x, y, x + 140, y + 80), fill=(255, 255, 255, 255), outline=NAVY + (255,), width=3)
        (a0, a1) = cut(x, y); n = 14
        for k in range(n):
            if k % 2 == 0:
                p0 = (a0[0] + (a1[0] - a0[0]) * k / n, a0[1] + (a1[1] - a0[1]) * k / n); p1 = (a0[0] + (a1[0] - a0[0]) * (k + 1) / n, a0[1] + (a1[1] - a0[1]) * (k + 1) / n)
                d.line((p0, p1), fill=RED + (255,), width=4)
        d.text((x + 70, y + 92), lab, font=F("Bold", 20), fill=TURQ, anchor="ma")
        if t >= c[6][0]: d.text((x + 70, y + 122), "angles: ?", font=F("Medium", 20), fill=WHITE, anchor="ma")
        comp(fr, lay, uu)
    amber(fr, t, c[3][0], "Count the angles of the piece you keep")

def a_q4(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q4", (PX0 + 16, PY0 + 16, PX0 + 330, PY0 + 330))
    for i, (fx, fy) in enumerate(((.03, .03), (.8, .03), (.03, .8), (.8, .8))):
        fring(fr, t, c[2][0] + .6 * i, P, (fx, fy, fx + .17, fy + .17), c[3][0])
    lines_(fr, t, c[1][0], (PX0 + 360, PY0 + 40), ["Start at the", "corners."], 28, TURQ, "Bold", 40)
    lines_(fr, t, c[3][0], (PX0 + 360, PY0 + 150), ["Number each", "space with", "3 straight sides."], 26, WHITE, "Medium", 36)
    lines_(fr, t, c[4][0], (PX0 + 360, PY0 + 290), ["Do two spaces", "join into a", "bigger triangle?"], 26, TURQ, "Bold", 36)

def shape_card(d, kind, cx, cy, lab, a=255):
    col = NAVY + (a,)
    if kind == "rect": d.rectangle((cx - 70, cy - 32, cx + 70, cy + 32), fill=(255, 255, 255, a), outline=col, width=4)
    elif kind == "sq": d.rectangle((cx - 42, cy - 42, cx + 42, cy + 42), fill=(255, 255, 255, a), outline=col, width=4)
    else: d.polygon(poly_pts(cx, cy + (8 if kind == "tri" else 0), 58 if kind == "tri" else 52, 3 if kind == "tri" else 5), fill=(255, 255, 255, a), outline=col, width=4)
    d.text((cx, cy + (12 if kind == "tri" else 0)), lab, font=F("Bold", 28), fill=RED + (a,), anchor="mm")
def a_q5(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0])
    X = [PX0 + 95, PX0 + 255, PX0 + 405, PX0 + 560]
    for x, (k, lab) in zip(X, (("rect", "M4"), ("tri", "T3"), ("sq", "S4"), ("pent", "P5"))): shape_card(d, k, x, PY0 + 110, lab, int(255 * u))
    if u > 0: comp(fr, lay, 1)
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); bx, by = X[1] - 150, PY0 + 190
        d.rounded_rectangle((bx, by, bx + 300, by + 56), 16, fill=MINT + (255,)); d.polygon([(X[1] - 10, by), (X[1] + 10, by), (X[1], by - 18)], fill=MINT + (255,))
        d.text((bx + 150, by + 28), "a triangle with T3 inside", font=F("Medium", 22), fill=INK, anchor="mm"); comp(fr, lay, appear(t, c[2][0]))
    lines_(fr, t, c[4][0], (PX0 + 40, PY0 + 275), ["What does T stand for?", "What does 3 count?"], 26, TURQ, "Bold", 38)
    for i, x in enumerate((X[2], X[3])): ring(fr, (x - 70, PY0 + 50, x + 70, PY0 + 175), t, c[5][0] + .5 * i, TURQ, r=12)
    lines_(fr, t, c[5][0], (PX0 + 40, PY0 + 360), ["Test the same rule on S4 and P5."], 26, WHITE, "Bold")

def a_q6(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0])
    rows = [[("poly", 4, 45, YEL), ("poly", 7, -90, WHITE), ("poly", 3, 90, YEL)], [("poly", 3, -90, YEL), ("poly", 8, 22.5, WHITE), ("poly", 5, 0, YEL)],
            [("poly", 4, 45, YEL), ("q", 0, 0, WHITE), ("par", 4, 0, YEL)]]
    for r, row in enumerate(rows):
        y = PY0 + 70 + r * 130
        for k, (kind, n, rot, col) in enumerate(row):
            x = PX0 + 80 + k * 130
            d.rectangle((x - 58, y - 58, x + 58, y + 58), fill=(255, 255, 255, int(255 * u)), outline=NAVY + (255,), width=2)
            if kind == "poly": d.polygon(poly_pts(x, y, 44, n, rot), fill=col + (int(255 * u),), outline=NAVY + (255,), width=3)
            elif kind == "par": d.polygon([(x - 30, y + 32), (x - 8, y - 32), (x + 42, y - 32), (x + 20, y + 32)], fill=col + (int(255 * u),), outline=NAVY + (255,), width=3)
            else: d.text((x, y), "?", font=F("Bold", 60), fill=OCEAN + (255,), anchor="mm")
    if u > 0: comp(fr, lay, 1)
    nx = PX0 + 470
    text(fr, t, c[2][0], (nx, PY0 + 50), "4   7   3", 34, TURQ, "Bold")
    text(fr, t, c[4][0], (nx, PY0 + 95), "4 + 3 = 7 ?", 28, WHITE, "Bold")
    text(fr, t, c[5][0], (nx, PY0 + 180), "3   8   5", 34, TURQ, "Bold")
    text(fr, t, c[5][0] + 1.2, (nx, PY0 + 225), "3 + 5 = 8 ?", 28, WHITE, "Bold")
    text(fr, t, c[6][0], (nx, PY0 + 330), "Your turn!", 30, TURQ, "Bold")

def a_q7(fr, t, c, L_):
    A, Bp, C = (PX0 + 50, PY0 + 300), (PX0 + 220, PY0 + 300), (PX0 + 135, PY0 + 150); v = (150, -70)
    A2, B2, C2 = [(p[0] + v[0], p[1] + v[1]) for p in (A, Bp, C)]
    faces = {"bottom": [A, Bp, B2, A2], "right": [Bp, C, C2, B2], "left": [A, C, C2, A2]}
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        d.polygon([A2, B2, C2], fill=(200, 230, 236, 255), outline=NAVY + (255,), width=3)
        for k in ("bottom", "left", "right"): d.polygon(faces[k], fill=(235, 248, 250, 255), outline=NAVY + (255,), width=3)
        d.polygon([A, Bp, C], fill=(255, 255, 255, 255), outline=NAVY + (255,), width=4)
        comp(fr, lay, u)
    lines_(fr, t, c[2][0], (PX0 + 410, PY0 + 40), ["2 triangle ends", "3 rectangle sides"], 26, TURQ, "Bold", 38)
    for i, k in enumerate(("left", "right", "bottom")):
        t0 = c[4][0] + .8 * i
        if t >= t0 and t < c[5][0] + .3:
            lay = layer(); d = ImageDraw.Draw(lay); d.polygon(faces[k], outline=TURQ + (255,), width=8); comp(fr, lay, appear(t, t0) * (1 - appear(t, c[5][0], .3)))
    lines_(fr, t, c[4][0], (PX0 + 400, PY0 + 150), ["Does each rectangle", "touch the other two?"], 22, WHITE, "Medium", 32)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); d.polygon([A, Bp, C], outline=TURQ + (255,), width=8); comp(fr, lay, appear(t, c[5][0]))
        lines_(fr, t, c[5][0], (PX0 + 410, PY0 + 240), ["Front triangle", "touches: ?"], 24, TURQ, "Bold", 34)
    amber(fr, t, c[3][0], "Adjacent means sharing an edge")

def a_q8(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q8_main", (PX0 + 16, PY0 + 16, PX0 + 340, PY0 + 300))
    fring(fr, t, c[4][0], P, (.0, .66, 1.0, .98), c[6][0]); fring(fr, t, c[4][0] + .4, P, (.67, .0, 1.0, .98), c[6][0])
    fring(fr, t, c[6][0], P, (.0, .0, 1.0, .32)); fring(fr, t, c[6][0] + .4, P, (.0, .0, .34, .98))
    text(fr, t, c[3][0], (PX0 + 380, PY0 + 40), "Start with A", 30, TURQ, "Bold")
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, s in enumerate(("Sides", "Pattern", "Colour")):
            y = PY0 + 110 + i * 60; d.rounded_rectangle((PX0 + 380, y, PX0 + 414, y + 34), 6, outline=TURQ + (255,), width=3)
            d.text((PX0 + 430, y + 17), s, font=F("Bold", 28), fill=WHITE, anchor="lm")
        comp(fr, lay, appear(t, c[5][0]))
    text(fr, t, c[6][0], (PX0 + 380, PY0 + 300), "Then B: its own", 24, WHITE, "Medium")
    text(fr, t, c[6][0], (PX0 + 380, PY0 + 334), "row and column", 24, WHITE, "Medium")

def a_q9(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q9", (PX0 + 16, PY0 + 10, PX0 + 300, PY0 + 360))
    text(fr, t, c[2][0], (PX0 + 330, PY0 + 50), "6 cubes × 6 faces", 30, TURQ, "Bold")
    text(fr, t, c[3][0], (PX0 + 330, PY0 + 95), "= ? faces in all", 30, WHITE, "Bold")
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); p0, p1 = P(.35, .99), P(.56, .03)
        for k in range(16):
            if k % 2 == 0:
                q0 = (p0[0] + (p1[0] - p0[0]) * k / 16, p0[1] + (p1[1] - p0[1]) * k / 16); q1 = (p0[0] + (p1[0] - p0[0]) * (k + 1) / 16, p0[1] + (p1[1] - p0[1]) * (k + 1) / 16)
                d.line((q0, q1), fill=RED + (255,), width=5)
        comp(fr, lay, appear(t, c[4][0]))
        lines_(fr, t, c[4][0], (PX0 + 330, PY0 + 175), ["Left column |", "right column"], 26, WHITE, "Medium", 36)
    lines_(fr, t, c[5][0], (PX0 + 330, PY0 + 270), ["For each cube:", "front? top? side?"], 26, TURQ, "Bold", 36)
    amber(fr, t, c[1][0], "Count the faces you cannot see")

def a_q10(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q10", (PX0 + 16, PY0 + 16, PX0 + 360, PY0 + 330))
    lines_(fr, t, c[1][0], (PX0 + 385, PY0 + 40), ["4 base corners", "1 top corner", "8 edges"], 28, TURQ, "Bold", 42, .8)
    if t >= c[3][0]:
        Y = P(.445, .54)
        fring(fr, t, c[3][0], P, (.40, .49, .49, .59))
        ends = [(.455, .05), (.04, .745), (.90, .645)]
        lay = layer(); d = ImageDraw.Draw(lay)
        for i, e in enumerate(ends):
            uu = appear(t, c[3][0] + 1 + .7 * i, .6)
            if uu <= 0: continue
            E = P(*e); d.line((Y, (Y[0] + (E[0] - Y[0]) * uu, Y[1] + (E[1] - Y[1]) * uu)), fill=TURQ + (255,), width=7)
        comp(fr, lay, 1)
        if t >= c[4][0]:
            for i, e in enumerate(ends): text(fr, t, c[4][0] + .4 * i, (P(*e)[0], P(*e)[1] - 30), "?", 34, AMBER, "Bold", "mm")
    lines_(fr, t, c[3][0], (PX0 + 385, PY0 + 200), ["One yellow dot", "at a time"], 26, WHITE, "Medium", 36)
    amber(fr, t, c[2][0], "Yellow at one end, no red at the other")

SPOT_SQ = ["b", "w", "b", "w", "w", "b"]
def a_spot(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0]); s = 62; g = 30; x0, y0 = PX0 + 40, PY0 + 70
    X = [x0 + i * (s + g) for i in range(6)]
    if u > 0:
        d.rounded_rectangle((PX0 + 20, PY0 + 20, PX1 - 20, PY0 + 190), 16, fill=(255, 255, 255, 255))
        d.text((PX0 + 40, PY0 + 30), "Box 1", font=F("Bold", 22), fill=INK)
        for i, k in enumerate(SPOT_SQ): d.rectangle((X[i], y0, X[i] + s, y0 + s), fill=(INK if k == "b" else (255, 255, 255)) + (255,), outline=INK + (255,), width=3)
        def link(i, j, up):
            yy = y0 - 18 if up else y0 + s + 18; ya = y0 if up else y0 + s
            d.line(((X[i] + s / 2, ya), (X[i] + s / 2, yy), (X[j] + s / 2, yy), (X[j] + s / 2, ya)), fill=INK + (255,), width=3)
        link(0, 1, False); link(2, 4, True); link(4, 5, True)
        # Set A
        d.rounded_rectangle((PX0 + 20, PY0 + 205, PX1 - 20, PY0 + 285), 16, fill=(255, 255, 255, 255))
        d.text((PX0 + 40, PY0 + 232), "Set A", font=F("Bold", 22), fill=INK)
        sx = PX0 + 170
        for i, (k, blk) in enumerate((("c", 0), ("t", 0), ("t", 0), ("c", 1), ("c", 1), ("t", 1))):
            cx, cy = sx + i * 70, PY0 + 245; f = INK if blk else (255, 255, 255)
            if k == "c": d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=f + (255,), outline=INK + (255,), width=3)
            else: d.polygon(poly_pts(cx, cy + 4, 26, 3), fill=f + (255,), outline=INK + (255,), width=3)
        comp(fr, lay, u)
    rules = ["1  One shape in each square", "2  Shape and square: not the same colour", "3  Joined squares: not the same shape"]
    for i, r in enumerate(rules): text(fr, t, c[1 + i][0], (PX0 + 30, PY0 + 305 + i * 38), r, 24, WHITE if i else TURQ, "Bold" if i == 0 else "Medium")
    if c[3][0] <= t < c[4][0] + 1:   # rule 3: a joined pair flashes
        ring(fr, (X[0], y0, X[1] + s, y0 + s), t, c[3][0], TURQ, a=1 - appear(t, c[4][0] + .5, .4), r=8)
    ring(fr, (X[4], y0, X[4] + s, y0 + s), t, c[5][0], TURQ, r=8)
    if t >= c[5][0]: text(fr, t, c[5][0] + .5, (X[4] + s / 2, y0 + s + 34), "most lines", 20, OCEAN, "Bold", "mm")

def a_p1(fr, t, c, L_):
    dice_row(fr, t, c[0][0], [(2, 5, 1), (1, 5, 6), (4, 6, 5), (2, 4, 3)], PX0 + 95, PY0 + 40, s=62, gap=155, hl=(2, 3), hl_t=c[1][0])
    lines_(fr, t, c[2][0], (PX0 + 40, PY0 + 230), ["Next to 4:  6,  5,  …"], 28, TURQ, "Bold")
    numstrip(fr, t, c[3][0], [1, 2, 3, 4, 5, 6], PX0 + 40, PY0 + 300, crosses=[(6, c[4][0] + .5), (5, c[4][0] + 1.3)])

def a_p2(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s2", (PX0 + 10, PY0 + 10, PX1 - 10, PY0 + 330))
    opp_rule(fr, t, c[1][0], PX0 + 60, PY0 + 352, s=40)
    for i, (fx, fy) in enumerate(((.18, .17), (.18, .35), (.18, .52), (.075, .52), (.075, .69), (.075, .85))): badge_num(fr, t, c[3][0] + .3 * i, (P(fx, fy)[0] + 22, P(fx, fy)[1] - 16), i + 1)
    text(fr, t, c[3][0] + 1.5, (PX0 + 300, PY0 + 345), "X  and  ?  are opposite", 28, TURQ, "Bold")
    text(fr, t, c[4][0], (PX0 + 300, PY0 + 385), "Opposite faces are never", 22, WHITE)
    text(fr, t, c[4][0], (PX0 + 300, PY0 + 413), "seen together on one box.", 22, WHITE)
    for i, fx in enumerate((.31, .49, .66, .84)): fring(fr, t, c[5][0] + .4 * i, P, (fx, .33, fx + .15, .62))

def a_p3(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s3", (PX0 + 16, PY0 + 16, PX0 + 420, PY0 + 420))
    sq = [(.205, .11), (.11, .23), (.205, .23), (.30, .23), (.205, .35), (.205, .47)]
    for i, p in enumerate(sq): badge_num(fr, t, c[1][0] + .3 * i, (P(*p)[0] + 16, P(*p)[1] - 12), i + 1)
    cards(fr, t, c[2][0], ["triangle and ?", "circle and ?", "? and ?"], PX0 + 430, PY0 + 40, w=210, h=52, cols=1, size=22, stagger=.6)
    for i, (fx, fx1) in enumerate(((.10, .24), (.35, .50), (.60, .75), (.82, .97))): fring(fr, t, c[3][0] + .5 * i, P, (fx, .62, fx1, .86))
    lines_(fr, t, c[4][0], (PX0 + 430, PY0 + 270), ["Opposite pair", "side by side?", "Cannot be made."], 24, WHITE, "Medium", 34)

def a_p4(fr, t, c, L_):
    dice_row(fr, t, c[0][0], [(1, 3, 4), (4, 3, 6), (5, 1, 2)], PX0 + 120, PY0 + 40, s=66, gap=200, hl=(0, 2), hl_t=c[1][0])
    lines_(fr, t, c[3][0], (PX0 + 40, PY0 + 240), ["Next to 1:  3,  4,  …"], 28, TURQ, "Bold")
    numstrip(fr, t, c[3][0] + .8, [2, 3, 4, 5, 6], PX0 + 40, PY0 + 310, crosses=[(3, c[3][0] + 1.6), (4, c[3][0] + 2.2)])

def a_p5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s5", (PX0 + 16, PY0 + 16, PX0 + 360, PY0 + 200))
    cards(fr, t, c[2][0], ["Red: bottom", "Black: top", "Green: a side"], PX0 + 380, PY0 + 24, w=250, h=48, cols=1, size=22, stagger=.9)
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); cx, cy, s = PX0 + 190, PY0 + 320, 74
        pos = {"N": (cx, cy - s), "E": (cx + s, cy), "S": (cx, cy + s), "W": (cx - s, cy)}
        lab = {"W": "White", "N": "Blue", "E": "Brown", "S": "?"}
        d.rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), fill=CARD + (255,), outline=DIM + (255,), width=2)
        d.text((cx, cy), "top", font=F("Medium", 18), fill=DIM, anchor="mm")
        for k, (x, y) in pos.items():
            d.rectangle((x - s / 2, y - s / 2, x + s / 2, y + s / 2), fill=MINT + (255,), outline=NAVY + (255,), width=3)
            d.text((x, y), lab[k], font=F("Bold", 18), fill=INK, anchor="mm")
        comp(fr, lay, appear(t, c[3][0]))
        if t >= c[4][0]:
            lay = layer(); d = ImageDraw.Draw(lay)
            for (a, b) in (("N", "S"), ("W", "E")):
                p, q = pos[a], pos[b]
                for k in range(10):
                    if k % 2 == 0: d.line(((p[0] + (q[0] - p[0]) * k / 10, p[1] + (q[1] - p[1]) * k / 10), (p[0] + (q[0] - p[0]) * (k + 1) / 10, p[1] + (q[1] - p[1]) * (k + 1) / 10)), fill=TURQ + (255,), width=4)
            comp(fr, lay, appear(t, c[4][0]))
    lines_(fr, t, c[5][0], (PX0 + 380, PY0 + 250), ["A corner never", "has an opposite pair."], 24, TURQ, "Bold", 34)

def a_p6(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0])
    if u > 0:
        x, y, s = PX0 + 180, PY0 + 30, 150; cc, h = s * .866, s * .5
        T = [(x, y), (x + cc, y + h), (x, y + 2 * h), (x - cc, y + h)]; Lf = [(x - cc, y + h), (x, y + 2 * h), (x, y + 2 * h + s), (x - cc, y + h + s)]
        Rf = [(x, y + 2 * h), (x + cc, y + h), (x + cc, y + h + s), (x, y + 2 * h + s)]
        d.polygon(T, fill=(40, 90, 60, 255), outline=NAVY + (255,), width=3); d.polygon(Lf, fill=(120, 170, 220, 255), outline=NAVY + (255,), width=3); d.polygon(Rf, fill=(95, 145, 200, 255), outline=NAVY + (255,), width=3)
        dash = TURQ if t >= c[1][0] else WHITE
        def dl(p, q):
            for k in range(12):
                if k % 2 == 0: d.line(((p[0] + (q[0] - p[0]) * k / 12, p[1] + (q[1] - p[1]) * k / 12), (p[0] + (q[0] - p[0]) * (k + 1) / 12, p[1] + (q[1] - p[1]) * (k + 1) / 12)), fill=dash + (255,), width=3)
        for f in (1 / 3, 2 / 3):
            dl((x - cc + cc * f, y + h + h * f), (x - cc + cc * f, y + h + h * f + s)); dl((x - cc, y + h + s * f), (x, y + 2 * h + s * f))
            dl((x + cc * f, y + 2 * h - h * f), (x + cc * f, y + 2 * h - h * f + s)); dl((x, y + 2 * h + s * f), (x + cc, y + h + s * f))
        d.text((x + cc + 30, y + 30), "Green: top and bottom", font=F("Medium", 20), fill=WHITE); d.text((x + cc + 30, y + 60), "Blue: four sides", font=F("Medium", 20), fill=WHITE)
        comp(fr, lay, u)
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 395), "rows ?   columns ?   layers ?", 26, TURQ, "Bold")
    lines_(fr, t, c[3][0], (PX0 + 430, PY0 + 140), ["Outside cubes:", "all painted."], 24, WHITE, "Medium", 34)
    lines_(fr, t, c[4][0], (PX0 + 430, PY0 + 230), ["Inside, no paint:", "?"], 26, TURQ, "Bold", 38)

def a_p7(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0]); s = 50; x0, y0 = PX0 + 40, PY0 + 60
    if u > 0:
        d.text((x0, y0 - 40), "Top view (5 × 5)", font=F("Bold", 22), fill=WHITE)
        for i in range(5):
            for j in range(5):
                corner = (i in (0, 4)) and (j in (0, 4))
                box = (x0 + i * s, y0 + j * s, x0 + (i + 1) * s, y0 + (j + 1) * s)
                if corner: d.rectangle(box, outline=DIM + (255,), width=2)
                else: d.rectangle(box, fill=(232, 90, 80, 255), outline=NAVY + (255,), width=2)
        comp(fr, lay, u)
        for k, (i, j) in enumerate(((0, 0), (4, 0), (0, 4), (4, 4))): text(fr, t, c[0][0] + .6 + .3 * k, (x0 + i * s + s / 2, y0 + j * s + s / 2), "×", 30, WHITE, "Bold", "mm")
    lines_(fr, t, c[2][0], (PX0 + 330, PY0 + 40), ["Top layer", "+ 4 layers below"], 26, TURQ, "Bold", 38)
    ring(fr, (x0 + s, y0, x0 + 2 * s, y0 + s), t, c[4][0], TURQ, r=6)
    text(fr, t, c[4][0], (PX0 + 330, PY0 + 160), "Next to a removed", 22, WHITE); text(fr, t, c[4][0], (PX0 + 330, PY0 + 190), "column: more faces", 22, WHITE)
    ring(fr, (x0 + 2 * s, y0 + 2 * s, x0 + 3 * s, y0 + 3 * s), t, c[4][0] + 1.5, WHITE, r=6)
    text(fr, t, c[4][0] + 1.5, (PX0 + 330, PY0 + 245), "Inside the top:", 22, WHITE); text(fr, t, c[4][0] + 1.5, (PX0 + 330, PY0 + 275), "just one face", 22, TURQ, "Bold")
    text(fr, t, c[5][0], (PX0 + 40, PY0 + 360), "Count: top layer + sides below = ?", 26, TURQ, "Bold")

def a_p8(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0])
    for i, ch in enumerate("TLVR"):
        x = PX0 + 50 + i * 150; d.rectangle((x, PY0 + 40, x + 120, PY0 + 160), fill=(255, 255, 255, int(255 * u)), outline=NAVY + (255,), width=3)
        d.text((x + 60, PY0 + 100), ch, font=F("Bold", 84), fill=INK + (int(255 * u),), anchor="mm")
    if u > 0: comp(fr, lay, 1)
    lines_(fr, t, c[2][0], (PX0 + 50, PY0 + 200), ["Straight lines?  Curved lines?"], 28, TURQ, "Bold")
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); bx, by = PX0 + 50, PY0 + 260
        d.rounded_rectangle((bx, by, bx + 470, by + 60), 16, fill=MINT + (255,))
        d.text((bx + 235, by + 30), "T is made of two straight lines.", font=F("Medium", 24), fill=INK, anchor="mm"); comp(fr, lay, appear(t, c[3][0]))

def a_p9(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0]); al = int(255 * u)
    X = [PX0 + 100 + i * 155 for i in range(4)]; cy = PY0 + 110
    for i, x in enumerate(X):
        d.rectangle((x - 66, cy - 66, x + 66, cy + 66), fill=(255, 255, 255, al), outline=NAVY + (255,), width=2)
        for r in (52, 36):
            if i == 0: d.rectangle((x - r, cy - r * .8, x + r, cy + r * .8), outline=INK + (al,), width=4)
            elif i == 1: d.polygon(poly_pts(x, cy + 8, r * 1.1, 3), outline=INK + (al,), width=4)
            elif i == 2: d.polygon(poly_pts(x, cy, r, 5), outline=INK + (al,), width=4)
            else: d.ellipse((x - r, cy - r, x + r, cy + r), outline=INK + (al,), width=4)
    if u > 0: comp(fr, lay, 1)
    for i, x in enumerate(X): ring(fr, (x - 66, cy - 66, x + 66, cy + 66), t, c[1][0] + .4 * i, TURQ, a=1 - appear(t, c[3][0], .3), r=10)
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 210), "What do their sides have in common?", 26, TURQ, "Bold")
    for i, n in enumerate(("4 sides", "3 sides", "5 sides")): text(fr, t, c[3][0] + .5 * i, (X[i], PY0 + 280), n, 24, WHITE, "Bold", "mm")
    ring(fr, (X[3] - 66, cy - 66, X[3] + 66, cy + 66), t, c[4][0], TURQ, r=10)
    text(fr, t, c[4][0], (X[3], PY0 + 280), "sides?", 24, TURQ, "Bold", "mm")

def a_p10(fr, t, c, L_):
    lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[0][0]); x0, y0 = PX0 + 30, PY0 + 30
    cols = [("Man", 150), ("Wife", 170), ("City", 270)]
    if u > 0:
        x = x0
        for name, w in cols: d.rectangle((x, y0, x + w, y0 + 44), fill=TURQ + (255,)); d.text((x + 12, y0 + 22), name, font=F("Bold", 22), fill=INK, anchor="lm"); x += w
        for r, m in enumerate(("Raj", "Sunder", "Tarun", "Upal")):
            x = x0
            for name, w in cols:
                d.rectangle((x, y0 + 44 + r * 50, x + w, y0 + 94 + r * 50), fill=CARD + (255,), outline=DIM + (255,), width=2); x += w
            d.text((x0 + 12, y0 + 69 + r * 50), m, font=F("Bold", 22), fill=WHITE, anchor="lm")
        comp(fr, lay, u)
    text(fr, t, c[1][0], (x0, PY0 + 286), "Clue I: no first letters match.", 24, TURQ, "Bold")
    if t >= c[2][0]:
        cities = ["Rampur", "Sanchi", "Tirupati", "Udhampur"]
        cards(fr, t, c[2][0], cities, x0, PY0 + 330, w=140, h=44, cols=4, size=20, stagger=.2)
        for k, (i, ton) in enumerate(((0, c[2][0] + 1.6), (3, c[2][0] + 2.2), (1, c[2][0] + 3.4))):
            if t >= ton:
                lay = layer(); d = ImageDraw.Draw(lay); bx = x0 + i * 154 + 70; cross(d, bx, PY0 + 352, 16); comp(fr, lay, appear(t, ton))
        ring(fr, (x0, y0 + 94, x0 + 590, y0 + 144), t, c[2][0], TURQ, a=1 - appear(t, c[4][0], .3), r=6)
    text(fr, t, c[4][0], (x0, PY0 + 395), "One clue at a time, man by man.", 24, WHITE)
    ring(fr, (x0, y0 + 144, x0 + 590, y0 + 194), t, c[5][0], TURQ, r=6)

# ---------------- other scenes ----------------
def sc_open(fr, t, D, c):
    show(fr, "cover", 110, 200, 420, appear(t, .1, 1.0), lift=appear(t, .1, 1.0))
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "ATUL SIR'S GUIDED LECTURE · CBSE CLASS 4 · CT":
        d.text((x, 200), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 240), "Chapter 1", font=F("Bold", 64), fill=WHITE); d.text((600, 320), "Shapes Around Us", font=F("Bold", 64), fill=TURQ)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 470
    rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
    if t < c[2][0] - .2:
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this lesson.", font=F("Medium", 30), fill=WHITE)
    else:
        d.text((bx + 30, by + 30), "Cubes, nets, triangles,", font=F("Medium", 30), fill=WHITE)
        d.text((bx + 30, by + 74), "and a shape puzzle.", font=F("Medium", 30), fill=WHITE)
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
    if t >= c[1][0] + .8:   # card 1: a cube, with faces, edges and corners counted
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0] + .8)
        cube(d, 560, 690, 120, a=int(255 * u))
        for i, s_ in enumerate(("6 faces", "12 edges", "8 corners")):
            uu = appear(t, c[1][0] + 1.2 + .6 * i)
            d.text((760, 730 + i * 60), s_, font=F("Bold", 44), fill=(TURQ if i == 0 else WHITE) + (int(255 * uu),))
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
    d.text((W / 2, 110 + cov.height + 70), "Read · Mark · Draw · Check", font=F("Bold", 44), fill=WHITE, anchor="mm")
    comp(fr, lay, appear(t, c[1][0], .6))
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 110 + cov.height + 150), "Think first. Answer later.", font=F("Bold", 60), fill=TURQ, anchor="mm"); comp(fr, lay, appear(t, c[2][0], .6))
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Class 4 · Chapter 1 · Shapes Around Us", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 1.8, .5)))
    comp(fr, ENDC.copy(), appear(t, 1.8, .6))

DRAW = dict(open=sc_open, need=sc_need, routine=sc_routine, pintro=sc_pintro, dyna=sc_dyna, bye=sc_bye, end=sc_end)
QT = {"q1": ("What is left ", "of the cubes?"), "q2": ("Opposite faces ", "from a net"), "q3": ("One ", "straight cut"),
      "q4": ("Count the ", "triangles"), "q5": ("The odd ", "one out"), "q6": ("The same theme ", "in every row"),
      "q7": ("Colouring ", "a prism"), "q8": ("Shapes in ", "the grid"), "q9": ("Faces you ", "cannot see"),
      "q10": ("Dots on ", "a pyramid"), "spot": ("The Thinking Spot: ", "placing the shapes"),
      "p1": ("The dice in ", "four positions"), "p2": ("A net with ", "X and O"), "p3": ("A cross-shaped ", "net"),
      "p4": ("The dice in ", "three positions"), "p5": ("Six colours ", "on a cube"), "p6": ("The painted cube, ", "cut up"),
      "p7": ("Four columns ", "removed"), "p8": ("T, L, V ", "and R"), "p9": ("A shape inside ", "the same shape"),
      "p10": ("Four couples, ", "four cities")}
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
