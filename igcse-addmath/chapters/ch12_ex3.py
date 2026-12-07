"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.3 (the product rule).
Source: Coursebook Chapter 12, Exercise 12.3 (p. 291), read from the scan on 1 Dec 2026. Section 12.3 (pp. 289-291) teaches the
product rule d(uv)/dx = u dv/dx + v du/dx, with worked examples that combine it with the chain rule and factorise the answer.
Blocks (7): Q 1 a–f, g–l; Q 2 to Q 6 one block each.
Answers (checked with SymPy and by hand, never printed):
Q1 a 2x + 4  b 12x + 10  c 2(x + 2)^2 (2x + 1)  d x(x - 1)^2 (5x - 2)  e (3x - 10)/(2 sqrt(x - 5))  f (3x + 2)/(2 sqrt x)
   g x(5x + 12)/(2 sqrt(x + 3))  h (3 - x^2)^2 (3 - 13x^2)/(2 sqrt x)  i 6x^2 + 2x + 10  j (x - 3)^2 (4x + 9)
   k 2(x - 1)(x + 2)(2x + 1)  l 14(x - 1)(2x + 1)^2 (x - 3)^3
Q2 9   Q3 85   Q4 (-2, 0): 49; (5, 0): 0   Q5 x = -2, 0, 3/2   Q6 x = 5/3
Supplementary: none (SUPP = []). "4 First Derivatives Obj.pdf" has no product-rule question within scope: 49479 needs e^x,
49454 and 59543 use an unknown function f, and the rest need trig, log or exponential functions (Chapter 14)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *

CH = dict(num=12, title=TITLE, first_page=108, exercise='Exercise 12.3', lecture_label='Exercise 12.3', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.3', 6, 'The product rule'))

KNOW = [
    f'<b>Product rule:</b> if {y} = {u}{v}, then {DD} = {u} d{v}/d{x} + {v} d{u}/d{x}.',
    '<b>In words:</b> first × derivative of second, plus second × derivative of first.',
    f'<b>Chain rule inside:</b> a bracket to a power needs the chain rule, as in Exercise 12.2.',
    '<b>Tidy up:</b> take out the common brackets, so the answer is factorised.',
]
BARS = [
    ('Tangents and Normals', 'the gradient at a point', 3, '#007ea2', 'Q 2, 3, 4'),
    ('Product of two functions', 'the product rule', 2, '#05ccab', 'Q 1'),
    ('Stationary points', 'where the gradient is zero', 2, '#05ccab', 'Q 5, 6'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 7 question blocks'
ALSO = ['Derivative of Composite function · Q 1, 3 to 6', 'Laws of indices · Q 1 e–h, 2, 6', 'Factorising · Q 1, 5']

ROUTINE = [('SPLIT', f'Name the two parts: {u} first, {v} second.'),
           ('DIFFERENTIATE', f'Find d{u}/d{x} and d{v}/d{x}. Brackets: chain rule.'),
           ('COMBINE', f'{u} × d{v}/d{x} + {v} × d{u}/d{x}.'),
           ('FACTORISE', 'Take out the common brackets.')]
WATCH_SUB = 'Two parts, two terms.'
WATCH = [
    ('Q 1 to 6', 'Two terms: <b>never</b> just multiply the two derivatives.', f'{X2}({x} + 4): {X2} × 1 + ({x} + 4) × 2{x}.'),
    ('Q 1 c, d, h, j–l; Q 3, 5', 'Use the chain rule for a bracket to a power.', f'(3{x} − 2)<sup>4</sup> gives 12(3{x} − 2)<sup>3</sup>.'),
    ('Q 1 e–h; Q 2, 6', 'Write roots as powers first.', f'{rt(f"{x} + 7")} = ({x} + 7)<sup>½</sup>.'),
    ('Q 1 c, k, l; Q 5', 'Take out the common brackets to tidy up.', f'({x} + 1)<sup>3</sup> + 3{x}({x} + 1)<sup>2</sup> = ({x} + 1)<sup>2</sup>(4{x} + 1).'),
    ('Q 4, 5, 6', 'Set each factor to 0. On the <i>x</i>-axis, <i>y</i> = 0.', 'Each factor can give its own answer.'),
]
TRYONE = dict(
    q=f'<b>Find the gradient of the curve</b>&nbsp;&nbsp;{y} = {X2}(2{x} − 1)<sup>3</sup>&nbsp;&nbsp;at the point (1, 1).',
    opts=[], write='Gradient at (1, 1):',
    hints=[('Echo', f'Say it in your own words: “{X2} times a bracket: two parts multiplied together.”'),
           ('Slicer', f'[W]{u} = {X2} and {v} = (2{x} − 1)<sup>3</sup>. Find each derivative; then {u} d{v}/d{x} + {v} d{u}/d{x}.'),
           ('Vault', f'Recall the chain rule for {v}: 3(2{x} − 1)<sup>2</sup> × 2. Then put in {x} = 1.')],
    turn='Write the gradient at (1, 1).',
)
BEFORE = 'Read Section 12.3 of the coursebook: the product rule and its worked examples. Revise the chain rule (Exercise 12.2).'
AHEAD = 'Q 5 and Q 6 ask where the gradient is zero: factorise, then set each factor to 0.'

T1 = f'Use the product rule to differentiate each of the following with respect to {x}:'
Q = [
 blk(1, 'abcdef', [f'{x}({x} + 4)', f'2{x}(3{x} + 5)', f'{x}({x} + 2)<sup>3</sup>', f'{X2}({x} − 1)<sup>3</sup>', f'{x}{rt(f"{x} − 5")}', f'({x} + 2){rt(x)}'], T1,
     dyna=[('Vault', f'Recall the rule: first × derivative of second, plus second × derivative of first. In a, {u} = {x} and {v} = {x} + 4.'),
           ('Slicer', f'[W]Two terms every time. Step 1: {u}, {v}. Step 2: d{u}/d{x}, d{v}/d{x}. Step 3: combine. Step 4: tidy.')],
     turn='Write each derivative. Factorise where you can.'),
 blk(1, 'ghijkl', [f'{X2}{rt(f"{x} + 3")}', f'{rt(x)}(3 − {X2})<sup>3</sup>', f'(2{x} + 1)({X2} + 5)', f'({x} + 4)({x} − 3)<sup>3</sup>',
                   f'({x} − 1)<sup>2</sup>({x} + 2)<sup>2</sup>', f'(2{x} + 1)<sup>3</sup>({x} − 3)<sup>4</sup>'], T1 + ' (continued)',
     dyna=[('Translator', f'Turn each root into a power first: {rt(f"{x} + 3")} = ({x} + 3)<sup>½</sup>.'),
           ('Roots', f'[W]Ask why l can be factorised: both terms contain (2{x} + 1)<sup>2</sup> and ({x} − 3)<sup>3</sup>. Take them out.')],
     turn='Write each derivative in a tidy, factorised form.'),
 q(2, f'Find the gradient of the curve {y} = {X2}{rt(f"{x} + 2")} at the point (2, 8).', 'Gradient:',
   [('Starter', f'[W]Begin with {DD} using the product rule, with {u} = {X2} and {v} = ({x} + 2)<sup>½</sup>.'),
    ('Echo', f'Say what “at the point (2, 8)” means for you: put {x} = 2 into {DD}.')],
   'Write the gradient at (2, 8).'),
 q(3, f'Find the gradient of the curve {y} = ({x} − 1)<sup>3</sup>({x} + 3)<sup>2</sup> at the point where {x} = 2.', 'Gradient:',
   [('Bridge', 'Two people pulling a cart: each one adds a push. The product rule adds the change from each part.'),
    ('Vault', f'[W]Recall the chain rule for both brackets. Then put in {x} = 2 before you tidy up: it saves work.')],
   'Write the gradient.'),
 q(4, f'Find the gradient of the curve {y} = ({x} + 2)({x} − 5)<sup>2</sup> at the points where the curve meets the {x}-axis.', 'Gradients:',
   [('Echo', f'[W]Say where the curve meets the {x}-axis: {y} = 0. Which two values of {x} make a factor zero?'),
    ('Slicer', f'Step 1: the two {x}-values. Step 2: {DD} by the product rule. Step 3: put in each {x}.')],
   'Write the gradient at each point.'),
 q(5, f'Find the {x}-coordinate of the points on the curve {y} = (2{x} − 3)<sup>3</sup>({x} + 2)<sup>4</sup> where the gradient is zero.', f'{x}-coordinates:',
   [('Roots', 'Ask why factorising helps: a product is zero only when one of its factors is zero.'),
    ('Starter', f'[W]Begin by taking out (2{x} − 3)<sup>2</sup>({x} + 2)<sup>3</sup> from {DD}. Then set each factor to 0.')],
   'Write every x-coordinate you find.'),
 q(6, f'Find the {x}-coordinate of the point on the curve {y} = ({x} + 3){rt(f"4 − {x}")} where the gradient is zero.', f'{x}-coordinate:',
   [('Translator', f'Write {rt(f"4 − {x}")} as (4 − {x})<sup>½</sup>. Its derivative has a minus from the inside.'),
    ('Bridge', f'[W]Clear the fraction like clearing a table: multiply both terms of {DD} by 2{rt(f"4 − {x}")}. Then set the top to 0.')],
   'Write the x-coordinate.'),
]
check_skills(Q)
SPOT = None
SUPP = []

PAGES = [
    ('opener1',), ('opener2',),
    ('questions', [1], True, 'space'), ('questions', [2, 3, 4], False, 'space'), ('questions', [5, 6, 7], False, 'spaceqr'),
]
