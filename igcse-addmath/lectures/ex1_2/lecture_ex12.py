"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.2 (functions, domain and range): concept-led lecture.
Atul Sir's guided lecture · Exercise 1.2. Script: IGCSE_AddMath_Ex1.2_lecture_script.md (approved 29 Nov 2026).
Reuses the helpers and renderer of ../q1/lecture_q1.py. Worked examples are outside the exercise, the Try-one-first
warm-up and the practice questions; exercise questions only get pointers, never answers.
Amber (caution colours) is used only on the Watch out! slide."""
import os, sys, math, asyncio, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "q1"))
import lecture_q1 as lq
from lecture_q1 import *          # helpers, palette, fonts
MYDIR = os.path.dirname(os.path.abspath(__file__)); os.chdir(MYDIR)

O = ("-4%", "+0Hz"); K = ("-12%", "-2Hz"); Q = ("-10%", "+3Hz"); A = ("+6%", "+1Hz"); Wm = ("+2%", "+3Hz")
CURVE = (70, 190, 235); HL = TURQ; INK = (6, 30, 48)
AMBER = (242, 163, 58); CREAM = (255, 244, 224); TINT = (252, 227, 176)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.2, we answer one big question.", O, 300), L("Which outputs can a function give?", Q, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. A function gives each input exactly one output.", K, 600),
                L("Two. The domain is the inputs. The range is the outputs.", O, 300),
                L("For two x, with x from one to three,", A, 250), L("the outputs run from two to six.", K, 600),
                L("Three. Completing the square.", O, 300), L("A square is never negative.", K, 600),
                L("Four. If a graph only rises, or only falls,", O, 250),
                L("its two end points give the smallest and largest outputs.", K, 1000)]),
 ("quad", 0.4, [L("Concept one: the smallest or largest value of a quadratic.", O, 500),
                L("Take f of x equals x squared, minus six x, plus eleven, for every real x.", O, 400),
                L("Read the rule and the domain. Every real x is allowed.", O, 400),
                L("Now find the turning point. Complete the square.", O, 300),
                L("It becomes x minus three, all squared, plus two.", A, 500),
                L("The square is never negative.", K, 300),
                L("Its smallest value is zero, when x is three.", O, 300),
                L("So the smallest output is two.", K, 400),
                L("Write the range with f of x: f of x is greater than or equal to two.", K, 1000),
                L("Now change only the domain. Allow x greater than or equal to five.", O, 400),
                L("The turning point, at three, is outside the domain.", O, 300),
                L("So the curve starts at x equals five, where f is six, and only rises.", O, 400),
                L("The range is now f of x, greater than or equal to six.", K, 600),
                L("Same rule, new domain, new range.", K, 1000),
                L("A minus sign in front turns the valley into a hill.", O, 300),
                L("Take eight, minus x minus one, all squared, for x from minus one to four.", O, 400),
                L("The top of the hill is at x equals one: the value is eight.", O, 400),
                L("Now check both ends.", O, 300),
                L("At minus one, f is four. At four, f is minus one.", A, 400),
                L("The far end goes lower.", K, 300),
                L("So the range runs from minus one to eight.", K, 1000),
                L("Atul Sir's expert tip: check the turning point and both ends, every time.", K, 1100)]),
 ("line", 0.4, [L("Concept two: straight lines.", O, 500), L("A straight line never turns.", K, 300),
                L("So only the two end points matter.", O, 500),
                L("Take f of x equals five, minus three x, for x from zero to two.", O, 400),
                L("At zero, f is five. At two, f is minus one.", A, 400),
                L("This line falls. The bigger input gives the smaller output.", K, 400),
                L("So write the smaller value first: minus one, up to five.", K, 600),
                L("Which way does your line go: up, or down?", Q, 1500)]),
 ("types", 0.4, [L("Concept three: sketch the curve on its domain, then read the range.", O, 500),
                 L("Take x squared, for x from minus two to four.", O, 400), L("The ends give four, and sixteen.", A, 400),
                 L("But is four the smallest output?", Q, 1500),
                 L("No. The bottom of the U is inside the domain, at zero.", K, 400),
                 L("So the range runs from zero to sixteen.", K, 600),
                 L("Now ten over x, for x from one to five.", O, 400),
                 L("This curve only falls, so its ends are enough:", O, 250), L("from two, up to ten.", K, 600),
                 L("Ask first: does the curve turn inside the domain?", Q, 1100)]),
 ("defn", 0.4, [L("Concept four: which mappings are functions?", O, 500),
                L("Remember the three kinds from Exercise 1.1.", O, 400),
                L("One-one: one output for each input. A function.", O, 400),
                L("Many-one: inputs may share an output, but each still has one. A function.", O, 500),
                L("One-many: four goes to two, and to minus two.", A, 300),
                L("One input, two outputs. Not a function.", K, 1000)]),
 ("root", 0.4, [L("Concept five: the square root.", O, 500),
                L("The square root sign means the root that is not negative.", K, 600),
                L("Take one, plus the root of x plus four, for x greater than or equal to minus four.", O, 400),
                L("At x equals minus four, the root is zero, so f is one.", A, 400),
                L("As x grows, the root grows, with no top.", O, 400),
                L("So f of x is greater than or equal to one.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question two c: a falling line. The bigger input gives the smaller output.", O, 700),
                 L("Question two d, and question seven: the turning point may lie inside the domain.", O, 300),
                 L("Check it, not only the ends.", O, 700),
                 L("Questions four and five: write the range with f of x, not with x.", O, 700),
                 L("Question six: see where the domain starts, compared with the turning point.", O, 700),
                 L("And in question seven, the two ends are not equally far from the top.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500),
                L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0

# ---------------- helpers ----------------
MINUS = "−"
def F_(k, size):
    return F("Italic", size) if k == "i" else DJ(int(size * .9)) if k == "s" else F("Medium", size) if k == "n" else F("Bold", size)
def mtext(d, x, y, parts, size, col=WHITE):
    """parts: (text, kind) with i italic, s DejaVu symbol, n medium, b bold; 'r' = square root over the next text."""
    for p, k in parts:
        if k == "r":   # radical sign + overlined radicand
            f = DJ(int(size * 1.0)); d.text((x, y + int(size * .06)), "√", font=f, fill=col); x0 = x + f.getlength("√") - 2
            xe = x0
            for q, kk in p: xe = mtext(d, xe, y, [(q, kk)], size, col)
            d.line((x0, y + int(size * .12), xe + 4, y + int(size * .12)), fill=col, width=max(2, size // 18)); x = xe + 6
            continue
        f = F_(k, size); dy = int(size * .10) if k == "s" else 0
        d.text((x, y + dy), p, font=f, fill=col); x += f.getlength(p)
    return x
def mwidth(parts, size):
    from PIL import ImageDraw as _D
    im = Image.new("RGBA", (10, 10)); return mtext(ImageDraw.Draw(im), 0, 0, parts, size)
def hdr(fr, t, kicker, runs): lay = layer(); d = ImageDraw.Draw(lay); header(d, kicker, runs); comp(fr, lay, appear(t, 0))
def B(s): return (s, F("Bold", 46), WHITE)
def BT(s): return (s, F("Bold", 46), TURQ)
def pill(fr, t0, t, box, text, fill=TURQ, col=INK, size=30):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); rrect(d, box, fill=fill + (255,), r=(box[3] - box[1]) // 2)
    d.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), text, font=F("Bold", size), fill=col, anchor="mm"); comp(fr, lay, u)
def card(fr, t0, t, box, parts, size=52, sub=None, outline=TURQ):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); rrect(d, box, fill=CARD + (240,), outline=outline + (255,), w=3)
    mtext(d, box[0] + 34, box[1] + 22, parts, size)
    if sub: d.text((box[0] + 34, box[3] - 46), sub, font=F("Medium", 26), fill=DIM)
    comp(fr, lay, u)
def tip(fr, t0, t, box, label, text, size=32):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); rrect(d, box, fill=CARD + (240,), outline=TURQ + (255,), w=3)
    d.text((box[0] + 34, (box[1] + box[3]) / 2), label, font=F("Bold", size), fill=TURQ, anchor="lm")
    d.text((box[0] + 50 + F("Bold", size).getlength(label), (box[1] + box[3]) / 2), text, font=F("Medium", size), fill=WHITE, anchor="lm")
    comp(fr, lay, u)

class Axes:
    def __init__(s, ox, oy, sx, sy, xr, yr, step=1): s.ox, s.oy, s.sx, s.sy, s.xr, s.yr, s.step = ox, oy, sx, sy, xr, yr, step
    def P(s, x, y): return (s.ox + x * s.sx, s.oy - y * s.sy)
    def draw(s, fr, a, ticks=()):
        if a <= 0: return
        lay = layer(); d = ImageDraw.Draw(lay)
        for gx in range(math.ceil(s.xr[0]), math.floor(s.xr[1]) + 1): d.line((*s.P(gx, s.yr[0]), *s.P(gx, s.yr[1])), fill=(30, 66, 90, 255), width=1)
        gy = math.ceil(s.yr[0] / s.step) * s.step
        while gy <= s.yr[1]: d.line((*s.P(s.xr[0], gy), *s.P(s.xr[1], gy)), fill=(30, 66, 90, 255), width=1); gy += s.step
        d.line((*s.P(s.xr[0] - .3, 0), *s.P(s.xr[1] + .3, 0)), fill=WHITE, width=3); d.line((*s.P(0, s.yr[0] - .2), *s.P(0, s.yr[1] + .3)), fill=WHITE, width=3)
        d.text(s.P(s.xr[1] + .45, 0), "x", font=F("Italic", 30), fill=WHITE, anchor="lm"); d.text((s.P(0, 0)[0] + 12, s.P(0, s.yr[1])[1] - 8), "y", font=F("Italic", 30), fill=WHITE, anchor="ls")
        for (tx, ty, lab) in ticks:
            X, Y = s.P(tx, ty)
            if ty == 0: d.text((X, Y + 10), lab, font=F("Medium", 22), fill=DIM, anchor="mt")
            else: d.text((X - 12, Y), lab, font=F("Medium", 22), fill=DIM, anchor="rm")
        comp(fr, lay, a)
    def curve(s, fr, f, x0, x1, u, col=CURVE, w=6, alpha=1.0):
        if u <= 0 or alpha <= 0: return
        n = 240; xe = x0 + (x1 - x0) * min(1, u); pts = [s.P(x0 + (xe - x0) * i / n, f(x0 + (xe - x0) * i / n)) for i in range(n + 1)]
        lay = layer(); ImageDraw.Draw(lay).line(pts, fill=col + (255,), width=w, joint="curve"); comp(fr, lay, alpha)
    def dash_h(s, fr, y, x0, x1, a=1.0, col=HL):
        if a <= 0: return
        lay = layer(); d = ImageDraw.Draw(lay); X0, Y = s.P(x0, y); X1, _ = s.P(x1, y); x = min(X0, X1); xe = max(X0, X1)
        while x < xe: d.line((x, Y, min(x + 18, xe), Y), fill=col + (255,), width=3); x += 30
        comp(fr, lay, a)
    def dot(s, fr, x, y, a=1.0, col=HL, label=None, side="r"):
        if a <= 0: return
        lay = layer(); d = ImageDraw.Draw(lay); X, Y = s.P(x, y); r = 13
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=col + (255,), outline=WHITE + (255,), width=3)
        if label:
            if side == "r": d.text((X + 22, Y - 4), label, font=F("Bold", 28), fill=WHITE, anchor="lm")
            elif side == "l": d.text((X - 22, Y - 4), label, font=F("Bold", 28), fill=WHITE, anchor="rm")
            elif side == "u": d.text((X, Y - 24), label, font=F("Bold", 28), fill=WHITE, anchor="ms")
            else: d.text((X, Y + 24), label, font=F("Bold", 28), fill=WHITE, anchor="mt")
        comp(fr, lay, a)
    def shade_y(s, fr, y0, y1, a=1.0, arrow_up=False):
        """Highlight the range on the y-axis: a thick turquoise bar from y0 to y1."""
        if a <= 0: return
        lay = layer(); d = ImageDraw.Draw(lay); X, Y0 = s.P(0, y0); _, Y1 = s.P(0, y1)
        d.rounded_rectangle((X - 9, Y1, X + 9, Y0), 9, fill=TURQ + (220,))
        if arrow_up: d.polygon([(X - 18, Y1 + 6), (X + 18, Y1 + 6), (X, Y1 - 22)], fill=TURQ + (255,))
        comp(fr, lay, a)
    def fade_left(s, fr, f, x0, x1, a):   # grey ghost of a removed part
        s.curve(fr, f, x0, x1, 1, col=(70, 95, 115), w=5, alpha=a)

ROUT = ["READ", "FIND", "SKETCH", "WRITE"]
def routine(fr, t, lit, x=1040, y=168):
    """The opener's starting routine; chips light up in turn (lit = list of start times)."""
    lay = layer(); d = ImageDraw.Draw(lay)
    for k, w in enumerate(ROUT):
        on = lit[k] is not None and t >= lit[k]; bx = x + k * 205
        rrect(d, (bx, y, bx + 190, y + 56), fill=(TURQ if on else CARD) + (255,), outline=TURQ + (255,), w=2, r=28)
        d.text((bx + 95, y + 28), w, font=F("Bold", 26), fill=INK if on else DIM, anchor="mm")
    comp(fr, lay, appear(t, 0.3))

# ---------------- scenes ----------------
CHIPS = ["Quadratics", "Straight lines", "Other curves", "Is it a function?", "Square root"]
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.2", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "Domain and range", font=F("Bold", 84), fill=TURQ)
    d.text((112, 440), "Atul Sir's guided lecture · Exercise 1.2", font=F("Medium", 34), fill=WHITE)
    d.text((112, 492), "Chapter 1 · Functions", font=F("Medium", 30), fill=DIM)
    comp(fr, lay, appear(t, 0.1, 0.6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 110, 760
    if t < c[2][0] - 0.2:
        rrect(d, (bx, by, bx + 560, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 32), fill=WHITE)
        draw_runs(d, bx + 30, by + 72, [("Atul Sir", F("Bold", 32), TURQ), (", your Thinking Mentor,", F("Medium", 32), WHITE)])
        d.text((bx + 30, by + 118), "has guided this lesson.", font=F("Medium", 32), fill=WHITE)
        comp(fr, lay, appear(t, c[0][0] - 0.2, 0.35))
    else:
        rrect(d, (bx, by, bx + 640, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "One big question:", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "Which outputs can a function give?", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(CHIPS):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 600, x + w, 660), fill=MINT + (255,), r=30); d.text((x + w / 2, 630), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def need_card(fr, t, t0, box, n, title):
    u = appear(t, t0)
    if u <= 0: return None
    lay = layer(); d = ImageDraw.Draw(lay); rrect(d, box, fill=CARD + (240,), outline=TURQ + (255,), w=3)
    d.ellipse((box[0] + 26, box[1] + 24, box[0] + 76, box[1] + 74), fill=TURQ); d.text((box[0] + 51, box[1] + 49), str(n), font=F("Bold", 28), fill=INK, anchor="mm")
    d.text((box[0] + 96, box[1] + 49), title, font=F("Bold", 32), fill=WHITE, anchor="lm")
    comp(fr, lay, u); return u

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    # 1 function
    if need_card(fr, t, c[1][0] - .1, (110, 220, 940, 560), 1, "A function"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for cx in (300, 640): d.ellipse((cx - 70, 320, cx + 70, 520), outline=TEAL, width=3, fill=CARD)
        ins = [(300, 360), (300, 420), (300, 480)]; outs = [(640, 380), (640, 460)]
        for p in ins: d.ellipse((p[0] - 10, p[1] - 10, p[0] + 10, p[1] + 10), fill=WHITE)
        for p in outs: d.ellipse((p[0] - 10, p[1] - 10, p[0] + 10, p[1] + 10), fill=TURQ)
        for k, (i, j) in enumerate([(0, 0), (1, 0), (2, 1)]):
            arrow(d, (ins[i][0] + 14, ins[i][1]), (outs[j][0] - 16, outs[j][1]), ease((t - c[1][0] - .3 * k) / .6), WHITE + (255,), 4)
        d.text((790, 405), "one arrow", font=F("Medium", 22), fill=TURQ, anchor="lm"); d.text((790, 435), "from each", font=F("Medium", 22), fill=TURQ, anchor="lm"); d.text((790, 465), "input", font=F("Medium", 22), fill=TURQ, anchor="lm")
        comp(fr, lay, appear(t, c[1][0]))
    # 2 domain and range: f(x) = 2x, 1 <= x <= 3
    if need_card(fr, t, c[2][0] - .1, (980, 220, 1810, 560), 2, "Domain and range"):
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 1010, 300, [("f(", "n"), ("x", "i"), (") = 2", "n"), ("x", "i"), (",  1 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 3", "n")], 36)
        def bar(y, a, b, lo, hi, lab, col, u):
            X0 = 1060 + (a - 0) * 95; X1 = 1060 + (b - 0) * 95
            d.line((1060, y, 1060 + 7 * 95, y), fill=DIM, width=2)
            for v in range(0, 8): d.text((1060 + v * 95, y + 14), str(v), font=F("Medium", 20), fill=DIM, anchor="mt")
            if u > 0: d.line((X0, y, X0 + (X1 - X0) * u, y), fill=col, width=12)
            d.text((1035, y), lab, font=F("Bold", 24), fill=col, anchor="rm")
        bar(400, 1, 3, 1, 3, "x", WHITE, ease((t - c[3][0]) / .8))
        bar(490, 2, 6, 2, 6, "f(x)", TURQ, ease((t - c[4][0]) / .8))
        comp(fr, lay, appear(t, c[2][0]))
    # 3 completing the square
    if need_card(fr, t, c[5][0] - .1, (110, 600, 940, 940), 3, "Completing the square"):
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 150, 700, [("x", "i"), ("² ", "n"), (MINUS + " 6", "n"), ("x", "i"), (" + 11", "n")], 44)
        u = appear(t, c[5][0] + .9)
        if u > 0:
            l2 = layer(); d2 = ImageDraw.Draw(l2); mtext(d2, 150, 770, [("= (", "n"), ("x", "i"), (" " + MINUS + " 3)", "n"), ("²", "n"), (" + 2", "n")], 44, TURQ); comp(lay, l2, u)
        u = appear(t, c[6][0])
        if u > 0:
            l2 = layer(); d2 = ImageDraw.Draw(l2); rrect(d2, (560, 845, 900, 910), fill=MINT + (255,), r=32)
            mtext(d2, 585, 852, [("(square) ", "b"), ("≥", "s"), (" 0", "b")], 32, NAVY); comp(lay, l2, u)
        comp(fr, lay, appear(t, c[5][0]))
    # 4 rising or falling
    if need_card(fr, t, c[7][0] - .1, (980, 600, 1810, 940), 4, "Rising or falling"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for k, (p0, p1) in enumerate((((1040, 900), (1340, 720)), ((1450, 720), (1750, 900)))):
            u = ease((t - c[7][0] - .4 * k) / .7); d.line((p0[0], p0[1], p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u), fill=CURVE, width=6)
            g = appear(t, c[8][0])
            if g > 0:
                for p in (p0, p1): d.ellipse((p[0] - 14, p[1] - 14, p[0] + 14, p[1] + 14), fill=TURQ + (int(255 * g),), outline=WHITE + (int(255 * g),), width=3)
        comp(fr, lay, appear(t, c[7][0]))

def sc_quad(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Smallest or largest value of a "), BT("quadratic")])
    A = Axes(300, 880, 95, 46, (-2, 7), (-2, 12), 2)
    ticks = [(v, 0, str(v)) for v in (1, 3, 5)] + [(0, v, str(v)) for v in (2, 4, 6, 8, 10)]
    A.draw(fr, appear(t, .1, .6), ticks)
    p3 = c[14][0]
    f1 = lambda x: x * x - 6 * x + 11; f2 = lambda x: 8 - (x - 1) ** 2
    routine(fr, t, [c[2][0], c[3][0], c[11][0], c[8][0]] if t < p3 else [c[15][0], c[16][0], c[17][0], c[20][0]])
    if t < p3 + .4:
        g = 1 - appear(t, p3, .5)
        # phase 1 and 2: valley
        left = 1 - .8 * appear(t, c[9][0] + .3, .8)
        A.curve(fr, f1, 0.55, 5, ease((t - c[1][0]) / 1.4), alpha=min(left, g) if True else g)
        A.curve(fr, f1, 5, 6.45, ease((t - c[1][0] - 1.2) / .6), alpha=g)
        card(fr, c[1][0] - .1, t, (1040, 260, 1810, 360), [("f(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), ("² " + MINUS + " 6", "n"), ("x", "i"), (" + 11", "n")], 46)
        if t >= c[4][0]:
            card(fr, c[4][0], t, (1040, 380, 1810, 480), [("= (", "n"), ("x", "i"), (" " + MINUS + " 3)² + 2", "n")], 46)
        pill(fr, c[5][0], t, (1040, 500, 1420, 560), "(x − 3)² is never negative", MINT, NAVY, 24)
        if t < c[9][0] + .3:
            A.dot(fr, 3, 2, appear(t, c[6][0]) * g, label="(3, 2)", side="d")
            A.dash_h(fr, 2, 0, 3, appear(t, c[7][0]) * g)
            A.shade_y(fr, 2, 12, appear(t, c[8][0]) * g, True)
            pill(fr, c[8][0], t, (1040, 600, 1500, 670), "f(x) ≥ 2", TURQ, INK, 34)
        else:
            u = appear(t, c[9][0])
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1040, 600, 1500, 670), fill=(245, 252, 253, 255), r=35)
            mtext(d, 1080, 608, [("Domain: ", "b"), ("x", "i"), (" ≥ 5", "s")], 36, NAVY); comp(fr, lay, u * g)
            A.dash_h(fr, 0, 5, 5.01, 0)
            lay = layer(); d = ImageDraw.Draw(lay); X, Y0 = A.P(5, -2); _, Y1 = A.P(5, 12)
            yy = Y1
            while yy < Y0: d.line((X, yy, X, min(yy + 16, Y0)), fill=WHITE + (180,), width=3); yy += 28
            comp(fr, lay, u * g)
            A.dot(fr, 3, 2, appear(t, c[10][0]) * g * .6, col=(90, 110, 130), label="turning point outside", side="d")
            A.dot(fr, 5, 6, appear(t, c[11][0]) * g, label="(5, 6)", side="r")
            A.shade_y(fr, 6, 12, appear(t, c[12][0]) * g, True)
            A.dash_h(fr, 6, 0, 5, appear(t, c[12][0]) * g)
            pill(fr, c[12][0], t, (1040, 690, 1500, 760), "f(x) ≥ 6", TURQ, INK, 34)
            pill(fr, c[13][0], t, (1040, 780, 1700, 850), "Same rule, new domain, new range", MINT, NAVY, 28)
    if t >= p3:
        u = appear(t, p3 + .3)
        card(fr, c[15][0] - .1, t, (1040, 260, 1810, 360), [("f(", "n"), ("x", "i"), (") = 8 " + MINUS + " (", "n"), ("x", "i"), (" " + MINUS + " 1)²", "n")], 46)
        card(fr, c[15][0] + .3, t, (1040, 380, 1810, 460), [(MINUS + "1 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 4", "n")], 40)
        pill(fr, p3 + .2, t, (1040, 480, 1520, 540), "A hill, not a valley", MINT, NAVY, 26)
        A.curve(fr, f2, -1, 4, ease((t - c[15][0]) / 1.4))
        A.dot(fr, 1, 8, appear(t, c[16][0]), label="top (1, 8)", side="u")
        A.dot(fr, -1, 4, appear(t, c[18][0]), label="(−1, 4)", side="l")
        A.dot(fr, 4, -1, appear(t, c[18][0] + 1.2), label="(4, −1)", side="r")
        if t >= c[19][0]:
            A.dash_h(fr, -1, 0, 4, appear(t, c[19][0]))
        A.shade_y(fr, -1, 8, appear(t, c[20][0]))
        pill(fr, c[20][0], t, (1040, 600, 1560, 670), "−1 ≤ f(x) ≤ 8", TURQ, INK, 34)
        tip(fr, c[21][0], t, (1040, 820, 1810, 900), "TIP", "Turning point and both ends, every time.", 28)

def sc_line(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("Straight lines: "), BT("only the ends matter")])
    A = Axes(330, 640, 160, 62, (-1, 3), (-2, 6))
    A.draw(fr, appear(t, .1, .6), [(1, 0, "1"), (2, 0, "2")] + [(0, v, str(v)) for v in (-1, 1, 3, 5)])
    f = lambda x: 5 - 3 * x
    card(fr, c[3][0] - .1, t, (1040, 250, 1810, 340), [("f(", "n"), ("x", "i"), (") = 5 " + MINUS + " 3", "n"), ("x", "i"), (",  0 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 2", "n")], 42)
    # table
    u = appear(t, c[4][0] - .1)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); tx, ty = 1040, 380
        rrect(d, (tx, ty, tx + 500, ty + 70), fill=TURQ + (255,), r=14)
        d.text((tx + 125, ty + 35), "x", font=F("BoldItalic", 34), fill=INK, anchor="mm"); d.text((tx + 375, ty + 35), "f(x)", font=F("Bold", 34), fill=INK, anchor="mm")
        for k, (a, b) in enumerate((("0", "5"), ("2", "−1"))):
            v = appear(t, c[4][0] + 1.3 * k)
            if v <= 0: continue
            ry = ty + 80 + k * 80; d.rounded_rectangle((tx, ry, tx + 500, ry + 70), 12, fill=CARD + (240,), outline=TEAL, width=2)
            d.text((tx + 125, ry + 35), a, font=F("Medium", 34), fill=WHITE, anchor="mm"); d.text((tx + 375, ry + 35), b, font=F("Bold", 34), fill=TURQ, anchor="mm")
        comp(fr, lay, u)
    A.dot(fr, 0, 5, appear(t, c[4][0]), label="(0, 5)", side="r")
    A.dot(fr, 2, -1, appear(t, c[4][0] + 1.3), label="(2, −1)", side="r")
    A.curve(fr, f, 0, 2, ease((t - c[4][0] - 1.8) / 1.0))
    pill(fr, c[5][0], t, (1040, 650, 1700, 715), "Falling: bigger input, smaller output", MINT, NAVY, 26)
    A.shade_y(fr, -1, 5, appear(t, c[6][0]))
    pill(fr, c[6][0], t, (1040, 735, 1500, 805), "−1 ≤ f(x) ≤ 5", TURQ, INK, 34)
    tip(fr, c[7][0], t, (1040, 840, 1810, 920), "ASK", "Up, or down?", 30)

def sc_types(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("Sketch the curve on its domain, "), BT("then read the range")])
    L_ = Axes(380, 860, 90, 32, (-3, 5), (-1, 17), 4); L_.draw(fr, appear(t, .1, .6), [(-2, 0, "−2"), (4, 0, "4")] + [(0, v, str(v)) for v in (4, 8, 12, 16)])
    card(fr, c[1][0] - .1, t, (110, 210, 860, 290), [("y", "i"), (" = ", "n"), ("x", "i"), ("²,  " + MINUS + "2 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 4", "n")], 38)
    sq = lambda x: x * x
    L_.curve(fr, sq, -2, 4, ease((t - c[1][0]) / 1.4))
    L_.dot(fr, -2, 4, appear(t, c[2][0]), label="4", side="l"); L_.dot(fr, 4, 16, appear(t, c[2][0] + .5), label="16", side="r")
    if t >= c[4][0]:
        pul = .5 + .5 * math.sin((t - c[4][0]) * 5)
        L_.dot(fr, 0, 0, appear(t, c[4][0]), label="bottom of the U: 0", side="r")
        lay = layer(); d = ImageDraw.Draw(lay); X, Y = L_.P(0, 0); d.ellipse((X - 30, Y - 30, X + 30, Y + 30), outline=TURQ + (int(120 + 120 * pul),), width=5); comp(fr, lay, 1)
    L_.shade_y(fr, 0, 16, appear(t, c[5][0]))
    pill(fr, c[3][0], t, (520, 330, 860, 390), "Smallest: 4?", MINT, NAVY, 28)
    # right: 10/x
    R_ = Axes(1080, 850, 110, 48, (0, 6), (-.5, 11), 2); R_.draw(fr, appear(t, c[6][0] - .2, .6), [(1, 0, "1"), (5, 0, "5")] + [(0, v, str(v)) for v in (2, 6, 10)])
    card(fr, c[6][0] - .1, t, (1040, 210, 1810, 290), [("y", "i"), (" = 10/", "n"), ("x", "i"), (",  1 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 5", "n")], 38)
    R_.curve(fr, lambda x: 10 / x, 1, 5, ease((t - c[6][0] - .3) / 1.2))
    R_.dot(fr, 1, 10, appear(t, c[7][0]), label="(1, 10)", side="r"); R_.dot(fr, 5, 2, appear(t, c[7][0] + .5), label="(5, 2)", side="u")
    R_.shade_y(fr, 2, 10, appear(t, c[8][0]))
    tip(fr, c[9][0], t, (560, 950, 1360, 1030), "ASK", "Does the curve turn inside the domain?", 28)

def kind_panel(fr, t, t0, x, title, sub, ins, outs, links, mark=None, mark_t=None):
    a = appear(t, t0)
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    rrect(d, (x, 260, x + 520, 900), fill=CARD + (230,), outline=TURQ + (255,), w=3)
    d.text((x + 260, 290), title, font=F("Bold", 40), fill=TURQ, anchor="mt"); d.text((x + 260, 350), sub, font=F("Regular", 24), fill=WHITE, anchor="mt")
    ci, co, cy = x + 130, x + 390, 590
    lq.ovals(d, ci, cy, len(ins), "inputs"); lq.ovals(d, co, cy, len(outs), "outputs")
    for i, lab in enumerate(ins):
        px, py = lq.dot_pos(ci, cy, len(ins), i); d.text((px, py), lab, font=F("Bold", 34), fill=WHITE, anchor="mm")
    for j, lab in enumerate(outs):
        px, py = lq.dot_pos(co, cy, len(outs), j); d.text((px, py), lab, font=F("Bold", 34), fill=TURQ, anchor="mm")
    for k, (i, j) in enumerate(links):
        u = ease((t - t0 - .4 - .35 * k) / .7); p0 = lq.dot_pos(ci, cy, len(ins), i); p1 = lq.dot_pos(co, cy, len(outs), j)
        arrow(d, (p0[0] + 30, p0[1]), (p1[0] - 36, p1[1]), u, WHITE + (255,))
    comp(fr, lay, a)
    if mark and t >= mark_t:
        u = appear(t, mark_t); lay = layer(); d = ImageDraw.Draw(lay); cx, cy2 = x + 200, 835
        if mark == "yes":
            d.ellipse((cx - 36, cy2 - 36, cx + 36, cy2 + 36), fill=TURQ); d.line((cx - 16, cy2, cx - 4, cy2 + 13, cx + 18, cy2 - 13), fill=INK, width=8)
            d.text((cx + 50, cy2), "function", font=F("Bold", 28), fill=TURQ, anchor="lm")
        else:
            d.ellipse((cx - 36, cy2 - 36, cx + 36, cy2 + 36), fill=(224, 69, 58)); d.line((cx - 14, cy2 - 14, cx + 14, cy2 + 14), fill=WHITE, width=8); d.line((cx - 14, cy2 + 14, cx + 14, cy2 - 14), fill=WHITE, width=8)
            d.text((cx + 50, cy2), "not a function", font=F("Bold", 28), fill=(255, 140, 130), anchor="lm")
        comp(fr, lay, u)

def sc_defn(fr, t, D, c):
    hdr(fr, t, "CONCEPT 4", [B("Which mappings are "), BT("functions?")])
    kind_panel(fr, t, c[1][0], 110, "One-one", "one output for each input", ["1", "2", "3"], ["2", "4", "6"], [(0, 0), (1, 1), (2, 2)], "yes", c[2][0] + 1.2)
    kind_panel(fr, t, c[1][0] + .4, 700, "Many-one", "inputs share an output", ["−2", "2", "3"], ["4", "9"], [(0, 0), (1, 0), (2, 1)], "yes", c[3][0] + 2.0)
    kind_panel(fr, t, c[1][0] + .8, 1290, "One-many", "one input, two outputs", ["4", "9"], ["2", "−2", "3"], [(0, 0), (0, 1), (1, 2)], "no", c[5][0])

def sc_root(fr, t, D, c):
    hdr(fr, t, "CONCEPT 5", [B("The "), BT("square root")])
    A = Axes(585, 820, 95, 80, (-5, 6), (-1, 5.5)); A.draw(fr, appear(t, .1, .6), [(-4, 0, "−4"), (5, 0, "5")] + [(0, v, str(v)) for v in (1, 2, 3, 4)])
    u = appear(t, c[1][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1240, 220, 1810, 320), fill=MINT + (255,), r=24)
        mtext(d, 1270, 236, [("√", "s"), ("  means the root ", "n"), ("≥", "s"), (" 0", "n")], 40, NAVY); comp(fr, lay, u)
    card(fr, c[2][0] - .1, t, (1240, 350, 1810, 450), [("f(", "n"), ("x", "i"), (") = 1 + ", "n"), ([("x", "i"), (" + 4", "n")], "r")], 44)
    card(fr, c[2][0] + .5, t, (1240, 470, 1810, 550), [("x", "i"), (" ≥ " + MINUS + "4", "s")], 40)
    g = lambda x: 1 + math.sqrt(max(0, x + 4))
    A.dot(fr, -4, 1, appear(t, c[3][0]), label="(−4, 1)", side="u")
    A.curve(fr, g, -4, 6, ease((t - c[4][0]) / 2.0))
    A.dot(fr, 0, 3, appear(t, c[4][0] + .8), label="(0, 3)", side="l"); A.dot(fr, 5, 4, appear(t, c[4][0] + 1.6), label="(5, 4)", side="u")
    A.shade_y(fr, 1, 5.5, appear(t, c[5][0]), True)
    pill(fr, c[5][0], t, (1240, 600, 1600, 670), "f(x) ≥ 1", TURQ, INK, 34)

EYE = None
def eye_icon(d, cx, cy, r):
    """Caution eye: amber circle with a Deep Navy outline eye (the guide's Watch out! icon)."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=AMBER)
    w, h = r * .72, r * .42; n = 24
    top = [(cx - w + 2 * w * i / n, cy - h * math.sin(math.pi * i / n)) for i in range(n + 1)]
    bot = [(cx + w - 2 * w * i / n, cy + h * math.sin(math.pi * i / n)) for i in range(n + 1)]
    d.line(top + bot + [top[0]], fill=NAVY, width=max(3, r // 8), joint="curve")
    d.ellipse((cx - r * .22, cy - r * .22, cx + r * .22, cy + r * .22), fill=NAVY)
TRAPS = [("Q 2 c", None, "A falling line: the bigger input gives the smaller output."),
         ("Q 2 d, Q 7", "C4", "The turning point may lie inside the interval. Check it, not only the ends."),
         ("Q 4, Q 5", "C5", "Write the range in terms of f(x), not x."),
         ("Q 6", "C2", "See where the domain starts compared with the turning point."),
         ("Q 7", "C4", "The two end points are not equally far from the top.")]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.2", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    starts = [c[1][0], c[2][0], c[4][0], c[5][0], c[6][0]]
    for k, (q, cid, txt) in enumerate(TRAPS):
        u = appear(t, starts[k] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        col, row = (k % 2, k // 2); x = 110 + col * 860; y = 210 + row * 270; w = 820
        if k == 4: x = 110 + 430
        d.rounded_rectangle((x, y, x + w, y + 240), 22, fill=CREAM)
        d.rounded_rectangle((x, y, x + 14, y + 240), 7, fill=AMBER)
        qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 26, x + 70 + qw, y + 72), 23, fill=AMBER)
        d.text((x + 55, y + 49), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
        if cid:
            cx = x + 90 + qw; d.rounded_rectangle((cx, y + 26, cx + 80, y + 72), 23, outline=NAVY, width=3)
            d.text((cx + 40, y + 49), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
        eye_icon(d, x + w - 50, y + 49, 24)
        words = txt.split(); line = ""; yy = y + 96; f = F("Medium", 34)
        for w_ in words:
            if f.getlength(line + w_) > w - 90: d.text((x + 40, yy), line, font=f, fill=NAVY); yy += 48; line = ""
            line += w_ + " "
        d.text((x + 40, yy), line, font=f, fill=NAVY)
        comp(fr, lay, u)

MAPROWS = [("Smallest or largest value of a quadratic", "Q 3, 4, 5, 6, 7"), ("Straight lines", "Q 2 a–c"),
           ("Other curves on a domain", "Q 2 d–f"), ("Is it a function?", "Q 1"), ("The square root", "Q 8")]
def sc_turn(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((110, 90, 330, 140), 25, fill=TEAL); d.text((220, 115), "YOUR TURN", font=F("Bold", 26), fill=INK, anchor="mm")
    d.text((110, 170), "Which idea opens which question", font=F("Bold", 50), fill=WHITE); comp(fr, lay, appear(t, 0))
    for k, (idea, qs) in enumerate(MAPROWS):
        u = appear(t, c[1][0] + .4 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); y = 270 + k * 105
        rrect(d, (110, y, 1100, y + 88), fill=CARD + (240,), outline=TEAL + (255,), w=2, r=18); d.text((150, y + 44), idea, font=F("Medium", 34), fill=WHITE, anchor="lm")
        v = ease((t - c[1][0] - .4 * k - .2) / .5); d.line((1100, y + 44, 1100 + 40 * v, y + 44), fill=TURQ, width=4)
        rrect(d, (1140, y, 1500, y + 88), fill=MINT + (255,), r=18); d.text((1320, y + 44), qs, font=F("Bold", 36), fill=NAVY, anchor="mm")
        comp(fr, lay, u)
    u = appear(t, c[2][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); lay.alpha_composite(lq.DYNA.resize((200, 200)), (1580, 300))
        d.ellipse((1576, 296, 1784, 504), outline=TURQ + (255,), width=5)
        d.text((1680, 530), "Dyna's hints", font=F("Bold", 30), fill=WHITE, anchor="mt"); d.text((1680, 572), "are in your ThinkBook", font=F("Regular", 24), fill=TEAL, anchor="mt")
        comp(fr, lay, u)
    u = appear(t, c[3][0] - .1)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 860, 700, 940), fill=TURQ + (255,), r=40)
        d.rectangle((160, 883, 169, 917), fill=INK); d.rectangle((178, 883, 187, 917), fill=INK)
        d.text((430, 900), "Pause the video and try!", font=F("Bold", 32), fill=INK, anchor="mm"); comp(fr, lay, u)

def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.2 · Domain and range", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, quad=sc_quad, line=sc_line, types=sc_types, defn=sc_defn, root=sc_root,
               watch=sc_watch, turn=sc_turn, end=sc_end)

if __name__ == "__main__":
    timeline, total = asyncio.run(lq.narration())
    json.dump(timeline, open("timeline.json", "w"), indent=1)
    print("total", round(total, 1), [(n, round(s, 1), round(d, 1)) for n, s, d, _ in timeline], flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for name, st, D, cues in timeline:
            for frac in (0.5, 0.97):
                fr = BG.copy(); lq.DRAW[name](fr, D * frac, D, cues); fr.convert("RGB").save(f"still_{name}_{int(frac*100)}.png")
        sys.exit()
    lq.render(timeline, total)
    lq.sh("python3", os.path.join(MYDIR, "..", "music.py"), "voice.wav", "mix.wav")
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
          "-shortest", "IGCSE_AddMath_Ex1.2_lecture_v2.mp4")
    print("done", flush=True)
