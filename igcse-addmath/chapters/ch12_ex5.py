"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.5 (tangents and normals).
Source: Coursebook Chapter 12, Exercise 12.5 (pp. 296-297), read from the scan on 1 Dec 2026. Section 12.5 (pp. 294-295) teaches the
tangent y - y1 = m(x - x1) and the normal y - y1 = -(1/m)(x - x1), with worked examples (tangent and normal at a point; where they
meet the axes or each other). Earlier chapters give lines, intersections and triangle areas (Chapter 6).
Blocks (13): Q 1 a–f; Q 2 a–f; Q 3 to Q 13 one block each (Q 8, 10, 11 with parts).
Answers (checked with SymPy and by hand, never printed):
Q1 a y = 4x - 6  b y = -x - 2  c y = 16x - 10  d y = 3 - x/2  e y = -3x - 3  f y = x/4 + 9/4
Q2 a y = -x/3 - 13/3  b y = 21/4 - x/8  c y = x/4 - 15/4  d y = 2x + 15/2  e y = -x/10 - 19/5  f y = 4x - 22
Q3 tangent y = 8x - 6; normal y = 17/8 - x/8   Q4 P(0, 26/5)   Q5 (0, -1/2): tangent y = 9x/16 - 1/2; normal y = -16x/9 - 1/2
Q6 tangents y = 3 - 3x and y = x - 5 meet at Q(2, -3)   Q7 P(2, -16), tangent y = 2x - 20
Q8 a y = 2x + 8  b Q(1, 6)  c y = 13/2 - x/2
Q9 at P the gradient is 0, so the normal is the vertical line x = 1; normal at Q: y = 11/2 - x/4; R(1, 21/4)
Q10 a normals y = x/2 + 1/2 and y = 29/2 - 3x/2 meet at R(7, 4)  b area 12
Q11 a tangent at P: y = 19 sqrt3/6 x - 17 sqrt3/2 (shown)  b normal at Q(1, -1): y = -2x/5 - 3/5
Q12 tangent y = -3x - 18, M(0, -18); normal y = x/3 - 8, N(24, 0); area MNO = 216
Q13 P(3, 0); normal y = 15 - 5x; Q(0, 15); area POQ = 45/2
Coursebook slip (Question Alert on Q 11): the stem says "the normal at the point Q(9, 1)", copied from Q 10; Q(9, 1) is not on
y = sqrt(x)(x - 2)^3, and part b uses Q(1, -1), which is. Worth a word in the lecture.
Q 9 also has a Question Alert: the gradient at P is 0, so -1/m cannot be used; the normal is vertical.
Supplementary (3 of 225 in "5 Application of Derivative Obj.pdf", Tangents and Normals; both rules met):
 49669 D (horizontal tangents at x = -1 and 1/3; y = 1 and -5/27; distance 32/27) ~ Q 7 (tangent with a given gradient);
 59564 A (b = -1, c = 1, lambda = 2; c - b + lambda = 4) ~ Q 8 (tangent and normal at a point, unknowns from facts);
 49567 A (tangent at A(a, a^3) meets y = x^3 again at B(-2a, ...); gradient 12a^2 = 4 x 3a^2) ~ Q 10 (two lines from one curve).
Left out: 3099 (implicit curve y^2 = px^3 + q), 55407 (vertical tangents of an implicit curve), 2968 (more than one correct
answer), 53103 (same as 49567), 49590, 16735, 3312, 49556, 59568, 49649, 33974 (general curves with parameters, beyond the
level of the exercise), and the questions with trig, log, exponential or parametric curves."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *
from glyphs_svg import sym
LAM = sym('λ')

CH = dict(num=12, title=TITLE, first_page=120, exercise='Exercise 12.5', lecture_label='Exercise 12.5', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.5', 13, 'Tangents and normals'))
Y1, X1 = f'{y}<sub>1</sub>', f'{x}<sub>1</sub>'
KNOW = [
    f'<b>Tangent:</b> gradient <i>m</i> = {DD} at the point; then {y} − {Y1} = <i>m</i>({x} − {X1}).',
    f'<b>Normal:</b> at right angles to the tangent; gradient −1/<i>m</i>.',
    f'<b>The point:</b> put {X1} into the curve to get {Y1}.',
    '<b>Lines:</b> parallel lines have equal gradients; solve two lines together to find where they meet.',
]
BARS = [
    ('Tangents and Normals', 'to the curve', 8, '#007ea2', 'Q 1, 2, 3, 4, 5, 7, 8, 11'),
    ('Straight Lines', 'where two lines meet', 3, '#05ccab', 'Q 6, 9, 10'),
    ('Area of a Triangle', 'with the axes', 2, '#05ccab', 'Q 12, 13'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 13 question blocks'
ALSO = ['Product, quotient and chain rules · Q 1 e, f; Q 2 e, f; Q 5, 9 to 13', 'Equation of a Straight Line · Q 1 to 13', 'Surds · Q 11']

ROUTINE = [('POINT', f'Find ({X1}, {Y1}): put {X1} into the curve.'),
           ('GRADIENT', f'<i>m</i> = {DD} at {X1}. Normal: −1/<i>m</i>.'),
           ('LINE', f'{y} − {Y1} = gradient × ({x} − {X1}).'),
           ('TIDY', f'Write it as {y} = … or <i>a</i>{x} + <i>b</i>{y} = <i>c</i>.')]
WATCH_SUB = 'Point, gradient, then the line.'
WATCH = [
    ('Q 1 to 5', f'{Y1} comes from the curve, not from {DD}.', f'At {x} = 2, put 2 into the curve’s equation.'),
    ('Q 2 to 5, 8 to 13', 'The normal’s gradient is −1/<i>m</i>.', 'A tangent gradient of 4 gives −¼.'),
    ('Q 9', 'Gradient 0: the normal is a vertical line.', f'It is {x} = a number. You cannot divide by 0.'),
    ('Q 4, 5, 12, 13', f'On the {y}-axis, {x} = 0. On the {x}-axis, {y} = 0.', 'Put 0 into the line, not the curve.'),
    ('Q 6, 9, 10', 'Where two lines meet: solve them together.', f'Set the two expressions for {y} equal.'),
    ('Q 7, 8', 'Parallel lines have equal gradients.', f'Parallel to {y} = 3{x} + 1 means gradient 3.'),
]
TRYONE = dict(
    q=f'<b>Find the equations of the tangent and the normal to the curve</b>&nbsp;&nbsp;{y} = {X2} − 3{x}&nbsp;&nbsp;at the point where {x} = 4.',
    opts=[], write='Tangent: ____________&nbsp;&nbsp;&nbsp;Normal:',
    hints=[('Starter', f'[W]Begin with the point: put {x} = 4 into the curve to find {Y1}.'),
           ('Vault', f'Recall: {DD} = 2{x} − 3 gives the tangent’s gradient at {x} = 4. The normal’s is −1 over it.'),
           ('Translator', f'Turn each into a line: {y} − {Y1} = gradient × ({x} − 4).')],
    turn='Write both equations. Check: are the two gradients negative reciprocals?',
)
BEFORE = 'Read Section 12.5 of the coursebook: tangents, normals and the worked examples. Revise the equation of a line (Chapter 6).'
AHEAD = 'Q 10, 12 and 13 end with the area of a triangle. Q 9 and Q 11 have Question Alerts: read them before you start.'

AT = lambda e, xv: f'{y} = {e}&nbsp; at {x} = {xv}'
Q = [
 blk(1, 'abcdef', [AT(f'{pw(x, 4)} − 3', 1), AT(f'{X2} + 3{x} + 2', '−2'), AT(f'2{X3} + 5{X2} − 1', 1), AT(f'5 + {fr("2", x)}', '−2'),
                   AT(f'({x} − 3)(2{x} − 1)<sup>2</sup>', 2), AT(fr(x, f'{x} + 1'), '−3')],
     f'Find the equation of the tangent to the curve at the given value of {x}.', label='Tangent:', cols=2,
     dyna=[('Vault', f'Recall the four steps: the point, the gradient, the line, then tidy. Use {y} − {Y1} = <i>m</i>({x} − {X1}).'),
           ('Starter', f'[W]Begin each part by finding {Y1}: put the given {x} into the curve.')],
     turn='Write each tangent in the form y = mx + c.'),
 blk(2, 'abcdef', [AT(f'{X2} + 5{x}', '−1'), AT(f'3{X2} − 4{x} + 1', 2), AT(f'5{pw(x, 4)} − 7{X2} + 2{x}', '−1'), AT(f'4 − {fr("2", X2)}', '−2'),
                   AT(f'2{x}({x} − 3)<sup>3</sup>', 2), AT(fr(f'{x} + 2', f'{x} − 2'), 6)],
     f'Find the equation of the normal to the curve at the given value of {x}.', label='Normal:', cols=2,
     dyna=[('Translator', f'[W]Turn the tangent’s gradient into the normal’s: flip it and change its sign, so 3 becomes −1/3.'),
           ('Echo', 'Say what a normal is: “the line at right angles to the tangent, through the same point”.')],
     turn='Write each normal. Fractions are fine.'),
 q(3, f'Find the equation of the tangent and the normal to the curve {y} = 5{x} − {fr("3", x)} at the point where {x} = 1.',
   'Tangent: ____________&nbsp;&nbsp;&nbsp;Normal:',
   [('Slicer', f'Step 1: the point. Step 2: {DD} at {x} = 1. Step 3: two lines through the same point.'),
    ('Roots', '[W]Ask why the normal’s gradient is −1/<i>m</i>: two lines are at right angles when their gradients multiply to −1.')],
   'Write both lines.'),
 q(4, f'The normal to the curve {y} = {X3} − 2{x} + 1 at the point (2, 5) intersects the {y}-axis at the point P.<br>Find the coordinates of P.', 'P =',
   [('Starter', 'Begin with the normal at (2, 5): its gradient is −1 over the tangent’s gradient.'),
    ('Echo', f'[W]Say where a line meets the {y}-axis: there {x} = 0. Put 0 into the <b>normal</b>.')],
   'Write P as coordinates.'),
 q(5, f'Find the equation of the tangent and the normal to the curve {y} = {fr(f"{x} − 1", rt(f"{x} + 4"))} at the point where the curve intersects the {y}-axis.',
   'Tangent: ____________&nbsp;&nbsp;&nbsp;Normal:',
   [('Translator', f'[W]Turn “intersects the {y}-axis” into {x} = 0, then find {y} there.'),
    ('Vault', 'Recall the quotient rule and the chain rule for the root (Exercise 12.4 Q 5).')],
   'Write both lines.'),
 q(6, f'The tangents to the curve {y} = {X2} − 5{x} + 4, at the points (1, 0) and (3, −2), meet at the point Q.<br>Find the coordinates of Q.', 'Q =',
   [('Bridge', 'Two roads touch a hill at two places and run on until they cross. Find each road, then where they cross.'),
    ('Slicer', f'[W]Step 1: the tangent at (1, 0). Step 2: the tangent at (3, −2). Step 3: solve them together.')],
   'Write Q as coordinates.'),
 q(7, f'The tangent to the curve {y} = 3{X2} − 10{x} − 8 at the point P is parallel to the line {y} = 2{x} − 5.<br>Find the equation of the tangent at P.', 'Tangent at P:',
   [('Roots', f'[W]Ask what “parallel” tells you: the tangent has the same gradient as {y} = 2{x} − 5.'),
    ('Starter', f'Begin with {DD} = 2. Solve for {x}, then find P from the curve.')],
   'Write the tangent at P.'),
 dict(n=8, text=f'A curve has equation {y} = {X3} − {x} + 6.', cols=1,
      parts=[('a', 'Find the equation of the tangent to this curve at the point P(−1, 6).<br>The tangent at the point Q is parallel to the tangent at P.', 'Tangent at P:'),
             ('b', 'Find the coordinates of Q.', 'Q ='), ('c', 'Find the equation of the normal at Q.', 'Normal at Q:')],
      dyna=[('Echo', f'[W]Say part b in your own words: “where else on the curve is the gradient the same as at P?”'),
            ('Bridge', 'Two people on a roller coaster at the same steepness: one is at P, find where the other is.')],
      turn='Write the tangent, the point Q and the normal.'),
 q(9, f'A curve has equation {y} = 4 + ({x} − 1)<sup>4</sup>.<br>The normal at the point P(1, 4) and the normal at the point Q(2, 5) intersect at the point R.<br>Find the coordinates of R.', 'R =',
   [('Roots', '[W]Ask what happens at P: the gradient is 0, so the tangent is flat and the normal stands straight up.'),
    ('Translator', f'Write the normal at P as {x} = 1. Then put {x} = 1 into the normal at Q.')],
   'Write R as coordinates.',
   flag=f'At P the gradient is 0, so −1/<i>m</i> cannot be used: the normal is a vertical line.'),
 dict(n=10, text=f'A curve has equation {y} = (2 − {rt(x)})<sup>4</sup>.<br>The normal at the point P(1, 1) and the normal at the point Q(9, 1) intersect at the point R.', cols=1,
      parts=[('a', 'Find the coordinates of R.', 'R ='), ('b', 'Find the area of triangle PQR.', 'Area:')],
      dyna=[('Vault', f'Recall the chain rule: the inside 2 − {rt(x)} has derivative −1/(2{rt(x)}).'),
            ('Slicer', '[W]Step 1: the two normals. Step 2: solve them together for R. Step 3: PQ is horizontal, so use ½ × base × height.')],
      turn='Write R, then the area.'),
 dict(n=11, text=f'A curve has equation {y} = {rt(x)}({x} − 2)<sup>3</sup>.<br>The tangent at the point P(3, {rt("3")}) and the normal at the point Q(9, 1) intersect at the point R.', cols=1,
      parts=[('a', f'Show that the equation of the tangent at the point P(3, {rt("3")}) is {y} = {fr(f"19{rt("3")}", "6")}{x} − {fr(f"17{rt("3")}", "2")}.', 'Working:'),
             ('b', 'Find the equation of the normal at the point Q(1, −1).', 'Normal at Q:')],
      flag='The first lines say Q(9, 1), but that point is not on this curve. Part b uses Q(1, −1), which is.',
      dyna=[('Starter', f'Begin part a with the product rule: {u} = {x}<sup>½</sup>, {v} = ({x} − 2)<sup>3</sup>. Then put in {x} = 3.'),
            ('Vault', f'[W]Recall: the normal’s gradient is −1/<i>m</i>. Check that Q(1, −1) is on the curve first.')],
      turn='Show the tangent, then write the normal at Q(1, −1).'),
 q(12, f'The equation of a curve is {y} = {fr(X2, f"{x} + 2")}.<br>The tangent to the curve at the point where {x} = −3 meets the {y}-axis at M.<br>'
       f'The normal to the curve at the point where {x} = −3 meets the {x}-axis at N.<br>Find the area of the triangle MNO, where O is the origin.', 'Area:',
   [('Translator', '[W]Turn each sentence into a step: M from the tangent with x = 0; N from the normal with y = 0.'),
    ('Bridge', 'Sketch it like a map: O at the corner, M on one axis, N on the other. The triangle has a right angle at O.')],
   'Write the area. A sketch helps.'),
 q(13, f'The equation of a curve is {y} = {fr(f"{x} − 3", f"{x} + 2")}.<br>The curve intersects the {x}-axis at the point P.<br>The normal to the curve at P meets the {y}-axis at the point Q.<br>'
       f'Find the area of the triangle POQ, where O is the origin.', 'Area:',
   [('Echo', f'[W]Say where P is: on the {x}-axis, so {y} = 0 and the top of the fraction is 0.'),
    ('Slicer', 'Step 1: P. Step 2: the normal at P. Step 3: Q, where it meets the y-axis. Step 4: ½ × OP × OQ.')],
   'Write the area.'),
]
check_skills(Q)
SPOT = None

SUPP = [
 dict(n=1, qid='49669', text='The curve y = x<sup>3</sup> + x<sup>2</sup> – x has two horizontal tangents. The distance between these two horizontal lines, is',
      opts=[fr('13', '9'), fr('11', '9'), fr('22', '27'), fr('32', '27')], raw=True,
      hint=[('Translator', 'Turn “horizontal tangent” into dy/dx = 0, as in coursebook Q 7 with gradient 0.'),
            ('Slicer', 'Find the two x-values, then each y from the curve. Each horizontal line is y = that value.')]),
 dict(n=2, qid='59564', text=f'If y = x is tangent to curve y = x<sup>2</sup> + bx + c at (1, 1) and x + y = {LAM} is normal at the same point, then value of (c − b + {LAM}) is :',
      opts=['4', '3', '2', '1'], raw=True,
      hint=[('Vault', 'Recall: the tangent y = x has gradient 1, so dy/dx = 1 at x = 1. The point (1, 1) is also on the curve.'),
            ('Echo', f'Say what “x + y = {LAM} is normal at (1, 1)” means: the point (1, 1) is on that line.')]),
 dict(n=3, qid='49567', text='Let C be the curve y = x<sup>3</sup> (where x takes all real values). The tangent at A meets the curve again at B. If the gradient at B is K times the gradient at A then K is equal to',
      opts=['4', '2', '−2', fr('1', '4')], raw=True,
      hint=[('Starter', 'Begin with A = (a, a<sup>3</sup>). Write the tangent at A, as in coursebook Q 1.'),
            ('Roots', 'Ask why (x − a)<sup>2</sup> is a factor when you set the tangent equal to the curve: the tangent touches the curve at A.')]),
]

PAGES = [
    ('opener1',), ('opener2',),
    ('questions', [1], True, 'space'), ('questions', [2, 3, 4], False, 'space'), ('questions', [5, 6, 7], False, 'space'),
    ('questions', [8, 9], False, 'space'), ('questions', [10, 11], False, 'space'), ('questions', [12, 13], False, 'spaceqr'),
    ('supp', [1, 2, 3], True, 'howdid'),
]
