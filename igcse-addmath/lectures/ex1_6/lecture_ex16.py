"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.6 (inverse functions): concept-led lecture.
Atul Sir's guided lecture · Exercise 1.6. Script: IGCSE_AddMath_Ex1.6_lecture_script.md (approved 29 Nov 2026).
Reuses the helpers of ../ex1_2 to ../ex1_4 and the renderer of ../q1/lecture_q1.py. Worked examples are outside the
exercise, the Try-one-first warm-up and the practice questions; exercise questions only get pointers.
Amber (caution colours) is used only on the Watch out! slide; the Q 7 Question Alert uses the guide's red flag."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
for d_ in ("ex1_2", "ex1_3", "ex1_4"): sys.path.insert(0, os.path.join(MY, "..", d_))
import lecture_ex12 as base
import lecture_ex13 as e13
import lecture_ex14 as e14
from lecture_ex12 import *
from lecture_ex13 import frac, eq_line, RED
from lecture_ex14 import mark, marked, chip
import lecture_q1 as lq
os.chdir(MY)

# superscript support ("−1" as kind "u") for f⁻¹, patched into every module that draws maths
_old = base.mtext
def mtext_u(d, x, y, parts, size, col=WHITE):
    for p, k in parts:
        if k == "u":
            f = F("Medium", int(size * .6)); d.text((x + 2, y - int(size * .12)), p, font=f, fill=col); x += f.getlength(p) + 4
        else:
            x = _old(d, x, y, [(p, k)], size, col)
    return x
for m_ in (base, e13, e14): m_.mtext = mtext_u
mtext = mtext_u
INV = ("−1", "u")
def finv(letter="f", arg="x"):
    return [(letter, "n"), INV, ("(", "n"), (arg, "i" if arg == "x" else "n"), (")", "n")]

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.6, we learn to undo a function.", O, 300), L("Whatever f does, its inverse takes you back.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The inverse undoes what f does. It exists only if f is one-one.", K, 600),
                L("Two. The domain of the inverse is the range of f, and the other way round.", O, 600),
                L("Three. Write y equals f of x, swap x and y, then make y the subject.", K, 600),
                L("Four. Any answer must lie in the right domain.", O, 1000)]),
 ("find", 0.4, [L("Concept one: find the inverse in three steps.", O, 500),
                L("Take f of x equals x minus three, all squared, plus two, for x greater than or equal to three.", O, 400),
                L("Write y equals f of x.", O, 300), L("Swap x and y.", K, 400),
                L("Now undo the steps in reverse: subtract two, then take the square root.", O, 400),
                L("Plus or minus? The inverse gives back inputs of f, which are at least three.", Q, 500),
                L("So keep the plus root, then add three.", K, 400), L("The inverse is three, plus the root of x minus two.", A, 600),
                L("With a fraction, clear it first.", K, 300), L("Take two x plus one, over x minus three. Swap x and y.", O, 400),
                L("Multiply by y minus three, and multiply out.", O, 300),
                L("Collect every y term on one side, then take y out as a factor.", K, 400),
                L("The inverse is three x plus one, over x minus two.", A, 1000)]),
 ("comp", 0.4, [L("Concept two: composites with inverses.", O, 500),
                L("Take f of x equals four x minus three, and g of x equals x squared.", O, 400),
                L("Solve f inverse of x equals g of three.", O, 300), L("g of three is just a number. Work it out first: nine.", K, 400),
                L("The inverse of f is x plus three, over four.", A, 300),
                L("So x plus three, over four, equals nine. x is thirty-three.", A, 600),
                L("Now build a mapping from inverses.", O, 300), L("f doubles, and g adds seven.", O, 300),
                L("Which letters give x minus seven, over two?", Q, 1500),
                L("First undo g: subtract seven. Then undo f: halve.", O, 400),
                L("The first step is written on the right: f inverse, g inverse.", K, 1000)]),
 ("swap", 0.4, [L("Concept three: domain and range swap places.", O, 500),
                L("Take f of x equals root x, plus one, for x greater than or equal to zero.", O, 400),
                L("The root is never negative, so the range of f is f of x greater than or equal to one.", A, 500),
                L("For the inverse, they swap.", K, 300), L("Its domain is x greater than or equal to one.", O, 300),
                L("Its range is greater than or equal to zero.", O, 600), L("You do not even need the formula for the inverse.", K, 1000)]),
 ("oneone", 0.4, [L("Concept four: which functions have an inverse?", O, 500), L("Only one-one functions do.", K, 400),
                  L("Take x minus two, all squared, for x from zero to five.", O, 400),
                  L("One and three both give one. Two inputs, one output.", A, 400),
                  L("The inverse would not know which to give back. So there is no inverse.", K, 600),
                  L("Now allow only x from two to five.", O, 400),
                  L("Every horizontal line meets it once. Now it has an inverse.", K, 1000)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, three, six and seven: when you take a square root, keep the sign the domain allows.", O, 700),
                 L("Questions two, five, eight and eleven: with a fraction, multiply out first, then collect every y term on one side.", O, 700),
                 L("Questions seven b and ten: f of zero and g inverse of seventeen are numbers. Work them out first.", O, 700),
                 L("Questions twelve and fifteen: domain and range swap places for the inverse.", O, 700),
                 L("Question fourteen: only one-one functions have an inverse.", O, 900),
                 L("And one red flag. In question seven, f of zero uses x equals zero, which is outside the domain x greater than four.", O, 300),
                 L("Work out f of zero from the formula, as the question asks.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
base.ROUT = ["WRITE", "SWAP", "SOLVE", "CHECK"]
GREY = (90, 110, 130)

def fline(fr, t0, t, x, y, lhs, top, bot, rhs=None, size=44, col=WHITE):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); x2 = mtext(d, x, y + int(size * .75), lhs, size, col) if lhs else x
    x3 = frac(d, x2 + 6, y, top, bot, size, col)
    if rhs: mtext(d, x3 + 10, y + int(size * .75), rhs, size, col)
    comp(fr, lay, u)

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.6", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "Inverse functions", font=F("Bold", 80), fill=TURQ)
    d.text((112, 440), "Atul Sir's guided lecture · Exercise 1.6", font=F("Medium", 34), fill=WHITE)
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
        rrect(d, (bx, by, bx + 720, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Whatever f does,", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "its inverse takes you back.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Find the inverse", "With composites", "Domain and range swap", "One-one only"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 600, x + w, 660), fill=MINT + (255,), r=30); d.text((x + w / 2, 630), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def box(d, x, y, w, h, text, sup=None, col=TURQ):
    rrect(d, (x, y, x + w, y + h), fill=CARD + (255,), outline=col + (255,), w=3, r=18)
    f = F("BoldItalic", 44); tw = f.getlength(text) + (F("Medium", 26).getlength(sup) + 4 if sup else 0)
    d.text((x + (w - tw) / 2, y + h / 2 - 6), text, font=f, fill=col, anchor="lm")
    if sup: d.text((x + (w - tw) / 2 + f.getlength(text) + 3, y + h / 2 - 22), sup, font=F("Medium", 26), fill=col, anchor="lm")

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    if need_card(fr, t, c[1][0] - .1, (110, 220, 940, 560), 1, "Undo"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for k, (txt, xx) in enumerate((("3", 200), ("7", 520), ("3", 840))):
            if t >= c[1][0] + .6 * k: d.ellipse((xx - 40, 380, xx + 40, 460), fill=MINT); d.text((xx, 420), txt, font=F("Bold", 36), fill=NAVY, anchor="mm")
        if t >= c[1][0] + .3: box(d, 300, 380, 120, 80, "f"); arrow(d, (245, 420), (295, 420), 1, WHITE + (255,)); arrow(d, (425, 420), (475, 420), 1, WHITE + (255,))
        if t >= c[1][0] + .9: box(d, 620, 380, 120, 80, "f", "−1"); arrow(d, (565, 420), (615, 420), 1, WHITE + (255,)); arrow(d, (745, 420), (795, 420), 1, WHITE + (255,))
        comp(fr, lay, appear(t, c[1][0]))
    if need_card(fr, t, c[2][0] - .1, (980, 220, 1810, 560), 2, "Swap"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for k, (a, b) in enumerate((("domain", "range"), ("range", "domain"))):
            y = 330 + k * 110; mtext(d, 1010, y, [("f", "n")] + ([INV] if k else []) + [(":", "n")], 36)
            rrect(d, (1110, y - 4, 1360, y + 56), fill=MINT + (255,), r=28); d.text((1235, y + 26), a, font=F("Bold", 28), fill=NAVY, anchor="mm")
            rrect(d, (1520, y - 4, 1770, y + 56), fill=MINT + (255,), r=28); d.text((1645, y + 26), b, font=F("Bold", 28), fill=NAVY, anchor="mm")
            arrow(d, (1370, y + 26), (1510, y + 26), 1, WHITE + (255,))
        comp(fr, lay, appear(t, c[2][0]))
    if need_card(fr, t, c[3][0] - .1, (110, 600, 940, 940), 3, "Three steps"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for k, s in enumerate(("WRITE", "SWAP", "SOLVE")):
            if t < c[3][0] + .6 * k: continue
            x = 160 + k * 250; rrect(d, (x, 740, x + 220, 810), fill=TURQ + (255,), r=35); d.text((x + 110, 775), s, font=F("Bold", 30), fill=INK, anchor="mm")
        comp(fr, lay, appear(t, c[3][0]))
    if need_card(fr, t, c[4][0] - .1, (980, 600, 1810, 940), 4, "Right domain"):
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1020, 700, 1350, 760), fill=(245, 252, 253, 255), r=30)
        mtext(d, 1050, 706, [("domain: ", "b"), ("x", "i"), (" > 4", "s")], 32, NAVY)
        d.text((1040, 830), "answer x = 6", font=F("Bold", 34), fill=WHITE, anchor="lm"); mark(d, 1330, 830, True)
        comp(fr, lay, appear(t, c[4][0]))

def sc_find(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Find the inverse in "), BT("three steps")])
    base.routine(fr, t, [c[2][0], c[3][0], c[4][0], c[5][0]])
    p2 = c[8][0]; g1 = 1 - appear(t, p2 - .2, .5)
    if g1 > 0:
        fl = layer()
        card(fl, c[1][0] - .1, t, (110, 220, 960, 310), [("f(", "n"), ("x", "i"), (") = (", "n"), ("x", "i"), (" " + MINUS + " 3)² + 2,   ", "n"), ("x", "i"), (" ≥ 3", "s")], 42)
        eq_line(fl, c[2][0], t, 150, 350, [("y", "i"), (" = (", "n"), ("x", "i"), (" " + MINUS + " 3)² + 2", "n")], 44)
        eq_line(fl, c[3][0], t, 150, 430, [("x", "i"), (" = (", "n"), ("y", "i"), (" " + MINUS + " 3)² + 2", "n")], 44, TURQ)
        eq_line(fl, c[4][0] + .4, t, 150, 510, [("x", "i"), (" " + MINUS + " 2 = (", "n"), ("y", "i"), (" " + MINUS + " 3)²", "n")], 44)
        eq_line(fl, c[4][0] + 2.0, t, 150, 590, [("±", "n"), ([("x", "i"), (" " + MINUS + " 2", "n")], "r"), (" = ", "n"), ("y", "i"), (" " + MINUS + " 3", "n")], 44)
        pill(fl, c[5][0] + .8, t, (1000, 590, 1560, 655), "y ≥ 3, so keep the + root", MINT, NAVY, 28)
        eq_line(fl, c[6][0] + .6, t, 150, 680, [("y", "i"), (" = 3 + ", "n"), ([("x", "i"), (" " + MINUS + " 2", "n")], "r")], 44)
        u = appear(t, c[7][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 790, 900, 890), fill=TURQ + (255,), r=24)
            mtext(d, 150, 810, finv() + [(" = 3 + ", "n"), ([("x", "i"), (" " + MINUS + " 2", "n")], "r")], 46, INK); comp(fl, lay, u)
        comp(fr, fl, g1)
    if t >= p2 - .2:
        u = appear(t, p2)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 220, 960, 380), fill=CARD + (240,), outline=TURQ + (255,), w=3)
            x2 = mtext(d, 150, 268, [("f(", "n"), ("x", "i"), (") = ", "n")], 42); x3 = frac(d, x2, 234, [("2", "n"), ("x", "i"), (" + 1", "n")], [("x", "i"), (" " + MINUS + " 3", "n")], 40)
            d.text((x3 + 40, 296), "x ≠ 3", font=F("Medium", 32), fill=DIM, anchor="lm"); comp(fr, lay, u)
        fline(fr, c[9][0] + 1.2, t, 150, 420, [("x", "i"), (" = ", "n")], [("2", "n"), ("y", "i"), (" + 1", "n")], [("y", "i"), (" " + MINUS + " 3", "n")], None, 42, TURQ)
        eq_line(fr, c[10][0], t, 150, 570, [("x", "i"), ("(", "n"), ("y", "i"), (" " + MINUS + " 3) = 2", "n"), ("y", "i"), (" + 1", "n")], 42)
        eq_line(fr, c[10][0] + 1.2, t, 150, 640, [("xy", "i"), (" " + MINUS + " 3", "n"), ("x", "i"), (" = 2", "n"), ("y", "i"), (" + 1", "n")], 42)
        eq_line(fr, c[11][0], t, 150, 710, [("xy", "i"), (" " + MINUS + " 2", "n"), ("y", "i"), (" = 3", "n"), ("x", "i"), (" + 1", "n")], 42, TURQ)
        eq_line(fr, c[11][0] + 1.5, t, 150, 780, [("y", "i"), ("(", "n"), ("x", "i"), (" " + MINUS + " 2) = 3", "n"), ("x", "i"), (" + 1", "n")], 42)
        u = appear(t, c[12][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1000, 640, 1700, 820), fill=TURQ + (255,), r=24)
            x2 = mtext(d, 1040, 702, finv() + [(" = ", "n")], 44, INK); frac(d, x2, 668, [("3", "n"), ("x", "i"), (" + 1", "n")], [("x", "i"), (" " + MINUS + " 2", "n")], 42, INK)
            comp(fr, lay, u)

def sc_comp(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("Composites "), BT("with inverses")])
    p2 = c[6][0]; g1 = 1 - appear(t, p2 - .2, .5)
    if g1 > 0:
        fl = layer()
        card(fl, c[1][0] - .1, t, (110, 220, 1100, 310), [("f(", "n"), ("x", "i"), (") = 4", "n"), ("x", "i"), (" " + MINUS + " 3,    g(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), ("²", "n")], 42)
        eq_line(fl, c[2][0], t, 150, 370, finv() + [(" = g(3)", "n")], 48)
        pill(fl, c[3][0], t, (700, 370, 1180, 435), "g(3) = 9: a number first", MINT, NAVY, 28)
        fline(fl, c[4][0], t, 150, 470, finv() + [(" = ", "n")], [("x", "i"), (" + 3", "n")], [("4", "n")], None, 44)
        fline(fl, c[5][0], t, 150, 650, None, [("x", "i"), (" + 3", "n")], [("4", "n")], [(" = 9", "n")], 44, TURQ)
        eq_line(fl, c[5][0] + 1.6, t, 600, 690, [("x", "i"), (" = 33", "n")], 48, TURQ)
        comp(fr, fl, g1)
    if t >= p2 - .2:
        card(fr, p2, t, (110, 220, 1100, 310), [("f(", "n"), ("x", "i"), (") = 2", "n"), ("x", "i"), (",    g(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), (" + 7", "n")], 42)
        pill(fr, c[7][0], t, (1160, 232, 1700, 298), "f doubles · g adds 7", MINT, NAVY, 28)
        u = appear(t, c[8][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 350, 900, 490), fill=(245, 252, 253, 255), r=30)
            x2 = mtext(d, 150, 385, [("x", "i"), ("  ↦  ", "s")], 50, NAVY); frac(d, x2, 362, [("x", "i"), (" " + MINUS + " 7", "n")], [("2", "n")], 42, NAVY)
            d.text((560, 420), "Which letters?", font=F("Bold", 36), fill=OCEAN, anchor="lm"); comp(fr, lay, u)
        u = appear(t, c[9][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); y = 640
            d.line((150, y, 1500, y), fill=(40, 80, 105), width=6)
            stops = [(220, "x"), (1430, "(x − 7)/2")]
            box(d, 460, y - 70, 220, 140, "g", "−1"); d.text((570, y + 95), "subtract 7", font=F("Medium", 26), fill=WHITE, anchor="mm")
            if t >= c[9][0] + 1.4:
                box(d, 920, y - 70, 220, 140, "f", "−1"); d.text((1030, y + 95), "halve", font=F("Medium", 26), fill=WHITE, anchor="mm")
            d.text((240, y - 40), "x", font=F("BoldItalic", 44), fill=WHITE, anchor="mm")
            if t >= c[9][0] + .8: d.text((800, y - 40), "x − 7", font=F("Bold", 34), fill=MINT, anchor="mm")
            if t >= c[9][0] + 2.2: d.text((1330, y - 40), "(x − 7)/2", font=F("Bold", 34), fill=MINT, anchor="mm")
            comp(fr, lay, u)
        u = appear(t, c[10][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 830, 1000, 930), fill=TURQ + (255,), r=24)
            mtext(d, 150, 848, [("x", "i"), ("  ↦  ", "s"), ("f", "n"), INV, ("g", "n"), INV, ("(", "n"), ("x", "i"), (")", "n")], 46, INK)
            d.text((620, 880), "first step on the right", font=F("Bold", 26), fill=INK, anchor="lm"); comp(fr, lay, u)

def sc_swap(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("Domain and range "), BT("swap places")])
    u = appear(t, c[1][0] - .1)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 220, 1100, 310), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        mtext(d, 150, 240, [("f(", "n"), ("x", "i"), (") = ", "n"), ([("x", "i")], "r"), (" + 1,    ", "n"), ("x", "i"), (" ≥ 0", "s")], 42); comp(fr, lay, u)
    lay = layer(); d = ImageDraw.Draw(lay); X0, Y0 = 300, 400
    rrect(d, (X0, Y0, X0 + 1300, Y0 + 90), fill=TURQ + (255,), r=16)
    d.text((X0 + 640, Y0 + 45), "Domain", font=F("Bold", 36), fill=INK, anchor="mm"); d.text((X0 + 1080, Y0 + 45), "Range", font=F("Bold", 36), fill=INK, anchor="mm")
    for k in range(2):
        y = Y0 + 110 + k * 200; rrect(d, (X0, y, X0 + 1300, y + 130), fill=CARD + (240,), outline=TEAL + (255,), w=2, r=16)
        mtext(d, X0 + 60, y + 40, [("f", "n")] + ([INV] if k else []), 52)
    comp(fr, lay, appear(t, c[1][0]))
    cells = [(c[1][0] + .5, 0, 0, [("x", "i"), (" ≥ 0", "s")]), (c[2][0] + 1.0, 0, 1, [("f(", "n"), ("x", "i"), (") ≥ 1", "s")]),
             (c[4][0], 1, 0, [("x", "i"), (" ≥ 1", "s")]), (c[5][0], 1, 1, [("f", "n"), INV, ("(", "n"), ("x", "i"), (") ≥ 0", "s")])]
    for t0, r_, col, parts in cells:
        u = appear(t, t0)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); x = X0 + (540 if col == 0 else 960); y = Y0 + 145 + r_ * 200
        mtext(d, x, y, parts, 46, TURQ if r_ else WHITE); comp(fr, lay, u)
    u = ease((t - c[3][0]) / .9)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        arrow(d, (X0 + 1080, Y0 + 246), (X0 + 640, Y0 + 304), u, MINT + (255,)); arrow(d, (X0 + 640, Y0 + 246), (X0 + 1080, Y0 + 304), u, MINT + (255,))
        comp(fr, lay, 1)
    pill(fr, c[6][0], t, (300, 940, 1100, 1010), "No formula needed: just swap", TURQ, INK, 30)

def sc_oneone(fr, t, D, c):
    hdr(fr, t, "CONCEPT 4", [B("Which functions have "), BT("an inverse?")])
    A = Axes(240, 860, 130, 62, (-1, 6), (-1, 10), 2); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (1, 2, 3, 5)] + [(0, v, str(v)) for v in (1, 4, 9)])
    pill(fr, c[1][0], t, (1150, 230, 1700, 295), "Only one-one functions", MINT, NAVY, 28)
    card(fr, c[2][0] - .1, t, (1150, 330, 1810, 420), [("(", "n"), ("x", "i"), (" " + MINUS + " 2)²,  0 ", "n"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 5", "n")], 40)
    f = lambda x: (x - 2) ** 2
    left = 1 - .8 * appear(t, c[5][0] + .3, .8)
    A.curve(fr, f, 0, 2, ease((t - c[2][0]) / .9), alpha=left)
    A.curve(fr, f, 2, 5, ease((t - c[2][0] - .8) / .9))
    if c[3][0] <= t < c[5][0]:
        A.dash_h(fr, 1, -1, 6, appear(t, c[3][0])); A.dot(fr, 1, 1, appear(t, c[3][0] + .3), label="(1, 1)", side="u"); A.dot(fr, 3, 1, appear(t, c[3][0] + .6), label="(3, 1)", side="u")
    if t < c[5][0]:
        u = appear(t, c[4][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); mark(d, 1180, 500, False); d.text((1230, 500), "no inverse", font=F("Bold", 34), fill=(255, 140, 130), anchor="lm"); comp(fr, lay, u)
    else:
        chip(fr, c[5][0], t, 1150, 460, [("domain: 2 ", "b"), ("≤", "s"), (" x ", "i"), ("≤", "s"), (" 5", "b")], 32)
        if t >= c[6][0]:
            yv = 4.5 + 4 * math.sin((t - c[6][0]) * 1.2); A.dash_h(fr, yv, -1, 6, appear(t, c[6][0])); A.dot(fr, 2 + math.sqrt(yv), yv, 1)
            u = appear(t, c[6][0] + .5)
            lay = layer(); d = ImageDraw.Draw(lay); mark(d, 1180, 580, True); d.text((1230, 580), "has an inverse", font=F("Bold", 34), fill=TURQ, anchor="lm"); comp(fr, lay, u)

TRAPS = [("Q 1, 3, 6, 7", "C11", "When you take a square root, keep the sign the domain allows."),
         ("Q 2, 5, 8, 11", None, "With a fraction, multiply out first, then collect every y term on one side."),
         ("Q 7 b, 10", None, "f(0) and g inverse of 17 are numbers. Work them out first."),
         ("Q 12, 15", "C12", "Domain and range swap places for the inverse."),
         ("Q 14", "C12", "Only one-one functions have an inverse.")]
FLAG_T = "f(0) uses x = 0, which is outside the domain x > 4. Work out f(0) from the formula, as the question asks."
def wrap(d, x, y, txt, f, wmax, col, lh=44):
    line = ""
    for w_ in txt.split():
        if f.getlength(line + w_) > wmax: d.text((x, y), line, font=f, fill=col); y += lh; line = ""
        line += w_ + " "
    d.text((x, y), line, font=f, fill=col)
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.6", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k in range(6):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); x = 110 + (k % 2) * 860; y = 200 + (k // 2) * 245; w, h = 820, 215
        if k < 5:
            q, cid, txt = TRAPS[k]
            d.rounded_rectangle((x, y, x + w, y + h), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=AMBER)
            qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 22, x + 70 + qw, y + 68), 23, fill=AMBER)
            d.text((x + 55, y + 45), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
            if cid:
                cw = F("Bold", 26).getlength(cid) + 40; cx = x + 90 + qw
                d.rounded_rectangle((cx, y + 22, cx + cw, y + 68), 23, outline=NAVY, width=3); d.text((cx + cw / 2, y + 45), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
            eye_icon(d, x + w - 50, y + 45, 24)
            wrap(d, x + 40, y + 88, txt.replace("⁻¹", "-1"), F("Medium", 31), w - 90, NAVY, 42)
        else:   # the guide's red-flag Question Alert
            d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(253, 236, 234)); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=RED)
            fx, fy = x + 48, y + 26
            d.line((fx, fy, fx, fy + 44), fill=RED, width=5); d.polygon([(fx, fy), (fx + 34, fy), (fx + 26, fy + 11), (fx + 34, fy + 22), (fx, fy + 22)], fill=RED)
            d.text((fx + 50, y + 45), "Question Alert · Q 7", font=F("Bold", 30), fill=(179, 38, 30), anchor="lm")
            wrap(d, x + 40, y + 88, FLAG_T, F("Medium", 29), w - 70, NAVY, 40)
        comp(fr, lay, u)

base.MAPROWS = [("Find the inverse", "Q 1–8"), ("Composites with inverses", "Q 9–11, 13, 16, 17"),
                ("Domain and range swap", "Q 12, 15"), ("Which functions have an inverse", "Q 14")]
def sc_turn(fr, t, D, c):
    base.sc_turn(fr, t, D, c)
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.6 · Inverse functions", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, find=sc_find, comp=sc_comp, swap=sc_swap, oneone=sc_oneone,
               watch=sc_watch, turn=sc_turn, end=sc_end)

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
          "-shortest", "IGCSE_AddMath_Ex1.6_lecture_v1.mp4")
    print("done", flush=True)
