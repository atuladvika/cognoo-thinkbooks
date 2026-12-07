"""Exercise 12.9 (stationary points): concept-led lecture, built with ../lec12.py. Script written from the same data
(IGCSE_AddMath_Ex12.9_lecture_script.md). Worked examples are outside the exercise, the warm-up (x^3 - 6x^2 + 5), the practice
questions (59561, 49591) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["DIFFERENTIATE", "SOLVE", "POINT", "NATURE"]
EX, TITLE_ = "12.9", "Stationary points"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.9 is about stationary points.", O, 300),
                L("We find where a curve is flat, and decide what kind of point it is.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. A stationary point is where d y by d x is zero. Solve for x, then find y from the curve.", K, 600),
                L("Two. If the second derivative is positive, it is a minimum. If it is negative, a maximum.", K, 600),
                L("Three. The gradient test: look at the sign of d y by d x on each side of the point.", O, 600),
                L("Four. With unknown constants, each fact gives you one equation.", O, 1000)]),
 ("idea", 0.4, [L("At a stationary point, the gradient is zero. The tangent is flat.", K, 500),
                L("At a maximum, the curve climbs, stops, and falls. The gradient goes plus, zero, minus.", O, 900),
                L("At a minimum, it falls, stops, and climbs. Minus, zero, plus.", O, 900),
                L("At a point of inflexion, it stops for a moment, then carries on the same way. Plus, zero, plus.", O, 1100)]),
 ("nature", 0.4, [L("Concept one: find the stationary points, and decide their nature.", O, 500),
                  L("Take y equals two x cubed, minus three x squared, minus twelve x, plus four.", O, 400),
                  L("Differentiate: six x squared, minus six x, minus twelve. That is six, times x plus one, times x minus two.", A, 400),
                  L("Set it to zero. x is minus one, or two. Put each one into the curve: y is eleven, and minus sixteen.", A, 500),
                  L("Now the second derivative: twelve x minus six.", A, 400),
                  L("At x equals minus one, it is minus eighteen. Negative: a maximum. At x equals two, it is eighteen. Positive: a minimum.", K, 700),
                  L("Atul Sir's expert tip: factorise d y by d x, and the x-values drop out.", K, 1100)]),
 ("test", 0.4, [L("Concept two: when the second derivative is zero.", O, 500),
                L("Take y equals x to the four, minus four x cubed.", O, 400),
                L("d y by d x is four x squared, times x minus three. It is zero at x equals zero, and at x equals three.", A, 400),
                L("At x equals three, the second derivative is thirty-six. A minimum, at three, minus twenty-seven.", A, 500),
                L("At x equals zero, the second derivative is zero. It cannot decide.", K, 500),
                L("So check the gradient on each side. At x equals minus one, it is negative. At x equals one, it is negative too.", A, 500),
                L("The same sign on both sides: the curve flattens, then carries on down. A point of inflexion.", K, 600),
                L("And if d y by d x is never zero, like three x squared plus three, the curve has no turning points at all.", O, 700),
                L("Atul Sir's expert tip: when the second derivative is zero, test the gradient just before and just after.", K, 1100)]),
 ("unknown", 0.4, [L("Concept three: unknown constants.", O, 500),
                   L("The curve y equals x cubed, plus a x squared, plus b, has a stationary point at two, minus one.", O, 400),
                   L("Two unknowns need two facts. Fact one: d y by d x is zero at x equals two.", K, 400),
                   L("d y by d x is three x squared, plus two a x. So twelve plus four a is zero, and a is minus three.", A, 500),
                   L("Fact two: the point is on the curve. Eight, minus twelve, plus b, is minus one. So b is three.", A, 500),
                   L("Its nature: the second derivative is six x minus six. At x equals two it is six, so the point is a minimum.", A, 700),
                   L("Atul Sir's expert tip: write one equation for each fact, then solve them.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, two, five and eight: find both coordinates of each point.", O, 700),
                 L("Questions one, two, and four to eight: a positive second derivative means a minimum. Negative means a maximum.", O, 700),
                 L("Questions one and two: if the second derivative is zero, use the gradient on each side.", O, 700),
                 L("Question two, a and c: the square root of x needs x greater than zero.", O, 700),
                 L("Question three: a fraction is zero only when its top is zero.", O, 700),
                 L("Questions four to eight: each fact gives one equation.", O, 800),
                 L("One red flag. Question eight d asks for the smallest gradient. d y by d x is a quadratic, so find its lowest point, as in chapter two.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_, A_, B_ = I_("x"), I_("y"), I_("a"), I_("b")
M = " " + MINUS + " "
DY = [N_("d"), Y_, N_("/d"), X_]
D2_ = [N_("d"), U_("2"), Y_, N_("/d"), X_, U_("2")]
CORAL = (255, 160, 140)

# ---- the big idea: three small graphs, a dot slides along each with its tangent, and the signs fill in ----
PANELS = [("Maximum", lambda x: 1.5 - x * x, lambda x: -2 * x, ["+", "0", MINUS]),
          ("Minimum", lambda x: x * x - 1.5, lambda x: 2 * x, [MINUS, "0", "+"]),
          ("Point of inflexion", lambda x: x ** 3 / 2.2, lambda x: 3 * x * x / 2.2, ["+", "0", "+"])]
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("Where the curve is "), BT("flat")])
    for k_, (name, f, df, sg) in enumerate(PANELS):
        t0 = c[1 + k_][0]; u = appear(t, t0 - .1)
        if u <= 0: continue
        x0 = 110 + k_ * 580; fl = layer(); d = ImageDraw.Draw(fl)
        rrect(d, (x0, 210, x0 + 540, 900), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((x0 + 270, 260), name, font=F("Bold", 40), fill=TURQ, anchor="mm")
        A = Axes(x0 + 270, 520, 115, 70, (-2, 2), (-2, 2.5), step=1); A.draw(fl, 1)
        A.curve(fl, f, -1.8, 1.8, ease((t - t0) / 1.0))
        s = ease((t - t0 - .9) / 3.0)
        if s > 0:
            xa = -1.5 + 3.0 * s
            if s > .5: seg(A, fl, 0, f(0), 0, .8, col=WHITE, w=4)
            seg(A, fl, xa, f(xa), df(xa), .55); A.dot(fl, xa, f(xa), 1)
            for i, ch in enumerate(sg):
                if s >= (0.15, 0.5, 0.85)[i]:
                    col = TURQ if ch == "+" else (CORAL if ch == MINUS else WHITE)
                    d2 = ImageDraw.Draw(fl); d2.text((x0 + 120 + 150 * i, 780), ch, font=F("Bold", 64), fill=col, anchor="mm")
            d2 = ImageDraw.Draw(fl); mtext(d2, x0 + 150, 840, [N_("sign of d"), Y_, N_("/d"), X_], 28, DIM)
        comp(fr, fl, u)
    u = appear(t, c[0][0] + .3)
    if u > 0 and t < c[1][0] - .2:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (560, 470, 1360, 560), fill=TURQ + (255,), r=45)
        mtext(d, 640, 488, DY + [N_(" = 0:  the tangent is flat")], 42, INK); comp(fr, lay, u * (1 - appear(t, c[1][0] - .5, .3)))

f1 = lambda x: 2 * x ** 3 - 3 * x * x - 12 * x + 4
NATURE = [
 dict(k='graph', c=1, ax=(425, 472, 110, 18, (-2.5, 3.2), (-20, 14), 5), ticks=[(-1, 0, MINUS + "1"), (2, 0, "2"), (0, -10, MINUS + "10")],
      curves=[(f1, -2.4, 3.1, 1, .3, None)], dots=[(-1, 11, 3, .8, "(" + MINUS + "1, 11)", "u"), (2, -16, 3, 1.6, "(2, " + MINUS + "16)", "d")],
      segs=[(-1, 11, 0, .7, 3, .8), (2, -16, 0, .7, 3, 1.6)]),
 dict(k='m', c=1, d=.2, at=(900, 220), m=[Y_, N_(" = 2"), X_, U_("3"), N_(M + "3"), X_, U_("2"), N_(M + "12"), X_, N_(" + 4")], s=44),
 dict(k='m', c=2, d=.2, at=(900, 310), m=DY + [N_(" = 6"), X_, U_("2"), N_(M + "6"), X_, N_(M + "12")], s=42),
 dict(k='m', c=2, d=2.4, at=(1110, 380), m=[N_("= 6("), X_, N_(" + 1)("), X_, N_(M + "2)")], s=42, col=TURQ),
 dict(k='m', c=3, d=.2, at=(900, 470), m=[X_, N_(" = " + MINUS + "1  or  "), X_, N_(" = 2")], s=42),
 dict(k='m', c=3, d=2.2, at=(900, 540), m=[Y_, N_(" = 11  or  "), Y_, N_(" = " + MINUS + "16")], s=42),
 dict(k='m', c=4, d=.2, at=(900, 640), m=D2_ + [N_(" = 12"), X_, N_(M + "6")], s=42, col=TURQ),
 dict(k='mint', c=5, d=.1, box=(900, 730, 1810, 805), m=[N_("at "), X_, N_(" = " + MINUS + "1:  " + MINUS + "18 < 0,  maximum")], s=36),
 dict(k='pill', c=5, d=3.0, box=(900, 830, 1810, 905), m=[N_("at "), X_, N_(" = 2:  18 > 0,  minimum")], s=36),
]
f2 = lambda x: x ** 4 - 4 * x ** 3
TEST = [
 dict(k='graph', c=1, ax=(306, 402, 120, 13, (-1.3, 4.1), (-30, 14), 5), ticks=[(3, 0, "3"), (0, -10, MINUS + "10"), (0, -20, MINUS + "20")],
      curves=[(f2, -1.2, 4.08, 1, .3, None)], dots=[(3, -27, 3, .3, "(3, " + MINUS + "27)", "d"), (0, 0, 4, .3, None, "u")],
      segs=[(3, -27, 0, .7, 3, .3), (0, 0, 0, .7, 4, .3), (-1, f2(-1), -16, .25, 5, .5), (1, f2(1), -8, .3, 5, 2.6)]),
 dict(k='m', c=1, d=.2, at=(900, 215), m=[Y_, N_(" = "), X_, U_("4"), N_(M + "4"), X_, U_("3")], s=42),
 dict(k='m', c=2, d=.2, at=(900, 285), m=DY + [N_(" = 4"), X_, U_("2"), N_("("), X_, N_(M + "3)")], s=40),
 dict(k='m', c=3, d=.2, at=(900, 355), m=D2_ + [N_(" = 12"), X_, U_("2"), N_(M + "24"), X_], s=40, col=TURQ),
 dict(k='mint', c=3, d=1.8, box=(900, 425, 1810, 495), m=[N_("at "), X_, N_(" = 3:  36 > 0,  minimum")], s=34),
 dict(k='red', c=4, d=.1, box=(900, 515, 1810, 585), text="at x = 0: zero, the test cannot decide", s=32),
 dict(k='panel', c=5, d=0, box=(900, 605, 1810, 760)),
 dict(k='m', c=5, d=.1, at=(930, 622), m=[X_], s=36, col=TURQ), dict(k='m', c=5, d=.1, at=(930, 690), m=DY, s=34, col=TURQ),
] + [dict(k='m', c=5, d=.3, at=(1180 + 170 * i, 622), m=[N_(v)], s=36) for i, v in enumerate([MINUS + "1", "0", "1"])] \
  + [dict(k='m', c=5, d=.6 + (0, .9, 2.2)[i], at=(1190 + 170 * i, 688), m=[N_(v)], s=40) for i, v in enumerate([MINUS, "0", MINUS])] + [
 dict(k='pill', c=6, d=.1, box=(900, 780, 1810, 850), m=[N_("same sign:  point of inflexion")], s=34),
 dict(k='m', c=7, d=.2, at=(900, 878), m=[N_("3"), X_, U_("2"), N_(" + 3 is never 0:  no turning points")], s=34, col=DIM),
]
f3 = lambda x: x ** 3 - 3 * x * x + 3
UNKNOWN = [
 dict(k='graph', c=1, ax=(306, 560, 130, 50, (-1.2, 3.2), (-4, 6), 1), ticks=[(2, 0, "2"), (0, 3, "3")],
      curves=[(f3, -1.1, 3.15, 5, .5, None)], dots=[(2, -1, 1, .3, "(2, " + MINUS + "1)", "d")], segs=[(2, -1, 0, .7, 2, .3)]),
 dict(k='m', c=1, d=.2, at=(900, 215), m=[Y_, N_(" = "), X_, U_("3"), N_(" + "), A_, X_, U_("2"), N_(" + "), B_], s=44),
 dict(k='mint', c=2, d=.1, box=(900, 295, 1810, 365), m=[N_("Fact 1:  d"), Y_, N_("/d"), X_, N_(" = 0 at "), X_, N_(" = 2")], s=34),
 dict(k='m', c=3, d=.2, at=(900, 390), m=DY + [N_(" = 3"), X_, U_("2"), N_(" + 2"), A_, X_], s=40),
 dict(k='m', c=3, d=2.6, at=(900, 455), m=[N_("12 + 4"), A_, N_(" = 0,  so  "), A_, N_(" = " + MINUS + "3")], s=40, col=TURQ),
 dict(k='mint', c=4, d=.1, box=(900, 540, 1810, 610), m=[N_("Fact 2:  (2, " + MINUS + "1) is on the curve")], s=34),
 dict(k='m', c=4, d=2.0, at=(900, 635), m=[N_("8" + M + "12 + "), B_, N_(" = " + MINUS + "1,  so  "), B_, N_(" = 3")], s=40, col=TURQ),
 dict(k='m', c=5, d=.2, at=(900, 725), m=D2_ + [N_(" = 6"), X_, N_(M + "6")], s=40),
 dict(k='pill', c=5, d=2.8, box=(900, 805, 1810, 880), m=[N_("at "), X_, N_(" = 2:  6 > 0,  minimum")], s=36),
]
CARDS = [("Q 1, 2, 5, 8", None, [[N_("Find both coordinates of each point.")]]),
         ("Q 1, 2, 4 to 8", "C12", [D2_ + [N_(" > 0: minimum.")], D2_ + [N_(" < 0: maximum.")]]),
         ("Q 1, 2", None, [D2_ + [N_(" = 0: use the gradient on each side.")]]),
         ("Q 2 a, c", None, [[N_("Square roots: keep only positive "), X_, N_(".")]]),
         ("Q 3", None, [[N_("No turning points: d"), Y_, N_("/d"), X_, N_(" is never 0.")]]),
         ("Q 4 to 8", None, [[N_("Each fact gives one equation.")]])]
FLAGS = [("Q 8 d", [[N_("The smallest gradient: d"), Y_, N_("/d"), X_, N_(" is a quadratic,")], [N_("so find its lowest point (Chapter 2).")]])]
base.MAPROWS = [("Nature of a point", "Q 1, 2"), ("When the test gives zero", "Q 1, 2, 3"), ("Unknown constants", "Q 4 to 8")]
NEED = [("Stationary point", DY + [N_(" = 0")], [N_("solve for "), X_, N_(", then find "), Y_]),
        ("Second derivative test", D2_ + [N_(" > 0: minimum")], D2_ + [N_(" < 0: maximum")]),
        ("Gradient test", [N_(MINUS + " 0 +  minimum,  + 0 " + MINUS + "  maximum")], [N_("same sign: inflexion")]),
        ("Unknowns", DY + [N_(" = 0 at the point")], [N_("and the point is on the curve")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Stationary points:", "where the curve is flat."), ["Nature", "Gradient test", "Unknowns"]),
            need=need_scene(NEED), idea=sc_idea,
            nature=steps_scene("CONCEPT 1", ("Maximum or ", "minimum?"), NATURE, rout=[(2, 0), (3, 0), (3, 2.2), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "factorise dy/dx, and the x-values drop out.")),
            test=steps_scene("CONCEPT 2", ("When the second derivative is ", "zero"), TEST, rout=[(2, 0), (2, 2), (3, .5), (5, 0)], tip_=(8, "Atul Sir's expert tip:", "if the second derivative is zero, test the gradient just before and just after.")),
            unknown=steps_scene("CONCEPT 3", ("Unknown ", "constants"), UNKNOWN, rout=[(3, 0), (3, 2.6), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "write one equation for each fact, then solve them.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.9 · Stationary points\"; chips: Nature · Gradient test · Unknowns."),
 "need": ("What you need to know", "the four ① cards from the opener: dy/dx = 0; the second derivative test; the gradient test; unknowns."),
 "idea": ("Where the curve is flat (animation)", "three small graphs (maximum, minimum, point of inflexion); a dot slides along each with its tangent, the flat tangent stays, and the signs of dy/dx fill in: + 0 −, − 0 +, + 0 +."),
 "nature": ("Concept 1: maximum or minimum (Q 1, 2)", "y = 2x³ − 3x² − 12x + 4 drawn with flat tangents at (−1, 11) and (2, −16); dy/dx = 6(x + 1)(x − 2); d²y/dx² = 12x − 6: −18 (maximum) and 18 (minimum). Routine chips DIFFERENTIATE, SOLVE, POINT, NATURE light in turn."),
 "test": ("Concept 2: when the second derivative is zero (Q 1 to 3)", "y = x⁴ − 4x³: dy/dx = 4x²(x − 3); minimum at (3, −27); at (0, 0) the second derivative is 0 (red box); a sign table for x = −1, 0, 1 fills in: − 0 −, and short tangents at x = ±1 slope down: point of inflexion. Then 3x² + 3 is never 0: no turning points."),
 "unknown": ("Concept 3: unknown constants (Q 4 to 8)", "y = x³ + ax² + b with a stationary point at (2, −1): Fact 1 gives a = −3, Fact 2 gives b = 3; the curve is then drawn; d²y/dx² = 6 > 0, minimum."),
 "watch": ("Watch out! (caution style) and the Question Alert", "six cream cards with amber bars and question tags (caution C12 on the second derivative test); then the red-flag card for Q 8 d, worded as in the guide."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.9 · Stationary points\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.9_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise, and is not the Try-one-first warm-up (x³ − 6x² + 5), a practice question (59561, 49591) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS] +
                 ["Red flag, Question Alert · Q 8 d · The smallest gradient: dy/dx is a quadratic, so find its lowest point (Chapter 2)."],
                 base.MAPROWS, "2x³ − 3x² − 12x + 4: dy/dx = 6(x + 1)(x − 2); (−1, 11) max (d²y/dx² = −18), (2, −16) min (18). x⁴ − 4x³: dy/dx = 4x²(x − 3); (3, −27) min (36); (0, 0): d²y/dx² = 0, dy/dx = −16 at x = −1 and −8 at x = 1, inflexion. 3x² + 3 > 0. x³ + ax² + b, stationary at (2, −1): a = −3, b = 3; d²y/dx² = 6 > 0, min.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.9_lecture_v1.mp4")
