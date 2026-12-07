"""Shared engine for the Chapter 12 concept-led lectures (Exercises 12.3 onwards).
A lecture file gives: the narration (SC, as in the earlier lectures), the screen plan (scene specs made of timed items) and
the Watch out! cards. This module draws the standard scenes (open, need, steps, watch, turn, end), renders the video with the
renderer of ../q1/lecture_q1.py and writes the script document from the same data, so script and video always agree.
Item kinds in a steps scene (each appears at cue c plus delay d, inside part p of the scene):
  m: maths line      dict(k='m', c, d, at=(x, y), m=parts, s=size, col)
  f: fraction line   dict(k='f', c, d, at, pre=parts, top=parts, bot=parts, post=parts, s, col)
  pill / mint: a filled box with maths   dict(k='pill' | 'mint', c, d, box=(x0, y0, x1, y1), m=parts, s)
  panel: an outlined card                dict(k='panel', c, d, box)
  red: a red 'wrong way' box with a cross dict(k='red', c, d, box, text)
  graph: dict(k='graph', c, d, ax=(ox, oy, sx, sy, xr, yr, step), ticks=[...], curves=[(f, x0, x1, c, d, col)],
              dots=[(x, y, c, d, label, side)], segs=[(x0, y0, m, dx, c, d)], shade=[(f, x0, x1, c, d)])
  nl: number line    dict(k='nl', c, d, at=(x, y), lo, hi, step_px, start, end, move_c, move_d)"""
import os, sys, math, asyncio, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "ex12_1"))
import lecture_ex121 as e1
from lecture_ex121 import *
import lecture_ex12 as base
import lecture_q1 as lq

GRAPH_COL = CURVE
CHAPTER = ["Chapter 12 · Calculus – Differentiation 1", "Chapter 12: Calculus – Differentiation 1"]   # set CHAPTER[:] in a lecture file for other chapters
def P(spec_list):   # short-hands for maths parts
    return spec_list

# ---------------- standard scenes ----------------
def open_scene(ex, title, bubble, chips):
    def sc(fr, t, D, c):
        lay = layer(); d = ImageDraw.Draw(lay); k = F("Bold", 24); x = 110
        for ch in "CAMBRIDGE IGCSE & O LEVEL · ADDITIONAL MATHEMATICS":
            d.text((x, 150), ch, font=k, fill=TURQ); x += k.getlength(ch) + 3.5
        d.text((110, 200), f"Exercise {ex}", font=F("Bold", 96), fill=WHITE)
        d.text((110, 320), title, font=F("Bold", 64), fill=TURQ)
        d.text((112, 430), f"Atul Sir's guided lecture · Exercise {ex}", font=F("Medium", 34), fill=WHITE)
        d.text((112, 482), CHAPTER[0], font=F("Medium", 30), fill=DIM)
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
            w = max(F("Medium", 32).getlength(bubble[0]), F("Bold", 32).getlength(bubble[1])) + 70
            rrect(d, (bx, by, bx + w, by + 145), fill=CARD + (240,), outline=TURQ + (255,), w=3)
            d.text((bx + 30, by + 26), bubble[0], font=F("Medium", 32), fill=WHITE)
            d.text((bx + 30, by + 72), bubble[1], font=F("Bold", 32), fill=TURQ)
            comp(fr, lay, appear(t, c[2][0] - 0.2, 0.35))
        x = 110
        for k_, ch in enumerate(chips):
            u = appear(t, c[3][0] + .25 * k_)
            if u <= 0: continue
            lay = layer(); d = ImageDraw.Draw(lay); w = F("Bold", 26).getlength(ch) + 50
            rrect(d, (x, 590, x + w, 650), fill=MINT + (255,), r=30); d.text((x + w / 2, 620), ch, font=F("Bold", 26), fill=NAVY, anchor="mm")
            comp(fr, lay, u); x += w + 18
    return sc

def need_scene(cards):
    """cards: 4 x (title, line1 parts, line2 parts or None). Line 1 shows with the card; line 2 1.4 s later."""
    def sc(fr, t, D, c):
        hdr(fr, t, "WHAT YOU NEED", [B("Four things to "), BT("have ready")])
        boxes = [(110, 220, 940, 560), (980, 220, 1810, 560), (110, 600, 940, 940), (980, 600, 1810, 940)]
        for k_ in range(4):
            b = boxes[k_]; t0 = c[1 + k_][0]; title, l1, l2 = cards[k_]
            if not need_card(fr, t, t0 - .1, b, k_ + 1, title): continue
            lay_text(fr, t0, t, b[0] + 50, b[1] + 120, l1, 42, WHITE)
            if l2: lay_text(fr, t0 + 1.4, t, b[0] + 50, b[1] + 215, l2, 42, TURQ)
    return sc

def draw_item(fr, t, it, c):
    t0 = c[it['c']][0] + it.get('d', 0) if it.get('c') is not None else it.get('d', 0)
    u = appear(t, t0)
    if u <= 0: return
    k = it['k']; lay = layer(); d = ImageDraw.Draw(lay); col = it.get('col', WHITE); s = it.get('s', 46)
    if k == 'm':
        mtext(d, it['at'][0], it['at'][1], it['m'], s, col)
    elif k == 'f':
        x, y = it['at']; x = mtext(d, x, y, it.get('pre', []), s, col)
        x = frac(d, x + 4, y - int(s * .62), it['top'], it['bot'], s, col); mtext(d, x + 8, y, it.get('post', []), s, col)
    elif k in ('pill', 'mint'):
        b = it['box']; fill = TURQ if k == 'pill' else MINT; tc = INK if k == 'pill' else NAVY
        rrect(d, b, fill=fill + (255,), r=min(40, (b[3] - b[1]) // 2))
        w = mwidth(it['m'], s); mtext(d, (b[0] + b[2]) / 2 - w / 2 if it.get('center', k == 'pill') else b[0] + 30, (b[1] + b[3]) / 2 - s * .62, it['m'], s, tc)
    elif k == 'circle':
        cx, cy = it['center']; R = it['rad']
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=OCEAN + (200,), outline=TURQ + (255,), width=4)
        d.line((cx, cy, cx + R, cy), fill=WHITE, width=3); d.text((cx + R / 2, cy - 12), it.get('label', 'r'), font=F("BoldItalic", 34), fill=WHITE, anchor="ms")
    elif k == 'panel':
        rrect(d, it['box'], fill=CARD + (240,), outline=it.get('outline', TURQ) + (255,), w=3)
    elif k == 'red':
        b = it['box']; rrect(d, b, fill=(253, 236, 234, 255), r=26); mark(d, b[0] + 45, (b[1] + b[3]) / 2, False)
        d.text((b[0] + 90, (b[1] + b[3]) / 2), it['text'], font=F("Bold", it.get('s', 34)), fill=(179, 38, 30), anchor="lm")
    elif k == 'nl':
        x0, y0 = it['at']; lo, hi, sp = it['lo'], it['hi'], it.get('sp', 90); X = lambda v: x0 + (v - lo) * sp
        d.line((X(lo), y0, X(hi), y0), fill=WHITE, width=3)
        for v in range(lo, hi + 1):
            d.line((X(v), y0 - 10, X(v), y0 + 10), fill=WHITE, width=3)
            d.text((X(v), y0 + 20), (MINUS + str(-v)) if v < 0 else str(v), font=F("Medium", 28), fill=DIM, anchor="mt")
        m_ = ease((t - c[it['mc']][0] - it.get('md', 0)) / .9); xv = it['start'] + (it['end'] - it['start']) * m_
        d.ellipse((X(xv) - 14, y0 - 14, X(xv) + 14, y0 + 14), fill=TURQ, outline=WHITE, width=3)
        if it.get('label'): d.text(((X(it['start']) + X(it['end'])) / 2, y0 - 55), it['label'], font=F("Medium", 28), fill=TURQ, anchor="mm")
    elif k == 'graph':
        ox, oy, sx, sy, xr, yr, step = it['ax']; A = Axes(ox, oy, sx, sy, xr, yr, step=step)
        A.draw(lay, 1, it.get('ticks', []))
        for f, xa, xb, cc, dd, cl in it.get('curves', []):
            A.curve(lay, f, xa, xb, ease((t - c[cc][0] - dd) / 1.2), col=cl or GRAPH_COL)
        for f, xa, xb, cc, dd in it.get('shade', []):
            v = appear(t, c[cc][0] + dd)
            if v > 0:
                l2 = layer(); d2 = ImageDraw.Draw(l2); pts = [A.P(xa + (xb - xa) * i / 60, f(xa + (xb - xa) * i / 60)) for i in range(61)]
                pts += [A.P(xb, 0), A.P(xa, 0)]; d2.polygon(pts, fill=TURQ + (80,)); comp(lay, l2, v)
        for x_, y_, cc, dd, lab, side in it.get('dots', []):
            v = appear(t, c[cc][0] + dd)
            if v > 0: A.dot(lay, x_, y_, v, label=lab, side=side)
        for x_, ya, yb, cc, dd in it.get('vlines', []):
            v = appear(t, c[cc][0] + dd)
            if v > 0:
                l2 = layer(); ImageDraw.Draw(l2).line((*A.P(x_, ya), *A.P(x_, yb)), fill=TURQ + (255,), width=5); comp(lay, l2, v)
        for x_, y_, m_, dx, cc, dd in it.get('segs', []):
            v = appear(t, c[cc][0] + dd)
            if v > 0: seg(A, lay, x_, y_, m_, dx, a=v)
    comp(fr, lay, u)

def steps_scene(kicker, title, items, parts=(0,), rout=None, tip_=None):
    """items with key 'p' (part index); parts = cue indices where parts begin; rout = 4 x (cue, delay) or None;
    tip_ = (cue, label, text). title = (white part, turquoise part)."""
    def sc(fr, t, D, c):
        hdr(fr, t, kicker, [B(title[0]), BT(title[1])])
        if rout: e1.routine(fr, t, [None if r is None else c[r[0]][0] + r[1] for r in rout])
        starts = [c[p][0] if p else 0 for p in parts] + [1e9]
        for pi in range(len(parts)):
            a0, a1 = starts[pi], starts[pi + 1]
            if not (a0 - .4 <= t < a1 + .2): continue
            g = (appear(t, a0, .4) if pi else 1) * (1 - appear(t, a1 - .3, .4))
            fl = layer()
            for it in items:
                if it.get('p', 0) == pi: draw_item(fl, t, it, c)
            comp(fr, fl, g)
        if tip_: tip(fr, c[tip_[0]][0], t, (110, 965, 1810, 1045), tip_[1], tip_[2], 32)
    return sc

def watch_scene(ex, cards, flag=None):
    """cards: (questions, caution id or None, lines of maths parts). flag: (question, lines) shown last, in red."""
    flags = [] if not flag else (flag if isinstance(flag, list) else [flag])
    allc = cards + [("FLAG",) + f_ for f_ in flags]
    n = len(allc); rows = (n + 1) // 2; h = 240 if rows <= 3 else 190; step = h + (35 if rows <= 3 else 22)
    def sc(fr, t, D, c):
        lay = layer(); d = ImageDraw.Draw(lay)
        base.eye_icon(d, 140, 115, 34)
        d.text((195, 115), "Watch out!", font=F("Bold", 50), fill=WHITE, anchor="lm")
        d.text((215 + F("Bold", 50).getlength("Watch out!"), 122), f"The traps in Exercise {ex}", font=F("Medium", 30), fill=DIM, anchor="lm")
        comp(fr, lay, appear(t, 0))
        for k_, card_ in enumerate(allc):
            u = appear(t, c[min(1 + k_, len(c) - 1)][0] - .1)
            if u <= 0: continue
            lay = layer(); d = ImageDraw.Draw(lay); w = 820
            x = 110 + (k_ % 2) * 860; y = 180 + (k_ // 2) * step
            if k_ == n - 1 and n % 2 == 1: x = 110 + 430
            if card_[0] != "FLAG":
                q_, cid, lines = card_
                d.rounded_rectangle((x, y, x + w, y + h), 22, fill=CREAM); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=AMBER)
                qw = F("Bold", 26).getlength(q_); d.rounded_rectangle((x + 40, y + 18, x + 70 + qw, y + 62), 22, fill=AMBER)
                d.text((x + 55, y + 40), q_, font=F("Bold", 26), fill=NAVY, anchor="lm")
                if cid:
                    cw = F("Bold", 24).getlength(cid) + 40; cx = x + 90 + qw
                    d.rounded_rectangle((cx, y + 18, cx + cw, y + 62), 22, outline=NAVY, width=3); d.text((cx + cw / 2, y + 40), cid, font=F("Bold", 24), fill=NAVY, anchor="mm")
                base.eye_icon(d, x + w - 46, y + 40, 22)
            else:
                _, q_, lines = card_
                d.rounded_rectangle((x, y, x + w, y + h), 22, fill=(253, 236, 234)); d.rounded_rectangle((x, y, x + 14, y + h), 7, fill=RED)
                fx, fy = x + 48, y + 20
                d.line((fx, fy, fx, fy + 40), fill=RED, width=5); d.polygon([(fx, fy), (fx + 32, fy), (fx + 24, fy + 10), (fx + 32, fy + 20), (fx, fy + 20)], fill=RED)
                d.text((fx + 50, y + 40), f"Question Alert · {q_}", font=F("Bold", 28), fill=(179, 38, 30), anchor="lm")
            for i, ln in enumerate(lines): mtext(d, x + 40, y + 84 + i * 44, ln, 30, NAVY)
            comp(fr, lay, u)
    return sc

def end_scene(ex, title):
    def sc(fr, t, D, c):
        lay = layer(); d = ImageDraw.Draw(lay)
        d.text((W / 2, 470), "Atul Sir's guided lecture", font=F("Bold", 64), fill=WHITE, anchor="mm")
        d.text((W / 2, 560), f"Exercise {ex} · {title}", font=F("Medium", 40), fill=TURQ, anchor="mm")
        comp(fr, lay, appear(t, 0, .4) * (1 - appear(t, 2.0, .5)))
        comp(fr, lq.END.copy(), appear(t, 2.0, .6))
    return sc

# ---------------- script document ----------------
TAGS = {e1.K: "K", e1.Q: "Q", e1.A: "A", e1.O: "O", e1.Wm: "O, pitch +3 Hz"}
def write_script(path, ex, title, intro, SC, screens, cards_md, maprows, checked):
    out = [f"# Exercise {ex} ({title.lower()}): concept-led lecture script", "",
           f"Atul Sir's guided lecture · Exercise {ex}. Cambridge IGCSE & O Level Additional Mathematics, {CHAPTER[1]}.",
           "Voice en-IN-PrabhatNeural, one phrase per call. Written and built without a separate approval step, as Atul asked on 1 Dec 2026.",
           intro, "",
           "Delivery tags: **K** key line (rate −12%, pitch −2 Hz) · **Q** question to the student (rate −10%, pitch +3 Hz) · "
           "**A** aside or quick working (rate +6%, pitch +1 Hz) · **O** ordinary (rate −4%, pitch 0). Pauses in seconds after the phrase.", "", "---", ""]
    n = 1
    for i, (name, lead, lines) in enumerate(SC):
        hd, scr = screens.get(name, (name, ""))
        out += [f"## {i + 1}. {name} · {hd}", f"**Screen:** {scr}", ""]
        if lines:
            out += ["| # | Narration | Tag | Pause |", "|---|---|---|---|"]
            for (txt, r, p, ms) in lines:
                out.append(f"| {n} | {txt} | {TAGS.get((r, p), 'O')} | {ms / 1000:g} |"); n += 1
            out.append("")
        if name == "watch" and cards_md: out += ["Card wording on screen:"] + [f"- {c_}" for c_ in cards_md] + [""]
        if name == "turn": out += ["Concept-to-question map:"] + [f"- {a_} → {b_}" for a_, b_ in maprows] + [""]
    out += ["---", "", f"Hand-off: MP4 and this script in ~/Documents/Cognoo-ThinkBooks/igcse-addmath/lectures/ex{ex.replace('.', '_')}/. "
            f"QR: the Exercise {ex} opener lecture QR is still a \"coming soon\" placeholder.", "", "Worked examples checked (SymPy): " + checked, ""]
    open(path, "w").write("\n".join(out))

def run(MY, ex, SC, DRAW, outname):
    lq.SCENES = SC; lq.DRAW = DRAW; lq.END_LEN = 5.0
    os.chdir(MY)
    timeline, total = asyncio.run(lq.narration())
    json.dump(timeline, open("timeline.json", "w"), indent=1)
    print("total", round(total, 1), [(n, round(s, 1), round(d, 1)) for n, s, d, _ in timeline], flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        fracs = [float(v) for v in sys.argv[2:]] or [0.5, 0.97]
        for name, st, D, cues in timeline:
            for f_ in fracs:
                fr = BG.copy(); DRAW[name](fr, D * f_, D, cues); fr.convert("RGB").save(f"still_{name}_{int(f_*100)}.png")
        return
    lq.render(timeline, total)
    lq.sh("python3", os.path.join(MY, "..", "music.py"), "voice.wav", "mix.wav")
    lq.sh("ffmpeg", "-y", "-i", "video.mp4", "-i", "mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
          "-shortest", outname)
    print("done", flush=True)
