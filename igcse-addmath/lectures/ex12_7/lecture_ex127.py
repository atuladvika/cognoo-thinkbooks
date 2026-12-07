"""Exercise 12.7 (rates of change): concept-led lecture, built with ../lec12.py. Script written from the same data
(IGCSE_AddMath_Ex12.7_lecture_script.md). Worked examples are outside the exercise, the warm-up (x^3 - 2x, rate 0.3, x = 2),
the practice question (59557) and the opener's Watch out! examples."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from lec12 import *
MY = os.path.dirname(os.path.abspath(__file__))
e1.ROUT[:] = ["LINK", "DIFFERENTIATE", "MOMENT", "SOLVE"]
EX, TITLE_ = "12.7", "Rates of change"

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("Exercise 12.7 is about things that change with time.", O, 300),
                L("The chain rule links one rate of change to another.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. A rate tells you how fast something changes with time, like d y by d t.", K, 600),
                L("Two. The chain rule: d y by d t equals d y by d x, times d x by d t.", K, 600),
                L("Three. To work backwards, divide: d x by d t equals d y by d t, divided by d y by d x.", O, 600),
                L("Four. Given y, an area or a volume, find x or r at that moment first.", O, 1000)]),
 ("idea", 0.4, [L("Imagine blowing up a balloon at a steady rate.", O, 400),
                L("The volume grows by the same amount every second.", O, 400),
                L("But watch the radius. It grows fast at first, then more and more slowly.", O, 1500),
                L("Why? A bigger balloon needs more air for each centimetre of radius.", K, 500),
                L("The chain rule links the two rates: d V by d t equals d V by d r, times d r by d t.", K, 1000)]),
 ("link", 0.4, [L("Concept one: linking two rates.", O, 500),
                L("Take y equals x cubed minus four x squared. x increases at zero point five units per second.", O, 400),
                L("How fast is y changing when x is three?", Q, 1500),
                L("Link the rates: d y by d t equals d y by d x, times d x by d t.", K, 400),
                L("d y by d x is three x squared minus eight x. At x equals three, that is three.", A, 400),
                L("So d y by d t is three times zero point five: one point five units per second.", A, 700),
                L("Atul Sir's expert tip: write the link first, then put in the numbers.", K, 1100)]),
 ("back", 0.4, [L("Concept two: working backwards, with shapes.", O, 500),
                L("A circle's area is increasing at twelve pi square centimetres per second.", O, 400),
                L("How fast is the radius increasing when the area is nine pi?", Q, 1500),
                L("First, the moment: an area of nine pi means r is three.", K, 400),
                L("A equals pi r squared, so d A by d r is two pi r: six pi at that moment.", A, 400),
                L("We want d r by d t, so divide: twelve pi over six pi, which is two centimetres per second.", A, 700),
                L("Atul Sir's expert tip: find the length at that moment first, then divide.", K, 1100)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one to fourteen: link the rates with the chain rule.", O, 700),
                 L("Questions four, eight, nine, eleven, thirteen and fourteen: to find d x by d t, divide by d y by d x.", O, 700),
                 L("Questions six, eight, nine and ten: given y, the area or the volume, find x or r first.", O, 700),
                 L("Questions two and seven: rewrite roots and fractions first.", O, 700),
                 L("Questions three, four and seven: a negative rate means a decrease.", O, 700),
                 L("Questions ten, twelve, thirteen and fourteen: keep pi exact.", O, 1000)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
X_, Y_, R_ = I_("x"), I_("y"), I_("r")
M = " " + MINUS + " "
def dt(*q_): return [N_("d")] + list(q_) + [N_("/d"), I_("t")]
def sc_idea(fr, t, D, c):
    hdr(fr, t, "THE BIG IDEA", [B("A steady volume, "), BT("a slowing radius")])
    t0, t1 = c[1][0], c[3][0] + 1.5
    s = max(0, min(1, (t - t0) / (t1 - t0))); V = 30 + 500 * s; r = (3 * V / (4 * math.pi)) ** (1 / 3); drdt = 50 / (4 * math.pi * r * r)
    lay = layer(); d = ImageDraw.Draw(lay); cx, cy, R = 600, 600, r * 52
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=OCEAN + (230,), outline=TURQ + (255,), width=5)
    d.line((cx, cy, cx + R, cy), fill=WHITE, width=3); d.text((cx + R / 2, cy - 14), "r", font=F("BoldItalic", 36), fill=WHITE, anchor="ms")
    d.line((cx, cy + R, cx, cy + R + 40), fill=(150, 170, 190), width=3)
    comp(fr, lay, appear(t, c[0][0]))
    lay = layer(); d = ImageDraw.Draw(lay)
    if t > c[1][0]:
        rrect(d, (1150, 280, 1810, 370), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        mtext(d, 1180, 297, dt(I_("V")) + [N_(" = 50 cm³/s  (steady)")], 38, TURQ)
    if t > c[2][0]:
        rrect(d, (1150, 400, 1810, 490), fill=CARD + (240,), outline=WHITE + (255,), w=3)
        mtext(d, 1180, 417, dt(R_) + [N_(f" = {drdt:.2f} cm/s")], 38)
        mtext(d, 1180, 520, [R_, N_(f" = {r:.2f} cm")], 34, DIM)
    comp(fr, lay, 1)
    u = appear(t, c[4][0] + .5)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (1150, 640, 1810, 730), fill=TURQ + (255,), r=45)
        mtext(d, 1185, 655, dt(I_("V")) + [N_(" = d"), I_("V"), N_("/d"), R_, N_(" × ")] + dt(R_), 42, INK); comp(fr, lay, u)

f1 = lambda x: x ** 3 - 4 * x * x
LINK = [
 dict(k='m', c=1, at=(150, 220), m=[Y_, N_(" = "), X_, U_("3"), N_(M + "4"), X_, U_("2"), N_(",    ")] + dt(X_) + [N_(" = 0.5")], s=46),
 dict(k='m', c=2, d=.2, at=(150, 310), m=[N_("find  ")] + dt(Y_) + [N_("  when  "), X_, N_(" = 3")], s=42, col=DIM),
 dict(k='pill', c=3, box=(150, 400, 900, 480), m=dt(Y_) + [N_(" = d"), Y_, N_("/d"), X_, N_(" × ")] + dt(X_), s=40),
 dict(k='m', c=4, d=.2, at=(150, 540), m=DYDX + [N_(" = 3"), X_, U_("2"), N_(M + "8"), X_], s=44),
 dict(k='m', c=4, d=2.2, at=(150, 630), m=[N_("at "), X_, N_(" = 3:   27" + M + "24 = 3")], s=44, col=TURQ),
 dict(k='m', c=5, d=.2, at=(150, 730), m=dt(Y_) + [N_(" = 3 × 0.5 = 1.5 units per second")], s=44, col=TURQ),
 dict(k='graph', c=1, d=.5, ax=(1150, 660, 140, 22, (-.3, 4.6), (-12, 14), 5), ticks=[(3, 0, "3"), (4, 0, "4")],
      curves=[(f1, -.3, 4.5, 1, .6, None)], dots=[(3, -9, 4, 2.2, "(3, " + MINUS + "9)", "r")], segs=[(3, -9, 3, .9, 4, 2.4)]),
]
BACK = [
 dict(k='circle', c=1, center=(450, 560), rad=210, label="r"),
 dict(k='m', c=1, d=.3, at=(850, 220), m=[N_("area "), I_("A"), N_(" = π"), R_, U_("2"), N_(",    ")] + dt(I_("A")) + [N_(" = 12π")], s=44),
 dict(k='m', c=2, d=.2, at=(850, 310), m=[N_("find  ")] + dt(R_) + [N_("  when  "), I_("A"), N_(" = 9π")], s=40, col=DIM),
 dict(k='m', c=3, d=.2, at=(850, 410), m=[N_("moment:  π"), R_, U_("2"), N_(" = 9π,  so  "), R_, N_(" = 3")], s=44, col=TURQ),
 dict(k='m', c=4, d=.2, at=(850, 510), m=[N_("d"), I_("A"), N_("/d"), R_, N_(" = 2π"), R_, N_(" = 6π")], s=44),
 dict(k='m', c=5, d=.2, at=(850, 610), m=dt(R_) + [N_(" = ")] + dt(I_("A")) + [N_(" ÷ d"), I_("A"), N_("/d"), R_], s=44),
 dict(k='pill', c=5, d=2.4, box=(850, 700, 1550, 780), m=dt(R_) + [N_(" = 12π ÷ 6π = 2 cm/s")], s=40),
]
CARDS = [("Q 1 to 14", "C11", [[N_("Link the rates: d"), Y_, N_("/d"), I_("t"), N_(" = d"), Y_, N_("/d"), X_, N_(" × d"), X_, N_("/d"), I_("t"), N_(".")]]),
         ("Q 4, 8, 9, 11, 13, 14", None, [[N_("To find d"), X_, N_("/d"), I_("t"), N_(", divide by d"), Y_, N_("/d"), X_, N_(".")]]),
         ("Q 6, 8, 9, 10", "C11", [[N_("Given "), Y_, N_(", "), I_("A"), N_(" or "), I_("V"), N_(": find "), X_, N_(" or "), R_, N_(" first.")]]),
         ("Q 2, 7", "C1", [[N_("Rewrite roots and fractions first.")]]),
         ("Q 3, 4, 7", None, [[N_("A negative rate means a decrease.")]]),
         ("Q 10, 12, 13, 14", None, [[N_("Keep π exact unless asked for a decimal.")]])]
base.MAPROWS = [("Link the rates", "Q 1 to 7"), ("Shapes: find the length first", "Q 8 to 12"), ("Containers: work backwards", "Q 13, 14")]
NEED = [("A rate", dt(Y_) + [N_(", ")] + dt(I_("V")) + [N_(", …")], [N_("how fast it changes with time")]),
        ("Chain rule", dt(Y_) + [N_(" = d"), Y_, N_("/d"), X_, N_(" × ")] + dt(X_), None),
        ("Backwards", dt(X_) + [N_(" = ")] + dt(Y_) + [N_(" ÷ d"), Y_, N_("/d"), X_], None),
        ("The moment", [N_("given "), Y_, N_(", "), I_("A"), N_(" or "), I_("V"), N_(":")], [N_("find "), X_, N_(" or "), R_, N_(" first")])]
DRAW = dict(open=open_scene(EX, TITLE_, ("Things that change with time,", "linked by the chain rule."), ["Link the rates", "Work backwards", "Shapes"]),
            need=need_scene(NEED), idea=sc_idea,
            link=steps_scene("CONCEPT 1", ("Linking ", "two rates"), LINK, rout=[(3, 0), (4, 0), (4, 2.2), (5, 0)], tip_=(6, "Atul Sir's expert tip:", "write the link first, then put in the numbers.")),
            back=steps_scene("CONCEPT 2", ("Working backwards, ", "with shapes"), BACK, rout=[(5, 0), (4, 0), (3, 0), (5, 2.4)], tip_=(6, "Atul Sir's expert tip:", "find the length at that moment first, then divide.")),
            watch=watch_scene(EX, CARDS), turn=base.sc_turn, end=end_scene(EX, TITLE_))
SCREENS = {
 "open": ("title card", "navy title card, Atul Sir's approved cut-out; \"Exercise 12.7 · Rates of change\"; chips: Link the rates · Work backwards · Shapes."),
 "need": ("What you need to know", "the four ① cards from the opener: a rate; the chain rule for rates; working backwards; finding the length at that moment."),
 "idea": ("A steady volume, a slowing radius (animation)", "a balloon (a circle) inflates; one card shows dV/dt = 50 cm³/s, steady; another shows dr/dt falling as r grows. A pill: dV/dt = dV/dr × dr/dt."),
 "link": ("Concept 1: linking two rates (Q 1 to 7)", "y = x³ − 4x², dx/dt = 0.5: the link in a pill, dy/dx = 3x² − 8x = 3 at x = 3, dy/dt = 1.5; a graph of the curve with the tangent at (3, −9). Routine chips LINK, DIFFERENTIATE, MOMENT, SOLVE light in turn."),
 "back": ("Concept 2: working backwards, with shapes (Q 8 to 14)", "a circle of radius r; A = πr², dA/dt = 12π; A = 9π gives r = 3; dA/dr = 6π; dr/dt = 12π ÷ 6π = 2 cm/s."),
 "watch": ("Watch out! (caution style)", "six cream cards with amber bars, question tags and caution IDs (C11, C1). Exercise 12.7 has no Question Alert."),
 "turn": ("Your turn", "the concept-to-question map, Dyna's portrait and the 'Pause the video and try!' pill."),
 "end": ("end", "\"Atul Sir's guided lecture · Exercise 12.7 · Rates of change\", then the Cognoo logo card."),
}
if __name__ == "__main__":
    write_script(os.path.join(MY, "IGCSE_AddMath_Ex12.7_lecture_script.md"), EX, TITLE_,
                 "Every worked example is from outside the exercise, and is not the Try-one-first warm-up (y = x³ − 2x, rate 0.3, x = 2), the practice question (59557) or an example in the opener's Watch out! table. Exercise questions get pointers only, never answers.",
                 SC, SCREENS, [f"{a_} · {b_ or '–'} · {''.join(p if isinstance(p, str) else '' for ln in l_ for p, _ in ln)}" for a_, b_, l_ in CARDS],
                 base.MAPROWS, "y = x³ − 4x²: dy/dx = 3x² − 8x = 3 at x = 3; dy/dt = 3 × 0.5 = 1.5. A = πr²: A = 9π gives r = 3; dA/dr = 6π; dr/dt = 12π/6π = 2 cm/s. Balloon: V = (4/3)πr³, dr/dt = (dV/dt)/(4πr²).")
    run(MY, EX, SC, DRAW, "IGCSE_AddMath_Ex12.7_lecture_v1.mp4")
