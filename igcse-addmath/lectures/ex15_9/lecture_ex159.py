"""Exercise 15.9 (further definite integration): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked examples 17 and 18, the warm-up (x e^x) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["DIFFERENTIATE", "MATCH", "SUBSTITUTE", "EXACT"]
EX, TITLE_ = "15.9", "Further definite integration"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.9 joins the last two exercises.", O, 300),
                L("Part a gives a derivative. Part b reads it backwards, with limits.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. If d by d x of F is f, the integral of f from a to b is F of b minus F of a.", K, 600),
                L("Two. If f is k times part a's answer, divide by k before you substitute.", O, 600),
                L("Three. If part a has two terms, rearrange, as in Worked example eighteen.", O, 600),
                L("Four. Exact values: ln one is zero, ln e is one, and trig values in radians.", O, 1000)]),
 ("multiple", 0.4, [L("Concept one: a multiple, with limits.", O, 500),
                    L("Part a: y equals x over root x plus one. The quotient rule gives x plus two, over two times x plus one to the three halves.", A, 500),
                    L("Part b: the integral from zero to three of x plus two, over x plus one to the three halves.", O, 400),
                    L("That is twice part a's derivative. So it equals two times x over root x plus one, from zero to three.", K, 400),
                    L("At three: three over two. At zero: zero. Two times three halves is three.", A, 700),
                    L("Atul Sir's expert tip: find the multiple first. Then the limits are just a substitution.", K, 1100)]),
 ("rearr", 0.4, [L("Concept two: rearrange, with limits.", O, 500),
                 L("Part a: d by d x of x sin two x is sin two x, plus two x cos two x.", A, 400),
                 L("Integrate both sides from zero to pi over four.", O, 400),
                 L("x sin two x, from zero to pi over four, is pi over four.", A, 400),
                 L("The integral of sin two x over the same limits is one half.", A, 400),
                 L("So two times the integral of x cos two x is pi over four minus a half. The integral is pi over eight, minus a quarter.", K, 700),
                 L("Atul Sir's expert tip: work out each known piece with its limits, then solve for the one you want.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to four: find the multiple k first.", O, 700),
                 L("Questions six, seven and eight: rearrange, and integrate the easy term separately.", O, 700),
                 L("Question three: watch the sign of the derivative.", O, 700),
                 L("Questions five, six and eight: radians, and exact trig values.", O, 700),
                 L("Question seven: use ln one equals zero, and ln e equals one.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
MUL = [
 dict(k='f', c=1, d=.2, at=(160, 280), pre=[N_("a:   "), Y_, N_(" = ")], top=[X_], bot=[N_("√("), X_, N_(" + 1)")], post=[N_(",    "), *DY, N_(" = ")], s=44),
 dict(k='f', c=1, d=2.0, at=(640, 280), top=[X_, N_(" + 2")], bot=[N_("2("), X_, N_(" + 1)"), U("3/2")], s=44, col=TURQ),
 dict(k='f', c=2, d=.2, at=(160, 450), pre=[N_("b:   "), INT, LIM("0", "3"), N_(" ")], top=[X_, N_(" + 2")], bot=[N_("("), X_, N_(" + 1)"), U("3/2")], post=[*DX], s=46),
 dict(k='m', c=3, d=.2, at=(160, 590), m=[N_("= 2 "), OB, X_, N_(" / √("), X_, N_(" + 1)"), BR("0", "3")], s=46, col=TURQ),
 dict(k='pill', c=4, d=.2, box=(160, 710, 1100, 805), m=[N_("= 2(3/2 " + MINUS + " 0) = 3")], s=46),
]
REA = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[N_("a:   d/d"), X_, N_(" ("), X_, N_(" sin 2"), X_, N_(") = sin 2"), X_, N_(" + 2"), X_, N_(" cos 2"), X_], s=44),
 dict(k='m', c=2, d=.2, at=(160, 360), m=[OB, X_, N_(" sin 2"), X_, BR("0", "π/4"), N_(" = "), INT, LIM("0", "π/4"), N_(" sin 2"), X_, *DX, N_(" + 2"), INT, LIM("0", "π/4"), N_(" "), X_, N_(" cos 2"), X_, *DX], s=42, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 480), m=[N_("left side:  π/4 × sin(π/2) " + MINUS + " 0 = π/4")], s=42),
 dict(k='m', c=4, d=.2, at=(160, 570), m=[INT, LIM("0", "π/4"), N_(" sin 2"), X_, *DX, N_(" = "), OB, N_(MINUS + "½ cos 2"), X_, BR("0", "π/4"), N_(" = ½")], s=42),
 dict(k='pill', c=5, d=.3, box=(160, 700, 1500, 795), m=[INT, LIM("0", "π/4"), N_(" "), X_, N_(" cos 2"), X_, *DX, N_(" = ½(π/4 " + MINUS + " ½) = π/8 " + MINUS + " 1/4")], s=42),
]
CARDS = [("Q 1–4", "C8", [[N_("Find the multiple "), I_("k"), N_(" first.")]]),
         ("Q 6, 7, 8", "C8", [[N_("Rearrange: integrate the easy term separately.")]]),
         ("Q 3", None, [[N_("Watch the sign of the derivative.")]]),
         ("Q 5, 6, 8", None, [[N_("Radians and exact trig values.")]]),
         ("Q 7", None, [[N_("Use ln 1 = 0 and ln e = 1.")]])]
FLAGS = []
base.MAPROWS = [("A multiple, with limits", "Q 1–5"), ("Rearrange, with limits", "Q 6, 7, 8")]
NEED = [("Reverse a derivative", [N_("d/d"), X_, N_("(F) = f  gives")], [N_("F("), I_("b"), N_(") " + MINUS + " F("), I_("a"), N_(")")]),
        ("Multiples", [N_("divide by "), I_("k"), N_(" first")], None),
        ("Rearrange", [N_("as in Worked")], [N_("example 18")]),
        ("Exact values", [N_("ln 1 = 0,  ln e = 1")], [N_("trig in radians")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Part a backwards,", "with limits."), ["A multiple", "Rearrange"]),
            need=need_scene(NEED),
            multiple=steps_scene("CONCEPT 1", ("A multiple, with ", "limits"), MUL, rout=[(1, 0), (3, 0), (4, 0), (4, 1)], tip_=(5, "Atul Sir's expert tip:", "find the multiple first; the limits are just a substitution.")),
            rearr=steps_scene("CONCEPT 2", ("Rearrange, with ", "limits"), REA, rout=[(1, 0), (2, 0), (3, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "work out each known piece, then solve for the one you want.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.9 · Further definite integration\"; chips: A multiple · Rearrange."),
 "need": ("What you need to know", "the four ① cards: reverse a derivative; multiples; rearrange; exact values."),
 "multiple": ("Concept 1: a multiple with limits (Q 1–5)", "y = x/√(x + 1), dy/dx = (x + 2)/(2(x + 1)^(3/2)); ∫ from 0 to 3 of (x + 2)/(x + 1)^(3/2) dx = 2[x/√(x + 1)] = 3."),
 "rearr": ("Concept 2: rearrange with limits (Q 6–8)", "d/dx(x sin 2x) = sin 2x + 2x cos 2x; integrate from 0 to π/4; left side π/4; ∫ sin 2x = ½; result π/8 − 1/4."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C8 twice)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.9\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.9_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked examples 17 and 18, and is not the Try-one-first warm-up (x eˣ) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "d/dx(x/√(x + 1)) = (x + 2)/(2(x + 1)^(3/2)); ∫₀³ (x + 2)/(x + 1)^(3/2) dx = 3. ∫₀^(π/4) x cos 2x dx = π/8 − 1/4.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.9_lecture_v1.mp4")
