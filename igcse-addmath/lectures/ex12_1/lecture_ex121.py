"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 12.1 (the gradient function): concept-led lecture.
Atul Sir's guided lecture · Exercise 12.1. Script: IGCSE_AddMath_Ex12.1_lecture_script.md (approved 1 Dec 2026).
Reuses the helpers of ../ex1_2 to ../ex1_6 and the renderer of ../q1/lecture_q1.py. Worked examples are outside the
exercise, the Try-one-first warm-up (x^3 - 4 sqrt x at (4, 56)), the practice questions and the opener's Watch out! examples.
Amber (caution colours) is used only on the Watch out! slide; the Q 14 Question Alert uses the guide's red flag."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
for d_ in ("ex1_2", "ex1_3", "ex1_4", "ex1_6"): sys.path.insert(0, os.path.join(MY, "..", d_))
import lecture_ex12 as base
import lecture_ex16 as e16           # patches superscript support ("u") into the shared helpers
from lecture_ex12 import *
from lecture_ex13 import frac, RED
from lecture_ex16 import mtext_u as mtext, need_card
from lecture_ex14 import mark
import lecture_q1 as lq
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.1 starts calculus.", O, 300),
                L("We find how steep a curve is, at any point we choose.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. If y equals x to the power n, then d y by d x is n times x to the power n minus one.", K, 600),
                L("Two. d y by d x, and f dash of x, both mean the gradient function.", O, 600),
                L("Three. Differentiate term by term. A number on its own gives zero.", O, 600),
                L("Four. For the gradient at a point, find d y by d x first, then put in the x-coordinate.", K, 1000)]),
 ("idea", 0.4, [L("Look at the curve y equals x squared.", O, 400),
                L("How steep is it at the point where x is one?", Q, 1500),
                L("Join it to a second point, and slide that point closer.", O, 300),
                L("The line between them turns, and becomes the tangent.", O, 600),
                L("Its gradient settles at two.", A, 600),
                L("Move along the curve. The gradient keeps changing.", O, 400),
                L("At one it is two, at two it is four, at three it is six.", A, 500),
                L("So the gradient is two x. That rule is the gradient function.", K, 1000)]),
 ("power", 0.4, [L("Concept one: the power rule.", O, 500),
                 L("Multiply by the power, then take one off the power.", K, 500),
                 L("x to the seven gives seven x to the six.", A, 500),
                 L("One over x to the four? Rewrite it first, as x to the minus four.", O, 300),
                 L("Multiply by minus four. Then one less than minus four is minus five.", A, 600),
                 L("Roots work the same way. The fourth root of x cubed is x to the three quarters.", O, 300),
                 L("So the answer is three quarters, times x to the minus one quarter.", A, 600),
                 L("Now a sum: four x cubed, minus six over x, plus seven.", O, 400),
                 L("Differentiate term by term.", K, 300),
                 L("Twelve x squared. Plus six x to the minus two. And the seven?", A, 1200),
                 L("A number on its own does not change, so its gradient is zero.", K, 600),
                 L("Last, a fraction: x to the four plus three x, all over x squared.", O, 400),
                 L("Never differentiate the top and the bottom on their own.", K, 400),
                 L("Split it, simplify, and you get x squared plus three x to the minus one.", O, 300),
                 L("Now it is easy: two x, minus three x to the minus two.", A, 600),
                 L("Atul Sir's expert tip: rewrite and simplify before you differentiate.", K, 1100)]),
 ("point", 0.4, [L("Concept two: the gradient at a point.", O, 500),
                 L("Take y equals x cubed, minus three x squared, plus two.", O, 400),
                 L("How steep is it at the point one, zero?", Q, 1500),
                 L("Differentiate first: three x squared, minus six x.", O, 300),
                 L("Then put in the x-coordinate, one.", K, 300),
                 L("Three minus six: the gradient is minus three. The curve is going downhill there.", A, 700),
                 L("Now turn it round. Where is the gradient nine?", Q, 1500),
                 L("Set d y by d x equal to nine, and solve the quadratic.", O, 300),
                 L("x is three, or minus one.", A, 400),
                 L("A point needs both coordinates, so find each y from the curve.", K, 400),
                 L("Three, two, and minus one, minus two.", A, 700),
                 L("Sometimes the curve has unknown numbers, like y equals a x cubed plus b.", O, 300),
                 L("Each fact gives you one equation.", K, 300),
                 L("The gradient fact uses d y by d x. The point fact uses the curve itself.", O, 400),
                 L("Solve them together: a is one, and b is minus three.", A, 600),
                 L("Atul Sir's expert tip: differentiate first, then substitute. Never the other way round.", K, 1100)]),
 ("uphill", 0.4, [L("Concept three: uphill or downhill?", O, 500),
                  L("When d y by d x is positive, the curve climbs. When it is negative, the curve falls.", K, 600),
                  L("Take y equals x cubed, minus twelve x.", O, 400),
                  L("Its gradient function is three x squared, minus twelve.", A, 400),
                  L("Where is that greater than or equal to zero?", Q, 1500),
                  L("It is a quadratic inequality, just like Chapter 2.", O, 300),
                  L("Find the roots, minus two and two, and sketch it.", O, 300),
                  L("It is on or above the axis when x is at most minus two, or at least two.", A, 700),
                  L("One more idea. Take y equals x cubed plus three x.", O, 300),
                  L("Its gradient is three x squared plus three.", A, 300),
                  L("A square is never negative. So this gradient is never negative either.", K, 600),
                  L("The curve is always going uphill.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one, c to f, and l: a negative power goes further from zero when you take one off.", O, 700),
                 L("Questions one and two: change roots and fractions into powers first.", O, 700),
                 L("Questions one p to t, and two f to o: never differentiate the top and bottom, or each bracket, on its own.", O, 700),
                 L("Question two a to c, and three d: a number on its own differentiates to zero.", O, 700),
                 L("Questions three to seven, ten and eleven: differentiate first, then put in the x-coordinate.", O, 700),
                 L("Questions four, ten and eleven: coordinates need both x and y.", O, 900),
                 L("And one red flag. Question fourteen is a challenge.", O, 300),
                 L("You need to write d y by d x as a sum of squares, a step not shown in this section.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0

# ---------------- maths text helpers ----------------
I_ = lambda s: (s, "i"); N_ = lambda s: (s, "n"); U_ = lambda s: (s, "u"); S_ = lambda s: (s, "s"); B_ = lambda s: (s, "b")
M_ = MINUS
DYDX = [N_("d"), I_("y"), N_("/d"), I_("x")]
def xp(p, c=""):                      # c x^p
    return ([N_(c)] if c else []) + [I_("x")] + ([U_(p)] if p else [])
def eqrow(d, x, y, parts, size, col=WHITE):
    return mtext(d, x, y, parts, size, col)
def fr_(d, x, y, top, bot, size, col=WHITE):
    """Stacked fraction centred on a text line whose top is y."""
    return frac(d, x, y - int(size * .62), top, bot, size, col)
def lay_text(fr, t0, t, x, y, parts, size=46, col=WHITE, d_=.45):
    u = appear(t, t0, d_)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); mtext(d, x, y, parts, size, col); comp(fr, lay, u)
def panel(fr, t0, t, box, outline=TURQ, a=240):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); rrect(d, box, fill=CARD + (a,), outline=outline + (255,), w=3); comp(fr, lay, u)

ROUT = ["REWRITE", "SIMPLIFY", "DIFFERENTIATE", "SUBSTITUTE"]
def routine(fr, t, lit, y=92):
    """The opener's starting routine, right-aligned; chips light up in turn (lit = list of start times or None)."""
    lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", 24)
    bx = W - 110 - sum(f.getlength(w) + 44 for w in ROUT) - 14 * (len(ROUT) - 1)
    for k, w in enumerate(ROUT):
        on = lit[k] is not None and t >= lit[k]; cw = f.getlength(w) + 44
        rrect(d, (bx, y, bx + cw, y + 52), fill=(TURQ if on else CARD) + (255,), outline=TURQ + (255,), w=2, r=26)
        d.text((bx + cw / 2, y + 26), w, font=f, fill=INK if on else DIM, anchor="mm"); bx += cw + 14
    comp(fr, lay, appear(t, 0.3))

def seg(A, fr, x0, y0, m, dx, col=TURQ, w=5, a=1.0):
    """A straight segment through (x0, y0) with gradient m, from x0 - dx to x0 + dx."""
    lo, hi = x0 - dx, x0 + dx
    if m:   # clip to the plotted y range
        xa, xb = sorted(((A.yr[0] - y0) / m + x0, (A.yr[1] + .2 - y0) / m + x0)); lo, hi = max(lo, xa), min(hi, xb)
    lo, hi = max(lo, A.xr[0] - .2), min(hi, A.xr[1] + .2)
    if hi > lo: A.curve(fr, lambda x: y0 + m * (x - x0), lo, hi, 1, col=col, w=w, alpha=a)

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 12.1", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "The gradient function", font=F("Bold", 64), fill=TURQ)
    d.text((112, 430), "Atul Sir's guided lecture · Exercise 12.1", font=F("Medium", 34), fill=WHITE)
    d.text((112, 482), "Chapter 12 · Calculus – Differentiation 1", font=F("Medium", 30), fill=DIM)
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
        rrect(d, (bx, by, bx + 700, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "How steep is a curve", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "at any point we choose?", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Power rule", "Gradient at a point", "Uphill or downhill"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 590, x + w, 650), fill=MINT + (255,), r=30); d.text((x + w / 2, 620), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    boxes = [(110, 220, 940, 560), (980, 220, 1810, 560), (110, 600, 940, 940), (980, 600, 1810, 940)]
    titles = ["The power rule", "Three ways to write it", "Term by term", "At a point"]
    for k in range(4):
        b = boxes[k]; t0 = c[1 + k][0]
        if not need_card(fr, t, t0 - .1, b, k + 1, titles[k]): continue
        lay = layer(); d = ImageDraw.Draw(lay); x0, y0 = b[0] + 60, b[1] + 120
        if k == 0:
            mtext(d, x0, y0, [I_("y"), N_(" = "), I_("x"), U_("n")], 54)
            u = appear(t, t0 + 1.4)
            if u > 0:
                l2 = layer(); d2 = ImageDraw.Draw(l2)
                mtext(d2, x0, y0 + 100, DYDX + [N_(" = "), I_("n"), N_(" "), I_("x"), U_("n − 1")], 54, TURQ)
                d2.text((x0 + 470, y0 + 40), "× n, then", font=F("Medium", 28), fill=DIM); d2.text((x0 + 470, y0 + 80), "take 1 off the power", font=F("Medium", 28), fill=DIM)
                comp(lay, l2, u)
        elif k == 1:
            chips = [DYDX, [I_("f"), N_(" '("), I_("x"), N_(")")], [N_("d/d"), I_("x"), N_("(  )")]]; cx = x0
            for j, ch in enumerate(chips):
                u = appear(t, t0 + .4 + .5 * j)
                if u <= 0: continue
                l2 = layer(); d2 = ImageDraw.Draw(l2); w = mwidth(ch, 42) + 50
                rrect(d2, (cx, y0, cx + w, y0 + 72), fill=MINT + (255,), r=36); mtext(d2, cx + 25, y0 + 10, ch, 42, NAVY); comp(lay, l2, u); cx += w + 26
            u = appear(t, t0 + 2.2)
            if u > 0:
                l2 = layer(); d2 = ImageDraw.Draw(l2); d2.text((x0, y0 + 120), "all mean the gradient function", font=F("Bold", 34), fill=TURQ); comp(lay, l2, u)
        elif k == 2:
            terms = [[N_("5"), I_("x"), U_("2")], [N_("+ 3"), I_("x")], [N_("+ 9")]]
            outs = [[N_("10"), I_("x")], [N_("+ 3")], [N_("+ 0")]]
            xs = [x0 + 60, x0 + 250, x0 + 430]
            mtext(d, x0 - 40, y0, [I_("y"), N_(" = ")], 46)
            for j in range(3):
                mtext(d, xs[j], y0, terms[j], 46)
                u = ease((t - t0 - .6 - .5 * j) / .5)
                if u > 0:
                    X = xs[j] + 30; arrow(d, (X, y0 + 70), (X, y0 + 140), u, TEAL + (255,), 4)
                    if u >= 1: mtext(d, xs[j], y0 + 150, outs[j], 46, TURQ if j == 2 else WHITE)
        else:
            A = Axes(b[0] + 110, b[3] - 40, 70, 22, (-.2, 3), (-.5, 8)); A.draw(lay, 1)
            A.curve(lay, lambda x: x * x, 0, 2.8, 1)
            A.dot(lay, 2, 4, 1, label=None); u = appear(t, t0 + .8)
            if u > 0: seg(A, lay, 2, 4, 4, .8, a=u)
            mtext(d, b[0] + 360, b[1] + 130, DYDX + [N_(" first,")], 36)
            mtext(d, b[0] + 360, b[1] + 190, [N_("then put in "), I_("x")], 36, TURQ)
        comp(fr, lay, appear(t, t0))

def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("How steep is a "), BT("curve?")])
    A = Axes(330, 900, 150, 62, (-1, 3.6), (-1, 11)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (1, 2, 3)] + [(0, v, str(v)) for v in (2, 4, 6, 8, 10)])
    A.curve(fr, lambda x: x * x, -1, 3.3, ease((t - c[0][0]) / 1.2))
    lay = layer(); d = ImageDraw.Draw(lay); d.text(A.P(2.9, 10.4), "y = x²", font=F("BoldItalic", 30), fill=WHITE, anchor="rm"); comp(fr, lay, appear(t, c[0][0] + .8))
    p2 = c[5][0]
    if t < p2 + .2:
        g = 1 - appear(t, p2 - .2, .4); fl = layer()
        A.dot(fl, 1, 1, appear(t, c[1][0]), label="A", side="l")
        # B slides from x = 3 towards 1 during lines 3 and 4
        t0, t1 = c[2][0] + .6, c[3][0] + c[3][1] - .2
        if t >= t0 - .5:
            u = ease((t - t0) / max(.1, t1 - t0)); xb = 3 - 1.99 * u
            m = xb + 1
            seg(A, fl, 1, 1, m, 1.6 if u < 1 else 1.4, col=TURQ if u >= .98 else TEAL, w=5, a=appear(t, t0 - .5))
            if u < .98: A.dot(fl, xb, xb * xb, appear(t, t0 - .5), col=TEAL, label="B", side="r")
            lb = layer(); db = ImageDraw.Draw(lb); rrect(db, (1180, 300, 1720, 420), fill=CARD + (240,), outline=TURQ + (255,), w=3)
            db.text((1215, 360), "gradient of AB", font=F("Medium", 34), fill=WHITE, anchor="lm")
            val = "2" if t > c[4][0] - .1 else f"{m:.2f}"
            db.text((1690, 360), val, font=F("Bold", 48), fill=TURQ, anchor="rm"); comp(fl, lb, appear(t, t0 - .5))
            if t > c[3][0] + 1.0:
                lb = layer(); db = ImageDraw.Draw(lb); db.text((1180, 450), "As B reaches A, the chord becomes the tangent", font=F("Medium", 30), fill=TURQ)
                comp(fl, lb, appear(t, c[3][0] + 1.0))
        comp(fr, fl, g)
    if t >= p2 - .2:
        u = appear(t, p2, .4); fl = layer()
        # A moves 1 -> 2 -> 3 along the curve, the tangent follows
        s1, s2 = c[6][0] + .6, c[6][0] + 2.0
        xa = 1 + ease((t - s1) / .8) + ease((t - s2) / .8)
        seg(A, fl, xa, xa * xa, 2 * xa, 1.1); A.dot(fl, xa, xa * xa, 1)
        lb = layer(); db = ImageDraw.Draw(lb); x0, y0 = 1250, 280
        rrect(db, (x0, y0, x0 + 440, y0 + 330), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        db.text((x0 + 120, y0 + 45), "x", font=F("BoldItalic", 38), fill=TURQ, anchor="mm"); db.text((x0 + 310, y0 + 45), "gradient", font=F("Bold", 34), fill=TURQ, anchor="mm")
        db.line((x0 + 30, y0 + 85, x0 + 410, y0 + 85), fill=TEAL, width=2)
        for r, (xv, gv, tt) in enumerate([(1, 2, c[6][0] + .1), (2, 4, s1 + .8), (3, 6, s2 + .8)]):
            v = appear(t, tt)
            if v <= 0: continue
            l3 = layer(); d3 = ImageDraw.Draw(l3); yy = y0 + 125 + r * 70
            d3.text((x0 + 120, yy), str(xv), font=F("Medium", 40), fill=WHITE, anchor="mm"); d3.text((x0 + 310, yy), str(gv), font=F("Bold", 40), fill=WHITE, anchor="mm"); comp(lb, l3, v)
        comp(fl, lb, 1)
        v = appear(t, c[7][0])
        if v > 0:
            l3 = layer(); d3 = ImageDraw.Draw(l3); rrect(d3, (1250, 650, 1690, 740), fill=TURQ + (255,), r=45)
            mtext(d3, 1300, 668, [B_("gradient = 2"), ("x", "i")], 42, INK); comp(fl, l3, v)
            l3 = layer(); d3 = ImageDraw.Draw(l3); d3.text((1470, 780), "the gradient function", font=F("Medium", 32), fill=TURQ, anchor="mm"); comp(fl, l3, appear(t, c[7][0] + 1.5))
        comp(fr, fl, u)

def sc_power(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("The power rule, "), BT("term by term")])
    p2, p3 = c[7][0], c[11][0]
    routine(fr, t, [c[3][0], c[13][0], c[2][0], None])
    rule = [B_("Multiply by the power, then take 1 off the power.")]
    lay_text(fr, c[1][0], t, 110, 190, rule, 34, TURQ)
    if t < p2 + .2:
        g = 1 - appear(t, p2 - .3, .4); fl = layer()
        boxes = [(110, 270, 640, 900), (690, 270, 1230, 900), (1280, 270, 1810, 900)]
        # card a: x^7
        panel(fl, c[2][0] - .2, t, boxes[0])
        lay_text(fl, c[2][0], t, 160, 320, [I_("y"), N_(" = "), I_("x"), U_("7")], 54)
        lay_text(fl, c[2][0] + 1.0, t, 160, 440, DYDX + [N_(" = 7"), I_("x"), U_("6")], 54, TURQ)
        # card b: 1/x^4
        panel(fl, c[3][0] - .2, t, boxes[1]); u = appear(t, c[3][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 740, 330, [I_("y"), N_(" = ")], 54); fr_(d, xe, 330, [N_("1")], [I_("x"), U_("4")], 54); comp(fl, l2, u)
        lay_text(fl, c[3][0] + 1.6, t, 740, 450, [N_("= "), I_("x"), U_(M_ + "4")], 54)
        lay_text(fl, c[4][0] + .2, t, 740, 560, DYDX + [N_(" = " + M_ + "4"), I_("x"), U_(M_ + "5")], 54, TURQ)
        u = appear(t, c[4][0] + .5)
        if u > 0:      # number line: -4 steps to -5
            l2 = layer(); d = ImageDraw.Draw(l2); y = 780; X = lambda v: 760 + (v + 6) * 70
            d.line((X(-6), y, X(0), y), fill=WHITE, width=3)
            for v in range(-6, 1):
                d.line((X(v), y - 10, X(v), y + 10), fill=WHITE, width=3); d.text((X(v), y + 20), (M_ + str(-v)) if v < 0 else "0", font=F("Medium", 26), fill=DIM, anchor="mt")
            s = ease((t - c[4][0] - 1.6) / .9); xv = -4 - s
            d.ellipse((X(xv) - 13, y - 13, X(xv) + 13, y + 13), fill=TURQ, outline=WHITE, width=3)
            if s > .2: arrow(d, (X(-4), y - 40), (X(-4) - 70 * s, y - 40), 1, TEAL + (255,), 4)
            comp(fl, l2, u)
        # card c: 4th root of x^3
        panel(fl, c[5][0] - .2, t, boxes[2]); u = appear(t, c[5][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 1330, 330, [I_("y"), N_(" = ")], 54)
            d.text((xe, 318), "4", font=F("Medium", 28), fill=WHITE); mtext(d, xe + 8, 330, [([I_("x"), U_("3")], "r")], 54)
            comp(fl, l2, u)
        lay_text(fl, c[5][0] + 2.4, t, 1330, 450, [N_("= "), I_("x"), U_("3/4")], 54)
        lay_text(fl, c[6][0] + .2, t, 1330, 560, DYDX + [N_(" =")], 54, TURQ)
        lay_text(fl, c[6][0] + .2, t, 1330, 650, [N_("¾ "), I_("x"), U_(M_ + "1/4")], 54, TURQ)
        comp(fr, fl, g)
    if p2 - .3 <= t < p3 + .2:
        g = appear(t, p2, .4) * (1 - appear(t, p3 - .3, .4)); fl = layer()
        panel(fl, p2, t, (110, 270, 1810, 860))
        u = appear(t, p2 + .1)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 170, 320, [I_("y"), N_(" = 4"), I_("x"), U_("3"), N_("  " + M_ + "  ")], 58)
            xe = fr_(d, xe, 320, [N_("6")], [I_("x")], 58); mtext(d, xe + 10, 320, [N_("  +  7")], 58); comp(fl, l2, u)
        lay_text(fl, c[8][0] - .3, t, 170, 450, [N_("= 4"), I_("x"), U_("3"), N_("  " + M_ + "  6"), I_("x"), U_(M_ + "1"), N_("  +  7")], 58, WHITE)
        xs = [(240, [N_("12"), I_("x"), U_("2")]), (560, [N_("+  6"), I_("x"), U_(M_ + "2")]), (930, [N_("+  0")])]
        starts = [c[9][0] + .1, c[9][0] + 1.4, c[10][0] + .1]
        for j, (X, part) in enumerate(xs):
            u = ease((t - starts[j]) / .5)
            if u <= 0: continue
            l2 = layer(); d = ImageDraw.Draw(l2); arrow(d, (X + 20, 545), (X + 20, 625), u, TEAL + (255,), 4)
            if u >= 1: mtext(d, X - 10, 640, part, 58, TURQ)
            comp(fl, l2, 1)
        u = appear(t, c[10][0] + .6)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (1200, 610, 1760, 720), fill=MINT + (255,), r=30)
            d.text((1480, 665), "a number alone gives 0", font=F("Bold", 34), fill=NAVY, anchor="mm"); comp(fl, l2, u)
        comp(fr, fl, g)
    if t >= p3 - .3:
        g = appear(t, p3, .4); fl = layer()
        panel(fl, p3, t, (110, 270, 1810, 900))
        u = appear(t, p3 + .1)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 170, 340, [I_("y"), N_(" = ")], 58)
            fr_(d, xe, 340, [I_("x"), U_("4"), N_(" + 3"), I_("x")], [I_("x"), U_("2")], 58); comp(fl, l2, u)
        u = appear(t, c[12][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (900, 300, 1760, 400), fill=(253, 236, 234, 255), r=24)
            mark(d, 950, 350, False); d.text((1000, 350), "top and bottom on their own", font=F("Bold", 34), fill=(179, 38, 30), anchor="lm"); comp(fl, l2, u)
        u = appear(t, c[13][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 170, 520, [N_("= ")], 58)
            xe = fr_(d, xe, 520, [I_("x"), U_("4")], [I_("x"), U_("2")], 58); xe = mtext(d, xe + 10, 520, [N_(" + ")], 58)
            fr_(d, xe, 520, [N_("3"), I_("x")], [I_("x"), U_("2")], 58); comp(fl, l2, u)
        lay_text(fl, c[13][0] + 2.0, t, 900, 520, [N_("= "), I_("x"), U_("2"), N_(" + 3"), I_("x"), U_(M_ + "1")], 58)
        lay_text(fl, c[14][0] + .2, t, 170, 700, DYDX + [N_(" = 2"), I_("x"), N_("  " + M_ + "  3"), I_("x"), U_(M_ + "2")], 58, TURQ)
        comp(fr, fl, g)
        tip(fr, c[15][0], t, (110, 940, 1810, 1020), "Atul Sir's expert tip:", "rewrite and simplify before you differentiate.", 32)

def sc_point(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("The gradient at "), BT("a point")])
    p2, p3 = c[6][0], c[11][0]
    routine(fr, t, [None, None, c[3][0], c[4][0]])
    f = lambda x: x ** 3 - 3 * x * x + 2
    if t < p3 + .2:
        g = 1 - appear(t, p3 - .3, .4); fl = layer()
        A = Axes(300, 610, 118, 44, (-1.4, 3.4), (-5.5, 7)); A.draw(fl, appear(t, .1, .6), [(v, 0, str(v)) for v in (-1, 1, 2, 3)] + [(0, v, str(v)) for v in (-4, -2, 2, 4, 6)])
        A.curve(fl, f, -1.3, 3.35, ease((t - c[1][0]) / 1.2))
        lay_text(fl, c[1][0], t, 960, 230, [I_("y"), N_(" = "), I_("x"), U_("3"), N_(" " + M_ + " 3"), I_("x"), U_("2"), N_(" + 2")], 50)
        if t < p2 + .2:
            h = 1 - appear(t, p2 - .2, .4); l2 = layer()
            A.dot(l2, 1, 0, appear(t, c[2][0]), label="(1, 0)", side="u")
            lay_text(l2, c[3][0] + .2, t, 960, 340, DYDX + [N_(" = 3"), I_("x"), U_("2"), N_(" " + M_ + " 6"), I_("x")], 50, TURQ)
            lay_text(l2, c[4][0] + .2, t, 960, 450, [I_("x"), N_(" = 1:   3(1)"), U_("2"), N_(" " + M_ + " 6(1)")], 50)
            lay_text(l2, c[5][0] + .1, t, 960, 560, [B_("gradient = " + M_ + "3")], 54, TURQ)
            u = appear(t, c[5][0] + .4)
            if u > 0: seg(A, l2, 1, 0, -3, .9, a=u)
            lay_text(l2, c[5][0] + 2.2, t, 960, 660, [N_("going downhill here")], 36, DIM)
            comp(fl, l2, h)
        else:
            l2 = layer()
            lay_text(l2, p2, t, 960, 340, DYDX + [N_(" = 9 ?")], 50, TURQ)
            lay_text(l2, c[7][0] + .2, t, 960, 440, [N_("3"), I_("x"), U_("2"), N_(" " + M_ + " 6"), I_("x"), N_(" = 9")], 46)
            lay_text(l2, c[7][0] + 1.4, t, 960, 520, [I_("x"), U_("2"), N_(" " + M_ + " 2"), I_("x"), N_(" " + M_ + " 3 = 0")], 46)
            lay_text(l2, c[7][0] + 2.4, t, 960, 600, [N_("("), I_("x"), N_(" " + M_ + " 3)("), I_("x"), N_(" + 1) = 0")], 46)
            lay_text(l2, c[8][0], t, 960, 690, [I_("x"), N_(" = 3   or   "), I_("x"), N_(" = " + M_ + "1")], 48, TURQ)
            lay_text(l2, c[9][0] + .3, t, 960, 790, [N_("find each "), I_("y"), N_(" from the curve")], 36, DIM)
            for k, (xv, lab, sd) in enumerate([(3, "(3, 2)", "l"), (-1, "(" + M_ + "1, " + M_ + "2)", "r")]):
                u = appear(t, c[10][0] + .9 * k)
                if u > 0: seg(A, l2, xv, f(xv), 9, .35, a=u); A.dot(l2, xv, f(xv), u, label=lab, side=sd)
            comp(fl, l2, appear(t, p2, .4))
        comp(fr, fl, g)
    if t >= p3 - .3:
        g = appear(t, p3, .4); fl = layer()
        panel(fl, p3, t, (110, 220, 1810, 400))
        lay_text(fl, p3 + .1, t, 170, 275, [I_("y"), N_(" = "), I_("a"), I_("x"), U_("3"), N_(" + "), I_("b")], 60)
        lay_text(fl, p3 + 1.4, t, 800, 290, [N_("unknown numbers "), I_("a"), N_(" and "), I_("b")], 38, DIM)
        cards = [((110, 440, 930, 780), "Fact 1: gradient 12 when x = 2", [[N_("3"), I_("a"), I_("x"), U_("2"), N_(" = 12  at  "), I_("x"), N_(" = 2")], [N_("12"), I_("a"), N_(" = 12")]], c[12][0], c[13][0] + .2),
                 ((990, 440, 1810, 780), "Fact 2: passes through (2, 5)", [[I_("a"), N_("(2)"), U_("3"), N_(" + "), I_("b"), N_(" = 5")], [N_("8"), I_("a"), N_(" + "), I_("b"), N_(" = 5")]], c[12][0] + .8, c[13][0] + 2.4)]
        for b, title, rows, ta, tb in cards:
            panel(fl, ta, t, b, outline=TEAL)
            lay_text(fl, ta + .1, t, b[0] + 40, b[1] + 30, [B_(title)], 34, TURQ)
            for i, r in enumerate(rows): lay_text(fl, tb + .8 * i, t, b[0] + 40, b[1] + 140 + 110 * i, r, 50)
        u = appear(t, c[14][0] + .2)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (640, 810, 1280, 890), fill=TURQ + (255,), r=40)
            mtext(d, 720, 823, [I_("a"), N_(" = 1,    "), I_("b"), N_(" = " + M_ + "3")], 44, INK); comp(fl, l2, u)
        comp(fr, fl, g)
        tip(fr, c[15][0], t, (110, 940, 1810, 1020), "Atul Sir's expert tip:", "differentiate first, then substitute.", 34)

def sc_uphill(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("Uphill or "), BT("downhill?")])
    p2 = c[8][0]
    if t < p2 + .2:
        g = 1 - appear(t, p2 - .3, .4); fl = layer()
        f = lambda x: x ** 3 - 12 * x; g1 = lambda x: 3 * x * x - 12
        A = Axes(540, 390, 92, 6.6, (-4, 4), (-20, 20), step=5); B2 = Axes(540, 800, 92, 6.6, (-4, 4), (-13, 21), step=5)
        a1 = appear(t, c[2][0], .6)
        A.draw(fl, a1, [(v, 0, (M_ if v < 0 else "") + str(abs(v))) for v in (-2, 2)])
        A.curve(fl, f, -3.95, 3.95, ease((t - c[2][0]) / 1.2), col=(80, 105, 125))
        if t > c[2][0] + 1.2:     # climbing parts glow
            A.curve(fl, f, -3.95, -2, 1, col=TURQ, w=7); A.curve(fl, f, 2, 3.95, 1, col=TURQ, w=7)
            s = ((t - c[2][0] - 1.2) / 5.0) % 1; xw = -3.9 + 7.8 * s
            A.dot(fl, xw, f(xw), 1, col=TURQ if abs(xw) >= 2 else RED)
        lay_text(fl, c[2][0] + .2, t, 980, 230, [I_("y"), N_(" = "), I_("x"), U_("3"), N_(" " + M_ + " 12"), I_("x")], 46)
        a2 = appear(t, c[3][0], .6)
        B2.draw(fl, a2, [(v, 0, (M_ if v < 0 else "") + str(abs(v))) for v in (-2, 2)])
        B2.curve(fl, g1, -3.7, 3.7, ease((t - c[3][0]) / 1.2), col=CURVE)
        lay_text(fl, c[3][0] + .2, t, 980, 330, DYDX + [N_(" = 3"), I_("x"), U_("2"), N_(" " + M_ + " 12")], 46, TURQ)
        lay_text(fl, c[4][0], t, 980, 430, [N_("3"), I_("x"), U_("2"), N_(" " + M_ + " 12 "), S_("≥"), N_(" 0 ?")], 46)
        lay_text(fl, c[5][0], t, 980, 530, [N_("Chapter 2: find the roots, then sketch")], 34, DIM)
        u = appear(t, c[6][0] + .4)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2)
            for xv in (-2, 2):
                X, Y = B2.P(xv, 0); _, Yt = A.P(xv, 20); yy = Yt
                while yy < Y: d.line((X, yy, X, min(yy + 14, Y)), fill=WHITE + (150,), width=2); yy += 26
            for xa, xb in ((-3.7, -2), (2, 3.7)):
                pts = [B2.P(xa + (xb - xa) * i / 60, max(0, g1(xa + (xb - xa) * i / 60))) for i in range(61)]
                pts += [B2.P(xb, 0), B2.P(xa, 0)]; d.polygon(pts, fill=TURQ + (90,))
            comp(fl, l2, u)
            B2.dot(fl, -2, 0, u); B2.dot(fl, 2, 0, u)
        lay_text(fl, c[7][0] + .3, t, 980, 640, [I_("x"), N_(" "), S_("≤"), N_(" " + M_ + "2   or   "), I_("x"), N_(" "), S_("≥"), N_(" 2")], 50, TURQ)
        u = appear(t, c[1][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2)
            for k, (txt, col) in enumerate([("dy/dx > 0: the curve climbs", TURQ), ("dy/dx < 0: the curve falls", RED)]):
                v = appear(t, c[1][0] + 2.2 * k)
                if v <= 0: continue
                y = 760 + k * 70; d.ellipse((980, y + 8, 1004, y + 32), fill=col + (int(255 * v),))
                d.text((1020, y + 20), txt, font=F("Medium", 34), fill=WHITE + (int(255 * v),), anchor="lm")
            comp(fl, l2, u)
        comp(fr, fl, g)
    if t >= p2 - .3:
        g = appear(t, p2, .4); fl = layer()
        A = Axes(470, 800, 110, 14, (-3, 3), (-2, 38), step=5)
        lay_text(fl, p2 + .1, t, 1000, 240, [I_("y"), N_(" = "), I_("x"), U_("3"), N_(" + 3"), I_("x")], 54)
        lay_text(fl, c[9][0], t, 1000, 350, DYDX + [N_(" = 3"), I_("x"), U_("2"), N_(" + 3")], 54, TURQ)
        A.draw(fl, appear(t, c[9][0], .6), [(v, 0, (M_ if v < 0 else "") + str(abs(v))) for v in (-2, 2)] + [(0, 3, "3")])
        A.curve(fl, lambda x: 3 * x * x + 3, -2.9, 2.9, ease((t - c[9][0] - .3) / 1.2), col=CURVE)
        lay_text(fl, c[9][0] + 1.0, t, 120, 230, [N_("graph of "), I_("y"), N_(" = 3"), I_("x"), U_("2"), N_(" + 3")], 32, DIM)
        u = appear(t, c[10][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (1000, 450, 1780, 540), fill=MINT + (255,), r=30)
            mtext(d, 1040, 466, [N_("a square, "), I_("x"), U_("2"), N_(", is never negative")], 40, NAVY); comp(fl, l2, u)
        lay_text(fl, c[10][0] + 2.4, t, 1000, 590, [N_("so 3"), I_("x"), U_("2"), N_(" + 3 is at least 3")], 42)
        u = appear(t, c[11][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (1000, 700, 1500, 790), fill=TURQ + (255,), r=45)
            d.text((1250, 745), "Always uphill", font=F("Bold", 42), fill=INK, anchor="mm"); comp(fl, l2, u)
        comp(fr, fl, g)

# Watch out! cards (from the opener's table and the Chapter Summary cautions)
CARDS = [("Q 1 c–f, l", "C2", [[N_("A negative power goes further from 0.")]]),
         ("Q 1 g–o, s, t; Q 2 e, f, h, i", "C1", [[N_("Change roots and fractions into powers first.")]]),
         ("Q 1 p–t; Q 2 f–o", "C3", [[N_("Never differentiate the top and bottom,")], [N_("or each bracket, on its own.")]]),
         ("Q 2 a–c; Q 3 d", "C4", [[N_("A number on its own differentiates to 0.")]]),
         ("Q 3 to 7, 10, 11", "C5", [[N_("Differentiate first, then put in the "), I_("x"), N_("-coordinate.")]]),
         ("Q 4, 10, 11", None, [[N_("Coordinates need both "), I_("x"), N_(" and "), I_("y"), N_(".")]])]
FLAG = [[N_("Challenge: you need to write d"), I_("y"), N_("/d"), I_("x"), N_(" as a sum of")], [N_("squares, a step not shown in this section.")]]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    base.eye_icon(d, 140, 115, 34)
    d.text((195, 115), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 122), "The traps in Exercise 12.1", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k in range(7):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w, h = 820, 190
        x = 110 + (k % 2) * 860 if k < 6 else 110 + 430; y = 180 + (k // 2) * 212
        if k < 6:
            q, cid, lines = CARDS[k]
            d.rounded_rectangle((x, y, x + w, y + h), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=AMBER)
            qw = F("Bold", 26).getlength(q); d.rounded_rectangle((x + 40, y + 18, x + 70 + qw, y + 62), 22, fill=AMBER)
            d.text((x + 55, y + 40), q, font=F("Bold", 26), fill=NAVY, anchor="lm")
            if cid:
                cw = F("Bold", 24).getlength(cid) + 40; cx = x + 90 + qw
                d.rounded_rectangle((cx, y + 18, cx + cw, y + 62), 22, outline=NAVY, width=3); d.text((cx + cw / 2, y + 40), cid, font=F("Bold", 24), fill=NAVY, anchor="mm")
            base.eye_icon(d, x + w - 46, y + 40, 22)
        else:
            lines = FLAG
            d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(253, 236, 234)); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=RED)
            fx, fy = x + 48, y + 20
            d.line((fx, fy, fx, fy + 40), fill=RED, width=5); d.polygon([(fx, fy), (fx + 32, fy), (fx + 24, fy + 10), (fx + 32, fy + 20), (fx, fy + 20)], fill=RED)
            d.text((fx + 50, y + 40), "Question Alert · Q 14", font=F("Bold", 28), fill=(179, 38, 30), anchor="lm")
        for i, ln in enumerate(lines): mtext(d, x + 40, y + 84 + i * 46, ln, 32, NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("The power rule, term by term", "Q 1, 2"), ("The gradient at a point", "Q 3 to 11"), ("Uphill or downhill", "Q 12, 13, 14")]
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 12.1 · The gradient function", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, idea=sc_idea, power=sc_power, point=sc_point, uphill=sc_uphill,
               watch=sc_watch, turn=base.sc_turn, end=sc_end)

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
    lq.sh("python3", os.path.join(MY, "..", "music.py"), "voice.wav", "mix.wav")
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
          "-shortest", "IGCSE_AddMath_Ex12.1_lecture_v1.mp4")
    print("done", flush=True)
