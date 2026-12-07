"""Exercise 14.4 (further applications of differentiation): concept-led lecture, built with ../lec14.py (on ../lec12.py).
Script written from the same data (IGCSE_AddMath_Ex14.4_lecture_script.md). Worked examples are outside the exercise, the
coursebook's Worked examples 9 to 13, the warm-up (tangent to 2 sin x + e^x at x = 0), the practice question (49483) and the
opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec14 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["DIFFERENTIATE", "SUBSTITUTE", "SOLVE", "CHECK"]
EX, TITLE_ = "14.4", "Further applications of differentiation"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 14.4 brings the whole chapter together.", O, 300),
                L("Tangents, small changes and stationary points, now with e, ln and trig.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. All the rules: e to the x, ln x, sin, cos and tan, with the chain, product and quotient rules.", O, 600),
                L("Two. The normal's gradient is minus one over m.", K, 600),
                L("Three. A small change in y is about d y by d x, times the small change in x.", K, 600),
                L("Four. At a stationary point, d y by d x is zero. The second derivative gives its nature.", O, 1000)]),
 ("idea", 0.4, [L("Every question in this exercise starts the same way: find d y by d x.", K, 600),
                L("Put in a point, and you get a tangent or a normal.", O, 700),
                L("Multiply by a small change in x, and you get the approximate change in y.", O, 700),
                L("Set it equal to zero, and you find the stationary points.", O, 1100)]),
 ("stat", 0.4, [L("Concept one: stationary points with e, ln and trig.", O, 500),
                L("Take y equals x minus two ln x, for x greater than zero.", O, 400),
                L("d y by d x is one minus two over x. Set it to zero, and x is two.", A, 400),
                L("Then y is two minus two ln two.", A, 400),
                L("The second derivative is two over x squared, which is positive. So this point is a minimum.", A, 500),
                L("And check the range: ln x needs x greater than zero, and x equals two is fine.", K, 700),
                L("Atul Sir's expert tip: an e-power is never zero, and ln needs x greater than zero. Check both before you solve.", K, 1100)]),
 ("small", 0.4, [L("Concept two: small changes.", O, 500),
                 L("y equals four ln of, three x minus one. Find the approximate change in y, as x goes from one to one plus p.", O, 400),
                 L("d y by d x is twelve, over three x minus one.", A, 400),
                 L("At the starting value, x equals one, that is twelve over two: six.", A, 400),
                 L("So delta y is about six times p. Six p.", A, 700),
                 L("Atul Sir's expert tip: always use the gradient at the starting value of x.", K, 1100)]),
 ("normal", 0.4, [L("Concept three: tangents and normals.", O, 500),
                  L("Take y equals two plus ln of, x plus one, at the point where x is zero.", O, 400),
                  L("At x equals zero, ln one is zero, so y is two.", A, 400),
                  L("d y by d x is one over x plus one. At x equals zero, the gradient is one.", A, 400),
                  L("The normal's gradient is minus one over one: minus one. So the normal is y equals two minus x.", A, 500),
                  L("It meets the x-axis where y is zero: at the point two, zero.", A, 700),
                  L("Atul Sir's expert tip: the normal's gradient is minus one over m. Then use the axes: y is zero on one, x is zero on the other.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to five, and fifteen: the normal's gradient is minus one over m.", O, 700),
                 L("Questions six to ten: use d y by d x at the starting value of x.", O, 700),
                 L("Questions eleven, thirteen and fifteen: an e-power is never zero. Set the other factor equal to zero.", O, 700),
                 L("Question twelve: keep x in the given range.", O, 700),
                 L("Question eleven f and g, and fourteen: ln x needs x greater than zero.", O, 700),
                 L("Questions sixteen and seventeen: theta is in radians. Link the rates with the chain rule.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_, P_ = I_("x"), I_("y"), I_("p")
M = " " + MINUS + " "
DY = [N_("d"), Y_, N_("/d"), X_]

def arrow(d, a, b, col, w=6):
    d.line((*a, *b), fill=col, width=w); ang = math.atan2(b[1] - a[1], b[0] - a[0]); L_ = 26
    p1 = (b[0] - L_ * math.cos(ang - .4), b[1] - L_ * math.sin(ang - .4)); p2 = (b[0] - L_ * math.cos(ang + .4), b[1] - L_ * math.sin(ang + .4))
    d.polygon([b, p1, p2], fill=col)
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("One start, "), BT("three uses")])
    u = appear(t, c[0][0] + .2)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (760, 250, 1160, 360), fill=TURQ + (255,), r=50)
        mtext(d, 850, 275, [N_("find  "), *DY], 50, INK); comp(fr, lay, u)
    boxes = [((150, 640, 650, 880), "tangent or normal", "put in a point"), ((710, 640, 1210, 880), "small change", "× the change in x"),
             ((1270, 640, 1770, 880), "stationary points", "set it equal to 0")]
    for k_, (b, t1_, t2_) in enumerate(boxes):
        v = appear(t, c[1 + k_][0])
        if v <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        arrow(d, (960, 365), ((b[0] + b[2]) / 2, b[1] - 12), TURQ + (255,))
        rrect(d, b, fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text(((b[0] + b[2]) / 2, b[1] + 80), t1_, font=F("Bold", 40), fill=WHITE, anchor="mm")
        d.text(((b[0] + b[2]) / 2, b[1] + 160), t2_, font=F("Medium", 34), fill=TURQ, anchor="mm")
        comp(fr, lay, v)

fS = lambda v: v - 2 * math.log(v)
STAT = [
 dict(k='graph', c=1, d=.3, ax=(170, 850, 110, 150, (-0.1, 6.6), (-0.1, 3.5), 1), ticks=[(2, 0, "2"), (4, 0, "4"), (0, 1, "1"), (0, 2, "2"), (0, 3, "3")],
      curves=[(fS, 0.26, 6.45, 1, .5, None)], dots=[(2, fS(2), 3, .3, "(2, 2 − 2 ln 2)", "d")], segs=[(2, fS(2), 0, .9, 3, .3)]),
 dict(k='m', c=1, d=.2, at=(980, 225), m=[Y_, N_(" = "), X_, N_(M + "2 ln "), X_, N_(",   "), X_, N_(" > 0")], s=42),
 dict(k='f', c=2, d=.2, at=(980, 350), pre=DY + [N_(" = 1" + M)], top=[N_("2")], bot=[X_], post=[N_(" = 0")], s=44),
 dict(k='m', c=2, d=3.0, at=(980, 440), m=[X_, N_(" = 2")], s=44, col=TURQ),
 dict(k='m', c=3, d=.2, at=(980, 520), m=[Y_, N_(" = 2" + M + "2 ln 2")], s=44, col=TURQ),
 dict(k='f', c=4, d=.2, at=(980, 640), pre=[N_("second derivative = ")], top=[N_("2")], bot=[X_, N_("²")], post=[N_(" > 0")], s=40),
 dict(k='pill', c=4, d=3.4, box=(980, 738, 1810, 806), m=[N_("minimum")], s=40),
 dict(k='mint', c=5, d=.1, box=(980, 826, 1810, 898), m=[N_("ln "), X_, N_(" needs "), X_, N_(" > 0:  "), X_, N_(" = 2 is fine")], s=36),
]
fL = lambda v: 4 * math.log(3 * v - 1)
AXL = (200, 644, 260, 48, (-0.1, 2.6), (-4, 8), 2)
SMALL = [
 dict(k='graph', c=1, d=.3, ax=AXL, ticks=[(1, 0, "1"), (2, 0, "2"), (0, 4, "4"), (0, -2, MINUS + "2")],
      curves=[(fL, 0.42, 2.55, 1, .5, None)], dots=[(1, fL(1), 3, .3, None, "l")], segs=[(1, fL(1), 6, .55, 3, .3)]),
 dict(k='m', c=1, d=.2, at=(980, 225), m=[Y_, N_(" = 4 ln(3"), X_, N_(M + "1)")], s=44),
 dict(k='f', c=2, d=.2, at=(980, 350), pre=DY + [N_(" = ")], top=[N_("12")], bot=[N_("3"), X_, N_(M + "1")], s=44),
 dict(k='m', c=3, d=.2, at=(980, 460), m=[N_("at "), X_, N_(" = 1:  12 ÷ 2 = 6")], s=42, col=TURQ),
 dict(k='pill', c=4, d=.3, box=(980, 580, 1810, 670), m=[S_("δ"), Y_, N_(" ≈ 6 × "), P_, N_(" = 6"), P_], s=44),
]
def small_extra(fr, t, D, c):
    v = appear(t, c[4][0] + .2)
    if v <= 0 or t > c[5][0] + 30: return
    A = Axes(*AXL[:6], step=AXL[6]); lay = layer(); d = ImageDraw.Draw(lay); p = 0.38; y1 = fL(1)
    a, b2, cc = A.P(1, y1), A.P(1 + p, y1), A.P(1 + p, y1 + 6 * p)
    d.line((*a, *b2), fill=WHITE, width=5); d.line((*b2, *cc), fill=TURQ, width=6)
    d.text(((a[0] + b2[0]) / 2, a[1] + 14), "p", font=F("BoldItalic", 36), fill=WHITE, anchor="mt")
    d.text((cc[0] + 14, (b2[1] + cc[1]) / 2), "≈ 6p", font=F("BoldItalic", 34), fill=TURQ, anchor="lm")
    comp(fr, lay, v)
def with_extra(sc_, extra):
    def f(fr, t, D, c): sc_(fr, t, D, c); extra(fr, t, D, c)
    return f
fN = lambda v: 2 + math.log(v + 1)
NORM = [
 dict(k='graph', c=1, d=.3, ax=(357, 635, 170, 110, (-1.1, 3.3), (-1, 3.5), 1), ticks=[(1, 0, "1"), (2, 0, "2"), (0, 1, "1"), (0, 2, "2"), (0, 3, "3")],
      curves=[(fN, -0.86, 3.2, 1, .5, None), (lambda v: 2 - v, -0.9, 3.0, 4, 1.5, TURQ)],
      dots=[(0, 2, 2, .3, "(0, 2)", "l"), (2, 0, 5, .3, "(2, 0)", "d")], segs=[(0, 2, 1, .6, 3, .5)]),
 dict(k='m', c=1, d=.2, at=(980, 225), m=[Y_, N_(" = 2 + ln("), X_, N_(" + 1),   "), X_, N_(" = 0")], s=42),
 dict(k='m', c=2, d=.2, at=(980, 320), m=[Y_, N_(" = 2 + ln 1 = 2")], s=42, col=TURQ),
 dict(k='f', c=3, d=.2, at=(980, 440), pre=DY + [N_(" = ")], top=[N_("1")], bot=[X_, N_(" + 1")], post=[N_(" = 1 at "), X_, N_(" = 0")], s=42),
 dict(k='mint', c=4, d=.1, box=(980, 540, 1810, 615), m=[N_("normal gradient " + MINUS + "1:   "), Y_, N_(" = 2" + M), X_], s=36),
 dict(k='pill', c=5, d=.3, box=(980, 660, 1810, 740), m=[Y_, N_(" = 0  gives  (2, 0)")], s=40),
]
CARDS = [("Q 1 to 5, 15", "C10", [[N_("The normal’s gradient is " + MINUS + "1/"), I_("m"), N_(".")]]),
         ("Q 6 to 10", "C11", [[N_("Use "), *DY, N_(" at the starting value of "), X_, N_(".")]]),
         ("Q 11, 13, 15", "C9", [[N_("An e-power is never 0: set the other factor to 0.")]]),
         ("Q 12", "C12", [[N_("Keep "), X_, N_(" in the given range.")]]),
         ("Q 11 f, g, 14", "C12", [[N_("ln "), X_, N_(" needs "), X_, N_(" > 0.")]]),
         ("Q 16, 17", "C5", [[S_("θ"), N_(" is in radians; link the rates with the chain rule.")]])]
FLAGS = []
base.MAPROWS = [("Stationary points", "Q 11 to 15, 17"), ("Small changes and rates", "Q 6 to 10, 16"), ("Tangents and normals", "Q 1 to 5")]
NEED = [("All the rules", [N_("e"), V_("x"), N_(", ln "), X_, N_(", sin, cos, tan")], [N_("chain, product, quotient")]),
        ("Normals", [N_("normal gradient")], [N_("= " + MINUS + "1/"), I_("m")]),
        ("Small changes", [S_("δ"), Y_, N_(" ≈ ("), *DY, N_(") × "), S_("δ"), X_], [N_("at the starting value")]),
        ("Stationary points", [*DY, N_(" = 0")], [N_("second derivative: nature")])]
DRAW = dict(open=open_scene(EX, "Further applications", ("Tangents, small changes", "and turning points, again."), ["Turning points", "Small changes", "Normals"]),
            need=need_scene(NEED), idea=sc_idea,
            stat=steps_scene("CONCEPT 1", ("Stationary points with e, ln and ", "trig"), STAT, rout=[(2, 0), (3, 0), (2, 3.0), (4, 0)], tip_=(6, "Atul Sir's expert tip:", "an e-power is never zero, and ln needs x > 0. Check both before you solve.")),
            small=with_extra(steps_scene("CONCEPT 2", ("Small ", "changes"), SMALL, rout=[(2, 0), (3, 0), (4, 0), (4, 1.5)], tip_=(5, "Atul Sir's expert tip:", "always use the gradient at the starting value of x.")), small_extra),
            normal=steps_scene("CONCEPT 3", ("Tangents and ", "normals"), NORM, rout=[(3, 0), (2, 0), (5, 0), (4, 0)], tip_=(6, "Atul Sir's expert tip:", "the normal's gradient is −1/m. Then y = 0 on the x-axis, x = 0 on the y-axis.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, "Further applications"))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 14.4 · Further applications\"; chips: Turning points · Small changes · Normals."),
 "need": ("What you need to know", "the four ① cards from the opener: all the rules; normals; small changes; stationary points."),
 "idea": ("One start, three uses (animation)", "a turquoise pill 'find dy/dx'; arrows grow from it, one at a time, to three cards: tangent or normal (put in a point), small change (× the change in x), stationary points (set it equal to 0)."),
 "stat": ("Concept 1: stationary points with e, ln and trig (Q 11 to 15, 17)", "y = x − 2 ln x drawn for x > 0, with a flat tangent at its lowest point; dy/dx = 1 − 2/x = 0, x = 2; y = 2 − 2 ln 2; second derivative 2/x² > 0, minimum; mint line 'ln x needs x > 0'. Routine chips DIFFERENTIATE, SUBSTITUTE, SOLVE, CHECK light in turn."),
 "small": ("Concept 2: small changes (Q 6 to 10, 16)", "y = 4 ln(3x − 1) drawn with its tangent at x = 1; dy/dx = 12/(3x − 1) = 6 at x = 1; a small step p along x and the rise ≈ 6p along the tangent are drawn; pill δy ≈ 6p."),
 "normal": ("Concept 3: tangents and normals (Q 1 to 5)", "y = 2 + ln(x + 1) drawn; at (0, 2) the tangent (gradient 1) and then the normal y = 2 − x are drawn; the normal meets the x-axis at (2, 0)."),
 "watch": ("Watch out! (caution style)", "six cream cards with amber bars and question tags (C5, C9, C10, C11, C12 from the Chapter Summary); no Question Alert in this exercise."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 14.4 · Further applications\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex14.4_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and the coursebook's Worked examples 9 to 13, and is not the Try-one-first warm-up (the tangent to 2 sin x + e^x at x = 0), the practice question (49483) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "x − 2 ln x: dy/dx = 1 − 2/x, x = 2, y = 2 − 2 ln 2, second derivative 2/x² = 1/2 > 0, minimum. 4 ln(3x − 1): dy/dx = 12/(3x − 1) = 6 at x = 1, δy ≈ 6p. 2 + ln(x + 1) at x = 0: y = 2, gradient 1, normal y = 2 − x, meets the x-axis at (2, 0).")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex14.4_lecture_v1.mp4")
