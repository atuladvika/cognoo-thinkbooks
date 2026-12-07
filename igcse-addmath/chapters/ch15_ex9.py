"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.9 (further definite integration).
Source: Coursebook Chapter 15, Exercise 15.9 (pp. 394-395), read from the scan on 1 Dec 2026. Section 15.9 (pp. 393-394) uses
"integration is the reverse of differentiation" with limits: Worked example 17 (3x/sqrt(x^2 + 5), hence 2/5) and Worked example 18
(x cos 2x, hence (3 sqrt3 - pi)/12, by rearranging).
Blocks (8): Q 1 to Q 8, each with parts a and b.
Answers (checked with SymPy and by hand, never printed):
Q1 a 3x/sqrt(2x - 1)  b 16/3   Q2 a 2(3x^2 + 2)/sqrt(3x^2 + 4)  b 4   Q3 a -2x/(x^2 + 5)^2  b 1/9
Q4 a (3x + 2)/(2(3x + 4)^(3/2))  b 2   Q5 a shown  b sqrt2 pi/20   Q6 a sin x + x cos x  b pi/2 - 1
Q7 a 2x ln x + x  b e^2 + 1   Q8 a sin 3x + 3x cos 3x  b pi/18 - 1/9
Supplementary: none. No bank question uses a "hence" with limits that stays within Sections 15.1 to 15.9."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=290, exercise='Exercise 15.9', lecture_label='Exercise 15.9', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.9', 8, 'Further definite integration'))
HE = 'Hence evaluate'
YD = 'Derivative:'
P2, P4, P6 = fr('π', '2'), fr('π', '4'), fr('π', '6')
KNOW = [
    f'<b>Reverse a derivative:</b> if {DXF}[F({x})] = f({x}), then {DI(a, b, f"f({x})")} = F({b}) − F({a}).',
    f'<b>Multiples:</b> if f({x}) is <i>k</i> times part a’s answer, divide by <i>k</i> before you substitute.',
    '<b>Rearrange:</b> move a term you can integrate directly to the other side (Worked example 18).',
    '<b>Exact values:</b> ln 1 = 0, ln e = 1, sin(π/2) = 1, cos(π/4) = √2/2.',
]
BARS = [
    ('Products and Quotients', 'roots and powers, then hence', 4, '#007ea2', 'Q 1–4'),
    ('Trigonometric Functions', 'x sin x, x cos x, x/cos x', 3, '#05ccab', 'Q 5, 6, 8'),
    ('Logarithmic Functions', f'{X2} ln {x}', 1, '#05ccab', 'Q 7'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 8 question blocks'
ALSO = ['Product rule · Q 1, 2, 6–8', 'Quotient rule · Q 4, 5', 'Chain rule · Q 1–4', 'Definite integrals · Q 1–8']
ROUTINE = [('DIFFERENTIATE', 'Do part a carefully.'), ('MATCH', 'Write b as k × part a, or rearrange.'),
           ('SUBSTITUTE', 'Top limit minus bottom limit.'), ('EXACT', 'Keep surds, π, e and ln.')]
WATCH_SUB = 'Find the link between part a and part b before you put in any limits.'
WATCH = [
    ('Q 1–4', 'Find the multiple k first.', f'If {DD} = 3{x}/{rt(f"2{x} − 1")}, divide by 3.'),
    ('Q 6, 7, 8', 'Rearrange: integrate the easy term separately.', f'{DI("0", P2, f"{x} {cos(x)}")}: sin x is easy.'),
    ('Q 3', 'Watch the sign of the derivative.', f'{DXF}({fr("1", f"{X2} + 5")}) is negative.'),
    ('Q 5, 6, 8', 'Radians and exact trig values.', f'cos({P4}) = √2/2.'),
    ('Q 7', 'Use ln 1 = 0 and ln e = 1.', f'[{X2} ln {x}] from 1 to e = e<sup>2</sup>.'),
]
TRYONE = dict(
    q=f'<b>Given that</b> {DXF}({x}{E(x)}) = {E(x)}({x} + 1), <b>evaluate</b> {DI("0", "1", f"{E(x)}({x} + 1)")}.',
    opts=[], write='Value:',
    hints=[('Vault', '[W]Recall: the integral of a derivative gives back the function.'),
           ('Slicer', 'Step 1: write [x eˣ] with limits 0 and 1. Step 2: top minus bottom.'.replace('eˣ', f'{E(x)}')),
           ('Echo', 'Say e⁰ = 1 and e¹ = e aloud as you substitute.'.replace('e⁰', 'e<sup>0</sup>').replace('e¹', 'e<sup>1</sup>'))],
    turn='Write the value.',
)
BEFORE = 'Read Section 15.9 of the coursebook: Worked examples 17 and 18.'
AHEAD = 'Q 6, 7 and 8 are Challenge questions: each needs a rearrangement, as in Worked example 18.'
def two(n_, a_, b_, la, dyna, turn, head=''):
    return dict(n=n_, text=head, cols=1, parts=[('a', a_, la), ('b', b_, 'Value:')], dyna=dyna, turn=turn)
CQ = '<b>CHALLENGE QUESTION</b>'
Q = [
 two(1, f'Given that {y} = ({x} + 1){rt(f"2{x} − 1")}, find {DYDX}.', f'{HE} {DI("1", "5", fr(x, rt(f"2{x} − 1")))}.', YD,
     [('Vault', 'Recall the product rule, then put the two terms over one root.'),
      ('Translator', '[W]Turn b into a multiple of part a: divide part a’s answer by 3.')], 'Write a, then the value of b.'),
 two(2, f'Given that {y} = {x}{rt(f"3{X2} + 4")}, find {DYDX}.', f'{HE} {DI("0", "2", fr(f"3{X2} + 2", rt(f"3{X2} + 4")))}.', YD,
     [('Starter', 'Begin with the product rule; the root needs the chain rule.'),
      ('Echo', '[W]Say how b compares with a: a has a 2 in front of 3x² + 2.'.replace('3x²', '3x<sup>2</sup>'))], 'Write a, then the value of b.'),
 two(3, f'Given that {y} = {fr("1", f"{X2} + 5")}, find {DYDX}.', f'{HE} {DI("1", "2", fr(f"4{x}", f"({X2} + 5)<sup>2</sup>"))}.', YD,
     [('Roots', '[W]Ask why b gives a positive value: −2 times the derivative is positive.'),
      ('Translator', 'Turn 4x into −2 × (−2x): b is −2 times part a.')], 'Write a, then the value of b.'),
 two(4, f'Given that {y} = {fr(f"{x} + 2", rt(f"3{x} + 4"))}, find {DYDX}.', f'{HE} {DI("0", "4", fr(f"6{x} + 4", rt(f"(3{x} + 4)<sup>3</sup>")))}.', YD,
     [('Slicer', 'Step 1: the quotient rule. Step 2: one fraction over (3x + 4)^(3/2). Step 3: compare with b.'.replace('^(3/2)', '<sup>3/2</sup>')),
      ('Bridge', 'Like a price list: once you know one item, double it to find two.')], 'Write a, then the value of b.'),
 dict(n=5, text='', cols=1, parts=[('a', f'Show that {DXF}({fr(x, cos(x))}) = {fr(f"{cos(x)} + {x} {sin(x)}", f"cos<sup>2</sup>{x}")}.', 'Shown by:'),
                                  ('b', f'{HE} {DI("0", P4, fr(f"{cos(x)} + {x} {sin(x)}", f"5 cos<sup>2</sup>{x}"))}.', 'Value:')],
      dyna=[('Vault', '[W]Recall: the 5 in b’s denominator means ⅕ of part a’s function.'.replace('⅕', '1/5')),
            ('Starter', 'Begin b by writing [x / cos x] with limits 0 and π/4.')], turn='Show a, then write the value of b.'),
 two(6, f'Find {DXF}({x} {sin(x)}).', f'{HE} {DI("0", P2, f"{x} {cos(x)}")}.', YD,
     [('Slicer', 'Step 1: part a gives two terms. Step 2: integrate both with limits. Step 3: move the sin term across.'),
      ('Roots', '[W]Ask why you can rearrange: sin x has an integral you already know.')], 'Write a, then the value of b.', CQ),
 two(7, f'Find {DXF}({X2} {ln(x)}).', f'{HE} {DI("1", "e", f"4{x} {ln(x)}")}.', YD,
     [('Translator', '[W]Turn 4x ln x into 2 × (2x ln x): part a’s first term.'),
      ('Echo', 'Say the extra term from part a: x, which you can integrate directly.')], 'Write a, then the value of b.', CQ),
 two(8, f'Given that {y} = {x} {sin(f"3{x}")}, find {DYDX}.', f'{HE} {DI("0", P6, f"{x} {cos(f"3{x}")}")}.', YD,
     [('Bridge', 'Like Q 6 with a 3 inside: the same steps, with the 3 to divide by.'),
      ('Vault', '[W]Recall: sin(π/2) = 1 and cos(π/2) = 0.')], 'Write a, then the value of b.', CQ),
]
check_skills(Q)
SPOT = None
SUPP = []
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7], False, 'space'), ('questions', [8], False, 'spaceqr')]
