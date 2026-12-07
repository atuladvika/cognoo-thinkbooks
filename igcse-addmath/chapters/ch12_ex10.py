"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.10 (practical maximum and minimum problems).
Source: Coursebook Chapter 12, Exercise 12.10 (pp. 315-318), read from the scan on 1 Dec 2026. Section 12.10 (pp. 312-314) teaches
practical problems: use the fixed fact to write the quantity in one variable, find the stationary value, reject lengths that make no sense
(Worked Example 20: x = 10 is too big for a 15 cm side), and decide the nature with the second derivative (Worked Examples 20 and 21).
Diagrams redrawn in _class/figs_ch12.py: garden, cuboid (same 2x by x by y cuboid as Ex 12.6 Q 8), sector, window, parab_rect,
hemicyl, cyl_sphere, cone_cyl, cone_sphere. Q 7: the coursebook diagram labels the rectangle EFGH while the text calls it ABCD;
the redrawn diagram uses A, B (on the x-axis), C, D (on the curve) to match the text.
Blocks (13): one per question.
Answers (checked with SymPy and by hand, never printed):
Q1 a y = 8 - x  b i P = 8x - x^2  ii 16 (x = 4)  c i S = 2x^2 - 16x + 64  ii 32 (x = 4)
Q2 a fence x + 2w = 100, A = x(100 - x)/2  b 1250 m^2 when x = 50
Q3 a y = 288/x^2  b A = 4x^2 + 6xy  c stationary value 432 at x = 6 (12 cm by 6 cm by 8 cm); d2A/dx2 = 24 > 0: a MINIMUM (coursebook says maximum)
Q4 a h = V/(4x^2)  b 8x^2 + 10xh = 400  c x = 5 sqrt6 / 3 = sqrt(50/3) ~ 4.08 (V = 1600 sqrt6 / 9 ~ 435)
Q5 a theta = (60 - 2r)/r  b A = r^2 theta / 2  c dA/dr = 30 - 2r, d2A/dr2 = -2  d r = 15  e 225 cm^2, maximum
Q6 a h = (6 - 2r - pi r)/2  b A = 2rh + pi r^2 / 2  c dA/dr = 6 - 4r - pi r, d2A/dr2 = -4 - pi  d r = 6/(4 + pi) ~ 0.840  e 18/(4 + pi) ~ 2.52 m^2, maximum
Q7 a BC = 4 - p^2  b A = 2p(4 - p^2)  c p = 2/sqrt3 = 2 sqrt3 / 3  d A = 32 sqrt3 / 9 ~ 6.16, maximum (d2A/dp2 = -12p < 0)
Q8 a h = 250/r^2  b A = 2 pi r^2 + 2 pi r h  c dA/dr = 4 pi r - 500 pi / r^2, d2A/dr2 = 4 pi + 1000 pi / r^3  d r = 5  e 150 pi ~ 471 cm^2, minimum
Q9 a h = (288 - 3r^2)/(2r)  b V = (2/3) pi r^3 + pi r^2 h  c r = sqrt(288/5) = 12 sqrt10 / 5 (~ 7.59; then h = r)
Q10 a r = (25 - 2x)/pi  b A = x^2 + pi r^2  c x = 50/(pi + 4) ~ 7.00, A = 625/(pi + 4) ~ 87.5 (a minimum)
Q11 a r = sqrt(25 - h^2)  b V = pi r^2 (2h)  c h = 5/sqrt3 = 5 sqrt3 / 3 ~ 2.89  d maximum (V = 500 sqrt3 pi / 9 ~ 302)
Q12 a h = 24 - 2r (similar triangles)  b V = pi r^2 h  c r = 8, V = 512 pi ~ 1610 cm^3 (maximum)
Q13 a r = sqrt(20h - h^2)  b V = (1/3) pi r^2 h  c h = 40/3  d V = 32000 pi / 81 ~ 1241 cm^3, maximum
Question Alerts: Q 3 (part c says "maximum value of A" but the stationary value is a minimum) and Q 9 (the hemisphere's radius is
given as r m and the cylinder's as r cm; take both as r cm).
Supplementary (1 of 225 in "5 Application of Derivative Obj.pdf"; both rules met):
 73885 A (y = 4 - x, x^3 y = 4x^3 - x^4, derivative 12x^2 - 4x^3 = 0 at x = 3: 27) ~ Q 1.
Left out: 49578 (a vessel whose depth gives its length: needs the idea that dV/dx is the cross-section), 49631, 49652 and 49586
(triangles and pyramids with trig), 49571, 49577, 59565, 49655 and 49665 (long or JEE-style geometry, exponentials), 2952 (a cone
round a sphere: harder than the exercise)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *
from glyphs_svg import sym
TH = sym('θ')
V_, A_, P_, S_, r, h, p = '<i>V</i>', '<i>A</i>', '<i>P</i>', '<i>S</i>', '<i>r</i>', '<i>h</i>', '<i>p</i>'
DA = lambda v_: f'd{A_}/d{v_}'

CH = dict(num=12, title=TITLE, first_page=166, exercise='Exercise 12.10', lecture_label='Exercise 12.10', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.10', 13, 'Practical maximum and minimum problems'))
KNOW = [
    f'<b>One letter:</b> use the fixed fact (a sum, perimeter, area or volume) to write the other letter in terms of {x}.',
    f'<b>Stationary value:</b> solve {DA(x)} = 0, then put that {x} back into {A_}.',
    f'<b>Nature:</b> second derivative &lt; 0: maximum; &gt; 0: minimum.',
    f'<b>Formulas:</b> arc {r}{TH}, sector ½{pw(r, 2)}{TH}; cylinder π{pw(r, 2)}{h}; cone {fr("1", "3")}π{pw(r, 2)}{h}.',
]
BARS = [
    ('Volumes and surface areas', 'cuboid, cylinder, cone, sphere', 7, '#007ea2', 'Q 3, 4, 8, 9, 11 to 13'),
    ('Areas and perimeters', 'fence, wire, window, sector', 5, '#05ccab', 'Q 2, 5, 6, 7, 10'),
    ('Maxima and Minima', 'two numbers, a fixed sum', 1, '#05ccab', 'Q 1'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 13 questions'
ALSO = ['Second derivatives · Q 1 to 13', 'Pythagoras, similar triangles · Q 7, 11 to 13', 'Arc length and sector area · Q 5', 'π as a number · Q 6, 8 to 13']
ROUTINE = [('ONE LETTER', 'Use the fixed fact to remove a letter.'), ('DIFFERENTIATE', f'Find {DA(x)} (or d{V_}/d{r}).'),
           ('SOLVE', 'Set it to 0. Keep the root that makes sense.'), ('NATURE', 'Second derivative; then the value.')]
WATCH_SUB = 'One letter first, then the stationary value and its nature.'
WATCH = [
    ('Q 1 to 13', 'Use the fixed fact to remove one letter.', f'A fixed perimeter gives {y} in terms of {x}.'),
    ('Q 3 to 13', 'Check the nature: not every answer is a maximum.', 'Use the sign of the second derivative.'),
    ('Q 1, 2, 5, 6, 8, 10, 12, 13', f'The stationary value is the value of {A_} or {V_}.', f'Put {x} or {r} back into {A_} or {V_}.'),
    ('Q 7, 9, 11, 13', 'Keep only lengths that make sense.', 'A length is positive: reject negative or zero roots.'),
    ('Q 6, 8 to 13', 'π is a number, not a letter to solve for.', '4 + π is about 7.14.'),
]
TRYONE = dict(
    q=f'<b>The product of two positive numbers</b> {x} <b>and</b> {y} <b>is 36. Find the smallest possible value of</b> {x} + {y}.',
    opts=[], write=f'Smallest {x} + {y}:',
    hints=[('Translator', f'[W]Turn the fact into one letter: {y} = 36/{x}, so {x} + {y} = {x} + 36/{x}.'),
           ('Slicer', 'Step 1: differentiate. Step 2: set it to 0, keep the positive root. Step 3: check it is a minimum.'),
           ('Echo', f'Say what is asked: the value of {x} + {y}, not the value of {x}.')],
    turn='Write the smallest value, and check it with the second derivative.',
)
BEFORE = 'Read Section 12.10 of the coursebook: Worked Example 20 (the open box) and Worked Example 21 (the wire shape).'
AHEAD = 'Q 3 and Q 9 carry Question Alerts. Q 12 and 13 are Challenge Questions: draw a side view first.'

def parts(*ps):
    return [(k_, t_, w_) for k_, t_, w_ in ps]
Q = [
 dict(n=1, text=f'The sum of two numbers {x} and {y} is 8.', cols=1,
      parts=parts(('a', f'Express {y} in terms of {x}.', f'{y} ='),
                  ('b', f'<b>i</b>&nbsp;&nbsp;Given that {P_} = {x}{y}, write down an expression for {P_} in terms of {x}.', f'{P_} ='),
                  ('', f'<b>ii</b>&nbsp;&nbsp;Find the maximum value of {P_}.', f'Maximum {P_}:'),
                  ('c', f'<b>i</b>&nbsp;&nbsp;Given that {S_} = {X2} + {pw(y, 2)}, write down an expression for {S_}, in terms of {x}.', f'{S_} ='),
                  ('', f'<b>ii</b>&nbsp;&nbsp;Find the minimum value of {S_}.', f'Minimum {S_}:')),
      dyna=[('Bridge', f'Like sharing 8 sweets between two friends: if one gets {x}, the other gets 8 − {x}.'),
            ('Echo', f'[W]Say what “the maximum value of {P_}” asks for: the value of {P_}, not the value of {x}.')],
      turn='Write y, P and S, then the maximum of P and the minimum of S.'),
 dict(n=2, text=f'The diagram shows a rectangular garden with a fence on three of its sides and a wall on its fourth side. The total length of the fence is 100 m and the area enclosed is {A_} m<sup>2</sup>.',
      cols=1, fig=[('garden', 130)],
      parts=parts(('a', f'Show that {A_} = {fr("1", "2")}{x}(100 − {x}).', 'Working:'),
                  ('b', f'Find the maximum area of the garden enclosed and the value of {x} for which this occurs.', f'Area, {x}:')),
      dyna=[('Translator', f'[W]Turn the picture into one equation: the fence is {x} + 2 × (the other side) = 100.'),
            ('Starter', f'Begin part b by expanding {A_}, then differentiate.')],
      turn='Show A, then write the maximum area and x.'),
 dict(n=3, text=f'The volume of the solid cuboid is 576 cm<sup>3</sup> and the surface area is {A_} cm<sup>2</sup>.', cols=1, fig=[('cuboid', 150)],
      parts=parts(('a', f'Express {y} in terms of {x}.', f'{y} ='),
                  ('b', f'Show that {A_} = 4{X2} + {fr("1728", x)}.', 'Working:'),
                  ('c', f'Find the maximum value of {A_} and state the dimensions of the cuboid for which this occurs.', 'Value, dimensions:')),
      flag=f'Part c says “maximum value of {A_}”. Find the stationary value, then check its nature with the second derivative before you name it.',
      dyna=[('Vault', f'[W]Recall the volume, 2{x} × {x} × {y}, and the surface: three pairs of faces.'),
            ('Roots', '[W]Ask what the second derivative says about this stationary value. Trust the sign, not the word in the question.')],
      turn='Write y, show A, then the stationary value of A, its nature and the dimensions.'),
 dict(n=4, text=f'A cuboid has a total surface area of 400 cm<sup>2</sup> and a volume of {V_} cm<sup>3</sup>.<br>The dimensions of the cuboid are 4{x} cm by {x} cm by {h} cm.', cols=1,
      parts=parts(('a', f'Express {h} in terms of {V_} and {x}.', f'{h} ='),
                  ('b', f'Show that {V_} = 160{x} − {fr("16", "5")}{X3}.', 'Working:'),
                  ('c', f'Find the value of {x} when {V_} is a maximum.', f'{x} =')),
      dyna=[('Slicer', f'[W]Step 1: {h} from the volume. Step 2: put that {h} into the surface area, 400. Step 3: tidy it into {V_}.'),
            ('Starter', f'Begin part c with d{V_}/d{x} = 0. Keep the positive root.')],
      turn='Write h, show V, then the value of x.'),
 dict(n=5, text=f'A piece of wire, of length 60 cm, is bent to form a sector of a circle with radius {r} cm and sector angle {TH} radians. The total area enclosed by the shape is {A_} cm<sup>2</sup>.',
      cols=1, fig=[('sector', 95)],
      parts=parts(('a', f'Express {TH} in terms of {r}.', f'{TH} ='),
                  ('b', f'Show that {A_} = 30{r} − {pw(r, 2)}.', 'Working:'),
                  ('c', f'Find {fr(f"d{A_}", f"d{r}")} and {fr(f"d<sup>2</sup>{A_}", f"d{r}<sup>2</sup>")}.', 'Derivatives:'),
                  ('d', f'Find the value for {r} for which there is a stationary value of {A_}.', f'{r} ='),
                  ('e', 'Determine the magnitude and nature of this stationary value.', 'Value, nature:')),
      dyna=[('Vault', f'Recall the wire: two radii and an arc, 2{r} + {r}{TH} = 60. The area is ½{pw(r, 2)}{TH}.'),
            ('Echo', f'[W]Say what “magnitude” means here: the size of the area {A_}, not the value of {r}.')],
      turn=f'Write {TH}, show A, then the derivatives, r, and the value with its nature.'),
 dict(n=6, text=f'The diagram shows a window made from a rectangle with base 2{r} m and height {h} m and a semicircle of radius {r} m. The perimeter of the window is 6 m and the surface area is {A_} m<sup>2</sup>.',
      cols=1, fig=[('window', 95)],
      parts=parts(('a', f'Express {h} in terms of {r}.', f'{h} ='),
                  ('b', f'Show that {A_} = 6{r} − 2{pw(r, 2)} − {fr("1", "2")}π{pw(r, 2)}.', 'Working:'),
                  ('c', f'Find {fr(f"d{A_}", f"d{r}")} and {fr(f"d<sup>2</sup>{A_}", f"d{r}<sup>2</sup>")}.', 'Derivatives:'),
                  ('d', f'Find the value for {r} for which there is a stationary value of {A_}.', f'{r} ='),
                  ('e', 'Determine the magnitude and nature of this stationary value.', 'Value, nature:')),
      dyna=[('Translator', f'Turn the picture into the perimeter: the base, two sides and the curved top (half of 2π{r}). The line inside does not count.'),
            ('Roots', '[W]Ask why π stays in the answer: it is just a number, so collect the r terms and divide.')],
      turn='Write h, show A, then the derivatives, r, and the value with its nature.'),
 dict(n=7, text=f'<i>ABCD</i> is a rectangle with base length 2{p} units, and area {A_} units<sup>2</sup>.<br>The points <i>A</i> and <i>B</i> lie on the {x}-axis and the points <i>C</i> and <i>D</i> lie on the curve {y} = 4 − {X2}.',
      cols=1, fig=[('parab_rect', 150)],
      parts=parts(('a', f'Express <i>BC</i> in terms of {p}.', '<i>BC</i> ='),
                  ('b', f'Show that {A_} = 2{p}(4 − {pw(p, 2)}).', 'Working:'),
                  ('c', f'Find the value of {p} for which {A_} has a stationary value.', f'{p} ='),
                  ('d', 'Find this stationary value and determine its nature.', 'Value, nature:')),
      dyna=[('Starter', f'Begin with point <i>B</i>: it is ({p}, 0), so <i>C</i> is right above it, on the curve.'),
            ('Slicer', f'[W]Step 1: d{A_}/d{p} = 0. Step 2: keep the positive {p}. Step 3: put it into {A_}. Step 4: the sign of the second derivative.')],
      turn='Write BC, show A, then p, the value and its nature.'),
 dict(n=8, text=f'A solid cylinder has radius {r} cm and height {h} cm.<br>The volume of this cylinder is 250π cm<sup>3</sup> and the surface area is {A_} cm<sup>2</sup>.', cols=1,
      parts=parts(('a', f'Express {h} in terms of {r}.', f'{h} ='),
                  ('b', f'Show that {A_} = 2π{pw(r, 2)} + {fr("500π", r)}.', 'Working:'),
                  ('c', f'Find {fr(f"d{A_}", f"d{r}")} and {fr(f"d<sup>2</sup>{A_}", f"d{r}<sup>2</sup>")}.', 'Derivatives:'),
                  ('d', f'Find the value for {r} for which there is a stationary value of {A_}.', f'{r} ='),
                  ('e', 'Determine the magnitude and nature of this stationary value.', 'Value, nature:')),
      dyna=[('Vault', f'Recall the solid cylinder: volume π{pw(r, 2)}{h}; surface two circles and the curved side, 2π{pw(r, 2)} + 2π{r}{h}.'),
            ('Echo', f'[W]Say the nature in words after you find the sign: “the surface area is smallest here” or “largest here”.')],
      turn='Write h, show A, then the derivatives, r, and the value with its nature.'),
 dict(n=9, text=f'The diagram shows a solid formed by joining a hemisphere of radius {r} m to a cylinder of radius {r} cm and height {h} cm. The surface area of the solid is 288π cm<sup>2</sup> and the volume is {V_} cm<sup>3</sup>.',
      cols=1, fig=[('hemicyl', 80)],
      parts=parts(('a', f'Express {h} in terms of {r}.', f'{h} ='),
                  ('b', f'Show that {V_} = 144π{r} − {fr("5", "6")}π{pw(r, 3)}.', 'Working:'),
                  ('c', f'Find the exact value of {r} such that {V_} is a maximum.', f'{r} =')),
      flag=f'The radius of the hemisphere is printed as {r} m but the cylinder’s as {r} cm. Take both radii as {r} cm.',
      dyna=[('Slicer', f'Slice the surface into three pieces: the curved hemisphere (2π{pw(r, 2)}), the curved side of the cylinder and the flat base.'),
            ('Translator', f'[W]Turn “exact” into a surd: leave the square root in your answer and keep only the positive root.')],
      turn='Write h, show V, then the exact value of r.'),
 dict(n=10, text=f'A piece of wire, of length 50 cm, is cut into two pieces.<br>One piece is bent to make a square of side {x} cm and the other is bent to make a circle of radius {r} cm. The total area enclosed by the two shapes is {A_} cm<sup>2</sup>.', cols=1,
      parts=parts(('a', f'Express {r} in terms of {x}.', f'{r} ='),
                  ('b', f'Show that {A_} = {fr(f"(π + 4){X2} − 100{x} + 625", "π")}.', 'Working:'),
                  ('c', f'Find the stationary value of {A_} and the value of {x} for which this occurs. Give your answers correct to 3 sf.', f'{A_}, {x}:')),
      dyna=[('Bridge', 'Like cutting one ribbon for two gift shapes: what the square uses, the circle cannot.'),
            ('Roots', f'[W]Ask why π + 4 is not a problem: it is just a number, about 7.14. Solve for {x} as usual.')],
      turn='Write r, show A, then A and x to 3 sf.'),
 dict(n=11, text=f'The diagram shows a solid cylinder of radius {r} cm and height 2{h} cm cut from a solid sphere of radius 5 cm. The volume of the cylinder is {V_} cm<sup>3</sup>.',
      cols=1, fig=[('cyl_sphere', 100)],
      parts=parts(('a', f'Express {r} in terms of {h}.', f'{r} ='),
                  ('b', f'Show that {V_} = 2π{h}(25 − {pw(h, 2)}).', 'Working:'),
                  ('c', f'Find the value for {h} for which there is a stationary value of {V_}.', f'{h} ='),
                  ('d', 'Determine the nature of this stationary value.', 'Nature:')),
      dyna=[('Translator', f'Turn the picture into a right-angled triangle: the radius 5 is the long side; {r} and {h} are the other two.'),
            ('Starter', f'[W]Begin part c with d{V_}/d{h} = 0. A height is positive: keep the positive root.')],
      turn='Write r, show V, then h and the nature.'),
 dict(n=12, text=f'<b>CHALLENGE QUESTION</b><br>The diagram shows a hollow cone with base radius 12 cm and height 24 cm.<br>A solid cylinder stands on the base of the cone and the upper edge touches the inside of the cone. The cylinder has base radius {r} cm, height {h} cm and volume {V_} cm<sup>3</sup>.',
      cols=1, fig=[('cone_cyl', 110)],
      parts=parts(('a', f'Express {h} in terms of {r}.', f'{h} ='),
                  ('b', f'Show that {V_} = 2π{pw(r, 2)}(12 − {r}).', 'Working:'),
                  ('c', 'Find the volume of the largest cylinder which can stand inside the cone.', f'{V_} =')),
      dyna=[('Bridge', 'Like fitting the biggest tin under a funnel: too wide and it is short, too narrow and it holds little.'),
            ('Slicer', f'[W]Slice a side view: two similar triangles. The small one above the cylinder has height 24 − {h} and half-width {r}.')],
      turn='Write h, show V, then the largest volume.'),
 dict(n=13, text=f'<b>CHALLENGE QUESTION</b><br>The diagram shows a right circular cone of base radius {r} cm and height {h} cm cut from a solid sphere of radius 10 cm. The volume of the cone is {V_} cm<sup>3</sup>.',
      cols=1, fig=[('cone_sphere', 100)],
      parts=parts(('a', f'Express {r} in terms of {h}.', f'{r} ='),
                  ('b', f'Show that {V_} = {fr("1", "3")}π{pw(h, 2)}(20 − {h})', 'Working:'),
                  ('c', f'Find the value for {h} for which there is a stationary value of {V_}.', f'{h} ='),
                  ('d', 'Determine the magnitude and nature of this stationary value.', 'Value, nature:')),
      dyna=[('Translator', f'[W]Turn the picture into a right-angled triangle from the centre of the sphere: sides {r} and {h} − 10, long side 10.'),
            ('Vault', f'Recall the cone: {V_} = {fr("1", "3")}π{pw(r, 2)}{h}. Then use your {pw(r, 2)} from part a.')],
      turn='Write r, show V, then h, the value and its nature.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='73885', text='If x + y = 4 and x ≥ 0, y ≥ 0, find the maximum value of x<sup>3</sup>y.',
      opts=['27', '18', '9', '3'], raw=True,
      hint=[('Translator', 'Turn x + y = 4 into y = 4 − x, as in coursebook Q 1. Then x<sup>3</sup>y is in terms of x only.'),
            ('Vault', 'Recall: set the derivative to 0, keep the x between 0 and 4, and put it back in.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space')] + [('questions', [k], False, 'space') for k in range(2, 13)] + \
        [('questions', [13], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
