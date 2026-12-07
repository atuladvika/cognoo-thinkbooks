"""Exercise 15.2 (indefinite integrals): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked example 4, the warm-up ((x^3 + 4)/(x sqrt x)), the practice questions
(XII-M-integration-Q2, Q3, Q6 to Q10) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["TIDY", "POWERS", "INTEGRATE", "ADD c"]
EX, TITLE_ = "15.2", "Indefinite integrals"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.2 gives integration its own symbol, the long S.", O, 300),
                L("We learn to read it, and to tidy any expression before we integrate.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The integral of x to the n is x to the n plus one, over n plus one, plus c.", K, 600),
                L("Two. A constant in front can come outside the integral sign.", O, 600),
                L("Three. A sum or a difference is integrated one term at a time.", O, 600),
                L("Four. Expand brackets and divide each term first, using the index laws.", K, 1000)]),
 ("notation", 0.4, [L("Concept one: the notation.", O, 500),
                    L("This long S means: integrate. The d x at the end says we integrate with respect to x.", K, 500),
                    L("Take the integral of six x squared, minus four x, plus one, d x.", O, 400),
                    L("Integrate term by term. Six x squared gives two x cubed.", A, 400),
                    L("Minus four x gives minus two x squared. And one gives x.", A, 400),
                    L("So the answer is two x cubed, minus two x squared, plus x, plus c.", A, 700),
                    L("Atul Sir's expert tip: the integral sign and the d x travel together. When the integral is done, both disappear.", K, 1100)]),
 ("expand", 0.4, [L("Concept two: expand the brackets first.", O, 500),
                  L("Take the integral of x plus three, times two x minus one.", O, 400),
                  L("Multiply out: two x squared, plus five x, minus three.", A, 400),
                  L("Now integrate: two thirds x cubed, plus five halves x squared, minus three x, plus c.", A, 700),
                  L("Atul Sir's expert tip: never integrate each bracket on its own. Open the brackets, then integrate.", K, 1100)]),
 ("divide", 0.4, [L("Concept three: divide each term first.", O, 500),
                  L("Take the integral of two x cubed plus one, all over x squared.", O, 400),
                  L("Divide each term on top by x squared: two x, plus x to the minus two.", A, 400),
                  L("Integrate: x squared, and x to the minus one over minus one.", A, 400),
                  L("So the answer is x squared, minus one over x, plus c.", A, 700),
                  L("Atul Sir's expert tip: a single fraction becomes separate terms. Split it before you start.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one c, d and f: a negative power still goes up by one.", O, 700),
                 L("Question two: expand first. You cannot integrate each bracket on its own.", O, 700),
                 L("Question three: divide every term on top by the bottom.", O, 700),
                 L("Questions one f, three e and f: add the powers when you multiply.", O, 700),
                 L("And in every question, write plus c.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
NOT = [
 dict(k='mint', c=1, d=.2, box=(160, 235, 1810, 330), m=[INT, N_("  f("), X_, N_(")"), N_(" d"), X_, N_("     means: integrate f("), X_, N_(") with respect to "), X_], s=40),
 dict(k='m', c=2, d=.2, at=(160, 410), m=[INT, N_(" (6"), X_, U("2"), N_(M + "4"), X_, N_(" + 1)"), *DX], s=50),
 dict(k='m', c=3, d=.2, at=(160, 520), m=[N_("6"), X_, U("2"), S_("  →  "), N_("2"), X_, U("3")], s=46, col=TURQ),
 dict(k='m', c=4, d=.2, at=(700, 520), m=[N_(MINUS + "4"), X_, S_("  →  "), N_(MINUS + "2"), X_, U("2"), N_(",     1"), S_("  →  "), X_], s=46, col=TURQ),
 dict(k='pill', c=5, d=.3, box=(160, 650, 1300, 745), m=[N_("= 2"), X_, U("3"), N_(M + "2"), X_, U("2"), N_(" + "), X_, N_(" + "), I_("c")], s=46),
]
EXP = [
 dict(k='m', c=1, d=.2, at=(160, 270), m=[INT, N_(" ("), X_, N_(" + 3)(2"), X_, N_(M + "1)"), *DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 400), m=[N_("= "), INT, N_(" (2"), X_, U("2"), N_(" + 5"), X_, N_(M + "3)"), *DX], s=50, col=TURQ),
 dict(k='pill', c=3, d=.3, box=(160, 540, 1500, 635), m=[N_("= 2/3 "), X_, U("3"), N_(" + 5/2 "), X_, U("2"), N_(M + "3"), X_, N_(" + "), I_("c")], s=46),
]
DIV = [
 dict(k='f', c=1, d=.2, at=(160, 290), pre=[INT, N_("  ")], top=[N_("2"), X_, U("3"), N_(" + 1")], bot=[X_, U("2")], post=[*DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 420), m=[N_("= "), INT, N_(" (2"), X_, N_(" + "), X_, U(MINUS + "2"), N_(")"), *DX], s=50, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 530), m=[X_, U("2"), N_("   and   "), X_, U(MINUS + "1"), N_(" ÷ (" + MINUS + "1)")], s=46),
 dict(k='pill', c=4, d=.3, box=(160, 650, 1100, 745), m=[N_("= "), X_, U("2"), N_(M + "1/"), X_, N_(" + "), I_("c")], s=46),
]
CARDS = [("Q 1 c, d, f", "C1", [[N_("A negative power still goes up by 1.")]]),
         ("Q 2", "C2", [[N_("Expand first: not each bracket on its own.")]]),
         ("Q 3", "C2", [[N_("Divide every term on top by the bottom.")]]),
         ("Q 1 f, 3 e, f", None, [[N_("Add the powers when you multiply.")]]),
         ("Q 1–3", None, [[N_("Write + "), I_("c"), N_(" every time.")]])]
FLAGS = []
base.MAPROWS = [("The notation and the power rule", "Q 1"), ("Expand the brackets first", "Q 2"), ("Divide each term first", "Q 3")]
NEED = [("The notation", [INT, N_(" "), X_, U("n"), N_(" d"), X_, N_(" = "), X_, U("n + 1"), N_(" ÷ (n + 1) + "), I_("c")], [N_("for n ≠ " + MINUS + "1")]),
        ("Constants come out", [INT, N_(" "), I_("k"), N_("f d"), X_, N_(" = "), I_("k "), INT, N_(" f d"), X_], None),
        ("Term by term", [N_("a sum or a difference:")], [N_("one term at a time")]),
        ("Simplify first", [N_("expand and divide,")], [N_("using the index laws")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("The integral sign,", "and tidying first."), ["The notation", "Expand first", "Divide first"]),
            need=need_scene(NEED),
            notation=steps_scene("CONCEPT 1", ("The integral ", "sign"), NOT, rout=[(2, 0), (2, 1), (3, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "the integral sign and the dx travel together.")),
            expand=steps_scene("CONCEPT 2", ("Expand the brackets ", "first"), EXP, rout=[(2, 0), (2, 1.5), (3, 0), (3, 2)], tip_=(4, "Atul Sir's expert tip:", "open the brackets, then integrate.")),
            divide=steps_scene("CONCEPT 3", ("Divide each term ", "first"), DIV, rout=[(2, 0), (2, 1.5), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "a single fraction becomes separate terms.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's cut-out; \"Exercise 15.2 · Indefinite integrals\"; chips: The notation · Expand first · Divide first."),
 "need": ("What you need to know", "the four ① cards: the notation and power rule; constants come out; term by term; simplify first."),
 "notation": ("Concept 1: the integral sign (Q 1)", "a mint box explains ∫ f(x) dx; ∫(6x² − 4x + 1) dx integrated term by term with arrows; pill 2x³ − 2x² + x + c. Routine chips TIDY, POWERS, INTEGRATE, ADD c."),
 "expand": ("Concept 2: expand first (Q 2)", "∫(x + 3)(2x − 1) dx becomes ∫(2x² + 5x − 3) dx; pill (2/3)x³ + (5/2)x² − 3x + c."),
 "divide": ("Concept 3: divide first (Q 3)", "∫(2x³ + 1)/x² dx becomes ∫(2x + x⁻²) dx; pill x² − 1/x + c."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars and question tags (C1, C2 as in the Chapter Summary); no Question Alert."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.2 · Indefinite integrals\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.2_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked example 4, and is not the Try-one-first warm-up, a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "∫(6x² − 4x + 1) dx = 2x³ − 2x² + x + c. ∫(x + 3)(2x − 1) dx = (2/3)x³ + (5/2)x² − 3x + c. ∫(2x³ + 1)/x² dx = x² − 1/x + c.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.2_lecture_v1.mp4")
