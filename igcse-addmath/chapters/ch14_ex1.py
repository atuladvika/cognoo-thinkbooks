"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 14: Calculus – Differentiation 2, Exercise 14.1 (derivatives of exponential functions).
Source: Coursebook Chapter 14, Exercise 14.1 (pp. 350-351), read from the scan on 1 Dec 2026. Section 14.1 (pp. 348-350) teaches
d/dx(e^x) = e^x, d/dx[e^f(x)] = f'(x) e^f(x), d/dx[e^(ax+b)] = a e^(ax+b), Worked example 1 (chain, product and quotient rules with
e-powers) and Worked example 2 (a gradient at x = 0, using e^0 = 1).
Blocks (9): Q 1 a–d, e–h, i–l; Q 2 a–c, d–f, g–i; Q 3; Q 4; Q 5.
Answers (checked with SymPy and by hand, never printed):
Q1 a 7e^7x  b 3e^3x  c 15e^5x  d -8e^-4x  e -3e^(-x/2)  f 3e^(3x+1)  g 2x e^(x^2+1)  h 5 - 3e^(sqrt x)/(2 sqrt x)
   i -3e^-3x  j -4e^2x  k (e^x - e^-x)/2  l 10x(1 + e^(x^2))
Q2 a e^x(x + 1)  b 2x e^2x (x + 1)  c 3e^-x (1 - x)  d e^x (2x + 1)/(2 sqrt x)  e e^x (x - 1)/x^2  f e^2x (4x - 1)/(2x^(3/2))
   g -2e^x/(e^x - 1)^2  h 2x e^2x  i e^x (2x e^x + x^2 + 2x + 5)/(e^x + 1)^2
Q3 a y = 5/4 - 5x/8  b y - sqrt26 = (25/sqrt26)(x - ln 5)  c y = (2 + 3e)x - 1 - 2e
Q4 tangent y = 6x + 2, A(-1/3, 0)
Q5 a (-1, -1/e), minimum  b gradient 2e at P; normal 2e y = -x + 1 + 2e^2  c A(1 + 2e^2, 0), B(0, (1 + 2e^2)/(2e)); area (1 + 2e^2)^2/(4e)
Supplementary (2 of 119 in "4 First Derivatives Obj.pdf"; both rules met):
 49479 C (f'(0) = h'(0) + h(0)(k + 1): 18 = -2 + 5(k + 1), k = 3) ~ Q 2 (product rule with e^x);
 49478 C (f'' - 2f' - 15f = 0 gives a^2 - 2a - 15 = 0 and the same for b; a, b = 5, -3; ab = -15) ~ Q 1 with Section 12.8.
Left out: 49466 (needs d2x/dy2, the derivative of an inverse), 49477 (long JEE-style identity), every other question uses
continuity, differentiability or limits."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch14_helpers import *

CH = dict(num=14, title=TITLE, first_page=184, exercise='Exercise 14.1', lecture_label='Exercise 14.1', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('14.1', 5, 'Derivatives of exponential functions'))
FX = f'f({x})'
KNOW = [
    f'<b>The e rule:</b> d/d{x}({EX_}) = {EX_}. The gradient of {EX_} is the same as its height.',
    f'<b>With an inside:</b> d/d{x}[{E(FX)}] = {FP}({x}) × {E(FX)}; so {E(f"{a}{x} + {b}")} gives {a}{E(f"{a}{x} + {b}")}.',
    '<b>Products and quotients:</b> use the product and quotient rules from Chapter 12.',
    f'<b>Useful values:</b> {E("0")} = 1 and {E("ln " + a)} = {a} (Chapter 6).',
]
BARS = [
    ('Derivative of Composite function', 'e to the power of an inside', 3, '#007ea2', 'Q 1'),
    ('Theorems on Derivative', 'products and quotients with e', 3, '#05ccab', 'Q 2'),
    ('Tangents and Normals', 'equation of a tangent', 2, '#05ccab', 'Q 3, 4'),
    ('Stationary points', 'nature, normal and area', 1, '#05ccab', 'Q 5'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 9 question blocks'
ALSO = ['Chain rule · Q 1, 3', 'Product and quotient rules · Q 2, 3 c, 5', f'{E("ln 5")} = 5 · Q 3 b', 'Area of a triangle · Q 5 c']
ROUTINE = [('SPOT', 'Find the power of e: that is the inside.'), ('INSIDE', 'Differentiate the inside.'),
           ('MULTIPLY', 'Inside’s derivative × the same e-power.'), ('TIDY', 'Take out the e-power as a factor.')]
WATCH_SUB = 'The e-power stays the same; only the inside is differentiated.'
WATCH = [
    ('Q 1', 'An e-power keeps its power: never take 1 off it.', f'{E(f"4{x}")} gives 4{E(f"4{x}")}.'),
    ('Q 1 e, i, j, k', 'Watch the minus sign in the power.', f'{E(f"−2{x}")} gives −2{E(f"−2{x}")}.'),
    ('Q 1 h, Q 2 d, f', 'Write a root as a power first.', f'{rt(x)} = {pw(x, "½")}.'),
    ('Q 2', 'A product or quotient still needs its rule.', f'{x}{EX_} has two parts: two terms.'),
    ('Q 3, 4, 5', f'Use {E("0")} = 1 and {E("ln " + a)} = {a} before you find a gradient.', f'{E("2 ln 3")} = 9.'),
    ('Q 5', 'Leave the answers in terms of e.', 'Do not change e into 2.718.'),
]
TRYONE = dict(
    q=f'<b>A curve has equation</b> {y} = 4{E(f"3{x} − 2")}. <b>Find the gradient of the curve where</b> {x} = {fr("2", "3")}.',
    opts=[], write='Gradient:',
    hints=[('Translator', f'[W]The inside is 3{x} − 2; its derivative is 3. The e-power stays as it is.'),
           ('Slicer', f'Step 1: write {DD}. Step 2: put in {x} = 2/3. Step 3: the power becomes 0.'),
           ('Vault', f'Recall: {E("0")} = 1.')],
    turn='Write the gradient.',
)
BEFORE = 'Read Section 14.1 of the coursebook: the rules in the shaded boxes and Worked examples 1 and 2.'
AHEAD = 'Q 5 builds on Chapter 12: a stationary point and its nature, then a normal and a triangle.'

Q = [
 blk(1, 'abcd', [E(f'7{x}'), E(f'3{x}'), f'3{E(f"5{x}")}', f'2{E(f"−4{x}")}'], DIFF, cols=2,
     dyna=[('Vault', 'Recall: e to a power keeps its power. Multiply by the derivative of the power.'),
           ('Translator', f'[W]Turn 2{E(f"−4{x}")} into “2 × e to the power −4{x}”: the 2 waits in front.')],
     turn='Write each derivative.'),
 blk(1, 'efgh', [f'6{E(f"−{x}/2")}', E(f'3{x} + 1'), E(f'{X2} + 1'), f'5{x} − 3{E(rt(x))}'], DIFF + ' (continued)', cols=2,
     dyna=[('Slicer', 'Slice each into the number in front and the e-power. Differentiate the power first.'),
           ('Roots', f'[W]Ask why {rt(x)} in a power needs care: write it as {pw(x, "½")} before you differentiate it.')],
     turn='Write each derivative.'),
 blk(1, 'ijkl', [f'2 + {fr("1", E(f"3{x}"))}', f'2(3 − {E(f"2{x}")})', fr(f'{EX_} + {E(f"−{x}")}', '2'), f'5({X2} + {E(X2)})'], DIFF + ' (continued)', cols=2,
     dyna=[('Echo', f'[W]Say i in your own words: “2 plus e to the power −3{x}”.'),
           ('Starter', f'Begin k by splitting it into two halves: ½{EX_} + ½{E(f"−{x}")}.')],
     turn='Write each derivative.'),
 blk(2, 'abc', [f'{x}{EX_}', f'{X2}{E(f"2{x}")}', f'3{x}{E(f"−{x}")}'], DIFF, cols=3,
     dyna=[('Bridge', 'Like two people sharing a job: in a product, each part takes a turn to be differentiated.'),
           ('Vault', f'[W]Recall the product rule: {u} d{v}/d{x} + {v} d{u}/d{x}. Then take out the e-power.')],
     turn='Write each derivative, with the e-power taken out.'),
 blk(2, 'def', [f'{rt(x)} {EX_}', fr(EX_, x), fr(E(f'2{x}'), rt(x))], DIFF + ' (continued)', cols=3,
     dyna=[('Translator', f'[W]Turn {fr(EX_, x)} into the quotient rule: {u} = {EX_}, {v} = {x}.'),
           ('Slicer', 'Step 1: product or quotient? Step 2: each derivative. Step 3: take out the e-power.')],
     turn='Write each derivative.'),
 blk(2, 'ghi', [fr(f'{EX_} + 1', f'{EX_} − 1'), f'{x}{E(f"2{x}")} − {fr(E(f"2{x}"), "2")}', fr(f'{X2}{EX_} − 5', f'{EX_} + 1')], DIFF + ' (continued)', cols=3,
     dyna=[('Roots', f'[W]Ask why the top of g tidies up: two terms with {E(f"2{x}")} cancel.'),
           ('Starter', 'Begin h with two terms: a product, then a simple e-power.')],
     turn='Write each derivative as one fraction.'),
 dict(n=3, text='Find the equation of the tangent to', cols=1,
      parts=[('a', f'{y} = {fr("5", E(f"2{x}") + " + 3")} at {x} = 0', 'Tangent:'),
             ('b', f'{y} = {rt(E(f"2{x}") + " + 1")} at {x} = ln 5', 'Tangent:'),
             ('c', f'{y} = {X2}(1 + {EX_}) at {x} = 1.', 'Tangent:')],
      dyna=[('Starter', f'[W]Begin each part with {y} and {DD} at the given {x}. Use {E("0")} = 1 and {E("ln 5")} = 5.'),
            ('Echo', f'Say the tangent rule: through ({a}, {b}) with gradient <i>m</i>, {y} − {b} = <i>m</i>({x} − {a}).')],
      turn='Write the three tangents.'),
 q(4, f'A curve has equation {y} = 5{E(f"2{x}")} − 4{x} − 3.<br>The tangent to the curve at the point (0, 2) meets the {x}-axis at the point <i>A</i>.<br>Find the coordinates of <i>A</i>.',
   '<i>A</i> =', [('Translator', f'[W]Turn “meets the {x}-axis” into {y} = 0 in the tangent’s equation.'),
                  ('Bridge', 'Like extending a ramp until it touches the floor: follow the tangent down to where its height is 0.')],
   'Write the tangent, then A.'),
 dict(n=5, text=f'A curve has equation {y} = {x}{EX_}.', cols=1,
      parts=[('a', f'Find, in terms of e, the coordinates of the stationary point on this curve and determine its nature.', 'Point, nature:'),
             ('b', f'Find, in terms of e, the equation of the normal to the curve at the point <i>P</i>(1, e).', 'Normal:'),
             ('c', f'The normal at <i>P</i> meets the {x}-axis at <i>A</i> and the {y}-axis at <i>B</i>. Find, in terms of e, the area of triangle <i>OAB</i>, where <i>O</i> is the origin.', 'Area:')],
      dyna=[('Slicer', 'Slice it: the stationary point and its nature; the normal at P; then the two crossing points and the area.'),
            ('Roots', f'[W]Ask why {EX_}({x} + 1) = 0 has only one root: {EX_} is never 0.')],
      turn='Write the point and its nature, the normal and the area.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='49479', raw=True,
      text=f'Let h({x}) be differentiable for all {x} and let f({x}) = (k{x} + {EX_}) h({x}) where k is some constant. If h(0) = 5, h&#8202;&#39;(0) = − 2 and {FP}(0) = 18 then the value of k is equal to',
      opts=['5', '4', '3', '2.2'],
      hint=[('Vault', f'Recall the product rule for (k{x} + {EX_}) × h({x}), and {E("0")} = 1.'),
            ('Slicer', f'Step 1: write {FP}({x}). Step 2: put in {x} = 0. Step 3: solve for k.')]),
 dict(n=2, qid='49478', raw=True,
      text=f'Suppose f({x}) = {E("a" + x)} + {E("b" + x)}, where a ≠ b, and that {FPP}({x}) − 2 {FP}({x}) − 15 f({x}) = 0 for all {x}. Then the product ab is equal to',
      opts=['25', '9', '−15', '−9'],
      hint=[('Translator', f'Turn each term into a multiple of {E("a" + x)} or {E("b" + x)}: the second derivative of {E("a" + x)} is a<sup>2</sup>{E("a" + x)}.'),
            ('Roots', f'Ask why each bracket must be 0: an e-power is never 0, so a<sup>2</sup> − 2a − 15 = 0.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5], False, 'space'), ('questions', [6, 7], False, 'space'), ('questions', [8, 9], False, 'spaceqr'),
         ('supp', [1, 2], True, 'howdid+space')]
