"""Exercise 15.11 (area of regions bounded by a line and a curve): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked examples 23 and 24, the Class discussion, the warm-up (x^2 and 2x + 3), the
practice questions (3812, 75946, 3813, 71824, 76001) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SKETCH", "MEET", "SUBTRACT", "CHECK"]
EX, TITLE_ = "15.11", "A line and a curve"
TITLE_S = "Area of regions bounded by a line and a curve"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.11 finds the area trapped between a line and a curve.", O, 300),
                L("The rule is simple: top minus bottom.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The area between two graphs is the integral of top minus bottom.", K, 600),
                L("Two. The limits are the meeting points: put the equations equal and solve.", K, 600),
                L("Three. Triangles, rectangles and trapeziums can be found without integrating.", O, 600),
                L("Four. From Exercise 15.10 and Chapter 12: areas under curves, and tangents.", O, 1000)]),
 ("between", 0.4, [L("Concept one: top minus bottom.", O, 500),
                   L("Take the curve y equals four minus x squared, and the line y equals x plus two.", O, 400),
                   L("They meet where four minus x squared equals x plus two. So x is minus two or one.", A, 400),
                   L("Between them, the curve is on top.", K, 400),
                   L("Integrate top minus bottom: two minus x minus x squared, from minus two to one.", A, 400),
                   L("The area is nine halves.", K, 700),
                   L("Atul Sir's expert tip: check one x-value between the limits to see which graph is on top.", K, 1100)]),
 ("combined", 0.4, [L("Concept two: when the top boundary changes.", O, 500),
                    L("Take y equals root x, the line y equals six minus x, and the x-axis.", O, 400),
                    L("They meet where root x equals six minus x. That is x equals four, y equals two.", A, 400),
                    L("From zero to four, the top is the curve. From four to six, it is the line.", K, 400),
                    L("Under the curve: two thirds x to the three halves, from zero to four, which is sixteen thirds.", A, 400),
                    L("Under the line: a triangle, half times two times two, which is two. Total, twenty-two thirds.", A, 700),
                    L("Atul Sir's expert tip: split where the top changes. A triangle needs no integral.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, two, five and six: top minus bottom, between the meeting points.", O, 700),
                 L("Questions five, six and eleven: solve f equals g to find the limits.", O, 700),
                 L("Questions seven and eight: split where the top boundary changes.", O, 700),
                 L("Questions three and nine: a rectangle or a trapezium, minus the area under the curve.", O, 700),
                 L("Questions eight and nine: find the tangent before the area.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
fc = lambda v: 4 - v * v; fl = lambda v: v + 2
BET = [
 dict(k='graph', c=1, d=.2, ax=(1400, 640, 140, 70, (-3, 2.5), (-3.5, 5), 1), ticks=[(-2, 0, MINUS + "2"), (1, 0, "1"), (0, 4, "4")],
      curves=[(fc, -2.6, 2.4, 1, .2, None), (fl, -2.9, 2.4, 1, .8, (245, 200, 90))],
      shade=[(fc, -2, 1, 3, .2, fl)], dots=[(-2, 0, 2, .3, None, "l"), (1, 3, 2, .3, None, "r")]),
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = 4 " + MINUS + " "), X_, U("2"), N_("   and   "), Y_, N_(" = "), X_, N_(" + 2")], s=42),
 dict(k='m', c=2, d=.2, at=(160, 350), m=[N_("4 " + MINUS + " "), X_, U("2"), N_(" = "), X_, N_(" + 2:   "), X_, N_(" = " + MINUS + "2 or 1")], s=42, col=TURQ),
 dict(k='m', c=4, d=.2, at=(160, 470), m=[N_("area = "), INT, LIM(MINUS + "2", "1"), N_(" (2 " + MINUS + " "), X_, N_(M), X_, U("2"), N_(")"), *DX], s=44),
 dict(k='pill', c=5, d=.2, box=(160, 600, 800, 695), m=[N_("area = 9/2")], s=46),
]
fr_ = lambda v: math.sqrt(max(v, 0)); fl2 = lambda v: 6 - v
COM = [
 dict(k='graph', c=1, d=.2, ax=(1060, 760, 105, 105, (-0.4, 6.8), (-0.5, 4), 1), ticks=[(4, 0, "4"), (6, 0, "6"), (0, 2, "2")],
      curves=[(fr_, 0, 6.6, 1, .2, None), (fl2, 1.5, 6.4, 1, .8, (245, 200, 90))],
      shade=[(fr_, 0, 4, 3, .2), (fl2, 4, 6, 3, 1.2)], dots=[(4, 2, 2, .3, "(4, 2)", "u")]),
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = √"), X_, N_(",   "), Y_, N_(" = 6 " + MINUS + " "), X_, N_(",   the "), X_, N_("-axis")], s=40),
 dict(k='m', c=2, d=.2, at=(160, 340), m=[N_("√"), X_, N_(" = 6 " + MINUS + " "), X_, N_(":   "), X_, N_(" = 4,  "), Y_, N_(" = 2")], s=40, col=TURQ),
 dict(k='m', c=4, d=.2, at=(160, 450), m=[INT, LIM("0", "4"), N_(" √"), X_, *DX, N_(" = "), OB, N_("2/3 "), X_, U("3/2"), BR("0", "4"), N_(" = 16/3")], s=40),
 dict(k='m', c=5, d=.2, at=(160, 570), m=[N_("triangle:  ½ × 2 × 2 = 2")], s=40),
 dict(k='pill', c=5, d=2.4, box=(160, 680, 900, 775), m=[N_("area = 16/3 + 2 = 22/3")], s=42),
]
CARDS = [("Q 1, 2, 5, 6", "C12", [[N_("Top minus bottom, between the meeting points.")]]),
         ("Q 5, 6, 11", "C12", [[N_("Solve f("), X_, N_(") = g("), X_, N_(") to find the limits.")]]),
         ("Q 7, 8", None, [[N_("Split where the top boundary changes.")]]),
         ("Q 3, 9", None, [[N_("A rectangle or trapezium, minus the curve.")]]),
         ("Q 8, 9", None, [[N_("Find the tangent before the area.")]])]
FLAGS = []
base.MAPROWS = [("Top minus bottom", "Q 1, 2, 4, 5, 6, 10, 11"), ("When the top changes", "Q 3, 7, 8, 9")]
NEED = [("Between two graphs", [INT, N_(" (top " + MINUS + " bottom) d"), X_], None),
        ("Meeting points", [N_("put the equations equal")], [N_("and solve")]),
        ("Shapes help", [N_("triangles, rectangles,")], [N_("trapeziums")]),
        ("From 15.10, Ch 12", [N_("areas under curves,")], [N_("tangents")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Top minus bottom,", "between the meeting points."), ["Top minus bottom", "When the top changes"]),
            need=need_scene(NEED),
            between=steps_scene("CONCEPT 1", ("Top minus ", "bottom"), BET, rout=[(1, 0), (2, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "test one x-value to see which graph is on top.")),
            combined=steps_scene("CONCEPT 2", ("When the top ", "changes"), COM, rout=[(1, 0), (2, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "split where the top changes; a triangle needs no integral.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.11 · A line and a curve\"; chips: Top minus bottom · When the top changes."),
 "need": ("What you need to know", "the four ① cards: between two graphs; meeting points; shapes help; from 15.10 and Chapter 12."),
 "between": ("Concept 1: top minus bottom (Q 1, 2, 4, 5, 6, 10, 11)", "y = 4 − x² and y = x + 2 drawn, meeting at x = −2 and 1; the region between shaded; ∫(2 − x − x²) dx from −2 to 1 = 9/2."),
 "combined": ("Concept 2: when the top changes (Q 3, 7, 8, 9)", "y = √x, y = 6 − x and the x-axis; meet at (4, 2); area under the curve 16/3 plus triangle 2; total 22/3."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C12 twice)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.11\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.11_lecture_script.md"), EX, TITLE_S,
                 "Every worked example is from outside the exercise, Worked examples 23 and 24 and the Class discussion, and is not the Try-one-first warm-up (x² and 2x + 3), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "4 − x² and x + 2 meet at x = −2, 1: area ∫(2 − x − x²) dx = 9/2. √x, 6 − x and the x-axis: meet at (4, 2); 16/3 + 2 = 22/3.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.11_lecture_v1.mp4")
