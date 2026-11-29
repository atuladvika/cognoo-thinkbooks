"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.1 (mappings): concept-led lecture, v2.
Atul Sir's guided lecture · Exercise 1.1. Script: IGCSE_AddMath_Ex1.1_lecture_script_v2.md (approved 29 Nov 2026).
Rebuild of the 25 Nov lecture to the current cognoo-lecture-video skill. Reuses the helpers of ../ex1_2 to ../ex1_6 and the
renderer of ../q1/lecture_q1.py. Worked examples are outside the exercise, the Try-one-first warm-up and the practice question.
Amber (caution colours) is used only on the Watch out! slide."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
for d_ in ("ex1_2", "ex1_3", "ex1_4", "ex1_6"): sys.path.insert(0, os.path.join(MY, "..", d_))
import lecture_ex12 as base
import lecture_ex16 as e16
from lecture_ex12 import *
from lecture_ex13 import eq_line, RED
from lecture_ex14 import mark, marked, chip
from lecture_ex16 import mtext_u as mtext, need_card
import lecture_q1 as lq
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.1, we sort mappings into three kinds.", O, 300), L("One-one, many-one, and one-many.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500), L("One. x is mapped to x plus one: three goes to four.", O, 500),
                L("Two. The domain says which inputs are allowed.", K, 600),
                L("Three. A table of values: put in inputs, write down outputs.", O, 600),
                L("Four. A horizontal line finds inputs that share an output. A vertical line finds the outputs of one input.", O, 1000)]),
 ("poly", 0.4, [L("Concept one: three kinds of mapping.", O, 500), L("One-one: each output comes from just one input.", O, 500),
                L("Many-one: two or more inputs share an output.", O, 500), L("One-many: one input gives two outputs.", O, 800),
                L("To decide, test a pair of inputs.", K, 300),
                L("Take x is mapped to x squared minus four. Try two, and minus two.", O, 400),
                L("Both give zero. Two inputs, one output: many-one.", A, 600), L("Always try a pair with opposite signs.", K, 800),
                L("A sketch helps too. Here is x cubed minus three x.", O, 400),
                L("One horizontal line meets it three times: many-one.", A, 500),
                L("But every horizontal line meets two x minus three just once: one-one.", A, 1000)]),
 ("rational", 0.4, [L("Concept two: a fraction with x below.", O, 500), L("Take six over x plus one, for x greater than zero.", O, 400),
                    L("One gives three. Two gives two. Five gives one.", A, 400), L("As x grows, the output keeps shrinking.", O, 300),
                    L("Can it ever come back to a value it had before?", Q, 1500), L("No. Every horizontal line meets it once.", K, 1000)]),
 ("expo", 0.4, [L("Concept three: a number to the power x.", O, 500), L("Take three to the power x.", O, 300),
                L("Each step to the right multiplies the output by three.", A, 400), L("It only ever rises.", K, 300),
                L("So no two inputs can share an output.", K, 1000)]),
 ("domain", 0.4, [L("Concept four: the domain can change the answer.", O, 500),
                  L("On all real numbers, x squared minus four is many-one.", O, 400),
                  L("Now allow only x greater than or equal to zero.", O, 300), L("The left half of the curve is gone.", O, 300),
                  L("Every horizontal line now meets it once. Same rule, now one-one.", K, 600), L("So always read the domain first.", K, 1000)]),
 ("many", 0.4, [L("Concept five: one input, two outputs.", O, 500), L("Map each number to its square roots.", O, 400),
                L("Four goes to two, and to minus two.", A, 300), L("Nine goes to three, and to minus three.", A, 400),
                L("One input, two outputs: that is one-many.", K, 500), L("Watch for a plus or minus sign in the rule.", K, 1000)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500), L("Question two: try inputs with opposite signs.", O, 700),
                 L("Question three: odd powers do not behave like x squared. Test before you decide.", O, 700),
                 L("Questions five and seven: read the domain before you test.", O, 700),
                 L("Question six: the same rule shape as question two, but a different domain.", O, 700),
                 L("Question eight: read the plus or minus sign carefully.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try all eight!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
base.ROUT = ["READ", "TEST", "SKETCH", "NAME"]
GREY = (90, 110, 130)
MAPS = ("  ↦  ", "s")

def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.1", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "Mappings", font=F("Bold", 84), fill=TURQ)
    d.text((112, 440), "Atul Sir's guided lecture · Exercise 1.1", font=F("Medium", 34), fill=WHITE)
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
        rrect(d, (bx, by, bx + 700, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Three kinds of mapping:", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "one-one, many-one, one-many.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Polynomials", "Fractions", "Powers", "Domain", "Two outputs"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 600, x + w, 660), fill=MINT + (255,), r=30); d.text((x + w / 2, 630), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    if need_card(fr, t, c[1][0] - .1, (110, 220, 940, 560), 1, "Mapping notation"):
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 170, 300, [("x", "i"), MAPS, ("x", "i"), (" + 1", "n")], 50)
        for cx in (300, 640): d.ellipse((cx - 60, 400, cx + 60, 520), outline=TEAL, width=3, fill=CARD)
        d.text((300, 460), "3", font=F("Bold", 44), fill=WHITE, anchor="mm")
        u = ease((t - c[1][0] - .6) / .7); arrow(d, (340, 460), (590, 460), u, WHITE + (255,))
        if u >= 1: d.text((640, 460), "4", font=F("Bold", 44), fill=TURQ, anchor="mm")
        comp(fr, lay, appear(t, c[1][0]))
    if need_card(fr, t, c[2][0] - .1, (980, 220, 1810, 560), 2, "The domain"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for k, (p, txt) in enumerate((([("x", "i"), (" ∈ ℝ", "s")], "every real number"), ([("x", "i"), (" > 0", "s")], "positive numbers only"))):
            y = 320 + k * 110; rrect(d, (1020, y, 1280, y + 70), fill=(245, 252, 253, 255), r=35); mtext(d, 1050, y + 8, p, 40, NAVY)
            d.text((1310, y + 35), txt, font=F("Medium", 30), fill=TURQ, anchor="lm")
        comp(fr, lay, appear(t, c[2][0]))
    if need_card(fr, t, c[3][0] - .1, (110, 600, 940, 940), 3, "Table of values"):
        lay = layer(); d = ImageDraw.Draw(lay); tx, ty = 170, 690
        rrect(d, (tx, ty, tx + 520, ty + 60), fill=TURQ + (255,), r=12)
        d.text((tx + 130, ty + 30), "x", font=F("BoldItalic", 30), fill=INK, anchor="mm"); mtext(d, tx + 350, ty + 10, [("x", "i"), ("²", "n")], 30, INK)
        for k, (a, b) in enumerate((("−1", "1"), ("0", "0"), ("1", "1"))):
            if t < c[3][0] + .5 + .5 * k: continue
            ry = ty + 70 + k * 56; d.rounded_rectangle((tx, ry, tx + 520, ry + 50), 10, fill=CARD, outline=TEAL, width=2)
            d.text((tx + 130, ry + 25), a, font=F("Medium", 28), fill=WHITE, anchor="mm"); d.text((tx + 390, ry + 25), b, font=F("Bold", 28), fill=TURQ, anchor="mm")
        comp(fr, lay, appear(t, c[3][0]))
    if need_card(fr, t, c[4][0] - .1, (980, 600, 1810, 940), 4, "Line tests"):
        A = Axes(1395, 900, 60, 50, (-3, 3), (-.5, 4.5)); A.draw(fr, appear(t, c[4][0]))
        A.curve(fr, lambda x: x * x / 2, -2.8, 2.8, 1)
        tt = t - c[4][0]
        if tt > .4:
            yv = 1.5 + 1.2 * math.sin(tt * 1.5); A.dash_h(fr, yv, -3, 3, 1); A.dot(fr, math.sqrt(2 * yv), yv, 1); A.dot(fr, -math.sqrt(2 * yv), yv, 1)
        if tt > 3.5:
            lay = layer(); d = ImageDraw.Draw(lay); xv = 1.5 * math.sin(tt); X, Y0 = A.P(xv, -.5); _, Y1 = A.P(xv, 4.5)
            yy = Y1
            while yy < Y0: d.line((X, yy, X, min(yy + 14, Y0)), fill=WHITE + (200,), width=3); yy += 24
            comp(fr, lay, 1)

def sc_poly(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Three kinds of "), BT("mapping")])
    pB, pC = c[4][0], c[8][0]
    if t < pB + .3:
        g = 1 - appear(t, pB - .2, .5); fl = layer()
        base.kind_panel(fl, t, c[1][0], 110, "One-one", "each output has one input", ["1", "2", "3"], ["5", "6", "7"], [(0, 0), (1, 1), (2, 2)])
        base.kind_panel(fl, t, c[2][0], 700, "Many-one", "inputs share an output", ["−1", "1", "2"], ["1", "4"], [(0, 0), (1, 0), (2, 1)])
        base.kind_panel(fl, t, c[3][0], 1290, "One-many", "one input, two outputs", ["4", "9"], ["2", "−2", "3"], [(0, 0), (0, 1), (1, 2)])
        comp(fr, fl, g)
    if pB - .2 <= t < pC + .3:
        g = appear(t, pB, .5) * (1 - appear(t, pC - .2, .5)); fl = layer()
        base.routine(fl, t, [c[5][0], c[5][0] + 1.2, None, None])
        card(fl, c[5][0] - .1, t, (110, 230, 820, 320), [("x", "i"), MAPS, ("x", "i"), ("² " + MINUS + " 4", "n")], 46)
        ci, co, cy = 1150, 1600, 560
        u = appear(t, c[5][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay)
            for cx, lab in ((ci, "inputs"), (co, "outputs")):
                d.ellipse((cx - 100, cy - 200, cx + 100, cy + 200), outline=TEAL, width=4, fill=CARD + (230,)); d.text((cx, cy + 220), lab, font=F("Medium", 24), fill=DIM, anchor="mt")
            for k, v in enumerate(("2", "−2")):
                py = cy - 90 + k * 180; d.text((ci, py), v, font=F("Bold", 44), fill=WHITE, anchor="mm")
                w_ = ease((t - c[5][0] - 1.4 - .6 * k) / .7); arrow(d, (ci + 45, py), (co - 50, cy), w_, WHITE + (255,))
                if w_ >= 1: d.text((co, cy), "0", font=F("Bold", 52), fill=TURQ, anchor="mm")
            comp(fr if False else fl, lay, u)
        for k, (a, b) in enumerate((("2", "4 − 4 = 0"), ("−2", "4 − 4 = 0"))):
            eq_line(fl, c[6][0] + .4 * k, t, 150, 400 + k * 80, [(a, "b"), ("   " + b, "n")], 40)
        if t >= c[6][0]:
            pul = .5 + .5 * math.sin((t - c[6][0]) * 5); lay = layer(); d = ImageDraw.Draw(lay)
            d.ellipse((co - 55, cy - 55, co + 55, cy + 55), outline=TURQ + (int(140 + 110 * pul),), width=6); comp(fl, lay, appear(t, c[6][0]))
        pill(fl, c[6][0] + .8, t, (150, 600, 780, 670), "Two inputs, one output: many-one", TURQ, INK, 28)
        tip(fl, c[7][0], t, (150, 720, 1000, 800), "TIP", "Try a pair with opposite signs.", 30)
        comp(fr, fl, g)
    if t >= pC - .2:
        g = appear(t, pC, .5); fl = layer()
        base.routine(fl, t, [c[5][0], c[5][0] + 1.2, c[8][0], c[9][0]])
        A = Axes(560, 600, 130, 75, (-3, 3), (-4, 4)); A.draw(fl, 1, [(v, 0, str(v)) for v in (-2, -1, 1, 2)] + [(0, v, str(v)) for v in (-2, 2)])
        p2 = c[10][0]; fade = 1 - appear(t, p2 - .2, .5)
        A.curve(fl, lambda x: x ** 3 - 3 * x, -2.25, 2.25, ease((t - pC) / 1.4), alpha=fade)
        eq_line(fl, pC, t, 1200, 280, [("y", "i"), (" = ", "n"), ("x", "i"), ("³ " + MINUS + " 3", "n"), ("x", "i")], 44, CURVE) if t < p2 else None
        if t < p2:
            A.dash_h(fl, 1, -3, 3, appear(t, c[9][0]))
            for k, xr in enumerate((-1.532, -0.347, 1.879)): A.dot(fl, xr, 1, appear(t, c[9][0] + .35 * k))
            pill(fl, c[9][0] + 1.2, t, (1200, 380, 1700, 445), "3 crossings: many-one", TURQ, INK, 28)
        else:
            A.curve(fl, lambda x: 2 * x - 3, -.5, 3, ease((t - p2) / 1.0))
            eq_line(fl, p2, t, 1200, 280, [("y", "i"), (" = 2", "n"), ("x", "i"), (" " + MINUS + " 3", "n")], 44, CURVE)
            yv = .5 + 2.5 * math.sin((t - p2) * 1.2); A.dash_h(fl, yv, -3, 3, appear(t, p2 + .6)); A.dot(fl, (yv + 3) / 2, yv, appear(t, p2 + .6))
            pill(fl, p2 + 1.5, t, (1200, 380, 1750, 445), "1 crossing each time: one-one", TURQ, INK, 28)
        comp(fr, fl, g)

def sc_rational(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("A fraction "), BT("with x below")])
    A = Axes(220, 820, 110, 80, (-1, 8), (-1, 6)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (1, 2, 5)] + [(0, v, str(v)) for v in (1, 2, 3)])
    u = appear(t, c[1][0] - .1)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1150, 220, 1810, 370), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        x2 = mtext(d, 1190, 268, [("x", "i"), MAPS], 44); e16.frac(d, x2, 236, [("6", "n")], [("x", "i"), (" + 1", "n")], 40) if hasattr(e16, "frac") else None
        comp(fr, lay, u)
    chip(fr, c[1][0] + .5, t, 1150, 400, [("x", "i"), (" > 0", "s")], 34)
    f = lambda x: 6 / (x + 1)
    A.curve(fr, f, 0.02, 8, ease((t - c[1][0] - .3) / 1.6))
    for k, (x_, y_) in enumerate(((1, 3), (2, 2), (5, 1))):
        A.dot(fr, x_, y_, appear(t, c[2][0] + .9 * k), label=f"({x_}, {y_})", side="r")
    pill(fr, c[3][0], t, (1150, 500, 1650, 565), "Outputs keep shrinking", MINT, NAVY, 28)
    pill(fr, c[4][0], t, (1150, 590, 1650, 655), "Back to an old value?", MINT, NAVY, 28)
    if t >= c[5][0]:
        yv = 2.6 + 2.0 * math.sin((t - c[5][0]) * 1.3); A.dash_h(fr, yv, -1, 8, appear(t, c[5][0])); A.dot(fr, 6 / yv - 1, yv, appear(t, c[5][0]))
        pill(fr, c[5][0] + .5, t, (1150, 690, 1700, 755), "1 crossing each time: one-one", TURQ, INK, 28)

def sc_expo(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("A number to "), BT("the power x")])
    A = Axes(560, 860, 150, 60, (-3, 3), (-1, 10)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (-1, 1, 2)] + [(0, v, str(v)) for v in (1, 3, 9)])
    u = appear(t, c[1][0] - .1)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1150, 230, 1700, 320), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        mtext(d, 1190, 246, [("x", "i"), MAPS, ("3", "n"), ("x", "u")], 46); comp(fr, lay, u)
    pts = [(-1, 1 / 3, "(−1, 1/3)"), (0, 1, "(0, 1)"), (1, 3, "(1, 3)"), (2, 9, "(2, 9)")]
    for k, (x_, y_, lab) in enumerate(pts):
        A.dot(fr, x_, y_, appear(t, c[2][0] + .7 * k), label=lab, side="l" if k < 3 else "r")
        if k:
            v = appear(t, c[2][0] + .7 * k)
            if v > 0:
                lay = layer(); d = ImageDraw.Draw(lay); X, Y = A.P((x_ + pts[k - 1][0]) / 2, (y_ + pts[k - 1][1]) / 2)
                d.text((X + 30, Y), "× 3", font=F("Bold", 28), fill=TURQ, anchor="lm"); comp(fr, lay, v)
    A.curve(fr, lambda x: 3 ** x, -3, 2.09, ease((t - c[2][0] - 2.6) / 1.4))
    pill(fr, c[3][0], t, (1150, 360, 1600, 425), "It only ever rises", MINT, NAVY, 28)
    if t >= c[4][0]:
        yv = 4 + 3.5 * math.sin((t - c[4][0]) * 1.3); A.dash_h(fr, yv, -3, 3, appear(t, c[4][0])); A.dot(fr, math.log(yv, 3), yv, appear(t, c[4][0]))
        pill(fr, c[4][0] + .4, t, (1150, 460, 1700, 525), "No shared outputs: one-one", TURQ, INK, 28)

def sc_domain(fr, t, D, c):
    hdr(fr, t, "CONCEPT 4", [B("The domain can "), BT("change the answer")])
    A = Axes(700, 650, 115, 66, (-3, 3), (-5, 5)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (-2, 2)] + [(0, v, str(v)) for v in (-4, 4)])
    par = lambda x: x * x - 4
    left = 1 - .8 * appear(t, c[3][0], .8)
    A.curve(fr, par, -2.9, 0, ease((t - c[1][0]) / 1.0), alpha=left)
    A.curve(fr, par, 0, 2.9, ease((t - c[1][0] - .5) / 1.0))
    eq_line(fr, c[1][0], t, 1250, 250, [("y", "i"), (" = ", "n"), ("x", "i"), ("² " + MINUS + " 4", "n")], 50, CURVE)
    if c[1][0] + .8 <= t < c[4][0]:
        A.dash_h(fr, 0, -3, 3, appear(t, c[1][0] + .8)); A.dot(fr, -2, 0, appear(t, c[1][0] + 1.2) * left); A.dot(fr, 2, 0, appear(t, c[1][0] + 1.2))
    chip(fr, c[2][0], t, 1250, 350, [("x", "i"), (" ≥ 0", "s"), ("  only", "b")], 40)
    if t >= c[4][0]:
        yv = 1 + 3.5 * math.sin((t - c[4][0]) * 1.0); yv = max(-3.9, yv)
        A.dash_h(fr, yv, -3, 3, appear(t, c[4][0])); A.dot(fr, math.sqrt(yv + 4), yv, 1)
    pill(fr, c[4][0] + .4, t, (1250, 470, 1800, 540), "Same rule, now one-one", TURQ, INK, 30)
    tip(fr, c[5][0], t, (1250, 590, 1810, 670), "TIP", "Read the domain first.", 30)

def sc_many(fr, t, D, c):
    hdr(fr, t, "CONCEPT 5", [B("One input, "), BT("two outputs")])
    card(fr, c[1][0] - .1, t, (110, 230, 1000, 330), [("x", "i"), MAPS, ("the square roots of ", "n"), ("x", "i")], 44)
    ci, co, cy = 400, 900, 690
    u = appear(t, c[1][0] + .3)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        for cx, lab in ((ci, "inputs"), (co, "outputs")):
            d.ellipse((cx - 100, cy - 220, cx + 100, cy + 220), outline=TEAL, width=4, fill=CARD + (230,)); d.text((cx, cy + 240), lab, font=F("Medium", 24), fill=DIM, anchor="mt")
        comp(fr, lay, u)
    def fan(t0, src, y, outs):
        u = appear(t, t0 - .1)
        if u <= 0: return
        lay = layer(); d = ImageDraw.Draw(lay); d.text((ci, y), src, font=F("Bold", 48), fill=WHITE, anchor="mm")
        for k, (o, oy) in enumerate(outs):
            v = ease((t - t0 - .2 - .7 * k) / .6)
            if v <= 0: continue
            arrow(d, (ci + 45, y), (co - 45, oy), v, WHITE + (255,))
            if v > .95: d.text((co, oy), o, font=F("Bold", 44), fill=TURQ, anchor="mm")
        comp(fr, lay, u)
    fan(c[2][0], "4", cy - 100, [("2", cy - 160), ("−2", cy - 50)])
    fan(c[3][0], "9", cy + 110, [("3", cy + 60), ("−3", cy + 170)])
    pill(fr, c[4][0], t, (1150, 560, 1780, 640), "One input, two outputs: one-many", TURQ, INK, 28)
    tip(fr, c[5][0], t, (1150, 680, 1780, 780), "TIP", "Watch for ± in the rule.", 32)

TRAPS = [("Q 2", "C1", [[("Try inputs with opposite signs.", "n")]]),
         ("Q 3", "C1", [[("Odd powers do not behave like ", "n"), ("x", "i"), ("².", "n")]]),
         ("Q 5, Q 7", "C2", [[("Read the domain before you test.", "n")]]),
         ("Q 6", "C1", [[("Same rule shape as Q 2, but a", "n")], [("different domain.", "n")]]),
         ("Q 8", "C3", [[("Read the ± sign carefully.", "n")]])]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.1", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k, (q, cid, lines) in enumerate(TRAPS):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        x = 110 + (k % 2) * 860; y = 210 + (k // 2) * 270; w = 820
        if k == 4: x = 110 + 430
        d.rounded_rectangle((x, y, x + w, y + 240), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + 240), 7, fill=AMBER)
        qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 26, x + 70 + qw, y + 72), 23, fill=AMBER)
        d.text((x + 55, y + 49), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
        cw = F("Bold", 26).getlength(cid) + 40; cx = x + 90 + qw
        d.rounded_rectangle((cx, y + 26, cx + cw, y + 72), 23, outline=NAVY, width=3); d.text((cx + cw / 2, y + 49), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
        eye_icon(d, x + w - 50, y + 49, 24)
        for i, ln in enumerate(lines): mtext(d, x + 40, y + 100 + i * 50, ln, 34, NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("The three kinds, on polynomial rules", "Q 1, 2, 3"), ("A fraction with x below", "Q 5, 7"),
                ("A number to the power x", "Q 4"), ("The domain can change the answer", "Q 6"), ("One input, two outputs", "Q 8")]
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.1 · Mappings", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, poly=sc_poly, rational=sc_rational, expo=sc_expo, domain=sc_domain, many=sc_many,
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
          "-shortest", "IGCSE_AddMath_Ex1.1_lecture_v2.mp4")
    print("done", flush=True)
