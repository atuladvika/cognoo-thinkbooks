"""Cambridge IGCSE & O Level Additional Mathematics, Exercise 1.3 (composite functions): concept-led lecture.
Atul Sir's guided lecture · Exercise 1.3. Script: IGCSE_AddMath_Ex1.3_lecture_script.md (approved 29 Nov 2026,
with concepts 1 and 2 swapped so that building composites comes before their domain and range).
Reuses the helpers of ../ex1_2/lecture_ex12.py and the renderer of ../q1/lecture_q1.py. Worked examples are outside
the exercise, the Try-one-first warm-up and the practice questions; exercise questions only get pointers.
Amber (caution colours) is used only on the Watch out! slide."""
import os, sys, math, asyncio, json
MY = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(MY, "..", "ex1_2"))
import lecture_ex12 as base
from lecture_ex12 import *        # helpers, palette, Axes, card, pill, tip, mtext, eye_icon, need_card ...
import lecture_q1 as lq
os.chdir(MY)

SC = [
 ("open", 1.5, [L("Hello, young thinkers!", Wm, 350), L("Atul Sir, your Thinking Mentor, has guided this lesson.", O, 550),
                L("In Exercise 1.3, functions work in pairs.", O, 300),
                L("One function acts, and the next one acts on its answer.", K, 1000)]),
 ("need", 0.4, [L("Four things to have ready.", O, 500),
                L("One. f g of x means f of g of x.", O, 250), L("g acts first. Then f acts on its answer.", K, 600),
                L("Two. f squared of x means f, done twice.", O, 250), L("It is not f of x, multiplied by itself.", K, 600),
                L("Three. f g exists only where g's output is an input f allows.", K, 600),
                L("Four. When you solve, check each answer against the domain.", K, 1000)]),
 ("build", 0.4, [L("Concept one: work out a composite, and build one.", O, 500),
                 L("Take f of x equals x plus five, and g of x equals two x.", O, 400),
                 L("f g of three: g first. Two times three is six.", A, 300), L("Then f: six plus five is eleven.", A, 500),
                 L("g f of three: f first. Three plus five is eight.", A, 300), L("Then g: two times eight is sixteen.", A, 500),
                 L("Same functions, different order, different answer.", K, 600),
                 L("And f squared of one? f of one is six. f of six is eleven.", A, 600),
                 L("To build f g of x, put g of x inside f.", O, 300), L("You get two x plus five.", O, 300),
                 L("And g f of x is two times x plus five: two x plus ten.", O, 600),
                 L("Now work backwards. Which letters make x into four x?", Q, 1500),
                 L("Doubling twice: g, then g again. That is g squared.", K, 1000)]),
 ("dom", 0.4, [L("Concept two: the domain and range of a composite.", O, 500), L("Picture two machines on a belt.", O, 300),
               L("Take f of x equals one over x minus three, where x cannot be three.", O, 300),
               L("And g of x equals x plus one.", O, 400), L("For f g, the number goes into g first.", O, 300),
               L("Put in zero. g gives one. f gives minus one half.", A, 500), L("Now put in two. g gives three.", A, 300),
               L("But f cannot take three!", K, 400), L("So two is not in the domain of f g.", K, 600),
               L("The inner output must be allowed in the outer function.", K, 1000),
               L("Now a harder pair. f of x is two x minus four, for x greater than three.", O, 300),
               L("g of x is x squared plus one, for x greater than four.", O, 400),
               L("For g f, f acts first.", O, 300), L("But g only accepts inputs greater than four.", O, 300),
               L("So we need f of x greater than four.", K, 400),
               L("Two x minus four, greater than four, gives x greater than four.", A, 400),
               L("That is the domain of g f.", K, 600),
               L("Now build it: g f of x is two x minus four, all squared, plus one.", O, 400),
               L("At the edge, x equals four, the value is seventeen.", A, 300), L("As x grows, it grows too.", O, 300),
               L("So the range is g f of x, greater than seventeen.", K, 1000),
               L("Atul Sir's expert tip: find the range of the inner function first.", K, 1100)]),
 ("roots", 0.4, [L("Concept three: some answers must be thrown away.", O, 500),
                 L("Take f of x equals x squared minus five, and g of x equals x plus one, both for x greater than zero.", O, 400),
                 L("Solve f g of x equals eleven.", O, 300), L("That is x plus one, all squared, minus five, equals eleven.", A, 300),
                 L("So x plus one, all squared, is sixteen.", A, 400), L("x plus one is four, or minus four.", O, 300),
                 L("So x is three, or minus five.", O, 500), L("Now check the domain: x must be greater than zero.", K, 400),
                 L("Keep three. Reject minus five.", K, 1000)]),
 ("frac", 0.4, [L("Concept four: composites with fractions.", O, 500),
                L("Take f of x equals two x minus one, and g of x equals six over x plus one.", O, 400),
                L("g f of x is six over two x minus one, plus one.", A, 300), L("Tidy the bottom: six over two x.", A, 400),
                L("Solve g f of x equals two.", O, 300), L("Multiply both sides by the bottom, two x.", K, 300),
                L("Six equals four x, so x is three over two.", A, 400),
                L("Last, check: does that x make any bottom zero?", Q, 1500), L("No. So it stands.", K, 1000)]),
 ("watch", 0.4, [L("Now, the traps in this exercise.", O, 500),
                 L("Questions one and two: f g and g f use the same functions, in a different order.", O, 700),
                 L("Question three: f squared means apply f twice.", O, 700),
                 L("Questions nine, eleven and twelve: an equation can give an answer the domain does not allow.", O, 700),
                 L("Questions fourteen to sixteen: the inner output must be allowed in the outer function.", O, 700),
                 L("Questions nineteen to twenty-one: for the domain of g f, f's outputs must lie in g's domain.", O, 1100)]),
 ("turn", 0.4, [L("Your turn.", K, 400), L("Here is which idea opens which question.", O, 900),
                L("Stuck? Die-na's hints are in your ThinkBook.", O, 500), L("Pause the video, and try!", Q, 3000)]),
 ("end", 0.0, []),
]
lq.END_LEN = 5.0
base.ROUT = ["READ", "INNER", "OUTER", "CHECK"]
RED = (224, 69, 58)

# ---------------- helpers ----------------
def frac(d, x, y, top, bot, size, col=WHITE):
    """Stacked fraction; top/bot are mtext parts. y is the top of the numerator. Returns the right edge."""
    wt = mwidth(top, size); wb = mwidth(bot, size); w = max(wt, wb) + 16
    mtext(d, x + (w - wt) / 2, y, top, size, col)
    yb = y + int(size * 1.32); d.line((x, yb, x + w, yb), fill=col, width=max(3, size // 14))
    mtext(d, x + (w - wb) / 2, yb + int(size * .18), bot, size, col)
    return x + w
def eq_line(fr, t0, t, x, y, parts, size=46, col=WHITE):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); mtext(d, x, y, parts, size, col); comp(fr, lay, u)
def machine(d, x, y, letter, rule, a=255, glow=False):
    rrect(d, (x - 110, y - 70, x + 110, y + 70), fill=CARD + (a,), outline=(TURQ if glow else TEAL) + (a,), w=5 if glow else 3, r=24)
    d.text((x, y - 12), letter, font=F("BoldItalic", 64), fill=TURQ + (a,), anchor="mm")
    d.text((x, y + 44), rule, font=F("Medium", 22), fill=WHITE + (a,), anchor="mm")
def pipeline(fr, t, t0, y, xs, stations, vals, jam=False, step=0.9):
    """A number rides a belt: xs = [in, m1, m2, out]; stations = [(letter, rule), (letter, rule)]; vals = [v0, v1, v2].
    It appears at t0, moves to m1 (changes to v1), to m2 (changes to v2), then to the output. jam: it stops at m2."""
    a = appear(t, t0 - .3)
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    d.line((xs[0], y, xs[3], y), fill=(40, 80, 105, 255), width=6)
    for k, (lt, rl) in enumerate(stations): machine(d, xs[1 + k], y, lt, rl)
    comp(fr, lay, a)
    u = (t - t0) / step                       # 0..3 stages
    if u < 0: return
    seg = min(int(u), 2 if not jam else 1); f = ease(u - seg) if u < 3 else 1
    if jam and u >= 2: seg, f = 1, 1
    xa, xb = xs[seg], xs[seg + 1]; X = xa + (xb - xa) * f
    v = vals[min(seg + (1 if f >= .55 and seg < 2 else 0), 2)] if not (jam and u >= 2) else vals[1]
    if seg == 2 and f >= 1: v = vals[2]
    lay = layer(); d = ImageDraw.Draw(lay)
    d.ellipse((X - 44, y - 44 - 95, X + 44, y + 44 - 95), fill=MINT + (255,))
    d.text((X, y - 95), v, font=F("Bold", 34), fill=NAVY, anchor="mm")
    if jam and u >= 2:
        cx, cy = xs[2], y
        d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=RED); d.line((cx - 14, cy - 14, cx + 14, cy + 14), fill=WHITE, width=8); d.line((cx - 14, cy + 14, cx + 14, cy - 14), fill=WHITE, width=8)
    comp(fr, lay, 1)
def result(fr, t0, t, x, y, label, value):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 34).getlength(label + " = " + value) + 50
    rrect(d, (x, y - 34, x + w, y + 34), fill=TURQ + (255,), r=34); d.text((x + w / 2, y), label + " = " + value, font=F("Bold", 34), fill=INK, anchor="mm")
    comp(fr, lay, u)
def nline(d, x0, x1, y, vmin, vmax, ticks, label):
    d.line((x0, y, x1, y), fill=WHITE, width=3); d.polygon([(x1, y), (x1 - 16, y - 9), (x1 - 16, y + 9)], fill=WHITE)
    for v in ticks:
        X = x0 + (v - vmin) / (vmax - vmin) * (x1 - x0); d.line((X, y - 10, X, y + 10), fill=WHITE, width=3)
        d.text((X, y + 18), str(v), font=F("Medium", 26), fill=DIM, anchor="mt")
    d.text((x0 - 20, y), label, font=F("BoldItalic", 32), fill=WHITE, anchor="rm")
def nshade(d, x0, x1, y, vmin, vmax, a, b, col, open_end=True):
    X0 = x0 + (a - vmin) / (vmax - vmin) * (x1 - x0); X1 = x0 + (b - vmin) / (vmax - vmin) * (x1 - x0)
    d.line((X0, y, X1, y), fill=col, width=14)
    if open_end: d.ellipse((X0 - 13, y - 13, X0 + 13, y + 13), fill=BG.getpixel((int(X0), int(y)))[:3] + (255,), outline=col, width=5)

# ---------------- scenes ----------------
def sc_open(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
    for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
        d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
    d.text((110, 200), "Exercise 1.3", font=F("Bold", 96), fill=WHITE)
    d.text((110, 320), "Composite functions", font=F("Bold", 80), fill=TURQ)
    d.text((112, 440), "Atul Sir's guided lecture · Exercise 1.3", font=F("Medium", 34), fill=WHITE)
    d.text((112, 492), "Chapter 1 · Functions", font=F("Medium", 30), fill=DIM)
    comp(fr, lay, appear(t, 0.1, 0.6))
    fr.alpha_composite(lq.ATUL, (W - lq.ATUL.width, H - lq.ATUL.height))
    lay = layer(); d = ImageDraw.Draw(lay); bx, by = 110, 760
    if t < c[2][0] - 0.2:
        rrect(d, (bx, by, bx + 560, by + 190), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Hello, young thinkers!", font=F("Medium", 32), fill=WHITE)
        draw_runs(d, bx + 30, by + 72, [("Atul Sir", F("Bold", 32), TURQ), (", your Thinking Mentor,", F("Medium", 32), WHITE)])
        d.text((bx + 30, by + 118), "has guided this lesson.", font=F("Medium", 32), fill=WHITE)
        comp(fr, lay, appear(t, c[0][0] - 0.2, 0.35))
    else:
        rrect(d, (bx, by, bx + 720, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((bx + 30, by + 26), "Functions work in pairs:", font=F("Medium", 32), fill=WHITE)
        d.text((bx + 30, by + 72), "the next one acts on the answer.", font=F("Bold", 32), fill=TURQ)
        comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
    x = 110
    for k, ch in enumerate(["Build composites", "Domain and range", "Reject answers", "Fractions"]):
        u = appear(t, c[3][0] + .25 * k)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
        rrect(d, (x, 600, x + w, 660), fill=MINT + (255,), r=30); d.text((x + w / 2, 630), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
        comp(fr, lay, u); x += w + 18

def sc_need(fr, t, D, c):
    hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
    if need_card(fr, t, c[1][0] - .1, (110, 220, 940, 560), 1, "Order"):
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 150, 310, [("fg(", "n"), ("x", "i"), (") = f(g(", "n"), ("x", "i"), ("))", "n")], 50)
        u = appear(t, c[2][0])
        if u > 0:
            l2 = layer(); d2 = ImageDraw.Draw(l2); machine(d2, 350, 470, "g", "1st"); machine(d2, 700, 470, "f", "2nd")
            arrow(d2, (470, 470), (580, 470), 1, WHITE + (255,)); comp(lay, l2, u)
        comp(fr, lay, appear(t, c[1][0]))
    if need_card(fr, t, c[3][0] - .1, (980, 220, 1810, 560), 2, "Twice"):
        lay = layer(); d = ImageDraw.Draw(lay)
        mtext(d, 1020, 310, [("f²(", "n"), ("x", "i"), (") = f(f(", "n"), ("x", "i"), ("))", "n")], 50)
        u = appear(t, c[4][0])
        if u > 0:
            l2 = layer(); d2 = ImageDraw.Draw(l2); xe = mtext(d2, 1020, 420, [("[f(", "n"), ("x", "i"), (")]²", "n")], 50, DIM)
            d2.line((1010, 452, xe + 10, 452), fill=RED, width=6); d2.text((xe + 40, 450), "not this", font=F("Bold", 30), fill=(255, 140, 130), anchor="lm")
            comp(lay, l2, u)
        comp(fr, lay, appear(t, c[3][0]))
    if need_card(fr, t, c[5][0] - .1, (110, 600, 940, 940), 3, "Exists only if"):
        lay = layer(); d = ImageDraw.Draw(lay)
        for cx, lab in ((330, "outputs of g"), (700, "inputs f allows")):
            d.ellipse((cx - 120, 690, cx + 120, 880), outline=TEAL, width=3, fill=CARD); d.text((cx, 900), lab, font=F("Medium", 22), fill=DIM, anchor="mt")
        d.ellipse((610, 740, 790, 830), outline=TURQ, width=4)
        arrow(d, (360, 780), (660, 785), ease((t - c[5][0] - .5) / .7), WHITE + (255,))
        comp(fr, lay, appear(t, c[5][0]))
    if need_card(fr, t, c[6][0] - .1, (980, 600, 1810, 940), 4, "Check each answer"):
        lay = layer(); d = ImageDraw.Draw(lay)
        rrect(d, (1020, 700, 1300, 760), fill=(245, 252, 253, 255), r=30); mtext(d, 1050, 706, [("domain: ", "b"), ("x", "i"), (" > 0", "s")], 32, NAVY)
        for k, (v, ok) in enumerate((("x = 3", True), ("x = −5", False))):
            g = appear(t, c[6][0] + .6 + .6 * k)
            if g <= 0: continue
            y = 800 + k * 70; d.text((1040, y), v, font=F("Bold", 36), fill=WHITE + (int(255 * g),), anchor="lm")
            cx = 1300
            if ok:
                d.ellipse((cx - 24, y - 24, cx + 24, y + 24), fill=TURQ); d.line((cx - 11, y, cx - 3, y + 9, cx + 12, y - 9), fill=INK, width=6)
            else:
                d.ellipse((cx - 24, y - 24, cx + 24, y + 24), fill=RED); d.line((cx - 9, y - 9, cx + 9, y + 9), fill=WHITE, width=6); d.line((cx - 9, y + 9, cx + 9, y - 9), fill=WHITE, width=6)
        comp(fr, lay, appear(t, c[6][0]))

def sc_build(fr, t, D, c):
    hdr(fr, t, "CONCEPT 1", [B("Work out a composite, "), BT("and build one")])
    p2 = c[8][0]
    g1 = 1 - appear(t, p2 - .2, .5)
    if g1 > 0:
        fl = layer()
        base.routine(fl, t, [c[2][0], c[2][0] + .8, c[3][0], c[6][0]])
        card(fl, c[1][0] - .1, t, (110, 210, 900, 290), [("f(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), (" + 5,   g(", "n"), ("x", "i"), (") = 2", "n"), ("x", "i")], 40)
        xs = [190, 520, 900, 1230]
        lab = layer(); d = ImageDraw.Draw(lab)
        for k, (y, txt, t0) in enumerate(((470, "fg(3)", c[2][0]), (700, "gf(3)", c[4][0]))):
            if t >= t0 - .3: d.text((110, y - 160), txt, font=F("Bold", 34), fill=TURQ)
        comp(fl, lab, 1)
        pipeline(fl, t, c[2][0], 470, xs, [("g", "2x"), ("f", "x + 5")], ["3", "6", "11"], step=1.1)
        result(fl, c[3][0] + 1.0, t, 1330, 470, "fg(3)", "11")
        pipeline(fl, t, c[4][0], 700, xs, [("f", "x + 5"), ("g", "2x")], ["3", "8", "16"], step=1.1)
        result(fl, c[5][0] + 1.0, t, 1330, 700, "gf(3)", "16")
        pill(fl, c[6][0], t, (1330, 560, 1800, 615), "Different order, different answer", MINT, NAVY, 24)
        pipeline(fl, t, c[7][0], 930, xs, [("f", "x + 5"), ("f", "x + 5")], ["1", "6", "11"], step=1.0)
        result(fl, c[7][0] + 3.0, t, 1330, 930, "f²(1)", "11")
        comp(fr, fl, g1)
    if t >= p2 - .2:
        card(fr, c[8][0], t, (110, 230, 1100, 330), [("fg(", "n"), ("x", "i"), (") = f(2", "n"), ("x", "i"), (")", "n")], 48)
        card(fr, c[9][0], t, (110, 350, 1100, 450), [("= 2", "n"), ("x", "i"), (" + 5", "n")], 48, outline=TEAL)
        card(fr, c[10][0], t, (110, 490, 1100, 590), [("gf(", "n"), ("x", "i"), (") = 2(", "n"), ("x", "i"), (" + 5) = 2", "n"), ("x", "i"), (" + 10", "n")], 48)
        u = appear(t, c[11][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 650, 1100, 770), fill=(245, 252, 253, 255), r=30)
            mtext(d, 150, 668, [("x", "i"), ("  ↦  ", "s"), ("4", "n"), ("x", "i"), ("   ", "n")], 56, NAVY)
            d.text((560, 710), "Which letters?", font=F("Bold", 40), fill=OCEAN, anchor="lm"); comp(fr, lay, u)
        pipeline(fr, t, c[12][0], 930, [190, 520, 900, 1230], [("g", "2x"), ("g", "2x")], ["x", "2x", "4x"], step=1.0)
        result(fr, c[12][0] + 3.0, t, 1330, 930, "g²(x)", "4x")

def sc_dom(fr, t, D, c):
    hdr(fr, t, "CONCEPT 2", [B("Domain and range of "), BT("a composite")])
    p2 = c[10][0]
    g1 = 1 - appear(t, p2 - .2, .5)
    if g1 > 0:
        fl = layer()
        lay = layer(); d = ImageDraw.Draw(lay)
        comp(fl, lay, 1)
        u = appear(t, c[2][0] - .1)
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 220, 900, 360), fill=CARD + (240,), outline=TURQ + (255,), w=3)
            x2 = mtext(d, 150, 262, [("f(", "n"), ("x", "i"), (") = ", "n")], 44); frac(d, x2, 228, [("1", "n")], [("x", "i"), (" " + MINUS + " 3", "n")], 40)
            d.text((620, 290), "x ≠ 3", font=F("Medium", 34), fill=DIM, anchor="lm"); comp(fl, lay, u)
        card(fl, c[3][0] - .1, t, (960, 220, 1500, 360), [("g(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), (" + 1", "n")], 44)
        xs = [190, 560, 960, 1330]
        pipeline(fl, t, c[5][0], 560, xs, [("g", "x + 1"), ("f", "1/(x − 3)")], ["0", "1", "−½"], step=1.1)
        pipeline(fl, t, c[6][0], 800, xs, [("g", "x + 1"), ("f", "1/(x − 3)")], ["2", "3", "?"], jam=True, step=1.1)
        pill(fl, c[7][0], t, (1100, 730, 1560, 790), "f cannot take 3", (255, 210, 205), (150, 30, 25), 28)
        pill(fl, c[8][0], t, (1430, 520, 1810, 590), "x ≠ 2 for fg", TURQ, INK, 32)
        tip(fl, c[9][0], t, (110, 920, 1600, 1000), "RULE", "The inner output must be allowed in the outer function.", 30)
        comp(fr, fl, g1)
    if t >= p2 - .2:
        base.routine(fr, t, [c[12][0], c[14][0], c[17][0], c[18][0]])
        card(fr, c[10][0], t, (110, 250, 940, 340), [("f(", "n"), ("x", "i"), (") = 2", "n"), ("x", "i"), (" " + MINUS + " 4,  ", "n"), ("x", "i"), (" > 3", "s")], 42)
        card(fr, c[11][0], t, (980, 250, 1810, 340), [("g(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), ("² + 1,  ", "n"), ("x", "i"), (" > 4", "s")], 42)
        x0, x1 = 300, 1500; vmin, vmax = 0, 10
        u = appear(t, c[12][0])
        if u > 0:
            lay = layer(); d = ImageDraw.Draw(lay)
            nline(d, x0, x1, 470, vmin, vmax, [2, 3, 4, 6, 8], "x")
            nline(d, x0, x1, 640, vmin, vmax, [2, 4, 6, 8], "f(x)")
            dom_b = 4 if t >= c[16][0] else 3
            nshade(d, x0, x1, 470, vmin, vmax, dom_b, 9.6, TURQ if t >= c[16][0] else CURVE)
            if t < c[14][0]: nshade(d, x0, x1, 640, vmin, vmax, 2, 9.6, CURVE)
            else:
                nshade(d, x0, x1, 640, vmin, vmax, 2, 4, (80, 100, 120)); nshade(d, x0, x1, 640, vmin, vmax, 4, 9.6, TURQ)
            d.text((x1 + 30, 470), "domain", font=F("Medium", 26), fill=DIM, anchor="lm"); d.text((x1 + 30, 640), "outputs of f", font=F("Medium", 26), fill=DIM, anchor="lm")
            if t >= c[13][0]:
                X = x0 + 4 / 10 * (x1 - x0); d.line((X, 590, X, 690), fill=WHITE, width=4)
                d.rounded_rectangle((X - 130, 696, X + 130, 744), 24, fill=MINT); d.text((X, 720), "g accepts > 4", font=F("Bold", 24), fill=NAVY, anchor="mm")
            comp(fr, lay, u)
        eq_line(fr, c[15][0], t, 300, 780, [("2", "n"), ("x", "i"), (" " + MINUS + " 4 > 4   ", "n"), ("⇒", "s"), ("   x", "i"), (" > 4", "s")], 44, TURQ)
        pill(fr, c[16][0], t, (1250, 780, 1700, 845), "Domain of gf: x > 4", TURQ, INK, 30)
        eq_line(fr, c[17][0], t, 300, 870, [("gf(", "n"), ("x", "i"), (") = (2", "n"), ("x", "i"), (" " + MINUS + " 4)² + 1", "n")], 44)
        eq_line(fr, c[18][0], t, 300, 950, [("gf(4) = 4² + 1 = 17", "n")], 40, DIM)
        pill(fr, c[20][0], t, (1250, 870, 1700, 935), "Range: gf(x) > 17", TURQ, INK, 30)
        tip(fr, c[21][0], t, (1000, 960, 1810, 1030), "TIP", "Find the inner range first.", 28)

def sc_roots(fr, t, D, c):
    hdr(fr, t, "CONCEPT 3", [B("Some answers must be "), BT("thrown away")])
    card(fr, c[1][0] - .1, t, (110, 210, 1500, 300), [("f(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), ("² " + MINUS + " 5,   g(", "n"), ("x", "i"), (") = ", "n"), ("x", "i"), (" + 1,   both for ", "n"), ("x", "i"), (" > 0", "s")], 40)
    y = 340
    rows = [(c[2][0], [("fg(", "n"), ("x", "i"), (") = 11", "n")]),
            (c[3][0], [("(", "n"), ("x", "i"), (" + 1)² " + MINUS + " 5 = 11", "n")]),
            (c[4][0], [("(", "n"), ("x", "i"), (" + 1)² = 16", "n")])]
    for k, (t0, parts) in enumerate(rows): eq_line(fr, t0, t, 150, y + k * 85, parts, 46)
    eq_line(fr, c[5][0], t, 150, 600, [("x", "i"), (" + 1 = 4", "n")], 46, TURQ); eq_line(fr, c[5][0] + .6, t, 700, 600, [("x", "i"), (" + 1 = " + MINUS + "4", "n")], 46, TURQ)
    eq_line(fr, c[6][0], t, 150, 685, [("x", "i"), (" = 3", "n")], 46, TURQ); eq_line(fr, c[6][0] + .4, t, 700, 685, [("x", "i"), (" = " + MINUS + "5", "n")], 46, TURQ)
    u = appear(t, c[7][0] - .2)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); x0, x1, yl = 300, 1500, 880
        nline(d, x0, x1, yl, -7, 7, [-5, 0, 3], "x"); nshade(d, x0, x1, yl, -7, 7, 0, 6.6, TURQ)
        d.text((x1 + 30, yl), "x > 0", font=F("Bold", 30), fill=TURQ, anchor="lm")
        for v, ok in ((3, True), (-5, False)):
            g = appear(t, c[8][0] + (0 if ok else .8))
            if g <= 0: continue
            X = x0 + (v + 7) / 14 * (x1 - x0); cy = yl - 70
            if ok:
                d.ellipse((X - 26, cy - 26, X + 26, cy + 26), fill=TURQ); d.line((X - 12, cy, X - 3, cy + 10, X + 13, cy - 10), fill=INK, width=7)
            else:
                d.ellipse((X - 26, cy - 26, X + 26, cy + 26), fill=RED); d.line((X - 10, cy - 10, X + 10, cy + 10), fill=WHITE, width=7); d.line((X - 10, cy + 10, X + 10, cy - 10), fill=WHITE, width=7)
        comp(fr, lay, u)

def sc_frac(fr, t, D, c):
    hdr(fr, t, "CONCEPT 4", [B("Composites with "), BT("fractions")])
    u = appear(t, c[1][0] - .1)
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (110, 210, 1300, 340), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        x2 = mtext(d, 150, 248, [("f(", "n"), ("x", "i"), (") = 2", "n"), ("x", "i"), (" " + MINUS + " 1,    g(", "n"), ("x", "i"), (") = ", "n")], 42)
        x3 = frac(d, x2, 216, [("6", "n")], [("x", "i"), (" + 1", "n")], 38)
        d.text((x3 + 30, 272), "x ≠ −1", font=F("Medium", 32), fill=DIM, anchor="lm"); comp(fr, lay, u)
    def fr_line(t0, y, lhs, top, bot, rhs=None, col=WHITE, size=46):
        u = appear(t, t0)
        if u <= 0: return
        lay = layer(); d = ImageDraw.Draw(lay); x2 = mtext(d, 150, y + 34, lhs, size, col); x3 = frac(d, x2 + 6, y, top, bot, size, col)
        if rhs: mtext(d, x3 + 10, y + 34, rhs, size, col)
        comp(fr, lay, u)
    fr_line(c[2][0], 360, [("gf(", "n"), ("x", "i"), (") = ", "n")], [("6", "n")], [("2", "n"), ("x", "i"), (" " + MINUS + " 1 + 1", "n")])
    fr_line(c[3][0], 360, [], [("6", "n")], [("2", "n"), ("x", "i")], None, TURQ) if False else None
    u = appear(t, c[3][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); mtext(d, 720, 394, [("=", "n")], 46, TURQ); frac(d, 780, 360, [("6", "n")], [("2", "n"), ("x", "i")], 46, TURQ); comp(fr, lay, u)
    fr_line(c[4][0], 540, [], [("6", "n")], [("2", "n"), ("x", "i")], [(" = 2", "n")])
    u = appear(t, c[5][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (700, 560, 1300, 630), fill=MINT + (255,), r=35)
        mtext(d, 740, 568, [("× 2", "b"), ("x", "i"), ("  on both sides", "b")], 36, NAVY); comp(fr, lay, u)
    eq_line(fr, c[6][0], t, 150, 740, [("6 = 4", "n"), ("x", "i")], 46)
    eq_line(fr, c[6][0] + 1.2, t, 150, 820, [("x", "i"), (" = 3/2", "n")], 46, TURQ)
    u = appear(t, c[7][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); rrect(d, (700, 760, 1500, 880), fill=CARD + (240,), outline=TURQ + (255,), w=3)
        d.text((740, 795), "CHECK", font=F("Bold", 30), fill=TURQ); mtext(d, 740, 830, [("bottom 2", "n"), ("x", "i"), (" = 3,  not 0", "n")], 32)
        comp(fr, lay, u)
    pill(fr, c[8][0], t, (700, 910, 1100, 975), "It stands", TURQ, INK, 32)

TRAPS = [("Q 1, Q 2", "C6", "fg and gf use the same functions in a different order."),
         ("Q 3", "C6", "f² means apply f twice."),
         ("Q 9, 11, 12", "C2", "An equation can give an answer the domain does not allow."),
         ("Q 14 to 16", "C7", "A composite needs the inner output to be allowed in the outer function."),
         ("Q 19 to 21", "C7", "For the domain of gf, f's outputs must lie in g's domain.")]
def sc_watch(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    eye_icon(d, 140, 125, 34)
    d.text((195, 125), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
    d.text((215 + F("Bold", 50).getlength("Watch out!"), 132), "The traps in Exercise 1.3", font=F("Medium", 30), fill=DIM, anchor="lm")
    comp(fr, lay, appear(t, 0))
    for k, (q, cid, txt) in enumerate(TRAPS):
        u = appear(t, c[1 + k][0] - .1)
        if u <= 0: continue
        lay = layer(); d = ImageDraw.Draw(lay)
        x = 110 + (k % 2) * 860; y = 210 + (k // 2) * 270; w = 820
        if k == 4: x = 110 + 430
        d.rounded_rectangle((x, y, x + w, y + 240), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + 240), 7, fill=AMBER)
        qw = F("Bold", 28).getlength(q); d.rounded_rectangle((x + 40, y + 26, x + 70 + qw, y + 72), 23, fill=AMBER)
        d.text((x + 55, y + 49), q, font=F("Bold", 28), fill=NAVY, anchor="lm")
        cx = x + 90 + qw; d.rounded_rectangle((cx, y + 26, cx + 80, y + 72), 23, outline=NAVY, width=3); d.text((cx + 40, y + 49), cid, font=F("Bold", 26), fill=NAVY, anchor="mm")
        eye_icon(d, x + w - 50, y + 49, 24)
        words = txt.split(); line = ""; yy = y + 96; f = F("Medium", 34)
        for w_ in words:
            if f.getlength(line + w_) > w - 90: d.text((x + 40, yy), line, font=f, fill=NAVY); yy += 48; line = ""
            line += w_ + " "
        d.text((x + 40, yy), line, font=f, fill=NAVY)
        comp(fr, lay, u)

base.MAPROWS = [("Work out and build composites", "Q 1–6, 13"), ("Domain and range of a composite", "Q 14–21"),
                ("Answers the domain does not allow", "Q 8, 9, 11, 12"), ("Equations with fractions", "Q 7, 10")]

def sc_end(fr, t, D, c):
    lay = layer(); d = ImageDraw.Draw(lay)
    d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
    d.text((W / 2, 560), "Exercise 1.3 · Composite functions", font=F("Medium", 40), fill=TURQ, anchor="mm")
    comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
    comp(fr, lq.END.copy(), appear(t, 2.0, .6))

lq.SCENES = SC
lq.DRAW = dict(open=sc_open, need=sc_need, build=sc_build, dom=sc_dom, roots=sc_roots, frac=sc_frac,
               watch=sc_watch, turn=base.sc_turn, end=sc_end)

if __name__ == "__main__":
    os.chdir(MY)
    timeline, total = asyncio.run(lq.narration())
    json.dump(timeline, open("timeline.json", "w"), indent=1)
    print("total", round(total, 1), [(n, round(s, 1), round(d, 1)) for n, s, d, _ in timeline], flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        fracs = [float(v) for v in sys.argv[2:]] or [0.5, 0.97]
        for name, st, D, cues in timeline:
            for f_ in fracs:
                fr = BG.copy(); lq.DRAW[name](fr, D * f_, D, cues); fr.convert("RGB").save(f"still_{name}_{int(f_*100)}.png")
        sys.exit()
    lq.render(timeline, total)
    lq.sh("python3", os.path.join(MY, "..", "music.py"), "voice.wav", "mix.wav")
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
          "-shortest", "IGCSE_AddMath_Ex1.3_lecture_v1.mp4")
    print("done", flush=True)
