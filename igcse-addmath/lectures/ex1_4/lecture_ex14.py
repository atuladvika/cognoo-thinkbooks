"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.4 (modulus equations): concept-led lecture.
Atul Sir's guided lecture · Exercise 1.4. Script: IGCSE_AddMath_Ex1.4_lecture_script.md (approved 29 Nov 2026).
Reuses the helpers of ../ex1_2 and ../ex1_3 and the renderer of ../q1/lecture_q1.py. Worked examples are outside the
exercise, the Try-one-first warm-up and the practice questions; exercise questions only get pointers.
Amber (caution colours) is used only on the Watch out! slide."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(MY, "..", "ex1_2")); sys.path.insert(0, os.path.join(MY, "..", "ex1_3"))
import lecture_ex12 as base
import lecture_ex13 as e13
from lecture_ex12 import *
from lecture_ex13 import frac, eq_line, nline, nshade, RED
import lecture_q1 as lq
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.4, we solve equations with a modulus.", O, 300),
                L("One equation becomes two, and every answer gets checked.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The modulus of a number is its size, without the sign.", O, 300), L("It is never negative.", K, 600),
                L("Two. If the modulus of A is k, then A is k, or A is minus k.", K, 600),
                L("Three. If x is on the other side, that side must not be negative.", K, 600),
                L("Four. The graph of a modulus flips the part below the x-axis up above it.", O, 1000)]),
 ("split", 0.4, [L("Concept one: one equation becomes two.", O, 500),
                 L("Take the modulus of two x minus three, equals seven.", O, 400),
                 L("Read it as a distance: two x minus three is seven steps from zero.", O, 300),
                 L("Seven steps to the right, or seven steps to the left.", O, 500),
                 L("So split it. Two x minus three equals seven, or minus seven.", K, 400),
                 L("Solve each one. x is five, or minus two.", A, 600),
                 L("With a fraction inside, split first.", K, 300),
                 L("The modulus of x plus two, over three, equals four.", O, 300),
                 L("So x plus two, over three, is four, or minus four.", A, 300),
                 L("Then clear the fraction: x is ten, or minus fourteen.", A, 600),
                 L("And if a modulus equals minus three?", Q, 1500), L("No solution. A modulus is never negative.", K, 1000)]),
 ("check", 0.4, [L("Concept two: check every answer.", O, 500), L("Take the modulus of x squared minus six, equals x.", O, 400),
                 L("Now x is on the right side.", O, 250),
                 L("A modulus is never negative, so x must be greater than or equal to zero.", K, 600),
                 L("Split it. x squared minus six equals x, or minus x.", O, 400), L("Each case is a quadratic.", O, 250),
                 L("The first gives three, or minus two.", A, 300), L("The second gives two, or minus three.", A, 500),
                 L("Four candidates. Which ones survive?", Q, 1500),
                 L("x must not be negative. Reject minus two and minus three.", K, 400),
                 L("Keep three and two. Put them back in to be sure.", K, 1000),
                 L("Atul Sir's expert tip: solve both cases, then test every root.", K, 1100)]),
 ("frac", 0.4, [L("Concept three: fractions, and x outside the modulus.", O, 500),
                L("Take the modulus of x plus one, over x minus two, equals three.", O, 300),
                L("x cannot be two: the bottom would be zero.", K, 400),
                L("Split, then multiply each case by x minus two.", O, 300),
                L("One case gives three and a half. The other gives five over four.", A, 400),
                L("Neither makes the bottom zero, so both stand.", K, 1000),
                L("Now the modulus of x minus four, plus x, equals six.", O, 400),
                L("First, get the modulus on its own: it equals six minus x.", K, 300),
                L("So six minus x must not be negative.", O, 400),
                L("Case one gives x equals five. Check: it works.", A, 400),
                L("Case two gives minus four equals minus six.", A, 300),
                L("That is never true, so this case gives nothing.", K, 1000)]),
 ("graph", 0.4, [L("Concept four: where two graphs meet.", O, 500), L("Here is the V of the modulus of x minus two.", O, 300),
                 L("And here is the line y equals half x, plus one.", O, 400), L("They cross twice, so expect two answers.", K, 500),
                 L("Set the two expressions equal, and split.", O, 300), L("You get x equals six, and x equals two thirds.", A, 400),
                 L("But a meeting point needs y as well.", K, 300), L("Put each x back into y equals half x, plus one.", O, 400),
                 L("The points are six, four, and two thirds, four thirds.", A, 500), L("Sketch first, and count the crossings.", K, 1000)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one i, and questions two d to f: the right side contains x, so it must not be negative.", O, 700),
                 L("Questions one d to h: clear the fraction after you split into two cases.", O, 700),
                 L("Questions two a to c: x cannot make a bottom equal to zero.", O, 700),
                 L("Question three: each case can give two roots. Test all of them.", O, 700),
                 L("Question four: a meeting point needs both x and y.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
base.ROUT = ["READ", "SPLIT", "SOLVE", "CHECK"]

def mark(d, X, Y, ok, r=26):
    if ok:
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=TURQ); d.line((X - r * .45, Y, X - r * .1, Y + r * .4, X + r * .5, Y - r * .4), fill=INK, width=7)
    else:
        d.ellipse((X - r, Y - r, X + r, Y + r), fill=RED); d.line((X - r * .4, Y - r * .4, X + r * .4, Y + r * .4), fill=WHITE, width=7); d.line((X - r * .4, Y + r * .4, X + r * .4, Y - r * .4), fill=WHITE, width=7)
def marked(fr, t0, t, X, Y, ok):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); mark(ImageDraw.Draw(lay), X, Y, ok); comp(fr, lay, u)
def chip(fr, t0, t, x, y, parts, size=32):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); w = mwidth(parts, size) + 60
    rrect(d, (x, y, x + w, y + 62), fill=(245, 252, 253, 255), r=31); mtext(d, x + 30, y + 10, parts, size, NAVY); comp(fr, lay, u)
def absfrac(d, x, y, top, bot, size, col=WHITE):
    """|top / bot| : modulus bars around a stacked fraction (y = top of numerator)."""
    h = int(size * 2.75); lw = max(4, size // 12)
    d.line((x, y - 6, x, y + h), fill=col, width=lw); xe = frac(d, x + 14, y, top, bot, size, col)
    d.line((xe + 14, y - 6, xe + 14, y + h), fill=col, width=lw); return xe + 20

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.4", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "Modulus equations", font=F("Bold", 80), fill=TURQ)
    d.text((112, 440), "Atul Sir's guided lecture · Exercise 1.4", font=F("Medium", 34), fill=WHITE)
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
        d.text((bx + 30, by + 26), "One equation becomes two,", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "and every answer gets checked.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Split into two", "Check every answer", "Fractions", "Graphs meet"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 600, x + w, 660), fill=MINT + (255,), r=30); d.text((x + w / 2, 630), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    if need_card(fr, t, c[1][0] - .1, (110, 220, 940, 560), 1, "Size without the sign"):
        lay = layer(); d = ImageDraw.Draw(lay); x0, x1, y = 170, 880, 400
        nline(d, x0, x1, y, -5, 5, [-4, 0, 4], "")
        for v in (-4, 4):
            X0 = x0 + 5 / 10 * (x1 - x0); X1 = x0 + (v + 5) / 10 * (x1 - x0)
            u = ease((t - c[1][0] - .4) / .8); d.line((X0, y - 30, X0 + (X1 - X0) * u, y - 30), fill=TURQ, width=8)
        u = appear(t, c[2][0])
        if u > 0:
            l2 = layer(); d2 = ImageDraw.Draw(l2); mtext(d2, 260, 470, [("|" + MINUS + "4| = |4| = 4", "n")], 44, TURQ); comp(lay, l2, u)
        comp(fr, lay, appear(t, c[1][0]))
    if need_card(fr, t, c[3][0] - .1, (980, 220, 1810, 560), 2, "Key rule"):
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 1260, 300, [("|A| = ", "n"), ("k", "i")], 50)
        u = ease((t - c[3][0] - .5) / .7)
        arrow(d, (1330, 380), (1180, 450), u, WHITE + (255,)); arrow(d, (1380, 380), (1530, 450), u, WHITE + (255,))
        if u > .9:
            mtext(d, 1060, 460, [("A = ", "n"), ("k", "i")], 44, TURQ); mtext(d, 1460, 460, [("A = " + MINUS, "n"), ("k", "i")], 44, TURQ)
        comp(fr, lay, appear(t, c[3][0]))
    if need_card(fr, t, c[4][0] - .1, (110, 600, 940, 940), 3, "x on the other side"):
        lay = layer(); d = ImageDraw.Draw(lay); mtext(d, 170, 700, [("|A| = B", "n")], 52)
        u = appear(t, c[4][0] + .6)
        if u > 0:
            l2 = layer(); d2 = ImageDraw.Draw(l2); rrect(d2, (170, 800, 520, 870), fill=MINT + (255,), r=35)
            mtext(d2, 210, 808, [("B ", "b"), ("≥", "s"), (" 0", "b")], 40, NAVY); comp(lay, l2, u)
        comp(fr, lay, appear(t, c[4][0]))
    if need_card(fr, t, c[5][0] - .1, (980, 600, 1810, 940), 4, "The modulus graph"):
        A = Axes(1330, 830, 65, 42, (-2, 6), (-2, 2.5)); A.draw(fr, appear(t, c[5][0]))
        u = ease((t - c[5][0] - .5) / 1.5)
        A.curve(fr, lambda x: x - 2, 0, 4.4, 1, col=(90, 110, 130), w=4, alpha=appear(t, c[5][0]) * (1 - .6 * u))
        A.curve(fr, lambda x: abs(x - 2), 0, 4.4, u)

def sc_split(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("One equation "), BT("becomes two")])
    base.routine(fr, t, [c[1][0], c[4][0], c[5][0], None])
    p2 = c[6][0]; g1 = 1 - appear(t, p2 - .2, .5)
    if g1 > 0:
        fl = layer()
        card(fl, c[1][0] - .1, t, (110, 210, 700, 300), [("|2", "n"), ("x", "i"), (" " + MINUS + " 3| = 7", "n")], 48)
        u = appear(t, c[2][0] - .2)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); x0, x1, y = 200, 1700, 520
            nline(d, x0, x1, y, -10, 10, [-7, 0, 7], ""); P = lambda v: x0 + (v + 10) / 20 * (x1 - x0)
            for k, v in enumerate((7, -7)):
                w_ = ease((t - c[3][0] - 1.0 * k) / .9)
                if w_ <= 0: continue
                X = P(0) + (P(v) - P(0)) * w_
                d.line((P(0), y - 40, X, y - 40), fill=TURQ, width=8)
                d.rounded_rectangle((X - 80, y - 110, X + 80, y - 62), 24, fill=MINT); d.text((X, y - 86), "2x − 3", font=F("Bold", 26), fill=NAVY, anchor="mm")
                if w_ >= 1: d.text(((P(0) + P(v)) / 2, y - 140), "7 steps", font=F("Medium", 26), fill=TURQ, anchor="mm")
            comp(fl, lay, u)
        eq_line(fl, c[4][0], t, 300, 660, [("2", "n"), ("x", "i"), (" " + MINUS + " 3 = 7", "n")], 46, TURQ)
        eq_line(fl, c[4][0] + .7, t, 1050, 660, [("2", "n"), ("x", "i"), (" " + MINUS + " 3 = " + MINUS + "7", "n")], 46, TURQ)
        eq_line(fl, c[5][0] + .6, t, 300, 750, [("x", "i"), (" = 5", "n")], 46)
        eq_line(fl, c[5][0] + 1.4, t, 1050, 750, [("x", "i"), (" = " + MINUS + "2", "n")], 46)
        comp(fr, fl, g1)
    if t >= p2 - .2:
        u = appear(t, c[7][0] - .2)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 210, 760, 380), fill=CARD + (240,), outline=TURQ + (255,), w=3)
            xe = absfrac(d, 150, 232, [("x", "i"), (" + 2", "n")], [("3", "n")], 44); mtext(d, xe + 8, 270, [(" = 4", "n")], 48); comp(fr, lay, u)
        pill(fr, p2, t, (820, 260, 1240, 330), "Split first", TURQ, INK, 32)
        for k, rhs in enumerate((" = 4", " = " + MINUS + "4")):
            v = appear(t, c[8][0] + .6 * k)
            if v <= 0: continue
            lay = layer(); d = ImageDraw.Draw(lay); x = 160 + 700 * k
            xe = frac(d, x, 430, [("x", "i"), (" + 2", "n")], [("3", "n")], 46, TURQ); mtext(d, xe + 8, 464, [(rhs, "n")], 46, TURQ); comp(fr, lay, v)
        eq_line(fr, c[9][0], t, 160, 620, [("x", "i"), (" + 2 = 12", "n")], 44)
        eq_line(fr, c[9][0] + .3, t, 860, 620, [("x", "i"), (" + 2 = " + MINUS + "12", "n")], 44)
        eq_line(fr, c[9][0] + 1.0, t, 160, 700, [("x", "i"), (" = 10", "n")], 44, TURQ)
        eq_line(fr, c[9][0] + 1.6, t, 860, 700, [("x", "i"), (" = " + MINUS + "14", "n")], 44, TURQ)
        card(fr, c[10][0], t, (110, 820, 760, 910), [("|", "n"), ("x", "i"), (" + 1| = " + MINUS + "3", "n")], 46)
        marked(fr, c[11][0], t, 820, 865, False)
        pill(fr, c[11][0], t, (880, 830, 1560, 900), "No solution: never negative", (255, 210, 205), (150, 30, 25), 30)

def sc_check(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("Check "), BT("every answer")])
    base.routine(fr, t, [c[1][0], c[4][0], c[5][0], c[8][0]])
    card(fr, c[1][0] - .1, t, (110, 210, 700, 300), [("|", "n"), ("x", "i"), ("² " + MINUS + " 6| = ", "n"), ("x", "i")], 48)
    chip(fr, c[3][0], t, 760, 225, [("x", "i"), (" ≥ 0", "s"), ("  (right side)", "b")], 30)
    L_ = [(c[4][0], [("x", "i"), ("² " + MINUS + " 6 = ", "n"), ("x", "i")]), (c[5][0], [("x", "i"), ("² " + MINUS + " ", "n"), ("x", "i"), (" " + MINUS + " 6 = 0", "n")]),
          (c[6][0], [("(", "n"), ("x", "i"), (" " + MINUS + " 3)(", "n"), ("x", "i"), (" + 2) = 0", "n")]), (c[6][0] + 1.2, [("x", "i"), (" = 3  or  " + MINUS + "2", "n")])]
    R_ = [(c[4][0] + .8, [("x", "i"), ("² " + MINUS + " 6 = " + MINUS, "n"), ("x", "i")]), (c[5][0] + .5, [("x", "i"), ("² + ", "n"), ("x", "i"), (" " + MINUS + " 6 = 0", "n")]),
          (c[7][0], [("(", "n"), ("x", "i"), (" + 3)(", "n"), ("x", "i"), (" " + MINUS + " 2) = 0", "n")]), (c[7][0] + 1.0, [("x", "i"), (" = 2  or  " + MINUS + "3", "n")])]
    for k, (t0, p) in enumerate(L_): eq_line(fr, t0, t, 160, 350 + k * 78, p, 42, TURQ if k == 3 else WHITE)
    for k, (t0, p) in enumerate(R_): eq_line(fr, t0, t, 1000, 350 + k * 78, p, 42, TURQ if k == 3 else WHITE)
    u = appear(t, c[8][0] - .2)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); x0, x1, y = 300, 1500, 860
        nline(d, x0, x1, y, -5, 5, [-3, -2, 0, 2, 3], "x"); P = lambda v: x0 + (v + 5) / 10 * (x1 - x0)
        nshade(d, x0, x1, y, -5, 5, 0, 4.7, TURQ, open_end=False); d.ellipse((P(0) - 13, y - 13, P(0) + 13, y + 13), fill=TURQ)
        d.text((x1 + 30, y), "x ≥ 0", font=F("Bold", 30), fill=TURQ, anchor="lm")
        for k, v in enumerate((3, -2, 2, -3)):
            g = appear(t, c[8][0] + .3 * k)
            if g > 0: d.ellipse((P(v) - 16, y - 76, P(v) + 16, y - 44), fill=WHITE + (int(255 * g),))
        comp(fr, lay, u)
        for v in (-2, -3): marked(fr, c[9][0] + .5, t, P(v), y - 60, False)
        for v in (3, 2): marked(fr, c[10][0], t, P(v), y - 60, True)
    eq_line(fr, c[10][0] + 1.2, t, 300, 950, [("|9 " + MINUS + " 6| = 3     |4 " + MINUS + " 6| = 2", "n")], 36, DIM)
    tip(fr, c[11][0], t, (1000, 940, 1810, 1020), "TIP", "Solve both cases, test every root.", 28)

def sc_frac(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("Fractions, and "), BT("x outside the modulus")])
    p2 = c[6][0]; g1 = 1 - appear(t, p2 - .2, .5)
    if g1 > 0:
        fl = layer()
        u = appear(t, c[1][0] - .1)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 210, 760, 380), fill=CARD + (240,), outline=TURQ + (255,), w=3)
            xe = absfrac(d, 150, 232, [("x", "i"), (" + 1", "n")], [("x", "i"), (" " + MINUS + " 2", "n")], 44); mtext(d, xe + 8, 270, [(" = 3", "n")], 48); comp(fl, lay, u)
        chip(fl, c[2][0], t, 820, 265, [("x", "i"), (" ≠ 2", "s")], 34)
        eq_line(fl, c[3][0], t, 160, 470, [("x", "i"), (" + 1 = 3(", "n"), ("x", "i"), (" " + MINUS + " 2)", "n")], 44, TURQ)
        eq_line(fl, c[3][0] + .8, t, 1000, 470, [("x", "i"), (" + 1 = " + MINUS + "3(", "n"), ("x", "i"), (" " + MINUS + " 2)", "n")], 44, TURQ)
        eq_line(fl, c[4][0], t, 160, 560, [("x", "i"), (" = 7/2", "n")], 44)
        eq_line(fl, c[4][0] + 1.4, t, 1000, 560, [("x", "i"), (" = 5/4", "n")], 44)
        pill(fl, c[5][0], t, (160, 680, 900, 750), "Bottom not zero: both stand", TURQ, INK, 30)
        comp(fr, fl, g1)
    if t >= p2 - .2:
        card(fr, p2, t, (110, 210, 760, 300), [("|", "n"), ("x", "i"), (" " + MINUS + " 4| + ", "n"), ("x", "i"), (" = 6", "n")], 48)
        eq_line(fr, c[7][0], t, 160, 360, [("|", "n"), ("x", "i"), (" " + MINUS + " 4| = 6 " + MINUS + " ", "n"), ("x", "i")], 48, TURQ)
        chip(fr, c[8][0], t, 820, 360, [("6 " + MINUS + " ", "b"), ("x", "i"), (" ≥ 0", "s")], 34)
        eq_line(fr, c[9][0], t, 160, 500, [("x", "i"), (" " + MINUS + " 4 = 6 " + MINUS + " ", "n"), ("x", "i")], 44)
        eq_line(fr, c[9][0] + .8, t, 160, 580, [("x", "i"), (" = 5", "n")], 44, TURQ); marked(fr, c[9][0] + 1.6, t, 400, 605, True)
        eq_line(fr, c[10][0], t, 1000, 500, [("x", "i"), (" " + MINUS + " 4 = " + MINUS + "(6 " + MINUS + " ", "n"), ("x", "i"), (")", "n")], 44)
        eq_line(fr, c[10][0] + 1.0, t, 1000, 580, [(MINUS + "4 = " + MINUS + "6", "n")], 44, (255, 140, 130)); marked(fr, c[11][0], t, 1260, 605, False)
        pill(fr, c[11][0], t, (1000, 680, 1700, 750), "Never true: no answer from this case", (255, 210, 205), (150, 30, 25), 26)

def sc_graph(fr, t, D, c):
    hdr(fr, t, "CONCEPT 4", [B("Where two "), BT("graphs meet")])
    A = Axes(250, 880, 125, 100, (-1, 8), (-1, 6)); A.draw(fr, appear(t, .1, .6), [(v, 0, str(v)) for v in (2, 4, 6)] + [(0, v, str(v)) for v in (2, 4)])
    A.curve(fr, lambda x: abs(x - 2), -.9, 7.5, ease((t - c[1][0]) / 1.3))
    A.curve(fr, lambda x: x / 2 + 1, -.9, 7.8, ease((t - c[2][0]) / 1.3), col=TURQ)
    eq_line(fr, c[1][0], t, 1380, 260, [("y", "i"), (" = |", "n"), ("x", "i"), (" " + MINUS + " 2|", "n")], 42, CURVE)
    eq_line(fr, c[2][0], t, 1380, 330, [("y", "i"), (" = ½", "n"), ("x", "i"), (" + 1", "n")], 42, TURQ)
    pts = [(6, 4, "(6, 4)"), (2 / 3, 4 / 3, "(⅔, 4/3)")]
    if t >= c[3][0]:
        pul = .5 + .5 * math.sin((t - c[3][0]) * 5)
        lay = layer(); d = ImageDraw.Draw(lay)
        for x_, y_, _ in pts:
            X, Y = A.P(x_, y_); d.ellipse((X - 30, Y - 30, X + 30, Y + 30), outline=WHITE + (int(100 + 140 * pul),), width=5)
        comp(fr, lay, appear(t, c[3][0]))
    eq_line(fr, c[4][0], t, 1380, 440, [("x", "i"), (" " + MINUS + " 2 = ½", "n"), ("x", "i"), (" + 1", "n")], 36)
    eq_line(fr, c[4][0] + .8, t, 1380, 500, [(MINUS + "(", "n"), ("x", "i"), (" " + MINUS + " 2) = ½", "n"), ("x", "i"), (" + 1", "n")], 36)
    eq_line(fr, c[5][0], t, 1380, 580, [("x", "i"), (" = 6,   ", "n"), ("x", "i"), (" = 2/3", "n")], 38, TURQ)
    pill(fr, c[6][0], t, (1380, 660, 1800, 725), "Now find each y", MINT, NAVY, 28)
    for k, (x_, y_, lab) in enumerate(pts):
        u = appear(t, c[7][0] + .8 * k)
        if u <= 0: continue
        A.dash_h(fr, 0, 0, 0, 0)
        lay = layer(); d = ImageDraw.Draw(lay); X, Y0 = A.P(x_, 0); _, Y1 = A.P(x_, y_); yy = Y0
        while yy > Y1: d.line((X, yy, X, max(yy - 14, Y1)), fill=WHITE + (200,), width=3); yy -= 24
        comp(fr, lay, u)
        A.dot(fr, x_, y_, appear(t, c[8][0] + .6 * k), label=lab.replace("⅔", "2/3"), side="u" if k == 0 else "l")
    tip(fr, c[9][0], t, (1380, 760, 1810, 840), "TIP", "Sketch first.", 30)

TRAPS = [("Q 1 i, Q 2 d–f", "C8", "The right side contains x: it must not be negative."),
         ("Q 1 d–h", None, "Clear the fraction after you split into two cases."),
         ("Q 2 a–c", "C9", "x cannot make a bottom equal to 0."),
         ("Q 3", "C8", "A quadratic in each case can give up to four candidates."),
         ("Q 4", None, "An intersection needs both x and y.")]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.4", font=F("Medium", 30), fill=DIM, anchor="lm")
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
            cx = x + 90 + qw; d.rounded_rectangle((cx, y + 26, cx + 80, y + 72), 23, outline=NAVY, width=3); d.text((cx + 40, y + 49), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
        eye_icon(d, x + w - 50, y + 49, 24)
        words = txt.split(); line = ""; yy = y + 96; f = F("Medium", 34)
        for w_ in words:
            if f.getlength(line + w_) > w - 90: d.text((x + 40, yy), line, font=f, fill=NAVY); yy += 48; line = ""
            line += w_ + " "
        d.text((x + 40, yy), line, font=f, fill=NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("One equation becomes two", "Q 1"), ("Check every answer", "Q 3"),
                ("Fractions, and x outside", "Q 2"), ("Where two graphs meet", "Q 4")]
def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.4 · Modulus equations", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, split=sc_split, check=sc_check, frac=sc_frac, graph=sc_graph,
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
          "-shortest", "IGCSE_AddMath_Ex1.4_lecture_v1.mp4")
    print("done", flush=True)
