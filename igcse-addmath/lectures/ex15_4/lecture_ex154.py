"""Exercise 15.4 (integration of exponential functions): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked example 6, the warm-up (6e^(3x - 1)), the practice questions
(XII-M-integration-Q1, Q4) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["TIDY", "SPOT a", "DIVIDE", "ADD c"]
EX, TITLE_ = "15.4", "Exponential functions"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.4 is about integrating e to the x.", O, 300),
                L("Its derivative is itself, so its integral is itself too, plus c.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The integral of e to the x is e to the x, plus c.", K, 600),
                L("Two. The integral of e to the a x plus b, is one over a, times e to the a x plus b, plus c.", K, 600),
                L("Three. Use the index laws to split or join e-powers.", O, 600),
                L("Four. e to the zero is one, and answers stay in terms of e.", O, 1000)]),
 ("rule", 0.4, [L("Concept one: the e rule with a x plus b.", O, 500),
                L("Differentiating e to the four x multiplies by four. So integrating divides by four.", K, 400),
                L("The integral of e to the four x is a quarter e to the four x, plus c.", A, 400),
                L("Now take the integral of six e to the power two minus three x.", O, 400),
                L("Here a is minus three. Six divided by minus three is minus two.", A, 400),
                L("So the answer is minus two e to the power two minus three x, plus c.", A, 700),
                L("Atul Sir's expert tip: the power of e never changes. Only the number in front does.", K, 1100)]),
 ("tidy", 0.4, [L("Concept two: tidy with the index laws first.", O, 500),
                L("Take the integral of e to the three x plus two, all over e to the x.", O, 400),
                L("Divide each term by e to the x: subtract the powers.", A, 400),
                L("That gives e to the two x, plus two e to the minus x.", A, 400),
                L("Integrate: a half e to the two x, minus two e to the minus x, plus c.", A, 700),
                L("Atul Sir's expert tip: dividing by e to the x is the same as multiplying by e to the minus x.", K, 1100)]),
 ("curve", 0.4, [L("Concept three: find the curve.", O, 500),
                 L("A curve has d y by d x equals four e to the two x, minus three. It passes through zero, five.", O, 400),
                 L("Integrate: two e to the two x, minus three x, plus c.", A, 400),
                 L("At x equals zero, e to the zero is one. So two plus c equals five.", A, 400),
                 L("c is three.", K, 700),
                 L("Atul Sir's expert tip: at x equals zero, every e-power becomes one.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one: divide by a. Do not multiply.", O, 700),
                 L("Question one d and h: a negative a gives a negative answer.", O, 700),
                 L("Question two: expand or divide first, using the index laws.", O, 700),
                 L("Question two b and c: a square has three terms.", O, 700),
                 L("Questions four to seven: use e to the zero equals one, when x is zero.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
RULE = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[N_("d/d"), X_, N_(" (e"), V_("4x"), N_(") = 4e"), V_("4x"), N_("    so    "), INT, N_(" e"), V_("4x"), *DX, N_(" = ¼ e"), V_("4x"), N_(" + "), I_("c")], s=44),
 dict(k='m', c=3, d=.2, at=(160, 400), m=[INT, N_(" 6e"), V_("2 " + MINUS + " 3x"), *DX], s=50),
 dict(k='m', c=4, d=.2, at=(160, 510), m=[I_("a"), N_(" = " + MINUS + "3:    6 ÷ (" + MINUS + "3) = " + MINUS + "2")], s=46, col=TURQ),
 dict(k='pill', c=5, d=.3, box=(160, 640, 1100, 735), m=[N_("= " + MINUS + "2e"), V_("2 " + MINUS + " 3x"), N_(" + "), I_("c")], s=46),
]
TID = [
 dict(k='f', c=1, d=.2, at=(160, 290), pre=[INT, N_("  ")], top=[N_("e"), V_("3x"), N_(" + 2")], bot=[N_("e"), V_("x")], post=[*DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 420), m=[N_("e"), V_("3x"), N_(" ÷ e"), V_("x"), N_(" = e"), V_("2x"), N_(",     2 ÷ e"), V_("x"), N_(" = 2e"), V_(MINUS + "x")], s=44, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 530), m=[N_("= "), INT, N_(" (e"), V_("2x"), N_(" + 2e"), V_(MINUS + "x"), N_(")"), *DX], s=48),
 dict(k='pill', c=4, d=.3, box=(160, 650, 1250, 745), m=[N_("= ½ e"), V_("2x"), N_(M + "2e"), V_(MINUS + "x"), N_(" + "), I_("c")], s=46),
]
CUR = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=DY + [N_(" = 4e"), V_("2x"), N_(M + "3,   through (0, 5)")], s=46),
 dict(k='m', c=2, d=.2, at=(160, 370), m=[Y_, N_(" = 2e"), V_("2x"), N_(M + "3"), X_, N_(" + "), I_("c")], s=48, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 490), m=[N_("at "), X_, N_(" = 0:   2 × 1 + "), I_("c"), N_(" = 5")], s=46),
 dict(k='pill', c=4, d=.2, box=(160, 620, 1200, 715), m=[Y_, N_(" = 2e"), V_("2x"), N_(M + "3"), X_, N_(" + 3")], s=46),
]
CARDS = [("Q 1", "C4", [[N_("Divide by "), I_("a"), N_("; do not multiply.")]]),
         ("Q 1 d, h", "C5", [[N_("A negative "), I_("a"), N_(" gives a negative answer.")]]),
         ("Q 2", "C2", [[N_("Expand or divide first, using the index laws.")]]),
         ("Q 2 b, c", None, [[N_("A square has three terms.")]]),
         ("Q 4–7", "C3", [[N_("Use e"), V_("0"), N_(" = 1 when "), X_, N_(" = 0.")]])]
FLAGS = []
base.MAPROWS = [("The e rule with ax + b", "Q 1"), ("Tidy with the index laws", "Q 2, 3"), ("Find the curve", "Q 4–7")]
NEED = [("The e rule", [INT, N_(" e"), V_("x"), *DX, N_(" = e"), V_("x"), N_(" + "), I_("c")], None),
        ("With ax + b", [N_("divide by "), I_("a")], [N_("the power stays")]),
        ("Index laws", [N_("e"), V_("3x"), N_(" ÷ e"), V_("x"), N_(" = e"), V_("2x")], None),
        ("Useful values", [N_("e"), V_("0"), N_(" = 1")], [N_("keep e in the answer")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Integrating e to the x,", "and its friends."), ["The e rule", "Tidy first", "The curve"]),
            need=need_scene(NEED),
            rule=steps_scene("CONCEPT 1", ("The e rule with ", "ax + b"), RULE, rout=[(3, 0), (4, 0), (4, 1.5), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "the power of e never changes; only the number in front does.")),
            tidy=steps_scene("CONCEPT 2", ("Tidy with the ", "index laws"), TID, rout=[(2, 0), (2, 1.5), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "dividing by eˣ means multiplying by e to the −x.".replace("eˣ", "e to the x"))),
            curve=steps_scene("CONCEPT 3", ("Find the ", "curve"), CUR, rout=[(1, 0), (2, 0), (2, 1.5), (3, 0)], tip_=(5, "Atul Sir's expert tip:", "at x = 0, every e-power becomes 1.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.4 · Exponential functions\"; chips: The e rule · Tidy first · The curve."),
 "need": ("What you need to know", "the four ① cards: the e rule; with ax + b; index laws; useful values."),
 "rule": ("Concept 1: the e rule with ax + b (Q 1)", "d/dx(e^4x) = 4e^4x so ∫e^4x dx = ¼e^4x + c; ∫6e^(2 − 3x) dx with a = −3; pill −2e^(2 − 3x) + c. Routine chips TIDY, SPOT a, DIVIDE, ADD c."),
 "tidy": ("Concept 2: tidy with the index laws (Q 2, 3)", "∫(e^3x + 2)/e^x dx; e^3x ÷ e^x = e^2x, 2 ÷ e^x = 2e^−x; pill ½e^2x − 2e^−x + c."),
 "curve": ("Concept 3: find the curve (Q 4–7)", "dy/dx = 4e^2x − 3 through (0, 5): y = 2e^2x − 3x + c; 2 + c = 5; pill y = 2e^2x − 3x + 3."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C4, C5, C2, C3)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.4 · Exponential functions\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.4_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked example 6, and is not the Try-one-first warm-up (6e^(3x − 1)), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "∫e^4x dx = ¼e^4x + c. ∫6e^(2 − 3x) dx = −2e^(2 − 3x) + c. ∫(e^3x + 2)/e^x dx = ½e^2x − 2e^−x + c. 4e^2x − 3 through (0, 5): y = 2e^2x − 3x + 3.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.4_lecture_v1.mp4")
