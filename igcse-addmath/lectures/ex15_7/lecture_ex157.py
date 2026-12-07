"""Exercise 15.7 (further indefinite integration): concept-led lecture, built with ../lec15.py.
Worked examples are outside the exercise, Worked examples 10 to 12, the warm-up (x sqrt(2x + 1)) and the opener's Watch out!
examples. The Q 4 Question Alert is mentioned with a red flag, worded as in the guide."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec15 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["DIFFERENTIATE", "COMPARE", "SCALE", "WRITE"]
EX, TITLE_ = "15.7", "Further indefinite integration"
U = U_
SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 15.7 uses one powerful idea.", O, 300),
                L("If you differentiate something in part a, part b is that derivative read backwards.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. If d by d x of F is f, then the integral of f is F, plus c.", K, 600),
                L("Two. The product, quotient and chain rules from Chapters 12 and 14 do part a.", O, 600),
                L("Three. If part b is k times part a's derivative, the answer is k times the function.", K, 600),
                L("Four. If part a gives two terms, move the one you can already integrate across.", O, 1000)]),
 ("scale", 0.4, [L("Concept one: find the multiple.", O, 500),
                 L("Part a: differentiate x squared plus one, cubed.", O, 400),
                 L("By the chain rule: three times the bracket squared, times two x. That is six x, times x squared plus one, squared.", A, 400),
                 L("Part b asks for the integral of x times x squared plus one, squared.", O, 400),
                 L("That is exactly one sixth of part a's answer.", K, 400),
                 L("So the integral is one sixth of x squared plus one, cubed, plus c.", A, 700),
                 L("Atul Sir's expert tip: write part b's integrand next to part a's answer. The number between them is your k.", K, 1100)]),
 ("rearrange", 0.4, [L("Concept two: rearrange when part a has two terms.", O, 500),
                     L("Part a: differentiate x e to the three x. The product rule gives e to the three x, plus three x e to the three x.", A, 400),
                     L("Integrate both sides: x e to the three x equals the integral of e to the three x, plus three times the integral we want.", K, 500),
                     L("We can already integrate e to the three x: it is a third e to the three x.", A, 400),
                     L("Move it across and divide by three: a third x e to the three x, minus a ninth e to the three x, plus c.", A, 700),
                     L("Atul Sir's expert tip: keep the integral you want on one side, and everything you know on the other.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one, two and ten: part b is often a multiple of part a.", O, 700),
                 L("Questions three, eleven, twelve and thirteen: rearrange when part a gives two terms.", O, 700),
                 L("Question four: check the powers in parts a and b before you start.", O, 700),
                 L("Questions five, six, nine and fourteen: tidy part a into one fraction first.", O, 700),
                 L("Every part b: add plus c.", O, 700),
                 L("And a Question Alert on question four. Part a gives a derivative over x squared, but part b has x cubed. Check with your teacher which power is meant.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
BR_ = [N_("("), X_, U("2"), N_(" + 1)")]
SCL = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[N_("a:   d/d"), X_, N_(" "), *BR_, U("3")], s=48),
 dict(k='m', c=2, d=.2, at=(160, 350), m=[N_("= 3"), *BR_, U("2"), N_(" × 2"), X_, N_("  =  6"), X_, *BR_, U("2")], s=48, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 470), m=[N_("b:   "), INT, N_(" "), X_, *BR_, U("2"), *DX], s=48),
 dict(k='mint', c=4, d=.2, box=(160, 560, 1300, 645), m=[X_, *BR_, U("2"), N_("  is  1/6  of  6"), X_, *BR_, U("2")], s=40),
 dict(k='pill', c=5, d=.3, box=(160, 700, 1200, 795), m=[N_("= 1/6 "), *BR_, U("3"), N_(" + "), I_("c")], s=46),
]
E3 = [N_("e"), V_("3x")]
REA = [
 dict(k='m', c=1, d=.2, at=(160, 250), m=[N_("a:   d/d"), X_, N_(" ("), X_, *E3, N_(") = "), *E3, N_(" + 3"), X_, *E3], s=46),
 dict(k='m', c=2, d=.2, at=(160, 370), m=[X_, *E3, N_(" = "), INT, N_(" "), *E3, *DX, N_(" + 3 "), INT, N_(" "), X_, *E3, *DX], s=46, col=TURQ),
 dict(k='m', c=3, d=.2, at=(160, 490), m=[INT, N_(" "), *E3, *DX, N_(" = ⅓".replace("⅓", "1/3 ")), *E3], s=44),
 dict(k='pill', c=4, d=.3, box=(160, 620, 1500, 715), m=[INT, N_(" "), X_, *E3, *DX, N_(" = 1/3 "), X_, *E3, N_(M + "1/9 "), *E3, N_(" + "), I_("c")], s=44),
]
CARDS = [("Q 1, 2, 10", "C8", [[N_("Part b is often a multiple of part a.")]]),
         ("Q 3, 11–13", "C8", [[N_("Rearrange when part a gives two terms.")]]),
         ("Q 4", None, [[N_("Check the powers in a and b before you start.")]]),
         ("Q 5, 6, 9, 14", None, [[N_("Tidy part a into one fraction first.")]]),
         ("Q 1–14", None, [[N_("Add + "), I_("c"), N_(" in every part b.")]])]
FLAGS = [("Q 4", [[N_("Part a gives a derivative over "), X_, U("2"), N_(", but part b")], [N_("has "), X_, U("3"), N_(". Check with your teacher.")]])]
base.MAPROWS = [("Find the multiple", "Q 1, 2, 5, 6, 8, 9, 10"), ("Rearrange two terms", "Q 3, 7, 11, 12, 13, 14"), ("Question Alert", "Q 4")]
NEED = [("The key fact", [N_("d/d"), X_, N_("(F) = f  gives")], [INT, N_(" f d"), X_, N_(" = F + "), I_("c")]),
        ("Part a", [N_("product, quotient")], [N_("and chain rules")]),
        ("Multiples", [N_("b = "), I_("k"), N_(" × a's derivative")], [N_("answer: "), I_("k"), N_(" × F")]),
        ("Rearrange", [N_("move the term you")], [N_("can integrate")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Part b is part a", "read backwards."), ["Find the multiple", "Rearrange"]),
            need=need_scene(NEED),
            scale=steps_scene("CONCEPT 1", ("Find the ", "multiple"), SCL, rout=[(1, 0), (4, 0), (4, 1.5), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "the number between part b and part a is your k.")),
            rearrange=steps_scene("CONCEPT 2", ("Rearrange ", "two terms"), REA, rout=[(1, 0), (2, 0), (3, 0), (4, 0)], tip_=(5, "Atul Sir's expert tip:", "keep the integral you want on one side.")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "\"Exercise 15.7 · Further indefinite integration\"; chips: Find the multiple · Rearrange."),
 "need": ("What you need to know", "the four ① cards: the key fact; part a rules; multiples; rearrange."),
 "scale": ("Concept 1: find the multiple (Q 1, 2, 5, 6, 8–10)", "d/dx(x² + 1)³ = 6x(x² + 1)²; ∫x(x² + 1)² dx is 1/6 of it; pill (1/6)(x² + 1)³ + c. Routine chips DIFFERENTIATE, COMPARE, SCALE, WRITE."),
 "rearrange": ("Concept 2: rearrange two terms (Q 3, 7, 11–14)", "d/dx(x e^3x) = e^3x + 3x e^3x; integrate both sides; ∫e^3x dx = (1/3)e^3x; pill ∫x e^3x dx = (1/3)x e^3x − (1/9)e^3x + c."),
 "watch": ("Watch out! (caution style)", "five cream cards with amber bars (C8 twice), then the red-flag Question Alert card for Q 4, worded as in the guide."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 15.7\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex15.7_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and Worked examples 10 to 12, and is not the Try-one-first warm-up (x√(2x + 1)) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers. The Q 4 Question Alert is shown with the guide's red flag.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "d/dx(x² + 1)³ = 6x(x² + 1)², so ∫x(x² + 1)² dx = (1/6)(x² + 1)³ + c. d/dx(x e^3x) = e^3x + 3x e^3x, so ∫x e^3x dx = (1/3)x e^3x − (1/9)e^3x + c.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex15.7_lecture_v1.mp4")
