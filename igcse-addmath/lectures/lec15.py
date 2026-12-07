"""Chapter 15 (Calculus – Integration) settings on top of lec14.py / lec12.py.
Adds maths-part kinds: "I" a tall integral sign, "L" stacked limits ((lo, hi), "L") and "B" a tall closing bracket with limits
((lo, hi), "B"); graph items may shade between two curves: shade entries (f, x0, x1, c, d, g) with g the lower curve."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lec14 import *
import lec14 as _L14
import lec12 as _L
_L.CHAPTER[:] = ["Chapter 15 · Calculus – Integration", "Chapter 15: Calculus – Integration"]
_prev = _L14.mtext
def _mtext(d, x, y, parts, size, col=WHITE):
    for p, k in parts:
        if k == "I":
            f = lq.DJ(int(size * 1.45)); d.text((x + 2, y - int(size * .36)), "∫", font=f, fill=col); x += f.getlength("∫") + 2
        elif k == "L":
            lo, hi = p; f = F("Medium", int(size * .52))
            d.text((x, y - int(size * .38)), hi, font=f, fill=col); d.text((x - 6, y + int(size * .62)), lo, font=f, fill=col)
            x += max(f.getlength(hi), f.getlength(lo) - 6) + 8
        elif k == "B":
            lo, hi = p; f = lq.DJ(int(size * 1.3)); d.text((x, y - int(size * .3)), "]", font=f, fill=col); x += f.getlength("]") + 2
            f2 = F("Medium", int(size * .52)); d.text((x, y - int(size * .38)), hi, font=f2, fill=col); d.text((x, y + int(size * .62)), lo, font=f2, fill=col)
            x += max(f2.getlength(hi), f2.getlength(lo)) + 8
        elif k == "O":   # tall opening bracket
            f = lq.DJ(int(size * 1.3)); d.text((x, y - int(size * .3)), "[", font=f, fill=col); x += f.getlength("[") + 4
        else:
            x = _prev(d, x, y, [(p, k)], size, col)
    return x
import lecture_ex13 as _e13
for _m in (_L, _L14, e1, base, _e13):
    _m.mtext = _mtext
mtext = _mtext
INT = ("∫", "I")
def LIM(lo, hi): return ((lo, hi), "L")
def BR(lo, hi): return ((lo, hi), "B")
OB = ("", "O")
X_, Y_ = I_("x"), I_("y")
DX = [N_(" d"), X_]
DY = [N_("d"), Y_, N_("/d"), X_]
M = " " + MINUS + " "
_old_draw = _L.draw_item
def _draw_item(fr, t, it, c):
    if it['k'] == 'graph':
        sh2 = [s_ for s_ in it.get('shade', []) if len(s_) == 6]
        if sh2:
            ox, oy, sx, sy, xr, yr, step = it['ax']; A = Axes(ox, oy, sx, sy, xr, yr, step=step)
            for f, xa, xb, cc, dd, g in sh2:
                v = appear(t, c[cc][0] + dd)
                if v > 0:
                    l2 = layer(); d2 = ImageDraw.Draw(l2); n_ = 80
                    pts = [A.P(xa + (xb - xa) * i / n_, f(xa + (xb - xa) * i / n_)) for i in range(n_ + 1)]
                    pts += [A.P(xb - (xb - xa) * i / n_, g(xb - (xb - xa) * i / n_)) for i in range(n_ + 1)]
                    d2.polygon(pts, fill=TURQ + (80,)); comp(fr, l2, v)
            it = dict(it); it['shade'] = [s_ for s_ in it['shade'] if len(s_) == 5]
    return _old_draw(fr, t, it, c)
_L.draw_item = _draw_item
draw_item = _draw_item
