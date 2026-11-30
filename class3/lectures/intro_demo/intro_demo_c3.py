"""Introduction Demo for the CBSE Computational Thinking ThinkBooks, Classes 3 to 8 (shown with Class 3 pages) (page 4 QR, "Scan to see how this ThinkBook
works"): how the ThinkBook works, following pages 4 and 5. Script: Class3_CT_Introduction_Demo_script.md (approved
30 Nov 2026). Uses sliced screenshots of the real book pages (pages/p-NN.png, rendered at 150 dpi from
Class3_CT_ThinkBook_Ch1_v13.pdf) and the renderer, voice and music of the IGCSE lectures
(igcse-addmath/lectures/ex1_1_q1/lecture_q1.py, ex1_2/lecture_ex12.py; copy them next to this file to build).
The Dyna QR shown on the phone is a dummy demo code. No answers appear anywhere."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, MY)
import lecture_ex12 as base
from lecture_ex12 import *
import lecture_q1 as lq
import ssl as _ssl, edge_tts.communicate as _ec   # newer edge-tts reads SSL_CTX (older: _SSL_CTX)
_ec.SSL_CTX = _ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
os.chdir(MY)
OUT = "CBSE_CT_Classes3-8_Introduction_Demo_v2.mp4"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this tour.", O, 550),
                L("In the next three minutes, see how your ThinkBook works.", O, 400),
                L("It turns, what is the answer, into, how did I work it out?", K, 1100)]),
 ("shift", 0.4, [L("Some children read a question, and just guess an answer.", O, 600),
                 L("This book helps you work it out instead.", K, 500), L("With four big thinking habits.", O, 400),
                 L("Break it down.", O, 250), L("Spot the pattern.", O, 250), L("See what is hidden.", O, 250),
                 L("And follow the steps.", O, 600),
                 L("Use your ThinkBook first, before your class talks about the answers.", K, 1000)]),
 ("parts", 0.4, [L("Every chapter opens with the same seven parts.", K, 500),
                 L("One. Atul Sir's guided lecture. Scan the QR, and watch it first.", O, 400),
                 L("Two. What you need to know. Tick what you already know.", O, 400),
                 L("Three. The C T skills this chapter tests.", O, 400),
                 L("Four. Die-na's thinking skills: two helpers for every question.", O, 400),
                 L("Five. My starting routine. Read, mark, write, check.", O, 400),
                 L("Six. Watch out! The tricky spots.", O, 400), L("Seven. Try one first, with Die-na.", O, 1000)]),
 ("eyes", 0.4, [L("Look for the eyes next to a question.", O, 400), L("They mean: slow down!", K, 300),
                L("There is a trap, and Watch out! tells you what it is.", O, 1000)]),
 ("turn", 0.4, [L("Now, every question works the same way.", O, 400), L("A. Try it on your own first.", O, 300),
                L("B. Stuck? Read Die-na's two thinking skills.", O, 300), L("C. Your turn: take the last step.", O, 300),
                L("D. Write your answer in the box.", O, 500), L("Die-na takes you close. The last step is yours!", K, 1100)]),
 ("dyna", 0.4, [L("Stuck, even late in the evening? Die-na is there.", O, 500), L("Scan the Die-na QR. A grown-up can help you.", O, 250),
                L("Tap A I tutoring.", O, 400), L("Die-na coaches you, up to the last step.", K, 300), L("You finish it.", K, 1000)]),
 ("gap", 0.4, [L("After the practice questions, Die-na looks deeper than a score.", O, 500), L("A. You submit your practice.", O, 250),
               L("B. Die-na reviews it.", O, 250), L("C. It finds the gap: the idea you need to work on.", O, 400),
               L("D. You get help for that idea, and practice picked just for you.", O, 1000)]),
 ("parents", 0.4, [L("A note for parents and teachers.", O, 300), L("Let the child try first, and give them a little time.", O, 400),
                   L("Read the thinking question aloud, and praise the thinking, not only the answer.", O, 500),
                   L("A wrong attempt is a step in learning.", K, 1100)]),
 ("close", 0.4, [L("Open Chapter 1, and remember:", O, 300), L("think first, answer later.", K, 2000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 3.5

# ---------------- page slices (150 dpi page pixels) ----------------
_pages = {}
def page(n):
    if n not in _pages:
        if isinstance(n, str) and n.startswith("cover"): _pages[n] = cover_for(int(n[5:]))
        else: _pages[n] = Image.open(os.path.join(MY, "pages", f"p-{n:02d}.png")).convert("RGBA")
    return _pages[n]

# The video serves Classes 3 to 8 (Atul, 30 Nov 2026): the cover's class badge counts 3, 4, 5, 6, 7, 8.
# The digit "3" is painted out (OpenCV inpaint over the badge's turquoise shade) and each class number is drawn
# in Poppins Bold white at the same height and centre (digit box measured on the 150 dpi page: x 1043-1104, y 469-561).
DIG = (1043, 469, 1104, 561)
def cover_for(d):
    import cv2
    base = np.array(Image.open(os.path.join(MY, "pages", "p-01.png")).convert("RGB"))
    m = np.zeros(base.shape[:2], np.uint8); x0, y0, x1, y1 = DIG
    reg = base[y0 - 6:y1 + 7, x0 - 8:x1 + 9]
    m[y0 - 6:y1 + 7, x0 - 8:x1 + 9] = (reg.min(2) > 120).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    im = Image.fromarray(cv2.inpaint(base, m, 9, cv2.INPAINT_TELEA)).convert("RGBA")
    h = y1 - y0 + 1; fb = F("Bold", 200).getbbox(str(d)); size = int(200 * h / (fb[3] - fb[1]))
    f = F("Bold", size); bb = f.getbbox(str(d)); cx = (x0 + x1) / 2
    ImageDraw.Draw(im).text((cx - (bb[0] + bb[2]) / 2, y0 - bb[1]), str(d), font=f, fill=(255, 255, 255))
    return im
CLASSES = [3, 4, 5, 6, 7, 8]
def show_cover(fr, x, y, w, a, t, t0, lift=1.0, step=1.1, flip=.3):
    """The cover with its class number counting 3 -> 8 (and round again) from t0; a quick cross-fade between numbers."""
    if t < t0: return show(fr, "cover3", x, y, w, a, lift=lift)
    k = int((t - t0) / step); u = ((t - t0) - k * step) / flip
    cur, nxt = CLASSES[k % 6], CLASSES[(k + 1) % 6]
    show(fr, f"cover{cur}", x, y, w, a, lift=lift)
    if (t - t0) - k * step > step - flip:
        show(fr, f"cover{nxt}", x, y, w, a * ease(((t - t0) - k * step - (step - flip)) / flip), lift=lift)
CROPS = {**{f"cover{d}": (f"cover{d}", (0, 0, 1278, 1792)) for d in range(3, 9)}, "cover": (1, (0, 0, 1278, 1792)),
         "from": (4, (95, 480, 1190, 566)), "topanel": (4, (95, 570, 1190, 865)), "when": (4, (95, 865, 1190, 940)),
         "tiles": (4, (95, 1040, 1190, 1480)),
         "band": (10, (60, 170, 1220, 370)), "know": (10, (90, 380, 1200, 590)), "bars": (10, (90, 600, 1200, 1060)),
         "skills": (10, (90, 1110, 1200, 1600)), "routine": (11, (90, 170, 1200, 390)), "watch": (11, (90, 405, 1200, 810)),
         "tryone": (11, (90, 840, 1200, 1420)), "q1": (12, (90, 600, 1200, 1060)), "prac": (18, (90, 450, 1200, 910)),
         "yourturn": (5, (95, 240, 1190, 660)), "gapbox": (5, (95, 920, 1190, 1385)), "note": (5, (95, 1395, 1190, 1660))}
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
        arr = np.array(im.copy()); xe = int(im.width * max(0, reveal)); arr[:, xe:, 3] = 0
        lay.alpha_composite(Image.fromarray(arr), (int(x), int(y)))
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
def box_in(crop, b, x, y, s):
    """A page-pixel box inside crop 'crop', drawn at (x, y) with scale s -> frame box."""
    ox, oy = CROPS[crop][1][:2]
    return (x + (b[0] - ox) * s, y + (b[1] - oy) * s, x + (b[2] - ox) * s, y + (b[3] - oy) * s)
def cw(crop): b = CROPS[crop][1]; return b[2] - b[0]

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    cov = slice_("cover", 430)
    u = appear(t, 0.1, 1.0)
    show_cover(fr, 110, 230, 430, u, t, 2.2, lift=u)
    if t > .8:
        s = (t - .8) / 1.6
        if 0 < s < 1:
            lay = layer(); d = ImageDraw.Draw(lay); x = 110 - 200 + s * 830
            d.polygon([(x, 230), (x + 90, 230), (x - 150, 830), (x - 240, 830)], fill=(255, 255, 255, 60))
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle((110, 230, 540, 230 + cov.height), 18, fill=255)
            arr = np.array(lay); arr[..., 3] = (arr[..., 3] * (np.array(m) / 255)).astype(np.uint8); comp(fr, Image.fromarray(arr), 1)
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 22); x = 600
    for ch in "CBSE CLASSES 3 TO 8 · COMPUTATIONAL THINKING":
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
        if t >= c[3][0] + 1.0:
            d.text((bx + 30, by + 118), "to", font=F("Medium", 28), fill=DIM)
            d.text((bx + 30, by + 154), "“How did I work it out?”", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))

HAB = [246, 507, 769, 1031]   # habit circle centres (page px, x; measured), centre y 714, radius 48
def sc_shift(fr, t, D, c):
    kicker(fr, t, "THE THINKING COACH", [B("From answers "), BT("to thinking")])
    W1 = 1500; s = W1 / cw("from"); x0 = 210
    dim = 1 - .6 * appear(t, c[1][0], .6)
    show(fr, "from", x0, 210, W1, appear(t, 0) * dim, lift=appear(t, 0, .8))
    u = ease((t - c[1][0]) / .7)
    if u > 0:   # strike through "read and guess"
        lay = layer(); d = ImageDraw.Draw(lay); y = 210 + 43 * s
        d.line((x0 + 90 * s, y, x0 + (90 + 450 * u) * s, y), fill=(224, 69, 58), width=6); comp(fr, lay, dim)
    if t >= c[1][0]:
        hd = [c[3 + k][0] for k in range(4)]
        rev = 0.18
        for k in range(4):
            if t >= hd[k]: rev = min(1, (HAB[k] - 95 + 170) / cw("topanel"))
        if t >= c[7][0] - .2: rev = 1
        show(fr, "topanel", x0, 355, W1, appear(t, c[1][0] + .2), lift=1, reveal=rev)   # lift=1: no slide, so the rings line up
        for k in range(4):
            if hd[k] <= t < (hd[k + 1] if k < 3 else c[7][0]):
                b = box_in("topanel", (HAB[k] - 52, 662, HAB[k] + 52, 766), x0, 355, s)
                ring(fr, b, t, hd[k], TURQ, r=int(60 * s) + 8)   # a circle round the habit icon
    show(fr, "when", x0, 355 + 295 * s + 25, W1, appear(t, c[7][0]), lift=appear(t, c[7][0], .8))
    ring(fr, (x0, 355 + 295 * s + 25, x0 + W1, 355 + 370 * s + 25), t, c[7][0] + .6, TURQ)

TILE = [(100, 1060, 370, 1240), (376, 1060, 640, 1240), (646, 1060, 914, 1240), (914, 1060, 1180, 1240),
        (100, 1300, 460, 1470), (470, 1300, 810, 1470), (840, 1300, 1180, 1470)]
PANEL = ["band", "know", "bars", "skills", "routine", "watch", "tryone"]
AMBER = (242, 163, 58)
def sc_parts(fr, t, D, c):
    kicker(fr, t, "HOW EACH CHAPTER IS ORGANISED", [B("Seven parts in "), BT("every chapter")])
    starts = [c[1 + k][0] for k in range(7)]
    Wt = 740; s = Wt / cw("tiles"); tx, ty = 110, 300
    show(fr, "tiles", tx, ty, Wt, appear(t, 0), lift=appear(t, 0, .8))
    cur = -1
    for k in range(7):
        if t >= starts[k] - .1: cur = k
    if cur >= 0:
        ring(fr, box_in("tiles", TILE[cur], tx, ty, s), t, starts[cur], AMBER if cur == 5 else TURQ)
        for k in range(7):
            a = appear(t, starts[k], .5) * (1 - appear(t, starts[k + 1] - .25, .4) if k < 6 else 1)
            if k <= cur and a > 0: show(fr, PANEL[k], 880, 260, 930, a, lift=appear(t, starts[k], .7))

def sc_eyes(fr, t, D, c):
    kicker(fr, t, "LOOK FOR THE EYES", [B("Slow down: "), BT("there is a trap")])
    s = 900 / cw("q1"); qx, qy = 110, 250
    show(fr, "q1", qx, qy, 900, appear(t, 0), lift=appear(t, 0, .8))
    eb = box_in("q1", (104, 668, 146, 712), qx, qy, s)
    ring(fr, eb, t, c[0][0] + .3, AMBER, r=14)
    if t >= c[2][0]:
        u = ease((t - c[2][0]) / 1.2); lay = layer(); d = ImageDraw.Draw(lay)
        p0 = (eb[2] + 10, (eb[1] + eb[3]) / 2); p1 = (1090, 380); n = 40
        for i in range(int(n * u)):
            if i % 2: continue
            a0 = i / n; a1 = (i + 1) / n
            q0 = (p0[0] + (p1[0] - p0[0]) * a0, p0[1] + (p1[1] - p0[1]) * a0 - 160 * math.sin(math.pi * a0))
            q1 = (p0[0] + (p1[0] - p0[0]) * a1, p0[1] + (p1[1] - p0[1]) * a1 - 160 * math.sin(math.pi * a1))
            d.line((q0, q1), fill=AMBER + (255,), width=5)
        comp(fr, lay, 1)
        sw = 760 / cw("watch")
        show(fr, "watch", 1100, 250, 760, appear(t, c[2][0] + 1.0), lift=appear(t, c[2][0] + 1.0, .7))
        ring(fr, box_in("watch", (100, 532, 1190, 572), 1100, 250, sw), t, c[2][0] + 1.6, AMBER, r=10)
        lay = layer(); d = ImageDraw.Draw(lay)
        d.text((1100, 250 + 405 * sw + 30), "Watch out! · Question 1", font=F("Bold", 30), fill=AMBER + (255,)); comp(fr, lay, appear(t, c[2][0] + 1.6))

YT_TAGS = [(98, 296, 128, 326), (98, 414, 128, 444), (98, 598, 128, 628), (744, 366, 774, 396)]   # A, B, C, D on the card
YT_CARDS = [(790, 290, 1180, 364), (790, 380, 1180, 444), (790, 456, 1180, 524), (790, 540, 1180, 610)]
YT_PART = [(100, 280, 760, 400), (130, 405, 760, 600), (130, 595, 760, 630), (740, 360, 790, 400)]
def sc_turn(fr, t, D, c):
    kicker(fr, t, "EVERY QUESTION", [B("Your turn: "), BT("the last step is yours")])
    W1 = 1560; s = W1 / cw("yourturn"); x0, y0 = 180, 220
    dim = 1 - .7 * appear(t, c[5][0] + .2, .6)
    show(fr, "yourturn", x0, y0, W1, appear(t, 0) * dim, lift=appear(t, 0, .8))
    for k in range(4):
        t0 = c[1 + k][0]; t1 = c[2 + k][0]
        if t0 <= t:
            a = (1 - appear(t, t1 - .1, .3)) * dim
            ring(fr, box_in("yourturn", YT_PART[k], x0, y0, s), t, t0, TURQ, a=a, r=12)
            ring(fr, box_in("yourturn", YT_CARDS[k], x0, y0, s), t, t0, TURQ, a=a, r=18)
    if t >= c[5][0] + .2:   # the practice questions look exactly the same
        show(fr, "prac", 360, 250, 1200, appear(t, c[5][0] + .3), lift=appear(t, c[5][0] + .3, .7))
        lay = layer(); d = ImageDraw.Draw(lay)
        d.text((W / 2, 250 + 460 * 1200 / cw("prac") + 40), "Practice questions work the same way", font=F("Bold", 30), fill=TURQ + (255,), anchor="mm")
        comp(fr, lay, appear(t, c[5][0] + .6))
    pill(fr, c[5][0] + 1.0, t, (560, 960, 1360, 1030), "Dyna takes you close. The last step is yours!", TURQ, INK, 28)

QR = Image.open(os.path.join(MY, "dummy_qr.png")).convert("RGBA")
def phone(d, x, y):
    d.rounded_rectangle((x, y, x + 250, y + 440), 36, fill=(16, 32, 48), outline=WHITE, width=4)
    d.rounded_rectangle((x + 16, y + 40, x + 234, y + 400), 18, fill=(245, 252, 253))
    d.rounded_rectangle((x + 95, y + 16, x + 155, y + 26), 5, fill=(70, 90, 110))
def sc_dyna(fr, t, D, c):
    kicker(fr, t, "24/7 ONLINE THINKING COACH SUPPORT", [B("Stuck? "), BT("Dyna is there")])
    cols = [(260, c[1][0], "Scan the Dyna QR"), (820, c[2][0], "Tap AI tutoring"), (1380, c[3][0], "Dyna coaches you")]
    for k, (x, t0, lab) in enumerate(cols):
        u = appear(t, t0 - .2)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        if k < 2:
            phone(d, x, 210)
            if k == 0:
                lay.alpha_composite(QR.resize((180, 180)), (x + 35, 300))
                s_ = (t - t0) / 1.2
                if 0 < s_ < 1.5:
                    yy = 300 + 180 * (s_ % 1); d.line((x + 30, yy, x + 220, yy), fill=TURQ, width=5)
                d.text((x + 125, 510), "DEMO CODE", font=F("Bold", 20), fill=NAVY, anchor="mm")
                d.text((x + 125, 730), "A grown-up can help you scan", font=F("Medium", 24), fill=DIM, anchor="mm")
            else:
                d.text((x + 125, 300), "Chapter 1", font=F("Bold", 22), fill=NAVY, anchor="mm")
                d.text((x + 125, 340), "Question 12", font=F("Bold", 26), fill=NAVY, anchor="mm")
                pr = .5 + .5 * math.sin((t - t0) * 5)
                d.rounded_rectangle((x + 40, 420, x + 210, 480), 30, fill=NAVY); d.text((x + 125, 450), "AI TUTORING", font=F("Bold", 22), fill=WHITE, anchor="mm")
                if t > t0 + .6: d.ellipse((x + 150, 440, x + 190, 480), outline=TURQ + (int(120 + 120 * pr),), width=5)
        else:
            lay.alpha_composite(lq.DYNA.resize((260, 260)), (x, 240)); d.ellipse((x - 6, 234, x + 266, 506), outline=TURQ, width=6)
        d.text((x + 125 if k < 2 else x + 130, 680), lab, font=F("Bold", 30), fill=WHITE, anchor="mm")
        if k: arrow(d, (cols[k - 1][0] + 300, 430), (x - 50, 430), 1, TURQ + (255,))
        comp(fr, lay, u)
    u = appear(t, c[3][0] + .5)
    if u > 0:   # a hint bubble, never the answer (Question 12, Vault)
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1200, 790, 1810, 960), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1230, 815), "DYNA · VAULT", font=F("Bold", 22), fill=TURQ)
        d.text((1230, 855), "Vowels are A, E, I, O, U.", font=F("Medium", 28), fill=WHITE); d.text((1230, 895), "Circle them and count.", font=F("Medium", 28), fill=WHITE)
        comp(fr, lay, u)
    pill(fr, c[4][0], t, (1200, 985, 1810, 1050), "You finish it.", TURQ, INK, 32)

GAPB = [(100, 1010, 490, 1090), (575, 1010, 975, 1090), (100, 1165, 525, 1375), (580, 1165, 1170, 1375)]
def sc_gap(fr, t, D, c):
    kicker(fr, t, "GAP ANALYSIS", [B("More than "), BT("a score")])
    W1 = 1400; s = W1 / cw("gapbox"); x0, y0 = 260, 215
    show(fr, "gapbox", x0, y0, W1, appear(t, 0), lift=appear(t, 0, .8))
    for k in range(4):
        t0 = c[1 + k][0]; t1 = c[2 + k][0] if k < 3 else D
        if t0 <= t:
            ring(fr, box_in("gapbox", GAPB[k], x0, y0, s), t, t0, TURQ, a=1 - appear(t, t1 - .1, .3) if k < 3 else 1)
    hb = y0 + 465 * s + 20
    if t >= c[3][0] + .6:   # a tiny report: ticks, crosses, blanks, then the concept to improve
        lay = layer(); d = ImageDraw.Draw(lay); bx, by = x0, hb
        rrect(d, (bx, by, bx + 640, by + 150), fill=CARD + (240,), outline=TEAL + (255,), w=2)
        for i, (lab, v, col) in enumerate((("Right", 7, TURQ), ("Wrong", 2, (243, 162, 154)), ("Not tried", 1, (201, 211, 220)))):
            u = ease((t - c[3][0] - .6 - .3 * i) / .6); y = by + 22 + i * 40
            d.text((bx + 25, y + 13), lab, font=F("Medium", 24), fill=WHITE, anchor="lm"); d.rounded_rectangle((bx + 200, y, bx + 200 + 40 * v * u, y + 26), 8, fill=col)
        comp(fr, lay, appear(t, c[3][0] + .6))
        pill(fr, c[3][0] + 2.0, t, (x0 + 680, hb + 40, x0 + 1400, hb + 110), "Concept to improve: Letter-Number Coding", MINT, NAVY, 26)

def sc_parents(fr, t, D, c):
    kicker(fr, t, "FOR PARENTS AND TEACHERS", [B("A note for "), BT("parents and teachers")])
    W1 = 1500; s = W1 / cw("note"); x0, y0 = 210, 300
    im = slice_("note", W1); h = im.height
    u = appear(t, 0)
    if u > 0:
        f = 0.3 if t < c[1][0] else .7 if t < c[3][0] else 1.0
        arr = np.array(im.copy()); arr[int(h * f):, :, 3] = 0
        lay = layer(); lay.alpha_composite(Image.fromarray(arr), (x0, y0)); comp(fr, lay, u)
    ring(fr, box_in("note", (110, 1585, 1175, 1645), x0, y0, s), t, c[3][0], TURQ)

def sc_close(fr, t, D, c):
    cov = slice_("cover", 400); u = appear(t, 0, .8)
    show_cover(fr, (W - 400) / 2, 110 + 30 * (1 - u), 400, u, t, 0.6, step=0.9)
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 110 + cov.height + 80), "Think first. Answer later.", font=F("Bold", 64), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, c[1][0], .6))

def sc_end(fr, t, D, c):
    comp(fr, lq.END.copy(), appear(t, 0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, shift=sc_shift, parts=sc_parts, eyes=sc_eyes, turn=sc_turn, dyna=sc_dyna, gap=sc_gap,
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
    lq.sh("python3", os.path.join(MY, "music.py"), "voice.wav", "mix.wav")
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
          "-shortest", OUT)
    print("done", flush=True)
