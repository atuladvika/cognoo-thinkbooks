"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.11 (area of regions bounded by a line and a curve).
Source: Coursebook Chapter 15, Exercise 15.11 (pp. 406-408), read from the scan on 1 Dec 2026. Section 15.11 (pp. 403-406)
teaches area between two graphs = ∫ from a to b of f(x) dx - ∫ from a to b of g(x) dx (f on top), Worked example 23 (y = 2 sqrt x and
y = x: area under the curve minus a triangle, or one integral of f - g, 2 2/3), Worked example 24 (y = x^2 - 4 and y = x - 2: meeting
points, then 4.5) and the Class discussion (y = x(8 - x), y = 3x and the x-axis: more than one method).
Diagrams redrawn in _class/figs_ch15.py from the equations: e11_1, e11_2, e11_3, e11_4, e11_7, e11_8, e11_9, e11_10, e11_11.
Blocks (12): Q 1; Q 2; Q 3; Q 4; Q 5 a–c, d–e; Q 6; Q 7; Q 8; Q 9; Q 10; Q 11.
Answers (checked with SymPy and by hand, never printed):
Q1 2   Q2 10/3   Q3 16   Q4 5 - 3pi/4 (line y = 3 - 6x/pi through (0, 3) and (pi/2, 0))
Q5 a 32/3  b 125/6  c 4/3  d 36  e 125/6   Q6 a 1/3  b 3/4 (meet at x = 0 and 1 for x >= 0)
Q7 34 (meet at (4, 6): 16 under the curve + triangle 18)   Q8 a P(-2, 0)  b 16 + 80/3 = 128/3
Q9 P(0, 1), tangent y = x/5 + 13/5, R(0, 13/5); area 64/15   Q10 pi   Q11 35/2 - 6 ln 6 (meet at x = -2 and 3)
Supplementary (5 of 199 in "9 Area Bounded By Curves Obj.pdf"; both rules met; Qb Ids read from the page images). Easier to harder:
 3812 A (8/3) ~ Q 5;  75946 A (2) ~ Q 10;  3813 B (1/2: two equal regions) ~ Q 6;  71824 A (64/3; y^2 = x is y = sqrt x here) ~ Q 3;
 76001 A (9; line meets the x-axis at 3 and the curve at (9, 3)) ~ Q 7.
Left out: 59546 (irrational limits, harder than the exercise), 71826 (unknown gradient m, two answers), 71719 (best done in y),
circles, ellipses, modulus and parametric questions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=308, exercise='Exercise 15.11', lecture_label='Exercise 15.11', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.11', 11, 'Area of regions bounded by a line and a curve'))
YE = f'{y} ='
A_ = 'Area:'
W = 175
KNOW = [
    f'<b>Between two graphs:</b> area = {DI(a, b, "(top − bottom)")}, from one meeting point to the other.',
    '<b>Meeting points:</b> put the two equations equal and solve; they give the limits.',
    '<b>Shapes help:</b> a triangle, rectangle or trapezium under a line can be found without integrating.',
    '<b>From 15.10 and Chapter 12:</b> areas under curves, tangents and their equations.',
]
BARS = [
    ('Area between Curves', 'top minus bottom', 8, '#007ea2', 'Q 1, 2, 4, 5, 6, 10, 11'),
    ('Combined regions', 'with triangles and rectangles', 4, '#05ccab', 'Q 3, 7, 8, 9'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 12 question blocks'
ALSO = ['Solving equations · Q 5, 6, 7, 11', 'Tangents · Q 8, 9', 'Exact trig values · Q 1, 4, 10', 'ln · Q 11']
ROUTINE = [('SKETCH', 'Draw both graphs; shade the region.'), ('MEET', 'Solve f(x) = g(x) for the limits.'),
           ('SUBTRACT', 'Integrate top minus bottom.'), ('CHECK', 'The area must be positive.')]
WATCH_SUB = 'Integrate top minus bottom: the sketch tells you which graph is on top.'
WATCH = [
    ('Q 1, 2, 5, 6', 'Top minus bottom, between the meeting points.', f'{y} = 4 − {X2} over {y} = 0: (4 − {X2}) − 0.'),
    ('Q 5, 6, 11', 'Solve f(x) = g(x) to find the limits.', f'{X2} = {x} + 2 gives {x} = −1 or 2.'),
    ('Q 7, 8', 'Split where the top boundary changes.', 'Curve to the meeting point, then the line.'),
    ('Q 3, 9', 'A rectangle or a trapezium minus the area under the curve.', 'Rectangle under the line, minus the area under the curve.'),
    ('Q 8, 9', 'Find the tangent before the area.', 'Gradient from dy/dx, then y − y₁ = m(x − x₁).'.replace('₁', '<sub>1</sub>')),
]
TRYONE = dict(
    q=f'<b>Find the area enclosed by the curve</b> {y} = {X2} <b>and the line</b> {y} = 2{x} + 3.',
    opts=[], write='Area:',
    hints=[('Translator', f'[W]Turn “enclosed” into limits: solve {X2} = 2{x} + 3.'),
           ('Slicer', 'Step 1: the meeting points. Step 2: which is on top between them? Step 3: integrate top minus bottom.'),
           ('Bridge', 'Like the gap between a ceiling and a curved floor: measure top minus bottom at every x.')],
    turn='Write the area.',
)
BEFORE = 'Read Section 15.11 of the coursebook: the box, Worked examples 23 and 24 and the Class discussion.'
AHEAD = 'Q 11 is a Challenge: a line above a curve with 6/(x + 3), so ln appears.'

Q = [
 q(1, f'Find the area of the region enclosed by the curve {y} = 1 + {cos(x)} and the line {y} = 1.', 'Area:',
   [('Translator', '[W]Turn “enclosed” into limits: 1 + cos x = 1 where cos x = 0.'),
    ('Roots', 'Ask why the integrand is just cos x: (1 + cos x) − 1.')], 'Write the area.', fig=[('e11_1', 220)]),
 q(2, f'Find the area of the region bounded by the curve {y} = 2 + 3{x} − {X2}, the line {x} = 2 and the line {y} = 2.', 'Area:',
   [('Starter', 'Begin with top minus bottom: (2 + 3x − x²) − 2.'.replace('x²', 'x<sup>2</sup>')),
    ('Echo', '[W]Say the limits from the diagram: from the y-axis to x = 2.')], 'Write the area.', fig=[('e11_2', 170)]),
 q(3, f'Find the area of the region bounded by the curve {y} = 3{X2} + 2, the line {y} = 14 and the {y}-axis.', 'Area:',
   [('Translator', '[W]Turn y = 14 into the x-limit: 3x² + 2 = 14.'.replace('x²', 'x<sup>2</sup>')),
    ('Bridge', 'Like a picture frame with a curved edge: the line on top, the curve underneath.')], 'Write the area.', fig=[('e11_3', 150)]),
 q(4, 'Find the area of the shaded region.', 'Area:',
   [('Slicer', '[W]Step 1: the line through (0, 3) and (π/2, 0). Step 2: area under the curve. Step 3: subtract the triangle.'),
    ('Vault', 'Recall: ∫ sin 2x dx = −½ cos 2x and cos π = −1.')], 'Write the area.', fig=[('e11_4', 170)]),
 blk(5, 'abc', [f'{YE} {X2} + 1 and {YE} 5', f'{YE} {X2} − 2{x} + 3 and {x} + {y} = 9', f'{YE} {rt(x)} and {YE} {fr("1", "2")}{x}'],
     'Sketch the following curves and lines and find the area enclosed between their graphs.', A_, cols=3,
     dyna=[('Starter', '[W]Begin each part by solving the two equations together for the limits.'),
           ('Echo', 'Say which graph is on top between the limits: check one x-value.')],
     turn='Sketch each pair and write the area.'),
 blk(5, 'de', [f'{YE} 4{x} − {X2} and 2{x} + {y} = 0', f'{YE} ({x} − 1)({x} − 5) and {YE} {x} − 1'],
     'Sketch the curves and lines and find the area (continued).', A_, cols=2,
     dyna=[('Translator', '[W]Turn 2x + y = 0 into y = −2x before you subtract.'),
           ('Roots', 'Ask why e is quick: x − 1 is a factor of both, so the meeting points are easy.')],
     turn='Sketch each pair and write the area.'),
 blk(6, 'ab', [f'{YE} {X2} and {YE} {x}(2 − {x})', f'{YE} {X3} and {YE} 4{x} − 3{X2}'],
     f'Sketch the following pairs of curves and find the area enclosed between their graphs for {x} ≥ 0.', A_, cols=2,
     dyna=[('Vault', '[W]Recall: x³ + 3x² − 4x = x(x + 4)(x − 1); only x ≥ 0 counts.'.replace('x³', 'x<sup>3</sup>').replace('x²', 'x<sup>2</sup>')),
           ('Slicer', 'Step 1: meeting points. Step 2: top minus bottom. Step 3: integrate.')],
     turn='Sketch each pair and write the area.'),
 q(7, f'Find the shaded area enclosed by the curve {y} = 3{rt(x)}, the line {y} = 10 − {x} and the {x}-axis.', 'Area:',
   [('Slicer', '[W]Step 1: where the curve meets the line. Step 2: area under the curve to there. Step 3: add the triangle under the line.'),
    ('Roots', 'Ask why you split: the top boundary changes from the curve to the line.')], 'Write the area.', fig=[('e11_7', 170)]),
 dict(n=8, text=f'The tangent to the curve {y} = 6{x} − {X2} at the point (2, 8) cuts the {x}-axis at the point <i>P</i>.', cols=2, fig=[('e11_8', 175)],
      parts=[('a', 'Find the coordinates of <i>P</i>.', '<i>P</i> ='), ('b', 'Find the area of the shaded region.', 'Area:')],
      dyna=[('Vault', '[W]Recall Chapter 12: gradient from dy/dx at x = 2, then the tangent’s equation.'),
            ('Bridge', 'Like a ramp leaning on a hill: a triangle under the ramp, then the hill’s area.')],
      turn='Write P, then the area.'),
 q(9, f'The curve {y} = {rt(f"2{x} + 1")} meets the {y}-axis at the point <i>P</i>.<br>The tangent at the point <i>Q</i>(12, 5) to this curve meets the {y}-axis at the point <i>R</i>.<br>Find the area of the shaded region <i>PQR</i>.', 'Area:',
   [('Starter', '[W]Begin with the tangent at Q: dy/dx = 1/√(2x + 1).'),
    ('Translator', 'Turn the region into: area under the tangent minus area under the curve, from 0 to 12.')], 'Write the area.', fig=[('e11_9', 175)]),
 q(10, f'The diagram shows the graphs of {y} = 2 + {cos(f"2{x}")} and {y} = 1 + 2 {cos(f"2{x}")} for 0 ≤ {x} ≤ π.<br>Find the area of the shaded region.', 'Area:',
   [('Echo', 'Say top minus bottom in words: (2 + cos 2x) − (1 + 2cos 2x).'),
    ('Roots', '[W]Ask why the cos term adds nothing: sin 2x is 0 at both 0 and π.')], 'Write the area.', fig=[('e11_10', 175)]),
 q(11, f'<b>CHALLENGE QUESTION</b><br>The diagram shows the graphs of {y} = {fr("6", f"{x} + 3")} and {y} = 4 − {x}.<br>Find the area of the shaded region.', 'Area:',
   [('Translator', '[W]Turn the meeting points into a quadratic: (4 − x)(x + 3) = 6.'),
    ('Vault', 'Recall: ∫ 6/(x + 3) dx = 6 ln|x + 3| + c.')], 'Write the area.', fig=[('e11_11', 175)]),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='3812', raw=True, text=f'The area bounded by {y} = {X2} and {y} = 2 − {X2} is',
      opts=[fr('8', '3'), fr('16', '3'), fr('32', '3'), fr('64', '3')],
      hint=[('Starter', 'Begin with the meeting points: x² = 2 − x².'.replace('x²', 'x<sup>2</sup>')),
            ('Echo', 'Say which curve is on top between them, then integrate top minus bottom.')]),
 dict(n=2, qid='75946', raw=True, text=f'For 0 ≤ {x} ≤ π, the area bounded by {y} = {x} and {y} = {x} + {sin(x)}, is',
      opts=['2', '4', '2π', '4π'],
      hint=[('Roots', 'Ask what top minus bottom leaves: only sin x.'),
            ('Vault', 'Recall: cos π = −1 and cos 0 = 1.')]),
 dict(n=3, qid='3813', raw=True, text=f'The area enclosed by the curve {y} = {X3} and the line {y} = {x} is',
      opts=['0', fr('1', '2'), '1', '2'],
      hint=[('Slicer', 'Find the three meeting points; there are two regions, one each side of the origin.'),
            ('Roots', 'Ask why the integral from −1 to 1 gives 0: the two regions cancel. Areas must be added.')]),
 dict(n=4, qid='71824', raw=True, text=f'The area bounded by the parabola {pw(y, 2)} = {x}, the line {y} = 4 and the {y}-axis is -',
      opts=[fr('64', '3'), fr('32', '3'), fr('16', '3'), fr('128', '3')],
      hint=[('Translator', f'Turn {pw(y, 2)} = {x} into {y} = {rt(x)} for the top half; y = 4 meets it at x = 16.'),
            ('Bridge', 'Like Q 3: a rectangle under the line, minus the area under the curve.')]),
 dict(n=5, qid='76001', raw=True, text=f'The area bounded by the curves {y} = {rt(x)}, 2{y} + 3 = {x} and {x}-axis in the 1<sup>st</sup> quadrant is',
      opts=['9', fr('27', '4'), '36', '18'],
      hint=[('Slicer', 'Step 1: where the line meets the x-axis and the curve. Step 2: area under the curve. Step 3: subtract the triangle under the line.'),
            ('Starter', 'Begin by writing the line as y = (x − 3)/2.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5, 6], False), ('questions', [7, 8], False, 'space'), ('questions', [9, 10], False, 'space'),
         ('questions', [11], False, 'spaceqr'), ('supp', [1, 2, 3], True, 'space'), ('supp', [4, 5], False, 'howdid+space')]
