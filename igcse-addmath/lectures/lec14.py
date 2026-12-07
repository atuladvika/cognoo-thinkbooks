"""Chapter 14 (Calculus – Differentiation 2) settings on top of the shared lecture engine lec12.py.
Adds the maths-part kind "v" (an italic superscript, for powers of e such as e^(3x)) and sets the chapter line."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lec12 import *
import lec12 as _L
_L.CHAPTER[:] = ["Chapter 14 · Calculus – Differentiation 2", "Chapter 14: Calculus – Differentiation 2"]
V_ = lambda s: (s, "v")
_old_mtext = _L.mtext
def _mtext(d, x, y, parts, size, col=WHITE):
    for p, k in parts:
        if k == "v":
            f = F("Italic", int(size * .6)); d.text((x + 2, y - int(size * .12)), p, font=f, fill=col); x += f.getlength(p) + 4
        else:
            x = _old_mtext(d, x, y, [(p, k)], size, col)
    return x
for _m in (_L, e1, base):
    _m.mtext = _mtext
mtext = _mtext
def EP(*pw):
    """e to a power: EP(V_('3x')) or EP(N_('2'), V_('x'))"""
    return [N_("e")] + list(pw)
