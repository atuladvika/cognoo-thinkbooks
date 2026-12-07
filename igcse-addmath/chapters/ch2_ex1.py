"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 2: Simultaneous equations and quadratics,
Exercise 2.1 (simultaneous equations: one linear and one non-linear).
Source exercise: Cambridge IGCSE & O Level Additional Mathematics Coursebook, Chapter 2, Exercise 2.1 (pp. 30-31).
Q 1 to 18 share one instruction ("Solve the following simultaneous equations."), so they are printed as nine blocks of two
(labels 'Q 1–2' ... 'Q 17–18'), each with its own Dyna box; Q 19 to 26 are one block each (17 blocks in all).
Answers (checked with SymPy and by hand, never printed):
Q1 (-2, 4), (3, 9); Q2 (-1, -7), (4, -2); Q3 (-3, -4), (4, 3); Q4 (-2, -2), (1, 4); Q5 (0, 1), (1/2, 1/2);
Q6 (-1, -3), (2, 1); Q7 (3/2, 4), (2, 3); Q8 (3, 1), (9, 7); Q9 (1, 3), (9/5, 13/5);
Q10 (sqrt15/5, 2 sqrt15/5), (-sqrt15/5, -2 sqrt15/5), i.e. (0.775, 1.55), (-0.775, -1.55) to 3 sf;
Q11 (1, 2), (2, 1); Q12 (1, 2), (4, -4); Q13 (-1/2, 1/6), (1, -1/3); Q14 (1, 3), (3, 1); Q15 (-1, -3), (1, 3);
Q16 (-1, -1), (0, -1/2); Q17 (-1, 2), (15/2, -7/5); Q18 (-3/2, -8), (4, 3) (expanding gives xy + 2x - y - 2 = 15, so y = 2x - 5);
Q19 (-1/5, 7/5) and (1, -1); Q20 a x + y = 11, xy = 21.25; b x = 2.5, y = 8.5 or x = 8.5, y = 2.5;
Q21 17 cm and 23 cm; Q22 A(1, 0), B(7, -12), AB = 6 sqrt5 (13.4); Q23 A(-2, 1), B(3, -1), midpoint (1/2, 0);
Q24 A(0, -10), B(5, -5), AB = 5 sqrt2 (7.07); Q25 A(-1, -4), B(3, 4), P(2, 2);
Q26 A(-6, -4), B(6, 2), midpoint (0, -1), gradient of AB 1/2, perpendicular bisector y = -2x - 1.
Scope: Q 22 to 26 use length, midpoint, a ratio on a line and perpendicular gradients (IGCSE Mathematics; taught again in
coursebook Chapter 6, Section 6.1-6.3). They carry Question Alerts, and the 4th "What you need to know" card gives the length and
midpoint rules (an allowed exception to the scope rule, as with Exercise 1.4's modulus-graph card).
Supplementary: none yet (SUPP = []). No question bank for this topic was found: the JEE Mains Math "Obj" chapter reports in
Drive (Functions, Relation and Functions, Limits, Continuity, First Derivatives, Application of Derivative, Graphs of Important
Function, Indefinite and Definite Integral, Area, Differential Equation) have no chapter on quadratic or simultaneous equations.
Add the practice pages once the right bank (e.g. a 'Quadratic Equations Obj' report) is provided."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))

x = '<i>x</i>'; y = '<i>y</i>'
def sq(e): return f'{e}<sup>2</sup>'
X2, Y2 = sq(x), sq(y)
XY = f'{x}{y}'
def fr(a, b):
    return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'
def pair(p, q):   # one system of two equations, stacked as in the coursebook
    return f'{p}<br>{q}'
SOL = 'Solutions:'
S1 = 'Solve the following simultaneous equations.'
S1C = S1 + ' (continued)'

CH = dict(
    num=2, title='Simultaneous equations and quadratics', first_page=78, exercise='Exercise 2.1', lecture_label='Exercise 2.1',
    subject='Cambridge IGCSE &amp; O Level Additional Mathematics',
    lecture_qr=None, dyna_qr=None,   # lecture QR is issued after the Exercise 2.1 lecture video; Chapter 2 Dyna code not issued yet
    count_line='Exercise 2.1 · 26 questions · Simultaneous equations: one linear and one non-linear · Goes with Chapter 2 of your Additional Mathematics Coursebook',
)

KNOW = [
    f'<b>Substitution:</b> make {x} or {y} the subject of the linear equation, then put it into the other one.',
    f'<b>Solving a quadratic:</b> rearrange to = 0, then factorise, complete the square or use the formula.',
    f'<b>Pairs:</b> each {x} has its own {y}. Find it from the linear equation and write ({x}, {y}).',
    f'<b>Length and midpoint:</b> AB<sup>2</sup> = (change in {x})<sup>2</sup> + (change in {y})<sup>2</sup>. Midpoint: the mean of A and B.',
]

# Main STCA concept of each of the 17 question blocks (STCA Engg/Med Mathematics: Topic 3 Ch 1 Quadratic Equations;
# Topic 5 Ch 1 Rectangular Co-ordinate System; Topic 5 Ch 2 Straight Lines; Topic 5 Ch 4 Circles)
BARS = [
    ('Reducible to a Quadratic', 'substitute, then solve a quadratic', 10, '#007ea2', 'Q 1 to 19'),
    ('Section Formula', 'midpoint and ratio', 3, '#05ccab', 'Q 23, 25, 26'),
    ('Formation of a Quadratic', 'from a word problem', 2, '#05ccab', 'Q 20, 21'),
    ('Distance Between Points', 'the length AB', 2, '#05ccab', 'Q 22, 24'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 17 question blocks'
ALSO = ['Intersection of a Circle with a Line · Q 3, 9, 10, 14, 19, 24', 'Rectangular Hyperbola xy = k · Q 4, 7, 11, 18',
        'Perpendicular Lines · Q 26', 'Surds · Q 10, 22, 24']

ROUTINE = [('PICK', f'Pick the linear equation. Make {x} or {y} the subject.'),
           ('SUBSTITUTE', 'Put it into the other equation. Expand every bracket.'),
           ('SOLVE', 'Rearrange to = 0 and solve the quadratic.'),
           ('PAIR', 'Find each partner from the linear equation. Check both.')]
WATCH_SUB = f'Every answer is a pair ({x}, {y}).'
WATCH = [
    ('Q 3, 12, 14, 19', 'Find each partner from the <b>linear</b> equation.', f'{Y2} = 9 gives {y} = 3 or −3; the line keeps only one.'),
    ('Q 5', 'Do <b>not</b> divide by an unknown: it may be 0.', f'{X2} = 5{x}: factorise, {x}({x} − 5) = 0, and keep {x} = 0.'),
    ('Q 8, 9, 16, 19', 'Square the <b>whole</b> bracket.', f'({y} + 3)<sup>2</sup> = {Y2} + 6{y} + 9, not {Y2} + 9.'),
    ('Q 18', 'Expand first, then look for a part you already know.', f'If {XY} = 5, then {XY} + 3{x} becomes 5 + 3{x}.'),
    ('Q 21', f'A square of side {x} has perimeter <b>4{x}</b> and area {X2}.', 'A side length must be positive.'),
    ('Q 22 to 26', 'Find <b>both</b> points A and B first.', f'In Q 25, A is the point below the {x}-axis.'),
]
TRYONE = dict(
    q=f'<b>Solve the simultaneous equations</b>&nbsp;&nbsp;{y} = {X2}&nbsp;&nbsp;and&nbsp;&nbsp;{y} = {x} + 2.',
    opts=[], write=f'Solutions ({x}, {y}):',
    hints=[('Echo', f'Say it in your own words: “where does the line {y} = {x} + 2 cross the curve {y} = {X2}?”'),
           ('Slicer', f'Both equations give {y}. Set {X2} = {x} + 2, then rearrange to = 0 and factorise.'),
           ('Vault', f'[W]Recall that each {x} has its own partner: find each {y} from {y} = {x} + 2.')],
    turn=f'Write your two answers as pairs ({x}, {y}). Check one pair in both equations.',
)
BEFORE = 'Read Section 2.1 of the coursebook: the graph of y = x + 1 and y = x² − 5 and Worked example 1. Revise factorising quadratics.'
AHEAD = 'Q 22 to 26 ask about the points where a line meets a curve: their length, midpoint and more. Find both points first.'

SK = {
    'Bridge': 'connect to everyday life', 'Starter': 'decide how to begin', 'Slicer': 'break it into small parts',
    'Echo': 'say it in your own words', 'Vault': 'pick what you already know', 'Roots': 'ask why it works',
    'Translator': 'turn words into numbers, pictures or steps'}
SQ = {
    'Bridge': 'What does this remind me of from my everyday life?', 'Starter': 'Where do I begin? Which clue is the easiest to use first?',
    'Slicer': 'Can I break this into small steps and solve one step at a time?', 'Echo': 'Can I say this question again in my own words?',
    'Vault': 'What do I already know that can help me here?', 'Roots': 'Why does this work? What is the rule hiding behind it?',
    'Translator': 'Can I turn the words into numbers, a drawing or a list of steps?'}

def pq(n1, s1, n2, s2, **kw):
    """A block of two coursebook questions (Q n1 and Q n2) from the shared instruction."""
    return dict(n=n1, label=f'Q {n1}–{n2}', badge=f'{n1}–{n2}', text=S1 if n1 == 1 else S1C, part_label=SOL,
                parts=[(str(n1), s1), (str(n2), s2)], **kw)

Q = [
 pq(1, pair(f'{y} = {X2}', f'{y} = {x} + 6'), 2, pair(f'{y} = {x} − 6', f'{X2} + {XY} = 8'),
    dyna=[('Starter', f'In Q 1, both equations begin “{y} =”. Begin by setting {X2} equal to {x} + 6.'),
          ('Translator', f'In Q 2, replace every {y} in {X2} + {XY} = 8 with ({x} − 6). Keep the bracket, then expand.')],
    turn=f'Solve each quadratic, then write each answer as a pair ({x}, {y}).'),
 pq(3, pair(f'{y} = {x} − 1', f'{X2} + {Y2} = 25'), 4, pair(f'{XY} = 4', f'{y} = 2{x} + 2'),
    dyna=[('Bridge', 'Q 3 is a straight road crossing a round running track (a circle of radius 5). A road can cross a track in two places, so expect two pairs.'),
          ('Vault', f'[W]Recall where the partners come from: find each {y} from the linear equation ({y} = {x} − 1 in Q 3), not from the circle.')],
    turn='Substitute, solve, and pair each value with its partner.'),
 pq(5, pair(f'{X2} − {XY} = 0', f'{x} + {y} = 1'), 6, pair(f'3{y} = 4{x} − 5', f'{X2} + 3{XY} = 10'),
    dyna=[('Roots', f'[W]In Q 5, ask why dividing {X2} − {XY} = 0 by {x} is risky: what if {x} is 0? Factorise out {x} and look at both cases.'),
          ('Starter', f'In Q 6, notice that 3{XY} is {x} × 3{y}, and 3{y} = 4{x} − 5. Begin by replacing 3{y} with (4{x} − 5).')],
    turn=f'Solve, then give every answer as a pair ({x}, {y}).'),
 pq(7, pair(f'2{x} + {y} = 7', f'{XY} = 6'), 8, pair(f'{x} − {y} = 2', f'2{X2} − 3{Y2} = 15'),
    dyna=[('Slicer', f'Step 1: make {y} the subject in Q 7 and {x} the subject in Q 8. Step 2: substitute. Step 3: rearrange to = 0.'),
          ('Echo', f'[W]Say the Q 8 substitution aloud: “{x} is {y} + 2, so {X2} is ({y} + 2) times ({y} + 2).” Multiply it out fully.')],
    turn='Solve both quadratics and pair the answers.'),
 pq(9, pair(f'{x} + 2{y} = 7', f'{X2} + {Y2} = 10'), 10, pair(f'{y} = 2{x}', f'{X2} + {Y2} = 3'),
    flag='Q 10 has answers that are not whole numbers. Give them as exact surds or to 3 significant figures.',
    dyna=[('Translator', f'[W]In Q 9, write {x} = 7 − 2{y}. Then {X2} = (7 − 2{y})<sup>2</sup>: expand it into three terms.'),
          ('Vault', f'In Q 10, recall that {X2} = a positive number has two square roots, one positive and one negative.')],
    turn='Solve each one and pair every value with its partner.'),
 pq(11, pair(f'{XY} = 2', f'{x} + {y} = 3'), 12, pair(f'{Y2} = 4{x}', f'2{x} + {y} = 4'),
    dyna=[('Bridge', 'Q 11 is a number puzzle: two numbers that add to 3 and multiply to 2. You may spot them, but show the algebra.'),
          ('Roots', f'[W]In Q 12, ask why keeping {y} is easier: 4{x} = 2(2{x}) = 2(4 − {y}). Then find each {x} from the line, not from {Y2} = 4{x}.')],
    turn=f'Solve both and write the pairs ({x}, {y}).'),
 pq(13, pair(f'{x} + 3{y} = 0', f'2{X2} + 3{y} = 1'), 14, pair(f'{x} + {y} = 4', f'{X2} + {Y2} = 10'),
    dyna=[('Echo', f'Say Q 13 in your own words: “{x} is −3 times {y}.” Then 2{X2} = 2(−3{y})<sup>2</sup>. Square the −3 as well.'),
          ('Starter', f'[W]In Q 14, begin with {y} = 4 − {x}. After solving, find each {y} from the line, not from the circle.')],
    turn='Solve and pair the answers. Check one pair in both equations.'),
 pq(15, pair(f'{y} = 3{x}', f'2{Y2} − {XY} = 15'), 16, pair(f'{x} − 2{y} = 1', f'4{Y2} − 3{X2} = 1'),
    dyna=[('Vault', f'In Q 15, recall that {y} = 3{x} means {Y2} = 9{X2}. Substitute and collect the {X2} terms.'),
          ('Slicer', f'[W]Q 16 in steps: {x} = 1 + 2{y}; square the whole bracket; then collect like terms. Watch the signs after the minus.')],
    turn='Solve both and give the pairs.'),
 pq(17, pair(f'3 + {x} + {XY} = 0', f'2{x} + 5{y} = 8'), 18, pair(f'{XY} = 12', f'({x} − 1)({y} + 2) = 15'),
    dyna=[('Translator', f'Q 17: write {y} = (8 − 2{x}) ÷ 5, substitute, then multiply every term by 5 to clear the fraction.'),
          ('Roots', f'[W]Q 18: expand ({x} − 1)({y} + 2) first. Ask why that helps: you already know the value of one of its terms.')],
    turn='Solve both and write each answer as a pair.'),
 dict(n=19, text=f'Calculate the coordinates of the points where the line {y} = 1 − 2{x} cuts the curve {X2} + {Y2} = 2.', write=f'Points ({x}, {y}):',
      dyna=[('Echo', 'Say it simply: “where do the line and the curve meet?” That means solving the two equations together, as in Q 1 to 18.'),
            ('Vault', f'[W]Recall: (1 − 2{x})<sup>2</sup> has three terms. Then find each {y} from {y} = 1 − 2{x}.')],
      turn='Write both points as coordinates.'),
 dict(n=20, text=f'The sum of two numbers {x} and {y} is 11.<br>The product of the two numbers is 21.25.', cols=1,
      parts=[('a', f'Write down two equations in {x} and {y}.', 'Equations:'), ('b', f'Solve your equations to find the possible values of {x} and {y}.', SOL)],
      dyna=[('Translator', 'Turn the words into symbols: “sum” means add, “product” means multiply. One equation for each sentence.'),
            ('Bridge', 'Picture a garden whose length and width add to 11 m and whose area is 21.25 m². Its length and width are your two numbers.')],
      turn='Write the two equations, then solve them as in Q 11. Decimals are fine here.'),
 dict(n=21, text='The sum of the areas of two squares is 818 cm<sup>2</sup>.<br>The sum of the perimeters is 160 cm.<br>Find the lengths of the sides of the squares.',
      write='Sides:',
      dyna=[('Slicer', f'Break it up: call the sides {x} cm and {y} cm. Write one equation for the areas and one for the perimeters, then simplify the second.'),
            ('Bridge', f'[W]Think of two square floor tiles. A tile of side {x} has a border 4{x} long and covers {X2}. A side length must be positive.')],
      turn='Solve, then check both facts: the areas and the perimeters.'),
 dict(n=22, text=f'The line {y} = 2 − 2{x} cuts the curve 3{X2} − {Y2} = 3 at the points A and B.<br>Find the length of the line AB.', write='AB =',
      flag='Finding a length uses the distance rule from IGCSE Mathematics (it is also in Chapter 6 of the coursebook).',
      dyna=[('Starter', f'[W]Begin by finding both A and B: substitute into the curve.'),
            ('Vault', f'Recall: AB<sup>2</sup> = (change in {x})<sup>2</sup> + (change in {y})<sup>2</sup>. Simplify the surd.')],
      turn='Find A and B, then the length. Leave it as a surd or give 3 significant figures.'),
 dict(n=23, text=f'The line 2{x} + 5{y} = 1 meets the curve {X2} + 5{XY} − 4{Y2} + 10 = 0 at the points A and B.<br>Find the coordinates of the midpoint of AB.',
      write='Midpoint:',
      flag='The midpoint rule comes from IGCSE Mathematics (it is also in Chapter 6 of the coursebook).',
      dyna=[('Translator', f'From the line, write {x} = (1 − 5{y}) ÷ 2. Substitute, then multiply every term by 4 to clear the fractions.'),
            ('Echo', f'[W]You need both A and B first. Then say what a midpoint is: “halfway”, so take the mean of the {x}-coordinates and of the {y}-coordinates.')],
      turn='Find A and B, then write the midpoint.'),
 dict(n=24, text=f'The line {y} = {x} − 10 intersects the curve {X2} + {Y2} + 4{x} + 6{y} − 40 = 0 at the points A and B. Find the length of the line AB.',
      write='AB =',
      dyna=[('Roots', f'Ask why substitution still works: putting {y} = {x} − 10 into the curve gives a quadratic.'),
            ('Slicer', f'[W]Step 1: find both A and B. Step 2: the changes in {x} and {y}. Step 3: the length rule.')],
      turn='Work through the three steps and write AB.'),
 dict(n=25, text=(f'The straight line {y} = 2{x} − 2 intersects the curve {X2} − {y} = 5 at the points A and B.<br>'
                  f'Given that A lies below the {x}-axis and the point P lies on AB such that AP : PB = 3 : 1, find the coordinates of P.'),
      write='P =',
      flag='Dividing a line in the ratio 3 : 1 is not taught in this section. P is three quarters of the way from A to B.',
      dyna=[('Starter', f'[W]Begin with both A and B. A is the one with a negative {y}-coordinate.'),
            ('Bridge', f'Walk from A to B in 4 equal steps. P is where you stop after 3 steps.')],
      turn='Find A and B, then the coordinates of P.'),
 dict(n=26, text=f'The line {x} − 2{y} = 2 intersects the curve {x} + {Y2} = 10 at two points A and B.<br>Find the equation of the perpendicular bisector of the line AB.',
      write='Equation:',
      flag='This needs the midpoint and perpendicular gradients, from IGCSE Mathematics (also in Chapter 6).',
      dyna=[('Echo', 'Say it in your own words: “a line through the middle of AB, at right angles to AB”.'),
            ('Translator', f'[W]Steps: both A and B; the midpoint; the gradient of AB; the perpendicular gradient; the line.')],
      turn='Follow the steps and write the equation of the line.'),
]
SPOT = None

# Supplementary: none yet. See the docstring: no Cognoo/Dynamind bank chapter for quadratic or simultaneous equations was found.
SUPP = []

PAGES = [
    ('opener1',), ('opener2',),
    ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'), ('questions', [6, 7, 8], False, 'space'),
    ('questions', [9, 10, 11], False, 'space'), ('questions', [12, 13, 14], False, 'space'), ('questions', [15, 16, 17], False, 'spaceqr'),
]
