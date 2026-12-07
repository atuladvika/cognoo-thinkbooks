"""Exercise 12.8 (second derivatives): concept-led lecture, built with ../lec12.py. Script written from the same data
(IGCSE_AddMath_Ex12.8_lecture_script.md). Worked examples are outside the exercise, the warm-up (x^4 - 2x^3 at x = 2),
the practice question (49451) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["FIRST", "SECOND", "SUBSTITUTE", "SIGN"]
EX, TITLE_ = "12.8", "Second derivatives"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.8 is about differentiating twice.", O, 300),
                L("The second derivative tells us how the gradient itself is changing.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. Differentiate d y by d x again, to get d two y by d x squared.", K, 600),
                L("Two. f double dash of x is the second derivative of f of x.", O, 600),
                L("Three. If the second derivative is positive, the gradient is increasing. If it is negative, the gradient is decreasing.", O, 600),
                L("Four. Simplify d y by d x before you differentiate it again.", O, 1000)]),
 ("idea", 0.4, [L("The first derivative is the gradient. The second derivative is the gradient of the gradient.", K, 500),
                L("Watch the tangent on this curve as we move from left to right.", O, 2500),
                L("On the left, the gradient is falling, so the second derivative is negative. The curve bends down.", O, 600),
                L("On the right, the gradient is rising, so the second derivative is positive. The curve bends up.", O, 1000)]),
 ("twice", 0.4, [L("Concept one: differentiate twice.", O, 500),
                 L("Take y equals three x to the four, minus four x cubed, plus two.", O, 400),
                 L("First: d y by d x is twelve x cubed, minus twelve x squared.", A, 400),
                 L("Second: differentiate again. Thirty-six x squared, minus twenty-four x.", A, 400),
                 L("At x equals one, the second derivative is twelve.", A, 600),
                 L("Now a fraction: x over x plus two.", O, 400),
                 L("The quotient rule gives two, over x plus two, squared. Tidy it: two, times x plus two, to the minus two.", K, 400),
                 L("Then the chain rule gives minus four, over x plus two, cubed.", A, 700),
                 L("Atul Sir's expert tip: tidy the first derivative before you differentiate again.", K, 1100)]),
 ("signs", 0.4, [L("Concept two: the signs of the derivatives.", O, 500),
                 L("Take y equals x cubed, minus six x squared, plus nine x.", O, 400),
                 L("d y by d x is three, times x minus one, times x minus three.", A, 400),
                 L("The second derivative is six x minus twelve.", A, 400),
                 L("For each x, we only need the sign: positive, negative or zero.", K, 400),
                 L("At x equals zero, d y by d x is positive, and the second derivative is negative.", A, 500),
                 L("At x equals one and x equals three, d y by d x is zero: the curve is flat there.", A, 700),
                 L("Atul Sir's expert tip: factorise, and the signs are easy to read.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to eight: differentiate the whole of d y by d x again.", O, 700),
                 L("Question one c, e and f, and question eight: with negative and fraction powers, watch the signs.", O, 700),
                 L("Question two: with the quotient or product rule, simplify between the two steps.", O, 700),
                 L("Questions three and four: differentiate first, then put in the number.", O, 700),
                 L("Questions five and six: only the sign matters.", O, 700),
                 L("Questions seven and eight: work out each part, then put them together.", O, 1000)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_ = I_("x"), I_("y")
M = " " + MINUS + " "
D2_ = [N_("d"), U_("2"), Y_, N_("/d"), X_, U_("2")]
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("The gradient of "), BT("the gradient")])
    f = lambda x: x ** 3 - 3 * x; A = Axes(560, 560, 150, 55, (-2.6, 2.6), (-5, 5), step=1); fl = layer()
    A.draw(fl, appear(t, .1, .6))
    if t > c[2][0]: A.curve(fl, f, -2.3, 0, 1, col=(255, 160, 140), w=8)
    if t > c[3][0]: A.curve(fl, f, 0, 2.3, 1, col=TURQ, w=8)
    A.curve(fl, f, -2.3, 2.3, ease((t - .2) / 1.2))
    s = ease((t - c[1][0]) / max(1, c[1][1] + 2)); xa = -2 + 4 * s
    if t > c[1][0]:
        m = 3 * xa * xa - 3; seg(A, fl, xa, f(xa), m, .7); A.dot(fl, xa, f(xa), 1)
        lay = layer(); d = ImageDraw.Draw(lay)
        rrect(d, (1150, 280, 1810, 370), fill=CARD + (240,), outline=WHITE + (255,), w=3)
        mtext(d, 1180, 297, [N_("gradient  d"), Y_, N_("/d"), X_, N_(" = " + f"{m:.1f}".replace("-", MINUS))], 38)
        sd = 6 * xa; col = TURQ if sd > 0 else (255, 160, 140)
        rrect(d, (1150, 400, 1810, 490), fill=CARD + (240,), outline=col + (255,), w=3)
        mtext(d, 1180, 417, [N_("second derivative = " + f"{sd:.1f}".replace("-", MINUS))], 38, col); comp(fl, lay, 1)
    comp(fr, fl, 1)
    for k_, (cue, txt, col) in enumerate([(2, "bends down: negative", (255, 160, 140)), (3, "bends up: positive", TURQ)]):
        u = appear(t, c[cue][0] + .3)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1150, 560 + 110 * k_, 1810, 640 + 110 * k_), fill=col + (255,), r=40)
            d.text((1480, 600 + 110 * k_), txt, font=F("Bold", 36), fill=INK, anchor="mm"); comp(fr, lay, u)

TWICE = [
 dict(k='m', c=1, at=(150, 220), m=[Y_, N_(" = 3"), X_, U_("4"), N_(M + "4"), X_, U_("3"), N_(" + 2")], s=50),
 dict(k='m', c=2, d=.2, at=(150, 330), m=DYDX + [N_(" = 12"), X_, U_("3"), N_(M + "12"), X_, U_("2")], s=46),
 dict(k='m', c=3, d=.2, at=(150, 430), m=D2_ + [N_(" = 36"), X_, U_("2"), N_(M + "24"), X_], s=46, col=TURQ),
 dict(k='pill', c=4, box=(150, 530, 800, 610), m=[N_("at "), X_, N_(" = 1:   36" + M + "24 = 12")], s=40),
 dict(k='f', c=5, d=.2, p=1, at=(150, 250), s=52, pre=[Y_, N_(" = ")], top=[X_], bot=[X_, N_(" + 2")]),
 dict(k='f', c=6, d=.2, p=1, at=(150, 430), s=46, pre=DYDX + [N_(" = ")], top=[N_("2")], bot=[N_("("), X_, N_(" + 2)"), U_("2")]),
 dict(k='mint', c=6, d=3.5, p=1, box=(820, 400, 1700, 480), m=[N_("tidy:  2("), X_, N_(" + 2)"), U_(MINUS + "2")], s=40),
 dict(k='m', c=7, d=.3, p=1, at=(150, 600), m=D2_ + [N_(" = " + MINUS + "4("), X_, N_(" + 2)"), U_(MINUS + "3")], s=46, col=TURQ),
 dict(k='f', c=7, d=2.2, p=1, at=(820, 600), s=44, pre=[N_("= ")], top=[N_(MINUS + "4")], bot=[N_("("), X_, N_(" + 2)"), U_("3")], col=TURQ),
]
f2 = lambda x: x ** 3 - 6 * x * x + 9 * x
xs = [0, 1, 2, 3, 4]; s1 = ["+", "0", MINUS, "0", "+"]; s2 = [MINUS, MINUS, "0", "+", "+"]
SIGNS = [
 dict(k='graph', c=1, ax=(250, 760, 150, 75, (-.6, 4.5), (-1, 6), 1), ticks=[(1, 0, "1"), (3, 0, "3"), (0, 4, "4")],
      curves=[(f2, -.1, 4.1, 1, .4, None)], dots=[(1, 4, 6, 0, None, "u"), (3, 0, 6, .4, None, "u")], segs=[(1, 4, 0, .6, 6, 0), (3, 0, 0, .6, 6, .4)]),
 dict(k='m', c=1, d=.2, at=(950, 220), m=[Y_, N_(" = "), X_, U_("3"), N_(M + "6"), X_, U_("2"), N_(" + 9"), X_], s=44),
 dict(k='m', c=2, d=.2, at=(950, 300), m=DYDX + [N_(" = 3("), X_, N_(M + "1)("), X_, N_(M + "3)")], s=40),
 dict(k='m', c=3, d=.2, at=(950, 370), m=D2_ + [N_(" = 6"), X_, N_(M + "12")], s=40),
 dict(k='panel', c=4, box=(950, 460, 1810, 740)),
 dict(k='m', c=4, d=.2, at=(980, 480), m=[X_], s=40, col=TURQ), dict(k='m', c=4, d=.2, at=(980, 570), m=[N_("d"), Y_, N_("/d"), X_], s=36, col=TURQ),
 dict(k='m', c=4, d=.2, at=(980, 660), m=D2_, s=36, col=TURQ),
] + [dict(k='m', c=4, d=.4, at=(1220 + 120 * i, 480), m=[N_(str(v))], s=40) for i, v in enumerate(xs)] \
  + [dict(k='m', c=5 if i == 0 else (6 if s1[i] == "0" else 6), d=.2 + .3 * i, at=(1222 + 120 * i, 570), m=[N_(s1[i])], s=44) for i in range(5)] \
  + [dict(k='m', c=5 if i == 0 else 6, d=1.0 + .3 * i, at=(1222 + 120 * i, 660), m=[N_(s2[i])], s=44) for i in range(5)]
CARDS = [("Q 1 to 8", None, [[N_("Differentiate the whole of d"), Y_, N_("/d"), X_, N_(" again.")]]),
         ("Q 1 c, e, f; Q 8", "C2", [[N_("Negative and fraction powers: watch the signs.")]]),
         ("Q 2", None, [[N_("Quotient or product rule twice: simplify in between.")]]),
         ("Q 3, 4", "C5", [[N_("Differentiate first, then put in the number.")]]),
         ("Q 5, 6", None, [[N_("Positive, negative or zero: only the sign matters.")]]),
         ("Q 7, 8", None, [[N_("Show that: work out each part, then combine.")]])]
base.MAPROWS = [("Differentiate twice", "Q 1, 2, 3, 4"), ("Signs of the derivatives", "Q 5, 6"), ("Show that", "Q 7, 8")]
NEED = [("Second derivative", D2_, [N_("differentiate d"), Y_, N_("/d"), X_, N_(" again")]),
        ("Notation", [N_("f ''("), X_, N_(")")], [N_("the second derivative of f("), X_, N_(")")]),
        ("What it tells you", [N_("positive: the gradient is increasing")], [N_("negative: the gradient is decreasing")]),
        ("Tidy first", [N_("simplify d"), Y_, N_("/d"), X_], [N_("before you differentiate again")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Differentiating twice:", "how the gradient itself changes."), ["Twice", "Signs", "Show that"]),
            need=need_scene(NEED), idea=sc_idea,
            twice=steps_scene("CONCEPT 1", ("Differentiate ", "twice"), TWICE, parts=(0, 5), rout=[(2, 0), (3, 0), (4, 0), None], tip_=(8, "Atul Sir's expert tip:", "tidy the first derivative before you differentiate again.")),
            signs=steps_scene("CONCEPT 2", ("The signs of ", "the derivatives"), SIGNS, rout=[(2, 0), (3, 0), (5, 0), (4, 0)], tip_=(7, "Atul Sir's expert tip:", "factorise, and the signs are easy to read.")),
            watch=watch_scene(EX, CARDS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.8 · Second derivatives\"; chips: Twice · Signs · Show that."),
 "need": ("What you need to know", "the four ① cards from the opener: d²y/dx²; f''(x); what the sign tells you; tidy first."),
 "idea": ("The gradient of the gradient (animation)", "y = x³ − 3x with a tangent sliding from left to right; two cards show the gradient and the second derivative changing. The left half turns coral ('bends down: negative'), the right half turquoise ('bends up: positive')."),
 "twice": ("Concept 1: differentiate twice (Q 1 to 4)", "y = 3x⁴ − 4x³ + 2: dy/dx = 12x³ − 12x², d²y/dx² = 36x² − 24x, 12 at x = 1. Then x/(x + 2): dy/dx = 2/(x + 2)², tidied to 2(x + 2)⁻², and d²y/dx² = −4/(x + 2)³. Routine chips FIRST, SECOND, SUBSTITUTE light in turn."),
 "signs": ("Concept 2: the signs (Q 5, 6)", "y = x³ − 6x² + 9x drawn with flat tangents at x = 1 and 3; dy/dx = 3(x − 1)(x − 3), d²y/dx² = 6x − 12; a sign table for x = 0 to 4 fills in cell by cell."),
 "watch": ("Watch out! (caution style)", "six cream cards with amber bars, question tags and caution IDs (C2, C5). Exercise 12.8 has no Question Alert."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.8 · Second derivatives\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.8_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise, and is not the Try-one-first warm-up (x⁴ − 2x³ at x = 2), the practice question (49451) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "3x⁴ − 4x³ + 2: dy/dx = 12x³ − 12x², d²y/dx² = 36x² − 24x = 12 at x = 1. x/(x + 2): dy/dx = 2/(x + 2)², d²y/dx² = −4/(x + 2)³. x³ − 6x² + 9x: dy/dx = 3(x − 1)(x − 3): + 0 − 0 + at x = 0 to 4; d²y/dx² = 6x − 12: − − 0 + +. y = x³ − 3x: second derivative 6x.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.8_lecture_v1.mp4")
