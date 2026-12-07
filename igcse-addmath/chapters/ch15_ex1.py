"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.1 (differentiation reversed).
Source: Coursebook Chapter 15, Exercise 15.1 (pp. 374-375), read from the scan on 1 Dec 2026. Section 15.1 (pp. 371-374) teaches
the reverse of the power rule (if dy/dx = x^n then y = x^(n+1)/(n+1) + c, n != -1), the constant of integration, rewriting roots and
fractions as powers and expanding first (Worked examples 1 and 2), and using a point to find c (Worked example 3).
Blocks (11): Q 1 a–f; Q 2 a–d; Q 3 a–d, e–h; Q 4; Q 5; Q 6; Q 7; Q 8; Q 9; Q 10.
Answers (checked with SymPy and by hand, never printed):
Q1 a 12x^5/5 + c  b 5x^9/9 + c  c 7x^4/4 + c  d -2/x^2 + c  e -1/(2x) + c  f 6 sqrt x + c
Q2 a x^7 + 2x^5/5 + 3x + c  b x^6/3 - 3x^4/4 + 5x^2/2 + c  c -1/x^3 + 15/x + x^2/2 + c  d -2/x^9 - 1/x^6 - 2x + c
Q3 a x^3 - 3x^2 + c  b 4x^5/5 - x^3 + c  c x^3/3 + 8x^(5/2)/5 + 2x^2 + c  d x^4/4 + x^3/3 - 6x^2 + c  e x^3/6 + 3/(2x) + c
   f -2/x + 5/(2x^2) - 1/x^3 + c  g x^4/8 - 2x - 1/(2x) + c  h 6x^(5/2)/5 - 2x^(3/2)/3 - 20 sqrt x + c
Q4 y = x^3 - 2x^2 + x + 5   Q5 y = 2x^3 - 3x^2 - 4   Q6 y = x^2 - 6/x + 3   Q7 y = 2x^(3/2)/3 - 4x + 8 sqrt x + 8
Q8 k = 6: y = 2x^3 - x^2 + 5   Q9 a y = 2x^3 - 6x^2 + 8x + 1  b dy/dx = 6(x - 1)^2 + 2 >= 2   Q10 k = 4: y = 2x^2 - 5x + 1
Supplementary (2 of 74 in "7 Indefinite Integral Obj.pdf"; both rules met; the bank's 6-digit Qb Ids are cut off at the page edge
of the scan (only "10453..." shows), so the bank's Source reference is printed instead):
 XII-M-integration-Q16 C ((2/3)x^(3/2) + 2x^(1/2) + C) ~ Q 1 f;  XII-M-integration-Q17 A (x^4 + 1/x^3 - 129/8) ~ Q 4 to 7
 (options b and d are printed the same in the bank; the answer is a).
Left out: every other bank question uses the integral sign (Section 15.2) or substitution."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=226, exercise='Exercise 15.1', lecture_label='Exercise 15.1', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.1', 10, 'Differentiation reversed'))
YT = f'{y} ='
def dy(e): return f'{DYDX} = {e}'
CURVE = 'A curve is such that'
PASS = 'Given that the curve passes through the point'
KNOW = [
    f'<b>Reverse the power rule:</b> if {DD} = {pw(x, n)}, then {y} = {fr(pw(x, f"{n} + 1"), f"{n} + 1")} + <i>c</i>, for {n} ≠ −1.',
    '<b>The constant <i>c</i>:</b> many curves share one gradient, so always add + <i>c</i>.',
    f'<b>Powers first:</b> {fr("1", X3)} = {pw(x, "−3")} and {rt(x)} = {pw(x, "½")} (Chapter 2).',
    f'<b>A point fixes <i>c</i>:</b> put its {x} and {y} into the equation and solve for <i>c</i>.',
]
BARS = [
    ('Equation of a curve', 'from its gradient and a point', 6, '#007ea2', 'Q 4–9'),
    ('Indefinite Integral', 'reverse the power rule', 4, '#05ccab', 'Q 1–3'),
    ('Tangents and Normals', 'gradient from a normal', 1, '#05ccab', 'Q 10'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 11 question blocks'
ALSO = ['Index laws · Q 1–3, 7', 'Expanding brackets · Q 3, 5, 7', 'Simultaneous equations · Q 8', 'Second derivative · Q 9']
ROUTINE = [('REWRITE', f'Make every term a power of {x}.'), ('RAISE', 'Add 1 to each power.'),
           ('DIVIDE', 'Divide by the new power.'), ('ADD c', 'Then use a point to find c.')]
WATCH_SUB = f'Get every term into the form <i>k</i>{pw(x, n)} before you integrate.'
WATCH = [
    ('Q 1, 2', 'Rewrite a fraction as a negative power first.', f'{fr("4", X3)} = 4{pw(x, "−3")}; −3 + 1 = −2.'),
    ('Q 1–3', 'Never forget + c.', f'{y} = {x}<sup>2</sup> + <i>c</i>, not just {x}<sup>2</sup>.'),
    ('Q 3, 7', 'Expand or divide first: there is no product rule here.', f'{x}({x} − 2) = {X2} − 2{x}.'),
    ('Q 4–8', f'Find <i>c</i> from the point before you write the answer.', f'Put {x} and {y} in, then solve for <i>c</i>.'),
    ('Q 9, 10', 'Integrate twice for a second derivative; a normal gives −1/m.', 'Normal gradient −½ means tangent gradient 2.'),
]
TRYONE = dict(
    q=f'<b>A curve is such that</b> {DD} = 4{X3} − 2. <b>The curve passes through</b> (1, 3). <b>Find the equation of the curve.</b>',
    opts=[], write='Equation:',
    hints=[('Vault', f'[W]Recall: raise each power by 1, divide by the new power, and add + <i>c</i>.'),
           ('Slicer', f'Step 1: integrate to get {y}. Step 2: put in (1, 3). Step 3: solve for <i>c</i>.'),
           ('Roots', 'Ask why a point is needed: without it, c could be any number.')],
    turn='Write the equation of the curve.',
)
BEFORE = 'Read Section 15.1 of the coursebook: the rule in the shaded box and Worked examples 1, 2 and 3.'
AHEAD = 'Q 8 needs two equations for k and c; Q 9 asks you to integrate twice.'

Q = [
 blk(1, 'abcdef', [dy(f'12{pw(x, 4)}'), dy(f'5{pw(x, 8)}'), dy(f'7{X3}'), dy(fr('4', X3)), dy(fr('1', f'2{X2}')), dy(fr('3', rt(x)))],
     f'Find {y} in terms of {x} for each of the following.', YT, cols=3,
     dyna=[('Vault', 'Recall the rule: add 1 to the power, then divide by the new power. Add + c.'),
           ('Translator', f'[W]Turn {fr("4", X3)} into 4{pw(x, "−3")} and {fr("3", rt(x))} into 3{pw(x, "−½")} before you start.')],
     turn=f'Write {y} for each part.'),
 blk(2, 'abcd', [dy(f'7{pw(x, 6)} + 2{pw(x, 4)} + 3'), dy(f'2{pw(x, 5)} − 3{X3} + 5{x}'), dy(f'{fr("3", pw(x, 4))} − {fr("15", X2)} + {x}'),
                 dy(f'{fr("18", pw(x, 10))} + {fr("6", pw(x, 7))} − 2')],
     f'Find {y} in terms of {x} for each of the following.', YT, cols=2,
     dyna=[('Slicer', 'Slice each into its terms. Integrate one term at a time; a number on its own gains an x.'),
           ('Echo', f'[W]Say c in your own words: “3 times {x} to the power −4, minus 15 times {x} to the power −2, plus {x}”.')],
     turn=f'Write {y} for each part.'),
 blk(3, 'abcd', [dy(f'3{x}({x} − 2)'), dy(f'{X2}(4{X2} − 3)'), dy(f'({x} + 2{rt(x)})<sup>2</sup>'), dy(f'{x}({x} − 3)({x} + 4)')],
     f'Find {y} in terms of {x} for each of the following.', YT, cols=2,
     dyna=[('Starter', '[W]Begin by multiplying out the brackets. Only then integrate.'),
           ('Roots', 'Ask why you cannot integrate each bracket on its own: integration has no product rule.')],
     turn=f'Write {y} for each part.'),
 blk(3, 'efgh', [dy(fr(f'{pw(x, 5)} − 3{x}', f'2{X3}')), dy(fr(f'(2{x} − 3)({x} − 1)', pw(x, 4))), dy(fr(f'{pw(x, 5)} − 4{X2} + 1', f'2{X2}')),
                 dy(fr(f'(3{x} + 5)({x} − 2)', rt(x)))],
     f'Find {y} in terms of {x} (continued).', YT, cols=2,
     dyna=[('Slicer', 'Step 1: expand the top. Step 2: divide each term by the bottom. Step 3: integrate.'),
           ('Translator', f'[W]Turn ÷ {rt(x)} into × {pw(x, "−½")}, so {x} ÷ {rt(x)} = {pw(x, "½")}.')],
     turn=f'Write {y} for each part.'),
 q(4, f'{CURVE} {DYDX} = 3{X2} − 4{x} + 1.<br>{PASS} (0, 5) find the equation of the curve.', 'Equation:',
   [('Starter', f'Begin by integrating to get {y} with + <i>c</i>.'),
    ('Translator', f'[W]Turn “passes through (0, 5)” into: when {x} = 0, {y} = 5.')], 'Write the equation.'),
 q(5, f'{CURVE} {DYDX} = 6{x}({x} − 1).<br>{PASS} (1, −5) find the equation of the curve.', 'Equation:',
   [('Vault', '[W]Recall Q 3: expand the bracket before you integrate.'),
    ('Echo', 'Say what the point tells you: the curve’s height is −5 when x is 1.')], 'Write the equation.'),
 q(6, f'{CURVE} {DYDX} = {fr(f"2{X3} + 6", X2)}.<br>{PASS} (−1, 10), find the equation of the curve.', 'Equation:',
   [('Slicer', f'Step 1: split into 2{x} + 6{pw(x, "−2")}. Step 2: integrate. Step 3: use (−1, 10).'),
    ('Roots', f'[W]Ask why the sign needs care: 6{pw(x, "−1")} ÷ (−1) gives −6/{x}.')], 'Write the equation.'),
 q(7, f'{CURVE} {DYDX} = {fr(f"(2 − {rt(x)})<sup>2</sup>", rt(x))}.<br>{PASS} (9, 14), find the equation of the curve.', 'Equation:',
   [('Translator', f'[W]Turn the top into 4 − 4{rt(x)} + {x}, then divide each term by {pw(x, "½")}.'),
    ('Starter', f'Begin with the three powers: {pw(x, "−½")}, {pw(x, "0")} and {pw(x, "½")}. {rt("9")} = 3 helps later.')], 'Write the equation.'),
 q(8, f'{CURVE} {DYDX} = <i>k</i>{X2} − 2{x} where <i>k</i> is a constant.<br>{PASS}s (1, 6) and (−2, −15) find the equation of the curve.', 'Equation:',
   [('Bridge', 'Like two clues in a puzzle: two points give two equations for two unknowns, k and c.'),
    ('Slicer', f'Step 1: integrate with <i>k</i> and <i>c</i>. Step 2: put in each point. Step 3: solve the pair.')], 'Write k, c and the equation.'),
 dict(n=9, text=f'{CURVE} {D2} = 12{x} − 12.<br>The gradient of the curve at the point (2, 9) is 8.', cols=1,
      parts=[('a', f'Express {y} in terms of {x}.', f'{y} ='),
             ('b', 'Show that the gradient of the curve is never less than 2.', 'Shown by:')],
      dyna=[('Vault', f'[W]Recall: integrate {D2} once to get {DD}, using gradient 8 at {x} = 2; then integrate again.'),
            ('Roots', f'Ask why b works: complete the square on {DD}; a square is never negative.')],
      turn=f'Write {y}, then show the gradient result.'),
 q(10, f'{CURVE} {DYDX} = <i>k</i>{x} − 5 where <i>k</i> is a constant.<br>The gradient of the normal to the curve at the point (2, −1) is −{fr("1", "3")}.<br>Find the equation of the curve.', 'Equation:',
   [('Translator', f'[W]Turn the normal’s gradient into the tangent’s: flip −1/3 and change its sign.'),
    ('Echo', f'Say the chain: tangent gradient at {x} = 2 gives <i>k</i>; then integrate and use (2, −1).')], 'Write k and the equation.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='XII-M-integration-Q16', raw=True,
      text=f'The anti derivative of ({rt(x)} + {fr("1", rt(x))}) equals',
      opts=[f'{fr("1", "3")}{pw(x, "1/3")} + 2{pw(x, "1/2")} + C', f'{fr("1", "3")}{pw(x, "2/3")} + 2{pw(x, "2")} + C',
            f'{fr("2", "3")}{pw(x, "3/2")} + 2{pw(x, "1/2")} + C', f'{fr("1", "3")}{pw(x, "3/2")} + 2{pw(x, "5/2")} + C'],
      hint=[('Translator', f'Turn the bracket into powers: {pw(x, "½")} + {pw(x, "−½")}. The anti derivative is what you differentiate to get them.'),
            ('Roots', 'Ask why you can check by differentiating each option: the right one gives back the bracket.')]),
 dict(n=2, qid='XII-M-integration-Q17', raw=True,
      text=f'If d/d{x} f({x}) = 4{X3} − {fr("3", pw(x, 4))} such that f(2) = 0, then f({x}) is',
      opts=[f'{pw(x, 4)} + {fr("1", X3)} − {fr("129", "8")}', f'{X3} + {fr("1", pw(x, 4))} − {fr("129", "8")}',
            f'{pw(x, 4)} + {fr("1", X3)} + {fr("129", "8")}', f'{X3} + {fr("1", pw(x, 4))} − {fr("129", "8")}'],
      hint=[('Vault', f'Recall Q 4: integrate term by term, with −3{pw(x, "−4")} becoming {pw(x, "−3")}. Add + <i>c</i>.'),
            ('Translator', f'Turn f(2) = 0 into an equation for <i>c</i>: put {x} = 2 into your answer.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5, 6], False, 'space'), ('questions', [7, 8, 9], False, 'space'), ('questions', [10, 11], False, 'spaceqr'),
         ('supp', [1, 2], True, 'howdid+space')]
