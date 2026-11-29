"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.7 (the graph of a function and its inverse): concept-led lecture.
Atul Sir's guided lecture · Exercise 1.7. Script: IGCSE_AddMath_Ex1.7_lecture_script.md (approved 29 Nov 2026).
Reuses the helpers of ../ex1_2 to ../ex1_6 and the renderer of ../q1/lecture_q1.py. Worked examples are outside the
exercise, the Try-one-first warm-up, the practice questions and the opener's Watch out! examples.
Amber (caution colours) is used only on the Watch out! slide; the Q 4 Question Alert uses the guide's red flag."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
for d_ in ("ex1_2", "ex1_3", "ex1_4", "ex1_6"): sys.path.insert(0, os.path.join(MY, "..", d_))
import lecture_ex12 as base
import lecture_ex16 as e16           # patches superscript support into the shared helpers
from lecture_ex12 import *
from lecture_ex13 import frac, eq_line, RED
from lecture_ex14 import mark, marked, chip
from lecture_ex16 import mtext_u as mtext, INV, finv, need_card
import lecture_q1 as lq
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.7, we draw a function and its inverse together.", O, 300),
                L("The line y equals x works like a mirror.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The graphs of f and its inverse are mirror images in the line y equals x.", K, 600),
                L("Two. If a, b is on f, then b, a is on the inverse.", O, 600),
                L("Three. Where f meets the y-axis, the inverse meets the x-axis.", O, 600),
                L("Four. If a function is its own inverse, its graph is its own mirror image.", K, 1000)]),
 ("reflect", 0.4, [L("Concept one: reflect in the line y equals x.", O, 500),
                   L("Take f of x equals three x minus two, for x from zero to two.", O, 400),
                   L("Sketch it, and mark the key points: the two ends, and where it meets the x-axis.", O, 400),
                   L("Now draw the line y equals x, lightly.", O, 400), L("Swap the coordinates of each key point.", K, 300),
                   L("Zero, minus two becomes minus two, zero. Two, four becomes four, two.", A, 500),
                   L("Join them. The inverse stops where f stops.", K, 600), L("Curves work the same way.", O, 300),
                   L("Take x minus one, all squared, for x greater than or equal to one.", O, 400),
                   L("Swap its points: one, zero becomes zero, one. Three, four becomes four, three.", A, 400),
                   L("The half U turns into a square root curve.", K, 1000),
                   L("Atul Sir's expert tip: reflect every key point, including the end points.", K, 1100)]),
 ("explain", 0.4, [L("Concept two: explain, find, and sketch an inverse.", O, 500),
                   L("Take five, minus x minus two, all squared, for x greater than or equal to two.", O, 400),
                   L("Why does it have an inverse?", Q, 1500),
                   L("Its turning point is at x equals two, the start of the domain.", O, 300),
                   L("After that it only falls. So it is one-one.", K, 600), L("Write y, swap x and y, and solve.", O, 300),
                   L("Keep the plus root, because y is at least two.", K, 400),
                   L("The inverse is two, plus the root of five minus x.", A, 500),
                   L("Sketch both. The top, two, five, reflects to five, two.", O, 1000)]),
 ("self", 0.4, [L("Concept three: a function that is its own inverse.", O, 500), L("Take f of x equals six minus x.", O, 400),
                L("Swap x and y: x equals six minus y.", A, 300), L("So y is six minus x again. The inverse is f itself.", K, 600),
                L("Look at the graph: one, five and five, one are both on it.", O, 400),
                L("Reflect it in y equals x, and it lands on itself.", K, 600),
                L("Its graph is symmetrical about the line y equals x.", K, 1000)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, two and six: reflect the end points too. The inverse stops where f stops.", O, 700),
                 L("Questions three and five: the inverse of a squared graph is a square root graph.", O, 700),
                 L("Question four: two to the power x never reaches zero, so its inverse never reaches the y-axis.", O, 700),
                 L("Question seven a: explain with one-one. A turning point inside the domain stops f having an inverse.", O, 700),
                 L("Question eight b: if the inverse is f itself, reflecting the graph in y equals x gives the same graph.", O, 900),
                 L("And one red flag. In question four, the inverse of two to the power x comes in a later chapter.", O, 300),
                 L("Sketch g inverse by reflecting g in y equals x.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
base.ROUT = ["SKETCH", "DASH", "SWAP", "REFLECT"]
GREY = (90, 110, 130)
ARR = ("  →  ", "s")

def mirror(A, fr, a, lo, hi):
    A.curve(fr, lambda x: x, lo, hi, 1, col=WHITE, w=2, alpha=a * .55)
    if a > 0:
        lay = layer(); d = ImageDraw.Draw(lay); X, Y = A.P(hi, hi); d.text((X + 10, Y), "y = x", font=F("BoldItalic", 28), fill=WHITE, anchor="lm"); comp(fr, lay, a * .8)
def travel(A, fr, t, t0, a, b, lab=None, dur=1.0, side="r"):
    """A key point (a, b) on f travels across the mirror to (b, a)."""
    u = ease((t - t0) / dur)
    if t < t0: return
    x = a + (b - a) * u; y = b + (a - b) * u
    A.dot(fr, x, y, 1, col=TURQ, label=lab if u >= 1 else None, side=side)

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.7", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "Graphs of inverse functions", font=F("Bold", 64), fill=TURQ)
    d.text((112, 430), "Atul Sir's guided lecture · Exercise 1.7", font=F("Medium", 34), fill=WHITE)
    d.text((112, 482), "Chapter 1 · Functions", font=F("Medium", 30), fill=DIM)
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
        d.text((bx + 30, by + 26), "The line y = x", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "works like a mirror.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Reflect in y = x", "Explain, find, sketch", "Its own inverse"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 590, x + w, 650), fill=MINT + (255,), r=30); d.text((x + w / 2, 620), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    boxes = [(110, 220, 940, 560), (980, 220, 1810, 560), (110, 600, 940, 940), (980, 600, 1810, 940)]
    titles = ["Mirror in y = x", "Swap the point", "Axis points swap", "Its own mirror image"]
    for k in range(4):
        b = boxes[k]
        if not need_card(fr, t, c[1 + k][0] - .1, b, k + 1, titles[k]): continue
        A = Axes(b[0] + 330, b[3] - 70, 46, 46, (-1, 5), (-1, 4.5)); A.draw(fr, appear(t, c[1 + k][0]))
        mirror(A, fr, appear(t, c[1 + k][0]), -1, 4.5)
        u = ease((t - c[1 + k][0] - .5) / 1.0)
        if k == 0:
            A.curve(fr, lambda x: x * x / 4, 0, 4, 1); A.curve(fr, lambda x: 2 * math.sqrt(max(x, 0)), 0, 4, u, col=TURQ)
        elif k == 1:
            A.dot(fr, 1, 3, appear(t, c[2][0] + .2), label="(a, b)", side="r"); travel(A, fr, t, c[2][0] + .8, 1, 3, "(b, a)")
        elif k == 2:
            A.dot(fr, 0, 2, appear(t, c[3][0] + .2), label="(0, c)", side="r"); travel(A, fr, t, c[3][0] + .8, 0, 2, "(c, 0)")
        else:
            A.curve(fr, lambda x: 4 - x, -.5, 4.5, 1)
            if u > .5:
                pul = .5 + .5 * math.sin((t - c[4][0]) * 5); A.curve(fr, lambda x: 4 - x, -.5, 4.5, 1, col=TURQ, w=10, alpha=.3 + .3 * pul)

def sc_reflect(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Reflect in the line "), BT("y = x")])
    A = Axes(365, 635, 85, 85, (-3, 5), (-3, 5)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (-2, 2, 4)] + [(0, v, str(v)) for v in (-2, 2, 4)])
    p2 = c[7][0]
    if t < p2 + .3:
        g = 1 - appear(t, p2 - .2, .5); fl = layer()
        base.routine(fl, t, [c[2][0], c[3][0], c[4][0], c[6][0]])
        card(fl, c[1][0] - .1, t, (900, 260, 1810, 350), [("f(", "n"), ("x", "i"), (") = 3", "n"), ("x", "i"), (" " + MINUS + " 2,   0 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 2", "n")], 42)
        A.curve(fl, lambda x: 3 * x - 2, 0, 2, ease((t - c[1][0]) / 1.0))
        keys = [(0, -2, "(0, −2)", "(−2, 0)"), (2, 4, "(2, 4)", "(4, 2)"), (2 / 3, 0, "(2/3, 0)", "(0, 2/3)")]
        S1 = ["l", "r", "d"]; S2 = ["u", "r", "l"]
        for k, (a, b, l1, l2) in enumerate(keys):
            A.dot(fl, a, b, appear(t, c[2][0] + .5 * k), label=l1, side=S1[k])
        mirror(A, fl, appear(t, c[3][0]), -3, 5)
        for k, (a, b, l1, l2) in enumerate(keys):
            travel(A, fl, t, c[4][0] + .6 + .9 * k, a, b, l2, side=S2[k])
            u = appear(t, c[4][0] + .6 + .9 * k)
            if u > 0:
                lay = layer(); d = ImageDraw.Draw(lay); y = 400 + k * 70
                mtext(d, 920, y, [(l1, "n"), ARR, (l2, "n")], 38, TURQ); comp(fl, lay, u)
        A.curve(fl, lambda x: (x + 2) / 3, -2, 4, ease((t - c[6][0]) / 1.0), col=TURQ)
        pill(fl, c[6][0] + .8, t, (900, 640, 1500, 705), "The inverse stops where f stops", MINT, NAVY, 26)
        comp(fr, fl, g)
    if t >= p2 - .2:
        g = appear(t, p2, .5); fl = layer()
        card(fl, c[8][0] - .1, t, (900, 260, 1810, 350), [("f(", "n"), ("x", "i"), (") = (", "n"), ("x", "i"), (" " + MINUS + " 1)²,   ", "n"), ("x", "i"), (" ≥ 1", "s")], 42)
        mirror(A, fl, 1, -3, 5)
        A.curve(fl, lambda x: (x - 1) ** 2, 1, 3.2, ease((t - c[8][0]) / 1.0))
        keys = [(1, 0, "(1, 0)", "(0, 1)"), (2, 1, "(2, 1)", "(1, 2)"), (3, 4, "(3, 4)", "(4, 3)")]
        for k, (a, b, l1, l2) in enumerate(keys):
            A.dot(fl, a, b, appear(t, c[8][0] + .8 + .3 * k), label=l1, side="r")
            travel(A, fl, t, c[9][0] + .4 + .8 * k, a, b, None)
            u = appear(t, c[9][0] + .4 + .8 * k)
            if u > 0:
                lay = layer(); d = ImageDraw.Draw(lay); mtext(d, 920, 400 + k * 70, [(l1, "n"), ARR, (l2, "n")], 38, TURQ); comp(fl, lay, u)
        A.curve(fl, lambda x: 1 + math.sqrt(max(x, 0)), 0, 4.8, ease((t - c[10][0]) / 1.2), col=TURQ)
        u = appear(t, c[10][0] + .6)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (900, 640, 1600, 720), fill=TURQ + (255,), r=24)
            mtext(d, 940, 652, [("f", "n"), INV, ("(", "n"), ("x", "i"), (") = 1 + ", "n"), ([("x", "i")], "r")], 44, INK); comp(fl, lay, u)
        tip(fl, c[11][0], t, (900, 760, 1810, 840), "TIP", "Reflect every key point, ends too.", 28)
        comp(fr, fl, g)

def sc_explain(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("Explain, find, and "), BT("sketch an inverse")])
    A = Axes(190, 800, 80, 80, (-1, 7), (-1, 6.5)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (2, 5)] + [(0, v, str(v)) for v in (2, 5)])
    f = lambda x: 5 - (x - 2) ** 2
    card(fr, c[1][0] - .1, t, (900, 220, 1810, 310), [("f(", "n"), ("x", "i"), (") = 5 " + MINUS + " (", "n"), ("x", "i"), (" " + MINUS + " 2)²,   ", "n"), ("x", "i"), (" ≥ 2", "s")], 40)
    A.curve(fr, f, 2, 4.2, ease((t - c[1][0]) / 1.2))
    pill(fr, c[2][0], t, (900, 340, 1400, 400), "Why an inverse?", MINT, NAVY, 28)
    A.dot(fr, 2, 5, appear(t, c[3][0]), label="turning point (2, 5)", side="r")
    if c[4][0] <= t < c[8][0]:
        yv = 2.5 + 2.2 * math.sin((t - c[4][0]) * 1.4); A.dash_h(fr, yv, -1, 7, appear(t, c[4][0]))
        A.dot(fr, 2 + math.sqrt(max(0, 5 - yv)), yv, 1)
    u = appear(t, c[4][0] + .5)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); mark(d, 1430, 370, True); d.text((1470, 370), "one-one", font=F("Bold", 32), fill=TURQ, anchor="lm"); comp(fr, lay, u)
    eq_line(fr, c[5][0], t, 920, 440, [("y", "i"), (" = 5 " + MINUS + " (", "n"), ("x", "i"), (" " + MINUS + " 2)²", "n")], 38)
    eq_line(fr, c[5][0] + .9, t, 920, 500, [("x", "i"), (" = 5 " + MINUS + " (", "n"), ("y", "i"), (" " + MINUS + " 2)²", "n")], 38, TURQ)
    eq_line(fr, c[5][0] + 1.8, t, 920, 560, [("(", "n"), ("y", "i"), (" " + MINUS + " 2)² = 5 " + MINUS + " ", "n"), ("x", "i")], 38)
    pill(fr, c[6][0], t, (1400, 555, 1810, 615), "y ≥ 2: keep the + root", MINT, NAVY, 24)
    u = appear(t, c[7][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (900, 650, 1810, 740), fill=TURQ + (255,), r=24)
        mtext(d, 940, 666, [("f", "n"), INV, ("(", "n"), ("x", "i"), (") = 2 + ", "n"), ([("5 " + MINUS + " ", "n"), ("x", "i")], "r"), (",   ", "n"), ("x", "i"), (" ≤ 5", "s")], 42, INK)
        comp(fr, lay, u)
    if t >= c[8][0]:
        mirror(A, fr, appear(t, c[8][0]), -1, 6.5)
        A.curve(fr, lambda x: 2 + math.sqrt(max(0, 5 - x)), 5, 0.16, ease((t - c[8][0] - .4) / 1.2), col=TURQ)
        A.dot(fr, 5, 2, appear(t, c[8][0] + 1.4), col=TURQ, label="(5, 2)", side="r")

def sc_self(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("A function that is "), BT("its own inverse")])
    A = Axes(190, 800, 80, 80, (-1, 7), (-1, 6.5)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (1, 5)] + [(0, v, str(v)) for v in (1, 5)])
    card(fr, c[1][0] - .1, t, (900, 220, 1500, 310), [("f(", "n"), ("x", "i"), (") = 6 " + MINUS + " ", "n"), ("x", "i")], 44)
    A.curve(fr, lambda x: 6 - x, -.5, 6.5, ease((t - c[1][0]) / 1.2))
    eq_line(fr, c[2][0], t, 920, 360, [("x", "i"), (" = 6 " + MINUS + " ", "n"), ("y", "i")], 42, TURQ)
    eq_line(fr, c[3][0], t, 920, 430, [("y", "i"), (" = 6 " + MINUS + " ", "n"), ("x", "i")], 42)
    u = appear(t, c[3][0] + .8)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (900, 500, 1450, 580), fill=TURQ + (255,), r=24)
        mtext(d, 940, 512, [("f", "n"), INV, (" = f", "n")], 44, INK); comp(fr, lay, u)
    if t >= c[4][0]:
        mirror(A, fr, appear(t, c[4][0]), -1, 6.5)
        A.dot(fr, 1, 5, appear(t, c[4][0] + .3), label="(1, 5)", side="r"); A.dot(fr, 5, 1, appear(t, c[4][0] + .8), label="(5, 1)", side="u")
    if t >= c[5][0]:
        pul = .5 + .5 * math.sin((t - c[5][0]) * 5)
        A.curve(fr, lambda x: 6 - x, -.5, 6.5, 1, col=TURQ, w=12, alpha=(.25 + .35 * pul) * appear(t, c[5][0]))
        pill(fr, c[5][0], t, (900, 620, 1450, 685), "Reflected: lands on itself", MINT, NAVY, 26)
    pill(fr, c[6][0], t, (900, 720, 1600, 790), "Symmetrical about y = x", TURQ, INK, 32)

# Watch out! cards, each as lines of maths parts (superscripts need mtext)
S = lambda s: (s, "n")
CARDS = [("Q 1, 2, 6", "C13", [[S("Reflect the end points too:")], [("f", "n"), INV, S(" stops where f stops.")]]),
         ("Q 3, 5", "C13", [[S("The inverse of a squared graph is")], [S("a square-root graph.")]]),
         ("Q 4", None, [[S("2"), ("x", "u"), S(" never reaches 0, so its inverse")], [S("never reaches the y-axis.")]]),
         ("Q 7 a", "C12", [[S("Explain with one-one: a turning point")], [S("inside the domain stops f having an inverse.")]]),
         ("Q 8 b", None, [[S("If "), ("f", "n"), INV, S(" = f, reflecting the graph in")], [S("y = x gives the same graph.")]])]
FLAG = [[S("The inverse of 2"), ("x", "u"), S(" comes in a later chapter.")], [S("Sketch g"), INV, S(" by reflecting g in y = x.")]]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.7", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k in range(6):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); x = 110 + (k % 2) * 860; y = 200 + (k // 2) * 245; w, h = 820, 215
        if k < 5:
            q, cid, lines = CARDS[k]
            d.rounded_rectangle((x, y, x + w, y + h), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=AMBER)
            qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 22, x + 70 + qw, y + 68), 23, fill=AMBER)
            d.text((x + 55, y + 45), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
            if cid:
                cw = F("Bold", 26).getlength(cid) + 40; cx = x + 90 + qw
                d.rounded_rectangle((cx, y + 22, cx + cw, y + 68), 23, outline=NAVY, width=3); d.text((cx + cw / 2, y + 45), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
            eye_icon(d, x + w - 50, y + 45, 24)
        else:
            lines = FLAG
            d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(253, 236, 234)); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=RED)
            fx, fy = x + 48, y + 24
            d.line((fx, fy, fx, fy + 44), fill=RED, width=5); d.polygon([(fx, fy), (fx + 34, fy), (fx + 26, fy + 11), (fx + 34, fy + 22), (fx, fy + 22)], fill=RED)
            d.text((fx + 50, y + 45), "Question Alert · Q 4", font=F("Bold", 30), fill=(179, 38, 30), anchor="lm")
        for i, ln in enumerate(lines): mtext(d, x + 40, y + 92 + i * 46, ln, 31, NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("Reflect in y = x", "Q 1–6"), ("Explain, find and sketch", "Q 7"), ("Its own inverse", "Q 8")]
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.7 · Graphs of inverse functions", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, reflect=sc_reflect, explain=sc_explain, self=sc_self,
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
          "-shortest", "IGCSE_AddMath_Ex1.7_lecture_v1.mp4")
    print("done", flush=True)
