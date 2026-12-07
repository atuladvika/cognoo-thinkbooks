"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.8 (definite integration).
Source: Coursebook Chapter 15, Exercise 15.8 (pp. 391-392), read from the scan on 1 Dec 2026. Section 15.8 (pp. 388-391) teaches
the definite integral [F(x)] from a to b = F(b) - F(a) (the c's cancel), the rules for k f(x) and f(x) ± g(x), Worked examples 13
and 14, the modulus forms ∫ 1/x dx = ln|x| + c and ∫ 1/(ax + b) dx = (1/a) ln|ax + b| + c for definite integrals, and Worked
examples 15 (4 ln(7/5)) and 16 (3 ln(7/13)).
Blocks (17): Q 1 a–d, e–h, i–l; Q 2 a–c, d–f; Q 3 a–c, d–f, g–i; Q 4 a–c, d–f; Q 5 a–c, d–f; Q 6; Q 7; Q 8; Q 9; Q 10.
Answers (checked with SymPy and by hand, never printed):
Q1 a 127  b 3/2  c 24  d 15  e 21/2  f 15/2  g 149/12  h 52/81  i 151/2  j 132/5  k 85/24  l 16/3
Q2 a 68  b 56/3  c 62/5  d 1/2  e 1/4  f 8
Q3 a (e^2 - 1)/2  b (e - 1)/4  c (5/2)(1 - e^-4)  d (e - 1)/3  e (5/2)(e - 1/e)  f e^2/2 + 2e - 3/2
   g e^4/4 + 2e^3/3 + e^2/2 - 17/12  h 9e^2/2 - 2e^-2 - 29/2  i 4e^2 - (3/2)e^-2 - 5/2
Q4 a 2  b 3pi/2  c sqrt3/4  d sqrt3 - 3/2  e pi^2/16 - 1/2  f 1/2 - sqrt2/6
Q5 a (2/3) ln 4  b (1/2) ln 11  c (3/2) ln 5  d -(5/2) ln 3  e -(2/3) ln(11/2)  f 2 ln(9/7)
Q6 a 2 + (2/3) ln(11/5)  b 2 ln 3 - (1/2) ln(7/3)  c 2 + (1/2) ln(5/3)
Q7 k = 5   Q8 a A = -3  b shown   Q9 a quotient 2x + 1, remainder -1  b shown   Q10 2 - (5/4) ln 3
Supplementary (2 of 164 in "8 Definite Integral Obj.pdf"; both rules met; Qb Ids read from the page images):
 3113 C (a and c: the bx term gives 0 from -2 to 2) ~ Q 1 c, d;  75887 A ((6/5, 36/25); F1 = x^2 - 5x + 6, F2 = x^2) ~ Q 7, a variable limit.
Left out: every other question uses properties of definite integrals, |x| or [x], periodic functions, limits of sums or
substitution (JEE topics)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=280, exercise='Exercise 15.8', lecture_label='Exercise 15.8', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.8', 10, 'Definite integration'))
EV = 'Evaluate.'
L = 'Value:'
P2, P3, P4, P6 = fr('π', '2'), fr('π', '3'), fr('π', '4'), fr('π', '6')
KNOW = [
    f'<b>The method:</b> {DI(a, b, f"f({x})")} = {SQB(f"F({x})", a, b)} = F({b}) − F({a}). No + <i>c</i>: it cancels.',
    f'<b>Rules:</b> constants come out, and sums split, just as for indefinite integrals.',
    f'<b>ln with a modulus:</b> {I(fr("1", f"{a}{x} + {b}"))} = {fr("1", a)} ln|{a}{x} + {b}| + <i>c</i> for definite integrals.',
    f'<b>Exact values:</b> e<sup>0</sup> = 1, ln 1 = 0, and trig values in radians.',
]
BARS = [
    ('Definite Integral', 'powers, brackets, divide first', 8, '#007ea2', 'Q 1, 2, 8, 9, 10'),
    ('Exponential and Trig', 'e-powers, sin and cos', 5, '#05ccab', 'Q 3, 4'),
    ('Logarithmic Functions', 'ln with a modulus', 4, '#05ccab', 'Q 5, 6, 7'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 17 question blocks'
ALSO = ['Index laws · Q 1, 2, 3', 'Log laws · Q 5, 6, 7', 'Exact trig values · Q 4', 'Algebraic division · Q 8–10']
ROUTINE = [('INTEGRATE', 'Find F(x); leave out c.'), ('BRACKET', 'Write [F(x)] with both limits.'),
           ('SUBTRACT', 'F(top) − F(bottom).'), ('SIMPLIFY', 'Exact form: fractions, e, ln, π.')]
WATCH_SUB = 'Top limit first, then subtract the bottom limit: bracket every substitution.'
WATCH = [
    ('Q 1 e, i, Q 2 d, e', 'Bracket negative limits.', f'F(−1) with {X2}: (−1)<sup>2</sup> = 1.'),
    ('Q 1–6', 'Always top minus bottom.', f'{SQB(X2, "1", "3")} = 9 − 1.'),
    ('Q 3', 'Use e<sup>0</sup> = 1; leave e in the answer.', f'{SQB(E(f"2{x}"), "0", "1")} = e<sup>2</sup> − 1.'),
    ('Q 5, 6', 'Use the modulus and the log laws.', '−ln|−13| + ln|−7| = ln(7/13).'),
    ('Q 4', 'Radians, and exact values.', 'cos(π/3) = ½, sin(π/2) = 1.'),
    ('Q 8–10', 'Divide first: top power ≥ bottom power.', f'{fr(f"4{x}", f"2{x} + 3")} = 2 − {fr("6", f"2{x} + 3")}.'),
]
TRYONE = dict(
    q=f'<b>Evaluate</b> {DI("1", "2", f"(6{X2} − {fr('4', X2)})")}.',
    opts=[], write='Value:',
    hints=[('Vault', f'[W]Recall: integrate first, with no + <i>c</i>; {fr("4", X2)} = 4{pw(x, "−2")}.'),
           ('Slicer', 'Step 1: F(x). Step 2: F(2). Step 3: F(1). Step 4: subtract.'),
           ('Echo', 'Say the order out loud: top limit minus bottom limit.')],
    turn='Write the value.',
)
BEFORE = 'Read Section 15.8 of the coursebook: the method, the c’s cancelling, the modulus note and Worked examples 13 to 16.'
AHEAD = 'Q 10 is a Challenge: divide 6x² − 8x by 2x − 1 before you integrate.'

Q = [
 blk(1, 'abcd', [DI('1', '2', f'7{pw(x, 6)}'), DI('1', '2', fr('4', X3)), DI('1', '3', f'(5{x} + 2)'), DI('0', '3', f'({X2} + 2)')], EV, L, cols=2,
     dyna=[('Vault', 'Recall: integrate, put in the top limit, put in the bottom limit, subtract.'),
           ('Translator', f'[W]Turn {fr("4", X3)} into 4{pw(x, "−3")} before you integrate.')],
     turn='Write each value.'),
 blk(1, 'efgh', [DI('−1', '2', f'(5{X2} − 3{x})'), DI('1', '4', f'(2 + {fr("2", X2)})'), DI('2', '4', f'({X2} − 3 − {fr("1", X2)})'), DI('1', '3', f'({fr(f"2{X2} − 1", pw(x, 5))})')],
     f'{EV[:-1]} (continued).', L, cols=2,
     dyna=[('Roots', '[W]Ask why e needs brackets: (−1)³ = −1 changes the sign of a term.'.replace('³', '<sup>3</sup>')),
           ('Starter', 'Begin h by splitting into 2x⁻³ − x⁻⁵.'.replace('⁻³', '<sup>−3</sup>').replace('⁻⁵', '<sup>−5</sup>'))],
     turn='Write each value.'),
 blk(1, 'ijkl', [DI('−3', '−2', f'(2{x} − 1)(3{x} − 5)'), DI('1', '4', f'{rt(x)}({x} + 3)'), DI('1', '2', fr(f'(5 − {x})(2 + {x})', pw(x, 4))), DI('1', '4', f'(2{rt(x)} − {fr("2", rt(x))})')],
     f'{EV[:-1]} (continued).', L, cols=2,
     dyna=[('Slicer', 'Step 1: expand or divide. Step 2: integrate each power. Step 3: top minus bottom.'),
           ('Echo', 'Say j as powers: x to the 3/2 plus 3 x to the ½.')],
     turn='Write each value.'),
 blk(2, 'abc', [DI('1', '2', f'(2{x} + 1)<sup>3</sup>'), DI('0', '6', rt(f'2{x} + 4')), DI('0', '3', rt(f'({x} + 1)<sup>3</sup>'))], EV, L, cols=3,
     dyna=[('Vault', '[W]Recall 15.3: keep the bracket, raise its power, divide by a × new power.'),
           ('Translator', 'Turn each root into a power of the bracket first.')],
     turn='Write each value.'),
 blk(2, 'def', [DI('−1', '2', fr('12', f'({x} + 4)<sup>3</sup>')), DI('−1', '1', fr('2', f'(3{x} + 5)<sup>2</sup>')), DI('−4', '0', fr('6', rt(f'4 − 3{x}')))],
     f'{EV[:-1]} (continued).', L, cols=3,
     dyna=[('Roots', '[W]Ask why f needs care: a = −3, and the bottom limit is negative.'),
           ('Slicer', 'Step 1: write as bracket to a negative power. Step 2: integrate. Step 3: substitute.')],
     turn='Write each value.'),
 blk(3, 'abc', [DI('0', '1', E(f'2{x}')), DI('0', '¼', E(f'4{x}')), DI('0', '2', f'5{E(f"−2{x}")}')], EV, L, cols=3,
     dyna=[('Vault', '[W]Recall: e<sup>0</sup> = 1. Leave e in your answers.'),
           ('Echo', 'Say b’s top limit in words: 4 times ¼ is 1, so the power becomes 1.')],
     turn='Write each value.'),
 blk(3, 'def', [DI('0', '⅓'.replace('⅓', '1/3'), E(f'1 − 3{x}')), DI('0', '1', fr('5', E(f'2{x} − 1'))), DI('0', '1', f'({EX_} + 1)<sup>2</sup>')],
     f'{EV[:-1]} (continued).', L, cols=3,
     dyna=[('Translator', f'[W]Turn {fr("5", E(f"2{x} − 1"))} into 5{E(f"1 − 2{x}")}: the power changes sign.'),
           ('Starter', 'Begin f by expanding: three terms.')],
     turn='Write each value.'),
 blk(3, 'ghi', [DI('0', '1', f'({EX_} + {E(f"2{x}")})<sup>2</sup>'), DI('0', '1', f'(3{EX_} − {fr("2", EX_)})<sup>2</sup>'), DI('0', '2', fr(f'3 + 8{E(f"2{x}")}', f'2{EX_}'))],
     f'{EV[:-1]} (continued).', L, cols=3,
     dyna=[('Slicer', 'Step 1: expand or divide into single e-powers. Step 2: integrate. Step 3: top minus bottom.'),
           ('Bridge', 'Like doing laundry: sort everything into single e-powers before washing.')],
     turn='Write each value.'),
 blk(4, 'abc', [DI('0', 'π', sin(x)), DI('0', P2, f'(3 + {cos(f"2{x}")})'), DI('0', P3, sin(f'(2{x} − {P6})'))], EV, L, cols=3,
     dyna=[('Vault', '[W]Recall: cos π = −1 and sin π = 0, in radians.'),
           ('Roots', 'Ask why a gives a positive value: minus cos π is plus 1.')],
     turn='Write each value.'),
 blk(4, 'def', [DI(P6, P3, f'(2 {cos(x)} − {sin(f"2{x}")})'), DI('0', P4, f'(2{x} − {sin(f"2{x}")})'), DI(P4, P2, f'({sin(f"3{x}")} − {cos(f"2{x}")})')],
     f'{EV[:-1]} (continued).', L, cols=3,
     dyna=[('Translator', 'Turn each trig value into an exact number: √3/2, ½, √2/2.'),
           ('Slicer', '[W]Step 1: integrate each term. Step 2: top limit. Step 3: bottom limit. Step 4: subtract.')],
     turn='Write each value.'),
 blk(5, 'abc', [DI('1', '5', fr('2', f'3{x} + 1')), DI('−1', '4', fr('1', f'2{x} + 3')), DI('2', '8', fr('3', f'2{x} − 1'))], EV, L, cols=3,
     dyna=[('Vault', 'Recall: ∫ 1/(ax + b) dx = (1/a) ln|ax + b|. Leave the answer as a log.'),
           ('Echo', '[W]Say the log law you need: ln A − ln B = ln(A/B).')],
     turn='Write each value.'),
 blk(5, 'def', [DI('−2', '−1', fr('5', f'2{x} + 1')), DI('1', '4', fr('2', f'1 − 3{x}')), DI('−3', '−2', fr('4', f'3 − 2{x}'))], f'{EV[:-1]} (continued).', L, cols=3,
     dyna=[('Roots', '[W]Ask why the modulus matters in d: 2x + 1 is negative there.'),
           ('Starter', 'Begin each part by writing a, with its sign.')],
     turn='Write each value.'),
 blk(6, 'abc', [DI('2', '4', f'(1 + {fr("2", f"3{x} − 1")})'), DI('1', '3', f'({fr("2", x)} − {fr("1", f"2{x} + 1")})'), DI('0', '1', f'(3 + {fr("1", f"5 − 2{x}")} − 2{x})')], EV, L, cols=3,
     dyna=[('Slicer', 'Slice each into its terms: the ln terms and the others.'),
           ('Translator', '[W]Turn two ln terms into one with the log laws at the end.')],
     turn='Write each value.'),
 q(7, f'Given that {DI("1", "<i>k</i>", fr("2", f"3{x} − 1"))} = {fr("2", "3")} ln 7, find the value of <i>k</i>.', '<i>k</i> =',
   [('Starter', 'Begin by integrating with k as the top limit.'),
    ('Roots', '[W]Ask why the 2/3 matches: (2/3) ln(…) on each side lets you compare the insides.')], 'Write k.'),
 dict(n=8, text='', cols=1, parts=[('a', f'Given that {fr(f"4{x}", f"2{x} + 3")} = 2 + {fr("<i>A</i>", f"2{x} + 3")}, find the value of the constant <i>A</i>.', '<i>A</i> ='),
                                  ('b', f'Hence show that {DI("0", "1", fr(f"4{x}", f"2{x} + 3"))} = 2 − 3 ln {fr("5", "3")}.', 'Shown by:')],
      dyna=[('Translator', '[W]Turn a into an identity: multiply by 2x + 3 and compare.'),
            ('Vault', 'Recall the log law for b: ln 5 − ln 3 = ln(5/3).')],
      turn='Write A, then show b.'),
 dict(n=9, text='', cols=1, parts=[('a', f'Find the quotient and remainder when 4{X2} + 4{x} is divided by 2{x} + 1.', 'Quotient, remainder:'),
                                  ('b', f'Hence show that {DI("0", "1", fr(f"4{X2} + 4{x}", f"2{x} + 1"))} = 2 − {fr("1", "2")} ln 3.', 'Shown by:')],
      dyna=[('Bridge', 'Like 9 ÷ 4 = 2 remainder 1: the fraction becomes a quotient plus remainder over divisor.'),
            ('Echo', '[W]Say b’s integrand as “quotient plus remainder over (2x + 1)”.')],
      turn='Write the quotient and remainder, then show b.'),
 q(10, f'<b>CHALLENGE QUESTION</b><br>Find the value of {DI("1", "2", fr(f"6{X2} − 8{x}", f"2{x} − 1"))}.', 'Value:',
   [('Starter', '[W]Begin with division: the top has a higher power than the bottom.'),
    ('Slicer', 'Step 1: quotient and remainder. Step 2: integrate. Step 3: top minus bottom.')], 'Write the value.'),
]
check_skills(Q)
SPOT = None
SUPP = [
 dict(n=1, qid='3113', raw=True, text=f'The value of {DI("−2", "2", f"(<i>a</i>{X2} + <i>b</i>{x} + <i>c</i>)")} depends on the value(s) of',
      opts=['<i>b</i> only', '<i>c</i> only', '<i>a</i> and <i>c</i>', '<i>a</i> and <i>b</i>'],
      hint=[('Slicer', 'Integrate each term and put in 2 and −2; look at what each term gives.'),
            ('Roots', f'Ask why the {x} term vanishes: {X2}/2 has the same value at 2 and −2.')]),
 dict(n=2, qid='75887', raw=True,
      text=f'The points of intersection of F<sub>1</sub>({x}) = {DI("2", x, "(2<i>t</i> − 5)", t)} and F<sub>2</sub>({x}) = {DI("0", x, "2<i>t</i>", t)}, are',
      opts=['(6/5, 36/25)', '(2/3, 4/9)', '(1/3, 1/9)', '(1/5, 1/25)'],
      hint=[('Translator', f'Turn each into an ordinary expression in {x}: integrate in <i>t</i>, then put in the limits {x} and 2 (or 0).'),
            ('Vault', 'Recall Chapter 1 work: curves meet where their y-values are equal.')]),
]
PAGES = [('opener1',), ('opener2',), ('questions', [1], True, 'space'), ('questions', [2, 3, 4], False, 'space'),
         ('questions', [5, 6, 7], False, 'space'), ('questions', [8, 9, 10], False, 'space'), ('questions', [11, 12, 13], False, 'space'),
         ('questions', [14, 15, 16], False, 'space'), ('questions', [17], False, 'spaceqr'), ('supp', [1, 2], True, 'howdid+space')]
