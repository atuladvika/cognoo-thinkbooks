"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.9 (stationary points).
Source: Coursebook Chapter 12, Exercise 12.9 (pp. 310-311), read from the scan on 1 Dec 2026. Section 12.9 (pp. 306-310) teaches
stationary (turning) points where dy/dx = 0; their nature from the gradient on each side (maximum, minimum, point of inflexion)
and from the second derivative (positive: minimum, negative: maximum, zero: use the gradient test).
Blocks (10): Q 1 a–c, d–f; Q 2 a–c, d–f; Q 3; Q 4; Q 5 a–c; Q 6 a–b; Q 7 a–b; Q 8 a–d.
Answers (checked with SymPy and by hand, never printed):
Q1 a (6, -28) min  b (-2, 9) max  c (-2, 18) max, (2, -14) min  d (-8/3, 400/27) max, (2, -36) min
   e (-3, -18) min, (1/3, 14/27) max  f (2/3, 14/27) max, (4, -18) min
Q2 a (4, 4) min  b (-1, 3) min  c (4, 3) min  d (-3, -1/3) min, (3, 1/3) max  e (-2, -4) max, (0, 0) min  f (-4, -13) max, (2, -1) min
Q3 dy/dx = -3/(x + 1)^2, never 0 (always negative), so no turning points   Q4 a = 3 (d2y/dx2 = -18 < 0 at x = -2)
Q5 a a = -3, b = 5  b (1, 3) minimum  c (-1, 7) maximum   Q6 a a = 2, b = -4  b minimum   Q7 a a = 8, b = -4  b maximum
Q8 a a = -36, b = 4  b (-2, 48)  c (-2, 48) maximum, (3, -77) minimum  d d2y/dx2 = 12x - 6 = 0 at x = 1/2: (1/2, -29/2), minimum gradient -75/2
Q 8 d carries a Question Alert: the smallest value of dy/dx is the lowest point of a quadratic (Chapter 2), not a stationary point of y.
Supplementary (2 of 225 in "5 Application of Derivative Obj.pdf"; both rules met):
 59561 C (dy/dx = 3(x - 1)(x - 2): M = f(1) = 7/2, m = f(2) = 3; 4M - 3m = 5) ~ Q 1 (stationary points and their nature);
 49591 C (c = 0, d = 1; a - b + 1 = 0 and -4a + 3b = 0 give y = 3x^4 + 4x^3 + 1; dy/dx = 12x^2(x + 1) < 0 for x < -1) ~ Q 5 to 7.
Left out: 59525 (its bank key is wrong: the minimum value -1 does exist), 47841 (the maximum is never reached; a trick question),
49654 (needs points where dy/dx does not exist), 87630 (more than one correct answer), 49564 (graphs as options), and the questions
with trig, log, exponential or modulus functions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *

CH = dict(num=12, title=TITLE, first_page=156, exercise='Exercise 12.9', lecture_label='Exercise 12.9', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.9', 8, 'Stationary points'))
KNOW = [
    f'<b>Stationary point:</b> where {DD} = 0. Solve for {x}, then find {y} from the curve.',
    f'<b>Second derivative test:</b> {DD2} &gt; 0: minimum; &lt; 0: maximum.',
    f'<b>Gradient test:</b> signs of {DD} on each side: − 0 + minimum; + 0 − maximum; same sign: inflexion.',
    f'<b>Unknowns:</b> each fact gives an equation: {DD} = 0 there, and the point is on the curve.',
]
BARS = [
    ('Stationary points', 'with unknown constants', 5, '#007ea2', 'Q 4 to 8'),
    ('Maxima and Minima', 'the nature of each point', 4, '#05ccab', 'Q 1, 2'),
    ('Monotonicity', 'no turning points', 1, '#05ccab', 'Q 3'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 10 question blocks'
ALSO = ['Second derivatives · Q 1 to 8', 'Quotient and product rules · Q 1 b, e, f; Q 2 d–f; Q 3', 'Simultaneous equations · Q 5 to 8']
ROUTINE = [('DIFFERENTIATE', f'Find {DD}.'), ('SOLVE', f'Set {DD} = 0 and solve for {x}.'),
           ('POINT', f'Put each {x} into the curve to find {y}.'), ('NATURE', f'Use {DD2}, or the gradient on each side.')]
WATCH_SUB = 'Find the point, then decide what kind it is.'
WATCH = [
    ('Q 1, 2, 5, 8', f'Find <b>both</b> coordinates of each point.', f'Solve {DD} = 0, then put {x} into the curve.'),
    ('Q 1, 2, 4 to 8', f'{DD2} &gt; 0: minimum. {DD2} &lt; 0: maximum.', 'The bottom of a U shape has a positive second derivative.'),
    ('Q 1, 2', f'If {DD2} = 0, use the gradient on each side.', 'The same sign on both sides: a point of inflexion.'),
    ('Q 2 a, c', f'{rt(x)} needs {x} &gt; 0.', 'Keep only the x-values the curve allows.'),
    ('Q 3', f'No turning points: {DD} is never 0.', 'A fraction is 0 only when its top is 0.'),
    ('Q 4 to 8', 'Each fact gives one equation.', f'{DD} = 0 at the point; the point is on the curve.'),
]
TRYONE = dict(
    q=f'<b>Find the coordinates of the stationary points on the curve</b>&nbsp;&nbsp;{y} = {X3} − 6{X2} + 5&nbsp;&nbsp;<b>and determine their nature.</b>',
    opts=[], write='Points and nature:',
    hints=[('Echo', f'Say it in your own words: “where is the curve flat, and is it a hilltop or a valley there?”'),
           ('Slicer', f'[W]Step 1: {DD} = 0 gives two {x}-values. Step 2: find each {y} from the curve. Step 3: {DD2} at each.'),
           ('Vault', f'Recall: {DD2} &gt; 0 means a minimum; &lt; 0 means a maximum.')],
    turn='Write each point with its nature.',
)
BEFORE = 'Read Section 12.9 of the coursebook: stationary points, the gradient test and the second derivative test.'
AHEAD = 'Q 5 to 8 give a stationary point and ask for unknown constants. Q 8 d asks for the smallest gradient: a Question Alert.'

T1 = f'Find the coordinates of the stationary points on each of the following curves and determine the nature of each of the stationary points.'
Q = [
 blk(1, 'abc', [f'{y} = {X2} − 12{x} + 8', f'{y} = (5 + {x})(1 − {x})', f'{y} = {X3} − 12{x} + 2'], T1, label='Points, nature:', cols=1,
     dyna=[('Vault', f'Recall the steps: {DD} = 0, then {y}, then {DD2} to decide the nature.'),
           ('Slicer', f'[W]For each part: solve {DD} = 0, find each {y} from the curve, then test each point.')],
     turn='Write each stationary point and say whether it is a maximum or a minimum.'),
 blk(1, 'def', [f'{y} = {X3} + {X2} − 16{x} − 16', f'{y} = {x}(3 − 4{x} − {X2})', f'{y} = ({x} − 1)({X2} − 6{x} + 2)'], T1 + ' (continued)', label='Points, nature:', cols=1,
     dyna=[('Starter', f'Begin e and f by expanding: then {DD} is a quadratic. Factorise it, or use the formula.'),
           ('Echo', f'[W]Say what {DD2} tells you: “positive, a valley (minimum); negative, a hilltop (maximum)”.')],
     turn='Write each point and its nature. Fractions are fine.'),
 blk(2, 'abc', [f'{y} = {rt(x)} + {fr("4", rt(x))}', f'{y} = {X2} − {fr("2", x)}', f'{y} = {fr("4", x)} + {rt(x)}'], T1, label='Points, nature:', cols=1,
     dyna=[('Translator', f'Write each term as a power of {x}: {rt(x)} = {pw(x, "½")}, 4/{rt(x)} = 4{pw(x, "−½")}.'),
           ('Roots', f'[W]Ask why only positive {x} is allowed in a and c: {rt(x)} has no value for negative {x}.')],
     turn='Write each point and its nature.'),
 blk(2, 'def', [f'{y} = {fr(f"2{x}", f"{X2} + 9")}', f'{y} = {fr(X2, f"{x} + 1")}', f'{y} = {fr(f"{X2} − 5{x} + 3", f"{x} + 1")}'], T1 + ' (continued)', label='Points, nature:', cols=1,
     dyna=[('Slicer', 'Step 1: the quotient rule. Step 2: set the top of the fraction to 0. Step 3: find y. Step 4: test each point.'),
           ('Vault', f'[W]Recall the gradient test: if {DD2} is hard to find, check the sign of {DD} just before and just after.')],
     turn='Write each point and its nature.'),
 q(3, f'The equation of a curve is {y} = {fr(f"2{x} + 5", f"{x} + 1")}.<br>Find {DYDX} and hence explain why the curve has no turning points.', f'{DD} = ____________&nbsp;&nbsp;Reason:',
   [('Roots', f'[W]Ask when a fraction can be 0: only when its top is 0. Look at the top of {DD}.'),
    ('Echo', 'Say your reason in one sentence, using the word “never”.')],
   'Write dy/dx and your explanation.'),
 q(4, f'The curve {y} = 2{X3} + {a}{X2} − 12{x} + 7 has a maximum point at {x} = −2.<br>Find the value of {a}.', f'{a} =',
   [('Translator', f'Turn “maximum point at {x} = −2” into an equation: {DD} = 0 when {x} = −2.'),
    ('Starter', f'[W]Begin with {DD} in terms of {a}. Then check the nature with {DD2}.')],
   'Write a, and check it gives a maximum.'),
 dict(n=5, text=f'The curve {y} = {X3} + {a}{x} + {b} has a stationary point at (1, 3).', cols=1,
      parts=[('a', f'Find the value of {a} and the value of {b}.', f'{a}, {b}:'), ('b', 'Determine the nature of the stationary point (1, 3).', 'Nature:'),
             ('c', 'Find the coordinates of the other stationary point on the curve and determine the nature of this stationary point.', 'Point, nature:')],
      dyna=[('Bridge', 'Two clues for two unknowns, like a detective: “flat at x = 1” and “passes through (1, 3)”.'),
            ('Slicer', f'[W]Step 1: {DD} = 0 at {x} = 1 gives {a}. Step 2: the point gives {b}. Step 3: {DD2}. Step 4: the other {x} with {DD} = 0.')],
      turn='Write a and b, then both points with their nature.'),
 dict(n=6, text=f'The curve {y} = {X2} + {fr(a, x)} + {b} has a stationary point at (1, −1).', cols=1,
      parts=[('a', f'Find the value of {a} and the value of {b}.', f'{a}, {b}:'), ('b', 'Determine the nature of the stationary point (1, −1).', 'Nature:')],
      dyna=[('Vault', f'Recall: {a}/{x} = {a}{pw(x, "−1")}, so its derivative is −{a}{pw(x, "−2")}.'),
            ('Translator', f'[W]Turn the two facts into two equations, then solve them.')],
      turn='Write a, b and the nature.'),
 dict(n=7, text=f'The curve {y} = {a}{x} + {fr(b, X2)} has a stationary point at (−1, −12).', cols=1,
      parts=[('a', f'Find the value of {a} and the value of {b}.', f'{a}, {b}:'), ('b', 'Determine the nature of the stationary point (−1, −12).', 'Nature:')],
      dyna=[('Echo', f'[W]Say both facts aloud: “the gradient is 0 at {x} = −1” and “{y} is −12 when {x} = −1”.'),
            ('Bridge', 'Like Q 6 with the roles swapped: the same two clues unlock both numbers.')],
      turn='Write a, b and the nature.'),
 dict(n=8, text=f'<b>CHALLENGE QUESTION</b><br>The curve {y} = 2{X3} − 3{X2} + {a}{x} + {b} has a stationary point at the point (3, −77).', cols=1,
      parts=[('a', f'Find the value of {a} and the value of {b}.', f'{a}, {b}:'), ('b', 'Find the coordinates of the second stationary point on the curve.', 'Point:'),
             ('c', 'Determine the nature of the two stationary points.', 'Nature:'), ('d', 'Find the coordinates of the point on the curve where the gradient is minimum and state the value of the minimum gradient.', 'Point, gradient:')],
      flag=f'Part d asks for the smallest value of {DD}. {DD} is a quadratic, so find its lowest point (Chapter 2).',
      dyna=[('Starter', f'[W]Begin with {DD} = 0 at {x} = 3 for {a}; then the point for {b}.'),
            ('Roots', f'Ask where the gradient is smallest: where the gradient stops falling, so where {DD2} = 0.')],
      turn='Write all four answers.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='59561', text=f'If f(x) = x<sup>3</sup> − {fr("9x<sup>2</sup>", "2")} + 6x + 1, if its local minimum value is ‘m’ and local maximum value is ‘M’, then the value of ‘4M − 3m’ will be',
      opts=['4', '7', '5', 'None of these'], raw=True,
      hint=[('Slicer', 'Find the two stationary points, as in coursebook Q 1. Decide which is the maximum and which the minimum.'),
            ('Echo', 'Say what M and m are: the y-values at the maximum and the minimum, not the x-values.')]),
 dict(n=2, qid='49591', text='A curve with equation of the form y = ax<sup>4</sup> + bx<sup>3</sup> + cx + d has zero gradient at the point (0, 1) and also touches the x - axis at the point (−1, 0) then the values of x for which the curve has a negative gradient are:',
      opts=['x &gt; − 1', 'x &lt; 1', 'x &lt; − 1', '−1 ≤ x ≤ 1'], raw=True,
      hint=[('Translator', 'Turn each fact into an equation, as in coursebook Q 5: “touches the x-axis at (−1, 0)” gives two facts: y = 0 and dy/dx = 0 there.'),
            ('Starter', 'Begin with the point (0, 1) and zero gradient there: they give c and d at once.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5], False, 'space'), ('questions', [6, 7], False, 'space'), ('questions', [8, 9], False, 'space'),
         ('questions', [10], False, 'spaceqr'), ('supp', [1, 2], True, 'howdid+space')]
