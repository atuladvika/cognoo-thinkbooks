"""Exercise 15.8 (definite integration): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked examples 13 to 16, the warm-up (6x^2 - 4/x^2 from 1 to 2), the practice
questions (3113, 75887) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["INTEGRATE", "BRACKET", "SUBTRACT", "SIMPLIFY"]
EX, TITLE_ = "15.8", "Definite integration"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.8 puts limits on an integral.", O, 300),
                L("The answer is no longer a function plus c. It is a single number.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. Integrate, then work out F of the top limit, minus F of the bottom limit.", K, 600),
                L("Two. There is no plus c. It cancels when you subtract.", K, 600),
                L("Three. For one over a x plus b, use ln of the modulus of a x plus b.", O, 600),
                L("Four. Keep answers exact: fractions, e, ln and pi.", O, 1000)]),
 ("method", 0.4, [L("Concept one: the method.", O, 500),
                  L("Take the integral from one to three of three x squared minus two x.", O, 400),
                  L("Integrate, and write the result in square brackets with the limits: x cubed minus x squared.", A, 400),
                  L("Top limit first: twenty-seven minus nine is eighteen.", A, 400),
                  L("Bottom limit: one minus one is zero. Eighteen minus zero is eighteen.", A, 700),
                  L("Atul Sir's expert tip: put every substitution in brackets. Top minus bottom, always.", K, 1100)]),
 ("trig", 0.4, [L("Concept two: e and trig between limits.", O, 500),
                L("Take the integral from zero to pi over six of cos three x.", O, 400),
                L("Integrate: a third sin three x.", A, 400),
                L("At pi over six, three x is pi over two, and sin pi over two is one. At zero, sin zero is zero.", A, 400),
                L("So the value is one third.", K, 700),
                L("Atul Sir's expert tip: radians, and exact values. No decimals unless the question asks.", K, 1100)]),
 ("log", 0.4, [L("Concept three: ln with a modulus.", O, 500),
               L("Take the integral from zero to two of six over two x plus one.", O, 400),
               L("Integrate: three ln, modulus of two x plus one.", A, 400),
               L("Top: three ln five. Bottom: three ln one, which is zero.", A, 400),
               L("So the value is three ln five.", K, 700),
               L("Atul Sir's expert tip: use the log laws at the end. ln A minus ln B is ln of A over B.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Question one e and i, and question two d and e: bracket negative limits.", O, 700),
                 L("Questions one to six: always top minus bottom.", O, 700),
                 L("Question three: use e to the zero equals one, and leave e in the answer.", O, 700),
                 L("Questions five and six: use the modulus and the log laws.", O, 700),
                 L("Question four: radians, and exact values.", O, 700),
                 L("Questions eight to ten: divide first when the top's power is at least the bottom's.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
fM = lambda v: 3 * v * v - 2 * v
MET = [
 dict(k='m', c=1, d=.2, at=(160, 270), m=[INT, LIM("1", "3"), N_(" (3"), X_, U("2"), N_(M + "2"), X_, N_(")"), *DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 400), m=[N_("= "), OB, X_, U("3"), N_(M), X_, U("2"), BR("1", "3")], s=50, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 520), m=[N_("top:  (27 " + MINUS + " 9) = 18")], s=46),
 dict(k='m', c=4, d=.2, at=(160, 610), m=[N_("bottom:  (1 " + MINUS + " 1) = 0")], s=46),
 dict(k='pill', c=4, d=2.4, box=(160, 710, 800, 800), m=[N_("18 " + MINUS + " 0 = 18")], s=46),
 dict(k='graph', c=2, d=.5, ax=(1250, 820, 180, 25, (-0.4, 3.3), (-2, 22), 5), ticks=[(1, 0, "1"), (3, 0, "3"), (0, 10, "10"), (0, 20, "20")],
      curves=[(fM, -0.3, 3.2, 2, .5, None)], shade=[(fM, 1, 3, 3, .2)]),
]
TRG = [
 dict(k='m', c=1, d=.2, at=(160, 270), m=[INT, LIM("0", "π/6"), N_(" cos 3"), X_, *DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 400), m=[N_("= "), OB, N_("1/3 sin 3"), X_, BR("0", "π/6")], s=50, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 530), m=[N_("1/3 sin(π/2) " + MINUS + " 1/3 sin 0  =  1/3 × 1 " + MINUS + " 0")], s=44),
 dict(k='pill', c=4, d=.2, box=(160, 650, 700, 745), m=[N_("= 1/3")], s=46),
]
LOG = [
 dict(k='f', c=1, d=.2, at=(160, 290), pre=[INT, LIM("0", "2"), N_(" ")], top=[N_("6")], bot=[N_("2"), X_, N_(" + 1")], post=[*DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 420), m=[N_("= "), OB, N_("3 ln|2"), X_, N_(" + 1|"), BR("0", "2")], s=50, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 540), m=[N_("3 ln 5 " + MINUS + " 3 ln 1,    ln 1 = 0")], s=46),
 dict(k='pill', c=4, d=.2, box=(160, 660, 800, 755), m=[N_("= 3 ln 5")], s=46),
]
CARDS = [("Q 1 e, i, 2 d, e", "C9", [[N_("Bracket negative limits.")]]),
         ("Q 1–6", "C9", [[N_("Always top minus bottom.")]]),
         ("Q 3", None, [[N_("Use e"), V_("0"), N_(" = 1; leave e in the answer.")]]),
         ("Q 5, 6", "C7", [[N_("Use the modulus and the log laws.")]]),
         ("Q 4", "C6", [[N_("Radians, and exact values.")]]),
         ("Q 8–10", "C10", [[N_("Divide first: top power ≥ bottom power.")]])]
FLAGS = []
base.MAPROWS = [("The method", "Q 1, 2"), ("e and trig between limits", "Q 3, 4"), ("ln with a modulus", "Q 5, 6, 7"), ("Divide first", "Q 8, 9, 10")]
NEED = [("The method", [N_("F(top) " + MINUS + " F(bottom)")], None),
        ("No + c", [N_("it cancels")], None),
        ("ln with a modulus", [N_("1/("), I_("a"), X_, N_(" + "), I_("b"), N_(")  gives")], [N_("(1/"), I_("a"), N_(") ln|"), I_("a"), X_, N_(" + "), I_("b"), N_("|")]),
        ("Exact values", [N_("fractions, e, ln, π")], None)]
DRAW = dict(open=open_scene(EX, TITLE_, ("Limits turn an integral", "into a number."), ["The method", "e and trig", "ln"]),
            need=need_scene(NEED),
            method=steps_scene("CONCEPT 1", ("The ", "method"), MET, rout=[(2, 0), (2, 1), (4, 2.4), (4, 3)], tip_=(5, "Atul Sir's expert tip:", "bracket every substitution: top minus bottom.")),
            trig=steps_scene("CONCEPT 2", ("e and trig between ", "limits"), TRG, rout=[(2, 0), (2, 1), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "radians and exact values.")),
            log=steps_scene("CONCEPT 3", ("ln with a ", "modulus"), LOG, rout=[(2, 0), (2, 1), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "ln A − ln B = ln(A/B).")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.8 · Definite integration\"; chips: The method · e and trig · ln."),
 "need": ("What you need to know", "the four ① cards: the method; no + c; ln with a modulus; exact values."),
 "method": ("Concept 1: the method (Q 1, 2)", "∫ from 1 to 3 of (3x² − 2x) dx; [x³ − x²] from 1 to 3; top 18, bottom 0; value 18; the curve with the region from 1 to 3 shaded. Routine chips INTEGRATE, BRACKET, SUBTRACT, SIMPLIFY."),
 "trig": ("Concept 2: e and trig between limits (Q 3, 4)", "∫ from 0 to π/6 of cos 3x dx = [(1/3) sin 3x] = 1/3."),
 "log": ("Concept 3: ln with a modulus (Q 5–7)", "∫ from 0 to 2 of 6/(2x + 1) dx = [3 ln|2x + 1|] = 3 ln 5."),
 "watch": ("Watch out! (caution style)", "six cream cards with amber bars (C9, C9, C7, C6, C10)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.8\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.8_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked examples 13 to 16, and is not the Try-one-first warm-up, a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "∫₁³(3x² − 2x) dx = 18. ∫₀^(π/6) cos 3x dx = 1/3. ∫₀² 6/(2x + 1) dx = 3 ln 5.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.8_lecture_v1.mp4")
