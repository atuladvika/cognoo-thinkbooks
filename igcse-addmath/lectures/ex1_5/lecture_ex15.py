"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.5 (graphs of y = |f(x)|, f linear): concept-led lecture.
Atul Sir's guided lecture · Exercise 1.5. Script: IGCSE_AddMath_Ex1.5_lecture_script.md (approved 29 Nov 2026).
Reuses the helpers of ../ex1_2, ../ex1_3, ../ex1_4 and the renderer of ../q1/lecture_q1.py. Worked examples are outside
the exercise, the Try-one-first warm-up and the opener's Watch out! examples; exercise questions only get pointers.
Amber (caution colours) is used only on the Watch out! slide."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
for d_ in ("ex1_2", "ex1_3", "ex1_4"): sys.path.insert(0, os.path.join(MY, "..", d_))
import lecture_ex12 as base
import lecture_ex14 as e14
from lecture_ex12 import *
from lecture_ex13 import eq_line, nline, nshade, RED
from lecture_ex14 import mark, marked, chip
import lecture_q1 as lq
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.5, we draw modulus graphs.", O, 300),
                L("Draw a line, flip what is below, and read the picture.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. To sketch the modulus of f, draw f, then reflect the part below the x-axis.", K, 600),
                L("Two. The corner of the V sits on the x-axis, where the inside is zero.", O, 600),
                L("Three. Put x equals zero to find where the graph meets the y-axis.", O, 600),
                L("Four. Where two graphs meet, their x-values solve the equation.", K, 1000)]),
 ("sketch", 0.4, [L("Concept one: sketch the graph of a modulus.", O, 500), L("Take y equals the modulus of three x minus six.", O, 400),
                  L("First, sketch the line y equals three x minus six.", O, 300),
                  L("It meets the x-axis where three x minus six is zero: at x equals two.", A, 400),
                  L("Now reflect the part below the x-axis up above it.", K, 500), L("That gives a V, with its corner at two, zero.", O, 300),
                  L("Put x equals zero: the graph meets the y-axis at six.", A, 600),
                  L("Now a number outside the modulus.", O, 300), L("y equals the modulus of x plus one, minus two.", O, 300),
                  L("The V moves left one, and down two.", K, 300), L("Its corner is at minus one, minus two.", A, 300),
                  L("Now it crosses the x-axis twice: at minus three, and at one.", A, 600),
                  L("And a minus sign in front? Take three, minus the modulus of x minus one.", O, 300),
                  L("The V turns upside down. Its top is at one, three.", K, 400),
                  L("It meets the x-axis at minus two and at four.", A, 1000)]),
 ("range", 0.4, [L("Concept two: the range on a domain.", O, 500), L("Take two x minus four, for x from minus one to five.", O, 400),
                 L("As a straight line, it runs from minus six up to six.", A, 500), L("Now take its modulus, on the same domain.", O, 400),
                 L("Both ends give six.", A, 400), L("So is the range just six?", Q, 1500),
                 L("No. The corner, at x equals two, is inside the domain. There the value is zero.", K, 400),
                 L("So the range runs from zero to six.", K, 1000),
                 L("Atul Sir's expert tip: check the ends and the corner, every time.", K, 1100)]),
 ("meet", 0.4, [L("Concept three: solve an equation by drawing.", O, 500), L("Draw the V of the modulus of two x minus two.", O, 300),
                L("And the line y equals x plus one.", O, 400), L("Where do they meet?", Q, 1500), L("Twice. So expect two answers.", K, 400),
                L("Two x minus two equals x plus one gives x equals three.", A, 300),
                L("Minus, two x minus two, equals x plus one gives one third.", A, 400),
                L("Put each back into the original equation to check.", K, 400),
                L("Both work. The picture tells you how many answers to look for.", K, 1000)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one: the corner sits on the x-axis, where the inside equals zero.", O, 700),
                 L("Question three: a number outside the modulus moves the whole V up or down.", O, 700),
                 L("Questions three c, four c and five: a minus sign in front turns the V upside down.", O, 700),
                 L("Questions four, five and seven: the smallest value may be at the corner, not at an end.", O, 700),
                 L("Questions six c and eight c: check each answer in the original equation.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
base.ROUT = ["SKETCH", "REFLECT", "MARK", "READ"]
GREY = (90, 110, 130)

def flipcurve(A, fr, f, x0, x1, u, grow=1.0, col=CURVE):
    """Draw f on [x0, x1] (grown by 'grow'); the part below the x-axis is lifted towards |f| as u goes 0 -> 1."""
    g = lambda x: f(x) if f(x) >= 0 else f(x) * (1 - 2 * u)
    A.curve(fr, g, x0, x1, grow, col=col)

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.5", font=F("Bold", 96), fill=WHITE)
    mtext(d, 110, 320, [("Graphs of ", "b"), ("y", "i"), (" = |f(", "b"), ("x", "i"), (")|", "b")], 76, TURQ)
    d.text((112, 440), "Atul Sir's guided lecture · Exercise 1.5", font=F("Medium", 34), fill=WHITE)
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
        rrect(d, (bx, by, bx + 740, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Draw a line, flip what is below,", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "and read the picture.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Sketch, move, flip", "Range on a domain", "Solve by drawing"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 600, x + w, 660), fill=MINT + (255,), r=30); d.text((x + w / 2, 630), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    boxes = [(110, 220, 940, 560), (980, 220, 1810, 560), (110, 600, 940, 940), (980, 600, 1810, 940)]
    titles = ["Reflect", "The corner", "The y-axis point", "Solve by graph"]
    for k in range(4):
        b = boxes[k]
        if not need_card(fr, t, c[1 + k][0] - .1, b, k + 1, titles[k]): continue
        A = Axes(b[0] + 300, b[3] - 95, 52, 40, (-3, 6), (-2, 4)); A.draw(fr, appear(t, c[1 + k][0]))
        u = ease((t - c[1 + k][0] - .5) / 1.2)
        if k == 0:
            A.curve(fr, lambda x: x - 2, 0, 5.5, 1, col=GREY, w=4, alpha=appear(t, c[1][0]))
            flipcurve(A, fr, lambda x: x - 2, 0, 5.5, u)
        elif k == 1:
            A.curve(fr, lambda x: abs(x - 2), -1, 5.5, 1); A.dot(fr, 2, 0, appear(t, c[2][0] + .6), label="corner", side="d")
        elif k == 2:
            A.curve(fr, lambda x: abs(x - 2), -1, 5.5, 1); A.dot(fr, 0, 2, appear(t, c[3][0] + .6), label="x = 0", side="r")
        else:
            A.curve(fr, lambda x: abs(x - 2), -1, 5.5, 1); A.curve(fr, lambda x: x / 2, -1, 5.5, 1, col=TURQ)
            for xx in (4 / 3, 4): A.dot(fr, xx, xx / 2, appear(t, c[4][0] + .6))

def sc_sketch(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Sketch the graph of "), BT("a modulus")])
    A = Axes(550, 545, 105, 45, (-4, 5), (-7, 7), 2)
    A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (-3, -2, 1, 2, 4)] + [(0, v, str(v)) for v in (-6, -2, 2, 6)])
    p2, p3 = c[7][0], c[12][0]
    if t < p2 + .3:
        g = 1 - appear(t, p2 - .2, .5); fl = layer()
        base.routine(fl, t, [c[2][0], c[4][0], c[5][0], None])
        card(fl, c[1][0] - .1, t, (1150, 260, 1810, 350), [("y", "i"), (" = |3", "n"), ("x", "i"), (" " + MINUS + " 6|", "n")], 46)
        u = ease((t - c[4][0]) / 1.4) if t >= c[4][0] else 0
        if u > 0: A.curve(fl, lambda x: 3 * x - 6, 0, 2, 1, col=GREY, w=4)
        flipcurve(A, fl, lambda x: 3 * x - 6, 0, 4.2, u, ease((t - c[2][0]) / 1.2))
        A.dot(fl, 2, 0, appear(t, c[3][0] + .8), label="(2, 0)", side="d")
        A.dot(fl, 0, 6, appear(t, c[6][0] + .8), label="(0, 6)", side="l")
        eq_line(fl, c[3][0], t, 1150, 400, [("3", "n"), ("x", "i"), (" " + MINUS + " 6 = 0  at  ", "n"), ("x", "i"), (" = 2", "n")], 36)
        pill(fl, c[4][0] + .4, t, (1150, 470, 1600, 530), "Reflect what is below", MINT, NAVY, 26)
        comp(fr, fl, g)
    if p2 - .2 <= t < p3 + .3:
        g = appear(t, p2, .5) * (1 - appear(t, p3 - .2, .5)); fl = layer()
        card(fl, c[8][0] - .1, t, (1150, 260, 1810, 350), [("y", "i"), (" = |", "n"), ("x", "i"), (" + 1| " + MINUS + " 2", "n")], 46)
        s = ease((t - c[9][0]) / 1.6) if t >= c[9][0] else 0
        A.curve(fl, lambda x: abs(x), -4, 5, 1, col=GREY, w=4, alpha=appear(t, c[8][0]))
        A.curve(fl, lambda x: abs(x + s) - 2 * s, -4, 5, 1)
        pill(fl, c[9][0], t, (1150, 400, 1600, 460), "Left 1, down 2", MINT, NAVY, 28)
        A.dot(fl, -1, -2, appear(t, c[10][0]), label="(−1, −2)", side="d")
        A.dot(fl, -3, 0, appear(t, c[11][0] + .6), label="(−3, 0)", side="l"); A.dot(fl, 1, 0, appear(t, c[11][0] + 1.6), label="(1, 0)", side="r")
        comp(fr, fl, g)
    if t >= p3 - .2:
        g = appear(t, p3, .5); fl = layer()
        card(fl, c[12][0] + .3, t, (1150, 260, 1810, 350), [("y", "i"), (" = 3 " + MINUS + " |", "n"), ("x", "i"), (" " + MINUS + " 1|", "n")], 46)
        s = ease((t - c[13][0]) / 1.4) if t >= c[13][0] else 0
        A.curve(fl, lambda x: (1 - 2 * s) * abs(x - 1) + 3 * s, -4, 5, appear(t, c[12][0] + .5))
        pill(fl, c[13][0], t, (1150, 400, 1600, 460), "Minus in front: upside down", MINT, NAVY, 24)
        A.dot(fl, 1, 3, appear(t, c[13][0] + 1.4), label="top (1, 3)", side="u")
        A.dot(fl, -2, 0, appear(t, c[14][0]), label="(−2, 0)", side="l"); A.dot(fl, 4, 0, appear(t, c[14][0] + .8), label="(4, 0)", side="r")
        comp(fr, fl, g)

def sc_range(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("The range "), BT("on a domain")])
    A = Axes(380, 560, 120, 42, (-2, 6), (-7, 7), 2)
    A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (-1, 2, 5)] + [(0, v, str(v)) for v in (-6, 6)])
    card(fr, c[1][0] - .1, t, (1250, 220, 1810, 310), [("2", "n"), ("x", "i"), (" " + MINUS + " 4,  " + MINUS + "1 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 5", "n")], 38)
    f = lambda x: 2 * x - 4
    u = ease((t - c[3][0]) / 1.4) if t >= c[3][0] else 0
    if u > 0: A.curve(fr, f, -1, 2, 1, col=GREY, w=4)
    flipcurve(A, fr, f, -1, 5, u, ease((t - c[1][0]) / 1.2))
    v = appear(t, c[2][0]) * (1 - appear(t, c[3][0], .6))
    if v > 0:
        lay = layer(); d = ImageDraw.Draw(lay); X, Y0 = A.P(0, -6); _, Y1 = A.P(0, 6)
        d.rounded_rectangle((X - 9, Y1, X + 9, Y0), 9, fill=GREY + (230,)); comp(fr, lay, v)
        pill(fr, c[2][0], t, (1250, 350, 1650, 410), "Line: −6 to 6", (200, 210, 220), NAVY, 28) if t < c[3][0] else None
    card(fr, c[3][0], t, (1250, 350, 1810, 440), [("|2", "n"), ("x", "i"), (" " + MINUS + " 4|", "n"), (",  same domain", "n")], 38)
    A.dot(fr, -1, 6, appear(t, c[4][0]), label="(−1, 6)", side="l"); A.dot(fr, 5, 6, appear(t, c[4][0] + .6), label="(5, 6)", side="r")
    pill(fr, c[5][0], t, (1250, 480, 1600, 540), "Range just 6?", MINT, NAVY, 28)
    if t >= c[6][0]:
        pul = .5 + .5 * math.sin((t - c[6][0]) * 5); A.dot(fr, 2, 0, appear(t, c[6][0]), label="corner (2, 0)", side="d")
        lay = layer(); d = ImageDraw.Draw(lay); X, Y = A.P(2, 0); d.ellipse((X - 32, Y - 32, X + 32, Y + 32), outline=TURQ + (int(120 + 120 * pul),), width=5); comp(fr, lay, 1)
    A.shade_y(fr, 0, 6, appear(t, c[7][0]))
    pill(fr, c[7][0], t, (1250, 580, 1700, 650), "0 ≤ f(x) ≤ 6", TURQ, INK, 34)
    tip(fr, c[8][0], t, (1250, 720, 1810, 800), "TIP", "Ends and corner.", 30)

def sc_meet(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("Solve an equation "), BT("by drawing")])
    A = Axes(270, 800, 160, 88, (-1, 5), (-1, 6)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (1, 2, 3, 4)] + [(0, v, str(v)) for v in (2, 4)])
    A.curve(fr, lambda x: abs(2 * x - 2), -.9, 4, ease((t - c[1][0]) / 1.3))
    A.curve(fr, lambda x: x + 1, -.9, 4.8, ease((t - c[2][0]) / 1.3), col=TURQ)
    eq_line(fr, c[1][0], t, 1250, 240, [("y", "i"), (" = |2", "n"), ("x", "i"), (" " + MINUS + " 2|", "n")], 40, CURVE)
    eq_line(fr, c[2][0], t, 1250, 305, [("y", "i"), (" = ", "n"), ("x", "i"), (" + 1", "n")], 40, TURQ)
    pts = [(3, 4), (1 / 3, 4 / 3)]
    if t >= c[3][0] + 1.0:
        pul = .5 + .5 * math.sin((t - c[3][0]) * 5); lay = layer(); d = ImageDraw.Draw(lay)
        for x_, y_ in pts:
            X, Y = A.P(x_, y_); d.ellipse((X - 30, Y - 30, X + 30, Y + 30), outline=WHITE + (int(100 + 140 * pul),), width=5)
        comp(fr, lay, appear(t, c[3][0] + 1.0))
    pill(fr, c[4][0], t, (1250, 380, 1700, 440), "Two crossings: two answers", MINT, NAVY, 24)
    eq_line(fr, c[5][0], t, 1250, 480, [("2", "n"), ("x", "i"), (" " + MINUS + " 2 = ", "n"), ("x", "i"), (" + 1  ", "n"), ("⇒", "s"), ("  x", "i"), (" = 3", "n")], 34)
    eq_line(fr, c[6][0], t, 1250, 550, [(MINUS + "(2", "n"), ("x", "i"), (" " + MINUS + " 2) = ", "n"), ("x", "i"), (" + 1  ", "n"), ("⇒", "s"), ("  x", "i"), (" = 1/3", "n")], 34)
    for k, (x_, y_) in enumerate(pts):
        u = appear(t, c[5 + k][0] + .6)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); X, Y0 = A.P(x_, 0); _, Y1 = A.P(x_, y_); yy = Y1
        while yy < Y0: d.line((X, yy, X, min(yy + 14, Y0)), fill=WHITE + (200,), width=3); yy += 24
        comp(fr, lay, u)
    eq_line(fr, c[7][0], t, 1250, 650, [("|4| = 4", "n")], 34, DIM); marked(fr, c[8][0], t, 1440, 672, True)
    eq_line(fr, c[7][0] + .8, t, 1250, 720, [("|" + MINUS + "4/3| = 4/3", "n")], 34, DIM); marked(fr, c[8][0] + .3, t, 1540, 742, True)
    tip(fr, c[8][0] + .8, t, (1250, 820, 1810, 900), "TIP", "Count the crossings first.", 28)

TRAPS = [("Q 1", None, "The corner sits on the x-axis, where the inside equals 0."),
         ("Q 3", "C10", "A number outside the modulus moves the whole V up or down."),
         ("Q 3 c, 4 c, 5", "C10", "A minus sign in front of the modulus turns the V upside down."),
         ("Q 4, 5, 7", "C4", "The smallest value may be at the corner, not at an end of the domain."),
         ("Q 6 c, 8 c", "C8", "Check each answer in the original equation.")]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.5", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k, (q, cid, txt) in enumerate(TRAPS):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        x = 110 + (k % 2) * 860; y = 210 + (k // 2) * 270; w = 820
        if k == 4: x = 110 + 430
        d.rounded_rectangle((x, y, x + w, y + 240), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + 240), 7, fill=AMBER)
        qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 26, x + 70 + qw, y + 72), 23, fill=AMBER)
        d.text((x + 55, y + 49), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
        if cid:
            cw = F("Bold", 26).getlength(cid) + 40; cx = x + 90 + qw
            d.rounded_rectangle((cx, y + 26, cx + cw, y + 72), 23, outline=NAVY, width=3); d.text((cx + cw / 2, y + 49), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
        eye_icon(d, x + w - 50, y + 49, 24)
        words = txt.split(); line = ""; yy = y + 96; f = F("Medium", 34)
        for w_ in words:
            if f.getlength(line + w_) > w - 90: d.text((x + 40, yy), line, font=f, fill=NAVY); yy += 48; line = ""
            line += w_ + " "
        d.text((x + 40, yy), line, font=f, fill=NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("Sketch, move or flip a V", "Q 1, 2, 3"), ("The range on a domain", "Q 4, 5, 7"), ("Solve by drawing", "Q 6, 8, 9")]
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.5 · Graphs of y = |f(x)|", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, sketch=sc_sketch, range=sc_range, meet=sc_meet,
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
          "-shortest", "IGCSE_AddMath_Ex1.5_lecture_v1.mp4")
    print("done", flush=True)
