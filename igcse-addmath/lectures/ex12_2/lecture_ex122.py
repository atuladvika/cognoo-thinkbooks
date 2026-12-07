"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 12.2 (the chain rule): concept-led lecture.
Atul Sir's guided lecture · Exercise 12.2. Script: IGCSE_AddMath_Ex12.2_lecture_script.md (approved 1 Dec 2026).
Reuses the helpers of ../ex12_1 (which builds on ../ex1_2 to ../ex1_6) and the renderer of ../q1/lecture_q1.py.
Worked examples are outside the exercise, the Try-one-first warm-up ((3x - 2)^5 at (1, 1)) and the opener's Watch out! examples.
Amber (caution colours) is used only on the Watch out! slide. Exercise 12.2 has no Question Alert."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(MY, "..", "ex12_1"))
import lecture_ex121 as e1
from lecture_ex121 import *
import lecture_ex12 as base
import lecture_q1 as lq
MY = os.path.dirname(os.path.abspath(__file__))   # after the star import, which brings ex12_1's MY
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.2 is about brackets raised to a power.", O, 300),
                L("The chain rule differentiates them without expanding.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The chain rule: d y by d x equals d y by d u, times d u by d x.", K, 600),
                L("Two. Differentiate the outside first, then multiply by the derivative of the inside.", K, 600),
                L("Three. Rewrite fractions and roots as powers before you start.", O, 600),
                L("Four. For the gradient at a point, find d y by d x first, then put in the x-coordinate.", O, 1000)]),
 ("idea", 0.4, [L("Take two x plus one, all to the power ten.", O, 400), L("Would you expand it?", Q, 1500),
                L("That would take far too long. There is a better way.", O, 600), L("Think of gears in a chain.", O, 300),
                L("If u turns twice as fast as x, and y turns three times as fast as u,", O, 300),
                L("then y turns six times as fast as x.", K, 600), L("Rates along a chain multiply. That is the chain rule.", K, 800),
                L("Now take x squared plus one, all cubed.", O, 400), L("Call the inside u. Then y is u cubed.", O, 400),
                L("d y by d u is three u squared. d u by d x is two x.", A, 400),
                L("Multiply them, and put the inside back: six x, times x squared plus one, all squared.", A, 1000)]),
 ("chain", 0.4, [L("Concept one: outside, then inside.", O, 500),
                 L("With practice, you can do it in your head, in three steps.", O, 400),
                 L("Take three x plus four, to the power six.", O, 300),
                 L("Outside first: six, times the bracket to the power five. Keep the bracket as it is.", A, 400),
                 L("Then inside: the derivative of three x plus four is three.", A, 300),
                 L("Multiply: eighteen, times three x plus four, to the power five.", K, 600),
                 L("Now seven minus two x, to the power four.", O, 300),
                 L("The inside has a minus two x, so its derivative is minus two.", K, 300),
                 L("So the answer starts with minus eight.", A, 600),
                 L("When the inside is a quadratic, its derivative has an x in it.", O, 300),
                 L("x squared minus four x, all cubed, gives three times the bracket squared, times two x minus four.", A, 600),
                 L("Atul Sir's expert tip: never forget the inside.", K, 1100)]),
 ("rewrite", 0.4, [L("Concept two: fractions and roots.", O, 500), L("Take six over four x minus one, all squared.", O, 400),
                   L("Rewrite it first: six, times the bracket to the minus two.", K, 400),
                   L("Outside: minus twelve, times the bracket to the minus three.", A, 300), L("Inside: times four.", A, 300),
                   L("Then move the bracket back down. Minus forty-eight, over the bracket cubed.", O, 600),
                   L("Roots work the same way. The root of six x plus one is the bracket to the power one half.", O, 400),
                   L("Outside gives a half, times the bracket to the minus one half. Inside gives six.", A, 400),
                   L("Tidy it up: three, over the root of six x plus one.", A, 600),
                   L("A cube root is the power one third. A root on the bottom gives a negative power.", K, 1100)]),
 ("point", 0.4, [L("Concept three: the gradient at a point.", O, 500),
                 L("Take the root of x squared plus nine, at the point four, five.", O, 400),
                 L("The chain rule gives x, over the root of x squared plus nine.", A, 300),
                 L("Put in x equals four. The gradient is four fifths.", A, 600),
                 L("Now, where is the gradient zero on y equals x squared minus four x plus seven, all cubed?", Q, 1500),
                 L("d y by d x is three times the bracket squared, times two x minus four.", O, 300),
                 L("That bracket is never zero here, so only two x minus four can be zero.", K, 400),
                 L("x is two. And a point needs y too: put x equals two into the curve.", O, 300),
                 L("The bracket is three, so y is twenty-seven. The point is two, twenty-seven.", A, 600),
                 L("Atul Sir's expert tip: differentiate first, then substitute. And find y from the curve.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, two and three: multiply by the derivative of the inside.", O, 700),
                 L("Question one c and g, two c, and three e and h: a minus in front of x inside makes its derivative negative.", O, 700),
                 L("Questions two and three, five and eight: rewrite roots and fractions as powers first.", O, 700),
                 L("Question one e to h, two h, and three f: a number in front stays in front.", O, 700),
                 L("Questions four to seven: differentiate first, then put in the x-coordinate. On the y-axis, x is zero.", O, 700),
                 L("And question seven: coordinates need both x and y.", O, 1000)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
e1.ROUT[:] = ["REWRITE", "OUTSIDE", "INSIDE", "CHECK"]
def br(inner, p=None):            # (inner)^p
    return [N_("(")] + inner + [N_(")")] + ([U_(p)] if p else [])

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 12.2", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "The chain rule", font=F("Bold", 64), fill=TURQ)
    d.text((112, 430), "Atul Sir's guided lecture · Exercise 12.2", font=F("Medium", 34), fill=WHITE)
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
        d.text((bx + 30, by + 26), "Brackets to a power,", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "differentiated without expanding.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Outside, then inside", "Fractions and roots", "Gradient at a point"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 590, x + w, 650), fill=MINT + (255,), r=30); d.text((x + w / 2, 620), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    boxes = [(110, 220, 940, 560), (980, 220, 1810, 560), (110, 600, 940, 940), (980, 600, 1810, 940)]
    titles = ["The chain rule", "Outside, then inside", "Rewrite first", "At a point"]
    for k in range(4):
        b = boxes[k]; t0 = c[1 + k][0]
        if not need_card(fr, t, t0 - .1, b, k + 1, titles[k]): continue
        lay = layer(); d = ImageDraw.Draw(lay); x0, y0 = b[0] + 60, b[1] + 120
        if k == 0:
            mtext(d, x0, y0, DYDX + [N_(" = d"), I_("y"), N_("/d"), I_("u"), N_(" × d"), I_("u"), N_("/d"), I_("x")], 50, TURQ)
            u = appear(t, t0 + 1.2)
            if u > 0:
                l2 = layer(); d2 = ImageDraw.Draw(l2); xe = mtext(d2, x0, y0 + 110, [I_("y"), N_(" = (")], 46)
                rrect(d2, (xe - 6, y0 + 104, xe + 150, y0 + 166), outline=TURQ + (255,), w=3, r=18)
                xe = mtext(d2, xe + 4, y0 + 110, [N_("inside")], 46, TURQ); mtext(d2, xe + 6, y0 + 110, [N_(")"), U_("n")], 46)
                d2.text((xe + 90, y0 + 128), "the inside is u", font=F("Medium", 28), fill=DIM); comp(lay, l2, u)
        elif k == 1:
            mtext(d, x0 + 40, y0 + 10, [N_("(   …   )"), U_("n")], 64)
            for j, (txt, xy, t1) in enumerate([("1  outside: the power", (x0 + 300, y0 - 6), t0 + .6), ("2  × the inside's derivative", (x0 + 300, y0 + 60), t0 + 2.2)]):
                v = appear(t, t1)
                if v > 0:
                    l2 = layer(); d2 = ImageDraw.Draw(l2); d2.text(xy, txt, font=F("Bold", 30), fill=TURQ if j == 0 else WHITE); comp(lay, l2, v)
        elif k == 2:
            mtext(d, x0, y0 - 20, [N_("k / (…)"), U_("n"), N_("  =  k(…)"), U_("−n")], 46)
            v = appear(t, t0 + 1.6)
            if v > 0:
                l2 = layer(); d2 = ImageDraw.Draw(l2); mtext(d2, x0, y0 + 80, [([N_("…")], "r"), N_("  =  (…)"), U_("½")], 46, TURQ); comp(lay, l2, v)
        else:
            A = Axes(b[0] + 110, b[3] - 40, 70, 22, (-.2, 3), (-.5, 8)); A.draw(lay, 1)
            A.curve(lay, lambda x: x * x, 0, 2.8, 1)
            A.dot(lay, 2, 4, 1); v = appear(t, t0 + .8)
            if v > 0: seg(A, lay, 2, 4, 4, .8, a=v)
            mtext(d, b[0] + 360, b[1] + 130, DYDX + [N_(" first,")], 36)
            mtext(d, b[0] + 360, b[1] + 190, [N_("then put in "), I_("x")], 36, TURQ)
        comp(fr, lay, appear(t, t0))

def gear(d, cx, cy, r, teeth, ang, col, lab):
    pts = []; n = teeth * 4
    for i in range(n):
        a = ang + 2 * math.pi * i / n; rr = r + 12 if (i % 4) in (1, 2) else r - 8
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col + (255,)); d.ellipse((cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55), fill=CARD + (255,))
    d.text((cx, cy), lab, font=F("BoldItalic", max(26, int(r * .45))), fill=WHITE, anchor="mm")

def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("Why the "), BT("chain rule?")])
    p2, p3 = c[3][0], c[7][0]
    if t < p2 + .2:
        g = 1 - appear(t, p2 - .3, .4); fl = layer()
        lay_text(fl, c[0][0], t, 200, 300, [I_("y"), N_(" = (2"), I_("x"), N_(" + 1)"), U_("10")], 80)
        u = appear(t, c[1][0] + .3)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); k = min(10, int((t - c[1][0] - .3) * 4) + 1)
            for j in range(k): mtext(d, 200 + 150 * (j % 5), 470 + 80 * (j // 5), [N_("(2"), I_("x"), N_(" + 1)")], 40, DIM)
            d.text((1200, 520), "× 10 brackets …", font=F("Bold", 44), fill=WHITE); comp(fl, l2, u)
        u = appear(t, c[2][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (1150, 620, 1760, 720), fill=(253, 236, 234, 255), r=30)
            base_mark = __import__("lecture_ex14").mark; base_mark(d, 1200, 670, False)
            d.text((1250, 670), "expanding: far too long", font=F("Bold", 36), fill=(179, 38, 30), anchor="lm"); comp(fl, l2, u)
        comp(fr, fl, g)
    if p2 - .3 <= t < p3 + .2:
        g = appear(t, p2, .4) * (1 - appear(t, p3 - .3, .4)); fl = layer(); d = ImageDraw.Draw(fl)
        w = 0.6 * max(0, t - p2)
        rx, ru, ry = 210, 105, 35; X0, Y0 = 330, 600
        cu = (X0 + rx + ru + 4, Y0); cy_ = (cu[0] + ru + ry + 4, Y0)
        gear(d, X0, Y0, rx, 30, w, OCEAN, "x"); gear(d, cu[0], cu[1], ru, 15, -2 * w + math.pi / 15, TEAL, "u"); gear(d, cy_[0], cy_[1], ry, 5, 6 * w, TURQ, "y")
        comp(fr, fl, g); fl = layer()
        lay_text(fl, c[4][0] + .4, t, 1000, 330, [N_("d"), I_("u"), N_("/d"), I_("x"), N_(" = 2:  "), I_("u"), N_(" turns 2 × as fast as "), I_("x")], 40)
        lay_text(fl, c[4][0] + 2.0, t, 1000, 420, [N_("d"), I_("y"), N_("/d"), I_("u"), N_(" = 3:  "), I_("y"), N_(" turns 3 × as fast as "), I_("u")], 40)
        lay_text(fl, c[5][0] + .2, t, 1000, 540, DYDX + [N_(" = 3 × 2 = 6")], 54, TURQ)
        u = appear(t, c[6][0])
        if u > 0:
            l2 = layer(); dd = ImageDraw.Draw(l2); rrect(dd, (1000, 660, 1700, 750), fill=TURQ + (255,), r=45)
            dd.text((1350, 705), "Rates along a chain multiply", font=F("Bold", 36), fill=INK, anchor="mm"); comp(fl, l2, u)
        comp(fr, fl, g)
    if t >= p3 - .3:
        g = appear(t, p3, .4); fl = layer()
        u = appear(t, p3 + .1)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 200, 260, [I_("y"), N_(" = (")], 70)
            if t > c[8][0]: rrect(d, (xe - 8, 256, xe + 250, 350), outline=TURQ + (255,), w=4, r=22); d.text((xe + 120, 380), "u", font=F("BoldItalic", 40), fill=TURQ, anchor="mt")
            xe = mtext(d, xe, 260, [I_("x"), U_("2"), N_(" + 1")], 70); mtext(d, xe + 8, 260, [N_(")"), U_("3")], 70); comp(fl, l2, u)
        panel(fl, c[8][0] + .5, t, (200, 470, 900, 640)); panel(fl, c[8][0] + .5, t, (980, 470, 1720, 640))
        lay_text(fl, c[8][0] + .6, t, 240, 500, [I_("y"), N_(" = "), I_("u"), U_("3")], 46)
        lay_text(fl, c[8][0] + .6, t, 1020, 500, [I_("u"), N_(" = "), I_("x"), U_("2"), N_(" + 1")], 46)
        lay_text(fl, c[9][0], t, 240, 570, [N_("d"), I_("y"), N_("/d"), I_("u"), N_(" = 3"), I_("u"), U_("2")], 46, TURQ)
        lay_text(fl, c[9][0] + 1.8, t, 1020, 570, [N_("d"), I_("u"), N_("/d"), I_("x"), N_(" = 2"), I_("x")], 46, TURQ)
        lay_text(fl, c[10][0], t, 200, 720, DYDX + [N_(" = 3"), I_("u"), U_("2"), N_(" × 2"), I_("x")], 54)
        lay_text(fl, c[10][0] + 1.6, t, 200, 820, [N_("       = 6"), I_("x"), N_("("), I_("x"), U_("2"), N_(" + 1)"), U_("2")], 54, TURQ)
        comp(fr, fl, g)

def chain_card(fr, t, y, expr, outside, inside, result, t0, to, ti, tr, inside_hl=None):
    panel(fr, t0 - .2, t, (110, y, 1810, y + 210))
    lay_text(fr, t0, t, 150, y + 30, [I_("y"), N_(" = ")] + expr, 50)
    lay_text(fr, to, t, 150, y + 120, [N_("outside: ")] + outside, 40, WHITE)
    lay_text(fr, ti, t, 860, y + 120, [N_("× inside: ")] + inside, 40, TURQ)
    u = appear(t, tr)
    if u > 0:
        l2 = layer(); d = ImageDraw.Draw(l2); w = mwidth(result, 44) + 60
        rrect(d, (1780 - w, y + 30, 1780, y + 100), fill=TURQ + (255,), r=35); mtext(d, 1780 - w + 30, y + 38, result, 44, INK); comp(fr, l2, u)

def sc_chain(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Outside, then "), BT("inside")])
    e1.routine(fr, t, [None, c[3][0], c[4][0], c[5][0]])
    lay_text(fr, c[1][0], t, 110, 190, [B_("Three steps: outside, inside, multiply.")], 34, TURQ)
    chain_card(fr, t, 260, br([N_("3"), I_("x"), N_(" + 4")], "6"), [N_("6"), *br([N_("3"), I_("x"), N_(" + 4")], "5")], [N_("3")],
               [N_("18"), *br([N_("3"), I_("x"), N_(" + 4")], "5")], c[2][0], c[3][0] + .2, c[4][0] + .6, c[5][0] + .2)
    chain_card(fr, t, 500, br([N_("7 " + M_ + " 2"), I_("x")], "4"), [N_("4"), *br([N_("7 " + M_ + " 2"), I_("x")], "3")], [N_(M_ + "2")],
               [N_(M_ + "8"), *br([N_("7 " + M_ + " 2"), I_("x")], "3")], c[6][0], c[6][0] + 1.0, c[7][0] + .6, c[8][0] + .2)
    chain_card(fr, t, 740, br([I_("x"), U_("2"), N_(" " + M_ + " 4"), I_("x")], "3"), [N_("3"), *br([I_("x"), U_("2"), N_(" " + M_ + " 4"), I_("x")], "2")],
               br([N_("2"), I_("x"), N_(" " + M_ + " 4")]), [N_("3"), *br([I_("x"), U_("2"), N_(" " + M_ + " 4"), I_("x")], "2"), *br([N_("2"), I_("x"), N_(" " + M_ + " 4")])],
               c[9][0], c[10][0] + .3, c[10][0] + 2.6, c[10][0] + 4.0)
    tip(fr, c[11][0], t, (110, 975, 1810, 1050), "Atul Sir's expert tip:", "never forget the inside.", 34)

def sc_rewrite(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("Fractions and "), BT("roots")])
    p2 = c[6][0]
    if t < p2 + .2:
        g = 1 - appear(t, p2 - .3, .4); fl = layer()
        e1.routine(fl, t, [c[2][0], c[3][0], c[4][0], c[5][0]])
        u = appear(t, c[1][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 150, 300, [I_("y"), N_(" = ")], 64)
            frac(d, xe, 300 - 40, [N_("6")], br([N_("4"), I_("x"), N_(" " + M_ + " 1")], "2"), 64); comp(fl, l2, u)
        lay_text(fl, c[2][0] + .3, t, 150, 470, [N_("= 6"), *br([N_("4"), I_("x"), N_(" " + M_ + " 1")], M_ + "2")], 56)
        lay_text(fl, c[3][0] + .3, t, 150, 580, [N_("outside:  " + M_ + "12"), *br([N_("4"), I_("x"), N_(" " + M_ + " 1")], M_ + "3")], 50)
        lay_text(fl, c[4][0] + .1, t, 900, 580, [N_("×  4")], 50, TURQ)
        u = appear(t, c[5][0] + .4)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 150, 740, DYDX + [N_(" = ")], 56, TURQ)
            frac(d, xe, 740 - 36, [N_(M_ + "48")], br([N_("4"), I_("x"), N_(" " + M_ + " 1")], "3"), 56, TURQ); comp(fl, l2, u)
        u = appear(t, c[3][0] + .8)
        if u > 0:      # number line: -2 steps to -3
            l2 = layer(); d = ImageDraw.Draw(l2); y = 520; X = lambda v: 1250 + (v + 5) * 90
            d.line((X(-5), y, X(0), y), fill=WHITE, width=3)
            for v in range(-5, 1):
                d.line((X(v), y - 10, X(v), y + 10), fill=WHITE, width=3); d.text((X(v), y + 20), (M_ + str(-v)) if v < 0 else "0", font=F("Medium", 28), fill=DIM, anchor="mt")
            s = ease((t - c[3][0] - 1.6) / .9); xv = -2 - s
            d.ellipse((X(xv) - 14, y - 14, X(xv) + 14, y + 14), fill=TURQ, outline=WHITE, width=3)
            d.text((X(-2.5), y - 60), "one less", font=F("Medium", 28), fill=TURQ, anchor="mm"); comp(fl, l2, u)
        comp(fr, fl, g)
    if t >= p2 - .3:
        g = appear(t, p2, .4); fl = layer()
        e1.routine(fl, t, [p2 + 1.5, c[7][0], c[7][0] + 2.5, c[8][0]])
        u = appear(t, p2 + .1)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 150, 300, [I_("y"), N_(" = ")], 64)
            mtext(d, xe, 300, [([N_("6"), I_("x"), N_(" + 1")], "r")], 64); comp(fl, l2, u)
        lay_text(fl, p2 + 2.6, t, 760, 300, [N_("= "), *br([N_("6"), I_("x"), N_(" + 1")], "½")], 64)
        lay_text(fl, c[7][0] + .2, t, 150, 450, [N_("outside:  ½"), *br([N_("6"), I_("x"), N_(" + 1")], M_ + "½")], 50)
        lay_text(fl, c[7][0] + 2.6, t, 900, 450, [N_("×  6")], 50, TURQ)
        u = appear(t, c[8][0] + .3)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 150, 610, DYDX + [N_(" = ")], 56, TURQ)
            frac(d, xe, 610 - 36, [N_("3")], [([N_("6"), I_("x"), N_(" + 1")], "r")], 56, TURQ); comp(fl, l2, u)
        u = appear(t, c[9][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (150, 800, 1770, 940), fill=MINT + (255,), r=30)
            mtext(d, 200, 818, [N_("cube root = power "), N_("1/3")], 40, NAVY)
            mtext(d, 200, 872, [N_("root on the bottom: "), N_("1/"), ([I_("x")], "r"), N_(" = "), I_("x"), U_(M_ + "½")], 40, NAVY); comp(fl, l2, u)
        comp(fr, fl, g)

def sc_point(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("The gradient at "), BT("a point")])
    p2 = c[4][0]
    if t < p2 + .2:
        g = 1 - appear(t, p2 - .3, .4); fl = layer()
        f = lambda x: math.sqrt(x * x + 9)
        A = Axes(330, 840, 110, 70, (-1, 6), (-.5, 8)); A.draw(fl, appear(t, .1, .6), [(v, 0, str(v)) for v in (2, 4, 6)] + [(0, v, str(v)) for v in (3, 5, 7)])
        A.curve(fl, f, -1, 6, ease((t - c[1][0]) / 1.2))
        A.dot(fl, 4, 5, appear(t, c[1][0] + 1.0), label="(4, 5)", side="u")
        u = appear(t, c[1][0] + .2)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 1080, 260, [I_("y"), N_(" = ")], 52); mtext(d, xe, 260, [([I_("x"), U_("2"), N_(" + 9")], "r")], 52); comp(fl, l2, u)
        u = appear(t, c[2][0] + .2)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 1080, 400, DYDX + [N_(" = ")], 52, TURQ)
            frac(d, xe, 400 - 34, [I_("x")], [([I_("x"), U_("2"), N_(" + 9")], "r")], 52, TURQ); comp(fl, l2, u)
        u = appear(t, c[3][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); xe = mtext(d, 1080, 560, [I_("x"), N_(" = 4:  ")], 52)
            xe = frac(d, xe, 560 - 34, [N_("4")], [([N_("25")], "r")], 52); mtext(d, xe + 10, 560, [B_(" = 4/5")], 52, TURQ); comp(fl, l2, u)
            seg(A, fl, 4, 5, .8, 2, a=u)
        comp(fr, fl, g)
    if t >= p2 - .3:
        g = appear(t, p2, .4); fl = layer()
        f = lambda x: (x * x - 4 * x + 7) ** 3
        A = Axes(300, 900, 140, 2.4, (-.6, 4.6), (-20, 260), step=50)
        A.draw(fl, appear(t, p2 + .2, .6), [(v, 0, str(v)) for v in (1, 2, 3, 4)] + [(0, 27, "27")])
        A.curve(fl, f, .2, 3.8, ease((t - p2 - .3) / 1.2))
        lay_text(fl, p2 + .2, t, 1000, 230, [I_("y"), N_(" = "), *br([I_("x"), U_("2"), N_(" " + M_ + " 4"), I_("x"), N_(" + 7")], "3")], 46)
        lay_text(fl, c[5][0] + .2, t, 1000, 330, DYDX + [N_(" = 3"), *br([I_("x"), U_("2"), N_(" " + M_ + " 4"), I_("x"), N_(" + 7")], "2"), *br([N_("2"), I_("x"), N_(" " + M_ + " 4")])], 40, TURQ)
        u = appear(t, c[6][0])
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (1000, 420, 1810, 500), fill=MINT + (255,), r=30)
            mtext(d, 1030, 434, [N_("the bracket is never 0 here")], 36, NAVY); comp(fl, l2, u)
        lay_text(fl, c[6][0] + 2.0, t, 1000, 540, [N_("2"), I_("x"), N_(" " + M_ + " 4 = 0,  so  "), I_("x"), N_(" = 2")], 46)
        lay_text(fl, c[7][0] + 1.6, t, 1000, 640, [I_("y"), N_(" = (4 " + M_ + " 8 + 7)"), U_("3"), N_(" = 3"), U_("3")], 46)
        u = appear(t, c[8][0] + .6)
        if u > 0:
            l2 = layer(); d = ImageDraw.Draw(l2); rrect(d, (1000, 740, 1500, 820), fill=TURQ + (255,), r=40)
            d.text((1250, 780), "point (2, 27)", font=F("Bold", 38), fill=INK, anchor="mm"); comp(fl, l2, u)
            seg(A, fl, 2, 27, 0, .8, a=u); A.dot(fl, 2, 27, u)
        comp(fr, fl, g)
    tip(fr, c[9][0], t, (110, 960, 1810, 1040), "Atul Sir's expert tip:", "differentiate first, then substitute. And find y from the curve.", 32)

CARDS = [("Q 1, 2, 3", "C6", [[N_("Multiply by the derivative of the inside.")]]),
         ("Q 1 c, g; Q 2 c; Q 3 e, h", None, [[N_("A minus in front of "), I_("x"), N_(" inside:")], [N_("its derivative is negative.")]]),
         ("Q 2; Q 3; Q 5, 8", "C1", [[N_("Rewrite roots and fractions as powers first.")]]),
         ("Q 1 e–h; Q 2 h; Q 3 f", None, [[N_("A number in front stays in front.")]]),
         ("Q 4 to 7", "C5", [[N_("Differentiate first, then put in the")], [I_("x"), N_("-coordinate.")], [I_("y"), N_("-axis: "), I_("x"), N_(" = 0.  "), I_("x"), N_("-axis: "), I_("y"), N_(" = 0.")]]),
         ("Q 7", None, [[N_("Coordinates need both "), I_("x"), N_(" and "), I_("y"), N_(".")]])]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    base.eye_icon(d, 140, 115, 34)
    d.text((195, 115), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 122), "The traps in Exercise 12.2", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k, (q, cid, lines) in enumerate(CARDS):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w, h = 820, 240
        x = 110 + (k % 2) * 860; y = 190 + (k // 2) * 275
        d.rounded_rectangle((x, y, x + w, y + h), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=AMBER)
        qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 22, x + 70 + qw, y + 68), 23, fill=AMBER)
        d.text((x + 55, y + 45), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
        if cid:
            cw = F("Bold", 26).getlength(cid) + 40; cx = x + 90 + qw
            d.rounded_rectangle((cx, y + 22, cx + cw, y + 68), 23, outline=NAVY, width=3); d.text((cx + cw / 2, y + 45), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
        base.eye_icon(d, x + w - 50, y + 45, 24)
        for i, ln in enumerate(lines): mtext(d, x + 40, y + 90 + i * 46, ln, 32, NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("Outside, then inside", "Q 1"), ("Fractions and roots", "Q 2, 3"), ("The gradient at a point", "Q 4 to 8")]
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 12.2 · The chain rule", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, idea=sc_idea, chain=sc_chain, rewrite=sc_rewrite, point=sc_point,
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
          "-shortest", "IGCSE_AddMath_Ex12.2_lecture_v1.mp4")
    print("done", flush=True)
