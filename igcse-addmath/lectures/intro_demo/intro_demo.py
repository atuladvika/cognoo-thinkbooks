"""Introduction Demo for the Cambridge IGCSE & O Level Additional Mathematics ThinkBook Guide (page 6 QR):
how the ThinkBook works, following pages 6 and 7. Script: IGCSE_AddMath_Introduction_Demo_script.md (approved 29 Nov 2026).
Uses sliced screenshots of the real guide pages (pages/p-NN.png, rendered at 150 dpi from the v17 PDF) and the
renderer, voice and music of ../q1/lecture_q1.py. The Dyna QR shown is a dummy demo code."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
for d_ in ("ex1_2",): sys.path.insert(0, os.path.join(MY, "..", d_))
sys.path.append(MY)   # or copies of lecture_ex12.py / lecture_q1.py next to this file
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this tour.", O, 550),
                L("In the next three minutes, see how this ThinkBook works.", O, 400),
                L("And how it turns, what is the answer, into, how do I think it through?", K, 1100)]),
 ("shift", 0.4, [L("Many students see a question, remember a formula, and hope it works.", O, 600),
                 L("This book teaches a better habit.", K, 400), L("Understand the question.", O, 250), L("Identify the concept.", O, 250),
                 L("Decide the method.", O, 250), L("Solve it, step by step.", O, 250), L("And verify the answer.", O, 600),
                 L("The goal: know how and why a solution works.", K, 1000)]),
 ("parts", 0.4, [L("Every exercise follows the same seven parts.", K, 500),
                 L("One. Atul Sir's guided lecture: scan the QR for an overview of the exercise.", O, 400),
                 L("Two. What you need to know: the basics to revise first.", O, 400),
                 L("Three. The concepts this exercise tests.", O, 400),
                 L("Four. Die-na's thinking skills: two prompts for every question.", O, 300),
                 L("Seven skills in all: Bridge, Starter, Slicer, Echo, Vault, Roots and Translator.", A, 400),
                 L("Five. My starting routine: one way to get going, every time.", O, 400),
                 L("Six. Watch out! The common traps.", O, 400), L("Seven. Try one first, with Die-na.", O, 600),
                 L("Then come the coursebook questions, in the same order.", O, 300),
                 L("Each one has two thinking hints, and a, your turn, line.", O, 300),
                 L("The hints stop one step short. The last step is yours.", K, 1100)]),
 ("symbols", 0.4, [L("Look out for two symbols.", O, 500), L("The eyes mean Watch out!", K, 300),
                   L("They point to a caution in the Chapter Summary, at the start of the chapter.", O, 600),
                   L("The red flag is a Question Alert.", K, 300), L("The wording may be unclear, so read the note before you start.", O, 1000)]),
 ("dyna", 0.4, [L("Stuck, even late in the evening? Die-na is there.", O, 500), L("Scan the Die-na QR.", O, 250),
                L("Tap A I Tutoring, and find your question.", O, 250), L("Then pick a thinking question.", O, 400),
                L("Die-na guides you to the last step.", K, 300), L("You finish it.", K, 1000)]),
 ("gap", 0.4, [L("After you practise online, Die-na looks deeper than a score.", O, 500), L("One. You submit your attempts.", O, 250),
               L("Two. Die-na reviews them.", O, 250),
               L("Three. It finds the gaps: what was right, what was wrong, what was skipped, and which concept needs work.", O, 400),
               L("Four. You get targeted help: online content, and practice picked for what you found hard.", O, 1000)]),
 ("parents", 0.4, [L("A note for parents and teachers.", O, 300), L("Let them try alone first. Ask them to explain their approach.", O, 400),
                   L("And praise clear thinking, not only answers.", O, 500), L("The aim is simple: independent thinkers, not answer-seekers.", K, 1100)]),
 ("close", 0.4, [L("Open your first exercise, and remember:", O, 300), L("think first, answer later.", K, 2000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 3.5

# ---------------- page slices ----------------
_pages = {}
def page(n):
    if n not in _pages: _pages[n] = Image.open(os.path.join(MY, "pages", f"p-{n:02d}.png")).convert("RGBA")
    return _pages[n]
CROPS = {"cover": (1, (0, 0, 1278, 1792)), "from": (6, (90, 480, 1190, 590)), "shiftbox": (6, (90, 600, 1190, 850)),
         "goal": (6, (90, 860, 1190, 925)), "tiles": (6, (80, 1000, 1200, 1460)),
         "band": (14, (90, 150, 1200, 420)), "know": (14, (90, 390, 1200, 600)), "bars": (14, (90, 600, 1200, 1060)),
         "skills": (14, (90, 1100, 1200, 1600)), "routine": (15, (80, 160, 1200, 390)), "watch": (15, (80, 400, 1200, 800)),
         "tryone": (15, (80, 860, 1200, 1410)), "q1": (16, (90, 600, 1200, 1010)), "q2": (16, (90, 1040, 1200, 1430)),
         "c2": (13, (650, 225, 1190, 380)), "flag": (60, (90, 640, 1200, 760)), "mock": (7, (180, 500, 1130, 660)),
         "gapbox": (7, (80, 735, 1200, 1215)), "note": (7, (80, 1240, 1200, 1635))}
_cache = {}
def slice_(name, w):
    k = (name, int(w))
    if k not in _cache:
        n, b = CROPS[name]; im = page(n).crop(b); h = int(im.height * w / im.width)
        im = im.resize((int(w), h), Image.LANCZOS)
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 18, fill=255)
        im.putalpha(m); _cache[k] = im
    return _cache[k]
def show(fr, name, x, y, w, a=1.0, lift=0.0, reveal=None):
    """Paste a page slice with a soft shadow; lift (0..1) slides it up into place; reveal (0..1) wipes it in from the left."""
    if a <= 0: return None
    im = slice_(name, w); y = y + 40 * (1 - ease(lift)) if lift < 1 else y
    lay = layer()
    sw = im.width if reveal is None else max(40, int(im.width * min(1, max(0, reveal))))
    sh = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 36, sw + 30, im.height + 36), 22, fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(14)); lay.alpha_composite(sh, (int(x) - 30, int(y) - 30))
    if reveal is not None and reveal < 1:
        cut = im.copy(); arr = np.array(cut); xe = int(im.width * max(0, reveal)); arr[:, xe:, 3] = 0; cut = Image.fromarray(arr)
        lay.alpha_composite(cut, (int(x), int(y)))
    else:
        lay.alpha_composite(im, (int(x), int(y)))
    comp(fr, lay, a)
    return im.size
def ring(fr, box, t, t0, col=TURQ, a=1.0, r=16):
    u = appear(t, t0) * a
    if u <= 0: return
    pul = .5 + .5 * math.sin((t - t0) * 5)
    lay = layer(); d = ImageDraw.Draw(lay); x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), r, outline=col + (int(150 + 100 * pul),), width=6)
    comp(fr, lay, u)
def kicker(fr, t, text, title_runs):
    lay = layer(); d = ImageDraw.Draw(lay); header(d, text, title_runs); comp(fr, lay, appear(t, 0))

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    cov = slice_("cover", 430)
    u = appear(t, 0.1, 1.0)
    show(fr, "cover", 110, 230, 430, u, lift=u)
    if t > .8:   # light sweep across the cover
        s = (t - .8) / 1.6
        if 0 < s < 1:
            lay = layer(); d = ImageDraw.Draw(lay); x = 110 - 200 + s * 830
            d.polygon([(x, 230), (x + 90, 230), (x - 150, 830), (x - 240, 830)], fill=(255, 255, 255, 60))
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((110, 230, 540, 230 + cov.height), 18, fill=255)
            arr = np.array(lay); arr[..., 3] = (arr[..., 3] * (np.array(m) / 255)).astype(np.uint8); comp(fr, Image.fromarray(arr), 1)
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 210), ch, font=k, fill=TURQ); x += k.getlength(ch) + 2.5
    d.text((600, 250), "How this", font=F("Bold", 70), fill=WHITE); d.text((600, 340), "ThinkBook works", font=F("Bold", 70), fill=TURQ)
    d.text((602, 450), "Introduction Demo", font=F("Medium", 32), fill=DIM)
    comp(fr, lay, appear(t, .4, .6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 600, 560
    if t < c[2][0] - 0.2:
        rrect(d, (bx, by, bx + 540, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 30), fill=WHITE)
        draw_runs(d, bx + 30, by + 70, [("Atul Sir", F("Bold", 30), TURQ), (", your Thinking Mentor,", F("Medium", 30), WHITE)])
        d.text((bx + 30, by + 114), "has guided this tour.", font=F("Medium", 30), fill=WHITE)
        comp(fr, lay, appear(t, c[0][0] - 0.2, 0.35))
    else:
        rrect(d, (bx, by, bx + 540, by + 230), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "From", font=F("Medium", 28), fill=DIM)
        d.text((bx + 30, by + 62), "“What is the answer?”", font=F("Bold", 32), fill=WHITE)
        if t >= c[3][0] + 1.5:
            d.text((bx + 30, by + 118), "to", font=F("Medium", 28), fill=DIM)
            d.text((bx + 30, by + 154), "“How do I think it through?”", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))

NODES = [120, 336, 546, 756, 972]   # node centres (x) inside the Thinking Shift slice, page pixels
def sc_shift(fr, t, D, c):
    kicker(fr, t, "THE THINKING COACH", [B("From answers "), BT("to thinking")])
    W1 = 1500; s = W1 / 1100; x0 = 210
    a = appear(t, 0)
    dim = 1 - .6 * appear(t, c[1][0], .6)
    show(fr, "from", x0, 220, W1, a * dim, lift=appear(t, 0, .8))
    u = ease((t - c[1][0]) / .7)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); y = 220 + 110 * s / 2
        d.line((x0 + 150, y, x0 + 150 + (W1 - 300) * u, y), fill=(224, 69, 58), width=6); comp(fr, lay, dim)
    # the Thinking Shift box: wiped in node by node, the current node ringed
    if t >= c[1][0]:
        nd = [c[2 + k][0] for k in range(5)]
        rev = 0.12
        for k in range(5):
            if t >= nd[k]: rev = min(1, (NODES[k] + 160) / 1100)
        if t >= c[7][0] - .2: rev = 1
        show(fr, "shiftbox", x0, 420, W1, appear(t, c[1][0] + .2), lift=1, reveal=rev)   # lift=1: no 40 px slide, so the node rings line up (fixed 30 Nov 2026)
        for k in range(5):
            if nd[k] <= t < (nd[k + 1] if k < 4 else c[7][0]):
                cx = x0 + NODES[k] * s; cy = 420 + 115 * s
                ring(fr, (cx - 70, cy - 70, cx + 70, cy + 70), t, nd[k], TURQ, r=70)
    show(fr, "goal", x0, 420 + 250 * s + 60, W1, appear(t, c[7][0]), lift=appear(t, c[7][0], .8))

TILE = [(100, 1010, 375, 1235), (390, 1010, 660, 1235), (680, 1010, 950, 1235), (970, 1010, 1240, 1235),
        (100, 1260, 430, 1460), (480, 1260, 810, 1460), (850, 1260, 1190, 1460)]
PANEL = ["band", "know", "bars", "skills", "routine", "watch", "tryone"]
def sc_parts(fr, t, D, c):
    kicker(fr, t, "HOW TO USE THIS THINKBOOK", [B("Seven parts in "), BT("every exercise")])
    starts = [c[1][0], c[2][0], c[3][0], c[4][0], c[6][0], c[7][0], c[8][0]]
    p2 = c[9][0]
    if t < p2 + .3:
        g = 1 - appear(t, p2 - .2, .5); fl = layer()
        Wt = 740; s = Wt / 1120; tx, ty = 110, 300
        show(fl, "tiles", tx, ty, Wt, appear(t, 0), lift=appear(t, 0, .8))
        cur = -1
        for k in range(7):
            if t >= starts[k] - .1: cur = k
        if cur >= 0:
            b = TILE[cur]; box = (tx + (b[0] - 80) * s, ty + (b[1] - 1000) * s, tx + (b[2] - 80) * s, ty + (b[3] - 1000) * s)
            ring(fl, box, t, starts[cur], AMBER if cur == 5 else TURQ)
            # the matching slice of the real exercise opener
            for k in range(7):
                a = appear(t, starts[k], .5) * (1 - appear(t, starts[k + 1] - .25, .4) if k < 6 else 1)
                if k <= cur and a > 0: show(fl, PANEL[k], 880, 300, 930, a, lift=appear(t, starts[k], .7))
            if cur == 3 and t >= c[5][0]:
                lay = layer(); d = ImageDraw.Draw(lay)
                names = ["Bridge", "Starter", "Slicer", "Echo", "Vault", "Roots", "Translator"]
                for i, nm in enumerate(names):
                    v = appear(t, c[5][0] + .45 * i)
                    if v <= 0: continue
                    x = 880 + (i % 4) * 232; y = 900 + (i // 4) * 70
                    d.rounded_rectangle((x, y, x + 220, y + 56), 28, fill=MINT + (int(255 * v),)); d.text((x + 110, y + 28), nm, font=F("Bold", 24), fill=NAVY + (int(255 * v),), anchor="mm")
                comp(fl, lay, 1)
        comp(fr, fl, g)
    if t >= p2 - .2:
        show(fr, "q1", 260, 230, 1400, appear(t, p2), lift=appear(t, p2, .8))
        s = 1400 / 1110
        ring(fr, (260 + 10 * s, 230 + 175 * s, 260 + 1100 * s, 230 + 395 * s), t, c[10][0], TURQ)
        ring(fr, (260 + 10 * s, 230 + 370 * s, 260 + 760 * s, 230 + 400 * s), t, c[11][0], TURQ)
        pill(fr, c[11][0] + .5, t, (560, 830, 1360, 900), "The hints stop one step short. The last step is yours.", TURQ, INK, 28)

def sc_symbols(fr, t, D, c):
    kicker(fr, t, "TWO SYMBOLS TO LOOK FOR", [B("Watch out! and "), BT("the red flag")])
    s = 900 / 1110; qx, qy = 110, 240
    show(fr, "q2", qx, qy, 900, appear(t, c[1][0] - .2), lift=appear(t, c[1][0] - .2, .8))
    eb = (qx + 8 * s, qy + 50 * s, qx + 72 * s, qy + 128 * s)
    ring(fr, eb, t, c[1][0] + .3, AMBER, r=12)
    if t >= c[2][0]:
        u = ease((t - c[2][0]) / 1.2); lay = layer(); d = ImageDraw.Draw(lay)
        p0 = (eb[2] + 10, (eb[1] + eb[3]) / 2); p1 = (1090, 330)
        n = 40
        for i in range(int(n * u)):
            if i % 2: continue
            a0 = i / n; a1 = (i + 1) / n
            q0 = (p0[0] + (p1[0] - p0[0]) * a0, p0[1] + (p1[1] - p0[1]) * a0 - 120 * math.sin(math.pi * a0))
            q1 = (p0[0] + (p1[0] - p0[0]) * a1, p0[1] + (p1[1] - p0[1]) * a1 - 120 * math.sin(math.pi * a1))
            d.line((q0, q1), fill=AMBER + (255,), width=5)
        comp(fr, lay, 1)
        show(fr, "c2", 1100, 250, 700, appear(t, c[2][0] + 1.0), lift=appear(t, c[2][0] + 1.0, .7))
        ring(fr, (1100, 250, 1800, 250 + 155 * 700 / 540), t, c[2][0] + 1.6, AMBER)
        lay = layer(); d = ImageDraw.Draw(lay); d.text((1100, 470), "Chapter Summary · caution C2", font=F("Bold", 28), fill=AMBER + (255,)); comp(fr, lay, appear(t, c[2][0] + 1.6))
    if t >= c[3][0]:
        show(fr, "flag", 110, 760, 1300, appear(t, c[3][0]), lift=appear(t, c[3][0], .7))
        s2 = 1300 / 1110; ring(fr, (110 + 20 * s2, 760 + 60 * s2, 110 + 1090 * s2, 760 + 125 * s2), t, c[3][0] + .5, (224, 69, 58))
        pill(fr, c[4][0], t, (1450, 790, 1810, 860), "Read the note first", (255, 210, 205), (150, 30, 25), 26)

QR = Image.open(os.path.join(MY, "dummy_qr.png")).convert("RGBA")
def phone(d, x, y):
    d.rounded_rectangle((x, y, x + 250, y + 440), 36, fill=(16, 32, 48), outline=WHITE, width=4)
    d.rounded_rectangle((x + 16, y + 40, x + 234, y + 400), 18, fill=(245, 252, 253))
    d.rounded_rectangle((x + 95, y + 16, x + 155, y + 26), 5, fill=(70, 90, 110))
def sc_dyna(fr, t, D, c):
    kicker(fr, t, "24/7 ONLINE THINKING COACH", [B("Stuck? "), BT("Dyna is there")])
    cols = [(260, c[1][0], "Scan the Dyna QR"), (820, c[2][0], "Tap AI Tutoring"), (1380, c[3][0], "Pick a Thinking Question")]
    for k, (x, t0, lab) in enumerate(cols):
        u = appear(t, t0 - .2)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        if k < 2:
            phone(d, x, 210)
            if k == 0:
                q = QR.resize((180, 180)); lay.alpha_composite(q, (x + 35, 300))
                s_ = (t - t0) / 1.2
                if 0 < s_ < 1.5:
                    yy = 300 + 180 * (s_ % 1); d.line((x + 30, yy, x + 220, yy), fill=TURQ, width=5)
                d.text((x + 125, 510), "DEMO CODE", font=F("Bold", 20), fill=NAVY, anchor="mm")
            else:
                d.text((x + 125, 300), "Chapter 1 · Ex 1.1", font=F("Bold", 20), fill=NAVY, anchor="mm")
                d.text((x + 125, 340), "Q 3", font=F("Bold", 28), fill=NAVY, anchor="mm")
                pr = .5 + .5 * math.sin((t - t0) * 5)
                d.rounded_rectangle((x + 40, 420, x + 210, 480), 30, fill=NAVY); d.text((x + 125, 450), "AI TUTORING", font=F("Bold", 22), fill=WHITE, anchor="mm")
                if t > t0 + .6: d.ellipse((x + 150, 440, x + 190, 480), outline=TURQ + (int(120 + 120 * pr),), width=5)
        else:
            lay.alpha_composite(lq.DYNA.resize((260, 260)), (x, 240)); d.ellipse((x - 6, 234, x + 266, 506), outline=TURQ, width=6)
        d.text((x + 125 if k < 2 else x + 130, 680), lab, font=F("Bold", 30), fill=WHITE, anchor="mm")
        if k: arrow(d, (cols[k - 1][0] + 300, 430), (x - 50, 430), 1, TURQ + (255,))
        comp(fr, lay, u)
    if t >= c[3][0] + .8:
        show(fr, "mock", 260, 740, 1120, appear(t, c[3][0] + .8), lift=appear(t, c[3][0] + .8, .7))
    u = appear(t, c[4][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1420, 740, 1810, 930), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1450, 770), "DYNA · ROOTS", font=F("Bold", 22), fill=TURQ)
        d.text((1450, 810), "Does the sign survive", font=F("Medium", 26), fill=WHITE); d.text((1450, 845), "cubing? Try 2 and −2.", font=F("Medium", 26), fill=WHITE)
        comp(fr, lay, u)
    pill(fr, c[5][0], t, (1420, 960, 1810, 1025), "You finish it.", TURQ, INK, 32)

GAPB = [(80, 815, 480, 905), (540, 815, 1010, 905), (80, 975, 560, 1210), (585, 975, 1200, 1210)]
def sc_gap(fr, t, D, c):
    kicker(fr, t, "GAP ANALYSIS", [B("More than "), BT("a score")])
    W1 = 1400; s = W1 / 1120; x0, y0 = 260, 230
    show(fr, "gapbox", x0, y0, W1, appear(t, 0), lift=appear(t, 0, .8))
    for k in range(4):
        t0 = c[1 + k][0]; t1 = c[2 + k][0] if k < 3 else D
        if t0 <= t < t1 + 10:
            b = GAPB[k]; box = (x0 + (b[0] - 80) * s, y0 + (b[1] - 735) * s, x0 + (b[2] - 80) * s, y0 + (b[3] - 735) * s)
            ring(fr, box, t, t0, TURQ, a=1 - appear(t, t1 - .1, .3) if k < 3 else 1)
    if t >= c[3][0] + 1.0:   # a tiny report grows beside step 3
        lay = layer(); d = ImageDraw.Draw(lay); bx, by = x0, y0 + 500 * s + 30
        rrect(d, (bx, by, bx + 620, by + 170), fill=CARD + (240,), outline=TEAL + (255,), w=2)
        for i, (lab, v, col) in enumerate((("Correct", 7, TURQ), ("Incorrect", 2, (243, 162, 154)), ("Not attempted", 1, (201, 211, 220)))):
            u = ease((t - c[3][0] - 1.0 - .3 * i) / .6); y = by + 25 + i * 45
            d.text((bx + 25, y + 14), lab, font=F("Medium", 24), fill=WHITE, anchor="lm"); d.rounded_rectangle((bx + 230, y, bx + 230 + 40 * v * u, y + 28), 8, fill=col)
        comp(fr, lay, appear(t, c[3][0] + 1.0))
        pill(fr, c[3][0] + 2.4, t, (x0 + 650, y0 + 500 * s + 80, x0 + 1150, y0 + 500 * s + 140), "Concept for improvement", (253, 236, 234), (179, 38, 30), 26)

def sc_parents(fr, t, D, c):
    kicker(fr, t, "FOR PARENTS AND TEACHERS", [B("A note for "), BT("parents and teachers")])
    W1 = 1500; s = W1 / 1120; x0, y0 = 210, 240
    rev = 0.0
    im = slice_("note", W1); h = im.height
    u = appear(t, 0)
    if u > 0:
        # reveal top to bottom in step with the lines
        f = 0.25 if t < c[1][0] else .62 if t < c[2][0] else .8 if t < c[3][0] else 1.0
        cut = im.copy(); arr = np.array(cut); arr[int(h * f):, :, 3] = 0
        lay = layer(); lay.alpha_composite(Image.fromarray(arr), (x0, y0)); comp(fr, lay, u)
    ring(fr, (x0 + 10 * s, y0 + 320 * s, x0 + 1110 * s, y0 + 385 * s), t, c[3][0], TURQ)

def sc_close(fr, t, D, c):
    cov = slice_("cover", 400); u = appear(t, 0, .8)
    show(fr, "cover", (W - 400) / 2, 120 + 30 * (1 - u), 400, u)
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 120 + cov.height + 80), "Think first. Answer later.", font=F("Bold", 64), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, c[1][0], .6))

def sc_end(fr, t, D, c):
    comp(fr, lq.END.copy(), appear(t, 0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, shift=sc_shift, parts=sc_parts, symbols=sc_symbols, dyna=sc_dyna, gap=sc_gap,
               parents=sc_parents, close=sc_close, end=sc_end)

if __name__ == "__main__":
    os.chdir(MY)
    timeline, total = asyncio.run(lq.narration())
    json.dump(timeline, open("timeline.json", "w"), indent=1)
    print("total", round(total, 1), [(n, round(s, 1), round(d, 1)) for n, s, d, _ in timeline], flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        fracs = [float(v) for v in sys.argv[2:]] or [0.5, 0.97]
        for name, st, D, cues in timeline:
            for f_ in fracs:
                fr = BG.copy(); lq.DRAW[name](fr, D * f_, D, cues); fr.convert("RGB").save(f"still_{name}_{int(f_*100)}.png")
        sys.exit()
    lq.render(timeline, total)
    lq.sh("python3", os.path.join(MY, "..", "music.py") if os.path.exists(os.path.join(MY, "..", "music.py")) else os.path.join(MY, "music.py"), "voice.wav", "mix.wav")
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
          "-shortest", "IGCSE_AddMath_Introduction_Demo_v2.mp4")
    print("done", flush=True)
