"""Exercise 15.3 (integration of (ax + b)^n): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked example 5, the warm-up ((5x - 1)^4), the practice question
(XII-M-Integration-Q23) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SPOT", "RAISE", "DIVIDE", "CHECK"]
EX, TITLE_ = "15.3", "Powers of (ax + b)"
TITLE_S = "Integration of (ax + b) to the n"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.3 is about integrating a bracket, a x plus b, to a power.", O, 300),
                L("We keep the bracket whole, and never expand a big power.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The integral of a x plus b to the n is: the bracket to the n plus one, over a times n plus one, plus c.", K, 600),
                L("Two. We divide by a because the chain rule multiplied by a.", K, 600),
                L("Three. Write roots and fractions as powers of the bracket first.", O, 600),
                L("Four. As in 15.1, a point fixes c.", O, 1000)]),
 ("rule", 0.4, [L("Concept one: keep the bracket whole.", O, 500),
                L("Take the integral of four x minus one, to the power five.", O, 400),
                L("Expanding this would take forever. Instead, raise the power of the bracket by one, to six.", K, 400),
                L("Then divide by a times the new power: four times six, which is twenty-four.", A, 400),
                L("The answer is four x minus one, to the six, over twenty-four, plus c.", A, 500),
                L("Check it: the chain rule gives six times four, over twenty-four, which is one. It works.", A, 700),
                L("Atul Sir's expert tip: differentiate your answer to check it. The a and the new power must cancel.", K, 1100)]),
 ("powers", 0.4, [L("Concept two: fractions and roots become powers of the bracket.", O, 500),
                  L("Take the integral of six over three x plus two, all squared.", O, 400),
                  L("Rewrite it as six times three x plus two, to the power minus two.", A, 400),
                  L("Raise the power to minus one, and divide by three times minus one.", A, 400),
                  L("So we get minus two times the bracket to the minus one: minus two over three x plus two, plus c.", A, 700),
                  L("Atul Sir's expert tip: a negative power goes up towards zero, and a negative divisor changes the sign.", K, 1100)]),
 ("curve", 0.4, [L("Concept three: find the curve.", O, 500),
                 L("A curve has d y by d x equals two x minus one, cubed. It passes through one, two.", O, 400),
                 L("Integrate: two x minus one, to the four, over two times four, which is eight. Plus c.", A, 400),
                 L("At x equals one, the bracket is one. So one eighth plus c equals two.", A, 400),
                 L("c is fifteen eighths.", K, 700),
                 L("Atul Sir's expert tip: put the point in only after you have integrated.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one: divide by a, as well as by the new power.", O, 700),
                 L("Question one d and i, and question four: a negative a gives a negative divisor.", O, 700),
                 L("Question one e to h: write roots and fractions as powers of the bracket.", O, 700),
                 L("Questions two to six: find c with the point, after you integrate.", O, 700),
                 L("Questions five and six: find k first, from the extra fact.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
B4 = [N_("(4"), X_, N_(M + "1)")]
RULE = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[INT, N_(" "), *B4, U("5"), *DX], s=52),
 dict(k='red', c=2, d=.1, box=(160, 345, 1100, 425), text="Do not expand the fifth power", s=34),
 dict(k='m', c=2, d=2.6, at=(160, 480), m=[N_("raise:  "), *B4, U("6")], s=46, col=TURQ),
 dict(k='m', c=3, d=.2, at=(760, 480), m=[N_("divide by  "), I_("a"), N_(" × 6 = 4 × 6 = 24")], s=46, col=TURQ),
 dict(k='f', c=4, d=.2, at=(160, 640), pre=[N_("= ")], top=[*B4, U("6")], bot=[N_("24")], post=[N_(" + "), I_("c")], s=50),
 dict(k='mint', c=5, d=.2, box=(160, 760, 1810, 850), m=[N_("check:  "), N_("d/d"), X_, N_(" gives  6 × 4 ÷ 24 = 1,  so back to "), *B4, U("5")], s=38),
]
POW = [
 dict(k='f', c=1, d=.2, at=(160, 280), pre=[INT, N_("  ")], top=[N_("6")], bot=[N_("(3"), X_, N_(" + 2)"), U("2")], post=[*DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 420), m=[N_("= "), INT, N_(" 6(3"), X_, N_(" + 2)"), U(MINUS + "2"), *DX], s=50, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 530), m=[N_("power " + MINUS + "2 + 1 = " + MINUS + "1,    divide by 3 × (" + MINUS + "1)")], s=44),
 dict(k='f', c=4, d=.3, at=(160, 690), pre=[N_("= " + MINUS)], top=[N_("2")], bot=[N_("3"), X_, N_(" + 2")], post=[N_(" + "), I_("c")], s=50),
]
CUR = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=DY + [N_(" = (2"), X_, N_(M + "1)"), U("3"), N_(",   through (1, 2)")], s=46),
 dict(k='f', c=2, d=.2, at=(160, 410), pre=[Y_, N_(" = ")], top=[N_("(2"), X_, N_(M + "1)"), U("4")], bot=[N_("8")], post=[N_(" + "), I_("c")], s=48),
 dict(k='m', c=3, d=.2, at=(160, 560), m=[N_("at "), X_, N_(" = 1:   1/8 + "), I_("c"), N_(" = 2")], s=46, col=TURQ),
 dict(k='pill', c=4, d=.2, box=(160, 680, 900, 775), m=[I_("c"), N_(" = 15/8")], s=46),
]
CARDS = [("Q 1", "C4", [[N_("Divide by "), I_("a"), N_(" as well as by the new power.")]]),
         ("Q 1 d, i, Q 4", "C5", [[N_("A negative "), I_("a"), N_(" gives a negative divisor.")]]),
         ("Q 1 e–h", "C1", [[N_("Write roots and fractions as powers")], [N_("of the bracket.")]]),
         ("Q 2–6", "C3", [[N_("Find "), I_("c"), N_(" with the point, after integrating.")]]),
         ("Q 5, 6", None, [[N_("Find "), I_("k"), N_(" first, from the extra fact.")]])]
FLAGS = []
base.MAPROWS = [("Keep the bracket whole", "Q 1"), ("Fractions and roots as powers", "Q 1 e–i"), ("Find the curve", "Q 2–6")]
NEED = [("The rule", [N_("("), I_("a"), X_, N_(" + "), I_("b"), N_(")"), U("n"), N_(" gives ( )"), U("n + 1")], [N_("÷ "), I_("a"), N_("(n + 1), then + "), I_("c")]),
        ("Why ÷ a", [N_("the chain rule")], [N_("multiplied by "), I_("a")]),
        ("Powers first", [N_("1/("), I_("a"), X_, N_(" + "), I_("b"), N_(")"), U("3"), N_(" = ( )"), U(MINUS + "3")], None),
        ("From 15.1", [N_("a point fixes "), I_("c")], None)]
DRAW = dict(open=open_scene(EX, TITLE_, ("Keep the bracket whole,", "and divide by a."), ["The rule", "Powers of the bracket", "The curve"]),
            need=need_scene(NEED),
            rule=steps_scene("CONCEPT 1", ("Keep the bracket ", "whole"), RULE, rout=[(1, 0), (2, 2.6), (3, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "differentiate to check: a and the new power cancel.")),
            powers=steps_scene("CONCEPT 2", ("Fractions and roots as ", "powers"), POW, rout=[(2, 0), (3, 0), (3, 1.5), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "a negative divisor changes the sign.")),
            curve=steps_scene("CONCEPT 3", ("Find the ", "curve"), CUR, rout=[(1, 0), (2, 0), (2, 1.5), (3, 0)], tip_=(5, "Atul Sir's expert tip:", "put the point in only after you integrate.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.3 · Powers of (ax + b)\"; chips: The rule · Powers of the bracket · The curve."),
 "need": ("What you need to know", "the four ① cards: the rule; why ÷ a; powers first; a point fixes c."),
 "rule": ("Concept 1: keep the bracket whole (Q 1)", "∫(4x − 1)⁵ dx; red box 'do not expand'; raise to (4x − 1)⁶ and divide by 4 × 6 = 24; check by the chain rule. Routine chips SPOT, RAISE, DIVIDE, CHECK."),
 "powers": ("Concept 2: fractions and roots as powers (Q 1 e–i)", "∫ 6/(3x + 2)² dx = ∫ 6(3x + 2)⁻² dx; power −1, divide by 3 × (−1); result −2/(3x + 2) + c."),
 "curve": ("Concept 3: find the curve (Q 2–6)", "dy/dx = (2x − 1)³ through (1, 2): y = (2x − 1)⁴/8 + c; 1/8 + c = 2; c = 15/8."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars and question tags (C4, C5, C1, C3)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.3\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.3_lecture_script.md"), EX, TITLE_S,
                 "Every worked example is from outside the exercise and Worked example 5, and is not the Try-one-first warm-up ((5x − 1)⁴), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "∫(4x − 1)⁵ dx = (4x − 1)⁶/24 + c. ∫ 6/(3x + 2)² dx = −2/(3x + 2) + c. (2x − 1)³ through (1, 2): y = (2x − 1)⁴/8 + 15/8.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.3_lecture_v1.mp4")
