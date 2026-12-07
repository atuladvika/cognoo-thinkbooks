"""Exercise 12.6 (small increments and approximations): concept-led lecture, built with ../lec12.py. Script written from the same
data (IGCSE_AddMath_Ex12.6_lecture_script.md). Worked examples are outside the exercise, the coursebook's worked examples, the
warm-up (x^3 - 4x from 3 to 3.02), the practice question (49653) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["DIFFERENTIATE", "START", "MULTIPLY", "STATE"]
EX, TITLE_ = "12.6", "Small increments"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.6 is about small changes.", O, 300),
                L("A tiny change in x makes a tiny change in y, and the gradient tells us how big it is.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. Delta y is about d y by d x, times delta x, when delta x is small.", K, 600),
                L("Two. Work out d y by d x at the starting value of x.", K, 600),
                L("Three. If delta x is p, the answer is a number times p.", O, 600),
                L("Four. A negative delta y means y decreases.", O, 1000)]),
 ("idea", 0.4, [L("Why does the gradient give the change?", Q, 1500),
                L("Near a point, the curve and its tangent are almost the same line.", O, 500),
                L("Step along by a small amount, delta x.", O, 500),
                L("The tangent rises by the gradient, times delta x.", K, 500),
                L("The curve rises by almost the same amount. The smaller the step, the closer they are.", O, 1500)]),
 ("approx", 0.4, [L("Concept one: the approximate change.", O, 500),
                  L("Take y equals x cubed plus two x, as x increases from two to two point zero three.", O, 400),
                  L("Differentiate: three x squared plus two.", A, 300),
                  L("Use the starting value, x equals two: d y by d x is fourteen.", K, 400),
                  L("The small change in x is zero point zero three.", A, 300),
                  L("So delta y is about fourteen times zero point zero three: zero point four two.", A, 700),
                  L("Atul Sir's expert tip: the start value for the gradient, then multiply by the step.", K, 1100)]),
 ("terms", 0.4, [L("Concept two: changes in terms of p, and the sign.", O, 500),
                 L("Take y equals twelve over x, as x increases from four to four plus p.", O, 400),
                 L("Rewrite it as twelve x to the minus one. d y by d x is minus twelve over x squared.", A, 400),
                 L("At x equals four, that is minus three quarters.", A, 400),
                 L("So delta y is about minus three quarters p. The minus sign means y decreases.", K, 600),
                 L("Formulas work the same way. A sphere's surface area is four pi r squared.", O, 400),
                 L("As r goes from three to three plus p, the change is about twenty-four pi p.", A, 700),
                 L("Atul Sir's expert tip: check the sign, and say increase or decrease.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to eight: use d y by d x at the starting value of x.", O, 700),
                 L("Questions one and two: delta x is the change, not the new value.", O, 700),
                 L("Questions two, three, six, seven and eight: rewrite as powers first.", O, 700),
                 L("Questions four, five and six: use the chain or the product rule. Do not expand.", O, 700),
                 L("Questions three and eight: a negative answer is a decrease.", O, 1000)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_, P_ = I_("x"), I_("y"), I_("p")
M = " " + MINUS + " "
DL = ("δ", "s")
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("Small step, "), BT("small change")])
    f = lambda x: x * x / 2; x0 = 2
    A = Axes(330, 880, 230, 90, (-.3, 3.6), (-.5, 7), step=1); fl = layer()
    A.draw(fl, appear(t, .1, .6)); A.curve(fl, f, 0, 3.5, ease((t - .2) / 1.2))
    A.dot(fl, x0, f(x0), appear(t, c[1][0]))
    if t > c[1][0] + .3: seg(A, fl, x0, f(x0), 2, 1.5, a=appear(t, c[1][0] + .3))
    if t > c[2][0]:
        dx = 1.2 if t < c[4][0] + 1 else 1.2 - .9 * ease((t - c[4][0] - 1) / 3)
        l2 = layer(); d = ImageDraw.Draw(l2); X0, Y0 = A.P(x0, f(x0)); X1, _ = A.P(x0 + dx, 0)
        d.line((X0, Y0, X1, Y0), fill=WHITE + (255,), width=3)
        if t > c[3][0]: _, Yt = A.P(0, f(x0) + 2 * dx); d.line((X1 + 10, Y0, X1 + 10, Yt), fill=TURQ + (255,), width=7)
        if t > c[4][0]: _, Yc = A.P(0, f(x0 + dx)); d.line((X1 - 4, Y0, X1 - 4, Yc), fill=WHITE + (255,), width=5)
        comp(fl, l2, appear(t, c[2][0]))
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 1150, 300, [DL, X_, N_(f" = {dx:.2f}")], 44)
        if t > c[3][0]: mtext(d, 1150, 400, [N_("tangent rise = 2 × "), DL, X_, N_(f" = {2 * dx:.2f}")], 44, TURQ)
        if t > c[4][0]: mtext(d, 1150, 500, [N_("curve rise "), DL, Y_, N_(f" = {f(x0 + dx) - f(x0):.2f}")], 44)
        comp(fl, lay, 1)
    comp(fr, fl, 1)
    u = appear(t, c[4][0] + 3.5)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1100, 640, 1800, 730), fill=TURQ + (255,), r=45)
        mtext(d, 1150, 655, [DL, Y_, N_(" "), ("≈", "s"), N_(" d"), Y_, N_("/d"), X_, N_(" × "), DL, X_], 44, INK); comp(fr, lay, u)

f1 = lambda x: x ** 3 + 2 * x
APPROX = [
 dict(k='m', c=1, at=(150, 220), m=[Y_, N_(" = "), X_, U_("3"), N_(" + 2"), X_, N_(",   "), X_, N_(" from 2 to 2.03")], s=50),
 dict(k='m', c=2, d=.2, at=(150, 350), m=DYDX + [N_(" = 3"), X_, U_("2"), N_(" + 2")], s=46),
 dict(k='m', c=3, d=.3, at=(150, 450), m=[N_("at "), X_, N_(" = 2:   3(4) + 2 = 14")], s=46, col=TURQ),
 dict(k='m', c=4, d=.2, at=(150, 550), m=[DL, X_, N_(" = 0.03")], s=46),
 dict(k='m', c=5, d=.2, at=(150, 650), m=[DL, Y_, N_(" "), ("≈", "s"), N_(" 14 × 0.03")], s=46),
 dict(k='pill', c=5, d=2.6, box=(150, 760, 650, 840), m=[DL, Y_, N_(" "), ("≈", "s"), N_(" 0.42")], s=44),
 dict(k='graph', c=1, d=.5, ax=(1150, 860, 220, 18, (-.2, 2.8), (-1, 30), 5), ticks=[(2, 0, "2"), (0, 12, "12")],
      curves=[(f1, 0, 2.6, 1, .6, None)], dots=[(2, 12, 3, .3, "(2, 12)", "l")], segs=[(2, 12, 14, .6, 3, .6)]),
]
f2 = lambda x: 12 / x
TERMS = [
 dict(k='f', c=1, at=(150, 230), s=50, pre=[Y_, N_(" = ")], top=[N_("12")], bot=[X_], post=[N_(",   "), X_, N_(" from 4 to 4 + "), P_]),
 dict(k='m', c=2, d=.2, at=(150, 360), m=[Y_, N_(" = 12"), X_, U_(MINUS + "1"), N_(",   d"), Y_, N_("/d"), X_, N_(" = " + MINUS + "12/"), X_, U_("2")], s=44),
 dict(k='m', c=3, d=.2, at=(150, 460), m=[N_("at "), X_, N_(" = 4:   " + MINUS + "12/16 = " + MINUS + "¾")], s=44, col=TURQ),
 dict(k='pill', c=4, d=.3, box=(150, 560, 800, 640), m=[DL, Y_, N_(" "), ("≈", "s"), N_(" " + MINUS + "¾"), P_, N_(":  a decrease")], s=40),
 dict(k='graph', c=1, d=.5, ax=(1150, 640, 90, 40, (-.2, 7), (-.5, 9), 1), ticks=[(4, 0, "4"), (0, 3, "3")],
      curves=[(f2, 1.4, 6.8, 1, .6, None)], dots=[(4, 3, 3, .3, "(4, 3)", "u")], segs=[(4, 3, -.75, 1.5, 3, .6)]),
 dict(k='m', c=5, d=.3, at=(150, 720), m=[I_("S"), N_(" = 4π"), I_("r"), U_("2"), N_(",   d"), I_("S"), N_("/d"), I_("r"), N_(" = 8π"), I_("r")], s=44),
 dict(k='m', c=6, d=.3, at=(150, 820), m=[I_("r"), N_(" from 3 to 3 + "), P_, N_(":   "), DL, I_("S"), N_(" "), ("≈", "s"), N_(" 24π"), P_], s=44, col=TURQ),
]
CARDS = [("Q 1 to 8", "C10", [[N_("Use d"), Y_, N_("/d"), X_, N_(" at the starting value of "), X_, N_(".")]]),
         ("Q 1, 2", None, [[DL, X_, N_(" is the change, not the new value.")]]),
         ("Q 2, 3, 6, 7, 8", "C1", [[N_("Rewrite as powers first.")]]),
         ("Q 4, 5, 6", "C6", [[N_("Brackets: chain or product rule. Do not expand.")]]),
         ("Q 3, 8", None, [[N_("A negative "), DL, Y_, N_(" is a decrease.")]])]
base.MAPROWS = [("The approximate change", "Q 1, 2"), ("In terms of p, and the sign", "Q 3 to 6, 8"), ("Formulas: pendulum, cuboid", "Q 7, 8")]
NEED = [("Small change", [DL, Y_, N_(" "), ("≈", "s"), N_(" d"), Y_, N_("/d"), X_, N_(" × "), DL, X_], [N_("when "), DL, X_, N_(" is small")]),
        ("Where", [N_("d"), Y_, N_("/d"), X_, N_(" at the starting value")], None),
        ("In terms of p", [DL, X_, N_(" = "), P_], [DL, Y_, N_(" "), ("≈", "s"), N_(" (a number) × "), P_]),
        ("The sign", [N_("negative "), DL, Y_, N_(": a decrease")], None)]
DRAW = dict(open=open_scene(EX, "Small increments", ("A tiny change in x,", "and the change it makes in y."), ["The approximate change", "In terms of p", "The sign"]),
            need=need_scene(NEED), idea=sc_idea,
            approx=steps_scene("CONCEPT 1", ("The approximate ", "change"), APPROX, rout=[(2, 0), (3, 0), (5, 0), None], tip_=(6, "Atul Sir's expert tip:", "the start value for the gradient, then multiply by the step.")),
            terms=steps_scene("CONCEPT 2", ("In terms of p, ", "and the sign"), TERMS, rout=[(2, 0), (3, 0), (4, 0), (4, 1.5)], tip_=(7, "Atul Sir's expert tip:", "check the sign, and say increase or decrease.")),
            watch=watch_scene(EX, CARDS), turn=base.sc_turn, end=end_scene(EX, "Small increments"))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.6 · Small increments\"; chips: The approximate change · In terms of p · The sign."),
 "need": ("What you need to know", "the four ① cards from the opener: δy ≈ dy/dx × δx; the starting value; δx = p; the sign."),
 "idea": ("Small step, small change (animation)", "y = x²/2 with its tangent at (2, 2). A step δx is drawn; a turquoise bar shows the tangent's rise 2δx and a white bar the curve's rise δy; as δx shrinks from 1.2 to 0.3 the two bars become almost equal. A pill: δy ≈ dy/dx × δx."),
 "approx": ("Concept 1: the approximate change (Q 1, 2)", "y = x³ + 2x from 2 to 2.03: dy/dx = 3x² + 2, 14 at the start, δx = 0.03, δy ≈ 0.42; a small graph with the tangent at (2, 12). Routine chips DIFFERENTIATE, START, MULTIPLY light in turn."),
 "terms": ("Concept 2: in terms of p, and the sign (Q 3 to 8)", "y = 12/x from 4 to 4 + p: dy/dx = −12/x², −3/4 at the start, δy ≈ −¾p, a decrease (the falling tangent on the graph). Then S = 4πr² from 3 to 3 + p: δS ≈ 24πp."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars, question tags and caution IDs (C10, C1, C6). Exercise 12.6 has no Question Alert."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.6 · Small increments\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.6_lecture_script.md"), EX, "Small increments",
                 "Every worked example is from outside the exercise and the coursebook's worked examples, and is not the Try-one-first warm-up (x³ − 4x from 3 to 3.02), the practice question (49653) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "y = x³ + 2x, x from 2 to 2.03: dy/dx = 14, δy ≈ 0.42 (true change 0.4234). y = 12/x, x from 4 to 4 + p: dy/dx = −3/4, δy ≈ −0.75p. S = 4πr², r from 3 to 3 + p: dS/dr = 24π, δS ≈ 24πp. Animation: y = x²/2 at x = 2, gradient 2.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.6_lecture_v1.mp4")
