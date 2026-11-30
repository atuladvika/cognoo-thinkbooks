def slots(fr, t, t0, n, x, y, w=78, h=78, gap=14, labels=None, fill=MINT, txt=None, lab_size=18, hi=None, hi_t=None):
    """n empty boxes (optional text inside, labels under, highlight set hi from hi_t)."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i in range(n):
        bx = x + i * (w + gap); f = TURQ if (hi and i in hi and hi_t is not None and t >= hi_t) else fill
        d.rounded_rectangle((bx, y, bx + w, y + h), 12, fill=f + (255,), outline=NAVY + (255,), width=2)
        if txt and txt[i] is not None: d.text((bx + w / 2, y + h / 2), str(txt[i]), font=F("Bold", int(h * .45)), fill=INK, anchor="mm")
        if labels: d.text((bx + w / 2, y + h + 8), labels[i], font=F("Medium", lab_size), fill=WHITE, anchor="ma")
    comp(fr, lay, u)
def tagline(fr, t, t0, xy, s, size=22, col=TURQ):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); f = F("Bold", size); w = f.getlength(s) + 24
    d.rounded_rectangle((xy[0], xy[1], xy[0] + w, xy[1] + size + 16), (size + 16) // 2, fill=col + (255,))
    d.text((xy[0] + 12, xy[1] + 8), s, font=f, fill=INK); comp(fr, lay, u)

def digits_row(fr, t, t0, s, x, y, size=58, gap=8, black=(), ring_i=None, ring_t=None):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i, ch in enumerate(s):
        bx = x + i * (size + gap)
        if i in black: d.ellipse((bx, y, bx + size, y + size), fill=INK + (255,), outline=NAVY + (255,), width=2); col = WHITE
        else: d.rectangle((bx, y, bx + size, y + size), fill=(255, 255, 255, 255), outline=NAVY + (255,), width=2); col = INK
        if ch != " ": d.text((bx + size / 2, y + size / 2), ch, font=F("Bold", int(size * .62)), fill=col, anchor="mm")
    comp(fr, lay, u)
def series(fr, t, t0, vals, x, y, w=62, h=56, gap=10, size=26, stagger=.08, col=MINT):
    cards(fr, t, t0, [str(v) for v in vals], x, y, w=w, h=h, gap=gap, cols=len(vals), size=size, fill=col, stagger=stagger)
def gaps(fr, t, t0, labels, x, y, w=62, gap=10, size=22, stagger=.5, col=TURQ):
    for i, s_ in enumerate(labels): text(fr, t, t0 + stagger * i, (x + (i + 1) * (w + gap) - gap / 2, y), s_, size, col, "Bold", "ma")

# ---------------- Class 7 Chapter 1 panels ----------------
SYMF = lambda s: ImageFont.truetype("/home/claude/c7w/class7/fonts/DejaVuSansMono-Bold.ttf", s)
PV = ["L", "TTh", "Th", "H", "T", "O"]
def chips(fr, t, t0, items, x, y, size=20, col=MINT, gap=10, stagger=.4):
    """Row of tag pills; items = strings. Returns nothing."""
    xx = x
    for i, s_ in enumerate(items):
        tagline(fr, t, t0 + stagger * i, (xx, y), s_, size, col); xx += F("Bold", size).getlength(s_) + 24 + gap
def blink_ring(fr, t, t0, box, dur=.9, col=TURQ, r=8):
    if t0 <= t < t0 + dur + .3: ring(fr, box, t, t0, col, a=1 - appear(t, t0 + dur, .2), r=r)

def a_q1(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 22), "X", 30, TURQ, "Bold")
    slots(fr, t, c[0][0], 6, PX0 + 90, PY0 + 18, w=72, h=64, gap=10, labels=PV, lab_size=16)
    chips(fr, t, c[0][0] + 2.0, ["once", "twice", "three times"], PX0 + 90, PY0 + 118, 18)
    if t >= c[3][0]:   # Starter: a 9, then an 8, try the first box of X
        k = int((t - c[3][0]) / 1.4) % 2; dig = "9" if k == 0 else "8"
        slots(fr, t, c[3][0], 1, PX0 + 90, PY0 + 18, w=72, h=64, txt=[dig], fill=TURQ)
    text(fr, t, c[1][0], (PX0 + 90, PY0 + 168), "+ 2,00,000", 30, WHITE, "Bold")
    text(fr, t, c[1][0] + .4, (PX0 + 30, PY0 + 222), "Y", 30, TURQ, "Bold")
    slots(fr, t, c[1][0] + .4, 6, PX0 + 90, PY0 + 218, w=72, h=64, gap=10, txt=["?"] * 6, labels=PV, lab_size=16)
    tagline(fr, t, c[1][0] + 1.2, (PX0 + 90, PY0 + 318), "still 6 digits?", 20, MINT)
    text(fr, t, c[4][0] + .4, (PX0 + 300, PY0 + 168), "first digit 8 or 9: then?", 24, TURQ, "Bold")
    text(fr, t, c[5][0], (PX0 + 300, PY0 + 320), "3 times? 2 times? 1 time?", 22, WHITE, "Bold")
    amber(fr, t, c[2][0], "Y must still have 6 digits")

def a_q2(fr, t, c, L_):
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "?", "#"]
    lay = layer(); d = ImageDraw.Draw(lay); any_ = False
    for i, k in enumerate(keys):
        u = appear(t, c[0][0] + .15 * i)
        if u <= 0: continue
        any_ = True; x = PX0 + 40 + (i % 3) * 84; y = PY0 + 22 + (i // 3) * 66
        f = TURQ if (k == "?" and t >= c[3][0]) else MINT
        d.rounded_rectangle((x, y, x + 74, y + 56), 14, fill=f + (int(255 * u),))
        d.text((x + 37, y + 28), k, font=F("Bold", 28), fill=INK + (int(255 * u),), anchor="mm")
    if any_: comp(fr, lay, 1)
    if t >= c[3][0]: ring(fr, (PX0 + 124, PY0 + 220, PX0 + 198, PY0 + 276), t, c[3][0], TURQ, a=1 - appear(t, c[4][0], .3), r=10)
    text(fr, t, c[2][0] + .5, (PX0 + 330, PY0 + 40), "Which numbers", 24, WHITE, "Bold"); text(fr, t, c[2][0] + .5, (PX0 + 330, PY0 + 74), "are on the pad?", 24, WHITE, "Bold")
    text(fr, t, c[3][0], (PX0 + 330, PY0 + 140), "One at the bottom?", 24, TURQ, "Bold")
    text(fr, t, c[4][0], (PX0 + 330, PY0 + 210), "any number × 0 = ?", 26, TURQ, "Bold")
    text(fr, t, c[2][0] + 1.5, (PX0 + 40, PY0 + 284), "1 × 2 × 3 × … = ?", 30, WHITE, "Bold")
    tagline(fr, t, c[5][0], (PX0 + 40, PY0 + 328), "c) 362880: which number is missing?", 20, MINT)
    amber(fr, t, c[1][0], "ALL the numbers on the dial-pad")

def a_q3(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 34), "X", 30, TURQ, "Bold")
    slots(fr, t, c[0][0], 6, PX0 + 90, PY0 + 28, w=70, h=60, gap=10)
    text(fr, t, c[0][0] + .3, (PX0 + 30, PY0 + 134), "Y", 30, TURQ, "Bold")
    ytx = ["odd"] * 5 + ["0"] if t >= c[3][0] + .6 else None
    slots(fr, t, c[0][0] + .3, 6, PX0 + 90, PY0 + 128, w=70, h=60, gap=10, txt=ytx)
    for i in range(4): badge_num(fr, t, c[1][0] + .5 + .4 * i, (PX0 + 110 + i * 60, PY0 + 262), i + 1)
    text(fr, t, c[1][0] + 2.2, (PX0 + 360, PY0 + 246), "clues", 26, WHITE, "Bold")
    if t >= c[3][0] + 1.4:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0] + 1.4)
        d.line((PX0 + 90, PY0 + 206, PX0 + 560, PY0 + 206), fill=TURQ + (int(255 * u),), width=4)
        d.polygon([(PX0 + 572, PY0 + 206), (PX0 + 556, PY0 + 197), (PX0 + 556, PY0 + 215)], fill=TURQ + (int(255 * u),))
        d.text((PX0 + 90, PY0 + 214), "descending: biggest first", font=F("Bold", 18), fill=TURQ + (int(255 * u),)); comp(fr, lay, 1)
    tagline(fr, t, c[5][0], (PX0 + 30, PY0 + 300), "9: same place in X and Y", 18, MINT)
    tagline(fr, t, c[5][0] + 1.0, (PX0 + 300, PY0 + 300), "6: evens left = evens right", 18, MINT)
    amber(fr, t, c[2][0], "2 common digits · Y: one even digit")

def a_q4(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q4_main", (PX0 + 16, PY0 + 12, PX1 - 16, PY0 + 230))
    fring(fr, t, c[1][0], P, (0, 0, .73, .24), c[3][0])
    if t >= c[2][0]:
        text(fr, t, c[2][0], (PX0 + 30, PY0 + 250), "with 7:  178727 > 177827", 26, WHITE, "Bold")
        text(fr, t, c[2][0] + 1.2, (PX0 + 30, PY0 + 292), "with 8:  188828 > 188828", 26, WHITE, "Bold")
        tagline(fr, t, c[2][0] + 1.8, (PX0 + 430, PY0 + 292), "still true?", 20, MINT)
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (.79, 0, 1, .24), c[4][0])
        text(fr, t, c[3][0] + .4, (PX0 + 30, PY0 + 340), "box = the largest digit that works", 22, TURQ, "Bold")
    if t >= c[4][0]:
        fring(fr, t, c[4][0], P, (0, .78, .73, 1.0))
        chips(fr, t, c[4][0] + .5, ["try 5", "try 6"], PX0 + 30, PY0 + 384, 20, MINT)
        text(fr, t, c[4][0] + 1.2, (PX0 + 230, PY0 + 386), "is  <  still true?", 22, WHITE, "Bold")

def a_q5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q5", (PX0 + 12, PY0 + 12, PX0 + 330, PY0 + 330))
    names = [("crore", "7"), ("million", "6"), ("thousand", "3"), ("billion", "9"), ("lakh", "5")]
    for i, (n_, z) in enumerate(names):
        text(fr, t, c[1][0] + .6 + .6 * i, (PX0 + 360, PY0 + 30 + 44 * i), n_, 24, WHITE, "Medium")
        text(fr, t, c[1][0] + .6 + .6 * i, (PX0 + 520, PY0 + 30 + 44 * i), z + " zeros", 24, TURQ, "Bold")
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (0, 0, 1, .17), c[4][0])
        text(fr, t, c[3][0] + .5, (PX0 + 30, PY0 + 350), "Crore − re:  7 − 2 = 5 zeros", 26, WHITE, "Bold")
    if t >= c[4][0]:
        fring(fr, t, c[4][0], P, (0, .83, 1, 1.0))
        text(fr, t, c[4][0] + .4, (PX0 + 30, PY0 + 394), "Lakh − kh:  ?", 26, TURQ, "Bold")

def a_q6(fr, t, c, L_):
    cards(fr, t, c[0][0], ["2", "5", "8", "1", "4", "7"], PX0 + 40, PY0 + 16, w=70, h=56, gap=26, cols=6, size=30, fill=(140, 230, 140), stagger=.2)
    hd = ["", "", "1", "2", "", ""] if t >= c[4][0] else None
    slots(fr, t, c[0][0] + 1.5, 6, PX0 + 40, PY0 + 92, w=70, h=56, gap=26, labels=PV, lab_size=16, txt=hd, hi=(2, 3), hi_t=c[3][0])
    chips(fr, t, c[3][0] + 1.0, ["1 and 2", "2 and 4", "4 and 8"], PX0 + 40, PY0 + 190, 20, MINT, 14, .6)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0]); x = PX0 + 40
        for i, v in enumerate(("4", "5")):
            d.rounded_rectangle((x + i * 70, PY0 + 244, x + i * 70 + 60, PY0 + 290), 10, fill=MINT + (int(255 * u),)); d.text((x + i * 70 + 30, PY0 + 267), v, font=F("Bold", 26), fill=INK, anchor="mm")
        cross(d, x + 65, PY0 + 267, 26); d.text((x + 150, PY0 + 252), "no neighbours", font=F("Bold", 22), fill=RED + (int(255 * u),)); comp(fr, lay, 1)
    if t >= c[6][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[6][0]); y = PY0 + 312
        d.rounded_rectangle((PX0 + 40, y, PX1 - 40, y + 24), 12, fill=DIM + (int(255 * u),))
        d.rounded_rectangle((PX0 + 140, y, PX1 - 140, y + 24), 12, fill=TURQ + (int(255 * u),))
        d.text((PX0 + 140, y + 30), "2,00,000", font=F("Bold", 20), fill=WHITE + (int(255 * u),), anchor="ma")
        d.text((PX1 - 140, y + 30), "8,00,000", font=F("Bold", 20), fill=WHITE + (int(255 * u),), anchor="ma")
        comp(fr, lay, 1)
        text(fr, t, c[6][0] + .6, (PX1 - 40, PY0 + 252), "how many?", 24, TURQ, "Bold", "ra")
    amber(fr, t, c[2][0], "Only between 2 lakhs and 8 lakhs")

def a_q7(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 30), "Number 1", 22, TURQ, "Bold")
    slots(fr, t, c[0][0], 5, PX0 + 160, PY0 + 20, w=62, h=56, gap=10, txt=[None, "1", None, "9", None])
    text(fr, t, c[0][0] + .4, (PX0 + 30, PY0 + 112), "Number 2", 22, TURQ, "Bold")
    slots(fr, t, c[0][0] + .4, 5, PX0 + 160, PY0 + 102, w=62, h=56, gap=10, txt=[None, "4", None, "6", None])
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0]); y = PY0 + 220
        for v in range(10):
            used = v in (1, 4, 6, 9); x = PX0 + 30 + v * 60; a = int(255 * u)
            f = (70, 95, 115) if (used and t >= c[2][0] + .8) else (TURQ if t >= c[2][0] + .8 else MINT)
            d.rounded_rectangle((x, y, x + 50, y + 50), 10, fill=f + (a,)); d.text((x + 25, y + 25), str(v), font=F("Bold", 24), fill=INK + (a,), anchor="mm")
        comp(fr, lay, 1)
    for v in (0, 2, 8):
        text(fr, t, c[3][0] + .4, (PX0 + 55 + v * 60, PY0 + 280), "?", 26, AMBER, "Bold", "ma")
    text(fr, t, c[3][0] + .8, (PX0 + 30, PY0 + 320), "next to 1 or 9 in counting order?", 22, WHITE, "Bold")
    tagline(fr, t, c[4][0] + .6, (PX0 + 540, PY0 + 26), "big?", 20, MINT); tagline(fr, t, c[4][0] + 1.0, (PX0 + 540, PY0 + 108), "small?", 20, MINT)
    text(fr, t, c[5][0], (PX0 + 30, PY0 + 380), "difference: ?", 26, TURQ, "Bold")

def a_q8(fr, t, c, L_):
    names = ["100", "1,000", "10,000", "1 lakh", "10 lakh"]; zs = ["2", "3", "4", "5", "6"]
    cards(fr, t, c[0][0], names, PX0 + 20, PY0 + 24, w=114, h=56, gap=14, cols=5, size=22, stagger=.3)
    for i, z in enumerate(zs): text(fr, t, c[2][0] + .5 * i, (PX0 + 77 + i * 128, PY0 + 92), z + " zeros", 20, TURQ, "Bold", "ma")
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0]); y = PY0 + 190
        d.text((PX0 + 20, y - 34), "zeros", font=F("Bold", 20), fill=WHITE + (int(255 * u),))
        for i, z in enumerate(zs):
            x = PX0 + 120 + i * 100; d.rounded_rectangle((x, y, x + 80, y + 44), 10, outline=TURQ + (int(255 * u),), width=3)
            d.text((x + 40, y + 22), z, font=F("Bold", 22), fill=WHITE + (int(255 * u),), anchor="mm")
        comp(fr, lay, 1)
        chips(fr, t, c[3][0] + 1.0, ["A and D: 4 apart", "C: 2 above A"], PX0 + 20, PY0 + 270, 20, MINT, 14, 1.2)
        chips(fr, t, c[3][0] + .6, ["A ?", "C ?", "D ?"], PX0 + 20, PY0 + 330, 20, (120, 190, 235), 14, .3)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0]); x, y = PX0 + 400, PY0 + 320
        d.rounded_rectangle((x, y, x + 200, y + 70), 12, fill=NAVY + (int(255 * u),), outline=TURQ + (int(255 * u),), width=3)
        d.text((x + 100, y + 35), "E: ?", font=F("Bold", 30), fill=WHITE + (int(255 * u),), anchor="mm"); comp(fr, lay, 1)

def table(fr, t, t0, heads, rows, x, y, cw, rh=44, size=22, fills=None, glow_row=None, glow_t=None):
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u); xx = x
    for j, h in enumerate(heads): d.text((xx + 8, y), h, font=F("Bold", size), fill=TURQ + (a,)); xx += cw[j]
    for r, name in enumerate(rows):
        yy = y + (r + 1) * rh; xx = x
        if glow_row == r and glow_t is not None and t >= glow_t:
            d.rounded_rectangle((x - 4, yy - 6, x + sum(cw), yy + rh - 10), 10, outline=TURQ + (int(255 * appear(t, glow_t)),), width=4)
        d.text((xx + 8, yy), name, font=F("Bold", size), fill=WHITE + (a,)); xx += cw[0]
        for j in range(1, len(heads)):
            d.rounded_rectangle((xx + 4, yy - 4, xx + cw[j] - 8, yy + rh - 12), 8, outline=DIM + (a,), width=2)
            v = (fills or {}).get((r, j))
            if v and t >= v[1]: d.text((xx + 12, yy), v[0], font=F("Bold", size - 2), fill=MINT + (int(255 * appear(t, v[1])),))
            xx += cw[j]
    comp(fr, lay, 1)

def a_q9(fr, t, c, L_):
    fills = {(1, 1): ("Lawyer", c[4][0] + .4), (3, 1): ("Engineer", c[4][0] + 1.2)}
    table(fr, t, c[3][0], ["", "Job", "Salary"], ["Alex", "Bob", "Calvin", "David"], PX0 + 30, PY0 + 24, [150, 220, 220], 56, 24, fills, 2, c[6][0])
    if t < c[3][0]: cards(fr, t, c[0][0], ["Alex", "Bob", "Calvin", "David"], PX0 + 30, PY0 + 60, w=140, h=56, gap=14, cols=4, size=24)
    chips(fr, t, c[5][0], ["Bob: not ₹50,000", "David: not ₹50,000"], PX0 + 30, PY0 + 330, 18, MINT, 12, .6)
    amber(fr, t, c[2][0], "Calvin: job AND salary")

def a_q10(fr, t, c, L_):
    clues = ["35 tens", "31 thousands", "25 ones", "423 hundreds", "14 ten thousands"]
    vals = ["350", "31,000", "?", "?", "?"]
    for i, s_ in enumerate(clues):
        x = PX0 + 24 + (i % 3) * 210; y = PY0 + 20 + (i // 3) * 70
        t_on = c[1][0] + .8 + 1.2 * i if i < 2 else c[2][0] + .3 * (i - 2)
        show_v = t >= t_on
        cards(fr, t, c[0][0] + .3 * i, [vals[i] if show_v else s_], x, y, w=200, h=56, size=20 if not show_v else 26, fill=TURQ if show_v else MINT)
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0]); a = int(255 * u); x0 = PX0 + 120; y0 = PY0 + 170
        for j, h in enumerate(PV): d.text((x0 + 30 + j * 70, y0), h, font=F("Bold", 18), fill=TURQ + (a,), anchor="ma")
        rows = [("", "", "", "3", "5", "0"), ("", "3", "1", "0", "0", "0"), ("?",) * 6, ("?",) * 6, ("?",) * 6]
        for r, row in enumerate(rows):
            if t < c[3][0] + .4 * r: continue
            for j, v in enumerate(row):
                if v: d.text((x0 + 30 + j * 70, y0 + 34 + r * 34), v, font=F("Bold", 24), fill=(DIM if v == "?" else WHITE) + (255,), anchor="ma")
        d.text((x0 - 20, y0 + 34 + 4 * 34), "+", font=F("Bold", 28), fill=WHITE + (a,), anchor="ma")
        d.line((x0, y0 + 210, x0 + 420, y0 + 210), fill=WHITE + (a,), width=3)
        d.text((x0 - 90, y0 + 222), "total", font=F("Bold", 22), fill=TURQ + (a,))
        for j in range(6): d.rounded_rectangle((x0 + 8 + j * 70, y0 + 218, x0 + 52 + j * 70, y0 + 256), 8, outline=TURQ + (a,), width=2)
        comp(fr, lay, 1)

def a_spot(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "ts_main", (PX0 + 12, PY0 + 12, PX0 + 300, PY0 + 270))
    text(fr, t, c[1][0], (PX0 + 320, PY0 + 30), "each number appears", 21, WHITE, "Medium")
    text(fr, t, c[1][0], (PX0 + 320, PY0 + 60), "as many times as its value", 21, WHITE, "Medium")
    text(fr, t, c[1][0] + 2.5, (PX0 + 320, PY0 + 100), "every column: at least", 21, WHITE, "Medium")
    text(fr, t, c[1][0] + 2.5, (PX0 + 320, PY0 + 130), "2 different numbers", 21, WHITE, "Medium")
    fring(fr, t, c[2][0], P, (0, .1, .3, 1), c[3][0])
    text(fr, t, c[3][0] + .3, (PX0 + 320, PY0 + 180), "9 circles", 26, TURQ, "Bold")
    chips(fr, t, c[3][0] + 1.5, ["4: four times"], PX0 + 320, PY0 + 222, 20, MINT)
    chips(fr, t, c[4][0], ["3: ?", "2: ?"], PX0 + 320, PY0 + 270, 20, (120, 190, 235), 14, .5)
    if t >= c[5][0]: fring(fr, t, c[5][0], P, (0, .1, .3, 1), c[6][0])
    text(fr, t, c[5][0] + .3, (PX0 + 320, PY0 + 330), "A: 3 different numbers", 22, WHITE, "Bold")
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 390), "sums:   A ?    B ?    C ?", 26, TURQ, "Bold")

# ---------------- practice ----------------
def a_p1(fr, t, c, L_):
    syms = ["□", "∧", "Z", "∑", "★", "S", "a", "<", "X", "Θ"]
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
        for i in range(10):
            x = PX0 + 28 + i * 61
            d.rounded_rectangle((x, PY0 + 24, x + 54, PY0 + 70), 8, fill=MINT + (a,)); d.text((x + 27, PY0 + 47), str(i), font=F("Bold", 24), fill=INK + (a,), anchor="mm")
            d.rounded_rectangle((x, PY0 + 78, x + 54, PY0 + 124), 8, fill=(255, 255, 255, a)); d.text((x + 27, PY0 + 101), syms[i], font=SYMF(26), fill=INK + (a,), anchor="mm")
        comp(fr, lay, 1)
    text(fr, t, c[1][0], (PX0 + 30, PY0 + 170), "10² = 10 × 10 = ?", 32, WHITE, "Bold")
    if t >= c[2][0]:
        text(fr, t, c[2][0], (PX0 + 30, PY0 + 250), "in symbols:", 24, TURQ, "Bold")
        slots(fr, t, c[2][0] + .4, 3, PX0 + 220, PY0 + 236, w=64, h=60, gap=12, txt=["?", "?", "?"])

def code_key(fr, t, t0, pairs, x, y, step=.35, w=46):
    """pairs: list of (top, bottom); draws the top row, then each bottom letter linked under it."""
    u = appear(t, t0)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for i, (a_, b_) in enumerate(pairs):
        xx = x + i * (w + 8)
        d.rounded_rectangle((xx, y, xx + w, y + 44), 8, fill=MINT + (int(255 * u),)); d.text((xx + w / 2, y + 22), a_, font=F("Bold", 24), fill=INK + (int(255 * u),), anchor="mm")
        ub = appear(t, t0 + .6 + step * i)
        if ub > 0:
            d.line((xx + w / 2, y + 46, xx + w / 2, y + 62), fill=TURQ + (int(255 * ub),), width=3)
            d.rounded_rectangle((xx, y + 64, xx + w, y + 108), 8, fill=TURQ + (int(255 * ub),)); d.text((xx + w / 2, y + 86), b_, font=F("Bold", 24), fill=INK + (int(255 * ub),), anchor="mm")
    comp(fr, lay, 1)

def a_p2(fr, t, c, L_):
    if t < c[1][0]:
        cards(fr, t, c[0][0], ["943 = BED", "12448 = SWEET"], PX0 + 30, PY0 + 30, w=280, h=60, gap=20, cols=2, size=26)
    code_key(fr, t, c[1][0], list(zip("943", "BED")), PX0 + 30, PY0 + 24)
    code_key(fr, t, c[2][0], list(zip("12448", "SWEET")), PX0 + 230, PY0 + 24)
    if t >= c[3][0]:
        slots(fr, t, c[3][0], 6, PX0 + 30, PY0 + 190, w=60, h=54, gap=10, txt=list("492311"))
        slots(fr, t, c[3][0] + .5, 6, PX0 + 30, PY0 + 262, w=60, h=54, gap=10, txt=["?"] * 6, fill=(120, 190, 235))

def a_p3(fr, t, c, L_):
    if t < c[1][0]:
        cards(fr, t, c[0][0], ["13479 = AQFJL", "5268 = DMPN"], PX0 + 30, PY0 + 30, w=280, h=60, gap=20, cols=2, size=26)
    code_key(fr, t, c[1][0], list(zip("13479", "AQFJL")), PX0 + 30, PY0 + 24)
    code_key(fr, t, c[1][0] + 3.0, list(zip("5268", "DMPN")), PX0 + 330, PY0 + 24)
    if t >= c[2][0]:
        slots(fr, t, c[2][0], 6, PX0 + 30, PY0 + 190, w=60, h=54, gap=10, txt=list("396824"))
        slots(fr, t, c[2][0] + .5, 6, PX0 + 30, PY0 + 262, w=60, h=54, gap=10, txt=["?"] * 6, fill=(120, 190, 235))

def a_p4(fr, t, c, L_):
    words = [("ROSE", "6821"), ("CHAIR", "73456"), ("PREACH", "961473")]
    if t < c[1][0]:
        cards(fr, t, c[0][0], [f"{a_} = {b_}" for a_, b_ in words], PX0 + 30, PY0 + 30, w=290, h=56, gap=16, cols=2, size=24)
    code_key(fr, t, c[1][0], list(zip(*words[0])), PX0 + 24, PY0 + 20, w=40)
    code_key(fr, t, c[1][0] + 3.5, list(zip(*words[1])), PX0 + 230, PY0 + 20, w=40)
    if t >= c[2][0]:
        for xx in (PX0 + 24, PX0 + 230 + 4 * 48):
            ring(fr, (xx, PY0 + 20, xx + 40, PY0 + 64), t, c[2][0], AMBER, a=1 - appear(t, c[3][0], .3), r=8)
        tagline(fr, t, c[2][0] + .6, (PX0 + 24, PY0 + 150), "R: the same digit every time?", 20, MINT)
    if t >= c[3][0]:
        slots(fr, t, c[3][0], 6, PX0 + 30, PY0 + 220, w=60, h=54, gap=10, txt=list("SEARCH"))
        slots(fr, t, c[3][0] + .5, 6, PX0 + 30, PY0 + 290, w=60, h=54, gap=10, txt=["?"] * 6, fill=(120, 190, 235))

def a_p5(fr, t, c, L_):
    key = [("©", ">"), ("®", "≥"), ("=", "="), ("*", "<"), ("$", "≤")]
    for i, (s_, m_) in enumerate(key):
        x = PX0 + 28 + i * 124
        cards(fr, t, c[0][0] + .3 * i, [s_], x, PY0 + 22, w=52, h=48, size=26)
        if t >= c[2][0] + .3 * i: cards(fr, t, c[2][0] + .3 * i, [m_], x + 58, PY0 + 22, w=52, h=48, size=26, fill=TURQ)
    st = [("U = V", "U = V"), ("V * N", "V < N"), ("R $ U", "R ≤ U")]
    for i, (raw, sig) in enumerate(st):
        s_ = sig if t >= c[2][0] + 1.8 + .5 * i else raw
        cards(fr, t, c[1][0] + .4 * i, [s_], PX0 + 28 + i * 200, PY0 + 110, w=180, h=56, size=26, fill=MINT if s_ == raw else (120, 190, 235))
    if t >= c[3][0]:
        text(fr, t, c[3][0] + .4, (PX0 + 40, PY0 + 210), "R  ≤  U  =  V  <  N", 34, WHITE, "Bold")
        text(fr, t, c[3][0] + 2.0, (PX0 + 40, PY0 + 280), "I.  R  ?  N", 30, TURQ, "Bold")
        text(fr, t, c[3][0] + 2.6, (PX0 + 330, PY0 + 280), "II.  U  ?  N", 30, TURQ, "Bold")

def countbar(fr, t, t0, y, label, a_txt, b_txt, x0=None, x1=None):
    u = appear(t, t0)
    if u <= 0: return
    x0 = x0 or PX0 + 30; x1 = x1 or PX1 - 30
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
    d.text((x0, y), label, font=F("Bold", 20), fill=TURQ + (a,))
    d.rounded_rectangle((x0, y + 30, x1, y + 56), 13, fill=(70, 95, 115, a))
    d.text((x0 + 6, y + 62), a_txt, font=F("Bold", 18), fill=WHITE + (a,)); d.text((x1 - 6, y + 62), b_txt, font=F("Bold", 18), fill=WHITE + (a,), anchor="ra")
    comp(fr, lay, 1)

def a_p6(fr, t, c, L_):
    countbar(fr, t, c[0][0], PY0 + 16, "whole class", "Meeta: 8th from the front", "52nd from the back")
    countbar(fr, t, c[0][0] + 3.0, PY0 + 116, "boys", "Amar: 6th", "26th from the back")
    if t >= c[3][0]:
        text(fr, t, c[3][0] + .4, (PX0 + 30, PY0 + 216), "front + back − 1 = how many", 24, TURQ, "Bold")
        text(fr, t, c[3][0] + 1.4, (PX0 + 30, PY0 + 254), "class: ?     boys: ?", 24, WHITE, "Bold")
    countbar(fr, t, c[1][0], PY0 + 300, "girls", "Meeta: 3rd", "? from the other end")

def a_p7(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u); cw = 29; x0 = PX0 + 25; y = PY0 + 120
    old = 8 - 1
    for i in range(21):
        x = x0 + i * cw; f = MINT
        if i == 11 and t >= c[0][0] + .8: f = TURQ
        d.rounded_rectangle((x, y, x + cw - 5, y + 40), 6, fill=f + (a,))
    d.text((x0, y - 34), "left", font=F("Bold", 20), fill=WHITE + (a,)); d.text((x0 + 21 * cw - 5, y - 34), "right", font=F("Bold", 20), fill=WHITE + (a,), anchor="ra")
    if t >= c[0][0] + .8: d.text((x0 + 11 * cw + 12, y + 50), "12th", font=F("Bold", 18), fill=TURQ, anchor="ma")
    comp(fr, lay, 1)
    text(fr, t, c[1][0] + 1.0, (PX0 + 30, PY0 + 220), "she moved 4 places to the right", 22, AMBER, "Bold")
    text(fr, t, c[2][0] + .3, (PX0 + 30, PY0 + 260), "old place from the left: ?", 24, WHITE, "Bold")
    text(fr, t, c[2][0] + 2.0, (PX0 + 30, PY0 + 304), "from the right end: ?", 26, TURQ, "Bold")

def a_p8(fr, t, c, L_):
    u = appear(t, c[1][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u); y = PY0 + 90
        for i in range(10):
            x = PX0 + 30 + i * 60; d.rounded_rectangle((x, y, x + 50, y + 50), 10, outline=WHITE + (a,), width=3)
        d.text((PX0 + 30, y + 60), "North end?", font=F("Bold", 18), fill=TURQ + (a,)); d.text((PX0 + 620, y + 60), "South end?", font=F("Bold", 18), fill=TURQ + (a,), anchor="ra")
        d.text((PX0 + 330, y - 60), "all face West", font=F("Bold", 22), fill=WHITE + (a,), anchor="ma")
        comp(fr, lay, 1)
    if t < c[1][0]: cards(fr, t, c[0][0], list("ABCDEFGHIJ"), PX0 + 30, PY0 + 60, w=50, h=50, gap=10, cols=10, size=24, stagger=.1)
    if t >= c[2][0]:
        text(fr, t, c[2][0] + .3, (PX0 + 30, PY0 + 240), "E", 26, TURQ, "Bold")
        slots(fr, t, c[2][0] + .3, 4, PX0 + 66, PY0 + 236, w=34, h=34, gap=6)
        text(fr, t, c[2][0] + .3, (PX0 + 236, PY0 + 240), "A", 26, TURQ, "Bold")
        chips(fr, t, c[2][0] + 2.0, ["A  J  D", "E  G  F"], PX0 + 300, PY0 + 238, 20, MINT, 14, 1.0)
        tagline(fr, t, c[3][0], (PX0 + 30, PY0 + 320), "at an end for sure?", 20, (120, 190, 235))

def a_p9(fr, t, c, L_):
    fills = {(0, 1): ("pink", c[2][0] + .6), (0, 2): ("white", c[2][0] + 1.0), (3, 1): ("blue", c[2][0] + 1.8), (2, 2): ("green", c[2][0] + 2.6)}
    table(fr, t, c[1][0], ["", "Shirt", "Shorts"], list("ABCDE"), PX0 + 40, PY0 + 18, [100, 220, 220], 52, 22, fills, 1, c[3][0])
    if t < c[1][0]: cards(fr, t, c[0][0], list("ABCDE"), PX0 + 40, PY0 + 60, w=80, h=60, gap=16, cols=5, size=28)
    tagline(fr, t, c[1][0] + .8, (PX0 + 40, PY0 + 340), "shirt and shorts: never the same colour", 18, MINT)

def a_p10(fr, t, c, L_):
    cards(fr, t, c[0][0], list("PQRST"), PX0 + 30, PY0 + 24, w=100, h=64, gap=24, cols=5, size=32, stagger=.2)
    chips(fr, t, c[0][0] + 2.5, ["football", "chess", "hockey"], PX0 + 30, PY0 + 280, 22, (120, 190, 235), 16, .4)
    for x in (0, 3):
        tagline(fr, t, c[1][0] + .6 + .3 * x, (PX0 + 30 + x * 124, PY0 + 106), "no game", 18, MINT)
    tagline(fr, t, c[0][0] + 4.0, (PX0 + 30 + 124, PY0 + 150), "not chess, not hockey", 18, MINT)
    for x in (2, 4): text(fr, t, c[2][0] + .5, (PX0 + 80 + x * 124, PY0 + 100), "?", 34, AMBER, "Bold", "ma")
    text(fr, t, c[3][0], (PX0 + 30, PY0 + 350), "football: ?", 28, TURQ, "Bold")
