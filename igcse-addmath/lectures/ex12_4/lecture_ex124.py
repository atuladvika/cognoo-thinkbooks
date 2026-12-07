"""Exercise 12.4 (the quotient rule): concept-led lecture, built with ../lec12.py. Script written from the same data
(IGCSE_AddMath_Ex12.4_lecture_script.md). Worked examples are outside the exercise, the warm-up ((2x + 1)/(x - 3) at (4, 9))
and the opener's Watch out! examples."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["NAME", "DIFFERENTIATE", "ORDER", "SIMPLIFY"]
EX, TITLE_ = "12.4", "The quotient rule"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.4 is about one expression divided by another.", O, 300),
                L("The quotient rule differentiates a fraction.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. If y equals u over v, then d y by d x is v d u by d x, minus u d v by d x, all over v squared.", K, 600),
                L("Two. In words: bottom times derivative of top, minus top times derivative of bottom, over bottom squared.", O, 600),
                L("Three. With a root, use the chain rule, then multiply the top and bottom to clear the fractions.", O, 600),
                L("Four. You can also write u over v as u times v to the minus one, and use the product rule.", O, 1000)]),
 ("idea", 0.4, [L("Why does the order matter?", Q, 1500), L("Think of a fraction as a share.", O, 400),
                L("When the top grows, the share grows.", O, 300), L("When the bottom grows, the share shrinks.", O, 500),
                L("So the change from the top comes first, with a plus. The change from the bottom comes second, with a minus.", K, 600),
                L("Bottom, d top, minus top, d bottom, all over bottom squared.", K, 1000)]),
 ("quot", 0.4, [L("Concept one: the quotient rule.", O, 500), L("Take three x minus one, over two x plus five.", O, 400),
                L("Name them: u is the top, v is the bottom.", A, 300), L("d u by d x is three. d v by d x is two.", A, 400),
                L("Bottom times three, minus top times two.", K, 300),
                L("Six x plus fifteen, minus six x plus two. The x terms cancel.", A, 400),
                L("So the answer is seventeen, over two x plus five, squared.", A, 600),
                L("Swap the two terms on top, and the sign of your answer flips. Keep the order.", K, 600),
                L("Now x squared, over x plus three.", O, 300),
                L("x plus three, times two x, minus x squared, times one.", A, 300),
                L("The top simplifies to x squared plus six x. Keep the bottom as a square.", A, 400),
                L("x, times x plus six, over x plus three, squared.", A, 700),
                L("Atul Sir's expert tip: bottom first, and never expand the bottom.", K, 1100)]),
 ("root", 0.4, [L("Concept two: a root in the fraction.", O, 500), L("Take x plus one, over root x.", O, 400),
                L("The bottom is x to the power one half. Its derivative is a half, times x to the minus one half.", A, 400),
                L("Root x, times one, minus x plus one, times one over two root x, all over x.", A, 500),
                L("There is a small fraction inside. Multiply the top and the bottom by two root x.", K, 400),
                L("Two x, minus x minus one, is x minus one.", A, 300),
                L("So the answer is x minus one, over two x root x.", A, 700),
                L("Atul Sir's expert tip: clear the small fractions by multiplying the top and the bottom.", K, 1100)]),
 ("zero", 0.4, [L("Concept three: where is the gradient zero?", O, 500), L("Take x squared plus nine, over x.", O, 400),
                L("The quotient rule gives x squared minus nine, over x squared.", A, 400),
                L("A fraction is zero only when its top is zero.", K, 400),
                L("So x squared is nine: x is three or minus three.", A, 400),
                L("A point needs y too. Put each x into the curve: three, six, and minus three, minus six.", O, 600),
                L("The graph is flat at both points.", O, 700),
                L("Atul Sir's expert tip: set the top to zero, then find y from the curve.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to eight: the order on top matters. v d u by d x first, then minus u d v by d x.", O, 700),
                 L("Questions one to seven: expand the top, but keep the bottom as a square.", O, 700),
                 L("Question one g: a number on top has derivative zero.", O, 700),
                 L("Questions five, six and seven: with a root, use the chain rule, then clear the fraction.", O, 700),
                 L("Questions two, four and six: differentiate first, then put in the x-coordinate.", O, 700),
                 L("Questions three, seven and eight: coordinates need both x and y.", O, 800),
                 L("And one red flag. Question eight is a challenge: first make y the subject of the curve's equation.", K, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
U, V, X_, Y_ = I_("u"), I_("v"), I_("x"), I_("y")
M = " " + MINUS + " "
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("Why does the "), BT("order matter?")])
    lay = layer(); d = ImageDraw.Draw(lay)
    if t > c[1][0] - .2:
        frac(d, 300, 300, [N_("top")], [N_("bottom")], 70); d.text((560, 392), "=  a share", font=F("Bold", 56), fill=TURQ, anchor="lm")
        comp(fr, lay, appear(t, c[1][0] - .2))
    for k_, (cue, txt, up) in enumerate([(2, "top grows", True), (3, "bottom grows", False)]):
        u = appear(t, c[cue][0])
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); x0 = 260 + 700 * k_
        rrect(d, (x0, 520, x0 + 620, 820), fill=CARD + (240,), outline=(TURQ if up else RED) + (255,), w=3)
        d.text((x0 + 40, 560), txt, font=F("Bold", 38), fill=WHITE)
        h = 60 + 120 * ease((t - c[cue][0] - .3) / 1.2) if up else 180 - 120 * ease((t - c[cue][0] - .3) / 1.2)
        d.rectangle((x0 + 420, 790 - h, x0 + 520, 790), fill=(TURQ if up else RED) + (255,))
        d.text((x0 + 40, 640), "the share " + ("grows: +" if up else "shrinks: " + MINUS), font=F("Medium", 34), fill=TURQ if up else RED)
        comp(fr, lay, u)
    u = appear(t, c[5][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (260, 870, 1660, 960), fill=TURQ + (255,), r=45)
        mtext(d, 300, 884, [N_("bottom × d(top)"), N_(M), N_("top × d(bottom)"), N_(",  over bottom"), U_("2")], 42, INK); comp(fr, lay, u)

def fl(pre, top, bot, post=None):   # helper for fraction items
    return dict(pre=pre, top=top, bot=bot, post=post or [])
QUOT = [
 dict(k='f', c=1, at=(150, 250), s=56, **fl([Y_, N_(" = ")], [N_("3"), X_, N_(M + "1")], [N_("2"), X_, N_(" + 5")])),
 dict(k='panel', c=2, box=(820, 190, 1300, 360)), dict(k='m', c=2, d=.2, at=(860, 210), m=[U, N_(" = 3"), X_, N_(M + "1")]),
 dict(k='m', c=3, at=(860, 285), m=[N_("d"), U, N_("/d"), X_, N_(" = 3")], col=TURQ),
 dict(k='panel', c=2, d=.8, box=(1340, 190, 1810, 360)), dict(k='m', c=2, d=1.0, at=(1380, 210), m=[V, N_(" = 2"), X_, N_(" + 5")]),
 dict(k='m', c=3, d=1.2, at=(1380, 285), m=[N_("d"), V, N_("/d"), X_, N_(" = 2")], col=TURQ),
 dict(k='f', c=4, at=(150, 480), s=46, **fl(DYDX + [N_(" = ")], [N_("(2"), X_, N_(" + 5)(3)" + M + "(3"), X_, N_(M + "1)(2)")], [N_("(2"), X_, N_(" + 5)"), U_("2")])),
 dict(k='f', c=5, d=.4, at=(150, 650), s=46, **fl([N_("= ")], [N_("6"), X_, N_(" + 15" + M + "6"), X_, N_(" + 2")], [N_("(2"), X_, N_(" + 5)"), U_("2")])),
 dict(k='pill', c=6, box=(900, 610, 1500, 720), m=[N_("17 / (2"), X_, N_(" + 5)"), U_("2")], s=44),
 dict(k='red', c=7, box=(150, 790, 1300, 870), text="swap the terms on top: the sign flips"),
 dict(k='f', c=8, p=1, at=(150, 250), s=56, **fl([Y_, N_(" = ")], [X_, U_("2")], [X_, N_(" + 3")])),
 dict(k='f', c=9, p=1, at=(150, 470), s=46, **fl(DYDX + [N_(" = ")], [N_("("), X_, N_(" + 3)(2"), X_, N_(")" + M), X_, U_("2"), N_("(1)")], [N_("("), X_, N_(" + 3)"), U_("2")])),
 dict(k='f', c=10, d=.3, p=1, at=(150, 650), s=46, **fl([N_("= ")], [X_, U_("2"), N_(" + 6"), X_], [N_("("), X_, N_(" + 3)"), U_("2")])),
 dict(k='mint', c=10, d=2.0, p=1, box=(820, 610, 1700, 690), m=[N_("keep the bottom as a square")], s=34),
 dict(k='pill', c=11, p=1, box=(150, 800, 800, 880), m=[X_, N_("("), X_, N_(" + 6) / ("), X_, N_(" + 3)"), U_("2")], s=42),
]
ROOT = [
 dict(k='f', c=1, at=(150, 250), s=56, **fl([Y_, N_(" = ")], [X_, N_(" + 1")], [([X_], "r")])),
 dict(k='m', c=2, at=(820, 220), m=[V, N_(" = "), X_, U_("½"), N_(",   d"), V, N_("/d"), X_, N_(" = ½"), X_, U_(MINUS + "½")], s=42, col=TURQ),
 dict(k='f', c=3, at=(150, 470), s=44, **fl(DYDX + [N_(" = ")], [([X_], "r"), N_("(1)" + M + "("), X_, N_(" + 1) × 1/(2"), ([X_], "r"), N_(")")], [X_])),
 dict(k='mint', c=4, box=(150, 600, 1300, 680), m=[N_("multiply the top and the bottom by 2"), ([X_], "r")], s=36),
 dict(k='f', c=5, at=(150, 790), s=46, **fl([N_("= ")], [N_("2"), X_, N_(M), X_, N_(M + "1")], [N_("2"), X_, ([X_], "r")])),
 dict(k='pill', c=6, box=(900, 760, 1500, 860), m=[N_("("), X_, N_(M + "1) / 2"), X_, ([X_], "r")], s=42),
]
fz = lambda x: x + 9 / x
ZERO = [
 dict(k='graph', c=1, ax=(470, 560, 60, 18, (-6.5, 6.5), (-14, 14), 2), ticks=[(-3, 0, MINUS + "3"), (3, 0, "3"), (0, 6, "6"), (0, -6, MINUS + "6")],
      curves=[(fz, .7, 6.4, 1, .3, None), (fz, -6.4, -.7, 1, .9, None)],
      dots=[(3, 6, 5, .5, "(3, 6)", "u"), (-3, -6, 5, 1.6, "(" + MINUS + "3, " + MINUS + "6)", "d")], segs=[(3, 6, 0, 1.2, 6, 0), (-3, -6, 0, 1.2, 6, .3)]),
 dict(k='f', c=1, d=.2, at=(980, 250), s=48, **fl([Y_, N_(" = ")], [X_, U_("2"), N_(" + 9")], [X_])),
 dict(k='f', c=2, d=.3, at=(980, 430), s=44, **fl(DYDX + [N_(" = ")], [X_, U_("2"), N_(M + "9")], [X_, U_("2")]), col=TURQ),
 dict(k='mint', c=3, box=(980, 540, 1810, 620), m=[N_("a fraction is 0 when its top is 0")], s=34),
 dict(k='m', c=4, at=(980, 660), m=[X_, U_("2"), N_(" = 9,   "), X_, N_(" = 3  or  " + MINUS + "3")], s=44),
 dict(k='pill', c=5, d=.5, box=(980, 760, 1700, 840), m=[N_("(3, 6)  and  (" + MINUS + "3, " + MINUS + "6)")], s=40),
]
CARDS = [("Q 1 to 8", "C8", [[N_("The order on top matters: "), V, N_(" d"), U, N_("/d"), X_, N_(M), U, N_(" d"), V, N_("/d"), X_, N_(".")]]),
         ("Q 1 to 7", None, [[N_("Expand the top, but keep the bottom as a square.")]]),
         ("Q 1 g", None, [[N_("A number on top has derivative 0.")]]),
         ("Q 5, 6, 7", "C1", [[N_("A root: chain rule, then clear the fraction.")]]),
         ("Q 2, 4, 6", "C5", [[N_("Differentiate first, then put in the "), X_, N_("-coordinate.")]]),
         ("Q 3, 7, 8", None, [[N_("Coordinates need both "), X_, N_(" and "), Y_, N_(".")]])]
FLAGC = ("Q 8", [[N_("Challenge: first make "), Y_, N_(" the subject of the curve's")], [N_("equation, a step not shown in this section.")]])
base.MAPROWS = [("The quotient rule, in order", "Q 1"), ("A root in the fraction", "Q 5, 6, 7"), ("Gradient at a point or zero", "Q 2, 3, 4, 7, 8")]
RULE = DYDX + [N_(" = ("), V, N_(" d"), U, N_("/d"), X_, N_(M), U, N_(" d"), V, N_("/d"), X_, N_(") ÷ "), V, U_("2")]
NEED = [("The quotient rule", [Y_, N_(" = "), U, N_(" / "), V], RULE),
        ("In words", [N_("bottom × d(top)" + M + "top × d(bottom)")], [N_("all over bottom"), U_("2")]),
        ("Roots", [N_("chain rule, then multiply the")], [N_("top and the bottom")]),
        ("Another way", [U, N_(" / "), V, N_(" = "), U, V, U_(MINUS + "1")], [N_("then the product rule")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("One expression divided by another,", "differentiated with the quotient rule."), ["Bottom first", "Roots", "Gradient zero"]),
            need=need_scene(NEED), idea=sc_idea,
            quot=steps_scene("CONCEPT 1", ("The quotient rule, ", "in order"), QUOT, parts=(0, 8), rout=[(2, 0), (3, 0), (4, 0), (5, 0)], tip_=(12, "Atul Sir's expert tip:", "bottom first, and never expand the bottom.")),
            root=steps_scene("CONCEPT 2", ("A root in ", "the fraction"), ROOT, rout=[(1, 1), (2, 0), (3, 0), (4, 0)], tip_=(7, "Atul Sir's expert tip:", "clear the small fractions: multiply the top and the bottom.")),
            zero=steps_scene("CONCEPT 3", ("Where is the gradient ", "zero?"), ZERO, tip_=(7, "Atul Sir's expert tip:", "set the top to zero, then find y from the curve.")),
            watch=watch_scene(EX, CARDS, FLAGC), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.4 · The quotient rule\"; chips: Bottom first · Roots · Gradient zero."),
 "need": ("What you need to know", "the four ① cards from the opener: the rule; the rule in words; roots (chain rule, then multiply top and bottom); u/v = u v⁻¹ and the product rule."),
 "idea": ("Why does the order matter? (animation)", "top/bottom = a share. Two cards: when the top grows, a turquoise bar rises ('+'); when the bottom grows, a red bar falls ('−'). The rule in words appears in a turquoise pill."),
 "quot": ("Concept 1: the quotient rule (Q 1)", "(3x − 1)/(2x + 5): u and v cards with their derivatives, the rule filled in, the x terms cancelling, 17/(2x + 5)². A red box: swap the terms and the sign flips. Then x²/(x + 3): the top simplifies to x² + 6x and the bottom stays squared. Routine chips NAME, DIFFERENTIATE, ORDER, SIMPLIFY light in turn."),
 "root": ("Concept 2: a root in the fraction (Q 5 to 7)", "(x + 1)/√x: v = x^½ and its derivative, the rule with a small fraction inside, 'multiply the top and the bottom by 2√x', then (x − 1)/(2x√x)."),
 "zero": ("Concept 3: gradient zero (Q 3)", "y = (x² + 9)/x drawn in two branches; dy/dx = (x² − 9)/x²; 'a fraction is 0 when its top is 0'; x = ±3 and the points (3, 6) and (−3, −6) glow with flat tangents."),
 "watch": ("Watch out! (caution style) and the Question Alert", "six cream cards with amber bars, question tags and caution IDs; then the red-flag card for Q 8, worded as in the guide."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.4 · The quotient rule\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.4_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise, and is not the Try-one-first warm-up ((2x + 1)/(x − 3) at (4, 9)) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS] + ["Red flag, Question Alert · Q 8 · Challenge: first make y the subject of the curve's equation, a step not shown in this section."],
                 base.MAPROWS, "(3x − 1)/(2x + 5) → 17/(2x + 5)²; x²/(x + 3) → x(x + 6)/(x + 3)²; (x + 1)/√x → (x − 1)/(2x√x); (x² + 9)/x → (x² − 9)/x², zero at x = ±3, points (3, 6) and (−3, −6).")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.4_lecture_v1.mp4")
