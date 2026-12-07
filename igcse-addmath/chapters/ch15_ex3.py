"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.3 (functions of the form (ax + b)^n).
Source: Coursebook Chapter 15, Exercise 15.3 (pp. 377-378), read from the scan on 1 Dec 2026. Section 15.3 (p. 377) teaches
∫ (ax + b)^n dx = (ax + b)^(n+1) / (a(n + 1)) + c, n != -1, a != 0, from the chain rule in reverse; Worked example 5
((3x - 8)^5, 8/(4x + 1)^3, 12/sqrt(2x - 7)).
Blocks (8): Q 1 a–c, d–f, g–i; Q 2; Q 3; Q 4; Q 5; Q 6.
Answers (checked with SymPy and by hand, never printed; + c in Q 1):
Q1 a (x + 2)^10/10  b (2x - 5)^7/14  c (3x + 2)^10/15  d -(2 - 3x)^5/5  e 3(7x + 2)^(4/3)/28  f 2(3x - 1)^(5/2)/15
   g 12 sqrt(x + 1)  h -4/(5(5x + 3)^2)  i 1/(4(3 - 2x)^3)
Q2 y = (4x + 1)^5/20 - 2   Q3 y = (2x + 1)^(3/2)/3 + 2   Q4 y = 5 - 2 sqrt(10 - x)
Q5 k = 8 (tangent gradient 8 at x = 2): y = (2x - 3)^4 + 1   Q6 k = 3, c = 8/9: y = (3x - 1)^6/9 + 8/9
Supplementary (1 of 74 in "7 Indefinite Integral Obj.pdf"; both rules met; 6-digit Qb Id cut off in the scan, Source printed):
 XII-M-Integration-Q23 A (2/(3a)) (ax + b)^(3/2) + C ~ Q 1 f, g.
Left out: x sqrt(x + 2), x sqrt(1 + 2x^2), (4x + 2) sqrt(x^2 + x + 1), x^2/(2 + 3x^3)^3 (need substitution beyond ax + b)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=240, exercise='Exercise 15.3', lecture_label='Exercise 15.3', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.3', 6, 'Integration of functions of the form (ax + b)ⁿ'.replace('ⁿ', '<sup>n</sup>')))
AXB = f'({a}{x} + {b})'
CURVE = 'A curve is such that'
PASS = 'Given that the curve passes through the point'
def dy(e): return f'{DYDX} = {e}'
KNOW = [
    f'<b>The rule:</b> {I(f"{AXB}<sup>{n}</sup>")} = {fr("1", f"{a}({n} + 1)")}{AXB}<sup>{n} + 1</sup> + <i>c</i>.',
    f'<b>Why ÷ {a}:</b> the chain rule multiplies by {a}, so integrating divides by {a}.',
    f'<b>Powers first:</b> {fr("1", f"{AXB}<sup>3</sup>")} = {AXB}<sup>−3</sup>; {rt(AXB)} = {AXB}<sup>½</sup>.',
    '<b>From 15.1:</b> a point fixes c; a normal’s gradient gives the tangent’s.',
]
BARS = [
    ('Equation of a curve', f'from {DD} and a point', 4, '#007ea2', 'Q 2, 3, 4, 6'),
    ('Linear Substitution', f'{AXB}<sup>{n}</sup> as one block', 3, '#05ccab', 'Q 1'),
    ('Tangents and Normals', 'gradient from a normal', 1, '#05ccab', 'Q 5'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 8 question blocks'
ALSO = ['Index laws · Q 1 e–i, 3, 4', 'Chain rule in reverse · Q 1–6', 'Simultaneous equations · Q 6', 'Decimals · Q 2']
ROUTINE = [('SPOT', f'Find the bracket {AXB} and its power.'), ('RAISE', 'Add 1 to the power of the bracket.'),
           ('DIVIDE', f'Divide by {a} × (the new power).'), ('CHECK', 'Differentiate back to test.')]
WATCH_SUB = 'Keep the bracket whole: never expand a large power.'
WATCH = [
    ('Q 1', f'Divide by {a} as well as by the new power.', f'{I(f"(2{x} − 5)<sup>6</sup>")}: ÷ (2 × 7).'),
    ('Q 1 d, i, Q 4', f'A negative {a} gives a negative divisor.', f'(2 − 3{x}): {a} = −3.'),
    ('Q 1 e–h', 'Write roots and fractions as powers of the bracket.', f'{fr("6", rt(f"{x} + 1"))} = 6({x} + 1)<sup>−½</sup>.'),
    ('Q 2–6', 'Find c with the point, not before you integrate.', f'At (0, −1.95): put {x} = 0.'),
    ('Q 5, 6', f'Find <i>k</i> first, from the extra fact.', 'Normal gradient −1/8 gives tangent gradient 8.'),
]
TRYONE = dict(
    q=f'<b>Find</b> {I(f"(5{x} − 1)<sup>4</sup>")}.',
    opts=[], write='Answer:',
    hints=[('Vault', f'[W]Recall the rule: raise the power of the bracket by 1, then divide by {a} × (new power).'),
           ('Translator', f'Turn the rule into numbers: here {a} = 5 and the new power is 5.'),
           ('Roots', 'Ask why you can check by differentiating: the chain rule should give back (5x − 1)⁴.'.replace('⁴', '<sup>4</sup>'))],
    turn='Write the integral, with + c.',
)
BEFORE = 'Read Section 15.3 of the coursebook: the rule in the shaded box and Worked example 5.'
AHEAD = 'Q 6 has an unknown inside the bracket: two points give two equations for k and c.'

Q = [
 blk(1, 'abc', [I(f'({x} + 2)<sup>9</sup>'), I(f'(2{x} − 5)<sup>6</sup>'), I(f'2(3{x} + 2)<sup>9</sup>')], 'Find:', 'Answer:', cols=3,
     dyna=[('Vault', f'Recall the rule: (bracket)<sup>{n} + 1</sup> ÷ [{a}({n} + 1)], then + <i>c</i>.'),
           ('Translator', f'[W]Turn each bracket into its <i>a</i>: 1, 2 and 3. The 2 in front of c just waits.')],
     turn='Write each integral.'),
 blk(1, 'def', [I(f'3(2 − 3{x})<sup>4</sup>'), I(f'(7{x} + 2)<sup>1/3</sup>'), I(rt(f'(3{x} − 1)<sup>3</sup>'))], 'Find (continued):', 'Answer:', cols=3,
     dyna=[('Roots', f'[W]Ask why d gives a minus sign: the <i>a</i> in (2 − 3{x}) is −3.'),
           ('Echo', f'Say f in your own words: “the bracket 3{x} − 1 to the power three halves”.')],
     turn='Write each integral.'),
 blk(1, 'ghi', [I(fr('6', rt(f'{x} + 1'))), I(f'({fr("2", f"5{x} + 3")})<sup>3</sup>'), I(fr('3', f'2(3 − 2{x})<sup>4</sup>'))], 'Find (continued):', 'Answer:', cols=3,
     dyna=[('Translator', f'[W]Turn each into a number × bracket to a negative power: 6({x} + 1)<sup>−½</sup>, 8(5{x} + 3)<sup>−3</sup>.'),
           ('Slicer', 'Step 1: rewrite as a power. Step 2: raise the power by 1. Step 3: divide by a × new power.')],
     turn='Write each integral.'),
 q(2, f'{CURVE} {DYDX} = (4{x} + 1)<sup>4</sup>.<br>{PASS} (0, −1.95), find the equation of the curve.', 'Equation:',
   [('Starter', f'Begin with the integral: (4{x} + 1)<sup>5</sup> ÷ (4 × 5), plus <i>c</i>.'),
    ('Bridge', 'Like setting a clock: the point (0, −1.95) sets the curve at the right height.')], 'Write the equation.'),
 q(3, f'{CURVE} {DYDX} = {rt(f"2{x} + 1")}.<br>{PASS} (4, 11), find the equation of the curve.', 'Equation:',
   [('Translator', f'Turn the root into a power: (2{x} + 1)<sup>½</sup>.'),
    ('Vault', f'[W]Recall: at {x} = 4, 2{x} + 1 = 9 and 9<sup>3/2</sup> = 27.')], 'Write the equation.'),
 q(4, f'{CURVE} {DYDX} = {fr("1", rt(f"10 − {x}"))}.<br>{PASS} (6, 1), find the equation of the curve.', 'Equation:',
   [('Roots', f'[W]Ask why there is a minus sign: in (10 − {x}) the <i>a</i> is −1.'),
    ('Slicer', f'Step 1: write (10 − {x})<sup>−½</sup>. Step 2: integrate. Step 3: use (6, 1).')], 'Write the equation.'),
 q(5, f'{CURVE} {DYDX} = <i>k</i>(2{x} − 3)<sup>3</sup>, where <i>k</i> is a constant.<br>The gradient of the normal to the curve at the point (2, 2) is −{fr("1", "8")}.<br>Find the equation of the curve.', 'Equation:',
   [('Starter', f'[W]Begin with the gradient at {x} = 2: the tangent’s gradient is −1 ÷ (−1/8).'),
    ('Echo', 'Say the order: k first, then integrate, then the point (2, 2) gives c.')], 'Write k and the equation.'),
 q(6, f'{CURVE} {DYDX} = 2(<i>k</i>{x} − 1)<sup>5</sup>, where <i>k</i> is a constant.<br>{PASS}s (0, 1) and (1, 8), find the equation of the curve.', 'Equation:',
   [('Slicer', f'Step 1: integrate with <i>k</i> inside: ÷ <i>k</i> × 6. Step 2: use (0, 1). Step 3: use (1, 8).'),
    ('Roots', '[W]Ask why (0, 1) helps first: with x = 0 the bracket is just −1.')], 'Write k and the equation.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='XII-M-Integration-Q23', raw=True, text=f'{I(f"({rt(f"<i>a</i>{x} + <i>b</i>")})")} =',
      opts=[f'{fr(2, f"3<i>a</i>")}(<i>a</i>{x} + <i>b</i>)<sup>3/2</sup> + C', f'{fr(3, f"2<i>a</i>")}(<i>a</i>{x} + <i>b</i>)<sup>3/2</sup> + C',
            f'{fr(2, f"5<i>a</i>")}(<i>a</i>{x} − <i>b</i>)<sup>3/2</sup> + C', 'NONE'],
      hint=[('Vault', f'Recall the rule with {n} = ½: raise the power to 3/2, then divide by <i>a</i> × 3/2.'),
            ('Roots', 'Ask why the bracket must stay (ax + b): integrating never changes the inside.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7, 8], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
