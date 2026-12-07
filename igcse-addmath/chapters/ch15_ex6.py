"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.6 (functions of the form 1/x and 1/(ax + b)).
Source: Coursebook Chapter 15, Exercise 15.6 (pp. 384-385), read from the scan on 1 Dec 2026. Section 15.6 (pp. 382-384) teaches
∫ 1/x dx = ln x + c (x > 0) and ∫ 1/(ax + b) dx = (1/a) ln(ax + b) + c (ax + b > 0), Worked example 9 (5/x, 6/(2x + 5),
8/(3 - 4x) with the range of validity) and the two Class discussions (why x^-1 needs ln; Raju and Sara: both answers correct,
they differ by a constant).
Blocks (10): Q 1 a–c, d–f, g–i; Q 2 a–c, d–f, g–i; Q 3; Q 4; Q 5; Q 6.
Answers (checked with SymPy and by hand, never printed; + c in Q 1, 2):
Q1 a 8 ln x  b 5 ln x  c (1/2) ln x  d (5/3) ln x  e (1/3) ln(3x + 2)  f -(1/8) ln(1 - 8x)  g (7/2) ln(2x - 1)  h -(4/3) ln(2 - 3x)
   i (1/2) ln(5x - 1)
Q2 a 7x^2/2 + x + 2 ln x  b x + 4 ln x - 4/x  c 25x - 30 ln x - 9/x  d x + ln x  e -1/(2x^3) - (5/2) ln x
   f 3x^3 - 12 ln x - 4/(3x^3)  g 5 ln x - 4/sqrt x  h 2x^(5/2)/5 - ln x  i e^3x/6 - (1/5) ln x
Q3 y = (5/2) ln(2x - 1) + 3   Q4 y = x^2 + 5 ln x - 5   Q5 y = ln(x + e) + 1
Q6 y = 3x - 2 ln x - 5; a k = 1 - 2 ln 2  b tangents y = x - 3 and y = 2x - 3 - 2 ln 2 meet at R(2 ln 2, 2 ln 2 - 3)
Supplementary (1 of 74 in "7 Indefinite Integral Obj.pdf"; both rules met; 6-digit Qb Id cut off in the scan, Source printed):
 XII-M-integration-Q5 B (x^2/2 + ln|x| - 2x + C) ~ Q 2 b; the bank writes log for ln.
Left out: 2x/(1 + x^2) and (ln x)^2/x (substitution, beyond this section)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=264, exercise='Exercise 15.6', lecture_label='Exercise 15.6', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.6', 6, 'Integration of functions of the form 1/x and 1/(ax + b)'))
CURVE = 'A curve is such that'
PASS = 'Given that the curve passes through the point'
L = 'Answer:'
AX = f'({a}{x} + {b})'
KNOW = [
    f'<b>The gap in the power rule:</b> {pw(x, "−1")} cannot use it; instead {I(fr("1", x))} = {ln(x)} + <i>c</i>, {x} &gt; 0.',
    f'<b>With ax + b:</b> {I(fr("1", f"{a}{x} + {b}"))} = {fr("1", a)} {ln(AX)} + <i>c</i>, for {a}{x} + {b} &gt; 0.',
    f'<b>Log laws:</b> ln <i>a</i> − ln <i>b</i> = ln(<i>a</i>/<i>b</i>) and {ln("e")} = 1 (Chapter 6).',
    f'<b>Tidy first:</b> divide each term by the bottom; a term in {pw(x, "−1")} gives a ln.',
]
BARS = [
    ('Logarithmic Functions', '1/x and 1/(ax + b)', 3, '#007ea2', 'Q 1'),
    ('Rational Functions', 'divide, then integrate', 3, '#05ccab', 'Q 2'),
    ('Equation of a curve', 'from its gradient and a point', 3, '#05ccab', 'Q 3, 4, 5'),
    ('Tangents and Normals', 'two tangents that meet', 1, '#05ccab', 'Q 6'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 10 question blocks'
ALSO = ['Index laws · Q 2', 'e rule · Q 2 i', 'ln e = 1 · Q 4, 5', 'Log laws · Q 5, 6']
ROUTINE = [('SPOT', f'Find any term in {pw(x, "−1")} or 1/(ax + b).'), ('ln', 'That term gives a natural log.'),
           ('DIVIDE', 'Divide by a, the number with x.'), ('CHECK', 'Is the inside of ln positive?')]
WATCH_SUB = 'The power rule fails for x to the power −1: use ln instead.'
WATCH = [
    ('Q 1, 2', f'Never write {pw(x, "0")}/0 for {pw(x, "−1")}.', f'{I(fr("5", x))} = 5 {ln(x)} + <i>c</i>.'),
    ('Q 1 e–i', 'Divide by a, the number with x.', f'{I(fr("1", f"3{x} + 2"))} = ⅓ {ln(f"(3{x} + 2)")} + <i>c</i>.'.replace('⅓', '(1/3)')),
    ('Q 1 f, h', 'A negative a gives a negative answer.', f'{fr("4", f"2 − 3{x}")}: <i>a</i> = −3.'),
    ('Q 1 c, d, i', 'Take the constant out first.', f'{fr("1", f"2{x}")} = ½ × {fr("1", x)}.'),
    ('Q 3–6', 'Use ln e = 1 and ln 1 = 0 when you find c.', f'At {x} = e: {ln("e")} = 1.'),
]
TRYONE = dict(
    q=f'<b>Find</b> {I(fr("6", f"3{x} − 2"))}, <b>for</b> {x} &gt; {fr("2", "3")}.',
    opts=[], write='Answer:',
    hints=[('Vault', f'[W]Recall: {I(fr("1", f"{a}{x} + {b}"))} = {fr("1", a)} ln({a}{x} + {b}) + <i>c</i>.'),
           ('Translator', 'Turn it into numbers: 6 waits in front and a = 3.'),
           ('Roots', 'Ask why x > 2/3 is given: ln needs 3x − 2 > 0.')],
    turn='Write the integral, with + c.',
)
BEFORE = 'Read Section 15.6 of the coursebook: the rules in the shaded box, Worked example 9 and the two Class discussions.'
AHEAD = 'Q 6 is a Challenge: k contains ln 2, and two tangents meet at R.'

Q = [
 blk(1, 'abc', [I(fr('8', x)), I(fr('5', x)), I(fr('1', f'2{x}'))], 'Find:', L, cols=3,
     dyna=[('Vault', f'Recall: {I(fr("1", x))} = {ln(x)} + <i>c</i>. A number on top waits in front.'),
           ('Translator', f'[W]Turn {fr("1", f"2{x}")} into ½ × {fr("1", x)} before you integrate.')],
     turn='Write each integral.'),
 blk(1, 'def', [I(fr('5', f'3{x}')), I(fr('1', f'3{x} + 2')), I(fr('1', f'1 − 8{x}'))], 'Find (continued):', L, cols=3,
     dyna=[('Roots', f'[W]Ask why f has a minus sign: in 1 − 8{x} the number with {x} is −8.'),
           ('Starter', 'Begin each part by writing down a, the number with x.')],
     turn='Write each integral.'),
 blk(1, 'ghi', [I(fr('7', f'2{x} − 1')), I(fr('4', f'2 − 3{x}')), I(fr('5', f'2(5{x} − 1)'))], 'Find (continued):', L, cols=3,
     dyna=[('Slicer', 'Step 1: number in front. Step 2: ln of the bracket. Step 3: divide by a.'),
           ('Echo', 'Say i in your own words: “five halves times 1 over (5x − 1)”.')],
     turn='Write each integral.'),
 blk(2, 'abc', [I(f'(7{x} + 1 + {fr("2", x)})'), I(f'(1 + {fr("2", x)})<sup>2</sup>'), I(f'(5 − {fr("3", x)})<sup>2</sup>')], 'Find:', L, cols=3,
     dyna=[('Starter', '[W]Begin b and c by squaring the bracket: three terms, and the middle one gives ln.'),
           ('Vault', f'Recall: {fr("4", X2)} = 4{pw(x, "−2")} uses the power rule, not ln.')],
     turn='Write each integral.'),
 blk(2, 'def', [I(fr(f'{x} + 1', x)), I(fr(f'3 − 5{X3}', f'2{pw(x, 4)}')), I(f'(3{x} − {fr("2", X2)})<sup>2</sup>')], 'Find (continued):', L, cols=3,
     dyna=[('Translator', f'[W]Turn each fraction into separate terms: {fr(f"{x} + 1", x)} = 1 + {fr("1", x)}.'),
           ('Roots', f'Ask why only some terms give ln: only a power of −1 does.')],
     turn='Write each integral.'),
 blk(2, 'ghi', [I(fr(f'5{x} + 2{rt(x)}', X2)), I(f'({fr(f"{X3} − {rt(x)}", f"{x}{rt(x)}")})'), I(fr(f'5{x}{E(f"4{x}")} − 2{EX_}', f'10{x}{EX_}'))], 'Find (continued):', L, cols=3,
     dyna=[('Slicer', 'Step 1: divide each term by the bottom. Step 2: spot the power −1. Step 3: integrate.'),
           ('Bridge', 'Like sorting mail: power terms, e terms and 1/x terms each go to their own rule.')],
     turn='Write each integral.'),
 q(3, f'{CURVE} {DYDX} = {fr("5", f"2{x} − 1")} for {x} &gt; 0.5.<br>{PASS} (1, 3), find the equation of the curve.', 'Equation:',
   [('Vault', '[W]Recall: at x = 1, 2x − 1 = 1 and ln 1 = 0.'),
    ('Echo', 'Say why x > 0.5 is given: 2x − 1 must be positive for ln.')], 'Write the equation.'),
 q(4, f'{CURVE} {DYDX} = 2{x} + {fr("5", x)} for {x} &gt; 0.<br>{PASS} (e, e<sup>2</sup>), find the equation of the curve.', 'Equation:',
   [('Translator', '[W]Turn the point into numbers: x = e, y = e², and ln e = 1.'),
    ('Starter', 'Begin with two terms: the power rule and the ln rule.')], 'Write the equation.'),
 q(5, f'{CURVE} {DYDX} = {fr("1", f"{x} + e")} for {x} &gt; −e.<br>{PASS} (e, 2 + ln 2), find the equation of the curve.', 'Equation:',
   [('Roots', 'Ask why e is just a number here: x + e is like x + 2.7.'),
    ('Slicer', '[W]Step 1: integrate. Step 2: put in x = e: ln(2e) = ln 2 + ln e. Step 3: find c.')], 'Write the equation.'),
 dict(n=6, text=f'<b>CHALLENGE QUESTION</b><br>The point <i>P</i>(1, −2) lies on the curve for which {DYDX} = 3 − {fr("2", x)}.<br>The point <i>Q</i>(2, <i>k</i>) also lies on the curve.', cols=1,
      parts=[('a', 'Find the value of <i>k</i>.', '<i>k</i> ='),
             ('b', 'The tangents to the curve at the points <i>P</i> and <i>Q</i> intersect at the point <i>R</i>. Find the coordinates of <i>R</i>.', '<i>R</i> =')],
      dyna=[('Echo', 'Say the plan: the curve through P, then k, then the two tangents and where they meet.'),
            ('Bridge', '[W]Like two straight roads: each tangent is a line; solve them together to find where they cross.')],
      turn='Write k, then R.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='XII-M-integration-Q5', raw=True, text=f'{I(f"({rt(x)} − {fr(1, rt(x))})<sup>2</sup>")} =',
      opts=[f'{fr(X3, 3)} + log|{x}| − 2{x} + C', f'{fr(X2, 2)} + log|{x}| − 2{x} + C', f'{fr(X3, 5)} + log|{x}| + 5{x} + C', 'NONE'],
      hint=[('Starter', f'Begin by squaring: {x} − 2 + {fr(1, x)}. The middle term is just a number.'),
            ('Vault', f'Recall: {I(fr(1, x))} gives ln; the bank writes it as log|{x}|.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7, 8], False, 'space'), ('questions', [9, 10], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
