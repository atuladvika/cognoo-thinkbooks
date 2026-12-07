"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1, Exercise 12.8 (second derivatives).
Source: Coursebook Chapter 12, Exercise 12.8 (pp. 305-306), read from the scan on 1 Dec 2026. Section 12.8 (pp. 304-305) teaches the
second derivative d2y/dx2 (f''(x)): differentiate dy/dx again; worked example with a fraction power.
Blocks (8): Q 1 a–f; Q 2 a–f; Q 3 a–c; Q 4 a–b; Q 5 (a table to complete); Q 6; Q 7; Q 8.
Answers (checked with SymPy and by hand, never printed):
Q1 a 10  b 12x + 6  c -18/x^4  d 320(4x + 1)^3  e -(2x + 1)^(-3/2)  f 3(x + 3)^(-5/2)
Q2 a 12(x - 4)(x - 2)  b (8x - 6)/x^4  c 8/(x - 3)^3  d 2(x^3 + 6x^2 + 3x + 2)/(x^2 - 1)^3  e 50/(x - 5)^3  f 102/(3x - 1)^3
Q3 a -3  b -9  c -8   Q4 a dy/dx = 12x^2 + 6x - 6 = 6(2x - 1)(x + 1)  b -18 at x = -1; 18 at x = 0.5
Q5 dy/dx = 6(x - 1)(x - 4): + 0 - - 0 + for x = 0 to 5; d2y/dx2 = 12x - 30: - - - + + +
Q6 dy/dx = 6(x - 2)(x + 3) > 0 for x < -3 or x > 2; d2y/dx2 = 12x + 6 > 0 for x > -1/2; both: x > 2
Q7 4(2) + (x - 1)(2x - 2) = 2x^2 - 4x + 10 = 2y (shown)   Q8 4x^2(-2x^(-3/2)) + 4x(4x^(-1/2)) = 8 sqrt x = y (shown)
Supplementary (1 of 144 in "4 First Derivatives Obj.pdf", Higher Derivatives; both rules met):
 49451 A (y = (2x^2 + 3x + 1)^-1; d2y/dx2 at x = -2 is 38/27) ~ Q 2 (second derivative of a fraction).
Left out: 49445, 49467, 49468, 64193 (trig or log functions), 49449 (parametric), 49473, 21525 (implicit), 49456, 49455
(general polynomials and inverse trig, beyond the level of the exercise)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *

CH = dict(num=12, title=TITLE, first_page=148, exercise='Exercise 12.8', lecture_label='Exercise 12.8', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.8', 8, 'Second derivatives'))
KNOW = [
    f'<b>Second derivative:</b> differentiate {DD} again to get {DD2}.',
    "<b>Notation:</b> f ''(<i>x</i>) is the second derivative of f(<i>x</i>).",
    f'<b>What it tells you:</b> {DD2} &gt; 0 means the gradient is increasing.',
    f'<b>Tidy first:</b> simplify {DD} before you differentiate it again.',
]
BARS = [
    ('Higher Derivatives', 'of a function', 6, '#007ea2', 'Q 1, 2, 3, 4, 7, 8'),
    ('Monotonicity', 'signs of the derivatives', 2, '#05ccab', 'Q 5, 6'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 8 question blocks'
ALSO = ['Chain, product and quotient rules · Q 1 d–f, Q 2', 'Quadratic inequalities · Q 6', 'Laws of indices · Q 1 c, e, f; Q 8']
ROUTINE = [('FIRST', f'Find {DD} and tidy it.'), ('SECOND', f'Differentiate again: {DD2}.'),
           ('SUBSTITUTE', f'Put in the {x}-value, if one is given.'), ('SIGN', 'Positive, negative or zero?')]
WATCH_SUB = 'Differentiate twice, tidying in between.'
WATCH = [
    ('Q 1 to 8', f'Differentiate the <b>whole</b> of {DD} again.', f'Tidy {DD} first: the second step is easier.'),
    ('Q 1 c, e, f; Q 8', 'Negative and fraction powers: watch the signs.', f'{pw(x, "−2")} gives −2{pw(x, "−3")}, then 6{pw(x, "−4")}.'),
    ('Q 2', 'Quotient or product rule twice: simplify in between.', 'Cancel or factorise the top before you go on.'),
    ('Q 3, 4', 'Differentiate first, then put in the number.', "f ''(1): find f ''(<i>x</i>), then put in 1."),
    ('Q 5, 6', 'Positive, negative or zero: only the sign matters.', 'Factorise to see the sign quickly.'),
    ('Q 7, 8', 'Show that: work out each part, then combine.', 'Start from the left side; end with the right side.'),
]
TRYONE = dict(
    q=f'<b>Given that</b>&nbsp;&nbsp;{y} = {pw(x, 4)} − 2{X3},&nbsp;&nbsp;<b>find the value of {DD2} when {x} = 2.</b>',
    opts=[], write=f'{DD2} =',
    hints=[('Echo', f'Say it in your own words: “differentiate twice, then put in {x} = 2.”'),
           ('Slicer', f'[W]Step 1: {DD} = 4{X3} − 6{X2}. Step 2: differentiate that again. Step 3: put in 2.'),
           ('Vault', 'Recall the power rule from Exercise 12.1: you use it twice here.')],
    turn='Write the value of the second derivative.',
)
BEFORE = 'Read Section 12.8 of the coursebook: the second derivative and its notation. Revise the quotient rule.'
AHEAD = 'Q 5 and Q 6 ask about signs: whether the gradient and the second derivative are positive, negative or zero.'

F2 = f'Find {D2} for each of the following functions.'
def tbl():
    cell = 'border:.6pt solid #1e436d;width:46pt;height:22pt;text-align:center;font-size:9.5pt'
    hd = 'background:#d6f7f3;font-weight:700'
    row0 = ''.join(f'<td style="{cell};{hd}">{v}</td>' for v in range(6))
    blank = ''.join(f'<td style="{cell}"></td>' for _ in range(6))
    return (f'<table style="border-collapse:collapse;margin:6pt 0 4pt 16pt"><tr><td style="{cell};{hd}"><i>x</i></td>{row0}</tr>'
            f'<tr><td style="{cell};{hd};height:30pt">{DYDX}</td>{blank}</tr><tr><td style="{cell};{hd};height:30pt">{D2}</td>{blank}</tr></table>')
Q = [
 blk(1, 'abcdef', [f'{y} = 5{X2} − 7{x} + 3', f'{y} = 2{X3} + 3{X2} − 1', f'{y} = 4 − {fr("3", X2)}', f'{y} = (4{x} + 1)<sup>5</sup>',
                   f'{y} = {rt(f"2{x} + 1")}', f'{y} = {fr("4", rt(f"{x} + 3"))}'], F2, label=f'{DD2} =',
     dyna=[('Vault', f'Recall: the second derivative is the derivative of {DD}. Use the same rules again.'),
           ('Slicer', f'[W]For c, e and f: rewrite as powers, differentiate, then differentiate again. Watch the signs of the powers.')],
     turn='Write each second derivative.'),
 blk(2, 'abcdef', [f'{y} = {x}({x} − 4)<sup>3</sup>', f'{y} = {fr(f"4{x} − 1", X2)}', f'{y} = {fr(f"{x} + 1", f"{x} − 3")}',
                   f'{y} = {fr(f"{x} + 2", f"{X2} − 1")}', f'{y} = {fr(X2, f"{x} − 5")}', f'{y} = {fr(f"2{x} + 5", f"3{x} − 1")}'],
     F2 + ' (continued)', label=f'{DD2} =',
     dyna=[('Translator', f'In b, split first: (4{x} − 1)/{X2} = 4{pw(x, "−1")} − {pw(x, "−2")}. No quotient rule needed.'),
           ('Roots', f'[W]Ask why simplifying {DD} first helps: in c, {DD} becomes −4({x} − 3)<sup>−2</sup>, easy to differentiate again.')],
     turn='Write each second derivative. Factorise where you can.'),
 blk(3, 'abc', ['f(1)', "f '(1)", "f ''(1)"], f'Given that f({x}) = {X3} − 7{X2} + 2{x} + 1, find', label='Value:',
     dyna=[('Echo', "Say what each one asks: f(1) is the value, f '(1) the gradient, f ''(1) the second derivative, all at x = 1."),
           ('Starter', "[W]Begin with f '(x) and f ''(x) for any x. Then put in 1 three times.")],
     turn='Write the three values.'),
 dict(n=4, text=f'A curve has equation {y} = 4{X3} + 3{X2} − 6{x} − 1.', cols=1,
      parts=[('a', f'Show that {DYDX} = 0 when {x} = −1 and when {x} = 0.5.', 'Working:'), ('b', f'Find the value of {D2} when {x} = −1 and when {x} = 0.5.', 'Values:')],
      dyna=[('Slicer', f'[W]Step 1: {DD}; put in each value to show it is 0. Step 2: {DD2}; put in each value.'),
            ('Bridge', 'At both points the road is flat. The second derivative says whether you are at the top of a hill or the bottom of a valley.')],
      turn='Show part a, then write the two values in part b.'),
 dict(n=5, text=f'A curve has equation {y} = 2{X3} − 15{X2} + 24{x} + 6.<br>Copy and complete the table to show whether {DYDX} and {D2} are positive (+), negative (−) or zero (0) for the given values of {x}.',
      math=tbl(), noans=True,
      dyna=[('Translator', f'Turn each cell into a sign: put the {x} value into {DD} or {DD2} and write +, − or 0.'),
            ('Echo', f'[W]Say it simply: “only the sign matters”. Factorise {DD} to see where it is 0.')],
      turn='Fill in all twelve cells.'),
 q(6, f'A curve has equation {y} = 2{X3} + 3{X2} − 36{x} + 5. Find the range of values of {x} for which both {DYDX} and {D2} are both positive.', 'Range:',
   [('Starter', f'[W]Begin with two inequalities: {DD} &gt; 0 and {DD2} &gt; 0. Solve each one.'),
    ('Roots', 'Ask what “both” means: the x-values that are in both ranges at once. A number line helps.')],
   'Write the range of x.'),
 q(7, f'Given that {y} = {X2} − 2{x} + 5, show that 4{D2} + ({x} − 1){DYDX} = 2{y}.', 'Working:',
   [('Vault', f'Recall: here {DD} = 2{x} − 2 and {DD2} is a number.'),
    ('Bridge', '[W]Like checking a recipe: work out the left side piece by piece, then see if it matches 2y.')],
   'Show the result.'),
 q(8, f'<b>CHALLENGE QUESTION</b><br>Given that {y} = 8{rt(x)}, show that 4{X2}{D2} + 4{x}{DYDX} = {y}.', 'Working:',
   [('Translator', f'[W]Write {y} = 8{pw(x, "½")}. Then {DD} and {DD2} as powers of {x}.'),
    ('Roots', f'Ask why the powers fit together: 4{X2} × {pw(x, "−3/2")} gives a power of ½, the same as in {y}.')],
   'Show the result.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='49451', text=f'If y = {fr("1", "2x<sup>2</sup> + 3x + 1")} then {fr("d<sup>2</sup>y", "dx<sup>2</sup>")} at x = −2 is:',
      opts=[fr('38', '27'), '−' + fr('38', '27'), fr('27', '38'), 'none'], raw=True,
      hint=[('Slicer', 'Write y = (2x<sup>2</sup> + 3x + 1)<sup>−1</sup>. Differentiate once with the chain rule, then again with the product rule, as in coursebook Q 2.'),
            ('Starter', 'Begin by working out the bracket at x = −2: 8 − 6 + 1 = 3. It keeps the numbers small.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'),
         ('questions', [4, 5], False, 'space'), ('questions', [6, 7, 8], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
