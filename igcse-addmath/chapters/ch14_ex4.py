"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 14: Calculus – Differentiation 2, Exercise 14.4 (further applications of differentiation).
Source: Coursebook Chapter 14, Exercise 14.4 (pp. 363-365), read from the scan on 1 Dec 2026. Section 14.4 (pp. 360-363) applies the
new derivatives to Chapter 12's methods: Worked example 9 (normal at a point, radians), 10 (small increase, x from e to e + p),
11 (connected rates with ln), 12 (stationary point of e^-x(2 sin 2x - 3 cos 2x) in a range; e^-x is never 0) and 13 (the isosceles
trapezium: area in theta, stationary value and its nature).
Diagrams redrawn in _class/figs_ch14.py: semicircle (Q 16), tri_circle (Q 17).
Blocks (19): Q 1 to Q 10 one each; Q 11 a–d, e–h; Q 12 a–c, d–e; Q 13 to Q 17 one each.
Answers (checked with SymPy and by hand, never printed):
Q1 y = 0, dy/dx = -6 at x = pi/4; normal y = x/6 - pi/24
Q2 a gradient 1 at P; normal y = -x + pi/2  b Q(pi/2, 0), R(0, pi/2)  c pi^2/8
Q3 P(0, 2), gradient 1/2; normal y = 2 - 2x; Q(1, 0)
Q4 a A((1/2) ln 5, 0), B(0, 4)  b normal y = 4 + x/2; C(-8, 0)
Q5 tangent at P: y = 2e x - e, A(0, -e); normal: B(1 + 2e^2, 0); area e(1 + 2e^2)/2
Q6 sqrt2 p   Q7 2p/3   Q8 p/4   Q9 9p/2   Q10 2 sqrt3 p
Q11 a (-2, -2/e) min  b (-1, 1/e^2) max, (0, 0) min  c (ln 7, 9 - 7 ln 7) min  d (0, 4) min  e (-2, -4e^2) min, (4, 8/e^4) max
    f (e^-1/2, -1/(2e)) min  g (sqrt e, 1/(2e)) max  h (0, 0) min, (+-sqrt(e - 1), 1/e) max
Q12 a (0.927, 5) max  b (1.85, 10) max  c (0, 5) max, (pi/2, -5) min  d (pi/4, sqrt2 e^(pi/4)) min
    e (pi/6, 3 sqrt3/2) max, (5pi/6, -3 sqrt3/2) min
Q13 a A = 2, B = 8  b (ln 2 / 2, 8), minimum
Q14 A(1, 0), B(1/e, -1/e)
Q15 a P(0, 0), Q(-2, 4/e^2)  b B(0, -2e), C(0, e + 1/(3e))  c (9e^2 + 1)/(6e)
Q16 a triangle EOG (18 sin 2 theta) + sector GOF (36 theta)  b dA/d theta = 36 + 36 cos 2 theta = 54; dA/dt = 2.7 cm^2/s
Q17 a triangles ORP and ORQ: angle pi - 2 theta at O, each (1/2) r^2 sin 2 theta; triangle OPQ: angle 4 theta at O, (1/2) r^2 sin 4 theta = r^2 sin 2 theta cos 2 theta
    b dA/d theta = 0: cos 2 theta = 1/2, theta = pi/6, maximum (A = 3 sqrt3 r^2 / 4)
Supplementary (1 of 225 in "5 Application of Derivative Obj.pdf"; both rules met):
 49483 D (area = (1/2) x e^(-x^2); derivative zero at x = 1/sqrt2; area 1/sqrt(8e)) ~ Q 5 and Q 15 (area from a curve), Q 11.
Left out: 59575 (the same question again), 84334 (needs x = cos x with no algebraic root; JEE-style), 49487 (unreadable),
3323 (illumination, a physics model), 59578 (piecewise function), 59531 and 59641 (ln x at x = -1; ln|x|)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch14_helpers import *

CH = dict(num=14, title=TITLE, first_page=210, exercise='Exercise 14.4', lecture_label='Exercise 14.4', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('14.4', 17, 'Further applications of differentiation'))
P = '<i>p</i>'; A_ = '<i>A</i>'
P6, P3, P4, P2, P8 = fr(PI, '6'), fr(PI, '3'), fr(PI, '4'), fr(PI, '2'), fr(PI, '8')
KNOW = [
    f'<b>All the rules:</b> {EX_}, {ln(x)}, {sin(x)}, {cos(x)}, {tan(x)}, with the chain, product and quotient rules.',
    f'<b>Tangents and normals:</b> the gradient comes from {DD}; the normal’s gradient is −1/<i>m</i>.',
    f'<b>Small changes:</b> {DL}{y} ≈ ({DD}) × {DL}{x}. <b>Rates:</b> d{A_}/d<i>t</i> = d{A_}/d{TH} × d{TH}/d<i>t</i>.',
    f'<b>Stationary points:</b> {DD} = 0; the second derivative gives the nature.',
]
BARS = [
    ('Maxima And Minima', 'stationary points and their nature', 8, '#007ea2', 'Q 11 to 15, 17'),
    ('Rate Measure and Approximations', 'small changes and rates', 6, '#05ccab', 'Q 6 to 10, 16'),
    ('Tangents and Normals', 'equations, crossings and areas', 5, '#05ccab', 'Q 1 to 5'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 19 question blocks'
ALSO = ['Exact values in radians · Q 1, 2, 6, 12', 'Area of a triangle · Q 2, 5, 15, 17', 'Simultaneous equations · Q 13', 'Area of a sector · Q 16']
ROUTINE = [('DIFFERENTIATE', 'Pick the right rule for each part.'), ('SUBSTITUTE', f'Put in the {x}-value, in radians.'),
           ('SOLVE', f'{DD} = 0; keep {x} in the range.'), ('CHECK', 'Second derivative for the nature.')]
WATCH_SUB = 'The Chapter 12 methods, now with e, ln and trig.'
WATCH = [
    ('Q 1 to 5, 15', 'The normal’s gradient is −1/<i>m</i>.', 'Gradient 4 gives normal gradient −1/4.'),
    ('Q 6 to 10', f'Use {DD} at the starting value of {x}.', f'{DL}{y} ≈ ({DD}) × {P}.'),
    ('Q 11, 13, 15', f'{E("f(" + x + ")")} is never 0.', 'Set the other factor equal to 0.'),
    ('Q 12', f'Keep {x} in the given range.', 'Check every solution of the trig equation.'),
    ('Q 11 f, g, 14', f'ln {x} needs {x} &gt; 0.', f'Reject {x} ≤ 0.'),
    ('Q 16, 17', f'{TH} is in radians.', f'd{A_}/d<i>t</i> = d{A_}/d{TH} × d{TH}/d<i>t</i>.'),
]
TRYONE = dict(
    q=f'<b>Find the equation of the tangent to the curve</b> {y} = 2 {sin(x)} + {EX_} <b>at the point where</b> {x} = 0.',
    opts=[], write='Tangent:',
    hints=[('Starter', f'[W]Begin with {y} at {x} = 0: sin 0 = 0 and {E("0")} = 1.'),
           ('Vault', f'Recall: {sin(x)} gives {cos(x)}, and {EX_} gives {EX_}.'),
           ('Translator', f'Turn the point and the gradient into {y} − {b} = <i>m</i>({x} − {a}).')],
    turn='Write the tangent.',
)
BEFORE = 'Read Section 14.4 of the coursebook: Worked examples 9 to 13. Revise tangents, small changes, rates and stationary points (Chapter 12).'
AHEAD = 'Q 17 is a Challenge Question: split triangle PQR into three triangles round O.'

def qp(n, text, parts, dyna, turn, **kw):
    return dict(n=n, text=text, cols=1, parts=parts, dyna=dyna, turn=turn, **kw)
Q = [
 q(1, f'A curve has equation {y} = 3 {sin(f"(2{x} + {P2})")}.<br>Find the equation of the normal to the curve at the point on the curve where {x} = {P4}.', 'Normal:',
   [('Vault', '[W]Recall: the normal’s gradient is −1 ÷ the tangent’s gradient.'),
    ('Starter', f'Begin with {y} and {DD} at {x} = π/4; sin π = 0 and cos π = −1.')],
   'Write the normal.'),
 qp(2, f'A curve has equation {y} = {x} {sin(f"2{x}")} for 0 ≤ {x} ≤ π radians.',
    [('a', f'Find the equation of the normal to the curve at the point <i>P</i>({P4}, {P4}).', 'Normal:'),
     ('b', f'The normal at <i>P</i> intersects the {x}-axis at <i>Q</i> and the {y}-axis at <i>R</i>. Find the coordinates of <i>Q</i> and <i>R</i>.', '<i>Q</i>, <i>R</i>:'),
     ('c', 'Find the area of triangle <i>OQR</i> where <i>O</i> is the origin.', 'Area:')],
    [('Slicer', f'[W]Step 1: {DD} at P. Step 2: the normal. Step 3: {y} = 0, then {x} = 0. Step 4: the area.'),
     ('Bridge', 'Like a ladder against a wall: the normal and the two axes make a right-angled triangle.')],
    'Write the normal, Q and R, and the area.'),
 q(3, f'A curve has equation {y} = {E(f"½{x}")} + 1.<br>The curve crosses the {y}-axis at <i>P</i>.<br>The normal to the curve at <i>P</i> meets the {x}-axis at <i>Q</i>.<br>Find the coordinates of <i>Q</i>.', '<i>Q</i> =',
   [('Echo', f'Say where the curve crosses the {y}-axis: at {x} = 0, where {E("0")} = 1.'),
    ('Translator', f'[W]Turn “meets the {x}-axis” into {y} = 0 in the normal’s equation.')],
   'Write Q.'),
 qp(4, f'A curve has equation {y} = 5 − {E(f"2{x}")}.<br>The curve crosses the {x}-axis at <i>A</i> and the {y}-axis at <i>B</i>.',
    [('a', 'Find the coordinates of <i>A</i> and <i>B</i>.', '<i>A</i>, <i>B</i>:'),
     ('b', f'The normal to the curve at <i>B</i> meets the {x}-axis at the point <i>C</i>. Find the coordinates of <i>C</i>.', '<i>C</i> =')],
    [('Starter', f'Begin a with {y} = 0: {E(f"2{x}")} = 5, so take ln of both sides.'),
     ('Vault', '[W]Recall: the normal’s gradient is −1/<i>m</i>.')],
    'Write A, B and C.'),
 q(5, f'A curve has equation {y} = {x}{EX_}.<br>The tangent to the curve at the point <i>P</i>(1, e) meets the {y}-axis at the point <i>A</i>.<br>The normal to the curve at <i>P</i> meets the {x}-axis at the point <i>B</i>.<br>Find the area of triangle <i>OAB</i>, where <i>O</i> is the origin.', 'Area:',
   [('Slicer', f'[W]Step 1: the tangent at P and where it meets {x} = 0. Step 2: the normal and where it meets {y} = 0. Step 3: the area.'),
    ('Roots', 'Ask why triangle OAB has a right angle: A is on one axis and B on the other.')],
   'Write the area in terms of e.'),
 q(6, f'Variables {x} and {y} are connected by the equation {y} = {sin(f"2{x}")}.<br>Find the approximate increase in {y} as {x} increases from {P8} to {P8} + {P}, where {P} is small.', f'Increase in {y}:',
   [('Translator', f'[W]Turn “approximate increase” into {DL}{y} ≈ ({DD}) × {P}.'),
    ('Vault', 'Recall: cos(π/4) = √2/2.')],
   'Write the increase in terms of p.'),
 q(7, f'Variables {x} and {y} are connected by the equation {y} = 3 + {ln(f"(2{x} − 5)")}.<br>Find the approximate change in {y} as {x} increases from 4 to 4 + {P}, where {P} is small.', f'Change in {y}:',
   [('Starter', f'[W]Begin with {DD} at the starting value {x} = 4.'),
    ('Echo', f'Say {P} as the small change in {x}, that is {DL}{x}.')],
   'Write the change in terms of p.'),
 q(8, f'Variables {x} and {y} are connected by the equation {y} = {fr(ln(x), f"{X2} + 3")}.<br>Find the approximate change in {y} as {x} increases from 1 to 1 + {P}, where {P} is small.', f'Change in {y}:',
   [('Vault', 'Recall: ln 1 = 0. That makes the quotient rule quick at x = 1.'),
    ('Slicer', f'[W]Step 1: {DD} at {x} = 1. Step 2: multiply by {P}.')],
   'Write the change in terms of p.'),
 q(9, f'Variables {x} and {y} are connected by the equation {y} = 3 + 2{x} − 5{E(f"−{x}")}.<br>Find the approximate change in {y} as {x} increases from ln 2 to ln 2 + {P}, where {P} is small.', f'Change in {y}:',
   [('Roots', f'Ask why {E("−ln 2")} = ½: e and ln undo each other.'),
    ('Translator', f'[W]Turn the change into {DL}{y} ≈ ({DD}) × {P}.')],
   'Write the change in terms of p.'),
 q(10, f'A curve has equation {y} = {fr(ln(f"({X2} − 2)"), f"{X2} − 2")}.<br>Find the approximate change in {y} as {x} increases from {rt("3")} to {rt("3")} + {P}, where {P} is small.', f'Change in {y}:',
   [('Bridge', f'Like reading a speedometer: the gradient at {rt("3")} tells you how fast {y} moves as {x} creeps on.'),
    ('Starter', f'[W]Begin with the quotient rule; at {x} = {rt("3")}, {X2} − 2 = 1 and ln 1 = 0.')],
   'Write the change in terms of p.'),
 blk(11, 'abcd', [f'{y} = {x}{E(f"{x}/2")}', f'{y} = {X2}{E(f"2{x}")}', f'{y} = {EX_} − 7{x} + 2', f'{y} = 5{E(f"2{x}")} − 10{x} − 1'],
     'Find the coordinates of the stationary points on these curves and determine their nature.', label='Points, nature:', cols=2,
     dyna=[('Vault', f'[W]Recall: {E("f(" + x + ")")} is never 0, so set the other factor equal to 0.'),
           ('Slicer', f'Step 1: {DD} = 0. Step 2: find {y}. Step 3: the second derivative at each point.')],
     turn='Write each point and its nature.'),
 blk(11, 'efgh', [f'{y} = ({X2} − 8){E(f"−{x}")}', f'{y} = {X2} {ln(x)}', f'{y} = {fr(ln(x), X2)}', f'{y} = {fr(ln(f"({X2} + 1)"), f"{X2} + 1")}'],
     'Find the coordinates of the stationary points on these curves and determine their nature. (continued)', label='Points, nature:', cols=2,
     dyna=[('Roots', f'[W]Ask why f and g need {x} &gt; 0: {ln(x)} has no value otherwise.'),
           ('Echo', 'Say h as “ln of an inside, over the same inside”.')],
     turn='Write each point and its nature.'),
 blk(12, 'abc', [f'{y} = 4 {sin(x)} + 3 {cos(x)} for 0 ≤ {x} ≤ {P2}', f'{y} = 6 cos {fr(x, "2")} + 8 sin {fr(x, "2")} for 0 ≤ {x} ≤ 2π',
                 f'{y} = 5 {sin(f"(2{x} + {P2})")} for −{P6} ≤ {x} ≤ {fr("5π", "6")}'],
     'Find the coordinates of the stationary points on these curves and determine their nature.', label='Points, nature:', cols=1,
     dyna=[('Translator', f'[W]Turn {DD} = 0 into a tan equation, then keep only the {x}-values in the range.'),
           ('Starter', f'Begin a by dividing by {cos(x)}, to get a tan equation.')],
     turn='Write each point and its nature.'),
 blk(12, 'de', [f'{y} = {fr(EX_, sin(x))} for 0 &lt; {x} &lt; π', f'{y} = 2 {sin(x)} {cos(x)} + 2 {cos(x)} for 0 ≤ {x} ≤ π'],
     'Find the coordinates of the stationary points on these curves and determine their nature. (continued)', label='Points, nature:', cols=1,
     dyna=[('Slicer', f'Step 1: the quotient or product rule. Step 2: {DD} = 0. Step 3: list the solutions in the range.'),
           ('Vault', f'[W]Recall: cos 2{x} = 1 − 2 sin<sup>2</sup>{x} turns e into a quadratic in {sin(x)}.')],
     turn='Write each point and its nature.'),
 qp(13, f'A curve has equation {y} = {A_}{E(f"2{x}")} + <i>B</i>{E(f"−2{x}")}.<br>The gradient of the tangent at the point (0, 10) is −12.',
    [('a', f'Find the value of {A_} and the value of <i>B</i>.', f'{A_}, <i>B</i>:'),
     ('b', 'Find the coordinates of the turning point on the curve and determine its nature.', 'Point, nature:')],
    [('Echo', 'Say the two facts as two equations: the point (0, 10) is on the curve, and the gradient there is −12.'),
     ('Bridge', '[W]Like two clues in a puzzle: each one pins down a letter. Then an e-power is never 0.')],
    'Write A and B, then the turning point and its nature.'),
 q(14, f'A curve has equation {y} = {x} {ln(x)}.<br>The curve crosses the {x}-axis at the point <i>A</i> and has a minimum point at <i>B</i>.<br>Find the coordinates of <i>A</i> and the coordinates of <i>B</i>.', '<i>A</i>, <i>B</i>:',
   [('Starter', f'Begin with A: {x} {ln(x)} = 0 and {x} &gt; 0, so {ln(x)} = 0.'),
    ('Roots', f'[W]Ask why {x} = 0 is not allowed: ln 0 has no value.')],
   'Write A and B.'),
 qp(15, f'A curve has equation {y} = {X2}{EX_}.<br>The curve has a minimum point at <i>P</i> and a maximum point at <i>Q</i>.',
    [('a', 'Find the coordinates of <i>P</i> and the coordinates of <i>Q</i>.', '<i>P</i>, <i>Q</i>:'),
     ('b', f'The tangent to the curve at the point <i>A</i>(1, e) meets the {y}-axis at the point <i>B</i>. The normal to the curve at the point <i>A</i>(1, e) meets the {y}-axis at the point <i>C</i>. Find the coordinates of <i>B</i> and the coordinates of <i>C</i>.', '<i>B</i>, <i>C</i>:'),
     ('c', 'Find the area of triangle <i>ABC</i>.', 'Area:')],
    [('Slicer', 'Step 1: the stationary points. Step 2: the tangent and the normal at A. Step 3: the area, with base BC on the y-axis.'),
     ('Translator', f'[W]Turn “meets the {y}-axis” into {x} = 0.')],
    'Write P and Q, B and C, and the area.'),
 qp(16, f'The diagram shows a semi-circle with diameter <i>EF</i> of length 12 cm.<br>Angle <i>GEF</i> = {TH} radians and the shaded region has an area of {A_} cm<sup>2</sup>.',
    [('a', f'Show that {A_} = 36{TH} + 18 sin 2{TH}.', 'Working:'),
     ('b', f'Given that {TH} is increasing at a rate of 0.05 radians per second, find the rate of change of {A_} when {TH} = {P6} radians.', 'Rate:')],
    [('Translator', f'[W]Turn the shaded region into a triangle and a sector: join G to the centre of the circle.'),
     ('Vault', f'Recall: d{A_}/d<i>t</i> = d{A_}/d{TH} × d{TH}/d<i>t</i>, and sector area = ½<i>r</i><sup>2</sup> × angle.')],
    'Show A, then write the rate.', fig=[('semicircle', 150)]),
 qp(17, f'<b>CHALLENGE QUESTION</b><br>The diagram shows an isosceles triangle <i>PQR</i> inscribed in a circle, centre <i>O</i>, radius <i>r</i> cm.<br><i>PR</i> = <i>QR</i> and angle <i>ORP</i> = {TH} radians.<br>Triangle <i>PQR</i> has an area of {A_} cm<sup>2</sup>.',
    [('a', f'Show that {A_} = <i>r</i><sup>2</sup> sin 2{TH} + <i>r</i><sup>2</sup> sin 2{TH} cos 2{TH}.', 'Working:'),
     ('b', f'Find the value of {TH} for which {A_} has a stationary value and determine the nature of this stationary value.', f'{TH}, nature:')],
    [('Roots', f'Ask why triangle ORP is isosceles: OR = OP = <i>r</i>, so angle OPR is also {TH}.'),
     ('Slicer', f'[W]Step 1: the areas of the three triangles round O. Step 2: d{A_}/d{TH} = 0. Step 3: the nature.')],
    f'Show A, then write {TH} and the nature.', fig=[('tri_circle', 120)]),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='49483', raw=True,
      text=f"Point 'A' lies on the curve {y} = {E(f'−{X2}')} and has the coordinate ({x}, {E(f'−{X2}')}) where {x} &gt; 0. Point B has the coordinates ({x}, 0). If 'O' is the origin then the maximum area of the triangle AOB is",
      opts=[fr('1', rt('2e')), fr('1', rt('4e')), fr('1', rt('e')), fr('1', rt('8e'))],
      hint=[('Translator', f'Turn the triangle into a formula: base {x}, height {E(f"−{X2}")}, so area = ½ {x}{E(f"−{X2}")}.'),
            ('Vault', 'Recall: the product rule; an e-power is never 0.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5], False, 'space'), ('questions', [6, 7, 8], False, 'space'), ('questions', [9, 10], False, 'space'),
         ('questions', [11, 12], False, 'space'), ('questions', [13, 14], False, 'space'), ('questions', [15, 16], False, 'space'),
         ('questions', [17], False, 'space'), ('questions', [18], False, 'space'), ('questions', [19], False, 'spaceqr'),
         ('supp', [1], True, 'howdid+space')]
