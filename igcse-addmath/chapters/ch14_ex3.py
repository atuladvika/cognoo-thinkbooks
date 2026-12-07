"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 14: Calculus – Differentiation 2, Exercise 14.3 (derivatives of trigonometric functions).
Source: Coursebook Chapter 14, Exercise 14.3 (pp. 359-360), read from the scan on 1 Dec 2026. Section 14.3 (pp. 356-358) teaches
d/dx(sin x) = cos x, d/dx(cos x) = -sin x, d/dx(tan x) = sec^2 x (x in radians), the derivatives of sin, cos and tan of (ax + b),
Worked examples 7 and 8 (constant multiples, products, quotients and powers). Tip: angles are in radians.
Blocks (17): Q 1 a–c, d–f, g–i; Q 2 a–c, d–f; Q 3 a–c, d–f, g–i, j–l; Q 4 a–d, e–h, i–l; Q 5; Q 6; Q 7; Q 8; Q 9.
Answers (checked with SymPy and by hand, never printed):
Q1 a cos x  b 2cos x - 3sin x  c -2sin x - sec^2 x  d 6cos 2x  e 20sec^2 5x  f -6sin 3x - 2cos 2x  g 3sec^2(3x + 2)
   h 2cos(2x + pi/3)  i -6sin(3x - pi/6)
Q2 a 3sin^2 x cos x  b -30cos 3x sin 3x (= -15 sin 6x)  c 2sin x cos x + 2sin x  d 4sin x (3 - cos x)^3
   e 12sin^2(2x + pi/6)cos(2x + pi/6)  f -12cos^3 x sin x + 8tan(2x - pi/4)sec^2(2x - pi/4)
Q3 a x cos x + sin x  b 4cos 2x cos 3x - 6sin 2x sin 3x  c x^2 sec^2 x + 2x tan x  d tan^3(x/2) + (3x/2) tan^2(x/2) sec^2(x/2)
   e 15 sin 3x / cos^2 3x  f (cos x + x sin x)/cos^2 x  g (x sec^2 x - tan x)/x^2  h (2cos x + 1)/(2 + cos x)^2
   i [(3x - 1)cos x - 3sin x]/(3x - 1)^2  j -6cos 2x / sin^4 2x  k (3 sin 2x - 6x cos 2x)/sin^2 2x  l -2/(sin x - cos x)^2
Q4 a -sin x e^cos x  b -5 sin 5x e^cos 5x  c sec^2 x e^tan x  d (cos x - sin x) e^(sin x + cos x)  e e^x(sin x + cos x)
   f e^x(cos(x/2) - (1/2)sin(x/2))  g 2e^x cos x  h x e^cos x (2 - x sin x)  i cot x  j 2x ln(cos x) - x^2 tan x
   k e^(1 - 2x)(3cos 3x - 2sin 3x)  l e^-x(sin x + x cos x - x sin x)
Q5 a -2  b sqrt2/2 - 4/3
Q6 a sec x tan x  b -cosec x cot x  c -cosec^2 x
Q7 a 3cot 3x  b -2tan 2x
Q8 A = 3. B cannot be found: at x = pi/2, sin 2x = 0, and at x = pi/4, the B-term of dy/dx is 2B cos(pi/2) = 0, so the gradient
   condition 3 cos(pi/4) = 3 sqrt2/2 holds for every B. Question Alert.
Q9 dy/dx = A cos x - 2B sin 2x: (sqrt3/2)A - sqrt3 B = 5 sqrt3 and (sqrt2/2)A - 2B = 6 + 2 sqrt2: A = 4, B = -3.
Supplementary (1 of 119 in "4 First Derivatives Obj.pdf"; both rules met):
 49467 A (y = 2 ln(1 + cos x); y'' = -2/(1 + cos x); e^(y/2) = 1 + cos x, so the sum is 0) ~ Q 4 i and Q 3 h with Section 12.8.
Left out: 119076 (sin x with x in degrees), 49448 (needs f' of a general function; its answer choices are ambiguous, tan x^2 or
tan^2 x), 49452 (continuity), 49465 (derivative of an inverse function), 83694 (increasing for all x), 33969 (unreadable)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch14_helpers import *

CH = dict(num=14, title=TITLE, first_page=200, exercise='Exercise 14.3', lecture_label='Exercise 14.3', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('14.3', 9, 'Derivatives of trigonometric functions'))
P6, P3, P4, P2 = fr(PI, '6'), fr(PI, '3'), fr(PI, '4'), fr(PI, '2')
KNOW = [
    f'<b>Trig rules:</b> {sin(x)} {ARR} {cos(x)}, {cos(x)} {ARR} −{sin(x)}, {tan(x)} {ARR} sec<sup>2</sup>{x}.',
    f'<b>Radians:</b> these rules work only when {x} is in radians.',
    f'<b>With an inside:</b> {sin(f"({a}{x} + {b})")} gives {a} {cos(f"({a}{x} + {b})")}; {cos(f"({a}{x} + {b})")} gives −{a} {sin(f"({a}{x} + {b})")}.',
    f'<b>Powers:</b> sin<sup>3</sup>{x} means ({sin(x)})<sup>3</sup>: power first, then the trig.',
]
BARS = [
    ('Derivative of Composite function', 'powers, e and ln with trig', 6, '#007ea2', 'Q 2, 4, 7'),
    ('Theorems on Derivative', 'products and quotients', 4, '#05ccab', 'Q 3'),
    ('Derivatives of Trigonometric Functions', 'sin, cos and tan of an inside', 4, '#05ccab', 'Q 1, 6'),
    ('Tangents and Normals', 'gradient at a point', 3, '#05ccab', 'Q 5, 8, 9'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 17 question blocks'
ALSO = ['Radians · Q 1 to 9', 'sin² x + cos² x = 1 · Q 3 h, l, 6', 'Exact values of sin, cos, tan · Q 5, 8, 9', 'Simultaneous equations · Q 8, 9']
ROUTINE = [('RADIANS', f'Check {x} is in radians.'), ('OUTSIDE', 'Differentiate the power or the trig function.'),
           ('INSIDE', 'Multiply by the inside’s derivative.'), ('SIGNS', 'Cos gives minus sin.')]
WATCH_SUB = 'Keep the minus for cos, and multiply by the inside.'
WATCH = [
    ('Q 1, 2, 4', f'd/d{x}({cos(x)}) = −{sin(x)}: keep the minus.', f'{cos(f"4{x}")} gives −4 {sin(f"4{x}")}.'),
    ('Q 1 d to i', f'Multiply by the number in front of {x}.', f'{tan(f"7{x}")} gives 7 sec<sup>2</sup>7{x}.'),
    ('Q 2, 3 d, j', 'sin² x means (sin x)²: power first.', 'Then the trig, then the inside.'),
    ('Q 3 h, l, 6', 'Tidy with sin² x + cos² x = 1.', 'Two terms can become 1.'),
    ('Q 5, 8, 9', 'Exact values, in radians.', f'{cos(P3)} = ½, {tan(P4)} = 1.'),
    ('Q 7', 'Take ln of both sides first.', f'ln {E(y)} = {y}.'),
]
TRYONE = dict(
    q=f'<b>Find the gradient of the curve</b> {y} = 3 {sin(f"2{x}")} + {cos(x)} <b>at the point where</b> {x} = {P2}.',
    opts=[], write='Gradient:',
    hints=[('Vault', f'[W]Recall: {sin(f"2{x}")} gives 2 {cos(f"2{x}")}, and {cos(x)} gives −{sin(x)}.'),
           ('Slicer', f'Step 1: {DD}. Step 2: put in {x} = π/2. Step 3: use cos π = −1 and sin(π/2) = 1.'),
           ('Echo', 'Say each term’s rule aloud before you use it.')],
    turn='Write the gradient.',
)
BEFORE = 'Read Section 14.3 of the coursebook: the three rules, Worked examples 7 and 8, and the tip on radians.'
AHEAD = 'Q 8 and Q 9 are Challenge Questions; Q 8 carries a Question Alert.'

Q = [
 blk(1, 'abc', [f'2 + {sin(x)}', f'2 {sin(x)} + 3 {cos(x)}', f'2 {cos(x)} − {tan(x)}'], DIFF, cols=3,
     dyna=[('Vault', f'Recall the three rules: sin {ARR} cos, cos {ARR} −sin, tan {ARR} sec<sup>2</sup>.'),
           ('Echo', '[W]Say each rule aloud before you use it, and keep the minus for cos.')],
     turn='Write each derivative.'),
 blk(1, 'def', [f'3 {sin(f"2{x}")}', f'4 {tan(f"5{x}")}', f'2 {cos(f"3{x}")} − {sin(f"2{x}")}'], DIFF + ' (continued)', cols=3,
     dyna=[('Translator', f'[W]Turn {sin(f"2{x}")} into “sin of the inside 2{x}”: multiply by 2.'),
           ('Slicer', 'Slice f into two terms and do one at a time.')],
     turn='Write each derivative.'),
 blk(1, 'ghi', [tan(f'(3{x} + 2)'), sin(f'(2{x} + {P3})'), f'2 {cos(f"(3{x} − {P6})")}'], DIFF + ' (continued)', cols=3,
     dyna=[('Roots', 'Ask why π/3 does not change the multiplier: it is a constant inside the bracket.'),
           ('Starter', f'[W]Begin with the number in front of {x} inside the bracket.')],
     turn='Write each derivative.'),
 blk(2, 'abc', [f'sin<sup>3</sup>{x}', f'5 cos<sup>2</sup>(3{x})', f'sin<sup>2</sup>{x} − 2 {cos(x)}'], DIFF, cols=3,
     dyna=[('Translator', f'[W]Turn sin<sup>3</sup>{x} into ({sin(x)})<sup>3</sup> before you begin.'),
           ('Slicer', 'Step 1: the power. Step 2: the trig function. Step 3: its inside.')],
     turn='Write each derivative.'),
 blk(2, 'def', [f'(3 − {cos(x)})<sup>4</sup>', f'2 sin<sup>3</sup>(2{x} + {P6})', f'3 cos<sup>4</sup>{x} + 2 tan<sup>2</sup>(2{x} − {P4})'], DIFF + ' (continued)', cols=3,
     dyna=[('Bridge', 'Like peeling an onion: the outer layer first, then each layer inside.'),
           ('Vault', f'[W]Recall: d/d{x}({tan(u)}) = sec<sup>2</sup>{u} × d{u}/d{x}.')],
     turn='Write each derivative.'),
 blk(3, 'abc', [f'{x} {sin(x)}', f'2 {sin(f"2{x}")} {cos(f"3{x}")}', f'{X2} {tan(x)}'], DIFF, cols=3,
     dyna=[('Vault', f'[W]Recall the product rule: {u} d{v}/d{x} + {v} d{u}/d{x}.'),
           ('Echo', f'Say b as “a product of 2 {sin(f"2{x}")} and {cos(f"3{x}")}”.')],
     turn='Write each derivative.'),
 blk(3, 'def', [f'{x} tan<sup>3</sup>({fr(x, "2")})', fr('5', cos(f'3{x}')), fr(x, cos(x))], DIFF + ' (continued)', cols=3,
     dyna=[('Slicer', f'Slice d: the product rule first, then the chain rule for tan<sup>3</sup>({x}/2).'),
           ('Translator', f'[W]Turn {fr("5", cos(f"3{x}"))} into 5({cos(f"3{x}")})<sup>−1</sup>.')],
     turn='Write each derivative.'),
 blk(3, 'ghi', [fr(tan(x), x), fr(sin(x), f'2 + {cos(x)}'), fr(sin(x), f'3{x} − 1')], DIFF + ' (continued)', cols=3,
     dyna=[('Starter', f'Begin with the quotient rule: name the top {u} and the bottom {v}.'),
           ('Roots', f'[W]Ask why h tidies up: sin<sup>2</sup>{x} + cos<sup>2</sup>{x} = 1.')],
     turn='Write each derivative as one fraction.'),
 blk(3, 'jkl', [fr('1', f'sin<sup>3</sup>2{x}'), fr(f'3{x}', sin(f'2{x}')), fr(f'{sin(x)} + {cos(x)}', f'{sin(x)} − {cos(x)}')], DIFF + ' (continued)', cols=3,
     dyna=[('Translator', f'[W]Turn j into ({sin(f"2{x}")})<sup>−3</sup>.'),
           ('Roots', f'Ask why l simplifies: expand the top and use sin<sup>2</sup>{x} + cos<sup>2</sup>{x} = 1.')],
     turn='Write each derivative.'),
 blk(4, 'abcd', [E(cos(x)), E(cos(f'5{x}')), E(tan(x)), E(f'({sin(x)} + {cos(x)})')], DIFF, cols=2,
     dyna=[('Vault', f'[W]Recall: {E(f"f({x})")} gives {FP}({x}) {E(f"f({x})")}.'),
           ('Echo', f'Say a as “e to the power {cos(x)}”: the power is the inside.')],
     turn='Write each derivative.'),
 blk(4, 'efgh', [f'{EX_} {sin(x)}', f'{EX_} cos {fr("1", "2")}{x}', f'{EX_}({cos(x)} + {sin(x)})', f'{X2}{E(cos(x))}'], DIFF + ' (continued)', cols=2,
     dyna=[('Bridge', f'Like a duet: {EX_} and the trig part each take a turn.'),
           ('Slicer', f'[W]Step 1: the product rule. Step 2: take {EX_} out as a factor.')],
     turn='Write each derivative.'),
 blk(4, 'ijkl', [ln(f'({sin(x)})'), f'{X2} {ln(f"({cos(x)})")}', fr(sin(f'3{x}'), E(f'2{x} − 1')), fr(f'{x} {sin(x)}', EX_)], DIFF + ' (continued)', cols=2,
     dyna=[('Roots', f'Ask why {ln(f"({sin(x)})")} gives {cos(x)} over {sin(x)}: the inside’s derivative over the inside.'),
           ('Starter', f'[W]Begin k by writing it as {sin(f"3{x}")} × {E(f"1 − 2{x}")}.')],
     turn='Write each derivative.'),
 dict(n=5, text='Find the gradient of the tangent to', cols=2,
      parts=[('a', f'{y} = 2{x} {cos(f"3{x}")} when {x} = {P3}', 'Gradient:'),
             ('b', f'{y} = {fr(f"2 − {cos(x)}", f"3 {tan(x)}")} when {x} = {P4}.', 'Gradient:')],
      dyna=[('Starter', f'[W]Begin with {DD}, then put in the {x}-value in radians.'),
            ('Vault', 'Recall: cos π = −1, sin π = 0, sin(π/4) = cos(π/4) = √2/2 and tan(π/4) = 1.')],
      turn='Write both gradients.'),
 dict(n=6, text='', cols=1,
      parts=[('a', f'By writing sec {x} as {fr("1", cos(x))}, find d/d{x}(sec {x}).', 'Derivative:'),
             ('b', f'By writing cosec {x} as {fr("1", sin(x))}, find d/d{x}(cosec {x}).', 'Derivative:'),
             ('c', f'By writing cot {x} as {fr(cos(x), sin(x))}, find d/d{x}(cot {x}).', 'Derivative:')],
      dyna=[('Translator', f'Turn sec {x} into ({cos(x)})<sup>−1</sup> and use the chain rule.'),
            ('Echo', f'[W]Say each answer with sec, cosec and cot: 1/{cos(x)} is sec {x}.')],
      turn='Write the three derivatives.'),
 dict(n=7, text=f'Find {DYDX} for each of the following.', cols=2, part_label='dy/dx =',
      parts=[('a', f'{E(y)} = {sin(f"3{x}")}'), ('b', f'{E(y)} = 3 {cos(f"2{x}")}')],
      dyna=[('Translator', f'[W]Turn {E(y)} = {sin(f"3{x}")} into {y} = {ln(f"({sin(f"3{x}")})")}.'),
            ('Vault', 'Recall: ln <i>ab</i> = ln <i>a</i> + ln <i>b</i>, for part b.')],
      turn='Write both derivatives.'),
 q(8, f'<b>CHALLENGE QUESTION</b><br>A curve has equation {y} = <i>A</i> {sin(x)} + <i>B</i> {sin(f"2{x}")}.<br>The curve passes through the point <i>P</i>({P2}, 3) and has a gradient of {fr("3" + rt("2"), "2")} when {x} = {P4}.<br>Find the value of <i>A</i> and the value of <i>B</i>.',
   '<i>A</i>, <i>B</i>:',
   [('Slicer', 'Step 1: use P to get one equation. Step 2: use the gradient to get another. Step 3: compare them.'),
    ('Roots', '[W]Ask what sin π and cos(π/2) are: some terms may vanish.')],
   'Write what you can find for A and B.',
   flag='Both facts may lead to the same equation. Check what each one tells you about <i>B</i> before you solve.'),
 q(9, f'<b>CHALLENGE QUESTION</b><br>A curve has equation {y} = <i>A</i> {sin(x)} + <i>B</i> {cos(f"2{x}")}.<br>The curve has a gradient of 5{rt("3")} when {x} = {P6} and has a gradient of 6 + 2{rt("2")} when {x} = {P4}.<br>Find the value of <i>A</i> and the value of <i>B</i>.',
   '<i>A</i>, <i>B</i>:',
   [('Echo', 'Say the two facts as two equations in A and B, then solve them together.'),
    ('Starter', f'[W]Begin with {DD}; cos(π/6) = √3/2 and sin(π/3) = √3/2 in radians.')],
   'Write A and B.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='49467', raw=True,
      text=f'Let {y} = {ln(f"(1 + {cos(x)})<sup>2</sup>")} then the value of {D2} + {fr("2", E(f"{y}/2"))} equals',
      opts=['0', fr('2', f'1 + {cos(x)}'), fr('4', f'(1 + {cos(x)})'), fr('−4', f'(1 + {cos(x)})<sup>2</sup>')],
      hint=[('Translator', f'Turn {y} into 2 {ln(f"(1 + {cos(x)})")} with the laws of logarithms first.'),
            ('Vault', f'Recall: {E(f"{y}/2")} undoes the log, and {DD2} means differentiate twice.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7, 8], False, 'space'), ('questions', [9, 10], False, 'space'), ('questions', [11, 12, 13], False, 'space'),
         ('questions', [14, 15], False, 'space'), ('questions', [16, 17], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
