"""Exercise 14.3 (derivatives of trigonometric functions): concept-led lecture, built with ../lec14.py (on ../lec12.py).
Script written from the same data (IGCSE_AddMath_Ex14.3_lecture_script.md). Worked examples are outside the exercise, the
coursebook's Worked examples 7 and 8, the warm-up (3 sin 2x + cos x at pi/2), the practice question (49467) and the opener's
Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec14 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["RADIANS", "OUTSIDE", "INSIDE", "SIGNS"]
EX, TITLE_ = "14.3", "Derivatives of trigonometric functions"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 14.3 is about the derivatives of sin, cos and tan.", O, 300),
                L("Three short rules, used with x in radians.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. sin x gives cos x. cos x gives minus sin x. tan x gives sec squared x.", K, 600),
                L("Two. These rules work only when x is in radians.", K, 600),
                L("Three. For an inside, multiply by the inside's derivative.", O, 600),
                L("Four. sin cubed x means sin x, all cubed.", O, 1000)]),
 ("idea", 0.4, [L("Here is y equals sin x, with x in radians.", O, 500),
                L("Slide a point along it, and plot its gradient on the graph below.", O, 2500),
                L("The gradient starts at one, falls to zero at the top, and reaches minus one at pi.", O, 2500),
                L("The gradient curve is cos x. So sin x gives cos x. In the same way, cos x gives minus sin x.", K, 1100)]),
 ("powers", 0.4, [L("Concept one: powers and insides.", O, 500),
                  L("Take y equals cos cubed of two x. That means cos two x, all cubed.", O, 400),
                  L("Work from the outside in. The power first: three cos squared two x.", K, 400),
                  L("Then cos gives minus sin: minus sin two x.", A, 400),
                  L("Then the inside, two x, gives two. Multiply all three: minus six, cos squared two x, sin two x.", A, 600),
                  L("e and ln work the same way. e to the power sin x gives cos x, times e to the power sin x.", A, 700),
                  L("Atul Sir's expert tip: peel from the outside in. The power, then the trig, then the inside.", K, 1100)]),
 ("product", 0.4, [L("Concept two: products and quotients.", O, 500),
                   L("Take y equals x squared, times cos three x.", O, 400),
                   L("Product rule. x squared, times minus three sin three x.", A, 300),
                   L("Plus cos three x, times two x.", A, 400),
                   L("So d y by d x is two x cos three x, minus three x squared sin three x.", A, 500),
                   L("A quotient works the same way, with the quotient rule. Then look for sin squared plus cos squared.", O, 700),
                   L("Atul Sir's expert tip: sin squared x plus cos squared x is one. It often tidies the top.", K, 1100)]),
 ("point", 0.4, [L("Concept three: the gradient at a point, in radians.", O, 500),
                 L("Find the gradient of y equals two sin x plus tan x, where x is pi over three.", O, 400),
                 L("d y by d x is two cos x, plus sec squared x.", A, 400),
                 L("Use exact values in radians. Cos of pi over three is a half, so sec squared is four.", K, 400),
                 L("So the gradient is one plus four, which is five.", A, 700),
                 L("Atul Sir's expert tip: set your calculator to radians, or better still, use exact values.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, two and four: cos gives minus sin. Keep the minus.", O, 700),
                 L("Question one d to i: multiply by the number in front of x.", O, 700),
                 L("Questions two, and three d and j: sin squared x means sin x, squared. Power first.", O, 700),
                 L("Question three h and l, and question six: tidy with sin squared plus cos squared equals one.", O, 700),
                 L("Questions five, eight and nine: use exact values, in radians.", O, 700),
                 L("Question seven: take ln of both sides first.", O, 800),
                 L("One red flag. In question eight, both facts may lead to the same equation. Check what each one tells you about B, before you solve.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_ = I_("x"), I_("y")
M = " " + MINUS + " "
DY = [N_("d"), Y_, N_("/d"), X_]

def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("The gradient of sin "), BT("x"), B(" is cos "), BT("x")])
    TP = 2 * math.pi
    A1 = Axes(220, 400, 118, 110, (-0.2, 6.6), (-1.3, 1.3), step=1); A2 = Axes(220, 800, 118, 110, (-0.2, 6.6), (-1.3, 1.3), step=1)
    fl = layer(); u0 = appear(t, c[0][0])
    tk = [(math.pi / 2, 0, "π/2"), (math.pi, 0, "π"), (3 * math.pi / 2, 0, "3π/2"), (TP, 0, "2π"), (0, 1, "1"), (0, -1, MINUS + "1")]
    A1.draw(fl, u0, tk); A1.curve(fl, math.sin, 0, TP, ease((t - c[0][0]) / 1.4))
    d = ImageDraw.Draw(fl); d.text((1030, 290), "y = sin x", font=F("BoldItalic", 34), fill=GRAPH_COL, anchor="lm")
    t1, t3 = c[1][0], c[3][0]
    if t > t1 - .3:
        A2.draw(fl, appear(t, t1 - .3), tk); d.text((1030, 690), "gradient", font=F("BoldItalic", 34), fill=TURQ, anchor="lm")
    if t > t1:
        s = min(1, (t - t1) / (t3 - t1 - .3)); xa = TP * s
        A2.curve(fl, math.cos, 0, max(.01, xa), 1, col=TURQ)
        seg(A1, fl, xa, math.sin(xa), math.cos(xa), .5); A1.dot(fl, xa, math.sin(xa), 1); A2.dot(fl, xa, math.cos(xa), 1)
    comp(fr, fl, 1)
    v = appear(t, t3 + .4)
    if v > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1180, 470, 1810, 560), fill=TURQ + (255,), r=44)
        mtext(d, 1230, 488, [N_("gradient of sin "), X_, N_(" = cos "), X_], 40, INK); comp(fr, lay, v)

POW = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = cos³(2"), X_, N_(")  =  (cos 2"), X_, N_(")³")], s=48),
 dict(k='panel', c=2, d=0, box=(160, 350, 700, 520)), dict(k='m', c=2, d=.1, at=(190, 365), m=[N_("1  the power")], s=32, col=DIM),
 dict(k='m', c=2, d=.4, at=(190, 430), m=[N_("3 cos²2"), X_], s=42, col=TURQ),
 dict(k='panel', c=3, d=0, box=(720, 350, 1260, 520)), dict(k='m', c=3, d=.1, at=(750, 365), m=[N_("2  the trig")], s=32, col=DIM),
 dict(k='m', c=3, d=.4, at=(750, 430), m=[N_(MINUS + "sin 2"), X_], s=42, col=TURQ),
 dict(k='panel', c=4, d=0, box=(1280, 350, 1810, 520)), dict(k='m', c=4, d=.1, at=(1310, 365), m=[N_("3  the inside")], s=32, col=DIM),
 dict(k='m', c=4, d=.4, at=(1310, 430), m=[N_("2")], s=42, col=TURQ),
 dict(k='pill', c=4, d=3.4, box=(160, 580, 1300, 670), m=DY + [N_(" = " + MINUS + "6 cos²2"), X_, N_(" sin 2"), X_], s=42),
 dict(k='mint', c=5, d=.2, box=(160, 730, 1810, 815), m=[N_("e"), V_("sin x"), N_("  gives  cos "), X_, N_(" × e"), V_("sin x")], s=40),
]
PROD = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = "), X_, N_("² cos 3"), X_], s=48),
 dict(k='m', c=2, d=.2, at=(160, 360), m=DY + [N_(" = "), X_, N_("² × (" + MINUS + "3 sin 3"), X_, N_(")")], s=44),
 dict(k='m', c=3, d=.2, at=(395, 440), m=[N_("+ cos 3"), X_, N_(" × 2"), X_], s=44),
 dict(k='pill', c=4, d=.3, box=(160, 540, 1300, 630), m=[N_("= 2"), X_, N_(" cos 3"), X_, N_(M + "3"), X_, N_("² sin 3"), X_], s=42),
 dict(k='mint', c=5, d=.3, box=(160, 700, 1810, 785), m=[N_("quotients:  then tidy with  sin²"), X_, N_(" + cos²"), X_, N_(" = 1")], s=40),
]
fP = lambda v: 2 * math.sin(v) + math.tan(v)
PT = [
 dict(k='graph', c=1, d=.3, ax=(449, 560, 230, 40, (-1.3, 1.45), (-6, 8), 2), ticks=[(math.pi / 3, 0, "π/3"), (1, 0, "1"), (0, 2, "2"), (0, 4, "4")],
      curves=[(fP, -1.25, 1.38, 1, .5, None)], dots=[(math.pi / 3, fP(math.pi / 3), 4, .3, None, "l")], segs=[(math.pi / 3, fP(math.pi / 3), 5, .32, 4, .3)]),
 dict(k='m', c=1, d=.2, at=(900, 240), m=[Y_, N_(" = 2 sin "), X_, N_(" + tan "), X_, N_(",   "), X_, N_(" = π/3")], s=42),
 dict(k='m', c=2, d=.2, at=(900, 340), m=DY + [N_(" = 2 cos "), X_, N_(" + sec²"), X_], s=44, col=TURQ),
 dict(k='mint', c=3, d=.1, box=(900, 440, 1810, 515), m=[N_("cos(π/3) = ½,   sec²(π/3) = 4")], s=38),
 dict(k='pill', c=4, d=.3, box=(900, 580, 1810, 660), m=[N_("gradient = 2 × ½ + 4 = 5")], s=40),
]
CARDS = [("Q 1, 2, 4", "C4", [[N_("d/d"), X_, N_("(cos "), X_, N_(") = " + MINUS + "sin "), X_, N_(": keep the minus.")]]),
         ("Q 1 d to i", None, [[N_("Multiply by the number in front of "), X_, N_(".")]]),
         ("Q 2, 3 d, j", "C6", [[N_("sin²"), X_, N_(" means (sin "), X_, N_(")²: power first.")]]),
         ("Q 3 h, l, 6", None, [[N_("Tidy with sin²"), X_, N_(" + cos²"), X_, N_(" = 1.")]]),
         ("Q 5, 8, 9", "C5", [[N_("Exact values, in radians.")]]),
         ("Q 7", "C8", [[N_("Take ln of both sides first.")]])]
FLAGS = [("Q 8", [[N_("Both facts may lead to the same equation.")], [N_("Check what each tells you about "), I_("B"), N_(".")]])]
base.MAPROWS = [("Powers and insides", "Q 1, 2, 4, 7"), ("Products and quotients", "Q 3, 4, 6"), ("The gradient at a point", "Q 5, 8, 9")]
NEED = [("Trig rules", [N_("sin "), X_, S_(" → "), N_("cos "), X_], [N_("cos "), X_, S_(" → "), N_(MINUS + "sin "), X_, N_(",  tan "), X_, S_(" → "), N_("sec²"), X_]),
        ("Radians", [N_("the rules work only")], [N_("with "), X_, N_(" in radians")]),
        ("With an inside", [N_("multiply by the")], [N_("inside’s derivative")]),
        ("Powers", [N_("sin³"), X_, N_(" = (sin "), X_, N_(")³")], [N_("power first, then trig")])]
DRAW = dict(open=open_scene(EX, "Trigonometric functions", ("The derivatives of sin,", "cos and tan, in radians."), ["Powers", "Products", "Gradients"]),
            need=need_scene(NEED), idea=sc_idea,
            powers=steps_scene("CONCEPT 1", ("Powers and ", "insides"), POW, rout=[(1, 1.5), (2, 0), (3, 0), (4, 0)], tip_=(6, "Atul Sir's expert tip:", "peel from the outside in: the power, then the trig, then the inside.")),
            product=steps_scene("CONCEPT 2", ("Products and ", "quotients"), PROD, rout=[(2, 0), (3, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "sin² x + cos² x = 1. It often tidies the top.")),
            point=steps_scene("CONCEPT 3", ("The gradient at a point, in ", "radians"), PT, rout=[(1, 1), (2, 0), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "set your calculator to radians, or better still, use exact values.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, "Trigonometric functions"))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 14.3 · Trigonometric functions\"; chips: Powers · Products · Gradients."),
 "need": ("What you need to know", "the four ① cards from the opener: the trig rules; radians; with an inside; powers of trig functions."),
 "idea": ("The gradient of sin x is cos x (animation)", "y = sin x on [0, 2π] with a sliding dot and its tangent; on a second graph below, the gradient is plotted point by point and traces cos x; then the pill 'gradient of sin x = cos x'."),
 "powers": ("Concept 1: powers and insides (Q 1, 2, 4, 7)", "y = cos³(2x): three panels light in turn, the power (3 cos² 2x), the trig (−sin 2x), the inside (2); the pill dy/dx = −6 cos² 2x sin 2x; then e^(sin x) gives cos x e^(sin x). Routine chips RADIANS, OUTSIDE, INSIDE, SIGNS light in turn."),
 "product": ("Concept 2: products and quotients (Q 3, 4, 6)", "y = x² cos 3x: x² × (−3 sin 3x) + cos 3x × 2x; the pill = 2x cos 3x − 3x² sin 3x; a mint line on tidying quotients with sin² x + cos² x = 1."),
 "point": ("Concept 3: the gradient at a point, in radians (Q 5, 8, 9)", "y = 2 sin x + tan x drawn, with its tangent at x = π/3; dy/dx = 2 cos x + sec² x; cos(π/3) = ½, sec²(π/3) = 4; gradient 5."),
 "watch": ("Watch out! (caution style) and the Question Alert", "six cream cards with amber bars and question tags (C4, C5, C6, C8 from the Chapter Summary); then the red-flag card for Q 8, worded as in the guide."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 14.3 · Trigonometric functions\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex14.3_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and the coursebook's Worked examples 7 and 8, and is not the Try-one-first warm-up (3 sin 2x + cos x at π/2), the practice question (49467) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS] +
                 ["Red flag, Question Alert · Q 8 · Both facts may lead to the same equation. Check what each one tells you about B before you solve."],
                 base.MAPROWS, "cos³(2x): −6 cos² 2x sin 2x. e^(sin x): cos x e^(sin x). x² cos 3x: 2x cos 3x − 3x² sin 3x. 2 sin x + tan x at π/3: 2 cos x + sec² x = 1 + 4 = 5.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex14.3_lecture_v1.mp4")
