"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.10 (area under a curve).
Source: Coursebook Chapter 15, Exercise 15.10 (pp. 400-402), read from the scan on 1 Dec 2026. Section 15.10 (pp. 395-400)
teaches area = ∫ from a to b of y dx for y >= 0 (from dA/dx = y), Worked examples 19 (y = x^2, 2 to 3) and 20 (y = 1 + e^(x/2)),
regions below the x-axis (the integral is negative: take its modulus), Worked example 21 (x^2 - 3x), Worked example 22 (2 sin x: split
at pi, total 6) and why ∫ 1/x dx = ln|x| + c for x < 0.
Diagrams redrawn in _class/figs_ch15.py from the equations: e10_1a-f, e10_2a-d, e10_3, e10_7, e10_8, e10_9, e10_10; b3810 (bank).
Blocks (14): Q 1 a–b, c–d, e–f; Q 2 a–b, c–d; Q 3; Q 4 a–c, d–f; Q 5; Q 6; Q 7; Q 8; Q 9; Q 10.
Answers (checked with SymPy and by hand, never printed):
Q1 a 27/4  b 27/2  c 6  d e - 2/e + 1  e 5  f pi/4 + 1/2
Q2 a 4/3  b 5 sqrt2 - 5 - 5pi^2/72 (about 1.386)  c 4 ln(5/2)  d ln 5
Q3 5/12 + 8/3 = 37/12
Q4 a 1/6  b 125/6  c 4 + 4 = 8  d 128/3 + 20/3 = 148/3  e 3/4 + 32 = 131/4  f 64/3
Q5 12   Q6 a 9  b p = 8/5   Q7 a shown  b e^2 + 1   Q8 k = (e^4 + 1)/2   Q9 a shown  b 5 ln 5 - 4   Q10 a shown  b pi - 1
Supplementary (8: 7 of 199 in "9 Area Bounded By Curves Obj.pdf" and 1 of 164 in "8 Definite Integral Obj.pdf"; both rules met;
Qb Ids read from the page images). Easier to harder:
 3810 B (1) ~ Q 2 c;  71717 C (4/3) ~ Q 2 a;  71718 A (4) ~ WE 22;  71755 A (A) ~ Q 1 e, f;  71714 A (2/sqrt3) ~ Q 1 with sec^2;
 71751 D (A1 = A2 = ln 2) ~ Q 6;  76009 C (y = x^2 + x, area 1/6) ~ Q 4 a with 15.1;  71757 B (2 sqrt3 : 4 - sqrt3; cos 2x changes sign at pi/4) ~ Q 3.
Left out: 75932 (the interval is cut off in the bank's wording), 75949 (2^kx is not in the course), modulus, [x] and parametric
questions, and areas found by integrating with respect to y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=296, exercise='Exercise 15.10', lecture_label='Exercise 15.10', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.10', 10, 'Area under a curve'))
FA = 'Find the area of each shaded region.'
A_ = 'Area:'
YE = f'{y} ='
W = 190
KNOW = [
    f'<b>Area under a curve:</b> for {y} ≥ 0, area = {DI(a, b, f"{y}")}.',
    '<b>Below the x-axis:</b> the integral is negative; the area is its modulus.',
    '<b>Split at the roots:</b> find where the curve crosses the x-axis; work out each part on its own, then add.',
    f'<b>Sketch first:</b> roots, the {y}-intercept and the shape tell you which parts are below the axis.',
]
BARS = [
    ('Area under a Curve', 'regions above the x-axis', 6, '#007ea2', 'Q 1, 2 c–d, 5, 6'),
    ('Area below the x-axis', 'take the modulus', 4, '#05ccab', 'Q 2 a–b, 3, 4'),
    ('Area by a derivative', 'part a, then the area', 3, '#05ccab', 'Q 7, 9, 10'),
    ('Logarithmic Functions', 'an unknown limit', 1, '#05ccab', 'Q 8'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 14 question blocks'
ALSO = ['Definite integrals · Q 1–10', 'Roots of a cubic · Q 3, 4', 'Log laws · Q 2 c–d, 8, 9', 'Exact trig values · Q 1 e–f, 2 b, 10']
ROUTINE = [('SKETCH', 'Roots and shape: above or below?'), ('SPLIT', 'One integral for each part.'),
           ('INTEGRATE', 'Top limit minus bottom limit.'), ('ADD', 'Add the sizes; areas are positive.')]
WATCH_SUB = 'An integral below the x-axis is negative; an area never is.'
WATCH = [
    ('Q 2 a–b, 3, 4', 'Below the axis, take the modulus.', f'{DI("0", "3", f"({X2} − 3{x})")} = −4.5: area 4.5.'),
    ('Q 3, 4', 'Split at each root; never integrate across one.', 'Above + below separately, then add.'),
    ('Q 4', 'Sketch first: find the roots and the shape.', f'{y} = {x}({x} + 1): roots −1 and 0.'),
    ('Q 1 e–f, 2 b, 10', 'Radians and exact values.', f'cos({fr("π", "2")}) = 0.'),
    ('Q 6 b, 8', 'An unknown limit gives an equation to solve.', 'Area to p = half the whole area.'),
]
TRYONE = dict(
    q=f'<b>Find the area of the region bounded by the curve</b> {y} = 3{X2} − 12{x} <b>and the</b> {x}<b>-axis.</b>',
    opts=[], write='Area:',
    hints=[('Translator', f'[W]Turn “bounded by the {x}-axis” into the roots: 3{x}({x} − 4) = 0.'),
           ('Slicer', 'Step 1: the limits. Step 2: integrate between them. Step 3: is the region below the axis?'),
           ('Roots', 'Ask why the integral comes out negative: the curve is below the axis between its roots.')],
    turn='Write the area.',
)
BEFORE = 'Read Section 15.10 of the coursebook: the area formula, regions below the x-axis and Worked examples 19 to 22.'
AHEAD = 'Q 8, 9 and 10 are Challenge questions: an unknown limit, and two areas that need part a.'

Q = [
 dict(n=1, label='Q 1 a–b', text=FA, cols=2, fig=[('e10_1a', W), ('e10_1b', W)], fig_gap=40,
      parts=[('a', f'{YE} {X3} − 6{X2} + 9{x}', A_), ('b', f'{YE} 3{rt(x)} − {x}', A_)],
      dyna=[('Vault', 'Recall: area = ∫ y dx between the two x-values that end the region.'),
            ('Translator', f'[W]Turn the picture into limits: read where each shaded region starts and stops.')],
      turn='Write each area.'),
 dict(n=1, label='Q 1 c–d', text=f'{FA[:-1]} (continued).', cols=2, fig=[('e10_1c', W), ('e10_1d', W)], fig_gap=40,
      parts=[('c', f'{YE} 3{x} + {fr("6", X2)} − 5', A_), ('d', f'{YE} {EX_} + 2{E(f"−{x}")}', A_)],
      dyna=[('Starter', f'Begin c by writing {fr("6", X2)} as 6{pw(x, "−2")}.'),
            ('Echo', '[W]Say d’s answer in terms of e: no decimals.')],
      turn='Write each area.'),
 dict(n=1, label='Q 1 e–f', text=f'{FA[:-1]} (continued).', cols=2, fig=[('e10_1e', W), ('e10_1f', W)], fig_gap=40,
      parts=[('e', f'{YE} 2 {sin(x)} + 3 {cos(x)}', A_), ('f', f'{YE} 1 + {sin(f"2{x}")}', A_)],
      dyna=[('Vault', '[W]Recall: radians, and cos(π/2) = 0, cos π = −1.'),
            ('Slicer', 'Step 1: integrate. Step 2: top limit. Step 3: bottom limit. Step 4: subtract.')],
      turn='Write each area.'),
 dict(n=2, label='Q 2 a–b', text=FA, cols=2, fig=[('e10_2a', W), ('e10_2b', W)], fig_gap=40,
      parts=[('a', f'{YE} {x}({x} − 2)', A_), ('b', f'{YE} {x} − 5 {cos(fr(x, "2"))}', A_)],
      dyna=[('Roots', '[W]Ask why the integral is negative: both regions are below the x-axis.'),
            ('Bridge', 'Like the depth of a pond: a level below zero still has a positive size.')],
      turn='Write each area.'),
 dict(n=2, label='Q 2 c–d', text=f'{FA[:-1]} (continued).', cols=2, fig=[('e10_2c', W), ('e10_2d', W)], fig_gap=40,
      parts=[('c', f'{YE} {fr("4", f"{x} + 2")}', A_), ('d', f'{YE} {x} + {fr("2", f"2{x} + 3")}', A_)],
      dyna=[('Translator', '[W]Turn each 1/(ax + b) into (1/a) ln|ax + b|.'),
            ('Echo', 'Say what happens to the x terms in d: x²/2 has the same value at −1 and 1.'.replace('x²', 'x<sup>2</sup>'))],
      turn='Write each area.'),
 q(3, 'Find the total shaded region.', 'Total area:',
   [('Slicer', '[W]Step 1: the part from −2 to −1. Step 2: the part from −1 to 1. Step 3: add the sizes.'),
    ('Starter', 'Begin by expanding (x + 2)(x + 1)(x − 1) into a cubic.')], 'Write the total area.', fig=[('e10_3', 230)]),
 blk(4, 'abc', [f'{YE} {x}({x} + 1)', f'{YE} ({x} + 2)(3 − {x})', f'{YE} {x}({X2} − 4)'],
     f'Sketch the following curves and find the area of the finite region or regions bounded by the curves and the {x}-axis.', 'Total area:', cols=3,
     dyna=[('Translator', '[W]Turn each curve into its roots: they are the limits.'),
           ('Roots', 'Ask why c has two regions: a cubic crosses the axis three times.')],
     turn='Sketch each curve and write the area.'),
 blk(4, 'def', [f'{YE} {x}({x} − 2)({x} + 4)', f'{YE} {x}({x} − 1)({x} − 5)', f'{YE} {X2}(4 − {x})'],
     'Sketch the curves and find the area (continued).', 'Total area:', cols=3,
     dyna=[('Vault', '[W]Recall: a repeated root, as in f, touches the axis without crossing it.'),
           ('Echo', 'Say for each part which regions are above and which are below.')],
     turn='Sketch each curve and write the area.'),
 q(5, f'Find the area enclosed by the curve {y} = {fr("6", rt(x))}, the {x}-axis and the lines {x} = 4 and {x} = 9.', 'Area:',
   [('Translator', f'Turn {fr("6", rt(x))} into 6{pw(x, "−½")}.'),
    ('Starter', '[W]Begin by checking the curve is above the axis from 4 to 9: then the integral is the area.')], 'Write the area.'),
 dict(n=6, text='', cols=1,
      parts=[('a', f'Find the area of the region enclosed by the curve {y} = {fr("12", X2)}, the {x}-axis and the lines {x} = 1 and {x} = 4.', 'Area:'),
             ('b', f'The line {x} = <i>p</i> divides the region in part a into two equal parts. Find the value of <i>p</i>.', '<i>p</i> =')],
      dyna=[('Bridge', 'Like cutting a cake into two equal halves: the area from 1 to p is half the whole.'),
            ('Slicer', '[W]Step 1: the whole area. Step 2: the area from 1 to p. Step 3: set it equal to half.')],
      turn='Write the area, then p.'),
 dict(n=7, text='', cols=1, fig=[('e10_7', 170)],
      parts=[('a', f'Show that {DXF}({x}{EX_} − {EX_}) = {x}{EX_}.', 'Shown by:'),
             ('b', 'Use your result from <b>part a</b> to evaluate the area of the shaded region.', 'Area:')],
      dyna=[('Vault', '[W]Recall Section 15.9: part a’s function is the integral of x eˣ.'.replace('eˣ', EX_)),
            ('Echo', 'Say the limits from the diagram: 0 and 2.')],
      turn='Show a, then write the area.'),
 q(8, f'<b>CHALLENGE QUESTION</b><br>The diagram shows part of the curve {y} = {fr("4", f"2{x} − 1")}.<br>Given that the shaded region has area 8, find the exact value of <i>k</i>.',
   '<i>k</i> =', [('Translator', '[W]Turn “area 8” into an equation: the integral from 1 to k equals 8.'),
                  ('Roots', 'Ask how to undo ln at the end: write both sides as powers of e.')], 'Write k.', fig=[('e10_8', 170)]),
 dict(n=9, text='<b>CHALLENGE QUESTION</b>', cols=1, fig=[('e10_9', 170)],
      parts=[('a', f'Show that {DXF}({x} {ln(x)}) = 1 + {ln(x)}.', 'Shown by:'),
             ('b', 'Use your result from <b>part a</b> to evaluate the area of the shaded region.', 'Area:')],
      dyna=[('Starter', '[W]Begin b by rearranging: ln x = (1 + ln x) − 1.'),
            ('Slicer', 'Step 1: integrate both pieces from 1 to 5. Step 2: use ln 1 = 0. Step 3: tidy.')],
      turn='Show a, then write the area.'),
 dict(n=10, text='<b>CHALLENGE QUESTION</b>', cols=1, fig=[('e10_10', 170)],
      parts=[('a', f'Show that {DXF}({x} {cos(x)}) = {cos(x)} − {x} {sin(x)}.', 'Shown by:'),
             ('b', 'Use your result from <b>part a</b> to evaluate the area of the shaded region.', 'Area:')],
      dyna=[('Roots', '[W]Ask why you rearrange: x sin x = cos x − d/dx(x cos x).'),
            ('Bridge', 'Like Q 9 with trig: the same plan, now with sin and cos in radians.')],
      turn='Show a, then write the area.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='3810', raw=True, text='The area of the shaded region is', fig=[('b3810', 150)],
      opts=['e − 1', '1', 'e', f'1 − {fr("1", "e<sup>2</sup>")}'],
      hint=[('Translator', f'Turn the picture into an integral of {fr("1", x)} from 1 to e.'),
            ('Vault', 'Recall: ln e = 1 and ln 1 = 0.')]),
 dict(n=2, qid='71717', raw=True, text=f'The area bounded by the {x}-axis and the curve {y} = 4{x} − {X2} − 3 is-',
      opts=[fr('1', '3'), fr('2', '3'), fr('4', '3'), fr('8', '3')],
      hint=[('Starter', 'Begin with the roots: factorise −(x² − 4x + 3).'.replace('x²', 'x<sup>2</sup>')),
            ('Roots', 'Ask whether the curve is above or below the axis between its roots.')]),
 dict(n=3, qid='71718', raw=True, text=f'The area of the region bounded by the curve {y} = {sin(x)} and the {x}- axis in [−π, π] is-',
      opts=['4', '8', '12', '2'],
      hint=[('Slicer', 'Split at 0: one part is below the axis, one is above.'),
            ('Bridge', 'Like Worked example 22: two equal-sized humps, one above and one below.')]),
 dict(n=4, qid='71755', raw=True, text=f'If A is the area between the curve {y} = {sin(x)} and {x}-axis in the interval [0, π/2], then the area between {y} = {sin(f"2{x}")} and {x}-axis in this interval will be -',
      opts=['A', '2A', 'A/2', 'None of these'],
      hint=[('Vault', 'Recall: ∫ sin 2x dx = −½ cos 2x + c.'),
            ('Echo', 'Say each area as a number first, then compare them.')]),
 dict(n=5, qid='71714', raw=True, text=f'Area bounded by {y} = {sec2(x)}, {x} = {fr("π", "6")}, {x} = {fr("π", "3")} and {x}- axis is-',
      opts=[fr('2', rt('3')), fr(rt('3'), '2'), fr(rt('2'), '3'), rt(fr('2', '3'))],
      hint=[('Vault', 'Recall: ∫ sec² x dx = tan x + c; tan(π/3) = √3, tan(π/6) = 1/√3.'.replace('sec²', 'sec<sup>2</sup>')),
            ('Translator', 'Turn √3 − 1/√3 into one fraction over √3.')]),
 dict(n=6, qid='71751', raw=True, text=f'If A<sub>1</sub> is the area enclosed by the curve {x}{y} = 1, {x}-axis and the ordinates {x} = 1, {x} = 2; and A<sub>2</sub> is the enclosed by the curve {x}{y} = 1, {x}-axis and the coordinates {x} = 2, {x} = 4; then-',
      opts=['A<sub>2</sub> = 2A<sub>1</sub>', 'A<sub>1</sub> = 2A<sub>2</sub>', 'A<sub>2</sub> = 3A<sub>1</sub>', 'A<sub>1</sub> = A<sub>2</sub>'],
      hint=[('Translator', f'Turn {x}{y} = 1 into {y} = 1/{x}; each area is a difference of two logs.'),
            ('Echo', 'Say each answer with the log law: ln 2 − ln 1 and ln 4 − ln 2.')]),
 dict(n=7, qid='76009', raw=True, text=f'Let {y} be the function which passes through (1, 2) having slope (2{x} + 1). The area bounded between the curve and {x}-axis is',
      opts=['6 sq. unit', f'{fr("5", "6")} sq. unit', f'{fr("1", "6")} sq. units', 'None of these'],
      hint=[('Slicer', 'Step 1: integrate the slope and use (1, 2) to find y. Step 2: its roots. Step 3: the area between them.'),
            ('Roots', 'Ask whether the region is above or below the axis.')]),
 dict(n=8, qid='71757', raw=True, text=f'The ratio of the areas of two curves {y} = {cos(x)} and {y} = {cos(f"2{x}")} between {x}-axis from {x} = 0 to {x} = π/3 is-',
      opts=['1 : 2', f'2{rt("3")} : 4 − {rt("3")}', '1 : 1', 'None of these'],
      hint=[('Roots', 'Ask where cos 2x changes sign between 0 and π/3: at π/4.'),
            ('Slicer', 'Split the cos 2x area at π/4, add the sizes, then compare with the cos x area.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3], False),
         ('questions', [4, 5], False), ('questions', [6, 7], False, 'space'), ('questions', [8, 9, 10], False, 'space'),
         ('questions', [11, 12], False), ('questions', [13], False, 'space'), ('questions', [14], False, 'spaceqr'),
         ('supp', [1, 2, 3, 4], True), ('supp', [5, 6, 7, 8], False, 'howdid')]
