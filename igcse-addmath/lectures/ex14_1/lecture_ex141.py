"""Exercise 14.1 (derivatives of exponential functions): concept-led lecture, built with ../lec14.py (on ../lec12.py).
Script written from the same data (IGCSE_AddMath_Ex14.1_lecture_script.md). Worked examples are outside the exercise, the
coursebook's Worked examples 1 and 2, the warm-up (4e^(3x - 2)), the practice questions (49479, 49478) and the opener's
Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec14 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SPOT", "INSIDE", "MULTIPLY", "TIDY"]
EX, TITLE_ = "14.1", "Derivatives of exponential functions"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 14.1 is about the derivative of e to the x.", O, 300),
                L("We see why it is so special, and then use it with every rule we already know.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The derivative of e to the x is e to the x. Its gradient equals its height.", K, 600),
                L("Two. For e to the power of an inside, multiply by the derivative of the inside.", K, 600),
                L("Three. Products and quotients still need the product and quotient rules.", O, 600),
                L("Four. e to the zero is one, and e to the ln a is a.", O, 1000)]),
 ("idea", 0.4, [L("Here is the curve y equals e to the x.", O, 500),
                L("Watch a point slide along it, with its tangent.", O, 2200),
                L("At every point, the gradient is exactly the same as the height.", K, 2200),
                L("That is the special rule. The derivative of e to the x, is e to the x.", K, 1100)]),
 ("inside", 0.4, [L("Concept one: e to the power of an inside.", O, 500),
                  L("Take y equals three e, to the power x squared plus four x.", O, 400),
                  L("The inside is the power: x squared plus four x. Its derivative is two x plus four.", K, 400),
                  L("Multiply by that derivative, and keep the e-power exactly as it is.", A, 400),
                  L("Then take out the two: six, times x plus two, times the same e-power.", A, 500),
                  L("One more. Two e to the power one minus three x, gives minus six e to the power one minus three x.", A, 700),
                  L("Atul Sir's expert tip: the e-power never changes. Only the number in front of it does.", K, 1100)]),
 ("product", 0.4, [L("Concept two: products and quotients with e.", O, 500),
                   L("Take y equals x cubed, times e to the two x.", O, 400),
                   L("It is a product, so we use the product rule. u is x cubed, and v is e to the two x.", K, 400),
                   L("u times d v by d x is x cubed, times two e to the two x.", A, 300),
                   L("Plus v times d u by d x, which is three x squared, times e to the two x.", A, 400),
                   L("Take out the common factor: x squared e to the two x, times two x plus three.", A, 700),
                   L("Atul Sir's expert tip: after the product or quotient rule, take the e-power out as a factor.", K, 1100)]),
 ("turning", 0.4, [L("Concept three: gradients, tangents and turning points.", O, 500),
                   L("Take y equals x minus three, times e to the x.", O, 400),
                   L("By the product rule, d y by d x is x minus two, times e to the x.", A, 400),
                   L("At x equals zero, e to the zero is one. So y is minus three, and the gradient is minus two. The tangent is y equals minus two x, minus three.", A, 500),
                   L("For a turning point, d y by d x is zero. e to the x is never zero, so x minus two is zero. x is two, and y is minus e squared.", K, 500),
                   L("The second derivative is x minus one, times e to the x. At x equals two it is e squared, which is positive. A minimum.", A, 700),
                   L("Atul Sir's expert tip: e to the x is never zero, so only the bracket can be zero.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one: an e-power keeps its power. Never take one off it.", O, 700),
                 L("Question one e, i, j and k: watch the minus sign in the power.", O, 700),
                 L("Question one h, and question two d and f: write a root as a power first.", O, 700),
                 L("Question two: a product or a quotient still needs its rule.", O, 700),
                 L("Questions three, four and five: use e to the zero equals one, and e to the ln a equals a.", O, 700),
                 L("Question five: leave your answers in terms of e.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_, U2, V2 = I_("x"), I_("y"), I_("u"), I_("v")
M = " " + MINUS + " "
DY = [N_("d"), Y_, N_("/d"), X_]
PW = V_("x² + 4x")

def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("A curve whose gradient is its "), BT("height")])
    A = Axes(500, 870, 165, 66, (-2.1, 2.3), (0, 9.5), step=2); fl = layer()
    A.draw(fl, appear(t, c[0][0]), [(1, 0, "1"), (2, 0, "2"), (-1, 0, MINUS + "1"), (0, 2, "2"), (0, 4, "4"), (0, 6, "6"), (0, 8, "8")])
    A.curve(fl, math.exp, -2.05, 2.22, ease((t - c[0][0]) / 1.4))
    t1 = c[1][0]
    def xat(tt):
        if tt < c[3][0]: return 0.35 + 1.55 * math.sin(2 * math.pi * max(0, tt - t1) / 7.5)
        x0 = xat(c[3][0] - 1e-6); return x0 + (1 - x0) * ease((tt - c[3][0]) / 1.0)
    xa = xat(t)
    if t > t1:
        ya = math.exp(xa); seg(A, fl, xa, ya, ya, .45); A.dot(fl, xa, ya, 1)
    comp(fr, fl, 1)
    u = appear(t, c[2][0])
    if u > 0:
        ya = math.exp(xa)
        lay = layer(); d = ImageDraw.Draw(lay)
        rrect(d, (1180, 300, 1810, 400), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1215, 350), f"height  =  {ya:.2f}", font=F("Bold", 40), fill=WHITE, anchor="lm")
        rrect(d, (1180, 430, 1810, 530), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1215, 480), f"gradient  =  {ya:.2f}", font=F("Bold", 40), fill=TURQ, anchor="lm")
        comp(fr, lay, u)
    v = appear(t, c[3][0] + .4)
    if v > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1180, 600, 1810, 690), fill=TURQ + (255,), r=44)
        mtext(d, 1235, 618, [N_("d/d"), X_, N_("(e"), V_("x"), N_(") = e"), V_("x")], 44, INK); comp(fr, lay, v)

INSIDE = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = 3e"), PW], s=50),
 dict(k='panel', c=2, d=0, box=(160, 345, 1000, 520)),
 dict(k='m', c=2, d=.2, at=(195, 370), m=[N_("inside:  "), X_, N_("² + 4"), X_], s=40, col=TURQ),
 dict(k='m', c=2, d=2.4, at=(195, 445), m=[N_("its derivative:  2"), X_, N_(" + 4")], s=40, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 570), m=DY + [N_(" = 3(2"), X_, N_(" + 4) e"), PW], s=46),
 dict(k='m', c=4, d=.3, at=(160, 660), m=[N_("= 6("), X_, N_(" + 2) e"), PW], s=46, col=TURQ),
 dict(k='mint', c=5, d=.1, box=(160, 760, 1810, 845), m=[Y_, N_(" = 2e"), V_("1 − 3x"), N_("   gives   "), *DY, N_(" = " + MINUS + "6e"), V_("1 − 3x")], s=40),
]
PRODUCT = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = "), X_, N_("³ e"), V_("2x")], s=50),
 dict(k='panel', c=2, d=0, box=(160, 340, 1810, 440)),
 dict(k='m', c=2, d=.3, at=(195, 365), m=[U2, N_(" = "), X_, N_("³,   "), V2, N_(" = e"), V_("2x"), N_("     product rule:  "), U2, N_(" d"), V2, N_("/d"), X_, N_(" + "), V2, N_(" d"), U2, N_("/d"), X_], s=38, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 490), m=DY + [N_(" = "), X_, N_("³ × 2e"), V_("2x")], s=46),
 dict(k='m', c=4, d=.2, at=(395, 570), m=[N_("+ e"), V_("2x"), N_(" × 3"), X_, N_("²")], s=46),
 dict(k='pill', c=5, d=.3, box=(160, 680, 1300, 770), m=[N_("= "), X_, N_("² e"), V_("2x"), N_("(2"), X_, N_(" + 3)")], s=44),
]
fT = lambda v: (v - 3) * math.exp(v)
TURN = [
 dict(k='graph', c=1, d=.3, ax=(502, 395, 110, 55, (-3.2, 3.3), (-8, 3), 2), ticks=[(2, 0, "2"), (3, 0, "3"), (0, -4, MINUS + "4"), (0, 2, "2")],
      curves=[(fT, -3.1, 3.15, 1, .5, None)], dots=[(0, -3, 3, .5, "(0, " + MINUS + "3)", "l"), (2, fT(2), 4, 2.5, "(2, " + MINUS + "e²)", "d")],
      segs=[(0, -3, -2, 1.1, 3, .5), (2, fT(2), 0, .8, 4, 2.5)]),
 dict(k='m', c=1, d=.2, at=(900, 225), m=[Y_, N_(" = ("), X_, N_(M + "3) e"), V_("x")], s=46),
 dict(k='m', c=2, d=.2, at=(900, 320), m=DY + [N_(" = ("), X_, N_(M + "2) e"), V_("x")], s=44, col=TURQ),
 dict(k='m', c=3, d=.2, at=(900, 410), m=[N_("at "), X_, N_(" = 0:  "), Y_, N_(" = " + MINUS + "3,  gradient " + MINUS + "2")], s=38),
 dict(k='m', c=3, d=4.5, at=(900, 475), m=[N_("tangent:  "), Y_, N_(" = " + MINUS + "2"), X_, N_(M + "3")], s=38, col=TURQ),
 dict(k='red', c=4, d=.1, box=(900, 555, 1810, 625), text="The e-power is never 0", s=34),
 dict(k='mint', c=4, d=3.6, box=(900, 645, 1810, 715), m=[X_, N_(M + "2 = 0,   "), X_, N_(" = 2,   "), Y_, N_(" = " + MINUS + "e²")], s=36),
 dict(k='m', c=5, d=.2, at=(900, 745), m=[N_("second derivative:  ("), X_, N_(M + "1) e"), V_("x")], s=38),
 dict(k='pill', c=5, d=3.8, box=(900, 820, 1810, 895), m=[N_("at "), X_, N_(" = 2:  e² > 0,  minimum")], s=36),
]
CARDS = [("Q 1", "C1", [[N_("An e-power keeps its power: never take 1 off it.")]]),
         ("Q 1 e, i, j, k", None, [[N_("Watch the minus sign in the power.")]]),
         ("Q 1 h, Q 2 d, f", None, [[N_("Write a root as a power first.")]]),
         ("Q 2", "C7", [[N_("A product or quotient still needs its rule.")]]),
         ("Q 3, 4, 5", None, [[N_("Use e"), V_("0"), N_(" = 1 and e"), V_("ln a"), N_(" = "), I_("a"), N_(".")]]),
         ("Q 5", None, [[N_("Leave the answers in terms of e.")]])]
FLAGS = []
base.MAPROWS = [("e to the power of an inside", "Q 1"), ("Products and quotients", "Q 2"), ("Tangents and turning points", "Q 3, 4, 5")]
NEED = [("The e rule", [N_("d/d"), X_, N_("(e"), V_("x"), N_(") = e"), V_("x")], [N_("gradient = height")]),
        ("With an inside", [N_("e"), V_("f(x)"), N_(": multiply by")], [N_("the inside’s derivative")]),
        ("Products, quotients", [N_("use the product and")], [N_("quotient rules")]),
        ("Useful values", [N_("e"), V_("0"), N_(" = 1")], [N_("e"), V_("ln a"), N_(" = "), I_("a")])]
DRAW = dict(open=open_scene(EX, "Exponential functions", ("The derivative of e", "to the x, and its friends."), ["e to an inside", "Products", "Turning points"]),
            need=need_scene(NEED), idea=sc_idea,
            inside=steps_scene("CONCEPT 1", ("e to the power of an ", "inside"), INSIDE, rout=[(2, 0), (2, 2.4), (3, 0), (4, 0)], tip_=(6, "Atul Sir's expert tip:", "the e-power never changes. Only the number in front of it does.")),
            product=steps_scene("CONCEPT 2", ("Products and quotients ", "with e"), PRODUCT, rout=[(2, 0), (3, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "after the product or quotient rule, take the e-power out as a factor.")),
            turning=steps_scene("CONCEPT 3", ("Tangents and ", "turning points"), TURN, rout=[(2, 0), (3, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "e to the x is never zero, so only the bracket can be zero.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, "Exponential functions"))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 14.1 · Exponential functions\"; chips: e to an inside · Products · Turning points."),
 "need": ("What you need to know", "the four ① cards from the opener: the e rule; with an inside; products and quotients; e^0 = 1 and e^(ln a) = a."),
 "idea": ("A curve whose gradient is its height (animation)", "the graph of y = e^x; a dot slides along it with its tangent; two read-outs show the height and the gradient, always equal; then the pill d/dx(e^x) = e^x."),
 "inside": ("Concept 1: e to the power of an inside (Q 1)", "y = 3e^(x² + 4x): the inside and its derivative in a panel; dy/dx = 3(2x + 4)e^(x² + 4x) = 6(x + 2)e^(x² + 4x); then y = 2e^(1 − 3x) gives −6e^(1 − 3x). Routine chips SPOT, INSIDE, MULTIPLY, TIDY light in turn."),
 "product": ("Concept 2: products and quotients with e (Q 2)", "y = x³e^(2x): u and v named; u dv/dx = x³ × 2e^(2x), plus v du/dx = e^(2x) × 3x²; the pill = x²e^(2x)(2x + 3)."),
 "turning": ("Concept 3: tangents and turning points (Q 3, 4, 5)", "y = (x − 3)e^x drawn; dy/dx = (x − 2)e^x; at x = 0 the tangent y = −2x − 3 is drawn; red box 'e^x is never 0'; x = 2, y = −e², with a flat tangent; second derivative (x − 1)e^x = e² > 0: minimum."),
 "watch": ("Watch out! (caution style)", "six cream cards with amber bars and question tags (C1 on the e-power, C7 on products and quotients); no Question Alert in this exercise."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 14.1 · Exponential functions\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex14.1_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and the coursebook's Worked examples 1 and 2, and is not the Try-one-first warm-up (4e^(3x − 2)), a practice question (49479, 49478) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "3e^(x² + 4x): 3(2x + 4)e^(x² + 4x) = 6(x + 2)e^(x² + 4x). 2e^(1 − 3x): −6e^(1 − 3x). x³e^(2x): x²e^(2x)(2x + 3). (x − 3)e^x: dy/dx = (x − 2)e^x; at x = 0, y = −3, m = −2, tangent y = −2x − 3; turning point (2, −e²), second derivative (x − 1)e^x = e² > 0, minimum.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex14.1_lecture_v1.mp4")
