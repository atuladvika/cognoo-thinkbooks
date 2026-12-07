"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 14: Calculus – Differentiation 2, Exercise 14.2 (derivatives of logarithmic functions).
Source: Coursebook Chapter 14, Exercise 14.2 (p. 355), read from the scan on 1 Dec 2026. Section 14.2 (pp. 351-354) teaches
d/dx(ln x) = 1/x, d/dx[ln f(x)] = f'(x)/f(x), d/dx[ln(ax + b)] = a/(ax + b), Worked examples 3 to 6 (the laws of logarithms
before differentiating; product and quotient rules with ln; log base 2 by change of base). The tips in the margin suggest the
change of base for Q 5 and taking ln of both sides for Q 6.
Blocks (13): Q 1 a–d, e–h, i–l; Q 2 a–c, d–f, g–i; Q 3; Q 4 a–c, d–f, g–i; Q 5 a–c; Q 6 a–c; Q 7.
Answers (checked with SymPy and by hand, never printed):
Q1 a 1/x  b 1/x  c 2/(2x + 3)  d -2x/(1 - x^2)  e 6/(3x + 1)  f 1/(2(x + 2))  g -20/(2 - 5x)  h 2 - 1/x  i -3/(2 - 3x)
   j 1/(x ln x)  k 1/(sqrt x (sqrt x + 1))  l (2x^2 + 1)/(x(x^2 + ln x))
Q2 a 1 + ln x  b 2x(1 + 2 ln x)  c ln x + 1 - 1/x  d 10(ln x + 1)  e 2x ln(ln x) + x/ln x  f (1 - ln 2x)/x^2  g -4/(x (ln x)^2)
   h [2x/(2x + 1) - 2 ln(2x + 1)]/x^3  i [3x^2(2x + 3)/(x^3 - 1) - 2 ln(x^3 - 1)]/(2x + 3)^2
Q3 dy/dx = 2x ln 3x + x: 2 + 4 ln 6;  d2y/dx2 = 2 ln 3x + 3: 3 + 2 ln 6
Q4 a 3/(2(3x + 1))  b -2/(2x - 5)  c 1/x + 4/(x - 5)  d 2/(2x + 1) - 1/(x - 1)  e -1/(2 - x) - 2/x  f 1/x + 1/(x + 1) - 1/(x + 2)
   g 2/(2x + 3) - 1/(x - 5) - 1/(x + 1)  h -2/(x + 3) - 1/(x - 1)  i 1/(x + 1) + 2/(2x - 3) - 1/x - 1/(x - 1)
Q5 a 1/(x ln 3)  b 2/(x ln 2)  c 5/((5x - 1) ln 4)
Q6 a 8x/(4x^2 - 1)  b (15x^2 - 2)/(5x^3 - 2x)  c 1/(x + 3) + 1/(x - 4)
Q7 at x = 1, y = 0; ln(2x - 1) = y(3x + 7), so y = ln(2x - 1)/(3x + 7); dy/dx = 1/5.
Supplementary: none (SUPP = []). The banks have no in-scope log-derivative question: 118898 is a JEE trick with mixed log bases,
55362 needs logarithmic differentiation of a variable power, 59531 uses ln x at x = -1 (no value), 59641 needs ln|x|, and 59567
is about log laws with no differentiation."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch14_helpers import *

CH = dict(num=14, title=TITLE, first_page=192, exercise='Exercise 14.2', lecture_label='Exercise 14.2', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('14.2', 7, 'Derivatives of logarithmic functions'))
FX = f'f({x})'
KNOW = [
    f'<b>The ln rule:</b> d/d{x}({ln(x)}) = {fr("1", x)}, for {x} &gt; 0.',
    f'<b>With an inside:</b> d/d{x}[{ln(FX)}] = {FP}({x}) ÷ {FX}: the inside’s derivative over the inside.',
    f'<b>Laws first:</b> ln <i>ab</i> = ln <i>a</i> + ln <i>b</i>, ln({a}/{b}) = ln {a} − ln {b}, ln {pw(a, n)} = {n} ln {a}.',
    f'<b>Other bases:</b> log<sub>{a}</sub>{x} = {ln(x)} ÷ ln {a}; ln {a} is just a number.',
]
BARS = [
    ('Laws of logarithms', 'split the log, then differentiate', 4, '#007ea2', 'Q 4, 5'),
    ('Derivative of Composite function', 'ln of an inside', 3, '#05ccab', 'Q 1'),
    ('Theorems on Derivative', 'products and quotients with ln', 3, '#05ccab', 'Q 2'),
    ('Logarithmic Differentiation', 'ln of both sides', 2, '#05ccab', 'Q 6, 7'),
    ('Higher Derivatives', 'the second derivative', 1, '#05ccab', 'Q 3'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 13 question blocks'
ALSO = ['Laws of logarithms (Chapter 6) · Q 1, 2, 4', 'Change of base · Q 5', 'e and ln undo each other · Q 6, 7', 'Chain rule · Q 1, 2 g']
ROUTINE = [('LAWS', 'Split the log with the laws first.'), ('INSIDE', 'Find the inside and its derivative.'),
           ('DIVIDE', 'Inside’s derivative over the inside.'), ('TIDY', 'Leave a sum, or make one fraction.')]
WATCH_SUB = 'Inside’s derivative over the inside, after the laws.'
WATCH = [
    ('Q 1 a, b, h', f'A number inside ln splits off: ln 7{x} = ln 7 + {ln(x)}.', 'ln 7 is a constant: its derivative is 0.'),
    ('Q 1, 4', 'Powers and roots inside ln come out in front.', f'{ln(f"(2{x} + 1)<sup>3</sup>")} = 3 {ln(f"(2{x} + 1)")}.'),
    ('Q 1, 2, 4', 'The inside’s derivative goes on top.', f'Not just 1 over the inside.'),
    ('Q 2, 3', f'{x} {ln(x)} is a product: use the product rule.', 'Two terms, not one.'),
    ('Q 5', 'Change the base to ln first.', 'ln 3 is just a number.'),
    ('Q 6, 7', f'Take ln of both sides: ln {E(y)} = {y}.', 'Then differentiate.'),
]
TRYONE = dict(
    q=f'<b>Find</b> {DYDX} <b>for</b> {y} = {ln(f"(4{X2} + 1)")} <b>and work out its value when</b> {x} = {fr("1", "2")}.',
    opts=[], write=f'{DD} at {x} = ½:',
    hints=[('Translator', f'[W]The inside is 4{X2} + 1; its derivative is 8{x}. Put the inside’s derivative over the inside.'),
           ('Slicer', f'Step 1: write {DD}. Step 2: put in {x} = ½. Step 3: simplify.'),
           ('Echo', 'Say the rule in words: “ln of something gives its derivative over itself”.')],
    turn='Write the value.',
)
BEFORE = 'Read Section 14.2 of the coursebook: the shaded rules and Worked examples 3 to 6. Revise the laws of logarithms (Chapter 6).'
AHEAD = 'Q 6 and Q 7: take ln of both sides first, as the tip in the margin says.'

Q = [
 blk(1, 'abcd', [ln(f'5{x}'), ln(f'12{x}'), ln(f'(2{x} + 3)'), f'2 + {ln(f"(1 − {X2})")}'], DIFF, cols=2,
     dyna=[('Vault', 'Recall: ln of an inside gives the inside’s derivative over the inside.'),
           ('Starter', f'[W]Begin a and b with the laws: {ln(f"5{x}")} = ln 5 + {ln(x)}.')],
     turn='Write each derivative.'),
 blk(1, 'efgh', [ln(f'(3{x} + 1)<sup>2</sup>'), ln(rt(f'{x} + 2')), ln(f'(2 − 5{x})<sup>4</sup>'), f'2{x} + {ln("(" + fr("4", x) + ")")}'], DIFF + ' (continued)', cols=2,
     dyna=[('Translator', f'[W]Turn each power or root into a number in front: {ln(rt(f"{x} + 2"))} = ½ {ln(f"({x} + 2)")}.'),
           ('Echo', f'Say h in your own words: “2{x} plus ln 4 minus {ln(x)}”.')],
     turn='Write each derivative.'),
 blk(1, 'ijkl', [f'5 − {ln(fr("3", f"(2 − 3{x})"))}', ln(f'({ln(x)})'), ln(f'({rt(x)} + 1)<sup>2</sup>'), ln(f'({X2} + {ln(x)})')], DIFF + ' (continued)', cols=2,
     dyna=[('Roots', f'Ask why {ln(f"({ln(x)})")} still fits the rule: its inside is {ln(x)}, whose derivative is 1/{x}.'),
           ('Slicer', f'[W]Slice i into 5, ln 3 and {ln(f"(2 − 3{x})")}. Which parts are just numbers?')],
     turn='Write each derivative.'),
 blk(2, 'abc', [f'{x} {ln(x)}', f'2{X2} {ln(x)}', f'({x} − 1) {ln(x)}'], DIFF, cols=3,
     dyna=[('Bridge', f'Like a relay race: {x} runs first while {ln(x)} waits, then they swap.'),
           ('Vault', f'[W]Recall the product rule, and that {ln(x)} has derivative 1/{x}.')],
     turn='Write each derivative.'),
 blk(2, 'def', [f'5{x} {ln(X2)}', f'{X2} {ln(f"({ln(x)})")}', fr(ln(f'2{x}'), x)], DIFF + ' (continued)', cols=3,
     dyna=[('Starter', f'[W]Begin d with {ln(X2)} = 2 {ln(x)}.'),
           ('Slicer', f'Step 1: name {u} and {v}. Step 2: differentiate each. Step 3: tidy up.')],
     turn='Write each derivative.'),
 blk(2, 'ghi', [fr('4', ln(x)), fr(ln(f'(2{x} + 1)'), X2), fr(ln(f'({X3} − 1)'), f'2{x} + 3')], DIFF + ' (continued)', cols=3,
     dyna=[('Translator', f'Turn {fr("4", ln(x))} into 4({ln(x)})<sup>−1</sup> and use the chain rule.'),
           ('Roots', '[W]Ask which rule fits a fraction with ln on top: the quotient rule, with the bottom first.')],
     turn='Write each derivative as one fraction.'),
 q(3, f'A curve has equation {y} = {X2} {ln(f"3{x}")}.<br>Find the value of {DYDX} and {D2} at the point where {x} = 2.', 'Values:',
   [('Echo', f'Say what {DD2} means: differentiate {DD} once more.'),
    ('Starter', f'[W]Begin with the product rule; {ln(f"3{x}")} has derivative 1/{x}.')],
   'Write both values; leave ln in your answers.'),
 blk(4, 'abc', [ln(rt(f'3{x} + 1')), ln(fr('1', f'(2{x} − 5)')), ln(f'[{x}({x} − 5)<sup>4</sup>]')],
     f'Use the laws of logarithms to help differentiate these expressions with respect to {x}.', cols=3,
     dyna=[('Translator', '[W]Turn each log of a product, quotient or power into a sum and difference of simple logs.'),
           ('Slicer', 'Step 1: split with the laws. Step 2: differentiate each ln. Step 3: leave it as a sum.')],
     turn='Write each derivative.'),
 blk(4, 'def', [ln(f'({fr(f"2{x} + 1", f"{x} − 1")})'), ln(f'({fr(f"2 − {x}", X2)})'), ln(f'[{fr(f"{x}({x} + 1)", f"{x} + 2")}]')],
     'Use the laws of logarithms to help differentiate these expressions with respect to <i>x</i>. (continued)', cols=3,
     dyna=[('Roots', f'Ask why splitting first is easier: each piece is just {ln(f"({a}{x} + {b})")}.'),
           ('Echo', f'[W]Say e as “{ln(f"(2 − {x})")} minus 2 {ln(x)}”.')],
     turn='Write each derivative.'),
 blk(4, 'ghi', [ln(f'[{fr(f"2{x} + 3", f"({x} − 5)({x} + 1)")}]'), ln(f'[{fr("2", f"({x} + 3)<sup>2</sup>({x} − 1)")}]'), ln(f'[{fr(f"({x} + 1)(2{x} − 3)", f"{x}({x} − 1)")}]')],
     'Use the laws of logarithms to help differentiate these expressions with respect to <i>x</i>. (continued)', cols=3,
     dyna=[('Vault', f'[W]Recall: ln({a}/{b}) = ln {a} − ln {b} and ln <i>ab</i> = ln {a} + ln {b}.'),
           ('Bridge', 'Like unpacking a parcel: open the box before you sort what is inside.')],
     turn='Write each derivative.'),
 dict(n=5, text=f'Find {DYDX} for each of the following.', cols=3, part_label='dy/dx =',
      parts=[('a', f'{y} = log<sub>3</sub>{x}'), ('b', f'{y} = log<sub>2</sub>{X2}'), ('c', f'{y} = log<sub>4</sub>(5{x} − 1)')],
      dyna=[('Vault', f'[W]Recall the change of base: log<sub>3</sub>{x} = {ln(x)} ÷ ln 3.'),
            ('Roots', 'Ask why ln 3 stays in the answer: it is a number, about 1.10.')],
      turn='Write each derivative.'),
 dict(n=6, text=f'Find {DYDX} for each of the following.', cols=3, part_label='dy/dx =',
      parts=[('a', f'{E(y)} = 4{X2} − 1'), ('b', f'{E(y)} = 5{X3} − 2{x}'), ('c', f'{E(y)} = ({x} + 3)({x} − 4)')],
      dyna=[('Translator', f'[W]Turn {E(y)} = 4{X2} − 1 into {y} = {ln(f"(4{X2} − 1)")}.'),
            ('Starter', 'Begin c by splitting the log of the product into two logs.')],
      turn='Write each derivative.'),
 q(7, f'A curve has equation {x} = {fr("1", "2")}[{E(f"{y}(3{x} + 7)")} + 1].<br>Find the value of {DYDX} when {x} = 1.', f'{DD} =',
   [('Slicer', '[W]Step 1: get the e-power on its own. Step 2: take ln of both sides. Step 3: make y the subject, then differentiate.'),
    ('Bridge', 'Like opening two locks: first undo the ½ and the + 1, then undo the e.')],
   'Write the value.'),
]
check_skills(Q)
SPOT = None
SUPP = []
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5, 6], False, 'space'), ('questions', [7, 8], False, 'space'), ('questions', [9, 10], False, 'space'),
         ('questions', [11, 12, 13], False, 'spaceqr')]
