"""Exercise 12.5 (tangents and normals): concept-led lecture, built with ../lec12.py. Script written from the same data
(IGCSE_AddMath_Ex12.5_lecture_script.md). Worked examples are outside the exercise, the warm-up (x^2 - 3x at x = 4), the practice
questions (49669, 59564, 49567) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["POINT", "GRADIENT", "LINE", "TIDY"]
EX, TITLE_ = "12.5", "Tangents and normals"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.5 is about straight lines that touch a curve.", O, 300),
                L("We find the tangent, and the normal at right angles to it.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The tangent: y minus y one equals m, times x minus x one, where m is d y by d x at the point.", K, 600),
                L("Two. The normal is at right angles to the tangent. Its gradient is minus one over m.", K, 600),
                L("Three. To find the point, put x one into the curve to get y one.", O, 600),
                L("Four. Parallel lines have equal gradients. To find where two lines meet, solve them together.", O, 1000)]),
 ("idea", 0.4, [L("A tangent just touches the curve, and has the same gradient as the curve there.", K, 500),
                L("The normal goes through the same point, at right angles to the tangent.", O, 500),
                L("Watch them move together along the curve.", O, 2500),
                L("Their gradients always multiply to minus one.", K, 1000)]),
 ("point", 0.4, [L("Concept one: the tangent and the normal at a point.", O, 500),
                 L("Take y equals two x squared, minus five x, plus one, at x equals three.", O, 400),
                 L("First, the point. Put three into the curve: y is four.", A, 400),
                 L("Next, the gradient. d y by d x is four x minus five, which is seven.", A, 400),
                 L("The tangent: y minus four equals seven, times x minus three. So y equals seven x minus seventeen.", A, 600),
                 L("The normal has gradient minus one seventh.", K, 400),
                 L("y minus four equals minus one seventh, times x minus three. Tidy it: x plus seven y equals thirty-one.", A, 700),
                 L("Atul Sir's expert tip: point, gradient, line. In that order.", K, 1100)]),
 ("lines", 0.4, [L("Concept two: parallel lines, axes and areas.", O, 500),
                 L("Which tangent to y equals x squared minus four x plus one is parallel to y equals two x plus three?", Q, 1500),
                 L("Parallel lines have equal gradients, so d y by d x equals two.", K, 300),
                 L("Two x minus four is two, so x is three, and y is minus two.", A, 400),
                 L("The tangent is y equals two x minus eight.", A, 500),
                 L("Where does it meet the axes? On the x-axis, y is zero. On the y-axis, x is zero.", O, 400),
                 L("So it meets them at four, zero, and zero, minus eight.", A, 400),
                 L("The triangle with the origin has area one half, times four, times eight: sixteen.", A, 700),
                 L("Atul Sir's expert tip: draw a quick sketch, and mark every point you find.", K, 1100)]),
 ("flat", 0.4, [L("Concept three: when the gradient is zero.", O, 500),
                L("Take y equals x minus two, squared, plus one, at the point two, one.", O, 400),
                L("The gradient there is zero, so the tangent is the flat line y equals one.", A, 500),
                L("Minus one over zero has no value. The normal is the vertical line x equals two.", K, 700),
                L("Atul Sir's expert tip: a flat tangent always has a vertical normal.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to five: y one comes from the curve, not from d y by d x.", O, 700),
                 L("Questions two to five, and eight to thirteen: the normal's gradient is minus one over m.", O, 700),
                 L("Question nine: a gradient of zero gives a vertical normal.", O, 700),
                 L("Questions four, five, twelve and thirteen: on the y-axis x is zero, on the x-axis y is zero.", O, 700),
                 L("Questions six, nine and ten: where two lines meet, solve them together.", O, 700),
                 L("Questions seven and eight: parallel lines have equal gradients.", O, 800),
                 L("Two red flags. Question nine: at P the gradient is zero, so the normal is a vertical line.", K, 700),
                 L("Question eleven: the first lines say Q is nine, one, but that point is not on this curve. Part b uses one, minus one, which is.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_ = I_("x"), I_("y")
M = " " + MINUS + " "
g0 = lambda x: 0.3 * x * x
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("Tangent and normal: "), BT("at right angles")])
    A = Axes(560, 860, 120, 60, (-3.6, 3.6), (-1, 10), step=1); fl = layer()
    A.draw(fl, appear(t, .1, .6)); A.curve(fl, g0, -3.5, 3.5, ease((t - .2) / 1.2))
    s = ease((t - c[2][0]) / max(1, c[2][1] + 2.0)); xa = 1.5 - 4.0 * s if t > c[2][0] else 1.5
    ya, m = g0(xa), 0.6 * xa
    if t > c[0][0] + .3:
        seg(A, fl, xa, ya, m, 2.2, a=appear(t, c[0][0] + .3))
    if t > c[1][0] + .2:
        u = appear(t, c[1][0] + .2)
        if abs(m) > .05: A.curve(fl, lambda x: ya - (x - xa) / m, xa - 2.5, xa + 2.5, 1, col=(255, 160, 140), w=5, alpha=u)
        else:
            l2 = layer(); ImageDraw.Draw(l2).line((*A.P(xa, -1), *A.P(xa, 10)), fill=(255, 160, 140, 255), width=5); comp(fl, l2, u)
    A.dot(fl, xa, ya, appear(t, c[0][0]))
    comp(fr, fl, 1)
    lay = layer(); d = ImageDraw.Draw(lay)
    if t > c[0][0] + .3:
        rrect(d, (1150, 260, 1810, 350), fill=CARD + (240,), outline=TURQ + (255,), w=3); mtext(d, 1180, 278, [N_("tangent gradient  "), I_("m"), N_(f" = {m:.2f}".replace("-", MINUS))], 38, TURQ)
    if t > c[1][0] + .2:
        rrect(d, (1150, 380, 1810, 470), fill=CARD + (240,), outline=(255, 160, 140) + (255,), w=3)
        nv = "–" if abs(m) < .05 else f"{-1 / m:.2f}".replace("-", MINUS)
        mtext(d, 1180, 398, [N_("normal gradient  " + MINUS + "1/"), I_("m"), N_(" = " + nv)], 38, (255, 160, 140))
    comp(fr, lay, 1)
    u = appear(t, c[3][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1150, 520, 1810, 610), fill=TURQ + (255,), r=45)
        mtext(d, 1190, 535, [I_("m"), N_(" × (" + MINUS + "1/"), I_("m"), N_(") = " + MINUS + "1")], 42, INK); comp(fr, lay, u)

f1 = lambda x: 2 * x * x - 5 * x + 1
POINT = [
 dict(k='graph', c=1, ax=(210, 790, 95, 38, (-.5, 6.5), (-2, 14), 2), ticks=[(3, 0, "3"), (0, 4, "4")],
      curves=[(f1, .3, 3.9, 1, .3, None)], dots=[(3, 4, 2, .3, "(3, 4)", "l")], segs=[(3, 4, 7, 1.4, 4, .3)],
      ),
 dict(k='m', c=1, d=.2, at=(900, 220), m=[Y_, N_(" = 2"), X_, U_("2"), N_(M + "5"), X_, N_(" + 1,  "), X_, N_(" = 3")], s=42),
 dict(k='m', c=2, d=.3, at=(900, 310), m=[N_("point:  "), Y_, N_(" = 18" + M + "15 + 1 = 4")], s=40),
 dict(k='m', c=3, d=.3, at=(900, 390), m=[N_("gradient:  4"), X_, N_(M + "5 = 7")], s=40, col=TURQ),
 dict(k='m', c=4, d=.3, at=(900, 480), m=[N_("tangent:  "), Y_, N_(M + "4 = 7("), X_, N_(M + "3)")], s=40),
 dict(k='pill', c=4, d=3.0, box=(900, 550, 1500, 620), m=[Y_, N_(" = 7"), X_, N_(M + "17")], s=38),
 dict(k='m', c=5, at=(900, 660), m=[N_("normal gradient:  " + MINUS + "1/7")], s=40, col=(255, 160, 140)),
 dict(k='m', c=6, d=.3, at=(900, 740), m=[Y_, N_(M + "4 = " + MINUS + "1/7("), X_, N_(M + "3)")], s=40),
 dict(k='pill', c=6, d=3.5, box=(900, 820, 1500, 890), m=[X_, N_(" + 7"), Y_, N_(" = 31")], s=38),
 dict(k='graph', c=6, d=.5, ax=(210, 790, 95, 38, (-.5, 6.5), (-2, 14), 2), curves=[(lambda x: 4 - (x - 3) / 7, 0, 6.3, 6, .5, (255, 160, 140))]),
]
f2 = lambda x: x * x - 4 * x + 1
LINES = [
 dict(k='graph', c=1, ax=(230, 455, 110, 45, (-1, 5.5), (-9, 5), 1), ticks=[(4, 0, "4"), (3, 0, "3"), (0, -8, MINUS + "8"), (0, -2, MINUS + "2")],
      curves=[(f2, -.6, 4.6, 1, .3, None), (lambda x: 2 * x + 3, -1, .9, 1, 1.5, (110, 130, 150))],
      dots=[(3, -2, 3, .6, "(3, " + MINUS + "2)", "r"), (4, 0, 6, 0, "(4, 0)", "u"), (0, -8, 6, .6, "(0, " + MINUS + "8)", "r")],
      segs=[(3, -2, 2, 3.2, 4, .2)], shade=[(lambda x: 2 * x - 8, 0, 4, 7, 0)]),
 dict(k='m', c=1, d=.3, at=(900, 220), m=[Y_, N_(" = "), X_, U_("2"), N_(M + "4"), X_, N_(" + 1")], s=42),
 dict(k='m', c=1, d=1.5, at=(900, 290), m=[N_("parallel to  "), Y_, N_(" = 2"), X_, N_(" + 3")], s=36, col=DIM),
 dict(k='m', c=2, d=.3, at=(900, 370), m=[N_("2"), X_, N_(M + "4 = 2,   "), X_, N_(" = 3,   "), Y_, N_(" = " + MINUS + "2")], s=40, col=TURQ),
 dict(k='pill', c=4, box=(900, 450, 1500, 520), m=[Y_, N_(" = 2"), X_, N_(M + "8")], s=38),
 dict(k='mint', c=5, box=(900, 560, 1810, 630), m=[X_, N_("-axis: "), Y_, N_(" = 0.   "), Y_, N_("-axis: "), X_, N_(" = 0.")], s=36),
 dict(k='m', c=6, d=.3, at=(900, 670), m=[N_("(4, 0)  and  (0, " + MINUS + "8)")], s=40),
 dict(k='m', c=7, d=.3, at=(900, 760), m=[N_("area = ½ × 4 × 8 = 16")], s=44, col=TURQ),
]
f3 = lambda x: (x - 2) ** 2 + 1
FLAT = [
 dict(k='graph', c=1, ax=(380, 820, 140, 70, (-.5, 4.5), (-.5, 8), 1), ticks=[(2, 0, "2"), (0, 1, "1")],
      curves=[(f3, -.3, 4.3, 1, .3, None)], dots=[(2, 1, 1, 1.0, "(2, 1)", "r")], segs=[(2, 1, 0, 2.2, 2, .3)], vlines=[(2, -.5, 8, 3, .4)]),
 dict(k='m', c=1, d=.2, at=(1100, 250), m=[Y_, N_(" = ("), X_, N_(M + "2)"), U_("2"), N_(" + 1")], s=46),
 dict(k='m', c=2, d=.3, at=(1100, 350), m=[N_("gradient 0:  tangent  "), Y_, N_(" = 1")], s=42, col=TURQ),
 dict(k='red', c=3, box=(1100, 440, 1800, 520), text="−1/0 has no value"),
 dict(k='pill', c=3, d=1.8, box=(1100, 560, 1700, 640), m=[N_("normal:  "), X_, N_(" = 2")], s=40),
]
CARDS = [("Q 1 to 5", None, [[N_("The point's "), Y_, N_(" comes from the curve, not from d"), Y_, N_("/d"), X_, N_(".")]]),
         ("Q 2 to 5, 8 to 13", "C9", [[N_("The normal's gradient is " + MINUS + "1/"), I_("m"), N_(".")]]),
         ("Q 9", None, [[N_("Gradient 0: the normal is a vertical line.")]]),
         ("Q 4, 5, 12, 13", None, [[Y_, N_("-axis: "), X_, N_(" = 0.  "), X_, N_("-axis: "), Y_, N_(" = 0.")]]),
         ("Q 6, 9, 10", None, [[N_("Where two lines meet: solve them together.")]]),
         ("Q 7, 8", None, [[N_("Parallel lines have equal gradients.")]])]
FLAGS = [("Q 9", [[N_("At P the gradient is 0, so " + MINUS + "1/"), I_("m"), N_(" cannot be")], [N_("used: the normal is a vertical line.")]]),
         ("Q 11", [[N_("The first lines say Q(9, 1), which is not on")], [N_("this curve. Part b uses Q(1, " + MINUS + "1), which is.")]])]
base.MAPROWS = [("Tangent and normal at a point", "Q 1–5, 8, 11"), ("Parallel lines, axes, areas", "Q 6, 7, 10, 12, 13"), ("Gradient 0: vertical normal", "Q 9")]
NEED = [("The tangent", [N_("through ("), I_("a"), N_(", "), I_("b"), N_("):  "), Y_, N_(M), I_("b"), N_(" = "), I_("m"), N_("("), X_, N_(M), I_("a"), N_(")")], [I_("m"), N_(" = d"), Y_, N_("/d"), X_, N_(" at the point")]),
        ("The normal", [N_("at right angles to the tangent")], [N_("gradient " + MINUS + "1/"), I_("m")]),
        ("The point", [N_("put the "), X_, N_("-value into the curve")], [N_("to get its "), Y_, N_("-value")]),
        ("Lines", [N_("parallel: equal gradients")], [N_("meet: solve them together")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Straight lines that touch a curve,", "and the lines at right angles to them."), ["Tangent", "Normal", "Lines and areas"]),
            need=need_scene(NEED), idea=sc_idea,
            point=steps_scene("CONCEPT 1", ("Tangent and normal ", "at a point"), POINT, rout=[(2, 0), (3, 0), (4, 0), (6, 2)], tip_=(7, "Atul Sir's expert tip:", "point, gradient, line. In that order.")),
            lines=steps_scene("CONCEPT 2", ("Parallel lines, axes ", "and areas"), LINES, tip_=(8, "Atul Sir's expert tip:", "draw a quick sketch, and mark every point you find.")),
            flat=steps_scene("CONCEPT 3", ("When the gradient ", "is zero"), FLAT, tip_=(4, "Atul Sir's expert tip:", "a flat tangent always has a vertical normal.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.5 · Tangents and normals\"; chips: Tangent · Normal · Lines and areas."),
 "need": ("What you need to know", "the four ① cards from the opener: the tangent's equation; the normal's gradient −1/m; finding y₁ from the curve; parallel lines and where lines meet."),
 "idea": ("Tangent and normal at right angles (animation)", "a curve with a point gliding along it; the turquoise tangent and the coral normal turn with it, while two cards show m and −1/m; a pill: m × (−1/m) = −1."),
 "point": ("Concept 1: tangent and normal at a point (Q 1 to 5)", "y = 2x² − 5x + 1 at x = 3: the point (3, 4), the gradient 7, the tangent y = 7x − 17 drawn through the point, then the normal x + 7y = 31 drawn at right angles. Routine chips POINT, GRADIENT, LINE, TIDY light in turn."),
 "lines": ("Concept 2: parallel lines, axes and areas (Q 6, 7, 10, 12, 13)", "y = x² − 4x + 1 with the grey line y = 2x − 3 for comparison; dy/dx = 2 gives (3, −2); the tangent y = 2x − 8; its axis points (4, 0) and (0, −8); the triangle with the origin shaded; area 16."),
 "flat": ("Concept 3: gradient zero (Q 9)", "y = (x − 2)² + 1: at (2, 1) the tangent is the flat line y = 1; a red box: −1/0 has no value; the vertical normal x = 2 draws itself."),
 "watch": ("Watch out! (caution style) and the Question Alerts", "six cream cards with amber bars and question tags (caution C9 on the normal's gradient); then two red-flag cards: Q 9 (vertical normal) and Q 11 (the coursebook's Q(9, 1) slip), worded as in the guide."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.5 · Tangents and normals\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.5_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise, and is not the Try-one-first warm-up (x² − 3x at x = 4), a practice question (49669, 59564, 49567) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS] +
                 ["Red flag, Question Alert · Q 9 · At P the gradient is 0, so −1/m cannot be used: the normal is a vertical line.",
                  "Red flag, Question Alert · Q 11 · The first lines say Q(9, 1), but that point is not on this curve. Part b uses Q(1, −1), which is."],
                 base.MAPROWS, "y = 2x² − 5x + 1 at x = 3: y = 4, dy/dx = 7, tangent y = 7x − 17, normal x + 7y = 31. y = x² − 4x + 1: 2x − 4 = 2 at x = 3, y = −2, tangent y = 2x − 8, axis points (4, 0) and (0, −8), area 16. y = (x − 2)² + 1 at (2, 1): gradient 0, tangent y = 1, normal x = 2.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.5_lecture_v1.mp4")
