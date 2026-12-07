"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.7 (rates of change).
Source: Coursebook Chapter 12, Exercise 12.7 (pp. 303-304), read from the scan on 1 Dec 2026. Section 12.7 (pp. 300-302) teaches
dy/dt as a rate of change, connected rates through the chain rule dy/dt = dy/dx x dx/dt, and worked examples with shapes
(lengths, areas and volumes changing with time). The Q 13 cone and Q 14 bowl are redrawn (assets/ch12/cone.png, bowl.png).
Blocks (14): Q 1 to Q 12 one block each; Q 13 a–b; Q 14 a–b.
Answers (checked with SymPy and by hand, never printed):
Q1 0.15 units/s   Q2 0.125   Q3 -4   Q4 dx/dt = -0.25   Q5 0.5   Q6 (x = 4) 1/150   Q7 (y = -8) -0.02
Q8 1/40 = 0.025 cm/s   Q9 (x = 8) 1/96 cm/s   Q10 (r = 9) 324 cm^3/s   Q11 1/480 cm/s   Q12 12 pi cm^3/s
Q13 a 4/(5 pi)  b 1/(5 pi) cm/s   Q14 a 1/7  b 1/12 cm/s
Supplementary (1 of 225 in "5 Application of Derivative Obj.pdf"; both rules met):
 59557 C (A = (sqrt3/4) s^2, dA/dt = (sqrt3/2) s ds/dt = 10 sqrt3) ~ Q 8 (area of a square changing with its side).
Left out: 49584, 49579, 49642 and 49562 (cones, spheres and a parabola with similar triangles: harder than the exercise), 49581
(a shadow on a fence, needs trig) and the rest of the rates questions (Rolle's theorem, differential equations)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *
V_, A_, r, h = '<i>V</i>', '<i>A</i>', '<i>r</i>', '<i>h</i>'
DT = lambda q_: f'd{q_}/d{t}'
CMS = lambda pw_: f'cm<sup>{pw_}</sup>s<sup>−1</sup>' if pw_ else 'cm s<sup>−1</sup>'

CH = dict(num=12, title=TITLE, first_page=138, exercise='Exercise 12.7', lecture_label='Exercise 12.7', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.7', 14, 'Rates of change'))
KNOW = [
    f'<b>A rate:</b> how fast something changes with time {t}: {DT(y)}, {DT(V_)}, …',
    f'<b>Chain rule:</b> {DT(y)} = {DD} × {DT(x)}.',
    f'<b>Backwards:</b> to find {DT(x)}, divide: {DT(x)} = {DT(y)} ÷ {DD}.',
    f'<b>The moment:</b> given {y}, {A_} or {V_}, find {x} or {r} at that moment first.',
]
BARS = [
    ('Rate Measure', 'connected rates of change', 7, '#007ea2', 'Q 1 to 7'),
    ('Volume and area', 'shapes that grow with time', 7, '#05ccab', 'Q 8 to 14'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 14 question blocks'
ALSO = ['Chain, product and quotient rules · Q 2 to 7', 'Volume of a sphere and a cone · Q 10, 12', 'π · Q 10, 12, 13, 14']
ROUTINE = [('LINK', f'Write {DT(y)} = {DD} × {DT(x)}.'),
           ('DIFFERENTIATE', f'Find {DD} (or d{V_}/d{r}, d{V_}/d{h}).'),
           ('MOMENT', f'Find {x} (or {r}, {h}) at that moment.'),
           ('SOLVE', 'Put in the numbers; multiply or divide.')]
WATCH_SUB = 'Link the rates with the chain rule.'
WATCH = [
    ('Q 1 to 14', f'Link the rates: {DT(y)} = {DD} × {DT(x)}.', 'Write the link before you put in numbers.'),
    ('Q 4, 8, 9, 11, 13, 14', f'To find {DT(x)}, divide by {DD}.', f'{DT(x)} = {DT(y)} ÷ {DD}.'),
    ('Q 6, 8, 9, 10', f'Given {y}, {A_} or {V_}: find {x} or {r} first.', f'A cube with {V_} = 27 has {x} = 3.'),
    ('Q 2, 7', 'Rewrite roots and fractions first.', f'In Q 7, make {y} the subject.'),
    ('Q 3, 4, 7', 'A negative rate means a decrease.', f'{DT(y)} = −4: {y} is falling.'),
    ('Q 10, 12, 13, 14', 'Keep π exact unless you are asked for a decimal.', '12π, not 37.7.'),
]
TRYONE = dict(
    q=f'<b>Variables {x} and {y} are connected by</b>&nbsp;&nbsp;{y} = {X3} − 2{x}.&nbsp;&nbsp;<b>Given that {x} increases at a rate of 0.3 units per second, find the rate of change of {y} when {x} = 2.</b>',
    opts=[], write=f'{DT(y)} =',
    hints=[('Echo', 'Say it in your own words: “x is growing; how fast is y growing at the moment x is 2?”'),
           ('Translator', f'[W]Turn the words into the link: {DT(y)} = {DD} × {DT(x)}, with {DT(x)} = 0.3.'),
           ('Slicer', f'Two steps: {DD} at {x} = 2; then multiply by 0.3.')],
    turn='Write the rate of change of y, with units.',
)
BEFORE = 'Read Section 12.7 of the coursebook: rates of change, connected rates and the worked examples with shapes.'
AHEAD = f'Q 4, 8, 9, 11, 13 and 14 work backwards: you know the rate of the area or volume and want the rate of the length.'

VAR = f'Variables {x} and {y} are connected by the equation'
GX = lambda rate_, at_: f'Given that {x} increases at a rate of {rate_} units per second, find the rate of change of {y} when {at_}.'
Q = [
 q(1, f'{VAR} {y} = {X2} − 5{x}.<br>{GX("0.05", f"{x} = 4")}', f'{DT(y)} =',
   [('Vault', f'[W]Recall the link: {DT(y)} = {DD} × {DT(x)}.'), ('Slicer', f'Step 1: {DD}. Step 2: at {x} = 4. Step 3: × 0.05.')],
   'Write the rate of change of y.'),
 q(2, f'{VAR} {y} = {x} + {rt(f"{x} − 5")}.<br>{GX("0.1", f"{x} = 9")}', f'{DT(y)} =',
   [('Translator', f'[W]Rewrite the root as ({x} − 5)<sup>½</sup>, then use the chain rule.'), ('Echo', f'Say what “a rate of 0.1 units per second” is: {DT(x)} = 0.1.')],
   'Write the rate of change of y.'),
 q(3, f'{VAR} {y} = ({x} − 3)({x} + 5)<sup>3</sup>.<br>{GX("0.2", f"{x} = −4")}', f'{DT(y)} =',
   [('Starter', f'Begin with the product rule. At {x} = −4 the brackets are −7 and 1: the arithmetic is easy.'),
    ('Roots', '[W]Ask what a negative answer means: y is decreasing at that moment.')],
   'Write the rate of change of y.'),
 q(4, f'{VAR} {y} = {fr("5", f"2{x} − 1")}.<br>Given that {y} increases at a rate of 0.1 units per second, find the rate of change of {x} when {x} = −2.', f'{DT(x)} =',
   [('Echo', f'[W]Say what is given and what is wanted: you know {DT(y)}; you want {DT(x)}. So divide by {DD}.'),
    ('Vault', f'Recall: 5/(2{x} − 1) = 5(2{x} − 1)<sup>−1</sup>.')],
   'Write the rate of change of x.'),
 q(5, f'{VAR} {y} = {fr(f"2{x}", f"{X2} + 3")}.<br>Given that {x} increases at a rate of 2 units per second, find the rate of increase of {y} when {x} = 1.', f'{DT(y)} =',
   [('Bridge', f'Like a car: {DT(x)} is the speed along the road, {DD} is how steep the road is. Together they give how fast you climb.'),
    ('Starter', f'[W]Begin with the quotient rule for {DD}, then link the rates.')],
   'Write the rate of increase of y.'),
 q(6, f'{VAR} {y} = {fr(f"2{x} − 5", f"{x} − 1")}.<br>{GX("0.02", f"{y} = 1")}', f'{DT(y)} =',
   [('Roots', f'[W]Ask which value of {x} goes with {y} = 1: solve (2{x} − 5)/({x} − 1) = 1 first.'),
    ('Translator', f'Then turn the link into numbers: {DT(y)} = {DD} at that {x}, × 0.02.')],
   'Write the rate of change of y.'),
 q(7, f'{VAR} {fr("1", y)} = {fr("1", "8")} − {fr("2", x)}.<br>{GX("0.01", f"{x} = 8")}', f'{DT(y)} =',
   [('Slicer', f'[W]Step 1: make {y} the subject: {y} = 8{x}/({x} − 16). Step 2: {DD}. Step 3: at {x} = 8, × 0.01.'),
    ('Echo', f'Say what {y} is when {x} = 8 before you start: it helps you check your answer’s sign.')],
   'Write the rate of change of y.'),
 q(8, f'A square has sides of length {x} cm and area {A_} cm<sup>2</sup>.<br>The area is increasing at a constant rate of 0.2 {CMS(2)}.<br>Find the rate of increase of {x} when {A_} = 16.', f'{DT(x)} =',
   [('Bridge', 'A square patch of paint spreading: the area grows steadily, but how fast does each side grow?'),
    ('Starter', f'[W]Begin with the side at that moment: {A_} = 16 gives {x}. Then {DT(x)} = {DT(A_)} ÷ d{A_}/d{x}.')],
   'Write the rate of increase of x, with units.'),
 q(9, f'A cube has sides of length {x} cm and volume {V_} cm<sup>3</sup>.<br>The volume is increasing at a rate of 2 {CMS(3)}.<br>Find the rate of increase of {x} when {V_} = 512.', f'{DT(x)} =',
   [('Vault', f'[W]Recall: {V_} = {X3}. Find {x} when {V_} = 512 first.'), ('Translator', f'Write the link backwards: {DT(x)} = {DT(V_)} ÷ d{V_}/d{x}.')],
   'Write the rate of increase of x.'),
 q(10, f'A sphere has radius {r} cm and volume {V_} cm<sup>3</sup>.<br>The radius is increasing at a rate of {fr("1", "π")} {CMS(None)}.<br>Find the rate of increase of the volume when {V_} = 972π.', f'{DT(V_)} =',
   [('Echo', f'[W]Say the steps: “find {r} from {V_} = 972π; then {DT(V_)} = d{V_}/d{r} × {DT(r)}.”'),
    ('Vault', f'Recall the sphere: {V_} = (4/3)π{r}<sup>3</sup>, so d{V_}/d{r} = 4π{r}<sup>2</sup>.')],
   'Write the rate of increase of the volume.'),
 q(11, f'A solid metal cuboid has dimensions {x} cm by {x} cm by 5{x} cm.<br>The cuboid is heated and the volume increases at a rate of 0.5 {CMS(3)}.<br>Find the rate of increase of {x} when {x} = 4.', f'{DT(x)} =',
   [('Translator', f'[W]Turn the dimensions into a volume: {V_} = {x} × {x} × 5{x}. Then divide {DT(V_)} by d{V_}/d{x}.'),
    ('Roots', 'Ask why the rate of x is so small: a small growth in x makes a big growth in the volume.')],
   'Write the rate of increase of x.'),
 q(12, f'A cone has base radius {r} cm and a fixed height 18 cm.<br>The radius of the base is increasing at a rate of 0.1 {CMS(None)}.<br>Find the rate of change of the volume when {r} = 10.', f'{DT(V_)} =',
   [('Starter', f'Begin with the cone’s volume: {V_} = (1/3)π{r}<sup>2</sup>{h}, with {h} = 18 fixed, so {V_} = 6π{r}<sup>2</sup>.'),
    ('Slicer', f'[W]Step 1: d{V_}/d{r}. Step 2: at {r} = 10. Step 3: × 0.1. Keep π in your answer.')],
   'Write the rate of change of the volume.'),
 dict(n=13, text=(f'Water is poured into the conical container at a rate of 5 {CMS(3)}.<br>After {t} seconds, the volume of water in the container, {V_} cm<sup>3</sup>, is given by '
                  f'{V_} = {fr("1", "12")}π{h}<sup>3</sup>, where {h} cm is the height of the water in the container.'), cols=1, fig=[('cone', 90)],
      parts=[('a', f'Find the rate of change of {h} when {h} = 5.', f'{DT(h)} ='), ('b', f'Find the rate of change of {h} when {h} = 10.', f'{DT(h)} =')],
      dyna=[('Roots', f'Ask why the water rises more slowly as it gets deeper: the cone is wider at the top, so the same volume makes a thinner layer.'),
            ('Echo', f'[W]Say the link backwards: {DT(h)} = {DT(V_)} ÷ d{V_}/d{h}.')],
      turn='Write both rates. Compare them: does the water rise faster or slower as it gets deeper?'),
 dict(n=14, text=(f'Water is poured into the hemispherical bowl at a rate of 4π {CMS(3)}.<br>After {t} seconds, the volume of water in the bowl, {V_} cm<sup>3</sup>, is given by '
                  f'{V_} = 8π{h}<sup>2</sup> − {fr("1", "3")}π{h}<sup>3</sup>, where {h} cm is the height of the water in the bowl.'), cols=1, fig=[('bowl', 110)],
      parts=[('a', f'Find the rate of change of {h} when {h} = 2.', f'{DT(h)} ='), ('b', f'Find the rate of change of {h} when {h} = 4.', f'{DT(h)} =')],
      dyna=[('Bridge', 'Filling a round bowl with a jug: the water climbs fast at first, then slower as the bowl widens.'),
            ('Translator', f'[W]Turn it into steps: d{V_}/d{h}; then {DT(h)} = 4π ÷ d{V_}/d{h}. The π cancels.')],
      turn='Write both rates.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='59557', text='The sides of equilateral triangle are increasing at the rate of 2 cm/sec. The rate at which the area increases, when the side is 10 cm is :',
      opts=[f'{rt("3")} sq. units/sec', '10 sq. units/sec', f'10{rt("3")} sq. units/sec', f'{fr("10", rt("3"))} sq. units/sec'], raw=True,
      hint=[('Vault', f'Recall the area of an equilateral triangle with side s: ({rt("3")}/4)s<sup>2</sup>.'),
            ('Translator', 'Write the link as in coursebook Q 8, but forwards: dA/dt = dA/ds × ds/dt.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7, 8], False, 'space'), ('questions', [9, 10, 11], False, 'space'), ('questions', [12, 13], False, 'space'),
         ('questions', [14], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
