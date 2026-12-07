"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.5 (sine, cosine and sec^2).
Source: Coursebook Chapter 15, Exercise 15.5 (pp. 381-382), read from the scan on 1 Dec 2026. Section 15.5 (pp. 380-381) teaches
∫ cos x dx = sin x + c, ∫ sin x dx = -cos x + c, ∫ sec^2 x dx = tan x + c and the (ax + b) forms with 1/a, angles in radians;
Worked examples 7 (sin 2x, cos 5x, 3 sec^2(x/2)) and 8 (3 cos 2x + 5 sin 3x; x^2 + 2 cos(5x - 1)).
Blocks (13): Q 1 a–d, e–h, i–l; Q 2 a–c, d–f; Q 3; Q 4; Q 5; Q 6; Q 7; Q 8; Q 9; Q 10.
Answers (checked with SymPy and by hand, never printed; + c in Q 1, 2):
Q1 a -cos4x/4  b sin2x/2  c -3cos(x/3)  d tan5x/5  e sin2x  f -2cos3x  g 2tan3x/3  h 3sin(2x+1)/2  i 5cos(2-3x)/3
   j sin(2x-7)  k 4cos(1-5x)/5  l -2tan(1-2x)
Q2 a x + cos x  b 2x^(3/2)/3 - 2sin3x/3  c 3sin2x/2 + 2pi cos(5x/2)/5  d -1/x - 2sin(3x/2)/3  e e^2x/2 + 5cos2x/2
   f 4 sqrt x - 2cos(x/2)
Q3 y = sin x + cos x + 2   Q4 y = x - 2 sin 2x + 3 - pi/4   Q5 y = 2x^2 + 3cos 2x - 5
Q6 dy/dx = 15 sin3x - 2cos x; y = -5cos3x - 2sin x - 6   Q7 a k = 6  b y = 2 sin 3x - 4x + 2 + 4pi
Q8 a y = 5 - 2 sin 2x  b at x = pi/3: y = 5 - sqrt3, gradient 2, normal y - (5 - sqrt3) = -(1/2)(x - pi/3)
Q9 a y = 2 - cos 3x, k = 2  b R = (pi/2 - 1/3, 3)   Q10 a y = (4/3) tan 3x, k = 0  b W = (pi/6 + 1/3, 4/3 - 2pi/3)
Supplementary (2 of 74 in "7 Indefinite Integral Obj.pdf"; both rules met; 6-digit Qb Ids cut off in the scan, Source printed):
 XII-M-integration-Q11 A (x^2 - 3 sin x + e^x + C) ~ Q 2 a, e;  XII-M-integration-Q12 C ((2/3)x^3 + 3cos x + (10/3)x^(3/2) + C) ~ Q 2 b.
Left out: sec x(sec x + tan x), (2 - 3 sin x)/cos^2 x (need sec x tan x), sec^2 x/cosec^2 x (identity from Chapter 10 plus sec^2 x - 1)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=254, exercise='Exercise 15.5', lecture_label='Exercise 15.5', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.5', 10, 'Integration of sine, cosine and sec² functions'))
CURVE = 'A curve is such that'
PASS = 'Given that the curve passes through the point'
L = 'Answer:'
AX = f'({a}{x} + {b})'
def P(p, q_): return f'({p}, {q_})'
KNOW = [
    f'<b>Three rules:</b> {I(cos(x))} = {sin(x)} + <i>c</i>; {I(sin(x))} = −{cos(x)} + <i>c</i>; {I(sec2(x))} = {tan(x)} + <i>c</i>.',
    f'<b>With ax + b:</b> divide by <i>a</i>: {I(cos(AX))} = {fr("1", a)} {sin(AX)} + <i>c</i>.',
    f'<b>Radians:</b> the rules work only with {x} in radians. Set your calculator to radians.',
    '<b>From 15.1:</b> a point fixes c; normals and tangents come from Chapter 12.',
]
BARS = [
    ('Trigonometric Functions', 'sin, cos and sec² of ax + b', 5, '#007ea2', 'Q 1, 2'),
    ('Equation of a curve', f'from {DD} or {DD2}', 5, '#05ccab', 'Q 3–7'),
    ('Tangents and Normals', 'tangents that meet', 3, '#05ccab', 'Q 8, 9, 10'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 13 question blocks'
ALSO = ['Exact trig values · Q 3–10', 'Power rule · Q 2, 5', 'e rule · Q 2 e', 'Simultaneous equations · Q 9, 10']
ROUTINE = [('SPOT', 'Which: sin, cos or sec²?'), ('SWAP', 'cos → sin; sin → −cos; sec² → tan.'.replace('→', 'to')),
           ('DIVIDE', f'Divide by <i>a</i>, the number with {x}.'), ('ADD c', 'Then use a point if one is given.')]
WATCH_SUB = 'Integrating sin gives minus cos; keep the angle the same.'
WATCH = [
    ('Q 1, 2', f'{I(sin(x))} = −{cos(x)} + <i>c</i>: watch the minus.', f'{I(sin(f"4{x}"))} = −¼ {cos(f"4{x}")} + <i>c</i>.'),
    ('Q 1', f'Divide by <i>a</i>; differentiating multiplied by it.', f'{I(cos(f"2{x}"))} = ½ {sin(f"2{x}")} + <i>c</i>.'),
    ('Q 1 i, k, l', f'A negative <i>a</i> flips the sign again.', f'{I(sin(f"(2 − 3{x})"))}: <i>a</i> = −3.'),
    ('Q 3–10', 'Use radians and exact values.', f'{cos("(π/2)")} = 0, {sin("(π/6)")} = ½.'),
    ('Q 6', f'Integrate {DD2} once, use the gradient, then again.', 'Two integrations, two constants.'),
]
TRYONE = dict(
    q=f'<b>Find</b> {I(f"4 {cos(f"(2{x} + 1)")}")}.',
    opts=[], write='Answer:',
    hints=[('Vault', f'[W]Recall: {I(cos(x))} = {sin(x)} + <i>c</i>, and divide by the number with {x}.'),
           ('Translator', 'Turn the rule into numbers: a = 2, so 4 ÷ 2 waits in front.'),
           ('Roots', 'Ask why the angle stays (2x + 1): integrating never changes the inside.')],
    turn='Write the integral, with + c.',
)
BEFORE = 'Read Section 15.5 of the coursebook: the rules in the shaded boxes, the radians note and Worked examples 7 and 8.'
AHEAD = 'Q 9 and Q 10 end with two tangents that meet: keep π in exact form.'

Q = [
 blk(1, 'abcd', [I(sin(f'4{x}')), I(cos(f'2{x}')), I(sin(fr(x, '3'))), I(sec2(f'(5{x})'))], 'Find', L, cols=2,
     dyna=[('Vault', f'Recall the swaps: cos to sin, sin to −cos, sec² to tan. Then divide by <i>a</i>.'),
           ('Translator', f'[W]Turn {fr(x, "3")} into ⅓{x}: dividing by ⅓ means multiplying by 3.'.replace('⅓', '1/3'))],
     turn='Write each integral.'),
 blk(1, 'efgh', [I(f'2 {cos(f"2{x}")}'), I(f'6 {sin(f"3{x}")}'), I(f'2 {sec2(f"(3{x})")}'), I(f'3 {cos(f"(2{x} + 1)")}')], 'Find (continued)', L, cols=2,
     dyna=[('Slicer', 'Step 1: the number in front waits. Step 2: swap the trig function. Step 3: divide by a.'),
           ('Echo', f'[W]Say f in your own words: “6 times sin 3{x} gives minus 6 over 3 cos 3{x}”.')],
     turn='Write each integral.'),
 blk(1, 'ijkl', [I(f'5 {sin(f"(2 − 3{x})")}'), I(f'2 {cos(f"(2{x} − 7)")}'), I(f'4 {sin(f"(1 − 5{x})")}'), I(f'4 {sec2(f"(1 − 2{x})")}')], 'Find (continued)', L, cols=2,
     dyna=[('Roots', f'[W]Ask why i ends with a plus sign: −cos and ÷ (−3) give two minus signs.'),
           ('Starter', 'Begin each part by writing down a, including its sign.')],
     turn='Write each integral.'),
 blk(2, 'abc', [I(f'(1 − {sin(x)})'), I(f'({rt(x)} − 2 {cos(f"3{x}")})'), I(f'(3 {cos(f"2{x}")} − π {sin(fr(f"5{x}", "2"))})')], 'Find', L, cols=2,
     dyna=[('Bridge', 'Like a mixed bag of shopping: sort each item into its own pile, then deal with each pile.'),
           ('Vault', f'[W]Recall: {rt(x)} = {pw(x, "½")} uses the power rule; π is just a number in front.')],
     turn='Write each integral.'),
 blk(2, 'def', [I(f'({fr("1", X2)} − {cos(fr(f"3{x}", "2"))})'), I(f'({E(f"2{x}")} − 5 {sin(f"2{x}")})'), I(f'({fr("2", rt(x))} + {sin(fr(x, "2"))})')],
     'Find (continued)', L, cols=2,
     dyna=[('Slicer', 'Slice each into two terms: a power or an e-power, and a trig term.'),
           ('Translator', f'[W]Turn {fr(f"3{x}", "2")} into <i>a</i> = 3/2: dividing by 3/2 means × 2/3.')],
     turn='Write each integral.'),
 q(3, f'{CURVE} {DYDX} = {cos(x)} − {sin(x)}.<br>{PASS} {P(fr("π", "2"), "3")}, find the equation of the curve.', 'Equation:',
   [('Starter', f'Begin with the swaps: {cos(x)} gives {sin(x)}; −{sin(x)} gives +{cos(x)}.'),
    ('Vault', '[W]Recall: sin(π/2) = 1 and cos(π/2) = 0.')], 'Write the equation.'),
 q(4, f'{CURVE} {DYDX} = 1 − 4 {cos(f"2{x}")}.<br>{PASS} {P(fr("π", "4"), "1")}, find the equation of the curve.', 'Equation:',
   [('Echo', 'Say what the 1 becomes: x. Then the cos term.'),
    ('Roots', f'[W]Ask why π/4 stays in the answer: <i>c</i> may contain π.')], 'Write the equation.'),
 q(5, f'{CURVE} {DYDX} = 4{x} − 6 {sin(f"2{x}")}.<br>{PASS} (0, −2), find the equation of the curve.', 'Equation:',
   [('Translator', f'[W]Turn −6 {sin(f"2{x}")} into +3 {cos(f"2{x}")}: minus times minus.'),
    ('Slicer', 'Step 1: integrate both terms. Step 2: use (0, −2), with cos 0 = 1. Step 3: write c.')], 'Write the equation.'),
 q(6, f'{CURVE} {D2} = 45 {cos(f"3{x}")} + 2 {sin(x)}.<br>Given that {DYDX} = −2 when {x} = 0 and that the curve passes through the point (π, −1), find the equation of the curve.', 'Equation:',
   [('Slicer', f'Step 1: integrate for {DD}; use {DD} = −2 at {x} = 0. Step 2: integrate again. Step 3: use (π, −1).'),
    ('Vault', '[W]Recall: sin 0 = 0, cos 0 = 1, cos 3π = −1 and sin π = 0.')], 'Write the equation.'),
 dict(n=7, text=f'{CURVE} {DYDX} = <i>k</i> {cos(f"3{x}")} − 4, where <i>k</i> is a constant.<br>At the point (π, 2), the gradient of the curve is −10.', cols=2,
      parts=[('a', 'Find the value of <i>k</i>.', '<i>k</i> ='), ('b', 'Find the equation of the curve.', 'Equation:')],
      dyna=[('Translator', f'[W]Turn “gradient −10 at π” into <i>k</i> cos 3π − 4 = −10; cos 3π = −1.'),
            ('Starter', 'Begin b with k in place; then integrate and use (π, 2).')],
      turn='Write k and the equation.'),
 dict(n=8, text=f'The point {P(fr("π", "2"), "5")} lies on the curve for which {DYDX} = 4 {sin(f"(2{x} − {fr("π", "2")})")}.', cols=1,
      parts=[('a', 'Find the equation of the curve.', 'Equation:'),
             ('b', f'Find the equation of the normal to the curve at the point where {x} = {fr("π", "3")}.', 'Normal:')],
      dyna=[('Echo', 'Say the plan: integrate and fix c; then find y and the gradient at π/3.'),
            ('Roots', '[W]Ask why the normal uses −1 ÷ gradient: it is at right angles to the tangent.')],
      turn='Write the curve, then the normal.'),
 dict(n=9, text=f'The point <i>P</i>{P(fr("π", "3"), "3")} lies on the curve for which {DYDX} = 3 {cos(f"(3{x} − {fr("π", "2")})")}.<br>The point <i>Q</i>{P(fr("π", "2"), "<i>k</i>")} also lies on the curve.', cols=1,
      parts=[('a', 'Find the value of <i>k</i>.', '<i>k</i> ='),
             ('b', 'The tangents to the curve at the points <i>P</i> and <i>Q</i> intersect at the point <i>R</i>. Find the coordinates of <i>R</i>.', '<i>R</i> =')],
      dyna=[('Slicer', 'Step 1: the curve through P. Step 2: k from Q. Step 3: two tangents and where they meet.'),
            ('Vault', '[W]Recall exact values in radians: sin(π/2) = 1 and sin π = 0.')],
      turn='Write k and R.'),
 dict(n=10, text=f'The point <i>T</i>{P(fr("π", "4"), f"−{fr(4, 3)}")} lies on the curve for which {DYDX} = 4 {sec2(f"(3{x} − π)")}.<br>The point <i>V</i>{P(fr("π", "3"), "<i>k</i>")} also lies on the curve.', cols=1,
      parts=[('a', 'Find the value of <i>k</i>.', '<i>k</i> ='),
             ('b', 'The tangents to the curve at the points <i>T</i> and <i>V</i> intersect at the point <i>W</i>. Find the coordinates of <i>W</i>.', '<i>W</i> =')],
      dyna=[('Bridge', '[W]Like a clock face: tan repeats every π, so tan(3x − π) = tan 3x.'),
            ('Starter', 'Begin with the curve: integrate, then use T to find c.')],
      turn='Write k and W.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='XII-M-integration-Q11', raw=True, text=f'{I(f"(2{x} − 3{cos(x)} + {EX_})")} =',
      opts=[f'{X2} − 3 {sin(x)} + {EX_} + C', f'2{X2} + 5 {sin(x)} + {EX_} + C', f'{X2} − 7 {sin(x)} − {EX_} + C', 'NONE'],
      hint=[('Slicer', 'Integrate the three terms one at a time: power rule, trig swap, e rule.'),
            ('Vault', f'Recall: {I(cos(x))} = {sin(x)} + c, with no change of sign.')]),
 dict(n=2, qid='XII-M-integration-Q12', raw=True, text=f'{I(f"(2{X2} − 3 {sin(x)} + 5{rt(x)})")} =',
      opts=[f'{fr(2, 7)}{X3} − 5 {cos(x)} − {fr(10, 3)}{pw(x, "3/2")} + C', f'{fr(2, 5)}{X3} − 3 {cos(x)} + {fr(10, 3)}{pw(x, "3/2")} + C',
            f'{fr(2, 3)}{X3} + 3 {cos(x)} + {fr(10, 3)}{pw(x, "3/2")} + C', 'NONE'],
      hint=[('Roots', 'Ask why the cos term is positive: −3 × (−cos x) = +3 cos x.'),
            ('Translator', f'Turn 5{rt(x)} into 5{pw(x, "½")}, then raise the power to 3/2.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3, 4], False),
         ('questions', [5, 6, 7], False, 'space'), ('questions', [8, 9, 10], False, 'space'), ('questions', [11, 12], False, 'space'),
         ('questions', [13], False, 'spaceqr'), ('supp', [1, 2], True, 'howdid+space')]
