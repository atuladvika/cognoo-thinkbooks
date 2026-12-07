"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1,
Exercise 12.2 (the chain rule).
Source exercise: Cambridge IGCSE & O Level Additional Mathematics Coursebook, Chapter 12, Exercise 12.2 (pp. 288-289),
read from the scan on 1 Dec 2026. Section 12.2 (pp. 287-288) teaches the chain rule dy/dx = dy/du x du/dx, Worked example 4
((2x + 3)^8) and Worked example 5 (2/(5x^2 - 1)^4), and the three-step mental method (outside, inside, multiply).
Blocks (11): Q 1 a–f, g–l (three-column grids); Q 2 a–d, e–h; Q 3 a–d, e–h; Q 4 to Q 8 one block each.
Answers (checked with SymPy and by hand, never printed):
Q1 a 9(x + 2)^8  b 21(3x - 1)^6  c -30(1 - 5x)^5  d 2(x/2 - 7)^3  e 4(2x + 1)^5  f 12(x - 4)^5  g -30(5 - x)^4
   h 8(2x + 5)^7  i 8x(x^2 + 2)^3  j -28x(1 - 2x^2)^6  k 5(2x - 3)(x^2 - 3x)^4  l 4(2x - 2/x^2)(x^2 + 2/x)^3
Q2 a -1/(x + 4)^2  b -6/(2x - 1)^2  c 15/(2 - 3x)^2  d -64x/(2x^2 - 5)^2  e -4(2x - 2)/(x^2 - 2x)^2
   f -5/(x - 1)^6  g -30/(5x - 1)^4  h -6/(3x - 2)^5
Q3 a 1/(2 sqrt(x + 2))  b 5/(2 sqrt(5x - 1))  c 2x/sqrt(2x^2 - 3)  d (3x^2 + 2)/(2 sqrt(x^3 + 2x))
   e -2/(3 (3 - 2x)^(2/3))  f 4/sqrt(2x - 1)  g -3/(2 (3x - 1)^(3/2))  h 5/(2 - 5x)^(4/3)
Q4 8   Q5 2 (crosses the y-axis at (0, 2))   Q6 (1, 0): 3/4; (4, 0): -3   Q7 (3, 2)   Q8 a = 8, b = 3
Scope: everything is in Sections 12.1 and 12.2. Q 6 needs a quadratic after multiplying by (x - 5); Q 8 gives two equations
that are not linear: dividing the gradient equation by the point equation removes a (b/(2(b + 1)) = 3/8).
Supplementary: none (SUPP = []). In "4 First Derivatives Obj.pdf" (144 questions) the chain-rule questions are 59543 and 49454
(chain rule on an unknown function f, e.g. f(2x), harder than the exercise), 49453 (garbled: needs sqrt(a^2 - x^2) with x > a,
and the quotient rule), 49471 (nested surds, JEE level), 49448, 109052 and 49450 (trig or inverse functions, Chapter 14) and
87568 (no differentiation). None is within scope and of comparable hardness."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))

x = '<i>x</i>'; y = '<i>y</i>'; a = '<i>a</i>'; b = '<i>b</i>'; n = '<i>n</i>'; u = '<i>u</i>'
def fr(p, q):
    return f'<span class="frac"><span>{p}</span><span>{q}</span></span>'
def rt(e):
    return f'√<span style="text-decoration:overline">{e}</span>'
def cbrt(e):
    return f'<sup>3</sup>√<span style="text-decoration:overline">{e}</span>'
def pw(base, p):
    return f'{base}<sup>{p}</sup>'
DYDX = fr(f'd{y}', f'd{x}')
DD = f'd{y}/d{x}'
D1 = 'Derivative:'
DIFF = f'Differentiate with respect to {x}.'
DIFFC = DIFF + ' (continued)'

CH = dict(
    num=12, title='Calculus – Differentiation 1', first_page=100, exercise='Exercise 12.2', lecture_label='Exercise 12.2',
    subject='Cambridge IGCSE &amp; O Level Additional Mathematics',
    lecture_qr=None, dyna_qr=None,   # lecture QR is issued after the Exercise 12.2 lecture video; Chapter 12 Dyna code not issued yet
    count_line='Exercise 12.2 · 8 questions · The chain rule · Goes with Chapter 12 of your Additional Mathematics Coursebook',
)

KNOW = [
    f'<b>Chain rule:</b> {DD} = d{y}/d{u} × d{u}/d{x}, where {u} is the inside of the bracket.',
    f'<b>Outside, then inside:</b> differentiate the bracket as one block, then multiply by the inside’s derivative.',
    f'<b>Rewrite first:</b> {fr("k", "(…)<sup>" + n + "</sup>")} = <i>k</i>(…)<sup>−{n}</sup> and {rt("…")} = (…)<sup>½</sup>.',
    f'<b>At a point:</b> find {DD} first, then put in the {x}-coordinate, as in Exercise 12.1.',
]

# Main STCA concept of each of the 11 question blocks (STCA Engg/Med Mathematics: Topic 2 Calculus, Ch 4 First Derivatives,
# Ch 5 Application of Derivative).
BARS = [
    ('Composite functions', 'the chain rule', 6, '#007ea2', 'Q 1, 2, 3'),
    ('Tangents and Normals', 'to the curve: the gradient at a point', 5, '#05ccab', 'Q 4 to 8'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 11 question blocks'
ALSO = ['Laws of indices · Q 2, 3, 5, 8', 'Surds · Q 3, 7, 8', 'Quadratic equations · Q 6, 7', 'Simultaneous equations · Q 8']

ROUTINE = [('REWRITE', 'Write it as <i>k</i>(inside)<sup><i>n</i></sup>: roots and fractions too.'),
           ('OUTSIDE', 'Bring down the power, keep the bracket, take 1 off the power.'),
           ('INSIDE', 'Multiply by the derivative of the inside.'),
           ('CHECK', 'Tidy up. For a point, put in its <i>x</i>-coordinate.')]
WATCH_SUB = 'Outside first, then times the inside’s derivative.'
WATCH = [
    ('Q 1, 2, 3', 'Multiply by the derivative of the <b>inside</b>.', f'(4{x} + 1)<sup>5</sup> gives 5(4{x} + 1)<sup>4</sup> × 4.'),
    ('Q 1 c, g; Q 2 c; Q 3 e, h', f'A minus in front of {x} inside: its derivative is negative.', f'(2 − {x})<sup>3</sup> gives 3(2 − {x})<sup>2</sup> × (−1).'),
    ('Q 2; Q 3; Q 5, 8', 'Rewrite roots and fractions as powers first.', f'7/({x} + 3)<sup>2</sup> = 7({x} + 3)<sup>−2</sup>.'),
    ('Q 1 e–h; Q 2 h; Q 3 f', 'A number in front stays in front.', f'5({x} + 1)<sup>3</sup> gives 15({x} + 1)<sup>2</sup>.'),
    ('Q 4 to 7', f'Differentiate first, then put in the {x}-coordinate.', f'{y}-axis: {x} = 0. {x}-axis: {y} = 0.'),
    ('Q 7', f'Coordinates need <b>both</b> {x} and {y}.', f'Then find {y} from the curve.'),
]
TRYONE = dict(
    q=f'<b>Find the gradient of the curve</b>&nbsp;&nbsp;{y} = (3{x} − 2)<sup>5</sup>&nbsp;&nbsp;at the point (1, 1).',
    opts=[], write='Gradient at (1, 1):',
    hints=[('Echo', 'Say it in your own words: “a bracket to the power 5: an outside and an inside.”'),
           ('Slicer', f'[W]Outside first: 5(3{x} − 2)<sup>4</sup>. Then multiply by the derivative of the inside, 3{x} − 2.'),
           ('Vault', f'Recall Exercise 12.1: find {DD} first, then put in {x} = 1.')],
    turn='Write the gradient. Then check: is the curve going up or down at (1, 1)?',
)
BEFORE = 'Read Section 12.2 of the coursebook: the chain rule and Worked examples 4 and 5. Revise Exercise 12.1 Q 1 and Q 3.'
AHEAD = f'Q 7 asks where the gradient is 0. Q 8 has two unknowns, {a} and {b}: the two facts give two equations.'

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

Q = [
 blk(1, 'abcdef', [pw(f'({x} + 2)', 9), pw(f'(3{x} − 1)', 7), pw(f'(1 − 5{x})', 6), pw(f'({fr("1", "2")}{x} − 7)', 4),
                   fr(pw(f'(2{x} + 1)', 6), '3'), '2' + pw(f'({x} − 4)', 6)], DIFF,
     dyna=[('Vault', f'Recall Worked example 4: outside first, then times the derivative of the inside. In b, the inside 3{x} − 1 has derivative 3.'),
           ('Slicer', f'[W]Three steps for each: bring down the power and take 1 off; keep the bracket; multiply by the inside’s derivative. In c, the inside starts 1 − 5{x}.')],
     turn='Write each derivative in the form number × (bracket) to a power.'),
 blk(1, 'ghijkl', ['6' + pw(f'(5 − {x})', 5), fr('1', '2') + pw(f'(2{x} + 5)', 8), pw(f'({pw(x, 2)} + 2)', 4), pw(f'(1 − 2{pw(x, 2)})', 7),
                   pw(f'({pw(x, 2)} − 3{x})', 5), pw(f'({pw(x, 2)} + {fr("2", x)})', 4)], DIFFC,
     dyna=[('Roots', f'Ask why i to l need more care: the inside is not a simple line now, so its derivative has an {x} in it. In l, 2/{x} is 2{pw(x, "−1")}.'),
           ('Bridge', f'[W]Peel an onion: the outer layer (the power) first, then the layer inside. In g, the inside (5 − {x}) has derivative −1.')],
     turn='Write each derivative. Keep the bracket as it is: do not expand it.'),
 blk(2, 'abcd', [fr('1', f'({x} + 4)'), fr('3', f'(2{x} − 1)'), fr('5', f'(2 − 3{x})'), fr('16', f'(2{pw(x, 2)} − 5)')], DIFF, cols=2,
     dyna=[('Translator', f'[W]Rewrite each one with a negative power first: 3/(2{x} − 1) = 3(2{x} − 1)<sup>−1</sup>.'),
           ('Echo', f'Say d aloud: “sixteen times (2{pw(x, 2)} − 5) to the power minus one.” What is the derivative of its inside?')],
     turn='Write each answer as a fraction with the bracket on the bottom.'),
 blk(2, 'efgh', [fr('4', f'({pw(x, 2)} − 2{x})'), fr('1', pw(f'({x} − 1)', 5)), fr('2', pw(f'(5{x} − 1)', 3)), fr('1', '2' + pw(f'(3{x} − 2)', 4))], DIFFC, cols=2,
     dyna=[('Starter', f'[W]Begin with h: 1/(2(3{x} − 2)<sup>4</sup>) is ½(3{x} − 2)<sup>−4</sup>. Keep the ½ in front.'),
           ('Vault', 'Recall from Exercise 12.1: one less than −3 is −4. A negative power goes further from 0.')],
     turn='Write each derivative, then move the bracket back to the bottom.'),
 blk(3, 'abcd', [rt(f'{x} + 2'), rt(f'5{x} − 1'), rt(f'2{pw(x, 2)} − 3'), rt(f'{pw(x, 3)} + 2{x}')], DIFF, cols=2,
     dyna=[('Translator', f'[W]Write each root as a power: {rt(f"{x} + 2")} = ({x} + 2)<sup>½</sup>.'),
           ('Bridge', 'A square root is a bracket in disguise. Unmask it as the power ½, then use the chain rule as in Q 1.')],
     turn='Write each answer with the root on the bottom of a fraction.'),
 blk(3, 'efgh', [cbrt(f'3 − 2{x}'), '4' + rt(f'2{x} − 1'), fr('1', rt(f'3{x} − 1')), fr('3', cbrt(f'2 − 5{x}'))], DIFFC, cols=2,
     dyna=[('Echo', 'Say e in your own words: “the cube root is the power one third.” For g and h the root is on the bottom, so the power is negative.'),
           ('Roots', f'[W]Ask why h becomes 3(2 − 5{x})<sup>−1/3</sup>: a root on the bottom moves to the top with a negative power. Then watch the minus inside.')],
     turn='Write each derivative. A power such as −4/3 is a fine answer.'),
 dict(n=4, text=f'Find the gradient of the curve {y} = (2{x} − 5)<sup>4</sup> at the point (3, 1).', write='Gradient:',
      dyna=[('Starter', f'[W]Begin with {DD} for any {x}, using the chain rule. Then put in {x} = 3.'),
            ('Slicer', 'Step 1: the outside, 4(2x − 5)<sup>3</sup>. Step 2: times the inside’s derivative. Step 3: substitute.')],
      turn='Write the gradient at (3, 1).'),
 dict(n=5, text=f'Find the gradient of the curve {y} = {fr("8", pw(f"({x} − 2)", 2))} at the point where the curve crosses the {y}-axis.', write='Gradient:',
      dyna=[('Echo', f'[W]Say where the curve crosses the {y}-axis: there {x} = 0.'),
            ('Vault', f'Recall: 8/({x} − 2)<sup>2</sup> = 8({x} − 2)<sup>−2</sup>. Then use the chain rule.')],
      turn='Write the gradient at the crossing point.'),
 dict(n=6, text=f'Find the gradient of the curve {y} = {x} + {fr("4", f"{x} − 5")} at the points where the curve crosses the {x}-axis.', write='Gradients:',
      dyna=[('Slicer', f'[W]Step 1: on the {x}-axis, {y} = 0. Multiply {x} + 4/({x} − 5) = 0 through by ({x} − 5) and solve. Step 2: find {DD}. Step 3: put in each {x}.'),
            ('Translator', f'Write 4/({x} − 5) as 4({x} − 5)<sup>−1</sup> before you differentiate.')],
      turn='Write the gradient at each crossing point.'),
 dict(n=7, text=f'Find the coordinates of the point on the curve {y} = {rt(f"{pw(x, 2)} − 6{x} + 13")} where the gradient is 0.', write='Point:',
      dyna=[('Roots', f'Ask when a fraction is 0: only when its top is 0. The root on the bottom of {DD} is never 0 here.'),
            ('Starter', f'[W]Begin by writing {y} = ({pw(x, 2)} − 6{x} + 13)<sup>½</sup>. After you find {x}, find {y} from the curve.')],
      turn='Write the point as (x, y).'),
 dict(n=8, text=f'The curve {y} = {fr(a, rt(f"{b}{x} + 1"))} passes through the point (1, 4) and has gradient −{fr("3", "2")} at this point.<br>Find the value of {a} and the value of {b}.',
      write=f'{a} = ________&nbsp;&nbsp;&nbsp;&nbsp;{b} =',
      dyna=[('Translator', f'Turn the two facts into two equations: (1, 4) is on the curve, and {DD} = −3/2 when {x} = 1.'),
            ('Bridge', f'Like two clues in a detective story, use one to simplify the other: the first says {a}/{rt(f"{b} + 1")} = 4. Look for that inside the second.')],
      turn='Find a and b, then check both facts.'),
]
SPOT = None

# Supplementary: none. See the docstring: no chain-rule question in the bank is within scope and of comparable hardness.
SUPP = []

PAGES = [
    ('opener1',), ('opener2',),
    ('questions', [1], True, 'space'), ('questions', [2, 3], False, 'space'), ('questions', [4, 5], False, 'space'),
    ('questions', [6, 7, 8], False, 'space'), ('questions', [9, 10, 11], False, 'spaceqr'),
]
