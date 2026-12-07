"""Chapter 15: Calculus – Integration, Chapter Summary (2 pages before Exercise 15.1).
Key ideas follow the coursebook's Summary (p. 409) and Sections 15.1 to 15.11, in short form.
The Watch Out! cautions collect the traps of Exercises 15.1 to 15.11 (coursebook pp. 371-408, read 1 Dec 2026).
Multi-part blocks are named by label (e.g. 'Q 1 a–f'); a bare number marks every block of that question.
Question Alerts (red flags) are set on the questions themselves (key 'flag' in the exercise files)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, exercise='Summary', first_page=224, subject=SUBJ,
          lecture_qr=None, dyna_qr=None,   # Chapter 15 Dyna code (Cognoo pathway for Exercises 15.1 to 15.11) not issued yet
          count_line='')
AX = f'({a}{x} + {b})'
KEY = [
    ('grad', 'Integration reverses differentiation', [
        f'{I(pw(x, n))} = {fr("1", f"{n} + 1")}{pw(x, f"{n} + 1")} + <i>c</i>, {n} ≠ −1. Simplify into powers first.',
        f'If {DXF}[F({x})] = f({x}), then {I(f"f({x})")} = F({x}) + <i>c</i>.',
        'A point on the curve fixes the constant c.']),
    ('chain', 'Standard integrals', [
        f'{I(f"{AX}<sup>{n}</sup>")} = {fr("1", f"{a}({n} + 1)")}{AX}<sup>{n} + 1</sup> + <i>c</i>; {I(E(f"{a}{x} + {b}"))} = {fr("1", a)}{E(f"{a}{x} + {b}")} + <i>c</i>.',
        f'cos {ARR} sin, sin {ARR} −cos, sec<sup>2</sup> {ARR} tan; divide by <i>a</i>. Radians.',
        f'{I(fr("1", f"{a}{x} + {b}"))} = {fr("1", a)} ln|{a}{x} + {b}| + <i>c</i>.']),
    ('tan', 'Definite integrals', [
        f'{DI(a, b, f"f({x})")} = F({b}) − F({a}): top limit minus bottom limit.',
        'No + c: it cancels. Keep answers exact.',
        'Constants come out and sums split, as before.']),
    ('stat', 'Areas', [
        f'Area under {y} = f({x}) from {a} to {b}: {DI(a, b, f"{y}")}, when {y} ≥ 0.',
        'Below the x-axis the integral is negative: use its modulus. Split at the roots.',
        'Between two graphs: integrate top minus bottom between the meeting points.']),
]
# id, caution, example, where (exercise: question numbers or block labels)
CAUTIONS = [
    ('C1', 'Write roots and fractions as powers before you integrate.', f'{fr("3", rt(x))} = 3{pw(x, "−½")}; {fr("4", X3)} = 4{pw(x, "−3")}.',
     {'15.1': ['Q 1 a–f', 'Q 2 a–d', 'Q 3 e–h', 7], '15.2': ['Q 1 a–f', 'Q 2 d–f', 'Q 3 a–c', 'Q 3 d–f']}),
    ('C2', 'Expand or divide first: integration has no product or quotient rule.', f'{x}({x} − 2) = {X2} − 2{x}, then integrate.',
     {'15.1': ['Q 3 a–d', 'Q 3 e–h', 5], '15.2': ['Q 2 a–c', 'Q 2 d–f', 'Q 3 a–c', 'Q 3 d–f'], '15.4': ['Q 2 a–c', 'Q 2 d–f', 'Q 3 a–c'], '15.6': ['Q 2 a–c', 'Q 2 d–f', 'Q 2 g–i']}),
    ('C3', 'Add + c to every indefinite integral, and use a point to find it.', f'At (0, 5): put {x} = 0, {y} = 5.',
     {'15.1': [4, 5, 6, 7, 8, 9], '15.3': [2, 3, 4], '15.4': [4, 5, 6], '15.5': [3, 4, 5, 6], '15.6': [3, 4, 5]}),
    ('C4', f'Divide by <i>a</i>, the number with {x}, as well as by the new power.', f'{I(f"(2{x} − 5)<sup>6</sup>")} = (2{x} − 5)<sup>7</sup> ÷ (2 × 7) + <i>c</i>.',
     {'15.3': ['Q 1 a–c', 'Q 1 d–f', 'Q 1 g–i'], '15.4': ['Q 1 a–c', 'Q 1 d–f', 'Q 1 g–i'], '15.5': ['Q 1 a–d', 'Q 1 e–h', 'Q 1 i–l'], '15.6': ['Q 1 d–f', 'Q 1 g–i']}),
    ('C5', 'A negative <i>a</i> changes the sign of the answer.', f'{I(E(f"−2{x}"))} = −½{E(f"−2{x}")} + <i>c</i>.',
     {'15.3': ['Q 1 d–f', 4], '15.4': ['Q 1 d–f', 'Q 1 g–i'], '15.5': ['Q 1 i–l'], '15.6': ['Q 1 d–f', 'Q 1 g–i'], '15.8': ['Q 5 d–f']}),
    ('C6', f'{I(sin(x))} = −{cos(x)} + <i>c</i>: watch the minus sign.', f'{I(sin(f"4{x}"))} = −¼ {cos(f"4{x}")} + <i>c</i>.',
     {'15.5': ['Q 1 a–d', 'Q 1 e–h', 'Q 1 i–l', 'Q 2 a–c', 'Q 2 d–f', 5], '15.8': ['Q 4 a–c', 'Q 4 d–f']}),
    ('C7', f'{fr("1", x)} gives ln, not the power rule.', f'{I(fr("5", x))} = 5 {ln(x)} + <i>c</i>.',
     {'15.6': ['Q 1 a–c', 'Q 1 d–f', 'Q 1 g–i', 'Q 2 a–c', 'Q 2 d–f', 'Q 2 g–i'], '15.8': ['Q 5 a–c', 'Q 5 d–f', 6, 7]}),
    ('C8', 'With “hence”, compare part b with part a before you integrate.', f'If {DXF}(F) = 30f, then {I("f")} = F/30 + <i>c</i>.',
     {'15.7': list(range(1, 15)), '15.9': list(range(1, 9)), '15.10': [7, 9, 10]}),
    ('C9', 'Top limit minus bottom limit; bracket negative limits.', f'F(−1) with {X2}: (−1)<sup>2</sup> = 1.',
     {'15.8': ['Q 1 a–d', 'Q 1 e–h', 'Q 1 i–l', 'Q 2 d–f'], '15.9': [1, 2, 3, 4]}),
    ('C10', f'Divide first when the top’s power is at least the bottom’s.', f'{fr(f"4{x}", f"2{x} + 3")} = 2 − {fr("6", f"2{x} + 3")}.',
     {'15.8': [8, 9, 10]}),
    ('C11', 'Below the x-axis, the area is the modulus; split at every root.', f'{DI("0", "3", f"({X2} − 3{x})")} = −4.5: area 4.5.',
     {'15.10': ['Q 2 a–b', 3, 'Q 4 a–c', 'Q 4 d–f']}),
    ('C12', 'Between graphs: top minus bottom, from one meeting point to the other.', f'{y} = 4 − {X2} over {y} = 0: (4 − {X2}) − 0.',
     {'15.11': [1, 2, 4, 'Q 5 a–c', 'Q 5 d–e', 'Q 6 a–b', 10, 11]}),
]
KEY_H = 150
PAGES = [('summary1',), ('summary2',)]
