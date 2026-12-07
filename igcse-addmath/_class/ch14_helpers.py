"""Shared maths helpers for the Chapter 14 exercise files (Calculus – Differentiation 2). Builds on ch12_helpers."""
from ch12_helpers import *
from glyphs_svg import sym
TITLE = 'Calculus – Differentiation 2'
def count_line(ex, nq, topic):
    return f'Exercise {ex} · {nq} questions · {topic} · Goes with Chapter 14 of your Additional Mathematics Coursebook'
TH = sym('θ'); DL = sym('δ')
def E(p):
    """e to the power p"""
    return f'e<sup>{p}</sup>'
EX_ = E(x)
def ln(e):
    return f'ln&#8202;{e}'
def sin(e): return f'sin&#8202;{e}'
def cos(e): return f'cos&#8202;{e}'
def tan(e): return f'tan&#8202;{e}'
PI = 'π'
FP = 'f&#8202;&#39;'          # f ' (Poppins has no prime glyph)
FPP = 'f&#8202;&#39;&#39;'
ARR = sym('→')
