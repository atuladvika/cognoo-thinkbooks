"""Shared maths helpers for the Chapter 15 exercise files (Calculus – Integration). Builds on ch14_helpers."""
from ch14_helpers import *
TITLE = 'Calculus – Integration'
def count_line(ex, nq, topic):
    return f'Exercise {ex} · {nq} questions · {topic} · Goes with Chapter 15 of your Additional Mathematics Coursebook'
INT = sym('∫', 1.5).replace('vertical-align:', 'margin-right:1pt;vertical-align:')
def LIM(lo, hi):
    """upper and lower limits stacked, to sit after an integral sign or a closing bracket"""
    return (f'<span style="display:inline-flex;flex-direction:column;justify-content:space-between;vertical-align:middle;'
            f'font-size:.74em;line-height:1.05;margin:0 2pt 0 0;height:2.5em"><span>{hi}</span><span>{lo}</span></span>')
def I(e, v=None):
    """indefinite integral of e"""
    return f'{INT}&#8202;{e} d{v or x}'
def DI(lo, hi, e, v=None):
    """definite integral of e from lo to hi"""
    return f'{INT}{LIM(lo, hi)}{e} d{v or x}'
def SQB(e, lo, hi):
    """[e] from lo to hi"""
    return f'[&#8202;{e}&#8202;]{LIM(lo, hi)}'
def sec2(e): return f'sec<sup>2</sup>&#8202;{e}'
FIND = 'Find'
EVAL = 'Evaluate.'
DXF = f'd/d{x}'
