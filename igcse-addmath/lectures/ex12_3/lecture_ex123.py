"""Exercise 12.3 (the product rule): concept-led lecture, built with ../lec12.py. Script written from the same data
(IGCSE_AddMath_Ex12.3_lecture_script.md). Worked examples are outside the exercise, the warm-up (x^2 (2x - 1)^3 at (1, 1))
and the opener's Watch out! examples."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["SPLIT", "DIFFERENTIATE", "COMBINE", "FACTORISE"]
EX, TITLE_ = "12.3", "The product rule"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.3 is about two expressions multiplied together.", O, 300),
                L("The product rule differentiates them in one go.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. If y equals u times v, then d y by d x is u, d v by d x, plus v, d u by d x.", K, 600),
                L("Two. In words: first times derivative of second, plus second times derivative of first.", O, 600),
                L("Three. A bracket to a power needs the chain rule.", O, 600),
                L("Four. Take out the common brackets to tidy your answer.", O, 1000)]),
 ("idea", 0.4, [L("Why does the product rule have two terms?", Q, 1500),
                L("Picture a rectangle, u wide and v tall. Its area is u times v.", O, 400),
                L("Now let both sides grow a little.", O, 400), L("The area grows by two strips.", K, 300),
                L("u times the change in v, and v times the change in u.", A, 400),
                L("The tiny corner is so small that we can ignore it.", O, 500),
                L("So the change in u v is u d v plus v d u. Two terms, one for each part.", K, 1000)]),
 ("prod", 0.4, [L("Concept one: the product rule.", O, 500), L("Take x cubed, times two x plus five.", O, 400),
                L("Split it: u is x cubed, and v is two x plus five.", A, 300), L("Their derivatives are three x squared, and two.", A, 400),
                L("Is the answer just three x squared times two?", Q, 1500), L("No. That misses a term.", K, 400),
                L("u times d v by d x, plus v times d u by d x.", K, 300),
                L("x cubed times two, plus two x plus five, times three x squared.", A, 400),
                L("That simplifies to eight x cubed plus fifteen x squared.", A, 700),
                L("Now x, times three x minus one, to the power four.", O, 300),
                L("d v by d x needs the chain rule: twelve, times three x minus one, cubed.", A, 300),
                L("So we get twelve x, times the bracket cubed, plus the bracket to the power four.", A, 400),
                L("Both terms share three x minus one, cubed. Take it out.", K, 300),
                L("The answer is three x minus one, cubed, times fifteen x minus one.", A, 700),
                L("Atul Sir's expert tip: two parts, two terms. Then factorise.", K, 1100)]),
 ("zero", 0.4, [L("Concept two: the gradient at a point, or where it is zero.", O, 500),
                L("For a gradient at a point, tidy d y by d x, then put in x.", K, 500),
                L("Now, where is the gradient zero on x minus two, squared, times x plus one, cubed?", Q, 1500),
                L("The product rule gives two terms.", O, 300),
                L("Both contain x minus two, and x plus one, squared. Take them out.", A, 400),
                L("What is left is five x minus four.", A, 400), L("A product is zero when one of its factors is zero.", K, 400),
                L("So x is two, minus one, or four fifths.", A, 600), L("Look at the graph: the curve is flat at each of them.", O, 700),
                L("Atul Sir's expert tip: factorise first, then set each factor to zero.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to six: two terms. Never just multiply the two derivatives.", O, 700),
                 L("Question one c, d, h, j to l, and questions three and five: use the chain rule for a bracket to a power.", O, 700),
                 L("Question one e to h, and questions two and six: write roots as powers first.", O, 700),
                 L("Question one c, k and l, and question five: take out the common brackets.", O, 700),
                 L("Questions four, five and six: set each factor to zero. On the x-axis, y is zero.", O, 1000)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]

S_ = lambda s: ("" + s, "s")
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("Why "), BT("two terms?")])
    x0, y0, w0, h0 = 260, 330, 620, 420
    g = ease((t - c[2][0]) / 1.6); du, dv = 110 * g, 80 * g
    lay = layer(); d = ImageDraw.Draw(lay)
    if t > c[1][0] - .2:
        d.rectangle((x0, y0, x0 + w0, y0 + h0), fill=OCEAN + (255,))
        d.text((x0 + w0 / 2, y0 + h0 / 2), "uv", font=F("BoldItalic", 64), fill=WHITE, anchor="mm")
        d.text((x0 + w0 / 2, y0 + h0 + 40), "u", font=F("BoldItalic", 44), fill=WHITE, anchor="mm")
        d.text((x0 - 40, y0 + h0 / 2), "v", font=F("BoldItalic", 44), fill=WHITE, anchor="mm")
        if g > 0:
            d.rectangle((x0, y0 - dv, x0 + w0, y0), fill=TURQ + (255,))                 # top strip: u dv
            d.rectangle((x0 + w0, y0, x0 + w0 + du, y0 + h0), fill=TEAL + (200,))       # right strip: v du
            d.rectangle((x0 + w0, y0 - dv, x0 + w0 + du, y0), fill=(110, 130, 150, 255))  # corner
        comp(fr, lay, appear(t, c[1][0] - .2))
    if t > c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, x0 + w0 / 2 - 60, y0 - 70, [I_("u"), S_(" δ"), I_("v")], 40, INK)
        mtext(d, x0 + w0 + 14, y0 + h0 / 2 - 24, [I_("v"), S_("δ"), I_("u")], 36, INK); comp(fr, lay, appear(t, c[4][0]))
    if t > c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); d.text((x0 + w0 + du + 20, y0 - dv - 10), "tiny corner: ignore", font=F("Medium", 30), fill=DIM)
        comp(fr, lay, appear(t, c[5][0]))
    lay_text(fr, c[1][0] + 1.0, t, 1150, 330, [N_("area = "), I_("u"), I_("v")], 48)
    lay_text(fr, c[4][0] + .4, t, 1150, 440, [N_("change "), S_("≈"), N_(" "), I_("u"), S_("δ"), I_("v"), N_(" + "), I_("v"), S_("δ"), I_("u")], 48)
    u = appear(t, c[6][0] + .8)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1100, 560, 1840, 660), fill=TURQ + (255,), r=40)
        mtext(d, 1135, 575, [N_("d("), I_("uv"), N_(")/d"), I_("x"), N_(" = "), I_("u"), N_(" d"), I_("v"), N_("/d"), I_("x"), N_(" + "), I_("v"), N_(" d"), I_("u"), N_("/d"), I_("x")], 40, INK)
        comp(fr, lay, u)

U, V, X_ = I_("u"), I_("v"), I_("x")
RULE = DYDX + [N_(" = "), U, N_(" d"), V, N_("/d"), X_, N_(" + "), V, N_(" d"), U, N_("/d"), X_]
PROD = [
 dict(k='m', c=1, at=(150, 210), m=[I_("y"), N_(" = "), X_, U_("3"), N_("(2"), X_, N_(" + 5)")], s=56),
 dict(k='panel', c=2, box=(150, 320, 900, 500)), dict(k='m', c=2, d=.2, at=(190, 345), m=[U, N_(" = "), X_, U_("3")]),
 dict(k='m', c=3, at=(190, 420), m=[N_("d"), U, N_("/d"), X_, N_(" = 3"), X_, U_("2")], col=TURQ),
 dict(k='panel', c=2, d=1.0, box=(980, 320, 1770, 500)), dict(k='m', c=2, d=1.2, at=(1020, 345), m=[V, N_(" = 2"), X_, N_(" + 5")]),
 dict(k='m', c=3, d=1.2, at=(1020, 420), m=[N_("d"), V, N_("/d"), X_, N_(" = 2")], col=TURQ),
 dict(k='red', c=5, box=(150, 540, 1100, 620), text="3x² × 2: a term is missing"),
 dict(k='m', c=6, at=(150, 660), m=RULE, s=44, col=TURQ),
 dict(k='m', c=7, at=(150, 750), m=[N_("= "), X_, U_("3"), N_("(2) + (2"), X_, N_(" + 5)(3"), X_, U_("2"), N_(")")], s=44),
 dict(k='pill', c=8, d=.3, box=(150, 840, 760, 920), m=[N_("8"), X_, U_("3"), N_(" + 15"), X_, U_("2")], s=44),
 dict(k='m', c=9, p=1, at=(150, 210), m=[I_("y"), N_(" = "), X_, N_("(3"), X_, N_(" " + MINUS + " 1)"), U_("4")], s=56),
 dict(k='panel', c=9, d=.8, p=1, box=(150, 320, 900, 500)), dict(k='m', c=9, d=1.0, p=1, at=(190, 345), m=[U, N_(" = "), X_]),
 dict(k='m', c=9, d=1.6, p=1, at=(190, 420), m=[N_("d"), U, N_("/d"), X_, N_(" = 1")], col=TURQ),
 dict(k='panel', c=9, d=.8, p=1, box=(980, 320, 1770, 500)), dict(k='m', c=9, d=1.0, p=1, at=(1020, 345), m=[V, N_(" = (3"), X_, N_(" " + MINUS + " 1)"), U_("4")]),
 dict(k='m', c=10, d=.6, p=1, at=(1020, 420), m=[N_("d"), V, N_("/d"), X_, N_(" = 12(3"), X_, N_(" " + MINUS + " 1)"), U_("3")], col=TURQ),
 dict(k='m', c=11, p=1, at=(150, 560), m=DYDX + [N_(" = 12"), X_, N_("(3"), X_, N_(" " + MINUS + " 1)"), U_("3"), N_(" + (3"), X_, N_(" " + MINUS + " 1)"), U_("4")], s=44),
 dict(k='m', c=12, d=.8, p=1, at=(150, 660), m=[N_("= (3"), X_, N_(" " + MINUS + " 1)"), U_("3"), N_("(12"), X_, N_(" + 3"), X_, N_(" " + MINUS + " 1)")], s=44),
 dict(k='pill', c=13, d=.3, p=1, box=(150, 760, 900, 840), m=[N_("(3"), X_, N_(" " + MINUS + " 1)"), U_("3"), N_("(15"), X_, N_(" " + MINUS + " 1)")], s=44),
]
fz = lambda x: (x - 2) ** 2 * (x + 1) ** 3
ZERO = [
 dict(k='mint', c=1, box=(110, 180, 1100, 250), m=[N_("At a point: tidy d"), I_("y"), N_("/d"), X_, N_(", then put in "), X_, N_(".")], s=32),
 dict(k='graph', c=2, ax=(400, 780, 150, 26, (-1.8, 2.8), (-4, 17), 5), ticks=[(-1, 0, MINUS + "1"), (1, 0, "1"), (2, 0, "2"), (0, 10, "10")],
      curves=[(fz, -1.55, 2.55, 2, .3, None)], dots=[(2, 0, 7, .3, "2", "d"), (-1, 0, 7, .9, MINUS + "1", "u"), (.8, fz(.8), 7, 1.5, "4/5", "u")],
      segs=[(2, 0, 0, .5, 8, 0), (-1, 0, 0, .5, 8, .4), (.8, fz(.8), 0, .5, 8, .8)]),
 dict(k='m', c=2, d=.3, at=(950, 290), m=[I_("y"), N_(" = ("), X_, N_(" " + MINUS + " 2)"), U_("2"), N_("("), X_, N_(" + 1)"), U_("3")], s=44),
 dict(k='m', c=3, d=.3, at=(950, 380), m=DYDX + [N_(" = 2("), X_, N_(" " + MINUS + " 2)("), X_, N_(" + 1)"), U_("3"), N_(" + 3("), X_, N_(" " + MINUS + " 2)"), U_("2"), N_("("), X_, N_(" + 1)"), U_("2")], s=32),
 dict(k='m', c=4, d=.3, at=(950, 460), m=[N_("= ("), X_, N_(" " + MINUS + " 2)("), X_, N_(" + 1)"), U_("2"), N_("[2("), X_, N_(" + 1) + 3("), X_, N_(" " + MINUS + " 2)]")], s=34),
 dict(k='m', c=5, at=(950, 540), m=[N_("= ("), X_, N_(" " + MINUS + " 2)("), X_, N_(" + 1)"), U_("2"), N_("(5"), X_, N_(" " + MINUS + " 4)")], s=40, col=TURQ),
 dict(k='mint', c=6, box=(950, 630, 1810, 710), m=[N_("a product is 0 when a factor is 0")], s=34),
 dict(k='pill', c=7, box=(950, 750, 1500, 830), m=[X_, N_(" = 2,  " + MINUS + "1,  4/5")], s=40),
]
CARDS = [("Q 1 to 6", "C7", [[N_("Two terms: never just multiply the two derivatives.")]]),
         ("Q 1 c, d, h, j–l; Q 3, 5", "C6", [[N_("Use the chain rule for a bracket to a power.")]]),
         ("Q 1 e–h; Q 2, 6", "C1", [[N_("Write roots as powers first.")]]),
         ("Q 1 c, k, l; Q 5", None, [[N_("Take out the common brackets to tidy up.")]]),
         ("Q 4, 5, 6", None, [[N_("Set each factor to 0. On the "), X_, N_("-axis, "), I_("y"), N_(" = 0.")]])]
base.MAPROWS = [("The product rule, two terms", "Q 1"), ("Gradient at a point", "Q 2, 3, 4"), ("Gradient zero: factorise", "Q 5, 6")]
NEED = [("The product rule", [I_("y"), N_(" = "), U, V], RULE),
        ("In words", [N_("first × derivative of second")], [N_("+ second × derivative of first")]),
        ("Chain rule inside", [N_("a bracket to a power:")], [N_("use the chain rule")]),
        ("Tidy up", [N_("take out the common brackets")], None)]
DRAW = dict(open=open_scene(EX, TITLE_, ("Two expressions multiplied,", "differentiated in one go."), ["Two terms", "Chain rule inside", "Factorise"]),
            need=need_scene(NEED), idea=sc_idea,
            prod=steps_scene("CONCEPT 1", ("The product rule: ", "two terms"), PROD, parts=(0, 9), rout=[(2, 0), (3, 0), (6, 0), (12, 0)], tip_=(14, "Atul Sir's expert tip:", "two parts, two terms. Then factorise.")),
            zero=steps_scene("CONCEPT 2", ("Where is the gradient ", "zero?"), ZERO, tip_=(9, "Atul Sir's expert tip:", "factorise first, then set each factor to zero.")),
            watch=watch_scene(EX, CARDS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out at the right; \"Exercise 12.3 · The product rule\"; chips: Two terms · Chain rule inside · Factorise."),
 "need": ("What you need to know", "the four ① cards from the opener, one at a time: the rule y = uv → u dv/dx + v du/dx; the rule in words; the chain rule inside; tidy up by factorising."),
 "idea": ("Why two terms? (animation)", "a rectangle u wide and v tall (area uv). Both sides grow: a turquoise strip u δv on top and a teal strip v δu at the side; the tiny grey corner is labelled 'ignore'. The rule writes itself: d(uv)/dx = u dv/dx + v du/dx."),
 "prod": ("Concept 1: the product rule (Q 1)", "y = x³(2x + 5): u and v cards with their derivatives; a red box rejects 3x² × 2; the rule, the substitution and the answer 8x³ + 15x². Then y = x(3x − 1)⁴: dv/dx by the chain rule, two terms, the common bracket taken out: (3x − 1)³(15x − 1). Routine chips SPLIT, DIFFERENTIATE, COMBINE, FACTORISE light in turn."),
 "zero": ("Concept 2: gradient at a point, or zero (Q 2 to 6)", "a reminder card for a gradient at a point; then y = (x − 2)²(x + 1)³ drawn on a grid. dy/dx writes itself, is factorised to (x − 2)(x + 1)²(5x − 4); 'a product is 0 when a factor is 0'; x = 2, −1, 4/5 glow on the curve with flat tangents."),
 "watch": ("Watch out! (caution style)", "amber eye icon and heading; five cream cards with amber bars, question tags and caution IDs. Exercise 12.3 has no Question Alert."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.3 · The product rule\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.3_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise, and is not the Try-one-first warm-up (x²(2x − 1)³ at (1, 1)) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS], base.MAPROWS,
                 "x³(2x + 5) → 8x³ + 15x²; x(3x − 1)⁴ → 12x(3x − 1)³ + (3x − 1)⁴ = (3x − 1)³(15x − 1); (x − 2)²(x + 1)³ → (x − 2)(x + 1)²(5x − 4), zero at x = 2, −1, 4/5 (y = 8.40 at x = 0.8).")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.3_lecture_v1.mp4")
