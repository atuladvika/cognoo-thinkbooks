"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1,
Exercise 12.6 (small increments and approximations).
Source: Coursebook Chapter 12, Exercise 12.6 (p. 299), read from the scan on 1 Dec 2026. Section 12.6 (pp. 297-298) teaches
dy/dx ~ (delta y)/(delta x) when the changes are small, so delta y ~ (dy/dx) x delta x, with Worked example 12 (x from 2 to 2.05)
and Worked example 13 (a sphere's volume, r from 10 to 10 + p).
Blocks (8): Q 1 to Q 7 one block each; Q 8 a–c. The Q 8 cuboid is redrawn (assets/ch12/cuboid.png, _class/figs_ch12.py).
Answers (checked with SymPy and by hand, never printed):
Q1 0.21   Q2 0.68   Q3 -0.8p (a decrease)   Q4 2p   Q5 25p   Q6 11p/3   Q7 pi/20 ~ 0.157 s
Q8 a y = 180/x^2  b A = 2(2x^2 + 2xy + xy) = 4x^2 + 6xy = 4x^2 + 1080/x  c delta A ~ -254p: a decrease.
Supplementary (1 of 225 in "5 Application of Derivative Obj.pdf"; both rules met):
 49653 A (A = x^2: the true change is 2 x0 h + h^2, the approximation 2 x0 h, so the error is h^2) ~ Q 1 (approximate change).
Left out: the other "Rate Measure and Approximations" questions are rates of change (used for Exercise 12.7) or need Rolle's
or the mean value theorem, a differential equation or modulus functions, none of which is in the coursebook."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch12_helpers import *
from glyphs_svg import sym
DL = sym('δ')
p = '<i>p</i>'; T, L_, A_ = '<i>T</i>', '<i>L</i>', '<i>A</i>'

CH = dict(num=12, title=TITLE, first_page=130, exercise='Exercise 12.6', lecture_label='Exercise 12.6', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('12.6', 8, 'Small increments and approximations'))
KNOW = [
    f'<b>Small change:</b> {DL}{y} ≈ {DD} × {DL}{x}, when {DL}{x} is small.',
    f'<b>Where:</b> work out {DD} at the <b>starting</b> value of {x}.',
    f'<b>In terms of {p}:</b> {DL}{x} = {p}, so {DL}{y} ≈ (a number) × {p}.',
    f'<b>The sign:</b> a negative {DL}{y} means {y} decreases.',
]
BARS = [
    ('Approximations', 'small changes', 7, '#007ea2', 'Q 1 to 7'),
    ('Volume and surface area', 'of a cuboid', 1, '#05ccab', 'Q 8'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 8 question blocks'
ALSO = ['Chain rule · Q 4, 7', 'Product rule · Q 5, 6', 'Laws of indices · Q 2, 3, 7, 8']
ROUTINE = [('DIFFERENTIATE', f'Find {DD} (or d{A_}/d{x}, d{T}/d{L_}).'),
           ('START', f'Put in the <b>starting</b> value of {x}.'),
           ('MULTIPLY', f'Multiply by the small change {DL}{x}.'),
           ('STATE', 'Say whether it is an increase or a decrease.')]
WATCH_SUB = 'Use the starting value, then multiply by the small change.'
WATCH = [
    ('Q 1 to 8', f'Use {DD} at the <b>starting</b> value of {x}.', f'From 2 to 2.01: use {x} = 2.'),
    ('Q 1, 2', f'{DL}{x} is the change, not the new value.', f'From 1 to 1.02: {DL}{x} = 0.02.'),
    ('Q 2, 3, 6, 7, 8', 'Rewrite as powers first.', f'8/{X3} = 8{pw(x, "−3")}.'),
    ('Q 4, 5, 6', 'Brackets: use the chain or product rule.', 'Do not expand a bracket to a high power.'),
    ('Q 3, 8', f'A negative {DL}{y} is a decrease.', f'{DL}{y} ≈ −2{p}: {y} goes down.'),
]
TRYONE = dict(
    q=f'<b>Variables {x} and {y} are connected by</b>&nbsp;&nbsp;{y} = {X3} − 4{x}.&nbsp;&nbsp;<b>Find the approximate change in {y} as {x} increases from 3 to 3.02.</b>',
    opts=[], write=f'{DL}{y} ≈',
    hints=[('Echo', f'Say it in your own words: “{x} grows a tiny bit; about how much does {y} grow?”'),
           ('Vault', f'[W]Recall: {DL}{y} ≈ {DD} × {DL}{x}, with {DD} at the starting value {x} = 3.'),
           ('Translator', f'Turn “from 3 to 3.02” into {DL}{x} = 0.02.')],
    turn='Write the approximate change in y.',
)
BEFORE = 'Read Section 12.6 of the coursebook: the small-increment rule and Worked examples 12 and 13.'
AHEAD = f'Q 3 to 6 and Q 8 give the change as {p}: your answer is a number times {p}. Q 8 starts with the cuboid’s volume.'

VAR = f'Variables {x} and {y} are connected by the equation'
TP = lambda a_: f'Find, in terms of {p}, the approximate change in {y} as {x} increases from {a_} to {a_} + {p}, where {p} is small.'
Q = [
 q(1, f'{VAR} {y} = 2{X3} − 3{x}.<br>Find the approximate change in {y} as {x} increases from 2 to 2.01.', f'{DL}{y} ≈',
   [('Vault', f'Recall Worked example 12: {DL}{y} ≈ {DD} × {DL}{x}.'),
    ('Slicer', f'[W]Step 1: {DD}. Step 2: put in {x} = 2, the starting value. Step 3: multiply by 0.01.')],
   'Write the approximate change.'),
 q(2, f'{VAR} {y} = 5{X2} − {fr("8", X3)}.<br>Find the approximate change in {y} as {x} increases from 1 to 1.02.', f'{DL}{y} ≈',
   [('Translator', f'[W]Rewrite 8/{X3} as 8{pw(x, "−3")} before you differentiate.'),
    ('Echo', f'Say what {DL}{x} is here: “the step from 1 to 1.02”.')],
   'Write the approximate change.'),
 q(3, f'{VAR} {X2}{y} = 400.<br>{TP(10)}', f'{DL}{y} ≈',
   [('Roots', f'Ask why you must make {y} the subject first: {DD} needs {y} written in terms of {x}.'),
    ('Starter', f'[W]Begin with {y} = 400{pw(x, "−2")}. Watch the sign of your answer.')],
   'Write the change in terms of p. Is it an increase or a decrease?'),
 q(4, f'{VAR} {y} = ({fr("1", "3")}{x} − 2)<sup>6</sup>.<br>{TP(9)}', f'{DL}{y} ≈',
   [('Bridge', 'A tiny nudge to a dial: how much the needle moves depends on how steep the scale is at that point.'),
    ('Vault', f'[W]Recall the chain rule: the inside has derivative 1/3. Do not expand the bracket.')],
   'Write the change in terms of p.'),
 q(5, f'A curve has equation {y} = ({x} + 1)(2{x} − 3)<sup>4</sup>.<br>{TP(2)}', f'{DL}{y} ≈',
   [('Slicer', f'[W]Step 1: the product rule, with the chain rule for (2{x} − 3)<sup>4</sup>. Step 2: put in {x} = 2. Step 3: times {p}.'),
    ('Starter', f'Begin by finding the two parts at {x} = 2: {x} + 1 = 3 and 2{x} − 3 = 1. It makes the arithmetic easy.')],
   'Write the change in terms of p.'),
 q(6, f'A curve has equation {y} = ({x} − 2){rt(f"2{x} + 1")}.<br>{TP(4)}', f'{DL}{y} ≈',
   [('Echo', f'Say it simply: “two parts multiplied, one of them a root”: the product rule again.'),
    ('Translator', f'[W]Write {rt(f"2{x} + 1")} as (2{x} + 1)<sup>½</sup>. At {x} = 4 it is {rt("9")} = 3.')],
   'Write the change in terms of p.'),
 q(7, f'The periodic time, {T} seconds, for a pendulum of length {L_} cm is {T} = 2π{rt(fr(L_, "10"))}.<br>Find the approximate increase in {T} as {L_} increases from 40 to 41.', f'{DL}{T} ≈',
   [('Bridge', 'A longer swing on a playground swing takes a little longer: this finds how much longer for 1 cm more.'),
    ('Roots', f'[W]Ask which variable plays the part of {x}: here it is {L_}. Write {T} = 2π({L_}/10)<sup>½</sup> and use d{T}/d{L_} at {L_} = 40.')],
   'Write the increase in T. You may leave π in your answer.'),
 dict(n=8, text=f'The volume of the solid cuboid is 360 cm<sup>3</sup> and the surface area is {A_} cm<sup>2</sup>.', cols=1, fig=[('cuboid', 150)],
      parts=[('a', f'Express {y} in terms of {x}.', f'{y} ='), ('b', f'Show that {A_} = 4{X2} + {fr("1080", x)}.', 'Working:'),
             ('c', f'Find, in terms of {p}, the approximate change in {A_} as {x} increases from 2 to 2 + {p}, where {p} is small.<br>State whether the change is an increase or decrease.', f'{DL}{A_} ≈')],
      dyna=[('Translator', f'Turn the picture into equations: volume = 2{x} × {x} × {y} = 360. The surface has three pairs of faces.'),
            ('Slicer', f'[W]Step 1: {y} from the volume. Step 2: {A_}. Step 3: d{A_}/d{x} at {x} = 2, times {p}. Step 4: the sign.')],
      turn='Write y, show A, then give the change and say increase or decrease.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='49653', text=f'Let S be a square with sides of length x. If we approximate the change in size of the area of S by h · {fr("dA", "dx")} at x = x<sub>0</sub>, when the sides are changed from x<sub>0</sub> to x<sub>0</sub> + h, then the absolute value of the error in our approximation, is',
      opts=['h<sup>2</sup>', '2hx<sub>0</sub>', 'x<sub>0</sub><sup>2</sup>', 'h'], raw=True,
      hint=[('Slicer', 'Find the true change: (x<sub>0</sub> + h)<sup>2</sup> − x<sub>0</sub><sup>2</sup>. Then find the approximate change, as in coursebook Q 1.'),
            ('Bridge', 'Picture the bigger square: two thin strips and one tiny corner. Which piece does the approximation leave out?')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4, 5], False, 'space'),
         ('questions', [6, 7], False, 'space'), ('questions', [8], False, 'spaceqr'), ('supp', [1], True, 'howdid+space')]
