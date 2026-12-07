"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.2 (indefinite integrals).
Source: Coursebook Chapter 15, Exercise 15.2 (p. 376), read from the scan on 1 Dec 2026. Section 15.2 (pp. 375-376) teaches the
notation ∫ f(x) dx, the indefinite integral, ∫ x^n dx = x^(n+1)/(n+1) + c (n != -1), ∫ k f(x) dx = k ∫ f(x) dx and
∫ [f(x) ± g(x)] dx = ∫ f(x) dx ± ∫ g(x) dx, with Worked example 4 (expand first; divide by x sqrt x first).
Blocks (5): Q 1 a–f; Q 2 a–c, d–f; Q 3 a–c, d–f.
Answers (checked with SymPy and by hand, never printed; + c each time):
Q1 a x^8/2  b 2x^6  c -1/x^2  d -4/x  e 6 sqrt x  f -4/x^(3/2)
Q2 a x^3/3 + 7x^2/2 + 10x  b 2x^3/3 + x^2/2 - 3x  c x^3/3 - 5x^2 + 25x  d x^2/2 + 4x^(3/2) + 9x  e x^4/4 - 2x^3/3 + x^2/2
   f 3x^(7/3)/7 - 3x^(4/3)
Q3 a x + 5/x  b x^2/4 + 2/x^2  c -1/(3x) - 1/(3x^2) - 1/(9x^3)  d 2x^2 - 6 sqrt x  e 2x^(5/2)/5 - 2/x^(5/2)
   f x^2/2 - 6/x - 9/(4x^4)
Supplementary (7 of 74 in "7 Indefinite Integral Obj.pdf"; both rules met; the bank's 6-digit Qb Ids are cut off at the page edge
of the scan, so the bank's Source reference is printed instead). Easier to harder:
 XII-M-integration-Q3 C ~ Q 1;  XII-M-integration-Q2 B (x^3/3 - x) ~ Q 2;  XII-M-integration-Q9 A ~ Q 2 f;
 XII-M-integration-Q6 A (x^2/2 + 5x + 4/x) ~ Q 3 a;  XII-M-integration-Q7 A ~ Q 3 d;  XII-M-integration-Q10 B ~ Q 2 f;
 XII-M-integration-Q8 C (x^3/3 + x: factorise the top as (x - 1)(x^2 + 1)) ~ Q 3, a little beyond (factorising a cubic).
Left out: Q5 (needs 1/x, Section 15.6, used there), Q1 and Q4 (e^x, used in 15.4), substitution and trig-identity questions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=234, exercise='Exercise 15.2', lecture_label='Exercise 15.2', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.2', 3, 'Indefinite integrals'))
FE = 'Find each of the following.'
L = 'Answer:'
KNOW = [
    f'<b>The notation:</b> {I(pw(x, n))} = {fr("1", f"{n} + 1")}{pw(x, f"{n} + 1")} + <i>c</i>, for {n} ≠ −1.',
    f'<b>Constants come out:</b> {I(f"<i>k</i>f({x})")} = <i>k</i> {I(f"f({x})")}.',
    '<b>Term by term:</b> integrate a sum or a difference one term at a time.',
    f'<b>Simplify first:</b> expand brackets and divide each term, using the index laws (Chapter 2).',
]
BARS = [
    ('Polynomial Functions', 'expand the brackets first', 2, '#007ea2', 'Q 2'),
    ('Rational Functions', 'divide each term first', 2, '#05ccab', 'Q 3'),
    ('Indefinite Integral', 'the ∫ notation', 1, '#05ccab', 'Q 1'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 5 question blocks'
ALSO = ['Index laws · Q 1, 2 d, f, 3', 'Expanding brackets · Q 2, 3 c, f', 'Roots as powers · Q 1 e, f, 2 d, f, 3 d–f']
ROUTINE = [('TIDY', 'Expand or divide until each term is a power.'), ('POWERS', f'Write roots and fractions as {pw(x, n)}.'),
           ('INTEGRATE', 'Raise each power by 1 and divide.'), ('ADD c', 'Finish with + c.')]
WATCH_SUB = 'The integral sign works on the whole expression: tidy it before you start.'
WATCH = [
    ('Q 1 c, d, f', 'A negative power still goes up by 1.', f'{pw(x, "−3")} becomes {pw(x, "−2")}, divided by −2.'),
    ('Q 2', 'Expand first: you cannot integrate each bracket on its own.', f'({x} + 2)({x} + 5) = {X2} + 7{x} + 10.'),
    ('Q 3', 'Divide every term on top by the bottom.', f'({X2} − 5)/{X2} = 1 − 5{pw(x, "−2")}.'),
    ('Q 1 f, 3 e, f', 'Add the powers when you multiply.', f'{X2}{rt(x)} = {pw(x, "5/2")}.'),
    ('Q 1–3', 'Write + c every time.', f'{I(f"2{x}")} = {X2} + <i>c</i>.'),
]
TRYONE = dict(
    q=f'<b>Find</b> {I(fr(f"{X3} + 4", f"{x}{rt(x)}"))}.',
    opts=[], write='Answer:',
    hints=[('Translator', f'[W]Turn {x}{rt(x)} into {pw(x, "3/2")}, then divide each term on top by it.'),
           ('Slicer', 'Step 1: two terms with powers. Step 2: raise each power by 1. Step 3: divide by the new powers.'),
           ('Echo', 'Say the result back as roots if you like, but keep + c.')],
    turn='Write the integral.',
)
BEFORE = 'Read Section 15.2 of the coursebook: the three rules in the shaded boxes and Worked example 4.'
AHEAD = 'Q 3 f needs a squared bracket with fractions inside: expand it very carefully.'

Q = [
 blk(1, 'abcdef', [I(f'4{pw(x, 7)}'), I(f'12{pw(x, 5)}'), I(f'2{pw(x, "−3")}'), I(fr('4', X2)), I(fr('3', rt(x))), I(fr('6', f'{X2}{rt(x)}'))],
     FE, L, cols=3,
     dyna=[('Vault', 'Recall Section 15.1: raise the power by 1, divide by the new power. The ∫ … dx just says “integrate”.'),
           ('Translator', f'[W]Turn {fr("6", f"{X2}{rt(x)}")} into 6{pw(x, "−5/2")} before you integrate.')],
     turn='Write each integral, with + c.'),
 blk(2, 'abc', [I(f'({x} + 2)({x} + 5)'), I(f'({x} − 1)(2{x} + 3)'), I(f'({x} − 5)<sup>2</sup>')], FE, L, cols=3,
     dyna=[('Starter', '[W]Begin by expanding each bracket into three terms.'),
           ('Bridge', 'Like unpacking a box before you sort the things inside: open the brackets, then integrate each term.')],
     turn='Write each integral.'),
 blk(2, 'def', [I(f'({rt(x)} + 3)<sup>2</sup>'), I(f'{x}({x} − 1)<sup>2</sup>'), I(f'{cbrt(x)}({x} − 4)')], f'{FE[:-1]} (continued).', L, cols=3,
     dyna=[('Translator', f'[W]Turn {cbrt(x)} into {pw(x, "1/3")} and {rt(x)} into {pw(x, "½")} after expanding.'),
           ('Roots', f'Ask why ({rt(x)} + 3)<sup>2</sup> has a middle term: (<i>a</i> + <i>b</i>)<sup>2</sup> = <i>a</i><sup>2</sup> + 2<i>ab</i> + <i>b</i><sup>2</sup>.')],
     turn='Write each integral.'),
 blk(3, 'abc', [I(fr(f'{X2} − 5', X2)), I(fr(f'{pw(x, 4)} − 8', f'2{X3}')), I(fr(f'({x} + 1)<sup>2</sup>', f'3{pw(x, 4)}'))], FE, L, cols=3,
     dyna=[('Slicer', 'Step 1: expand the top if needed. Step 2: divide each term by the bottom. Step 3: integrate.'),
           ('Echo', f'[W]Say a in your own words: “1 minus 5 over {x} squared”.')],
     turn='Write each integral.'),
 blk(3, 'def', [I(fr(f'4{X2} − 3{rt(x)}', x)), I(fr(f'{pw(x, 5)} + 5', f'{X3}{rt(x)}')), I(f'({rt(x)} + {fr("3", f"{X2}{rt(x)}")})<sup>2</sup>')],
     f'{FE[:-1]} (continued).', L, cols=3,
     dyna=[('Vault', f'[W]Recall the index laws: {rt(x)} ÷ {x} = {pw(x, "−½")} and {X3}{rt(x)} = {pw(x, "7/2")}.'),
           ('Starter', 'Begin f by squaring the bracket: three terms, and the middle one is simple.')],
     turn='Write each integral.'),
]
check_skills(Q)
SPOT = None
def o4(a_, b_, c_, d_='NONE'): return [a_, b_, c_, d_]
SUPP = [
 dict(n=1, qid='XII-M-integration-Q3', raw=True, text=f'{I(f"(<i>a</i>{X2} + <i>b</i>{x} + <i>c</i>)")} =',
      opts=o4(f'(<i>a</i>{X3}/5) + (<i>b</i>{X2}/3) + <i>c</i>{x} + C', f'(<i>a</i>{X3}/7) + (<i>b</i>{X3}/3) + <i>c</i>{x} + C', f'(<i>a</i>{X3}/3) + (<i>b</i>{X2}/2) + <i>c</i>{x} + C'),
      hint=[('Slicer', 'Integrate one term at a time; a, b and c are just numbers that wait in front.'),
            ('Vault', f'Recall: {X2} becomes {X3}/3 and {x} becomes {X2}/2.')]),
 dict(n=2, qid='XII-M-integration-Q2', raw=True, text=f'{I(f"{X2}(1 − {fr(1, X2)})")} =',
      opts=o4(f'({X3}/4) − {x} + C', f'({X3}/3) − {x} + C', f'({X3}/7) − 2{x} + C'),
      hint=[('Starter', 'Begin by multiplying out: the bracket becomes two simple terms.'),
            ('Roots', f'Ask why {X2} × {fr(1, X2)} is 1: it is {pw(x, "0")}, which integrates to {x}.')]),
 dict(n=3, qid='XII-M-integration-Q9', raw=True, text=f'{I(f"(1 − {x}){rt(x)}")} =',
      opts=o4(f'{fr(2, 3)}{pw(x, "3/2")} − {fr(2, 5)}{pw(x, "5/2")} + C', f'{fr(2, 7)}{pw(x, "3/2")} − {fr(2, 5)}{pw(x, "5/2")} + C', f'{fr(2, 3)}{pw(x, "3/2")} + {fr(2, 5)}{pw(x, "5/2")} + C'),
      hint=[('Translator', f'Turn the product into powers: {pw(x, "½")} − {pw(x, "3/2")}.'),
            ('Vault', 'Recall: dividing by 3/2 is the same as multiplying by 2/3.')]),
 dict(n=4, qid='XII-M-integration-Q6', raw=True, text=f'{I(fr(f"{X3} + 5{X2} − 4", X2))} =',
      opts=o4(f'({X2}/2) + 5{x} + (4/{x}) + C', f'({X2}/2) + 5{x} − (3/{x}) + C', f'({X2}/3) − 3{x} − (4/{x}) + C'),
      hint=[('Slicer', f'Divide each of the three terms by {X2}, then integrate each one.'),
            ('Echo', f'Say the last term in your own words: “minus 4 times {x} to the power −2”.')]),
 dict(n=5, qid='XII-M-integration-Q7', raw=True, text=f'{I(fr(f"{X3} + 3{x} + 4", rt(x)))} =',
      opts=o4(f'{fr(2, 7)}{pw(x, "7/2")} + 2{pw(x, "3/2")} + 8{rt(x)} + C', f'{fr(2, 5)}{pw(x, "7/2")} − 2{pw(x, "3/2")} + 8{rt(x)} + C', f'{fr(3, 7)}{pw(x, "7/2")} − 2{pw(x, "3/2")} + 7{rt(x)} + C'),
      hint=[('Translator', f'Turn ÷ {rt(x)} into × {pw(x, "−½")}: the powers become 5/2, ½ and −½.'),
            ('Roots', 'Ask why you can rule options out from signs: every term on top is positive.')]),
 dict(n=6, qid='XII-M-integration-Q10', raw=True, text=f'{I(f"{rt(x)}(3{X2} + 2{x} + 3)")} =',
      opts=o4(f'{fr(2, 7)}{pw(x, "7/2")} + 2{pw(x, "3/2")} + 8{rt(x)} + C', f'{fr(6, 7)}{pw(x, "7/2")} + {fr(4, 5)}{pw(x, "5/2")} + 2{pw(x, "3/2")} + C', f'{fr(3, 7)}{pw(x, "7/2")} − {fr(4, 5)}{pw(x, "5/2")} + 2{pw(x, "3/2")} + C'),
      hint=[('Starter', f'Begin by multiplying {pw(x, "½")} into each term of the bracket.'),
            ('Slicer', 'Step 1: three powers. Step 2: raise each by 1. Step 3: divide by the new powers.')]),
 dict(n=7, qid='XII-M-integration-Q8', raw=True, text=f'{I(fr(f"{X3} − {X2} + {x} − 1", f"{x} − 1"))} =',
      opts=o4(f'({pw(x, 5)}/3) + {x} + C', f'({pw(x, 5)}/3) − 2{x} + C', f'({X3}/3) + {x} + C'),
      hint=[('Roots', f'Ask why the top might share a factor with {x} − 1: try {x} = 1 in the top.'),
            ('Slicer', f'Step 1: group the top as {X2}({x} − 1) + ({x} − 1). Step 2: cancel. Step 3: integrate.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'spaceqr'),
         ('supp', [1, 2, 3], True, 'space'), ('supp', [4, 5, 6, 7], False, 'howdid')]
