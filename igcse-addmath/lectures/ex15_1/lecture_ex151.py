"""Exercise 15.1 (differentiation reversed): concept-led lecture, built with ../lec15.py (on lec14 and lec12).
Worked examples are outside the exercise, the coursebook's Worked examples 1 to 3, the warm-up (4x^3 - 2 through (1, 3)),
the practice questions (XII-M-integration-Q16, Q17) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["REWRITE", "RAISE", "DIVIDE", "ADD c"]
EX, TITLE_ = "15.1", "Differentiation reversed"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Chapter 15 begins a new journey: integration.", O, 300),
                L("In Exercise 15.1, we run differentiation backwards, and find y from d y by d x.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. To reverse the power rule, add one to the power, then divide by the new power.", K, 600),
                L("Two. Always add a constant, c. Many curves share the same gradient.", K, 600),
                L("Three. Write roots and fractions as powers of x first.", O, 600),
                L("Four. A point on the curve fixes the value of c.", O, 1000)]),
 ("power", 0.4, [L("Concept one: reverse the power rule.", O, 500),
                 L("Differentiation takes x to the n, to n x to the n minus one. We undo both steps.", O, 400),
                 L("Take d y by d x equals eight x cubed, plus six over x squared.", O, 400),
                 L("First, rewrite. Six over x squared is six x to the minus two.", A, 400),
                 L("Raise each power by one: x to the four, and x to the minus one.", A, 400),
                 L("Divide by the new powers: two x to the four, minus six over x. Then add c.", A, 700),
                 L("Atul Sir's expert tip: check your answer by differentiating it. You should get back what you started with.", K, 1100)]),
 ("simplify", 0.4, [L("Concept two: simplify before you integrate.", O, 500),
                    L("Take d y by d x equals two x plus one, all squared.", O, 400),
                    L("There is no product rule for going backwards. So first, expand the bracket.", K, 400),
                    L("Four x squared, plus four x, plus one.", A, 400),
                    L("Now integrate each term: four thirds x cubed, plus two x squared, plus x, plus c.", A, 700),
                    L("Atul Sir's expert tip: expand brackets and split fractions first. Every term must look like k x to the n.", K, 1100)]),
 ("point", 0.4, [L("Concept three: a point fixes the constant.", O, 500),
                 L("Take d y by d x equals three x squared minus two x.", O, 400),
                 L("Integrating gives y equals x cubed, minus x squared, plus c.", A, 400),
                 L("Watch the curves for different values of c. They all have the same gradient, but different heights.", K, 2000),
                 L("Only one of them passes through the point two, seven.", Q, 500),
                 L("Put x equals two and y equals seven: eight minus four plus c is seven, so c is three.", A, 600),
                 L("Atul Sir's expert tip: write y with plus c first, then use the point. Never guess c.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one and two: rewrite a fraction as a negative power first.", O, 700),
                 L("Questions one to three: never forget plus c.", O, 700),
                 L("Questions three and seven: expand or divide first. There is no product rule here.", O, 700),
                 L("Questions four to eight: find c from the point before you write the answer.", O, 700),
                 L("Questions nine and ten: integrate twice for a second derivative, and a normal gives minus one over m.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
POWER = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[X_, U("n"), S_("   →   "), N_("n"), X_, U("n − 1")], s=46, col=DIM),
 dict(k='m', c=1, d=2.4, at=(860, 250), m=[N_("backwards:   "), X_, U("n"), N_("  gives  "), X_, U("n + 1"), N_(" ÷ (n + 1)")], s=46, col=TURQ),
 dict(k='m', c=2, d=.2, at=(160, 370), m=DY + [N_(" = 8"), X_, U("3"), N_(" + 6/"), X_, U("2")], s=50),
 dict(k='m', c=3, d=.2, at=(160, 470), m=DY + [N_(" = 8"), X_, U("3"), N_(" + 6"), X_, U(MINUS + "2")], s=50, col=TURQ),
 dict(k='m', c=4, d=.2, at=(160, 570), m=[N_("powers:   "), X_, U("4"), N_("   and   "), X_, U(MINUS + "1")], s=46),
 dict(k='pill', c=5, d=.3, box=(160, 680, 1300, 775), m=[Y_, N_(" = 2"), X_, U("4"), N_(M + "6/"), X_, N_(" + "), I_("c")], s=46),
]
SIMP = [
 dict(k='m', c=1, d=.2, at=(160, 260), m=DY + [N_(" = (2"), X_, N_(" + 1)"), U("2")], s=50),
 dict(k='red', c=2, d=.1, box=(160, 360, 1250, 440), text="No product rule backwards: expand first", s=34),
 dict(k='m', c=3, d=.2, at=(160, 500), m=DY + [N_(" = 4"), X_, U("2"), N_(" + 4"), X_, N_(" + 1")], s=50, col=TURQ),
 dict(k='pill', c=4, d=.3, box=(160, 630, 1500, 725), m=[Y_, N_(" = "), N_("4/3 "), X_, U("3"), N_(" + 2"), X_, U("2"), N_(" + "), X_, N_(" + "), I_("c")], s=46),
]
fP = lambda v: v ** 3 - v ** 2
PT = [
 dict(k='m', c=1, d=.2, at=(160, 230), m=DY + [N_(" = 3"), X_, U("2"), N_(M + "2"), X_], s=44),
 dict(k='m', c=2, d=.2, at=(160, 320), m=[Y_, N_(" = "), X_, U("3"), N_(M), X_, U("2"), N_(" + "), I_("c")], s=44, col=TURQ),
 dict(k='graph', c=3, d=.2, ax=(1240, 720, 150, 30, (-1.4, 3.0), (-6, 13), 2), ticks=[(1, 0, "1"), (2, 0, "2"), (0, 4, "4"), (0, 8, "8"), (0, 12, "12")],
      curves=[(lambda v: fP(v) - 4, -1.2, 2.75, 3, .3, (60, 110, 140)), (lambda v: fP(v), -1.2, 2.7, 3, .8, (60, 110, 140)),
              (lambda v: fP(v) + 6, -1.2, 2.45, 3, 1.3, (60, 110, 140)), (lambda v: fP(v) + 3, -1.25, 2.6, 4, .2, None)],
      dots=[(2, 7, 4, .2, "(2, 7)", "l")]),
 dict(k='m', c=4, d=.2, at=(160, 430), m=[N_("only one curve goes through (2, 7)")], s=38),
 dict(k='m', c=5, d=.2, at=(160, 520), m=[N_("7 = 8 " + MINUS + " 4 + "), I_("c"), N_(",   "), I_("c"), N_(" = 3")], s=44, col=TURQ),
 dict(k='pill', c=5, d=2.6, box=(160, 640, 960, 735), m=[Y_, N_(" = "), X_, U("3"), N_(M), X_, U("2"), N_(" + 3")], s=44),
]
CARDS = [("Q 1, 2", "C1", [[N_("Rewrite a fraction as a negative power first.")]]),
         ("Q 1–3", None, [[N_("Never forget + "), I_("c"), N_(".")]]),
         ("Q 3, 7", "C2", [[N_("Expand or divide first: no product rule here.")]]),
         ("Q 4–8", "C3", [[N_("Find "), I_("c"), N_(" from the point before you write the answer.")]]),
         ("Q 9, 10", None, [[N_("Integrate twice for a second derivative;")], [N_("a normal gives " + MINUS + "1/"), I_("m"), N_(".")]])]
FLAGS = []
base.MAPROWS = [("Reverse the power rule", "Q 1, 2"), ("Simplify first", "Q 3"), ("A point fixes c", "Q 4–9"), ("Normal to tangent gradient", "Q 10")]
NEED = [("Reverse the power rule", [X_, U("n"), N_(" gives "), X_, U("n + 1"), N_(" ÷ (n + 1)")], [N_("for n ≠ " + MINUS + "1")]),
        ("Add c", [N_("many curves share")], [N_("one gradient")]),
        ("Powers first", [N_("1/"), X_, U("3"), N_(" = "), X_, U(MINUS + "3")], [N_("√"), X_, N_(" = "), X_, U("1/2")]),
        ("A point fixes c", [N_("put its "), X_, N_(" and "), Y_, N_(" in")], [N_("then solve for "), I_("c")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Running differentiation", "backwards."), ["Reverse the power rule", "Simplify first", "Find c"]),
            need=need_scene(NEED),
            power=steps_scene("CONCEPT 1", ("Reverse the ", "power rule"), POWER, rout=[(3, 0), (4, 0), (5, 0), (5, 2.5)], tip_=(6, "Atul Sir's expert tip:", "check by differentiating your answer.")),
            simplify=steps_scene("CONCEPT 2", ("Simplify ", "first"), SIMP, rout=[(3, 0), (4, 0), (4, 1.5), (4, 3)], tip_=(5, "Atul Sir's expert tip:", "every term must look like k x to the n before you integrate.")),
            point=steps_scene("CONCEPT 3", ("A point fixes ", "the constant"), PT, rout=[(2, 0), (2, 1), (2, 2), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "write + c first, then use the point. Never guess c.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 15.1 · Differentiation reversed\"; chips: Reverse the power rule · Simplify first · Find c."),
 "need": ("What you need to know", "the four ① cards from the opener: reverse the power rule; add c; powers first; a point fixes c."),
 "power": ("Concept 1: reverse the power rule (Q 1, 2)", "the forward and backward power rule; dy/dx = 8x³ + 6/x² rewritten as 8x³ + 6x⁻², new powers x⁴ and x⁻¹, pill y = 2x⁴ − 6/x + c. Routine chips REWRITE, RAISE, DIVIDE, ADD c light in turn."),
 "simplify": ("Concept 2: simplify first (Q 3)", "dy/dx = (2x + 1)²; red box 'no product rule backwards'; expanded 4x² + 4x + 1; pill y = (4/3)x³ + 2x² + x + c."),
 "point": ("Concept 3: a point fixes the constant (Q 4–9)", "dy/dx = 3x² − 2x gives y = x³ − x² + c; a family of grey curves for several c; the one through (2, 7) is drawn in colour; 7 = 8 − 4 + c gives c = 3; pill y = x³ − x² + 3."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars and question tags (C1, C2, C3 where the Chapter Summary has them); no Question Alert in this exercise."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.1 · Differentiation reversed\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.1_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and the coursebook's Worked examples 1 to 3, and is not the Try-one-first warm-up (4x³ − 2 through (1, 3)), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "8x³ + 6/x²: y = 2x⁴ − 6/x + c. (2x + 1)²: y = (4/3)x³ + 2x² + x + c. 3x² − 2x through (2, 7): y = x³ − x² + 3.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.1_lecture_v1.mp4")
