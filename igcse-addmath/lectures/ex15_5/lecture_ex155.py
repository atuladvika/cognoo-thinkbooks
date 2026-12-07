"""Exercise 15.5 (integration of sine, cosine and sec^2): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked examples 7 and 8, the warm-up (4 cos(2x + 1)), the practice questions
(XII-M-integration-Q11, Q12) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SPOT", "SWAP", "DIVIDE", "ADD c"]
EX, TITLE_ = "15.5", "Sine, cosine and sec²"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.5 integrates sine, cosine and sec squared.", O, 300),
                L("We reverse the three trig derivatives from Chapter 14, always in radians.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. The integral of cos x is sin x. The integral of sin x is minus cos x. The integral of sec squared x is tan x.", K, 600),
                L("Two. With a x plus b inside, divide by a.", K, 600),
                L("Three. The rules work only with x in radians.", O, 600),
                L("Four. As before, a point fixes c.", O, 1000)]),
 ("swap", 0.4, [L("Concept one: the three swaps.", O, 500),
                L("Watch the cycle. Differentiating sin gives cos. Integrating cos goes back to sin.", K, 500),
                L("Differentiating cos gives minus sin. So integrating sin gives minus cos.", K, 500),
                L("Take the integral of cos three x. It is one third sin three x, plus c.", A, 400),
                L("And the integral of six sin of three x minus one: six over three is two, and sin becomes minus cos.", A, 400),
                L("So it is minus two cos of three x minus one, plus c.", A, 700),
                L("Atul Sir's expert tip: sin integrates to minus cos. Say the minus sign out loud every time.", K, 1100)]),
 ("mixed", 0.4, [L("Concept two: mixed integrals.", O, 500),
                 L("Take the integral of two x, minus six cos two x.", O, 400),
                 L("Two x uses the power rule: x squared.", A, 400),
                 L("Minus six cos two x: divide by two, and cos becomes sin. Minus three sin two x.", A, 500),
                 L("So the answer is x squared, minus three sin two x, plus c.", A, 700),
                 L("Atul Sir's expert tip: sort the terms into piles. Powers, e-powers and trig terms each have their own rule.", K, 1100)]),
 ("curve", 0.4, [L("Concept three: a curve, in radians.", O, 500),
                 L("A curve has d y by d x equals two cos x, plus sin two x. It passes through pi over two, four.", O, 400),
                 L("Integrate: two sin x, minus a half cos two x, plus c.", A, 400),
                 L("At pi over two, sin is one, and cos pi is minus one.", K, 400),
                 L("So two, plus a half, plus c equals four. c is three halves.", A, 700),
                 L("Atul Sir's expert tip: set your calculator to radians, and learn the exact values.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one and two: the integral of sin is minus cos. Watch the minus.", O, 700),
                 L("Question one: divide by a. Differentiating multiplied by it.", O, 700),
                 L("Question one i, k and l: a negative a flips the sign again.", O, 700),
                 L("Questions three to ten: use radians and exact values.", O, 700),
                 L("Question six: integrate the second derivative once, use the gradient, then integrate again.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
def cyc(fr, t, c):
    """the differentiate / integrate cycle: sin -> cos -> -sin -> -cos -> sin"""
    u = appear(t, c[1][0])
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); cx, cy, R = 1480, 470, 210
    names = ["sin x", "cos x", MINUS + "sin x", MINUS + "cos x"]
    for k_ in range(4):
        a_ = -math.pi / 2 + k_ * math.pi / 2; x, y = cx + R * math.cos(a_), cy + R * math.sin(a_)
        rrect(d, (x - 105, y - 38, x + 105, y + 38), fill=CARD + (255,), outline=TURQ + (255,), w=3, r=38)
        d.text((x, y), names[k_], font=F("Bold", 34), fill=WHITE, anchor="mm")
    d.arc((cx - R + 40, cy - R + 40, cx + R - 40, cy + R - 40), -60, 240, fill=TURQ, width=5)
    d.text((cx, cy - 18), "d/dx", font=F("Bold", 30), fill=TURQ, anchor="mm")
    d.text((cx, cy + 22), "clockwise", font=F("Medium", 24), fill=DIM, anchor="mm")
    v = appear(t, c[2][0])
    if v > 0:
        d.text((cx, cy + 270), "integrate: go back one step", font=F("Bold", 30), fill=HL, anchor="mm")
    comp(fr, lay, u)
SWAP = [
 dict(k='m', c=3, d=.2, at=(160, 300), m=[INT, N_(" cos 3"), X_, *DX, N_(" = ⅓ sin 3".replace("⅓", "1/3 ")), X_, N_(" + "), I_("c")], s=44),
 dict(k='m', c=4, d=.2, at=(160, 430), m=[INT, N_(" 6 sin(3"), X_, N_(M + "1)"), *DX], s=44),
 dict(k='m', c=4, d=2.5, at=(160, 530), m=[N_("6 ÷ 3 = 2,   sin "), S_("→"), N_(" " + MINUS + "cos")], s=40, col=TURQ),
 dict(k='pill', c=5, d=.2, box=(160, 650, 1120, 745), m=[N_("= " + MINUS + "2 cos(3"), X_, N_(M + "1) + "), I_("c")], s=44),
]
def sc_swap(fr, t, D, c):
    steps_scene("CONCEPT 1", ("The three ", "swaps"), SWAP, rout=[(3, 0), (4, 0), (4, 2.5), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "sin integrates to minus cos: say the minus every time."))(fr, t, D, c)
    cyc(fr, t, c)
MIX = [
 dict(k='m', c=1, d=.2, at=(160, 260), m=[INT, N_(" (2"), X_, N_(M + "6 cos 2"), X_, N_(")"), *DX], s=50),
 dict(k='m', c=2, d=.2, at=(160, 380), m=[N_("2"), X_, S_("  →  "), X_, U("2")], s=46, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 480), m=[N_(MINUS + "6 cos 2"), X_, S_("  →  "), N_(MINUS + "3 sin 2"), X_], s=46, col=TURQ),
 dict(k='pill', c=4, d=.3, box=(160, 610, 1100, 705), m=[N_("= "), X_, U("2"), N_(M + "3 sin 2"), X_, N_(" + "), I_("c")], s=46),
]
CUR = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=DY + [N_(" = 2 cos "), X_, N_(" + sin 2"), X_, N_(",   through (π/2, 4)")], s=44),
 dict(k='m', c=2, d=.2, at=(160, 360), m=[Y_, N_(" = 2 sin "), X_, N_(M + "½ cos 2"), X_, N_(" + "), I_("c")], s=46, col=TURQ),
 dict(k='mint', c=3, d=.2, box=(160, 450, 1500, 530), m=[N_("sin(π/2) = 1,    cos π = " + MINUS + "1")], s=38),
 dict(k='m', c=4, d=.2, at=(160, 580), m=[N_("2 + ½ + "), I_("c"), N_(" = 4")], s=46),
 dict(k='pill', c=4, d=2.5, box=(160, 690, 700, 785), m=[I_("c"), N_(" = 3/2")], s=46),
]
CARDS = [("Q 1, 2", "C6", [[N_("sin integrates to " + MINUS + "cos: watch the minus.")]]),
         ("Q 1", "C4", [[N_("Divide by "), I_("a"), N_("; differentiating multiplied by it.")]]),
         ("Q 1 i, k, l", "C5", [[N_("A negative "), I_("a"), N_(" flips the sign again.")]]),
         ("Q 3–10", None, [[N_("Use radians and exact values.")]]),
         ("Q 6", "C3", [[N_("Integrate once, use the gradient, then again.")]])]
FLAGS = []
base.MAPROWS = [("The three swaps", "Q 1"), ("Mixed integrals", "Q 2"), ("Curves in radians", "Q 3–7"), ("Tangents and normals", "Q 8–10")]
NEED = [("Three rules", [N_("cos "), S_("→"), N_(" sin,  sin "), S_("→"), N_(" " + MINUS + "cos")], [N_("sec² "), S_("→"), N_(" tan")]),
        ("With ax + b", [N_("divide by "), I_("a")], None),
        ("Radians", [N_("the rules need "), X_, N_(" in")], [N_("radians")]),
        ("From 15.1", [N_("a point fixes "), I_("c")], None)]
DRAW = dict(open=open_scene(EX, TITLE_, ("Reversing the trig", "derivatives."), ["The swaps", "Mixed integrals", "Radians"]),
            need=need_scene(NEED), swap=sc_swap,
            mixed=steps_scene("CONCEPT 2", ("Mixed ", "integrals"), MIX, rout=[(1, 0), (2, 0), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "sort the terms into piles: each kind has its own rule.")),
            curve=steps_scene("CONCEPT 3", ("A curve, in ", "radians"), CUR, rout=[(1, 0), (2, 0), (3, 0), (4, 2.5)], tip_=(5, "Atul Sir's expert tip:", "radians on your calculator, and learn the exact values.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.5 · Sine, cosine and sec²\"; chips: The swaps · Mixed integrals · Radians."),
 "need": ("What you need to know", "the four ① cards: three rules; with ax + b; radians; a point fixes c."),
 "swap": ("Concept 1: the three swaps (Q 1)", "a cycle diagram sin → cos → −sin → −cos (differentiate clockwise; integrate one step back); ∫cos 3x dx = (1/3) sin 3x + c; ∫6 sin(3x − 1) dx: 6 ÷ 3 = 2, sin → −cos; pill −2cos(3x − 1) + c."),
 "mixed": ("Concept 2: mixed integrals (Q 2)", "∫(2x − 6cos 2x) dx: 2x → x², −6cos 2x → −3 sin 2x; pill x² − 3 sin 2x + c."),
 "curve": ("Concept 3: a curve in radians (Q 3–7)", "dy/dx = 2cos x + sin 2x through (π/2, 4); y = 2 sin x − ½cos 2x + c; exact values; c = 3/2."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C6, C4, C5, C3)."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.5\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.5_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked examples 7 and 8, and is not the Try-one-first warm-up (4 cos(2x + 1)), a practice question or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "∫cos 3x dx = (1/3)sin 3x + c. ∫6 sin(3x − 1) dx = −2cos(3x − 1) + c. ∫(2x − 6cos 2x) dx = x² − 3 sin 2x + c. 2cos x + sin 2x through (π/2, 4): y = 2 sin x − ½cos 2x + 3/2.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.5_lecture_v1.mp4")
