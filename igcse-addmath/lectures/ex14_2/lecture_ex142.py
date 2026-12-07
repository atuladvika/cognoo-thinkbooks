"""Exercise 14.2 (derivatives of logarithmic functions): concept-led lecture, built with ../lec14.py (on ../lec12.py).
Script written from the same data (IGCSE_AddMath_Ex14.2_lecture_script.md). Worked examples are outside the exercise, the
coursebook's Worked examples 3 to 6, the warm-up (ln(4x^2 + 1)) and the opener's Watch out! examples. No practice questions."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec14 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["LAWS", "INSIDE", "DIVIDE", "TIDY"]
EX, TITLE_ = "14.2", "Derivatives of logarithmic functions"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 14.2 is about the derivative of ln x.", O, 300),
                L("One short rule, and the laws of logarithms, do almost all the work.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The derivative of ln x is one over x, for x greater than zero.", K, 600),
                L("Two. For ln of an inside, put the inside's derivative over the inside.", K, 600),
                L("Three. The laws of logarithms, from chapter six.", O, 600),
                L("Four. log to another base is ln x, divided by ln of that base.", O, 1000)]),
 ("idea", 0.4, [L("Here is the curve y equals ln x.", O, 500),
                L("Slide a point along it, and watch the gradient of the tangent.", O, 2200),
                L("At x equals one, the gradient is one. At two, it is a half. At four, a quarter.", K, 2000),
                L("The gradient is always one over x. So the derivative of ln x is one over x.", K, 1100)]),
 ("laws", 0.4, [L("Concept one: use the laws of logarithms first.", O, 500),
                L("Take y equals ln of, x plus four all cubed, over two x minus one.", O, 400),
                L("Split it with the laws: three ln of x plus four, minus ln of two x minus one.", K, 400),
                L("Now each piece is simple. Three ln of x plus four gives three over x plus four.", A, 400),
                L("And ln of two x minus one gives two over two x minus one. Keep the minus sign between them.", A, 700),
                L("Atul Sir's expert tip: split the log first. Every piece then follows the same short rule.", K, 1100)]),
 ("inside", 0.4, [L("Concept two: ln of an inside.", O, 500),
                  L("Take y equals ln of, x cubed plus two.", O, 400),
                  L("The inside is x cubed plus two. Its derivative is three x squared.", K, 400),
                  L("So d y by d x is three x squared, over x cubed plus two.", A, 500),
                  L("The same idea works for any base. log to base five of x is ln x over ln five, so its derivative is one over x ln five.", A, 700),
                  L("Atul Sir's expert tip: the inside's derivative goes on top. Never just one over the inside.", K, 1100)]),
 ("product", 0.4, [L("Concept three: products, quotients, and undoing e.", O, 500),
                   L("Take y equals x cubed, times ln x. It is a product.", O, 400),
                   L("x cubed times one over x, plus ln x times three x squared. That is x squared, times one plus three ln x.", A, 600),
                   L("Now, e to the y equals x squared plus nine.", O, 400),
                   L("Take ln of both sides: y equals ln of x squared plus nine. So d y by d x is two x, over x squared plus nine.", A, 700),
                   L("Atul Sir's expert tip: ln undoes e. Take ln of both sides first, then differentiate.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one a, b and h: a number inside ln splits off. Its derivative is zero.", O, 700),
                 L("Questions one and four: powers and roots inside ln come out in front.", O, 700),
                 L("Questions one, two and four: the inside's derivative goes on top.", O, 700),
                 L("Questions two and three: x ln x is a product. Use the product rule.", O, 700),
                 L("Question five: change the base to ln first.", O, 700),
                 L("Questions six and seven: take ln of both sides. ln of e to the y is y.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_ = I_("x"), I_("y")
M = " " + MINUS + " "
DY = [N_("d"), Y_, N_("/d"), X_]

def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("The gradient of ln "), BT("x"), B(" is "), BT("1/x")])
    A = Axes(230, 640, 120, 120, (-0.3, 6.2), (-2.6, 2.2), step=1); fl = layer()
    A.draw(fl, appear(t, c[0][0]), [(1, 0, "1"), (2, 0, "2"), (4, 0, "4"), (0, 1, "1"), (0, -1, MINUS + "1")])
    A.curve(fl, math.log, 0.09, 6.1, ease((t - c[0][0]) / 1.4))
    t1, t2, t3 = c[1][0], c[2][0], c[3][0]
    stops = [1, 2, 4]
    if t < t2: xa = 3.1 + 2.3 * math.sin(2 * math.pi * max(0, t - t1) / 7)
    elif t < t3:
        k = min(2, int((t - t2) / 1.7)); xa = stops[k]
    else: xa = 2
    if t > t1:
        ya = math.log(xa); seg(A, fl, xa, ya, 1 / xa, .9); A.dot(fl, xa, ya, 1)
    comp(fr, fl, 1)
    u = appear(t, t1 + .4)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay)
        rrect(d, (1180, 300, 1810, 400), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1215, 350), f"x  =  {xa:.2f}", font=F("Bold", 40), fill=WHITE, anchor="lm")
        rrect(d, (1180, 430, 1810, 530), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1215, 480), f"gradient  =  {1 / xa:.2f}", font=F("Bold", 40), fill=TURQ, anchor="lm")
        comp(fr, lay, u)
    v = appear(t, t3 + .4)
    if v > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1180, 600, 1810, 690), fill=TURQ + (255,), r=44)
        mtext(d, 1235, 618, [N_("d/d"), X_, N_("(ln "), X_, N_(") = 1/"), X_], 44, INK)
        comp(fr, lay, v)

LAWS = [
 dict(k='f', c=1, d=.2, at=(160, 270), pre=[Y_, N_(" = ln ")], top=[N_("("), X_, N_(" + 4)³")], bot=[N_("2"), X_, N_(M + "1")], s=48),
 dict(k='m', c=2, d=.2, at=(160, 400), m=[Y_, N_(" = 3 ln("), X_, N_(" + 4)" + M + "ln(2"), X_, N_(M + "1)")], s=46, col=TURQ),
 dict(k='panel', c=3, d=0, box=(160, 460, 1810, 630)),
 dict(k='f', c=3, d=.4, at=(200, 525), pre=[N_("3 ln("), X_, N_(" + 4)  gives  ")], top=[N_("3")], bot=[X_, N_(" + 4")], s=42),
 dict(k='panel', c=4, d=0, box=(160, 645, 1810, 815)),
 dict(k='f', c=4, d=.3, at=(200, 710), pre=[N_("ln(2"), X_, N_(M + "1)  gives  ")], top=[N_("2")], bot=[N_("2"), X_, N_(M + "1")], s=42),
 dict(k='f', c=4, d=3.6, at=(160, 870), pre=DY + [N_(" = ")], top=[N_("3")], bot=[X_, N_(" + 4")], post=[N_(M), ], s=42, col=TURQ),
 dict(k='f', c=4, d=3.6, at=(560, 870), pre=[], top=[N_("2")], bot=[N_("2"), X_, N_(M + "1")], s=42, col=TURQ),
]
INSIDE = [
 dict(k='m', c=1, d=.2, at=(160, 260), m=[Y_, N_(" = ln("), X_, N_("³ + 2)")], s=50),
 dict(k='panel', c=2, d=0, box=(160, 350, 1100, 520)),
 dict(k='m', c=2, d=.2, at=(195, 375), m=[N_("inside:  "), X_, N_("³ + 2")], s=40, col=TURQ),
 dict(k='m', c=2, d=2.2, at=(195, 450), m=[N_("its derivative:  3"), X_, N_("²")], s=40, col=TURQ),
 dict(k='f', c=3, d=.3, at=(160, 620), pre=DY + [N_(" = ")], top=[N_("3"), X_, N_("²")], bot=[X_, N_("³ + 2")], s=48),
 dict(k='mint', c=4, d=.1, box=(160, 740, 1810, 830), m=[N_("base 5:  log  "), X_, N_(" = ln "), X_, N_(" ÷ ln 5,   derivative  1 ÷ ("), X_, N_(" ln 5)")], s=38),
]
PROD = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = "), X_, N_("³ ln "), X_], s=48),
 dict(k='f', c=2, d=.2, at=(160, 370), pre=DY + [N_(" = "), X_, N_("³ × ")], top=[N_("1")], bot=[X_], post=[N_(" + ln "), X_, N_(" × 3"), X_, N_("²")], s=44),
 dict(k='m', c=2, d=4.8, at=(160, 465), m=[N_("= "), X_, N_("²(1 + 3 ln "), X_, N_(")")], s=44, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 575), m=[N_("e"), V_("y"), N_(" = "), X_, N_("² + 9")], s=48),
 dict(k='m', c=4, d=.2, at=(160, 665), m=[Y_, N_(" = ln("), X_, N_("² + 9)")], s=44, col=TURQ),
 dict(k='pill', c=4, d=3.6, box=(160, 760, 1100, 850), m=DY + [N_(" = 2"), X_, N_(" ÷ ("), X_, N_("² + 9)")], s=42),
]
CARDS = [("Q 1 a, b, h", None, [[N_("A number inside ln splits off: ln 7"), X_, N_(" = ln 7 + ln "), X_, N_(".")]]),
         ("Q 1, 4", "C3", [[N_("Powers and roots inside ln come out in front.")]]),
         ("Q 1, 2, 4", "C2", [[N_("The inside’s derivative goes on top.")]]),
         ("Q 2, 3", "C7", [[X_, N_(" ln "), X_, N_(" is a product: use the product rule.")]]),
         ("Q 5", None, [[N_("Change the base to ln first.")]]),
         ("Q 6, 7", "C8", [[N_("Take ln of both sides: ln e"), V_("y"), N_(" = "), Y_, N_(".")]])]
FLAGS = []
base.MAPROWS = [("Laws of logarithms first", "Q 1, 4, 5"), ("ln of an inside", "Q 1, 2"), ("Products, quotients, undoing e", "Q 2, 3, 6, 7")]
NEED = [("The ln rule", [N_("d/d"), X_, N_("(ln "), X_, N_(") = 1/"), X_], [N_("for "), X_, N_(" > 0")]),
        ("With an inside", [N_("inside’s derivative")], [N_("over the inside")]),
        ("Laws of logarithms", [N_("ln "), I_("ab"), N_(" = ln "), I_("a"), N_(" + ln "), I_("b")], [N_("ln "), I_("a"), V_("n"), N_(" = "), I_("n"), N_(" ln "), I_("a")]),
        ("Other bases", [N_("log"), N_(" "), X_, N_(" = ln "), X_, N_(" ÷ ln (base)")], [N_("ln (base) is a number")])]
DRAW = dict(open=open_scene(EX, "Logarithmic functions", ("The derivative of ln x,", "with the laws of logarithms."), ["Laws first", "ln of an inside", "Undo e"]),
            need=need_scene(NEED), idea=sc_idea,
            laws=steps_scene("CONCEPT 1", ("Use the laws of logarithms ", "first"), LAWS, rout=[(2, 0), (3, 0), (4, 0), (4, 3.6)], tip_=(5, "Atul Sir's expert tip:", "split the log first. Every piece then follows the same short rule.")),
            inside=steps_scene("CONCEPT 2", ("ln of an ", "inside"), INSIDE, rout=[(2, 0), (2, 2.2), (3, 0), (3, 1.5)], tip_=(5, "Atul Sir's expert tip:", "the inside's derivative goes on top. Never just one over the inside.")),
            product=steps_scene("CONCEPT 3", ("Products, quotients and ", "undoing e"), PROD, rout=[(1, 1), (2, 0), (4, 0), (4, 3.6)], tip_=(5, "Atul Sir's expert tip:", "ln undoes e. Take ln of both sides first, then differentiate.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, "Logarithmic functions"))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 14.2 · Logarithmic functions\"; chips: Laws first · ln of an inside · Undo e."),
 "need": ("What you need to know", "the four ① cards from the opener: the ln rule; with an inside; the laws of logarithms; other bases."),
 "idea": ("The gradient of ln x is 1/x (animation)", "the graph of y = ln x; a dot slides along it with its tangent; read-outs show x and the gradient; the dot stops at x = 1, 2 and 4 (gradients 1, 0.5, 0.25); then the pill d/dx(ln x) = 1/x."),
 "laws": ("Concept 1: use the laws of logarithms first (Q 1, 4, 5)", "y = ln[(x + 4)³/(2x − 1)] split into 3 ln(x + 4) − ln(2x − 1); each piece differentiated in its own panel; dy/dx = 3/(x + 4) − 2/(2x − 1). Routine chips LAWS, INSIDE, DIVIDE, TIDY light in turn."),
 "inside": ("Concept 2: ln of an inside (Q 1, 2)", "y = ln(x³ + 2): the inside and its derivative in a panel; dy/dx = 3x²/(x³ + 2); a mint line: log base 5 of x = ln x ÷ ln 5, derivative 1 ÷ (x ln 5)."),
 "product": ("Concept 3: products, quotients and undoing e (Q 2, 3, 6, 7)", "y = x³ ln x: dy/dx = x³ × 1/x + ln x × 3x² = x²(1 + 3 ln x); then e^y = x² + 9, so y = ln(x² + 9) and dy/dx = 2x ÷ (x² + 9)."),
 "watch": ("Watch out! (caution style)", "six cream cards with amber bars and question tags (C2, C3, C7 and C8 from the Chapter Summary); no Question Alert in this exercise."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 14.2 · Logarithmic functions\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex14.2_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and the coursebook's Worked examples 3 to 6, and is not the Try-one-first warm-up (ln(4x² + 1)) or an example in the opener's Watch out! table. This exercise has no practice questions. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "ln[(x + 4)³/(2x − 1)] = 3 ln(x + 4) − ln(2x − 1): 3/(x + 4) − 2/(2x − 1). ln(x³ + 2): 3x²/(x³ + 2). log₅x: 1/(x ln 5). x³ ln x: x²(1 + 3 ln x). e^y = x² + 9: y = ln(x² + 9), dy/dx = 2x/(x² + 9). Idea: gradient of ln x at 1, 2, 4 is 1, 1/2, 1/4.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex14.2_lecture_v1.mp4")
