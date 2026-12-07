"""Exercise 15.10 (area under a curve): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked examples 19 to 22, the warm-up (3x^2 - 12x), the practice questions
(3810, 71717, 71718, 71755, 71714, 71751, 76009, 71757) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SKETCH", "SPLIT", "INTEGRATE", "ADD"]
EX, TITLE_ = "15.10", "Area under a curve"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.10 shows what a definite integral really measures.", O, 300),
                L("It is the area between a curve and the x-axis.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. For y greater than or equal to zero, the area from a to b is the integral of y d x.", K, 600),
                L("Two. Below the x-axis, the integral is negative. The area is its size.", K, 600),
                L("Three. Split at every root, and work out each part on its own.", O, 600),
                L("Four. Sketch first: roots and shape tell you which parts are below the axis.", O, 1000)]),
 ("under", 0.4, [L("Concept one: area under a curve.", O, 500),
                 L("Here is y equals x squared plus one, from zero to two.", O, 400),
                 L("The shaded area is the integral from zero to two of x squared plus one.", K, 400),
                 L("Integrate: x cubed over three, plus x.", A, 400),
                 L("Top: eight thirds plus two, which is fourteen thirds. Bottom: zero.", A, 400),
                 L("So the area is fourteen thirds square units.", K, 700),
                 L("Atul Sir's expert tip: the limits are where the region starts and stops along the x-axis.", K, 1100)]),
 ("below", 0.4, [L("Concept two: below the x-axis.", O, 500),
                 L("Now y equals x squared minus two x minus three. Its roots are minus one and three.", O, 400),
                 L("Between the roots, the curve is below the axis.", K, 400),
                 L("The integral from minus one to three comes out as minus thirty-two thirds.", A, 400),
                 L("An area cannot be negative. So the area is thirty-two thirds.", K, 700),
                 L("Atul Sir's expert tip: a negative integral means the region is below the axis. Take its size.", K, 1100)]),
 ("split", 0.4, [L("Concept three: split at the roots.", O, 500),
                 L("Take y equals x times x minus one, times x minus two, from zero to two.", O, 400),
                 L("From zero to one, the curve is above the axis. From one to two, it is below.", K, 400),
                 L("The integral from zero to two is zero! The two parts cancel. That cannot be the area.", Q, 600),
                 L("Split: from zero to one gives a quarter. From one to two gives minus a quarter.", A, 400),
                 L("Add the sizes: a quarter plus a quarter, so the area is a half.", K, 700),
                 L("Atul Sir's expert tip: never integrate across a root. Split, then add the sizes.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question two a and b, three and four: below the axis, take the modulus.", O, 700),
                 L("Questions three and four: split at each root. Never integrate across one.", O, 700),
                 L("Question four: sketch first. Find the roots and the shape.", O, 700),
                 L("Question one e and f, two b and ten: radians and exact values.", O, 700),
                 L("Questions six b and eight: an unknown limit gives an equation to solve.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
f1 = lambda v: v * v + 1
UND = [
 dict(k='graph', c=1, d=.2, ax=(1180, 820, 230, 55, (-0.6, 2.4), (-1, 10), 2), ticks=[(1, 0, "1"), (2, 0, "2"), (0, 5, "5")],
      curves=[(f1, -0.5, 2.35, 1, .2, None)], shade=[(f1, 0, 2, 2, .2)], vlines=[(2, 0, 5, 2, .2)]),
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = "), X_, U("2"), N_(" + 1,   from 0 to 2")], s=44),
 dict(k='m', c=2, d=.2, at=(160, 360), m=[N_("area = "), INT, LIM("0", "2"), N_(" ("), X_, U("2"), N_(" + 1)"), *DX], s=46, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 480), m=[N_("= "), OB, X_, U("3"), N_("/3 + "), X_, BR("0", "2")], s=46),
 dict(k='m', c=4, d=.2, at=(160, 600), m=[N_("= (8/3 + 2) " + MINUS + " 0")], s=46),
 dict(k='pill', c=5, d=.2, box=(160, 710, 900, 805), m=[N_("area = 14/3")], s=46),
]
f2 = lambda v: v * v - 2 * v - 3
BEL = [
 dict(k='graph', c=1, d=.2, ax=(1250, 520, 120, 55, (-1.8, 4.0), (-4.5, 5), 2), ticks=[(-1, 0, MINUS + "1"), (3, 0, "3"), (0, -4, MINUS + "4")],
      curves=[(f2, -1.7, 3.9, 1, .2, None)], shade=[(f2, -1, 3, 2, .2)]),
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = "), X_, U("2"), N_(M + "2"), X_, N_(M + "3 = ("), X_, N_(" + 1)("), X_, N_(M + "3)")], s=42),
 dict(k='red', c=2, d=.1, box=(160, 340, 900, 420), text="Below the axis between the roots", s=32),
 dict(k='m', c=3, d=.2, at=(160, 490), m=[INT, LIM(MINUS + "1", "3"), N_(" "), I_("y"), *DX, N_(" = " + MINUS + "32/3")], s=46, col=TURQ),
 dict(k='pill', c=4, d=.2, box=(160, 620, 900, 715), m=[N_("area = 32/3")], s=46),
]
f3 = lambda v: v * (v - 1) * (v - 2)
SPL = [
 dict(k='graph', c=1, d=.2, ax=(1180, 560, 260, 230, (-0.4, 2.4), (-1, 1), 1), ticks=[(1, 0, "1"), (2, 0, "2")],
      curves=[(f3, -0.3, 2.35, 1, .2, None)], shade=[(f3, 0, 1, 2, .2), (f3, 1, 2, 2, 1.2)]),
 dict(k='m', c=1, d=.2, at=(160, 250), m=[Y_, N_(" = "), X_, N_("("), X_, N_(M + "1)("), X_, N_(M + "2),   from 0 to 2")], s=42),
 dict(k='red', c=3, d=.1, box=(160, 340, 900, 420), text="∫ from 0 to 2 = 0: the parts cancel", s=32),
 dict(k='m', c=4, d=.2, at=(160, 490), m=[INT, LIM("0", "1"), N_(" "), I_("y"), *DX, N_(" = 1/4,     "), INT, LIM("1", "2"), N_(" "), I_("y"), *DX, N_(" = " + MINUS + "1/4")], s=42, col=TURQ),
 dict(k='pill', c=5, d=.2, box=(160, 620, 1000, 715), m=[N_("area = 1/4 + 1/4 = 1/2")], s=44),
]
CARDS = [("Q 2 a–b, 3, 4", "C11", [[N_("Below the axis, take the modulus.")]]),
         ("Q 3, 4", "C11", [[N_("Split at each root; never integrate across one.")]]),
         ("Q 4", None, [[N_("Sketch first: find the roots and the shape.")]]),
         ("Q 1 e–f, 2 b, 10", None, [[N_("Radians, and exact values.")]]),
         ("Q 6 b, 8", None, [[N_("An unknown limit gives an equation to solve.")]])]
FLAGS = []
base.MAPROWS = [("Area under a curve", "Q 1, 2 c–d, 5, 6"), ("Below the x-axis", "Q 2 a–b"), ("Split at the roots", "Q 3, 4"), ("Part a, then the area", "Q 7–10")]
NEED = [("Area under a curve", [N_("area = "), INT, LIM(I_("a")[0], I_("b")[0]), N_(" "), Y_, *DX], [Y_, N_(" ≥ 0")]),
        ("Below the axis", [N_("the integral is negative:")], [N_("take its size")]),
        ("Split at the roots", [N_("one integral per part,")], [N_("then add")]),
        ("Sketch first", [N_("roots and shape")], None)]
DRAW = dict(open=open_scene(EX, TITLE_, ("What a definite integral", "really measures."), ["Under the curve", "Below the axis", "Split"]),
            need=need_scene(NEED),
            under=steps_scene("CONCEPT 1", ("Area under a ", "curve"), UND, rout=[(1, 0), (2, 0), (3, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "the limits are where the region starts and stops.")),
            below=steps_scene("CONCEPT 2", ("Below the ", "x-axis"), BEL, rout=[(1, 0), (2, 0), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "a negative integral means below the axis: take its size.")),
            split=steps_scene("CONCEPT 3", ("Split at the ", "roots"), SPL, rout=[(1, 0), (2, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "never integrate across a root: split, then add.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.10 · Area under a curve\"; chips: Under the curve · Below the axis · Split."),
 "need": ("What you need to know", "the four ① cards: area = ∫y dx; below the axis; split at roots; sketch first."),
 "under": ("Concept 1: area under a curve (Q 1, 2 c–d, 5, 6)", "y = x² + 1 drawn and shaded from 0 to 2; [x³/3 + x] from 0 to 2; area 14/3. Routine chips SKETCH, SPLIT, INTEGRATE, ADD."),
 "below": ("Concept 2: below the x-axis (Q 2 a–b)", "y = x² − 2x − 3 = (x + 1)(x − 3) drawn, region between the roots shaded below the axis; integral −32/3; area 32/3."),
 "split": ("Concept 3: split at the roots (Q 3, 4)", "y = x(x − 1)(x − 2) from 0 to 2; red box '∫ from 0 to 2 = 0'; parts 1/4 and −1/4; area 1/2."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C11 twice)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.10 · Area under a curve\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.10_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked examples 19 to 22, and is not the Try-one-first warm-up (3x² − 12x), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "Area under x² + 1 from 0 to 2: 14/3. ∫ from −1 to 3 of (x² − 2x − 3) dx = −32/3, area 32/3. x(x − 1)(x − 2): ∫₀¹ = 1/4, ∫₁² = −1/4, area 1/2.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.10_lecture_v1.mp4")
