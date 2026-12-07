"""Exercise 15.6 (integration of 1/x and 1/(ax + b)): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked example 9, the warm-up (6/(3x - 2)), the practice question
(XII-M-integration-Q5) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SPOT", "ln", "DIVIDE", "CHECK"]
EX, TITLE_ = "15.6", "1/x and 1/(ax + b)"
TITLE_S = "Integration of 1/x and 1/(ax + b)"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.6 fills the one gap in the power rule: x to the minus one.", O, 300),
                L("Its integral is the natural log.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The power rule fails for x to the minus one. Instead, the integral of one over x is ln x, plus c.", K, 600),
                L("Two. The integral of one over a x plus b is one over a, times ln of a x plus b, plus c.", K, 600),
                L("Three. The log laws from Chapter 6, and ln e equals one.", O, 600),
                L("Four. Tidy first: a term in x to the minus one gives a log.", O, 1000)]),
 ("gap", 0.4, [L("Concept one: why we need ln.", O, 500),
                L("Try the power rule on x to the minus one. The new power is zero, and we would divide by zero.", K, 500),
                L("That is impossible. But from Chapter 14, the derivative of ln x is one over x.", O, 400),
                L("So the integral of one over x is ln x, plus c, for x greater than zero.", K, 400),
                L("For example, the integral of seven over x is seven ln x, plus c.", A, 700),
                L("Atul Sir's expert tip: when you see x to the minus one, stop. That term gives a log.", K, 1100)]),
 ("axb", 0.4, [L("Concept two: one over a x plus b.", O, 500),
               L("Take the integral of three over two x plus five.", O, 400),
               L("The three waits in front. The bracket gives ln of two x plus five.", A, 400),
               L("Divide by a, which is two: three halves ln of two x plus five, plus c.", A, 400),
               L("And it is valid for two x plus five greater than zero, so x greater than minus five halves.", K, 700),
               L("Atul Sir's expert tip: the inside of ln must be positive. Always check the range.", K, 1100)]),
 ("tidy", 0.4, [L("Concept three: divide first, then spot the log.", O, 500),
                L("Take the integral of x squared plus three, all over x.", O, 400),
                L("Divide each term by x: x, plus three over x.", A, 400),
                L("x gives a half x squared. Three over x gives three ln x.", A, 400),
                L("So the answer is a half x squared, plus three ln x, plus c.", A, 700),
                L("Atul Sir's expert tip: after dividing, only the x to the minus one term becomes a log. The rest use the power rule.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one and two: never use the power rule on x to the minus one.", O, 700),
                 L("Question one e to i: divide by a, the number with x.", O, 700),
                 L("Question one f and h: a negative a gives a negative answer.", O, 700),
                 L("Question one c, d and i: take the constant out first.", O, 700),
                 L("Questions three to six: use ln e equals one, and ln one equals zero.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
GAP = [
 dict(k='m', c=1, d=.2, at=(160, 260), m=[INT, N_(" "), X_, U(MINUS + "1"), *DX, N_("  =  "), X_, U("0"), N_(" ÷ 0  ?")], s=50),
 dict(k='red', c=1, d=2.4, box=(160, 345, 900, 425), text="Dividing by 0 is impossible", s=34),
 dict(k='m', c=2, d=.2, at=(160, 490), m=[N_("Chapter 14:   d/d"), X_, N_(" (ln "), X_, N_(") = 1/"), X_], s=46, col=TURQ),
 dict(k='pill', c=3, d=.2, box=(160, 600, 1300, 695), m=[INT, N_(" 1/"), X_, *DX, N_(" = ln "), X_, N_(" + "), I_("c"), N_(",   "), X_, N_(" > 0")], s=44),
 dict(k='m', c=4, d=.2, at=(160, 760), m=[INT, N_(" 7/"), X_, *DX, N_(" = 7 ln "), X_, N_(" + "), I_("c")], s=46),
]
AXB = [
 dict(k='f', c=1, d=.2, at=(160, 290), pre=[INT, N_("  ")], top=[N_("3")], bot=[N_("2"), X_, N_(" + 5")], post=[*DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 420), m=[N_("3 waits in front;   bracket "), S_("→"), N_(" ln(2"), X_, N_(" + 5)")], s=44, col=TURQ),
 dict(k='pill', c=3, d=.3, box=(160, 530, 1300, 625), m=[N_("= 3/2 ln(2"), X_, N_(" + 5) + "), I_("c")], s=46),
 dict(k='mint', c=4, d=.2, box=(160, 680, 1500, 765), m=[N_("valid for 2"), X_, N_(" + 5 > 0,   "), X_, N_(" > " + MINUS + "5/2")], s=40),
]
TID = [
 dict(k='f', c=1, d=.2, at=(160, 290), pre=[INT, N_("  ")], top=[X_, U("2"), N_(" + 3")], bot=[X_], post=[*DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 420), m=[N_("= "), INT, N_(" ("), X_, N_(" + 3/"), X_, N_(")"), *DX], s=50, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 530), m=[X_, S_("  →  "), N_("½"), X_, U("2"), N_(",      3/"), X_, S_("  →  "), N_("3 ln "), X_], s=46),
 dict(k='pill', c=4, d=.3, box=(160, 650, 1150, 745), m=[N_("= ½"), X_, U("2"), N_(" + 3 ln "), X_, N_(" + "), I_("c")], s=46),
]
CARDS = [("Q 1, 2", "C7", [[N_("Never use the power rule on "), X_, U(MINUS + "1"), N_(".")]]),
         ("Q 1 e–i", "C4", [[N_("Divide by "), I_("a"), N_(", the number with "), X_, N_(".")]]),
         ("Q 1 f, h", "C5", [[N_("A negative "), I_("a"), N_(" gives a negative answer.")]]),
         ("Q 1 c, d, i", None, [[N_("Take the constant out first.")]]),
         ("Q 3–6", "C3", [[N_("Use ln e = 1 and ln 1 = 0 to find "), I_("c"), N_(".")]])]
FLAGS = []
base.MAPROWS = [("Why we need ln", "Q 1 a–d"), ("1 over ax + b", "Q 1 e–i"), ("Divide first", "Q 2"), ("Find the curve", "Q 3–6")]
NEED = [("The gap", [INT, N_(" 1/"), X_, *DX, N_(" = ln "), X_, N_(" + "), I_("c")], [X_, N_(" > 0")]),
        ("With ax + b", [N_("(1/"), I_("a"), N_(") ln("), I_("a"), X_, N_(" + "), I_("b"), N_(")")], [I_("a"), X_, N_(" + "), I_("b"), N_(" > 0")]),
        ("Log laws", [N_("ln A " + MINUS + " ln B = ln(A/B)")], [N_("ln e = 1")]),
        ("Tidy first", [X_, U(MINUS + "1"), N_(" gives a log")], None)]
DRAW = dict(open=open_scene(EX, TITLE_, ("The one gap in", "the power rule."), ["Why ln", "1/(ax + b)", "Divide first"]),
            need=need_scene(NEED),
            gap=steps_scene("CONCEPT 1", ("Why we need ", "ln"), GAP, rout=[(1, 0), (3, 0), (4, 0), (4, 1)], tip_=(5, "Atul Sir's expert tip:", "x to the minus one gives a log.")),
            axb=steps_scene("CONCEPT 2", ("One over ", "ax + b"), AXB, rout=[(1, 0), (2, 0), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "the inside of ln must be positive: check the range.")),
            tidy=steps_scene("CONCEPT 3", ("Divide first, then ", "spot the log"), TID, rout=[(2, 0), (3, 0), (3, 1.5), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "only the x to the minus one term becomes a log.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.6 · 1/x and 1/(ax + b)\"; chips: Why ln · 1/(ax + b) · Divide first."),
 "need": ("What you need to know", "the four ① cards: the gap; with ax + b; log laws; tidy first."),
 "gap": ("Concept 1: why we need ln (Q 1 a–d)", "∫x⁻¹ dx by the power rule gives x⁰ ÷ 0: red box; d/dx(ln x) = 1/x; pill ∫1/x dx = ln x + c, x > 0; ∫7/x dx = 7 ln x + c."),
 "axb": ("Concept 2: one over ax + b (Q 1 e–i)", "∫3/(2x + 5) dx: 3 waits, bracket gives ln; pill (3/2) ln(2x + 5) + c; valid for x > −5/2."),
 "tidy": ("Concept 3: divide first (Q 2)", "∫(x² + 3)/x dx = ∫(x + 3/x) dx; pill ½x² + 3 ln x + c."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C7, C4, C5, C3)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.6\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.6_lecture_script.md"), EX, TITLE_S,
                 "Every worked example is from outside the exercise and Worked example 9, and is not the Try-one-first warm-up (6/(3x − 2)), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "∫7/x dx = 7 ln x + c. ∫3/(2x + 5) dx = (3/2) ln(2x + 5) + c, x > −5/2. ∫(x² + 3)/x dx = ½x² + 3 ln x + c.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.6_lecture_v1.mp4")
