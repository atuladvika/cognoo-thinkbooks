"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.4 (the quotient rule).
Source: Coursebook Chapter 12, Exercise 12.4 (p. 293), read from the scan on 1 Dec 2026. Section 12.4 (pp. 291-293) teaches the
quotient rule d(u/v)/dx = (v du/dx - u dv/dx)/v^2, Worked examples 8 and 9 (a root in the numerator: multiply top and bottom),
and the class discussion of writing u/v as u v^-1 and using the product rule.
Blocks (9): Q 1 a–d, e–h; Q 2, 3, 4; Q 5 a–d; Q 6, 7; Q 8 a–b.
Answers (checked with SymPy and by hand, never printed):
Q1 a 11/(5 - x)^2  b 10/(x + 4)^2  c 7/(3x + 4)^2  d -1/(3 - 8x)^2  e x(5x - 4)/(5x - 2)^2  f -(x^2 + 1)/(x^2 - 1)^2
   g -15/(3x - 1)^2  h -(x^2 + 8x + 2)/(x^2 - 2)^2
Q2 -4   Q3 (0, 0) and (1, 1)   Q4 25/9 (crosses the y-axis at (0, -2/3))
Q5 a (1 - 2x)/(2 sqrt x (2x + 1)^2)  b (1 - x)/(1 - 2x)^(3/2)  c x(x^2 + 4)/(x^2 + 2)^(3/2)  d 5(3 - x)/(2 sqrt x (3 + x)^2)
Q6 4   Q7 (3, -2)
Q8 a curve: y = (5x - 2)/(x^2 + 1); line: y = (5x - 2)/5; points (-2, -12/5), (2/5, 0), (2, 8/5)
   b gradients -23/25, 125/29, -7/25.
Q 8 is a challenge (Question Alert): the curve must first be rearranged to y = (5x - 2)/(x^2 + 1).
Supplementary: none (SUPP = []). "4 First Derivatives Obj.pdf" has no quotient-rule question within scope: 49459 is a
piecewise function (differentiability at a point), 49451 needs the second derivative (Section 12.8), 49453 is garbled, and the
rest need trig, log or exponential functions (Chapter 14)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *

CH = dict(num=12, title=TITLE, first_page=114, exercise='Exercise 12.4', lecture_label='Exercise 12.4', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.4', 8, 'The quotient rule'))

KNOW = [
    f'<b>Quotient rule:</b> if {y} = {u}/{v}, then {DD} = ({v} d{u}/d{x} − {u} d{v}/d{x}) ÷ {v}<sup>2</sup>.',
    '<b>In words:</b> bottom × derivative of top, minus top × derivative of bottom, all over bottom squared.',
    f'<b>Roots:</b> use the chain rule, then multiply top and bottom to clear the fractions.',
    f'<b>Another way:</b> write {u}/{v} as {u}{v}<sup>−1</sup> and use the product rule.',
]
BARS = [
    ('Tangents and Normals', 'the gradient at a point', 5, '#007ea2', 'Q 2, 4, 6, 7, 8'),
    ('Ratio of two functions', 'the quotient rule', 3, '#05ccab', 'Q 1, 5'),
    ('Stationary points', f'where {DD} = 0', 1, '#05ccab', 'Q 3'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 9 question blocks'
ALSO = ['Derivative of Composite function · Q 5, 6, 7', 'Simultaneous equations · Q 8', 'Quadratic equations · Q 3, 7']

ROUTINE = [('NAME', f'Top is {u}, bottom is {v}.'),
           ('DIFFERENTIATE', f'Find d{u}/d{x} and d{v}/d{x}.'),
           ('ORDER', f'{v} d{u}/d{x} − {u} d{v}/d{x}, over {v}<sup>2</sup>.'),
           ('SIMPLIFY', 'Expand the top only. Keep the bottom squared.')]
WATCH_SUB = 'Bottom first, and keep the order.'
WATCH = [
    ('Q 1 to 8', f'The order on top matters: {v} d{u}/d{x} − {u} d{v}/d{x}.', 'Swap the two terms and the sign of the answer flips.'),
    ('Q 1 to 7', 'Expand the top, but keep the bottom as a square.', f'({x} + 4)<sup>2</sup> stays as it is.'),
    ('Q 1 g', 'A number on top has derivative 0.', f'So the first term on top is 0.'),
    ('Q 5, 6, 7', 'A root: chain rule, then clear the fraction.', 'Multiply the top and the bottom by the same root.'),
    ('Q 2, 4, 6', f'Differentiate first, then put in the {x}-coordinate.', f'On the {y}-axis, {x} = 0.'),
    ('Q 3, 7, 8', f'Coordinates need <b>both</b> {x} and {y}.', f'Then find {y} from the curve.'),
]
TRYONE = dict(
    q=f'<b>Find the gradient of the curve</b>&nbsp;&nbsp;{y} = {fr(f"2{x} + 1", f"{x} − 3")}&nbsp;&nbsp;at the point (4, 9).',
    opts=[], write='Gradient at (4, 9):',
    hints=[('Echo', 'Say it in your own words: “one expression divided by another”.'),
           ('Translator', f'[W]{u} = 2{x} + 1 and {v} = {x} − 3. Write {v} d{u}/d{x} − {u} d{v}/d{x}, in that order, over {v}<sup>2</sup>.'),
           ('Slicer', f'Two steps: simplify the top; then put in {x} = 4.')],
    turn='Write the gradient at (4, 9).',
)
BEFORE = 'Read Section 12.4 of the coursebook: the quotient rule and Worked examples 8 and 9. Revise the product rule.'
AHEAD = 'Q 8 is a challenge: rearrange the curve to make y the subject before you look for the three points.'

T1 = f'Use the quotient rule to differentiate each of the following with respect to {x}:'
Q = [
 blk(1, 'abcd', [fr(f'1 + 2{x}', f'5 − {x}'), fr(f'3{x} + 2', f'{x} + 4'), fr(f'{x} − 1', f'3{x} + 4'), fr(f'5{x} − 2', f'3 − 8{x}')], T1, cols=2,
     dyna=[('Vault', f'Recall the rule: bottom × derivative of top, minus top × derivative of bottom, over bottom squared.'),
           ('Translator', f'[W]In a, {u} = 1 + 2{x} and {v} = 5 − {x}, so d{v}/d{x} = −1. Write the top in the right order, then expand it.')],
     turn='Write each answer as a number over a bracket squared.'),
 blk(1, 'efgh', [fr(X2, f'5{x} − 2'), fr(x, f'{X2} − 1'), fr('5', f'3{x} − 1'), fr(f'{x} + 4', f'{X2} − 2')], T1 + ' (continued)', cols=2,
     dyna=[('Slicer', f'Break the top into two products: {v} × d{u}/d{x}, then {u} × d{v}/d{x}. Expand each, then subtract.'),
           ('Echo', '[W]Say g in your own words: “five on top: its derivative is zero”, so only one term is left on top.')],
     turn='Write each derivative. Keep the bottom as a square.'),
 q(2, f'Find the gradient of the curve {y} = {fr(f"{x} + 3", f"{x} − 1")} at the point (2, 5).', 'Gradient:',
   [('Starter', f'[W]Begin with {DD} for any {x}, then put in {x} = 2.'),
    ('Bridge', 'A fraction is like a share: the top grows the share, the bottom shrinks it. The minus sign in the rule shows that pull.')],
   'Write the gradient at (2, 5).'),
 q(3, f'Find the coordinates of the points on the curve {y} = {fr(X2, f"2{x} − 1")} where {DYDX} = 0.', 'Points:',
   [('Roots', f'Ask when a fraction is 0: only when its top is 0. So set the top of {DD} to 0.'),
    ('Translator', f'[W]Turn each {x} into a point: find its {y} from the curve.')],
   'Write both points.'),
 q(4, f'Find the gradient of the curve {y} = {fr(f"7{x} − 2", f"2{x} + 3")} at the point where the curve crosses the {y}-axis.', 'Gradient:',
   [('Echo', f'[W]Say where the curve crosses the {y}-axis: there {x} = 0.'),
    ('Vault', 'Recall the quotient rule, then substitute. A fraction is a fine answer.')],
   'Write the gradient.'),
 blk(5, 'abcd', [fr(rt(x), f'2{x} + 1'), fr(x, rt(f'1 − 2{x}')), fr(X2, rt(f'{X2} + 2')), fr(f'5{rt(x)}', f'3 + {x}')], DIFF, cols=2,
     dyna=[('Roots', f'[W]Ask why Worked example 9 multiplies the top and bottom: to clear the small fractions made by the root.'),
           ('Slicer', f'Step 1: write each root as a power. Step 2: quotient rule, with the chain rule for the root. Step 3: tidy up.')],
     turn='Write each derivative as a single fraction.'),
 q(6, f'Find the gradient of the curve {y} = {fr(f"{x} − 2", rt(f"{x} + 5"))} at the point (−4, −6).', 'Gradient:',
   [('Starter', f'[W]Begin with {DD}; you may substitute {x} = −4 before you tidy up. Note that {rt("1")} = 1 here.'),
    ('Vault', f'Recall: the derivative of ({x} + 5)<sup>½</sup> is ½({x} + 5)<sup>−½</sup>.')],
   'Write the gradient at (−4, −6).'),
 q(7, f'Find the coordinates of the point on the curve {y} = {fr(f"2({x} − 5)", rt(f"{x} + 1"))} where the gradient is {fr("5", "4")}.', 'Point:',
   [('Echo', f'Say it in your own words: “at which {x} does {DD} equal 5/4?”'),
    ('Bridge', f'[W]Like a lock with a code: set {DD} = 5/4, solve for {x}, then find {y} from the curve. Check {x} + 1 &gt; 0.')],
   'Write the point.'),
 dict(n=8, text=(f'<b>CHALLENGE QUESTION</b><br>The line 5{x} − 5{y} = 2 intersects the curve {X2}{y} − 5{x} + {y} + 2 = 0 at three points.'), cols=1,
      parts=[('a', 'Find the coordinates of the points of intersection.', 'Points:'), ('b', 'Find the gradient of the curve at each of the points of intersection.', 'Gradients:')],
      flag=f'Challenge: first make {y} the subject of the curve’s equation, a step not shown in this section.',
      dyna=[('Slicer', f'Step 1: {y} = (5{x} − 2)/({X2} + 1) for the curve. Step 2: {y} from the line. Step 3: set them equal; look at the top first.'),
            ('Starter', f'Begin part b with the quotient rule on {y} = (5{x} − 2)/({X2} + 1). Then put in each {x}.')],
      turn='Write the three points, then the three gradients.'),
]
check_skills(Q)
SPOT = None
SUPP = []

PAGES = [
    ('opener1',), ('opener2',),
    ('questions', [1], True, 'space'), ('questions', [2, 3, 4], False, 'space'), ('questions', [5, 6, 7], False, 'space'),
    ('questions', [8, 9], False, 'spaceqr'),
]
