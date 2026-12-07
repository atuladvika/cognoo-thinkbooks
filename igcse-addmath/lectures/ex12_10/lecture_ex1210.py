"""Exercise 12.10 (practical maximum and minimum problems): concept-led lecture, built with ../lec12.py. Script written from the
same data (IGCSE_AddMath_Ex12.10_lecture_script.md). Worked examples are outside the exercise, the coursebook's Worked Examples 20
and 21, the warm-up (two numbers with product 36), the practice question (73885) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["ONE LETTER", "DIFFERENTIATE", "SOLVE", "NATURE"]
EX, TITLE_ = "12.10", "Practical maximum and minimum problems"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.10 puts stationary points to work.", O, 300),
                L("We find the largest area, or the smallest surface, in real shapes.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. Use the fixed fact, such as a perimeter or a volume, to write everything in one letter.", K, 600),
                L("Two. Set the derivative to zero and solve. Then put that value back in.", O, 600),
                L("Three. A negative second derivative means a maximum. A positive one means a minimum.", K, 600),
                L("Four. Have your area and volume formulas ready: the sector, the cylinder and the cone.", O, 1000)]),
 ("idea", 0.4, [L("Watch a rectangle with a fixed perimeter of twenty-four change its shape.", O, 500),
                L("As it changes, its area changes too. The graph follows the area.", O, 2500),
                L("Very thin rectangles hold very little. Somewhere in between, the area reaches its top value.", O, 600),
                L("At the top the graph is flat. d A by d x is zero. That is our stationary value.", K, 1100)]),
 ("letter", 0.4, [L("Concept one: one letter first.", O, 500),
                  L("A field is split into two pens. The whole fence, three lengths x and two lengths y, is a hundred and twenty metres. Find the largest area.", O, 500),
                  L("The fixed fact: three x plus two y is a hundred and twenty. So y is sixty, minus one and a half x.", K, 500),
                  L("Now the area has one letter. A equals x y, which is sixty x, minus one and a half x squared.", A, 400),
                  L("d A by d x is sixty minus three x. It is zero when x is twenty.", A, 400),
                  L("The second derivative is minus three: a maximum. Put x back in: y is thirty, and A is six hundred square metres.", A, 700),
                  L("Atul Sir's expert tip: the question asks for the area, so always put x back in.", K, 1100)]),
 ("surface", 0.4, [L("Concept two: volume and surface area.", O, 500),
                   L("An open box has a square base of side x centimetres, and a volume of thirty-two cubic centimetres. Find its smallest outer surface.", O, 500),
                   L("The fixed fact is the volume. x squared times h is thirty-two, so h is thirty-two over x squared.", K, 400),
                   L("The surface is the base and four sides: x squared, plus four x h. That is x squared, plus one hundred and twenty-eight over x.", A, 400),
                   L("d A by d x is two x, minus one hundred and twenty-eight over x squared. It is zero when x cubed is sixty-four. So x is four.", A, 400),
                   L("The second derivative is positive at x equals four. So the surface, forty-eight square centimetres, is a minimum.", A, 700),
                   L("Atul Sir's expert tip: not every answer is a maximum. Let the second derivative decide.", K, 1100)]),
 ("sense", 0.4, [L("Concept three: keep the root that makes sense.", O, 500),
                 L("A square sheet of side twelve centimetres has a square of side x cut from each corner. It is folded into an open box.", O, 400),
                 L("The base is twelve minus two x, so V equals x, times twelve minus two x, squared.", K, 400),
                 L("d V by d x is twelve, times x minus two, times x minus six. So x is two, or six.", A, 500),
                 L("But if x is six, the base is twelve minus twelve. Zero. No box at all! So x is two.", K, 500),
                 L("The second derivative is minus forty-eight at x equals two. A maximum: one hundred and twenty-eight cubic centimetres.", A, 700),
                 L("Atul Sir's expert tip: before you choose a root, ask: can this length really happen?", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to thirteen: use the fixed fact to remove one letter.", O, 700),
                 L("Questions three to thirteen: check the nature. Not every answer is a maximum.", O, 700),
                 L("In most questions, the stationary value is the value of A or V, not of x.", O, 700),
                 L("Questions seven, nine, eleven and thirteen: keep only lengths that make sense.", O, 700),
                 L("Questions six, and eight to thirteen: pi is a number. Pi plus four is about seven point one four.", O, 800),
                 L("Two red flags. Question three c says maximum value. Find the stationary value, then let the second derivative name it.", K, 700),
                 L("Question nine prints the hemisphere's radius as r metres, but the cylinder's as r centimetres. Take both in centimetres.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_, H_, A_, V_ = I_("x"), I_("y"), I_("h"), I_("A"), I_("V")
M = " " + MINUS + " "
DA = [N_("d"), A_, N_("/d"), X_]; DV = [N_("d"), V_, N_("/d"), X_]
D2A = [N_("d"), U_("2"), A_, N_("/d"), X_, U_("2")]; D2V = [N_("d"), U_("2"), V_, N_("/d"), X_, U_("2")]

def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("The best shape has a "), BT("flat top")])
    t1 = c[1][0]
    if t < t1: w = 6 + 5 * math.sin(2 * math.pi * min(0, t - t1) / 6)
    elif t < c[3][0]: w = 6 + 5 * math.sin(2 * math.pi * (t - t1) / 6)
    else:
        w0 = 6 + 5 * math.sin(2 * math.pi * (c[3][0] - t1) / 6); w = w0 + (6 - w0) * ease((t - c[3][0]) / 1.2)
    hgt = 12 - w; u = appear(t, c[0][0])
    lay = layer(); d = ImageDraw.Draw(lay); s = 42; cx, cy = 470, 560
    x0, x1, y0, y1 = cx - w * s / 2, cx + w * s / 2, cy - hgt * s / 2, cy + hgt * s / 2
    d.rectangle((x0, y0, x1, y1), fill=TURQ + (70,), outline=TURQ + (255,), width=5)
    d.text((cx, y1 + 22), f"{w:.1f}".replace(".0", ""), font=F("Medium", 32), fill=WHITE, anchor="mt")
    d.text((x1 + 18, cy), f"{hgt:.1f}".replace(".0", ""), font=F("Medium", 32), fill=WHITE, anchor="lm")
    d.text((470, 215), "perimeter 24", font=F("Bold", 34), fill=TURQ, anchor="mm")
    comp(fr, lay, u)
    if t > t1 - .2:
        A = Axes(1060, 860, 58, 15, (0, 12), (0, 40), step=10); fl = layer(); A.draw(fl, appear(t, t1 - .2), [(6, 0, "6"), (12, 0, "12"), (0, 36, "36")])
        A.curve(fl, lambda v: v * (12 - v), 0, 12, ease((t - t1) / 1.5))
        if t > t1 + 1.2: A.dot(fl, w, w * (12 - w), 1)
        if t > c[3][0] + 1.2: seg(A, fl, 6, 36, 0, 2.2, col=WHITE, w=4)
        dd = ImageDraw.Draw(fl); dd.text((1060 + 6 * 58, 860 + 60), "width", font=F("Medium", 28), fill=DIM, anchor="mm")
        dd.text((1040, 600), "area", font=F("Medium", 28), fill=DIM, anchor="rm"); comp(fr, fl, 1)
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1200, 205, 1810, 275), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((1230, 240), f"area = {w * (12 - w):.1f}", font=F("Bold", 34), fill=WHITE, anchor="lm"); comp(fr, lay, appear(t, t1 + 1.2))
    v = appear(t, c[3][0] + .4)
    if v > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1200, 960, 1810, 1035), fill=TURQ + (255,), r=38)
        mtext(d, 1260, 975, DA + [N_(" = 0  at the top")], 38, INK); comp(fr, lay, v)

def pens(fr, t, D, c):   # concept 1 diagram: a field split into two pens, three fences x and two fences y
    u = appear(t, c[1][0] + .2)
    if u <= 0 or t > c[6][0] + 30: return
    lay = layer(); d = ImageDraw.Draw(lay)
    d.rectangle((150, 330, 750, 650), fill=TURQ + (45,))
    for xx in (150, 450, 750): d.line((xx, 330, xx, 650), fill=TURQ + (255,), width=7)
    for yy in (330, 650): d.line((150, yy, 750, yy), fill=WHITE + (255,), width=7)
    for xx in (150, 450, 750): d.text((xx + (-22 if xx == 150 else 22), 490), "x", font=F("BoldItalic", 40), fill=TURQ, anchor="rm" if xx == 150 else "lm")
    d.text((450, 300), "y", font=F("BoldItalic", 40), fill=WHITE, anchor="mb"); d.text((450, 678), "y", font=F("BoldItalic", 40), fill=WHITE, anchor="mt")
    d.text((450, 790), "120 m of fence", font=F("Bold", 34), fill=DIM, anchor="mm")
    comp(fr, lay, u)
def with_extra(sc_, extra):
    def f(fr, t, D, c): sc_(fr, t, D, c); extra(fr, t, D, c)
    return f

LETTER = [
 dict(k='m', c=2, d=.1, at=(900, 240), m=[N_("3"), X_, N_(" + 2"), Y_, N_(" = 120")], s=44),
 dict(k='m', c=2, d=2.6, at=(900, 320), m=[Y_, N_(" = 60" + M + "1.5"), X_], s=44, col=TURQ),
 dict(k='m', c=3, d=.2, at=(900, 420), m=[A_, N_(" = "), X_, Y_, N_(" = 60"), X_, N_(M + "1.5"), X_, U_("2")], s=44),
 dict(k='m', c=4, d=.2, at=(900, 520), m=DA + [N_(" = 60" + M + "3"), X_, N_(" = 0")], s=42),
 dict(k='m', c=4, d=2.4, at=(900, 590), m=[X_, N_(" = 20")], s=42, col=TURQ),
 dict(k='mint', c=5, d=.1, box=(900, 680, 1810, 755), m=D2A + [N_(" = " + MINUS + "3 < 0,  maximum")], s=36),
 dict(k='pill', c=5, d=3.2, box=(900, 785, 1810, 860), m=[A_, N_(" = 20 × 30 = 600 m"), U_("2")], s=38),
]
fs = lambda v: v * v + 128 / v
SURFACE = [
 dict(k='graph', c=3, d=.3, ax=(170, 840, 80, 5.6, (0, 8.6), (0, 100), 20), ticks=[(4, 0, "4"), (8, 0, "8"), (0, 48, "48")],
      curves=[(fs, 1.4, 8.5, 3, .5, None)], dots=[(4, 48, 4, 2.0, "(4, 48)", "d")], segs=[(4, 48, 0, 1.0, 4, 2.0)]),
 dict(k='m', c=1, d=.3, at=(900, 215), m=[N_("open box: base "), X_, N_(" by "), X_, N_(", volume 32")], s=38, col=DIM),
 dict(k='f', c=2, d=.2, at=(900, 330), pre=[X_, U_("2"), H_, N_(" = 32,   so   "), H_, N_(" = ")], top=[N_("32")], bot=[X_, U_("2")], s=42, col=TURQ),
 dict(k='m', c=3, d=.2, at=(900, 440), m=[A_, N_(" = "), X_, U_("2"), N_(" + 4"), X_, H_], s=42),
 dict(k='f', c=3, d=3.0, at=(1240, 440), pre=[N_("= "), X_, U_("2"), N_(" + ")], top=[N_("128")], bot=[X_], s=42, col=TURQ),
 dict(k='f', c=4, d=.2, at=(900, 560), pre=DA + [N_(" = 2"), X_, N_(M)], top=[N_("128")], bot=[X_, U_("2")], s=42),
 dict(k='m', c=4, d=3.4, at=(900, 645), m=[X_, U_("3"), N_(" = 64,   "), X_, N_(" = 4")], s=42, col=TURQ),
 dict(k='f', c=5, d=.1, at=(900, 745), pre=D2A + [N_(" = 2 + ")], top=[N_("256")], bot=[X_, U_("3")], s=40),
 dict(k='pill', c=5, d=2.6, box=(900, 850, 1810, 925), m=[N_("positive:  "), A_, N_(" = 48 is a minimum")], s=36),
]
fv = lambda v: v * (12 - 2 * v) ** 2
SENSE = [
 dict(k='graph', c=2, d=.3, ax=(200, 830, 105, 3.9, (0, 6.4), (0, 140), 20), ticks=[(2, 0, "2"), (6, 0, "6"), (0, 128, "128")],
      curves=[(fv, 0, 6.2, 2, .5, None)], dots=[(2, 128, 5, 2.5, "(2, 128)", "u"), (6, 0, 4, 1.0, None, "u")], segs=[(2, 128, 0, .8, 5, 2.5)]),
 dict(k='m', c=1, d=.3, at=(900, 215), m=[N_("12 cm square, cut "), X_, N_(" from each corner")], s=38, col=DIM),
 dict(k='m', c=2, d=.2, at=(900, 310), m=[V_, N_(" = "), X_, N_("(12" + M + "2"), X_, N_(")"), U_("2")], s=44, col=TURQ),
 dict(k='m', c=3, d=.2, at=(900, 400), m=DV + [N_(" = 12"), X_, U_("2"), N_(M + "96"), X_, N_(" + 144")], s=40),
 dict(k='m', c=3, d=2.4, at=(1110, 470), m=[N_("= 12("), X_, N_(M + "2)("), X_, N_(M + "6)")], s=40, col=TURQ),
 dict(k='red', c=4, d=.1, box=(900, 560, 1810, 630), text="x = 6: the base is 0. No box!", s=34),
 dict(k='mint', c=4, d=3.0, box=(900, 650, 1810, 720), m=[N_("so  "), X_, N_(" = 2")], s=36),
 dict(k='m', c=5, d=.1, at=(900, 750), m=D2V + [N_(" = 24"), X_, N_(M + "96 = " + MINUS + "48")], s=40),
 dict(k='pill', c=5, d=3.2, box=(900, 840, 1810, 915), m=[N_("maximum:  "), V_, N_(" = 128 cm"), U_("3")], s=36),
]
CARDS = [("Q 1 to 13", None, [[N_("Use the fixed fact to remove one letter.")]]),
         ("Q 3 to 13", "C12", [[N_("Check the nature: not every answer is a maximum.")]]),
         ("Q 1, 2, 5, 6, 8, 10, 12, 13", None, [[N_("The stationary value is the value of "), A_, N_(" or "), V_, N_(".")]]),
         ("Q 7, 9, 11, 13", None, [[N_("Keep only lengths that make sense.")]]),
         ("Q 6, 8 to 13", None, [[N_("π is a number, not a letter to solve for.")]])]
FLAGS = [("Q 3", [[N_("Part c says “maximum value of "), A_, N_("”. Check its")], [N_("nature with the second derivative first.")]]),
         ("Q 9", [[N_("The hemisphere’s radius is printed as "), I_("r"), N_(" m, the")], [N_("cylinder’s as "), I_("r"), N_(" cm. Take both as "), I_("r"), N_(" cm.")]])]
base.MAPROWS = [("One letter, then the area", "Q 1, 2, 5, 6, 7, 10"), ("Volume and surface area", "Q 3, 4, 8, 9, 11"), ("The root that makes sense", "Q 7, 9, 11, 12, 13")]
NEED = [("One letter", [N_("use the fixed fact")], [N_("to write "), Y_, N_(" in terms of "), X_]),
        ("Stationary value", DA + [N_(" = 0:  solve")], [N_("then put "), X_, N_(" back into "), A_]),
        ("Nature", [N_("second derivative < 0: maximum")], [N_("second derivative > 0: minimum")]),
        ("Formulas", [N_("arc "), I_("r"), ("θ", "s"), N_(",  sector ½"), I_("r"), U_("2"), ("θ", "s")], [N_("cylinder π"), I_("r"), U_("2"), H_, N_(",  cone (1/3)π"), I_("r"), U_("2"), H_])]
DRAW = dict(open=open_scene(EX, "Practical max and min", ("Practical problems:", "the largest or the smallest value."), ["One letter", "Volume and surface", "Sensible roots"]),
            need=need_scene(NEED), idea=sc_idea,
            letter=with_extra(steps_scene("CONCEPT 1", ("One letter ", "first"), LETTER, rout=[(2, 2.6), (4, 0), (4, 2.4), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "the question asks for the area, so always put x back in.")), pens),
            surface=steps_scene("CONCEPT 2", ("Volume and ", "surface area"), SURFACE, rout=[(2, 0), (4, 0), (4, 3.4), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "not every answer is a maximum. Let the second derivative decide.")),
            sense=steps_scene("CONCEPT 3", ("The root that ", "makes sense"), SENSE, rout=[(2, 0), (3, 0), (4, 0), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "before you choose a root, ask: can this length really happen?")),
            watch=watch_scene(EX, CARDS, FLAGS), turn=base.sc_turn, end=end_scene(EX, "Practical max and min"))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.10 · Practical max and min\"; chips: One letter · Volume and surface · Sensible roots."),
 "need": ("What you need to know", "the four ① cards from the opener: one letter; stationary value; nature; formulas (arc rθ, sector ½r²θ, cylinder πr²h, cone (1/3)πr²h)."),
 "idea": ("The best shape has a flat top (animation)", "a rectangle of perimeter 24 stretches and squeezes; beside it the graph of area against width, A = w(12 − w), with a dot following the shape. The rectangle settles at the top, where a flat tangent appears and 'dA/dx = 0 at the top'."),
 "letter": ("Concept 1: one letter first (Q 1, 2, 5, 6, 7, 10)", "a field split into two pens (three fences x, two fences y, 120 m in all): 3x + 2y = 120, y = 60 − 1.5x; A = 60x − 1.5x²; dA/dx = 60 − 3x = 0 at x = 20; d²A/dx² = −3, maximum; A = 20 × 30 = 600 m². Routine chips light in turn."),
 "surface": ("Concept 2: volume and surface area (Q 3, 4, 8, 9, 11)", "open box, square base x, volume 32: h = 32/x²; A = x² + 4xh = x² + 128/x, drawn as a graph with its lowest point (4, 48); dA/dx = 2x − 128/x², x³ = 64, x = 4; d²A/dx² = 2 + 256/x³ > 0, minimum."),
 "sense": ("Concept 3: the root that makes sense (Q 7, 9, 11, 12, 13)", "a 12 cm square sheet with x cut from each corner: V = x(12 − 2x)², graph from 0 to 6; dV/dx = 12(x − 2)(x − 6); red box 'x = 6: the base is 0. No box!'; x = 2; d²V/dx² = −48, maximum V = 128 cm³."),
 "watch": ("Watch out! (caution style) and the Question Alerts", "five cream cards with amber bars and question tags (caution C12 on the nature); then two red-flag cards, Q 3 (part c says maximum) and Q 9 (r m and r cm), worded as in the guide."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.10 · Practical max and min\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.10_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise and the coursebook's Worked Examples 20 and 21, and is not the Try-one-first warm-up (two numbers with product 36), the practice question (73885) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS] +
                 ["Red flag, Question Alert · Q 3 · Part c says “maximum value of A”: check its nature with the second derivative first.",
                  "Red flag, Question Alert · Q 9 · The hemisphere’s radius is printed as r m, the cylinder’s as r cm: take both as r cm."],
                 base.MAPROWS, "Pens: 3x + 2y = 120, A = 60x − 1.5x², x = 20, y = 30, A = 600 (d²A/dx² = −3). Box: h = 32/x², A = x² + 128/x, x = 4, A = 48 (d²A/dx² = 6 > 0). Sheet: V = x(12 − 2x)², dV/dx = 12(x − 2)(x − 6), x = 2, V = 128 (d²V/dx² = −48). Idea: A = w(12 − w), top at w = 6, A = 36.")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.10_lecture_v1.mp4")
