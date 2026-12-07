"""Chapter 14: Calculus – Differentiation 2, Chapter Summary (2 pages before Exercise 14.1).
Key ideas follow the coursebook's Summary (p. 366) and Sections 14.1 to 14.4, in short form.
The Watch Out! cautions collect the traps of Exercises 14.1 to 14.4 (coursebook pp. 347-365, read 1 Dec 2026).
Multi-part blocks are named by label (e.g. 'Q 1 a–d'); a bare number marks every block of that question.
Question Alerts (red flags) are set on the questions themselves (key 'flag' in the exercise files)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch14_helpers import *

CH = dict(num=14, title=TITLE, exercise='Summary', first_page=182, subject=SUBJ,
          lecture_qr=None, dyna_qr=None,   # Chapter 14 Dyna code (Cognoo pathway for Exercises 14.1 to 14.4) not issued yet
          count_line='')
DDX = f'd/d{x}'
KEY = [
    ('grad', 'Exponential functions', [
        f'{DDX}({EX_}) = {EX_}: the gradient of {EX_} equals its height.',
        f'{DDX}({E(f"{a}{x} + {b}")}) = {a}{E(f"{a}{x} + {b}")}.',
        f'{DDX}({E("f(" + x + ")")}) = {FP}({x}) × {E("f(" + x + ")")}.']),
    ('chain', 'Logarithmic functions', [
        f'{DDX}({ln(x)}) = 1/{x}, for {x} &gt; 0.',
        f'{DDX}[{ln(f"({a}{x} + {b})")}] = {a}/({a}{x} + {b}).',
        f'{DDX}[{ln("f(" + x + ")")}] = {FP}({x})/f({x}). Use the log laws first.']),
    ('tan', 'Trigonometric functions', [
        f'{sin(x)} {ARR} {cos(x)}, {cos(x)} {ARR} −{sin(x)}, {tan(x)} {ARR} sec<sup>2</sup>{x}.',
        f'{sin(f"({a}{x} + {b})")} {ARR} {a} {cos(f"({a}{x} + {b})")}; the same for cos and tan.',
        f'Always with {x} in radians.']),
    ('stat', 'Further applications', [
        'Tangents, normals, small changes, rates and stationary points, now with e, ln and trig.',
        f'{E("f(" + x + ")")} is never 0.',
        f'Keep {x} in the given range.']),
]

# id, caution, example, where (exercise: question numbers or block labels)
CAUTIONS = [
    ('C1', 'An e-power keeps its power: never take 1 off it.', f'{E(f"4{x}")} gives 4{E(f"4{x}")}, not 4{x}{E(f"4{x} − 1")}.',
     {'14.1': ['Q 1 a–d', 'Q 1 e–h', 'Q 1 i–l'], '14.3': ['Q 4 a–d']}),
    ('C2', 'ln of an inside: the inside’s derivative over the inside.', f'{ln(f"({X2} + 3)")} gives 2{x}/({X2} + 3).',
     {'14.2': ['Q 1 a–d', 'Q 1 e–h', 'Q 1 i–l', 'Q 2 g–i'], '14.3': ['Q 4 i–l']}),
    ('C3', 'Use the laws of logarithms <b>before</b> you differentiate.', f'{ln(rt(f"2{x} + 1"))} = ½ {ln(f"(2{x} + 1)")}.',
     {'14.2': ['Q 1 e–h', 'Q 1 i–l', 'Q 2 d–f', 'Q 4 a–c', 'Q 4 d–f', 'Q 4 g–i', 5]}),
    ('C4', 'cos gives <b>minus</b> sin.', f'{DDX}({cos(f"4{x}")}) = −4 {sin(f"4{x}")}.',
     {'14.3': ['Q 1 a–c', 'Q 1 d–f', 'Q 1 g–i', 'Q 2 a–c', 'Q 2 d–f']}),
    ('C5', 'Calculus angles are in radians.', f'{cos("(π/3)")} = ½. Set your calculator to radians.',
     {'14.3': [5, 8, 9], '14.4': [1, 2, 6, 'Q 12 a–c', 'Q 12 d–e', 16, 17]}),
    ('C6', 'A power of a trig function: power first, then the trig, then the inside.', f'sin<sup>2</sup>3{x} means ({sin(f"3{x}")})<sup>2</sup>.',
     {'14.3': ['Q 2 a–c', 'Q 2 d–f', 'Q 3 d–f', 'Q 3 j–l']}),
    ('C7', 'A product or quotient still needs its rule.', f'{x}{EX_} and {ln(x)}/{x}: two parts, two terms.',
     {'14.1': ['Q 2 a–c', 'Q 2 d–f', 'Q 2 g–i'], '14.2': ['Q 2 a–c', 'Q 2 d–f', 'Q 2 g–i', 3], '14.3': ['Q 3 a–c', 'Q 3 d–f', 'Q 3 g–i', 'Q 3 j–l', 'Q 4 e–h']}),
    ('C8', 'Take ln of both sides to undo e.', f'{E(y)} = {x} + 1 gives {y} = {ln(f"({x} + 1)")}.',
     {'14.2': [6, 7], '14.3': [7]}),
    ('C9', f'{E("f(" + x + ")")} is never 0.', f'In {EX_}({x} − 2) = 0, only {x} − 2 = 0.',
     {'14.1': [5], '14.4': ['Q 11 a–d', 'Q 11 e–h', 13, 15]}),
    ('C10', f'The normal’s gradient is −1/<i>m</i>.', 'Tangent gradient 3 gives normal gradient −1/3.',
     {'14.1': [5], '14.4': [1, 2, 3, 4, 5, 15]}),
    ('C11', f'Small change: {DL}{y} ≈ ({DD}) × {DL}{x}, at the starting value.', f'From {x} = 1 to 1 + <i>p</i>: {DL}{x} = <i>p</i>.',
     {'14.4': [6, 7, 8, 9, 10]}),
    ('C12', f'ln {x} needs {x} &gt; 0; keep {x} in the given range.', 'Check every root against the range.',
     {'14.4': ['Q 11 e–h', 'Q 12 a–c', 'Q 12 d–e', 14]}),
]
KEY_H = 150
PAGES = [('summary1',), ('summary2',)]
