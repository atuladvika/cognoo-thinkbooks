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

# ---------------- Class 8 Chapter 1 panels ----------------
SYMF = lambda s: ImageFont.truetype("/home/claude/c7w/class7/fonts/DejaVuSansMono-Bold.ttf", s)
PV = ["L", "TTh", "Th", "H", "T", "O"]
def chips(fr, t, t0, items, x, y, size=20, col=MINT, gap=10, stagger=.4):
    """Row of tag pills; items = strings. Returns nothing."""
    xx = x
    for i, s_ in enumerate(items):
        tagline(fr, t, t0 + stagger * i, (xx, y), s_, size, col); xx += F("Bold", size).getlength(s_) + 24 + gap
def blink_ring(fr, t, t0, box, dur=.9, col=TURQ, r=8):
    if t0 <= t < t0 + dur + .3: ring(fr, box, t, t0, col, a=1 - appear(t, t0 + dur, .2), r=r)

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

def a_q1(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q1", (PX0 + 12, PY0 + 12, PX0 + 330, PY0 + 330))
    circ = {"25": (.25, .25), "106": (.75, .25), "13": (.25, .51), "117": (.75, .51), "85": (.5, .75)}
    def cr(k, t0, t1=None):
        x, y = circ[k]; fring(fr, t, t0, P, (x - .11, y - .11, x + .11, y + .11), t1)
    cr("25", c[1][0], c[3][0])
    for x, y in ((.12, .13), (.37, .38)): fring(fr, t, c[1][0] + 1.0, P, (x - .07, y - .07, x + .07, y + .07), c[3][0], AMBER)
    text(fr, t, c[2][0], (PX0 + 350, PY0 + 30), "25: 4 and 3", 26, WHITE, "Bold")
    text(fr, t, c[2][0] + .4, (PX0 + 350, PY0 + 66), "how?", 26, TURQ, "Bold")
    if t >= c[3][0]:
        cr("13", c[3][0] + .3, c[3][0] + 2.0); cr("106", c[3][0] + 2.0, c[4][0])
        text(fr, t, c[3][0] + .3, (PX0 + 350, PY0 + 120), "13: 3 and 2", 24, WHITE, "Bold")
        text(fr, t, c[3][0] + 2.0, (PX0 + 350, PY0 + 156), "106: 5 and 9", 24, WHITE, "Bold")
    if t >= c[4][0]:
        cr("117", c[4][0], c[5][0] + 1.5); cr("85", c[4][0] + 1.0, c[5][0] + 1.5)
        text(fr, t, c[4][0], (PX0 + 350, PY0 + 220), "117: 9 and B", 24, WHITE, "Bold")
        text(fr, t, c[4][0] + 1.0, (PX0 + 350, PY0 + 256), "85: B and A", 24, WHITE, "Bold")
    text(fr, t, c[5][0], (PX0 + 350, PY0 + 320), "B ?   A ?", 28, TURQ, "Bold")
    text(fr, t, c[5][0] + .6, (PX0 + 30, PY0 + 380), "A + B = ?", 28, TURQ, "Bold")

def a_q2(fr, t, c, L_):
    sq = [1, 4, 9, 16, 25, 36, 49, 64, 81]; cu = [1, 8, 27, 64]
    if t >= c[3][0]:
        text(fr, t, c[3][0], (PX0 + 24, PY0 + 22), "squares up to 99", 20, TURQ, "Bold")
        cards(fr, t, c[3][0] + .3, [str(v) for v in sq], PX0 + 24, PY0 + 54, w=62, h=52, gap=8, cols=9, size=22, stagger=.12)
        text(fr, t, c[3][0] + 2.0, (PX0 + 24, PY0 + 130), "cubes up to 99", 20, TURQ, "Bold")
        cards(fr, t, c[3][0] + 2.3, [str(v) for v in cu], PX0 + 24, PY0 + 162, w=62, h=52, gap=8, cols=9, size=22, fill=(120, 190, 235), stagger=.2)
    tagline(fr, t, c[4][0] + .5, (PX0 + 350, PY0 + 172), "both a square and a cube?", 18, MINT)
    if t >= c[5][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[5][0]); a = int(255 * u)
        d.rounded_rectangle((PX0 + 24, PY0 + 250, PX0 + 420, PY0 + 320), 14, outline=TURQ + (a,), width=3)
        d.text((PX0 + 44, PY0 + 285), "3 cubes + 3 squares", font=F("Bold", 24), fill=WHITE + (a,), anchor="lm")
        d.text((PX0 + 440, PY0 + 285), "fewest numbers: ?", font=F("Bold", 22), fill=TURQ + (a,), anchor="lm")
        comp(fr, lay, 1)
    amber(fr, t, c[2][0], "MINIMUM, DISTINCT numbers")

def a_q3(fr, t, c, L_):
    nums = list(range(10, 23))
    cards(fr, t, c[0][0], [str(v) for v in nums], PX0 + 20, PY0 + 24, w=42, h=44, gap=6, cols=13, size=18, stagger=.06,
          hi=set(range(12)) if t >= c[3][0] + 2.5 else None)
    text(fr, t, c[3][0] + .5, (PX0 + 20, PY0 + 84), "10³ = 1000: 4 digits", 20, WHITE, "Bold")
    text(fr, t, c[3][0] + 1.5, (PX0 + 360, PY0 + 84), "22³: 5 digits", 20, WHITE, "Bold")
    text(fr, t, c[0][0] + 1.0, (PX0 + 470, PY0 + 128), "A < C < B", 24, TURQ, "Bold")
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[4][0]); a = int(255 * u); x0, y0 = PX0 + 24, PY0 + 140
        for j, h in enumerate(("AB", "last digit", "cube ends in C")): d.text((x0 + [0, 90, 250][j], y0), h, font=F("Bold", 20), fill=TURQ + (a,))
        for r, (ab, ld) in enumerate((("12", "2"), ("13", "3"), ("14", "4"))):
            if t < c[4][0] + .5 + .5 * r: continue
            yy = y0 + 40 + r * 40
            d.text((x0, yy), ab, font=F("Bold", 22), fill=WHITE); d.text((x0 + 120, yy), ld, font=F("Bold", 22), fill=WHITE)
            d.rounded_rectangle((x0 + 300, yy - 4, x0 + 350, yy + 30), 8, outline=DIM, width=2); d.text((x0 + 325, yy + 13), "?", font=F("Bold", 20), fill=DIM, anchor="mm")
        d.text((x0, y0 + 160), "…", font=F("Bold", 24), fill=WHITE + (a,))
        comp(fr, lay, 1)
    amber(fr, t, c[2][0], "The cube has 4 digits")

def a_q4(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
        def node(x, y, s, col=MINT): d.rounded_rectangle((x - 34, y - 24, x + 34, y + 24), 12, fill=col + (a,)); d.text((x, y), s, font=F("Bold", 24), fill=INK + (a,), anchor="mm")
        node(PX0 + 200, PY0 + 50, "56")
        if t >= c[2][0]:
            for x, s in ((PX0 + 120, "8"), (PX0 + 300, "7")):
                d.line((PX0 + 200, PY0 + 74, x, PY0 + 106), fill=WHITE + (a,), width=3); node(x, PY0 + 130, s)
        if t >= c[2][0] + 1.5:
            for x in (PX0 + 50, PX0 + 120, PX0 + 190):
                d.line((PX0 + 120, PY0 + 154, x, PY0 + 186), fill=WHITE + (a,), width=3); node(x, PY0 + 210, "2", TURQ)
            node(PX0 + 300, PY0 + 210, "7", TURQ)
        comp(fr, lay, 1)
    if t >= c[3][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[3][0])
        d.rounded_rectangle((PX0 + 8, PY0 + 176, PX0 + 232, PY0 + 244), 30, outline=TURQ + (int(255 * u),), width=4)
        tick(d, PX0 + 210, PY0 + 270, 12)
        d.rounded_rectangle((PX0 + 262, PY0 + 176, PX0 + 520, PY0 + 244), 30, outline=AMBER + (int(255 * u),), width=4)
        for k in range(2):
            x = PX0 + 360 + k * 76; d.rounded_rectangle((x, PY0 + 186, x + 62, PY0 + 234), 12, outline=AMBER + (int(255 * u),), width=3)
            d.text((x + 31, PY0 + 210), "?", font=F("Bold", 24), fill=AMBER + (int(255 * u),), anchor="mm")
        comp(fr, lay, 1)
        text(fr, t, c[3][0] + .3, (PX0 + 30, PY0 + 290), "every prime: groups of three", 22, TURQ, "Bold")
    text(fr, t, c[5][0], (PX0 + 400, PY0 + 40), "k = ?", 30, TURQ, "Bold")
    amber(fr, t, c[1][0], "The SMALLEST k")

def a_q5(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q5", (PX0 + 12, PY0 + 12, PX0 + 330, PY0 + 200))
    text(fr, t, c[1][0] + .5, (PX0 + 350, PY0 + 30), "square of 16", 22, WHITE, "Bold")
    text(fr, t, c[1][0] + 1.5, (PX0 + 350, PY0 + 62), "16 × 16 = 256", 22, TURQ, "Bold")
    text(fr, t, c[2][0], (PX0 + 350, PY0 + 110), "cube of 15", 22, WHITE, "Bold")
    text(fr, t, c[2][0] + .6, (PX0 + 350, PY0 + 142), "15 × 15 × 15 = 3375", 22, TURQ, "Bold")
    if t >= c[3][0]:
        text(fr, t, c[3][0], (PX0 + 30, PY0 + 236), "square of 14", 24, WHITE, "Bold")
        text(fr, t, c[3][0] + .6, (PX0 + 300, PY0 + 236), "cube of 12", 24, WHITE, "Bold")
        slots(fr, t, c[3][0] + .3, 1, PX0 + 60, PY0 + 280, w=110, h=56, txt=["?"])
        text(fr, t, c[3][0] + .8, (PX0 + 225, PY0 + 290), "+", 34, WHITE, "Bold", "ma")
        slots(fr, t, c[3][0] + .9, 1, PX0 + 320, PY0 + 280, w=110, h=56, txt=["?"])
        text(fr, t, c[4][0], (PX0 + 470, PY0 + 290), "= ?", 34, TURQ, "Bold")

def a_q6(fr, t, c, L_):
    mul = [5, 10, 15, 20, 25, 30, 35]
    cards(fr, t, c[0][0], [str(v) for v in mul], PX0 + 30, PY0 + 24, w=76, h=56, gap=14, cols=7, size=26, stagger=.15,
          hi={1, 2, 3, 4, 5} if t >= c[2][0] + 3.0 else None)
    if t >= c[2][0] + 1.0:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0] + 1.0)
        cross(d, PX0 + 68, PY0 + 52, 22); cross(d, PX0 + 68 + 6 * 90, PY0 + 52, 22); comp(fr, lay, u)
        text(fr, t, c[2][0] + 1.0, (PX0 + 30, PY0 + 96), "5² = 25: 2 digits", 20, WHITE, "Bold")
        text(fr, t, c[2][0] + 1.6, (PX0 + 380, PY0 + 96), "35² = 1225: 4 digits", 20, WHITE, "Bold")
    chips(fr, t, c[3][0] + .8, ["ends in 0: square ends in ?", "ends in 5: square ends in ?"], PX0 + 30, PY0 + 160, 18, MINT, 12, 1.5)
    if t >= c[4][0]:
        text(fr, t, c[4][0], (PX0 + 30, PY0 + 236), "remainder by 100 = last two digits", 22, WHITE, "Bold")
        slots(fr, t, c[4][0] + .4, 3, PX0 + 30, PY0 + 280, w=60, h=56, gap=8, txt=["X", "Y", "Z"], hi=(1, 2), hi_t=c[4][0] + .8)
        text(fr, t, c[4][0] + 1.0, (PX0 + 260, PY0 + 292), "highest: ?", 26, TURQ, "Bold")
    amber(fr, t, c[1][0], "The REMAINDER when divided by 100")

def a_q7(fr, t, c, L_):
    rows = [("2", "1"), ("3", "2"), ("4", "3")]
    for i, (a_, b_) in enumerate(rows):
        y = PY0 + 30 + i * 56
        if t < c[0][0] + .5 * i: continue
        lay = layer(); d = ImageDraw.Draw(lay); x = PX0 + 30; hi = t >= c[2][0] + .8 * i
        for s_, col in ((f"{a_}³ − {b_}³ = 1 + ", WHITE), (a_, TURQ if hi else WHITE), (" × ", WHITE), (b_, (120, 190, 235) if hi else WHITE), (" × ", WHITE), ("3", AMBER if hi else WHITE)):
            d.text((x, y), s_, font=F("Bold", 28), fill=col + (255,)); x += F("Bold", 28).getlength(s_)
        comp(fr, lay, appear(t, c[0][0] + .5 * i))
    if t >= c[3][0]:
        text(fr, t, c[3][0], (PX0 + 30, PY0 + 210), "13³ − 12³ = 1 +", 28, WHITE, "Bold")
        slots(fr, t, c[3][0] + .4, 3, PX0 + 300, PY0 + 204, w=56, h=46, gap=34, txt=["?", "?", "?"])
        for k in range(2): text(fr, t, c[3][0] + .4, (PX0 + 300 + 56 + 17 + k * 90, PY0 + 212), "×", 26, WHITE, "Bold", "ma")
    if t >= c[4][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[4][0]); a = int(255 * u)
        d.text((PX0 + 30, PY0 + 290), "digit", font=F("Bold", 20), fill=TURQ + (a,)); d.text((PX0 + 30, PY0 + 330), "times", font=F("Bold", 20), fill=TURQ + (a,))
        for j in range(4):
            x = PX0 + 140 + j * 90; d.text((x, PY0 + 290), str(j + 1), font=F("Bold", 22), fill=WHITE + (a,), anchor="ma")
            d.text((x, PY0 + 330), "?", font=F("Bold", 22), fill=DIM + (a,), anchor="ma")
        comp(fr, lay, 1)

def a_q8(fr, t, c, L_):
    G = [["64", "", "", "4"], ["27", "125", "", ""], ["8", "", "9", "25"], ["", "", "16", ""]]
    cs = 58; x0, y0 = PX0 + 24, PY0 + 24
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); a = int(255 * u)
        for r in range(4):
            for k in range(4):
                x = x0 + k * cs; y = y0 + r * cs; full = r in (0, 2) and t >= c[4][0]
                d.rectangle((x, y, x + cs, y + cs), fill=((40, 80, 105) if full else (255, 255, 255)) + (a,), outline=NAVY + (a,), width=2)
                if G[r][k]: d.text((x + cs / 2, y + cs / 2), G[r][k], font=F("Bold", 20), fill=(WHITE if full else INK) + (a,), anchor="mm")
        comp(fr, lay, 1)
    if t >= c[4][0] + 1.0:
        lay = layer(); d = ImageDraw.Draw(lay); x = x0 + 1 * cs; y = y0 + 2 * cs
        d.text((x + cs / 2, y + cs / 2), "?", font=F("Bold", 26), fill=AMBER, anchor="mm"); comp(fr, lay, appear(t, c[4][0] + 1.0))
    if t >= c[0][0] + 1.0:
        pairs = ["4 · 8", "9 · 27", "16 · 64", "25 · 125"]
        for i, s_ in enumerate(pairs):
            tagline(fr, t, c[0][0] + 1.0 + .4 * i if t < c[5][0] else c[5][0] + 1.0 * i, (PX0 + 300, PY0 + 24 + i * 44), s_ + "  × 2", 18,
                    TURQ if (t >= c[5][0] + 1.0 * i and t < c[6][0]) else MINT)
    if t >= c[6][0]:
        k = int((t - c[6][0]) / 0.9) % 3; r = int((t - c[6][0]) / 2.7) % 3
        lay = layer(); d = ImageDraw.Draw(lay); bx = x0 + k * cs; by = y0 + r * cs
        for (dx, dy) in ((1, 0), (0, 1), (1, 1)): d.rectangle((bx + dx * cs, by + dy * cs, bx + dx * cs + cs, by + dy * cs + cs), outline=TURQ, width=5)
        comp(fr, lay, 1)
        text(fr, t, c[6][0], (PX0 + 300, PY0 + 210), "Shape A sum: ?", 24, TURQ, "Bold")
    amber(fr, t, c[3][0], "Shape A WITHOUT rotation")

def a_q9(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q9", (PX0 + 12, PY0 + 12, PX1 - 12, PY0 + 250))
    fring(fr, t, c[1][0], P, (0, .1, .45, .32), c[2][0])
    tagline(fr, t, c[1][0] + 1.0, (PX0 + 30, PY0 + 270), "red: 4 into 15, how?", 20, MINT)
    for i, fy in enumerate((.32, .52)): fring(fr, t, c[2][0] + .9 * i, P, (0, fy, .45, fy + .2), c[2][0] + .9 * i + .85)
    chips(fr, t, c[3][0] + .6, ["red: rule?", "yellow: rule?", "green: rule?"], PX0 + 30, PY0 + 320, 20, (120, 190, 235), 14, .5)
    if t >= c[4][0]: fring(fr, t, c[4][0], P, (0, .74, 1, .96))
    text(fr, t, c[5][0], (PX0 + 30, PY0 + 380), "A + B + C = ?", 28, TURQ, "Bold")

def a_q10(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "q10", (PX0 + 12, PY0 + 12, PX0 + 340, PY0 + 290))
    if t >= c[1][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[1][0]); a = int(255 * u); x, y = PX0 + 400, PY0 + 40
        d.rectangle((x, y, x + 160, y + 160), fill=MINT + (a,), outline=TURQ + (a,), width=4)
        d.text((x + 80, y + 80), "area", font=F("Bold", 22), fill=INK + (a,), anchor="mm"); d.text((x + 80, y + 110), "16 × 9", font=F("Bold", 24), fill=INK + (a,), anchor="mm")
        d.text((x + 80, y + 172), "side = ?", font=F("Bold", 24), fill=TURQ + (a,), anchor="ma")
        comp(fr, lay, 1)
        fring(fr, t, c[1][0], P, (.04, .25, .24, .96), c[2][0])
    if t >= c[2][0]:
        for i, (a_, b_) in enumerate(((.26, .46), (.48, .69))): fring(fr, t, c[2][0] + 1.0 * i, P, (a_, .25, b_, .96), c[2][0] + 1.0 * i + .95)
        text(fr, t, c[2][0] + .3, (PX0 + 30, PY0 + 320), "bottom from the two above: link?", 22, WHITE, "Bold")
    if t >= c[3][0]:
        fring(fr, t, c[3][0], P, (.71, .25, .93, .96))
        text(fr, t, c[3][0] + .3, (PX0 + 30, PY0 + 370), "12 and 27: ?", 26, TURQ, "Bold")

def a_spot(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "ts_main", (PX0 + 12, PY0 + 12, PX0 + 262, PY0 + 330))
    rules = ["labels 1, 2, 3", "no same neighbours in a column", "no same tops side by side", "top + bottom: the same total"]
    for i, s_ in enumerate(rules):
        t0 = [c[0][0] + 2, c[1][0], c[1][0] + 3.0, c[2][0]][i]
        text(fr, t, t0, (PX0 + 276, PY0 + 24 + i * 34), s_, 18, WHITE, "Medium")
    if t >= c[4][0]:
        fring(fr, t, c[4][0], P, (.5, .35, .7, .92), c[5][0])
        text(fr, t, c[4][0] + .5, (PX0 + 276, PY0 + 180), "C: top 2, bottom ?", 22, TURQ, "Bold")
    tagline(fr, t, c[5][0], (PX0 + 276, PY0 + 222), "top + bottom = ?", 18, MINT)
    for i, fb in enumerate(((.73, .08, .93, .95), (.25, .02, .46, .95), (.02, .2, .22, .95))):
        t0 = c[5][0] + 1.6 + 1.0 * i
        if t0 < c[6][0]: fring(fr, t, t0, P, fb, t0 + .95)
    text(fr, t, c[5][0] + 1.6, (PX0 + 276, PY0 + 262), "D, then B, then A", 22, WHITE, "Bold")
    text(fr, t, c[6][0], (PX0 + 30, PY0 + 380), "shaded:  1s ?   2s ?   3s ?", 26, TURQ, "Bold")

# ---------------- practice ----------------
def a_p1(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s1", (PX0 + 12, PY0 + 12, PX1 - 12, PY0 + 200))
    fring(fr, t, c[1][0], P, (0, 0, .3, 1), c[2][0] + 2.5)
    text(fr, t, c[1][0] + 1.0, (PX0 + 30, PY0 + 230), "3, 4, 5, 2  make 14: how?", 24, WHITE, "Bold")
    if t >= c[2][0] + 2.5: fring(fr, t, c[2][0] + 2.5, P, (.35, 0, .65, 1), c[3][0])
    text(fr, t, c[2][0] + 2.5, (PX0 + 30, PY0 + 274), "same rule for 18?", 24, TURQ, "Bold")
    if t >= c[3][0]: fring(fr, t, c[3][0], P, (.7, 0, 1, 1))
    text(fr, t, c[3][0] + .3, (PX0 + 30, PY0 + 330), "6, 8, 7, 5:  ?", 28, TURQ, "Bold")

def a_p2(fr, t, c, L_):
    cards(fr, t, c[0][0], ["4", "8", "16", "9", "25"], PX0 + 40, PY0 + 30, w=100, h=64, gap=20, cols=5, size=30)
    if t >= c[1][0]:
        for i, (r_, sq) in enumerate(((1, 1), (2, 4), (3, 9), (4, 16), (5, 25), (6, 36))):
            text(fr, t, c[1][0] + .4 * i, (PX0 + 70 + i * 100, PY0 + 150), str(sq), 26, WHITE, "Bold", "ma")
            text(fr, t, c[1][0] + .4 * i, (PX0 + 70 + i * 100, PY0 + 188), f"{r_} × {r_}", 20, DIM, "Medium", "ma")
    text(fr, t, c[2][0], (PX0 + 40, PY0 + 260), "What do four of them share?", 24, TURQ, "Bold")

def a_p3(fr, t, c, L_):
    u = appear(t, c[0][0])
    if u > 0:
        lay = layer(); d = ImageDraw.Draw(lay); x0, y0 = PX0 + 24, PY0 + 40
        rowsv = [("place", ["1", "2", "3", "4", "5", "6", "7"]), ("term", ["−2", "4", "22", "58", "118", "208", "?"])]
        if t >= c[1][0] + .5: rowsv.append(("cube", ["1", "8", "27", "64", "…", "", ""]))
        if t >= c[1][0] + 3.0: rowsv.append(("how far?", ["?", "?", "?", "?", "?", "?", "?"]))
        for r, (lab, vals) in enumerate(rowsv):
            d.text((x0, y0 + r * 60), lab, font=F("Bold", 22), fill=TURQ)
            for j, v in enumerate(vals): d.text((x0 + 170 + j * 66, y0 + r * 60), v, font=F("Bold", 24), fill=WHITE, anchor="ma")
        comp(fr, lay, u)

def a_p4(fr, t, c, L_):
    text(fr, t, c[0][0], (PX0 + 30, PY0 + 30), "√1296 ÷ ? = ? ÷ 2.25", 32, WHITE, "Bold")
    text(fr, t, c[1][0] + .6, (PX0 + 30, PY0 + 100), "√1296 ÷ x = x ÷ 2.25", 30, (120, 190, 235), "Bold")
    text(fr, t, c[1][0] + 2.0, (PX0 + 30, PY0 + 160), "x × x = √1296 × 2.25", 30, TURQ, "Bold")
    chips(fr, t, c[2][0] + 1.0, ["34 × 34?", "36 × 36?", "44 × 44?", "46 × 46?"], PX0 + 30, PY0 + 240, 20, MINT, 12, .5)
    text(fr, t, c[3][0], (PX0 + 30, PY0 + 320), "x = ?", 30, TURQ, "Bold")

def a_p5(fr, t, c, L_):
    key = [("×", "÷"), ("−", "×"), ("÷", "+"), ("+", "−")]
    for i, (s_, m_) in enumerate(key):
        x = PX0 + 30 + i * 156
        cards(fr, t, c[0][0] + .8 * i, [s_], x, PY0 + 22, w=56, h=50, size=30)
        cards(fr, t, c[0][0] + .8 * i + .3, [m_], x + 64, PY0 + 22, w=56, h=50, size=30, fill=TURQ)
    raw = "(3 − 15 ÷ 19) × 8 + 6"; real = "(3 × 15 + 19) ÷ 8 − 6"
    text(fr, t, c[0][0] + 1.0, (PX0 + 30, PY0 + 110), raw, 32, WHITE, "Bold")
    text(fr, t, c[1][0] + .8, (PX0 + 30, PY0 + 170), real, 32, TURQ, "Bold")
    if t >= c[2][0]:
        for i, s_ in enumerate(("bracket", "divide", "subtract")):
            text(fr, t, c[2][0] + 1.0 * i, (PX0 + 30 + i * 210, PY0 + 250), s_, 22, WHITE, "Bold")
            slots(fr, t, c[2][0] + 1.0 * i + .3, 1, PX0 + 30 + i * 210, PY0 + 290, w=110, h=50, txt=["?"])

def a_p6(fr, t, c, L_):
    pairs = ["3 : 8", "6 : 35", "7 : 50", "1 : 0", "9 : 80"]
    cards(fr, t, c[0][0], pairs, PX0 + 30, PY0 + 30, w=190, h=56, gap=14, cols=3, size=26)
    tagline(fr, t, c[1][0] + 2.0, (PX0 + 30, PY0 + 190), "3 × 3 = 9", 20, MINT); tagline(fr, t, c[1][0] + 2.6, (PX0 + 190, PY0 + 190), "9 × 9 = 81", 20, MINT)
    text(fr, t, c[1][0] + 3.2, (PX0 + 370, PY0 + 192), "how far?", 24, TURQ, "Bold")
    for i in range(5):
        t0 = c[2][0] + .6 * i; x = PX0 + 30 + (i % 3) * 204; y = PY0 + 30 + (i // 3) * 70
        ring(fr, (x, y, x + 190, y + 56), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)

def a_p7(fr, t, c, L_):
    series(fr, t, c[0][0], [2, 12, 36, 80, 150, "?"], PX0 + 30, PY0 + 30, w=90, h=60, gap=14, size=28)
    text(fr, t, c[1][0] + 1.0, (PX0 + 30 + 104 + 45, PY0 + 104), "8 + 4", 22, TURQ, "Bold", "ma")
    text(fr, t, c[1][0] + 2.5, (PX0 + 30 + 208 + 45, PY0 + 104), "27 + 9", 22, TURQ, "Bold", "ma")
    if t >= c[2][0]:
        lay = layer(); d = ImageDraw.Draw(lay); u = appear(t, c[2][0]); a = int(255 * u); x0, y0 = PX0 + 30, PY0 + 180
        rows = [("place", ["2", "3", "…", "6"]), ("cube", ["8", "27", "…", "?"]), ("square", ["4", "9", "…", "?"])]
        for r, (lab, vals) in enumerate(rows):
            d.text((x0, y0 + r * 50), lab, font=F("Bold", 22), fill=TURQ + (a,))
            for j, v in enumerate(vals): d.text((x0 + 180 + j * 100, y0 + r * 50), v, font=F("Bold", 24), fill=WHITE + (a,), anchor="ma")
        comp(fr, lay, 1)

def a_p8(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s8", (PX0 + 12, PY0 + 12, PX0 + 300, PY0 + 300))
    fring(fr, t, c[1][0], P, (0, 0, .68, .34), c[2][0])
    text(fr, t, c[1][0] + 1.0, (PX0 + 320, PY0 + 40), "17 − 15 = ?", 24, WHITE, "Bold")
    text(fr, t, c[1][0] + 2.5, (PX0 + 320, PY0 + 80), "? cubed: 8?", 24, TURQ, "Bold")
    if t >= c[2][0]: fring(fr, t, c[2][0] + 1.5, P, (0, .34, 1, .67), c[3][0])
    text(fr, t, c[2][0] + 1.5, (PX0 + 320, PY0 + 140), "99, 95: 64?", 24, WHITE, "Bold")
    if t >= c[3][0]: fring(fr, t, c[3][0], P, (0, .67, 1, 1))
    tagline(fr, t, c[3][0] + .5, (PX0 + 320, PY0 + 200), "36 and 45: watch the order!", 18, MINT)

def a_p9(fr, t, c, L_):
    pairs = ["4 : 63", "1 : 0", "5 : 124", "2 : 15", "3 : 26"]
    cards(fr, t, c[0][0], pairs, PX0 + 30, PY0 + 30, w=190, h=56, gap=14, cols=3, size=26)
    tagline(fr, t, c[1][0] + 1.5, (PX0 + 30, PY0 + 190), "4 × 4 × 4 = 64", 20, MINT); tagline(fr, t, c[1][0] + 3.5, (PX0 + 250, PY0 + 190), "5 × 5 × 5 = 125", 20, MINT)
    text(fr, t, c[1][0] + 4.0, (PX0 + 30, PY0 + 250), "how far from the cube?", 24, TURQ, "Bold")
    for i in range(5):
        t0 = c[2][0] + .6 * i; x = PX0 + 30 + (i % 3) * 204; y = PY0 + 30 + (i // 3) * 70
        ring(fr, (x, y, x + 190, y + 56), t, t0, TURQ, a=1 - appear(t, t0 + .55, .15), r=8)

def a_p10(fr, t, c, L_):
    P = fig(fr, t, c[0][0], "s10", (PX0 + 12, PY0 + 12, PX0 + 300, PY0 + 300))
    fring(fr, t, c[1][0], P, (0, 0, .34, 1), c[2][0] + 3.0)
    text(fr, t, c[2][0], (PX0 + 320, PY0 + 40), "17 and 12 give 25:", 22, WHITE, "Bold")
    text(fr, t, c[2][0] + .3, (PX0 + 320, PY0 + 74), "how?", 22, WHITE, "Bold")
    tagline(fr, t, c[2][0] + 1.2, (PX0 + 320, PY0 + 116), "square of something?", 18, MINT)
    if t >= c[2][0] + 3.0: fring(fr, t, c[2][0] + 3.0, P, (.33, 0, .67, 1), c[3][0])
    if t >= c[3][0]: fring(fr, t, c[3][0], P, (.66, 0, 1, 1))
    text(fr, t, c[3][0] + .3, (PX0 + 320, PY0 + 190), "19 and 16: ?", 26, TURQ, "Bold")
