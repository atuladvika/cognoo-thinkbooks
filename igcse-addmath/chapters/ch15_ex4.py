"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.4 (integration of exponential functions).
Source: Coursebook Chapter 15, Exercise 15.4 (p. 379), read from the scan on 1 Dec 2026. Section 15.4 (p. 378) teaches
∫ e^x dx = e^x + c and ∫ e^(ax+b) dx = (1/a) e^(ax+b) + c, with Worked example 6 (e^2x, e^-7x, e^(6x-5)).
(Coursebook slip, not in a question: Section 15.4 says "In Chapter 15, you learned …"; it means Chapter 14.)
Blocks (10): Q 1 a–c, d–f, g–i; Q 2 a–c, d–f; Q 3 a–c; Q 4; Q 5; Q 6; Q 7.
Answers (checked with SymPy and by hand, never printed; + c in Q 1-3):
Q1 a e^5x/5  b e^9x/9  c 2e^(x/2)  d -e^-2x/2  e 4e^x  f e^4x/2  g e^(7x+4)/7  h -e^(5-2x)/2  i e^(6x-1)/18
Q2 a 5e^x - e^3x/3  b e^4x/4 + e^2x + x  c 9e^2x/2 + 6x - e^-2x/2  d e^x - 4e^-x  e 5e^2x/4 - e^x/2  f e^5x/5 - 2e^2x - 4e^-x
Q3 a 2e^x + 2 sqrt x  b x^3/3 - 3e^(2x+1)/2  c e^x/4 + 1/(3x)
Q4 y = e^2x - e^-x + 4   Q5 a k = -7  b y = 2x^2 + 7e^(2-x) - 5   Q6 dy/dx = 6 - 4e^-2x; y = 6x + 2e^-2x - 6
Q7 y = 6 - e^(3-2x); a k = 6 - e; b normals: at P gradient -1/2, at Q gradient -1/(2e);
   R = ((2 + e - 4e^2)/(2(1 - e)), (21/4 - 6e + e^2)/(1 - e)), about (7.23, 2.14)
Supplementary (2 of 74 in "7 Indefinite Integral Obj.pdf"; both rules met; 6-digit Qb Ids cut off in the scan, Source printed):
 XII-M-integration-Q4 A ((2/3)x^3 + e^x + C) ~ Q 3 a;  XII-M-integration-Q1 A ((4/3)e^3x + x + C) ~ Q 1 f.
Left out: e^x-substitution and partial-fraction questions (beyond Section 15.4)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=246, exercise='Exercise 15.4', lecture_label='Exercise 15.4', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.4', 7, 'Integration of exponential functions'))
CURVE = 'A curve is such that'
L = 'Answer:'
KNOW = [
    f'<b>The e rule:</b> {I(EX_)} = {EX_} + <i>c</i>. Integrating {EX_} leaves it unchanged.',
    f'<b>With ax + b:</b> {I(E(f"{a}{x} + {b}"))} = {fr("1", a)}{E(f"{a}{x} + {b}")} + <i>c</i>.',
    f'<b>Index laws:</b> {fr(E(f"2{x}"), EX_)} = {EX_} and ({EX_})<sup>2</sup> = {E(f"2{x}")} (Chapter 2).',
    f'<b>Useful values:</b> {E("0")} = 1; leave answers in terms of e.',
]
BARS = [
    ('Exponential Functions', 'e to the power ax + b', 6, '#007ea2', 'Q 1, 2, 3'),
    ('Equation of a curve', f'from {DD} or {DD2}', 3, '#05ccab', 'Q 4, 5, 6'),
    ('Tangents and Normals', 'two normals that meet', 1, '#05ccab', 'Q 7'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 10 question blocks'
ALSO = ['Index laws · Q 2, 3 c', 'Power rule · Q 3, 5', 'Integrating twice · Q 6', 'Simultaneous equations · Q 7 b']
ROUTINE = [('TIDY', 'Expand or divide into single e-powers.'), ('SPOT a', f'Read <i>a</i>, the number with {x}.'),
           ('DIVIDE', 'Same e-power, divided by a.'), ('ADD c', 'Then use a point if one is given.')]
WATCH_SUB = 'The power of e never changes when you integrate.'
WATCH = [
    ('Q 1', f'Divide by <i>a</i>; do not multiply.', f'{I(E(f"4{x}"))} = ¼{E(f"4{x}")} + <i>c</i>.'),
    ('Q 1 d, h', 'A negative a gives a negative answer.', f'{I(E(f"−2{x}"))} = −½{E(f"−2{x}")} + <i>c</i>.'),
    ('Q 2', 'Expand or divide first, using the index laws.', f'{EX_} × {E(f"2{x}")} = {E(f"3{x}")}.'),
    ('Q 2 b, c', 'A square has three terms.', f'({EX_} + 1)<sup>2</sup> = {E(f"2{x}")} + 2{EX_} + 1.'),
    ('Q 4–7', f'Use {E("0")} = 1 when you put {x} = 0 in.', f'At {x} = 0: {E(f"2{x}")} = 1.'),
]
TRYONE = dict(
    q=f'<b>Find</b> {I(f"6{E(f"3{x} − 1")}")}.',
    opts=[], write='Answer:',
    hints=[('Vault', f'[W]Recall: the e-power stays the same; divide by the number with {x}.'),
           ('Translator', 'Turn the rule into numbers: here a = 3, and the 6 waits in front.'),
           ('Roots', 'Ask why it works: differentiating would multiply by 3, so integrating divides by 3.')],
    turn='Write the integral, with + c.',
)
BEFORE = 'Read Section 15.4 of the coursebook: the two rules in the shaded box and Worked example 6.'
AHEAD = 'Q 7 joins this exercise to Chapter 12: two normals and where they meet.'

Q = [
 blk(1, 'abc', [I(E(f'5{x}')), I(E(f'9{x}')), I(E(f'{fr("1", "2")}{x}'))], 'Find', L, cols=3,
     dyna=[('Vault', f'Recall: {I(E(f"{a}{x}"))} = {fr("1", a)}{E(f"{a}{x}")} + <i>c</i>.'),
           ('Translator', f'[W]Turn c into numbers: here <i>a</i> = ½, so you divide by ½.')],
     turn='Write each integral.'),
 blk(1, 'def', [I(E(f'−2{x}')), I(f'4{EX_}'), I(f'2{E(f"4{x}")}')], 'Find (continued)', L, cols=3,
     dyna=[('Roots', '[W]Ask why d has a minus sign: dividing by −2 makes the answer negative.'),
           ('Echo', 'Say e and f in your own words: the number in front waits outside.')],
     turn='Write each integral.'),
 blk(1, 'ghi', [I(E(f'7{x} + 4')), I(E(f'5 − 2{x}')), I(f'{fr("1", "3")}{E(f"6{x} − 1")}')], 'Find (continued)', L, cols=3,
     dyna=[('Slicer', 'Step 1: find the number with x. Step 2: keep the power. Step 3: divide.'),
           ('Starter', f'Begin h by spotting <i>a</i> = −2 in 5 − 2{x}.')],
     turn='Write each integral.'),
 blk(2, 'abc', [I(f'{EX_}(5 − {E(f"2{x}")})'), I(f'({E(f"2{x}")} + 1)<sup>2</sup>'), I(f'(3{EX_} + {E(f"−{x}")})<sup>2</sup>')], 'Find', L, cols=3,
     dyna=[('Starter', '[W]Begin by expanding: each answer has two or three single e-powers.'),
           ('Vault', f'Recall the index law: {EX_} × {E(f"−{x}")} = {E("0")} = 1.')],
     turn='Write each integral.'),
 blk(2, 'def', [I(fr(f'{E(f"2{x}")} + 4', EX_)), I(fr(f'5{E(f"3{x}")} − {E(f"2{x}")}', f'2{EX_}')), I(fr(f'({E(f"4{x}")} − 2{EX_})<sup>2</sup>', E(f'3{x}')))],
     'Find (continued)', L, cols=3,
     dyna=[('Translator', f'[W]Turn ÷ {EX_} into × {E(f"−{x}")}: subtract the powers.'),
           ('Slicer', 'Step 1: expand the top. Step 2: divide each term. Step 3: integrate each e-power.')],
     turn='Write each integral.'),
 blk(3, 'abc', [I(f'(2{EX_} + {fr("1", rt(x))})'), I(f'({X2} − 3{E(f"2{x} + 1")})'), I(fr(f'3{X2}{E(f"2{x}")} − 4{EX_}', f'12{X2}{EX_}'))], 'Find', L, cols=3,
     dyna=[('Bridge', 'Like a toolbox with two tools: use the power rule for x-terms and the e rule for e-terms.'),
           ('Echo', f'[W]Say c split into two fractions: ¼{EX_} and −⅓{pw(x, "−2")}.'.replace('⅓', '1/3'))],
     turn='Write each integral.'),
 q(4, f'{CURVE} {DYDX} = 2{E(f"2{x}")} + {E(f"−{x}")}.<br>Given that the curve passes through the point (0, 4), find the equation of the curve.', 'Equation:',
   [('Starter', 'Begin by integrating each term with the e rule, then add c.'),
    ('Vault', f'[W]Recall: at {x} = 0 every e-power is 1.')], 'Write the equation.'),
 dict(n=5, text=f'{CURVE} {DYDX} = <i>k</i>{E(f"2 − {x}")} + 4{x}, where <i>k</i> is a constant.<br>At the point (2, 10) the gradient of the curve is 1.', cols=2,
      parts=[('a', 'Find the value of <i>k</i>.', '<i>k</i> ='), ('b', 'Find the equation of the curve.', 'Equation:')],
      dyna=[('Translator', f'[W]Turn “gradient 1 at {x} = 2” into {DD} = 1 there; {E("0")} = 1.'),
            ('Slicer', 'Step 1: find k. Step 2: integrate. Step 3: use (2, 10) for c.')],
      turn='Write k and the equation.'),
 q(6, f'{CURVE} {D2} = 8{E(f"−2{x}")}.<br>Given that {DYDX} = 2 when {x} = 0 and that the curve passes through the point (1, {fr("2", E("2"))}), find the equation of the curve.', 'Equation:',
   [('Slicer', f'Step 1: integrate once and use {DD} = 2 at {x} = 0. Step 2: integrate again. Step 3: use the point.'),
    ('Roots', f'[W]Ask why there are two constants: each integration brings its own.')], 'Write the equation.'),
 dict(n=7, text=f'The point <i>P</i>({fr("3", "2")}, 5) lies on the curve for which {DYDX} = 2{E(f"3 − 2{x}")}.<br>The point <i>Q</i>(1, <i>k</i>) also lies on the curve.', cols=1,
      parts=[('a', 'Find the value of <i>k</i>.', '<i>k</i> ='),
             ('b', 'The normals to the curve at the points <i>P</i> and <i>Q</i> intersect at the point <i>R</i>. Find the coordinates of <i>R</i>.', '<i>R</i> =')],
      dyna=[('Echo', 'Say the plan: find the curve with P, then k, then two normals.'),
            ('Bridge', '[W]Like two roads leaving a hill at right angles to its slope: each normal is at right angles to the tangent.')],
      turn='Write k, then the coordinates of R.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='XII-M-integration-Q4', raw=True, text=f'{I(f"(2{X2} + {EX_})")} =',
      opts=[f'(2/3){X3} + {EX_} + C', f'(2/3){X3} + {E(f"2{x}")} + C', f'(2/5){X3} + {E(f"2{x}")} + C', 'NONE'],
      hint=[('Slicer', 'Integrate the two terms one at a time: the power rule, then the e rule.'),
            ('Vault', f'Recall: integrating {EX_} leaves {EX_}.')]),
 dict(n=2, qid='XII-M-integration-Q1', raw=True, text=f'{I(f"(4{E(f"3{x}")} + 1)")} =',
      opts=[f'(4/3){E(f"3{x}")} + {x} + C', f'(5/3){E(f"2{x}")} + {x} + C', f'(4/3){E(f"5{x}")} + {x} + C', 'NONE'],
      hint=[('Translator', 'Turn the rule into numbers: a = 3, so divide by 3; the power 3x stays.'),
            ('Echo', 'Say what the 1 becomes: integrating a number gives that number times x.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7, 8], False, 'space'), ('questions', [9, 10], False, 'spaceqr'), ('supp', [1, 2], True, 'howdid+space')]
