"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1,
Exercise 12.1 (the gradient function: the power rule, the scalar multiple and addition/subtraction rules, gradient at a point).
Source exercise: Cambridge IGCSE & O Level Additional Mathematics Coursebook, Chapter 12, Exercise 12.1 (pp. 285-286),
read from the scan on 1 Dec 2026. Section 12.1 (pp. 282-285) teaches: the gradient of a chord tending to the gradient of the
curve, the notations dy/dx, f'(x) and d/dx, the power rule, the scalar multiple and addition/subtraction rules, Worked examples
1 to 3 (powers, roots and constants; a sum of terms; gradient at a point after expanding).
Blocks (21): Q 1 a–e, f–j, k–o, p–t (the coursebook's rows of five); Q 2 a–c, d–f, g–i, j–l, m–o (rows of three);
Q 3 a–f; Q 4 to Q 14 one block each (21 blocks: the opener grid holds at most 21).
Answers (checked with SymPy and by hand, never printed):
Q1 a 4x^3  b 9x^8  c -3x^-4  d -6x^-7  e -x^-2  f -5x^-6  g (1/2)x^(-1/2)  h (5/2)x^(3/2)  i -(1/5)x^(-6/5)
   j (1/3)x^(-2/3)  k (2/3)x^(-1/3)  l -(1/2)x^(-3/2)  m 1  n (3/2)x^(1/2)  o (5/3)x^(2/3)  p 6x^5  q 3x^2  r 2x
   s (1/2)x^(-1/2)  t -(3/2)x^(-5/2)
Q2 a 6x^2 - 5  b 40x^4 - 6x  c 4 - 6x^2  d 6x - 2x^-2 + 2x^-3  e 2 + x^-2 + (1/2)x^(-3/2)
   f (1/2)x^(-1/2) - (5/2)x^(-3/2)  g 1 + 3x^-2  h 5 + (1/2)x^(-3/2)  i (3/2)x^(1/2) - (1/2)x^(-1/2) + (1/2)x^(-3/2)
   j 15x^2 + 10x  k -2x^-2 + 10x^-3  l 1 + 2x^-2  m 18x + 6  n 6x^5 - 6x^2  o 12x + 5
Q3 a 6  b 4  c -2  d 0  e -1/5  f 2/9
Q4 (2, 5)   Q5 1/4 (crosses the x-axis at (4, 0))   Q6 5 (at (0, -3))
Q7 P(-4.5, 5): gradient -11; Q(1, 5): gradient 11   Q8 a = 3, b = -4   Q9 a = -2, b = 5
Q10 (1, 17/6) and (4, 13/3)
Q11 a (-3, 2), (0, 5), (9, 14)  b gradients 13, -8, 37
Q12 a 12x^2 + 6x - 6  b x <= -1 or x >= 1/2   Q13 a 3x^2 + 2x - 16  b -8/3 <= x <= 2
Q14 dy/dx = 5x^4 - 15x^2 + 50x + 145 = 5[(x^2 - 2)^2 + (x + 5)^2] > 0 for all x (the two squares are never 0 together).
Scope: everything is in Section 12.1 except Q 12 b and Q 13 b (quadratic inequalities, Chapter 2, Section 2.4) and Q 14, a
challenge question that needs a sum of two squares (a Question Alert).
Supplementary (2 of 144 in "4 First Derivatives Obj.pdf"; both rules met, both Level 4, at the level of the harder coursebook questions):
 49472 D (A.P.: q = 0, so f'(x) = 2px is linear and keeps equal gaps) ~ Q 8 (unknown coefficients from gradient facts);
 49480 C (2 values: n = 0 gives f' = 0, n = 2 gives f' = 2x; n = 1 gives 1 = 2, n >= 3 fails) ~ Q 14 (reasoning about dy/dx).
Left out: 52235 (same question as 49472, but its bank key C, "Arithmetic Geometric progression", is wrong); 87568 (needs no
differentiation); every other question uses the chain, product or quotient rule (Sections 12.2-12.4), second derivatives
(12.8), trig, log or exponential derivatives (Chapter 14), first principles with limits, implicit or parametric functions, or
differentiability and continuity, none of which is in the IGCSE text before Exercise 12.1."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))

x = '<i>x</i>'; y = '<i>y</i>'; a = '<i>a</i>'; b = '<i>b</i>'; n = '<i>n</i>'
def fr(p, q):
    return f'<span class="frac"><span>{p}</span><span>{q}</span></span>'
def rt(e):
    return f'√<span style="text-decoration:overline">{e}</span>'
def cbrt(e):
    return f'<sup>3</sup>√<span style="text-decoration:overline">{e}</span>'
def pw(base, p):
    return f'{base}<sup>{p}</sup>'
DYDX = fr(f'd{y}', f'd{x}')
DD = f'd{y}/d{x}'           # inline form for small text (Dyna lines, labels)
D1 = 'Derivative:'
DIFF = f'Differentiate with respect to {x}.'
DIFFC = DIFF + ' (continued)'
HALF = fr('1', '2')

CH = dict(
    num=12, title='Calculus – Differentiation 1', first_page=86, exercise='Exercise 12.1', lecture_label='Exercise 12.1',
    subject='Cambridge IGCSE &amp; O Level Additional Mathematics',
    lecture_qr=None, dyna_qr=None,   # lecture QR is issued after the Exercise 12.1 lecture video; Chapter 12 Dyna code not issued yet
    count_line='Exercise 12.1 · 14 questions · The gradient function · Goes with Chapter 12 of your Additional Mathematics Coursebook',
)

KNOW = [
    f'<b>Power rule:</b> if {y} = {pw(x, n)}, then {DD} = {n}{pw(x, f"{n} − 1")}. Multiply by the power, then take 1 off it.',
    f'<b>Notation:</b> {DD}, f &#39;({x}) and d/d{x}( ) all mean the gradient function: the gradient at any point.',
    f'<b>Term by term:</b> differentiate each term. A number in front stays; a number on its own gives 0.',
    f'<b>At a point:</b> find {DD} first, then put in the {x}-coordinate of the point.',
]

# Main STCA concept of each of the 21 question blocks (STCA Engg/Med Mathematics: Topic 2 Calculus, Ch 4 First Derivatives,
# Ch 5 Application of Derivative). "Theorems on Derivative" = power, scalar multiple and sum/difference rules.
BARS = [
    ('Theorems on Derivative', 'power, multiple and sum rules', 9, '#007ea2', 'Q 1, 2'),
    ('Tangents and Normals', 'to the curve: the gradient at a point', 9, '#05ccab', 'Q 3 to 11'),
    ('Monotonicity', f'where {DD} ≥ 0 or ≤ 0', 3, '#05ccab', 'Q 12, 13, 14'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 21 question blocks'
ALSO = ['Laws of indices · Q 1, 2, 3', 'Sign Scheme of Quadratic Expression · Q 12, 13',
        'Polynomial Function of degree n · Q 11', 'Simultaneous equations · Q 8, 9']

ROUTINE = [('REWRITE', f'Write every term as a power of {x}: roots and fractions too.'),
           ('SIMPLIFY', 'Expand brackets and split fractions into single terms.'),
           ('DIFFERENTIATE', 'Term by term: times the power, then the power minus 1.'),
           ('SUBSTITUTE', f'For a gradient at a point, put in its {x}-coordinate.')]
WATCH_SUB = 'Rewrite and simplify before you differentiate.'
WATCH = [
    ('Q 1 c–f, l', 'A negative power goes <b>further</b> from 0.', f'{pw(x, "−2")} gives −2{pw(x, "−3")}, not −2{pw(x, "−1")}.'),
    ('Q 1 g–o, s, t; Q 2 e, f, h, i', 'Change roots and fractions into powers first.', f'{rt(x)} = {pw(x, "½")} and 1/{x} = {pw(x, "−1")}.'),
    ('Q 1 p–t; Q 2 f–o', '<b>Never</b> differentiate the top and bottom, or each bracket, on its own.', f'Simplify {pw(x, 4)}/{pw(x, 2)} to {pw(x, 2)} first.'),
    ('Q 2 a–c; Q 3 d', 'A number on its own differentiates to 0.', f'{x}<sup>3</sup> + 4 gives 3{pw(x, 2)}, not 3{pw(x, 2)} + 4.'),
    ('Q 3 to 7, 10, 11', f'Differentiate first, then put in the {x}-coordinate.', f'At (1, −1), use {x} = 1 in {DD}, not {y} = −1.'),
    ('Q 4, 10, 11', f'Coordinates need <b>both</b> {x} and {y}.', f'Then find {y} from the curve.'),
]
TRYONE = dict(
    q=f'<b>Find the gradient of the curve</b>&nbsp;&nbsp;{y} = {pw(x, 3)} − 4{rt(x)}&nbsp;&nbsp;at the point (4, 56).',
    opts=[], write='Gradient at (4, 56):',
    hints=[('Echo', 'Say it in your own words: “how steep is the curve at the point where x is 4?”'),
           ('Translator', f'[W]Write 4{rt(x)} as 4{pw(x, "½")}, then use the power rule on each term.'),
           ('Slicer', f'Two steps: find {DD} for any {x}; then put {x} = 4 into it.')],
    turn='Write the gradient. Is the curve going up or down at this point?',
)
BEFORE = 'Read Section 12.1 of the coursebook: the gradient of a chord, the notation and Worked examples 1 to 3. Revise the laws of indices.'
AHEAD = f'Q 12 and 13 ask where {DD} ≥ 0 or ≤ 0: you solve a quadratic inequality, as in Chapter 2. Q 14 is a challenge.'

SK = {
    'Bridge': 'connect to everyday life', 'Starter': 'decide how to begin', 'Slicer': 'break it into small parts',
    'Echo': 'say it in your own words', 'Vault': 'pick what you already know', 'Roots': 'ask why it works',
    'Translator': 'turn words into numbers, pictures or steps'}
SQ = {
    'Bridge': 'What does this remind me of from my everyday life?', 'Starter': 'Where do I begin? Which clue is the easiest to use first?',
    'Slicer': 'Can I break this into small steps and solve one step at a time?', 'Echo': 'Can I say this question again in my own words?',
    'Vault': 'What do I already know that can help me here?', 'Roots': 'Why does this work? What is the rule hiding behind it?',
    'Translator': 'Can I turn the words into numbers, a drawing or a list of steps?'}

def blk(num, letters, exprs, text, label=D1, **kw):
    """One block of a multi-part coursebook question (parts with letters `letters`)."""
    kw.setdefault('cols', 3)
    return dict(n=num, label=f'Q {num} {letters[0]}–{letters[-1]}', text=text, part_label=label,
                parts=list(zip(letters, exprs)), **kw)
AT = '&nbsp;&nbsp;at the point&nbsp;'
Q3T = f'Find the value of {DYDX} at the given point on the curve.'

Q = [
 blk(1, 'abcde', [pw(x, 4), pw(x, 9), pw(x, '−3'), pw(x, '−6'), fr('1', x)], DIFF,
     dyna=[('Vault', 'Recall the power rule from Worked example 1: multiply by the power, then take 1 off the power.'),
           ('Translator', f'[W]For e, turn 1/{x} into a power of {x} first. For a negative power, one less goes further from 0: {pw(x, "−2")} becomes a power of −3.')],
     turn='Write each derivative as a number times a power of x.'),
 blk(1, 'fghij', [fr('1', pw(x, 5)), rt(x), rt(pw(x, 5)), pw(x, '−' + fr('1', '5')), pw(x, fr('1', '3'))], DIFFC,
     dyna=[('Translator', f'[W]Turn each one into {pw(x, n)} first: 1 over a power gives a negative power, and a square root gives the power ½.'),
           ('Echo', f'Say part h aloud: “the square root of {x} to the fifth is {x} to the power five halves.” Then use the rule.')],
     turn='Take 1 off each fraction power carefully, then write your answers.'),
 blk(1, 'klmno', [cbrt(pw(x, 2)), fr('1', rt(x)), x, pw(x, fr('3', '2')), cbrt(pw(x, 5))], DIFFC,
     dyna=[('Roots', f'Ask why {cbrt(pw(x, 2))} is {pw(x, fr("2", "3"))}: a cube root undoes a cube, so it divides the power by 3.'),
           ('Slicer', f'For each part, step 1: write it as {pw(x, n)}. Step 2: multiply by {n}. Step 3: the new power is {n} − 1.')],
     turn='Write each answer as a number times a power of x.'),
 blk(1, 'pqrst', [f'{pw(x, 2)} × {pw(x, 4)}', f'{pw(x, 2)} × {x}', fr(pw(x, 4), pw(x, 2)), fr(x, rt(x)), fr(f'{x}{rt(x)}', pw(x, 3))], DIFFC,
     dyna=[('Starter', '[W]Begin by simplifying each one to a single power of x: add the powers when you multiply, subtract them when you divide.'),
           ('Bridge', 'Tidy up first, like folding clothes before packing a bag: one neat power of x is much easier to differentiate.')],
     turn='Simplify, differentiate, and write your five answers.'),
 blk(2, 'abc', [f'2{pw(x, 3)} − 5{x} + 4', f'8{pw(x, 5)} − 3{pw(x, 2)} − 2', f'7 − 2{pw(x, 3)} + 4{x}'], DIFF,
     dyna=[('Vault', f'Recall the addition/subtraction rule: differentiate each term on its own, and keep its sign. 5{x} is 5{pw(x, 1)}.'),
           ('Starter', '[W]Begin with the terms that are numbers on their own (4, −2 and 7). What do they become?')],
     turn='Differentiate term by term and write each answer.'),
 blk(2, 'def', [f'3{pw(x, 2)} + {fr("2", x)} − {fr("1", pw(x, 2))}', f'2{x} − {fr("1", x)} − {fr("1", rt(x))}', fr(f'{x} + 5', rt(x))], DIFF + ' (continued)',
     dyna=[('Translator', f'[W]Rewrite every term as a power of {x}: 2/{x} is 2{pw(x, "−1")}. For f, write {rt(x)} as {pw(x, "½")}.'),
           ('Slicer', f'In f, split the fraction: ({x} + 5)/{rt(x)} = {x}/{rt(x)} + 5/{rt(x)}. Simplify each piece, then differentiate.')],
     turn='Check every sign: a minus in front of a negative power.'),
 blk(2, 'ghi', [fr(f'{pw(x, 2)} − 3', x), fr(f'5{pw(x, 2)} − {rt(x)}', x), fr(f'{pw(x, 2)} − {x} − 1', rt(x))], DIFF + ' (continued)',
     dyna=[('Roots', f'[W]Ask why you can divide each term on top by the bottom: ({pw(x, 2)} − 3)/{x} is {pw(x, 2)}/{x} − 3/{x}. Simplify, then differentiate.'),
           ('Echo', f'Say part i in your own words: “each of the three terms on top is divided by {rt(x)}.”')],
     turn='Split, simplify, then differentiate each term.'),
 blk(2, 'jkl', [f'5{pw(x, 2)}({x} + 1)', f'{pw(x, "−2")}(2{x} − 5)', f'{fr("1", x)}({pw(x, 2)} − 2)'], DIFF + ' (continued)',
     dyna=[('Starter', '[W]Begin by multiplying out each bracket. Do not differentiate the two parts separately and multiply.'),
           ('Bridge', f'Open the box before you sort what is inside: expand 5{pw(x, 2)}({x} + 1) into two terms, then differentiate each one.')],
     turn='Expand, then write each derivative.'),
 blk(2, 'mno', [f'(3{x} + 1)<sup>2</sup>', f'(1 − {pw(x, 3)})<sup>2</sup>', f'(2{x} − 1)(3{x} + 4)'], DIFF + ' (continued)',
     dyna=[('Slicer', 'Step 1: write the square as two brackets multiplied. Step 2: expand. Step 3: differentiate term by term.'),
           ('Vault', f'[W]Recall from Worked example 3: expand first. (3{x} + 1)<sup>2</sup> has three terms, not two.')],
     turn='Expand each one and write its derivative.'),
 blk(3, 'abcdef', [f'{y} = 3{pw(x, 2)} − 4{AT}(1, −1)', f'{y} = 4 − 2{pw(x, 2)}{AT}(−1, 2)', f'{y} = 2 + {fr("8", x)}{AT}(−2, −2)',
                   f'{y} = 5{pw(x, 3)} − 2{pw(x, 2)} − 3{AT}(0, −3)', f'{y} = {fr(f"{x} + 5", x)}{AT}(5, 2)', f'{y} = {fr(f"{x} − 3", rt(x))}{AT}(9, 2)'],
     Q3T, label=f'{DD} =', cols=2,
     dyna=[('Starter', f'[W]Begin with {DD} for any {x}. Then put in the {x}-coordinate only: in d, that is {x} = 0, not {y} = −3.'),
           ('Translator', f'For e and f, rewrite {y} as separate powers of {x} before you differentiate: ({x} + 5)/{x} = 1 + 5{pw(x, "−1")}.')],
     turn='Write the six gradients. A fraction is a fine answer. Is each curve going up or down there?'),
 dict(n=4, text=f'Find the coordinates of the point on the curve {y} = 2{pw(x, 2)} − {x} − 1 at which the gradient is 7.', write='Point:',
      dyna=[('Translator', f'Turn the words into an equation: “the gradient is 7” means {DD} = 7.'),
            ('Echo', f'[W]Say what “coordinates” asks for: both {x} and {y}. After you find {x}, find {y} from the curve.')],
      turn='Write the point as (x, y).'),
 dict(n=5, text=f'Find the gradient of the curve {y} = {fr(f"{x} − 4", x)} at the point where the curve crosses the {x}-axis.', write='Gradient:',
      dyna=[('Slicer', f'Step 1: on the {x}-axis, {y} = 0, so find {x}. Step 2: find {DD}. Step 3: put that {x} in.'),
            ('Bridge', f'A road crossing the {x}-axis is like a path at sea level: its height {y} is 0 there.')],
      turn='Write the gradient at the crossing point.'),
 dict(n=6, text=f'Find the gradient of the curve {y} = {pw(x, 3)} − 2{pw(x, 2)} + 5{x} − 3 at the point where the curve crosses the {y}-axis.', write='Gradient:',
      dyna=[('Echo', f'Say it simply: “where does the curve cross the {y}-axis?” On the {y}-axis, {x} is 0.'),
            ('Vault', f'[W]Recall: differentiate first, then substitute {x} = 0 into {DD}.')],
      turn='Write the gradient. Which term of dy/dx gives it?'),
 dict(n=7, text=f'The curve {y} = 2{pw(x, 2)} + 7{x} − 4 and the line {y} = 5 meet at the points P and Q.<br>Find the gradient of the curve at the point P and at the point Q.',
      write='Gradients at P and Q:',
      dyna=[('Starter', f'Begin by finding P and Q: set 2{pw(x, 2)} + 7{x} − 4 = 5, rearrange to = 0 and solve.'),
            ('Bridge', f'[W]Picture the line {y} = 5 as a bridge at height 5 over a valley: it meets the curve twice. Put each {x} into {DD}.')],
      turn='Write the gradient at each point.'),
 dict(n=8, text=f'The curve {y} = {a}{pw(x, 2)} + {b}{x} has gradient 8 when {x} = 2 and has gradient −10 when {x} = −1.<br>Find the value of {a} and the value of {b}.',
      write=f'{a} = ________&nbsp;&nbsp;&nbsp;&nbsp;{b} =',
      dyna=[('Translator', f'Find {DD} in terms of {a} and {b}. Then turn each sentence into an equation: one for {x} = 2, one for {x} = −1.'),
            ('Slicer', f'Break it up: write the two equations, then solve them together as simultaneous equations.')],
      turn='Find a and b, then check one gradient.'),
 dict(n=9, text=f'The gradient of the curve {y} = {a}{x} + {fr(b, x)} at the point (−1, −3) is −7.<br>Find the value of {a} and the value of {b}.',
      write=f'{a} = ________&nbsp;&nbsp;&nbsp;&nbsp;{b} =',
      dyna=[('Roots', f'Ask why there are two equations: the point (−1, −3) is <b>on</b> the curve, and the gradient there is −7.'),
            ('Vault', f'[W]Recall: {b}/{x} is {b}{pw(x, "−1")}. Differentiate, then put in {x} = −1.')],
      turn='Solve the two equations for a and b.'),
 dict(n=10, text=f'Find the coordinates of the points on this curve {y} = {fr(pw(x, 3), "3")} − {fr("5" + pw(x, 2), "2")} + 6{x} − 1 where the gradient is 2.',
      write='Points:',
      dyna=[('Echo', f'Say it in your own words: “at which {x}-values is {DD} equal to 2?” Expect a quadratic.'),
            ('Slicer', f'[W]Step 1: {DD} = 2. Step 2: solve for {x}. Step 3: find each {y} from the curve. Fractions are fine.')],
      turn='Write both points.'),
 dict(n=11, text=f'The curve {y} = {fr("1", "3")}{pw(x, 3)} − 2{pw(x, 2)} − 8{x} + 5 and the line {y} = {x} + 5 meet at the points A, B and C.', cols=1,
      parts=[('a', 'Find the coordinates of the points A, B and C.', 'A, B, C:'), ('b', 'Find the gradient of the curve at the points A, B and C.', 'Gradients:')],
      dyna=[('Starter', f'Begin by setting the curve equal to the line. The 5s cancel; {x} is a common factor.'),
            ('Translator', f'[W]In b, the gradient of the curve is {DD}. Put each of the three {x}-values into it.')],
      turn='Write the three points, then the three gradients.'),
 dict(n=12, text=f'{y} = 4{pw(x, 3)} + 3{pw(x, 2)} − 6{x} − 1', cols=1,
      parts=[('a', f'Find {DYDX}.', f'{DD} ='), ('b', f'Find the range of values of {x} for which {DYDX} ≥ 0.', 'Range:')],
      dyna=[('Bridge', f'{DD} ≥ 0 means the curve is going uphill or is flat, like a walker who is never going downhill.'),
            ('Roots', f'Ask why a sketch helps: {DD} is a quadratic. Find its roots, sketch it, and read where it is on or above the axis.')],
      turn='Write the range of x as one or two inequalities.'),
 dict(n=13, text=f'{y} = {pw(x, 3)} + {pw(x, 2)} − 16{x} − 16', cols=1,
      parts=[('a', f'Find {DYDX}.', f'{DD} ='), ('b', f'Find the range of values of {x} for which {DYDX} ≤ 0.', 'Range:')],
      dyna=[('Vault', 'Recall from Chapter 2: to solve a quadratic inequality, find the roots and sketch the curve.'),
            ('Echo', f'Say part b simply: “where is the curve going downhill or flat?” Where is {DD} on or below the axis?')],
      turn='Write the range of x.'),
 dict(n=14, text=f'<b>CHALLENGE QUESTION</b><br>A curve has equation {y} = {pw(x, 5)} − 5{pw(x, 3)} + 25{pw(x, 2)} + 145{x} + 10. Show that the gradient of the curve is never negative.',
      write='Key step:',
      flag=f'Challenge: you need to write {DD} as a sum of squares, a step not shown in this section.',
      dyna=[('Roots', f'Ask why a square helps: a square is never negative, so a sum of squares is never negative.'),
            ('Starter', f'Begin by taking out the common factor of {DD}. Then look for ({pw(x, 2)} − ...)<sup>2</sup> + ({x} + ...)<sup>2</sup>.')],
      turn='Write your argument in two or three lines.'),
]
SPOT = None

# Supplementary: from "4 First Derivatives Obj.pdf" (i2K/Dynamind Chapter Question Report, 144 questions, read 1 Dec 2026).
SUPP = [
 dict(n=1, qid='49472', text="Let f (x) be a polynomial function of second degree. If f (1) = f (−1) and a, b, c are in A.P., then f '(a), f '(b) and f '(c) are in",
      opts=['G.P.', 'H.P.', 'A.G.P.', 'A.P.'], raw=True,
      hint=[('Translator', 'Write f(x) = px<sup>2</sup> + qx + r, as in coursebook Q 8. Turn f(1) = f(−1) into an equation: what does it tell you about q?'),
            ('Vault', "Recall from Chapter 11: a, b, c in A.P. means b − a = c − b. Compare f '(b) − f '(a) with f '(c) − f '(b).")]),
 dict(n=2, qid='49480', text="Let f(x) = x<sup>n</sup> , n being a non-negative integer. The number of values of n for which f '(p + q) = f '(p) + f '(q) is valid for all p, q &gt; 0 is :",
      opts=['0', '1', '2', 'none of these'], raw=True,
      hint=[('Slicer', "Try the cases one at a time: n = 0, 1, 2, 3. For each, write f '(x), then test it with p = q = 1."),
            ('Roots', "Ask what kind of rule f '(x) must be so that f '(p + q) always equals f '(p) + f '(q). Which values of n give that kind?")]),
]

PAGES = [
    ('opener1',), ('opener2',),
    ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'), ('questions', [4, 5, 6], False, 'space'),
    ('questions', [7, 8, 9], False, 'space'), ('questions', [10, 11, 12], False, 'space'), ('questions', [13, 14, 15], False, 'space'),
    ('questions', [16, 17, 18], False, 'space'), ('questions', [19, 20], False, 'space'), ('questions', [21], False, 'spaceqr'),
    ('supp', [1, 2], True, 'howdid+space'),
]
