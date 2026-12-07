"""Cambridge IGCSE & O Level Additional Mathematics, Chapter 15: Calculus – Integration, Exercise 15.7 (further indefinite integration).
Source: Coursebook Chapter 15, Exercise 15.7 (pp. 387-388), read from the scan on 1 Dec 2026. Section 15.7 (pp. 385-386) teaches
"if d/dx [F(x)] = f(x), then ∫ f(x) dx = F(x) + c", with Worked examples 10 ((x^2 + 1)/sqrt(4x - 3), then a multiple of the
derivative), 11 (x sin x, then ∫ x cos x dx by rearranging) and 12 (x^3 sqrt(2x - 1)).
Blocks (14): Q 1 to Q 14, each with parts a and b.
Answers (checked with SymPy and by hand, never printed; + c in each b):
Q1 b (x + 5)/sqrt(2x - 1)   Q2 a 30x(3x^2 - 1)^4  b (3x^2 - 1)^5/30   Q3 a 1 + ln x  b x ln x - x
Q4 a shown  b AS PRINTED ∫ ln x / x^3 dx = -(2 ln x + 1)/(4x^2); the "hence" fits ∫ (1 - ln x)/x^2 dx = ln x / x, or with x^2:
   ∫ ln x / x^2 dx = -(ln x + 1)/x. QUESTION ALERT: part a does not lead to part b as printed.
Q5 a 2(x^2 - 2)/sqrt(x^2 - 4)  b (1/2) x sqrt(x^2 - 4)   Q6 b (2/3)(x + 1) sqrt(x - 5)   Q7 a 2x e^2x  b (x e^2x)/2 - e^2x/4
Q8 a k = 1  b 5 sin x/(1 - cos x)   Q9 a k = 3/2  b (2/3)(x + 8) sqrt(x - 4)   Q10 a k = -2  b -2/(x^2 - 7)
Q11 a 6x^2 ln x + 2x^2  b (x^3 ln x)/3 - x^3/9   Q12 a cos x - x sin x  b sin x - x cos x   Q13 b (1/4) e^2x (sin 2x + cos 2x)
Q14 a x(5x - 14)/sqrt(2x - 7)  b x^2 sqrt(2x - 7) + (1/3)(2x - 7)^(3/2)
Supplementary: none. The banks' "hence" questions use substitution or integration by parts; every other in-scope bank question
fits Sections 15.1 to 15.6 and is used there."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from ch15_helpers import *

CH = dict(num=15, title=TITLE, first_page=272, exercise='Exercise 15.7', lecture_label='Exercise 15.7', subject=SUBJ,
          lecture_qr=None, dyna_qr=None, count_line=count_line('15.7', 14, 'Further indefinite integration'))
HF = 'Hence find'
def two(n_, a_, b_, la, lb, dyna, turn, **kw):
    return dict(n=n_, text='', cols=1, parts=[('a', a_, la), ('b', b_, lb)], dyna=dyna, turn=turn, **kw)
KNOW = [
    f'<b>The key fact:</b> if {DXF}[F({x})] = f({x}), then {I(f"f({x})")} = F({x}) + <i>c</i>.',
    '<b>Product, quotient and chain rules</b> from Chapters 12 and 14 do part a.',
    f'<b>Multiples:</b> if the integral is <i>k</i> times part a’s answer, the result is <i>k</i>F({x}) + <i>c</i>.',
    f'<b>Rearrange:</b> if part a gives two terms, move the one you can already integrate across.',
]
BARS = [
    ('Products and Quotients', 'roots and powers, then hence', 7, '#007ea2', 'Q 1, 2, 5, 6, 9, 10, 14'),
    ('Logarithmic Functions', f'{x} ln {x} and ln {x} / {x}', 3, '#05ccab', 'Q 3, 4, 11'),
    ('Exponential Functions', 'e-powers in a product', 2, '#05ccab', 'Q 7, 13'),
    ('Trigonometric Functions', 'sin and cos in a product', 2, '#05ccab', 'Q 8, 12'),
]
BARS_TITLE = 'Concepts this exercise tests'
BARS_SUB = 'Main concept of each of the 14 question blocks'
ALSO = ['Product rule · Q 3, 5–7, 9, 11–14', 'Quotient rule · Q 1, 4, 8, 10', 'Chain rule · Q 2, 5, 9, 10', 'Rearranging · Q 3, 11–13']
ROUTINE = [('DIFFERENTIATE', 'Do part a carefully.'), ('COMPARE', 'Match part b to part a’s answer.'),
           ('SCALE', 'Find the number k between them.'), ('WRITE', 'k × the function + c.')]
WATCH_SUB = 'Part b is part a read backwards: compare them before you integrate.'
WATCH = [
    ('Q 1, 2, 10', 'Part b is often a multiple of part a.', f'If d/d{x}(F) = 30f, then {I("f")} = F/30 + <i>c</i>.'),
    ('Q 3, 11, 12, 13', 'Rearrange when part a gives two terms.', f'1 + ln {x}: integrate the 1 separately.'),
    ('Q 4', 'Check the powers in a and b before you start.', f'Part a has {X2}; part b has {X3}.'),
    ('Q 5, 6, 9, 14', 'Tidy part a into one fraction first.', f'Multiply top and bottom by {rt(f"{x} − 5")}.'),
    ('Q 1–14', 'Add + c in every part b.', f'{I("f")} = F + <i>c</i>.'),
]
TRYONE = dict(
    q=f'<b>Given that</b> {DXF}({x}{rt(f"2{x} + 1")}) = {fr(f"3{x} + 1", rt(f"2{x} + 1"))}, <b>find</b> {I(fr(f"6{x} + 2", rt(f"2{x} + 1")))}.',
    opts=[], write='Answer:',
    hints=[('Roots', '[W]Ask how the new top compares with the old: 6x + 2 = 2(3x + 1).'),
           ('Vault', 'Recall the key fact: the integral of a derivative is the function back.'),
           ('Slicer', 'Step 1: find the multiple. Step 2: multiply the function. Step 3: add + c.')],
    turn='Write the integral.',
)
BEFORE = 'Read Section 15.7 of the coursebook: the shaded box and Worked examples 10, 11 and 12.'
AHEAD = 'Q 14 is a Challenge: part b needs part a plus an extra term you can integrate directly.'
YD = 'Derivative:'
Q = [
 dict(n=1, text='', cols=1, parts=[('a', f'Given that {y} = {fr(f"{x} + 5", rt(f"2{x} − 1"))}, show that {DYDX} = {fr(f"{x} − 6", rt(f"(2{x} − 1)<sup>3</sup>"))}.', 'Shown by:'),
                                  ('b', f'{HF} {I(fr(f"{x} − 6", rt(f"(2{x} − 1)<sup>3</sup>")))}.', 'Answer:')],
      dyna=[('Vault', 'Recall the quotient rule, then multiply top and bottom by the root to tidy.'),
            ('Roots', '[W]Ask why b is quick: its integrand is exactly the derivative from part a.')], turn='Show a, then write b.'),
 dict(n=2, text='', cols=1, parts=[('a', f'Differentiate (3{X2} − 1)<sup>5</sup> with respect to {x}.', YD), ('b', f'{HF} {I(f"{x}(3{X2} − 1)<sup>4</sup>")}.', 'Answer:')],
      dyna=[('Translator', '[W]Turn part a’s answer into “30 times the integrand in b”.'),
            ('Starter', 'Begin with the chain rule: 5 × (bracket)⁴ × 6x.'.replace('⁴', '<sup>4</sup>'))], turn='Write a, then b.'),
 dict(n=3, text='', cols=1, parts=[('a', f'Differentiate {x} {ln(x)} with respect to {x}.', YD), ('b', f'{HF} {I(ln(x))}.', 'Answer:')],
      dyna=[('Slicer', 'Step 1: the product rule gives two terms. Step 2: integrate both sides. Step 3: move the easy integral across.'),
            ('Bridge', '[W]Like a receipt with two items: you know the total and one price, so you can find the other.')], turn='Write a, then b.'),
 dict(n=4, text='', cols=1, parts=[('a', f'Show that {DXF}({fr(ln(x), x)}) = {fr(f"1 − {ln(x)}", X2)}.', 'Shown by:'), ('b', f'{HF} {I(f"({fr(ln(x), X3)})")}.', 'Answer:')],
      dyna=[('Roots', 'Ask why “hence” should work: part b must be built from part a’s derivative.'),
            ('Echo', '[W]Say both denominators aloud: part a ends in x squared; part b has x cubed.')],
      turn='Show a; then check b with your teacher.',
      flag='Part a gives a derivative over x², but part b has x³, so part a does not lead straight to part b. Check with your teacher which power is meant before you start part b.'),
 dict(n=5, text='', cols=1, parts=[('a', f'Given that {y} = {x}{rt(f"{X2} − 4")}, find {DYDX}.', YD), ('b', f'{HF} {I(fr(f"{X2} − 2", rt(f"{X2} − 4")))}.', 'Answer:')],
      dyna=[('Starter', 'Begin with the product rule; the root needs the chain rule.'),
            ('Translator', '[W]Turn part a into one fraction: it should be 2 times the integrand in b.')], turn='Write a, then b.'),
 dict(n=6, text='', cols=1, parts=[('a', f'Given that {y} = 3({x} + 1){rt(f"{x} − 5")}, show that {DYDX} = {fr(f"9({x} − 3)", f"2{rt(f"{x} − 5")}")}.', 'Shown by:'),
                                  ('b', f'{HF} {I(fr(f"({x} − 3)", rt(f"{x} − 5")))}.', 'Answer:')],
      dyna=[('Echo', 'Say how b compares with a: the 9/2 is missing.'),
            ('Vault', '[W]Recall: if d/dx(F) = (9/2)f, then ∫ f dx = (2/9)F + c.')], turn='Show a, then write b.'),
 dict(n=7, text='', cols=1, parts=[('a', f'Find {DXF}({x}{E(f"2{x}")} − {fr(E(f"2{x}"), "2")}).', YD), ('b', f'{HF} {I(f"{x}{E(f"2{x}")}")}.', 'Answer:')],
      dyna=[('Slicer', 'Step 1: product rule on the first term. Step 2: the e rule on the second. Step 3: simplify.'),
            ('Roots', '[W]Ask why two terms cancel: that is what leaves only x e²ˣ.'.replace('²ˣ', '<sup>2x</sup>'))], turn='Write a, then b.'),
 dict(n=8, text='', cols=1, parts=[('a', f'Show that {DXF}({fr(sin(x), f"1 − {cos(x)}")}) can be written in the form {fr("<i>k</i>", f"{cos(x)} − 1")}, and state the value of <i>k</i>.', '<i>k</i> ='),
                                  ('b', f'{HF} {I(fr("5", f"{cos(x)} − 1"))}.', 'Answer:')],
      dyna=[('Vault', '[W]Recall: sin²x + cos²x = 1 tidies the top after the quotient rule.'),
            ('Translator', 'Turn b into a multiple of part a: 5 ÷ k.')], turn='Write k, then b.'),
 dict(n=9, text='', cols=1, parts=[('a', f'Given that {y} = ({x} + 8){rt(f"{x} − 4")}, show that {DYDX} = {fr(f"<i>k</i>{x}", rt(f"{x} − 4"))}, and state the value of <i>k</i>.', '<i>k</i> ='),
                                  ('b', f'{HF} {I(fr(x, rt(f"{x} − 4")))}.', 'Answer:')],
      dyna=[('Starter', '[W]Begin with the product rule, then write both terms over 2√(x − 4).'),
            ('Bridge', 'Like scaling a recipe: b is part a divided by k.')], turn='Write k, then b.'),
 dict(n=10, text='', cols=1, parts=[('a', f'Given that {y} = {fr("1", f"{X2} − 7")}, show that {DYDX} = {fr(f"<i>k</i>{x}", f"({X2} − 7)<sup>2</sup>")}, and state the value of <i>k</i>.', '<i>k</i> ='),
                                   ('b', f'{HF} {I(fr(f"4{x}", f"({X2} − 7)<sup>2</sup>"))}.', 'Answer:')],
      dyna=[('Translator', f'Turn {y} into ({X2} − 7)<sup>−1</sup> and use the chain rule.'),
            ('Echo', '[W]Say the link: 4x is k x times a number; watch the sign of k.')], turn='Write k, then b.'),
 dict(n=11, text='', cols=1, parts=[('a', f'Find {DXF}(2{X3} {ln(x)}).', YD), ('b', f'{HF} {I(f"{X2} {ln(x)}")}.', 'Answer:')],
      dyna=[('Slicer', 'Step 1: product rule gives two terms. Step 2: integrate both sides. Step 3: move the x² term across and divide by 6.'),
            ('Vault', '[W]Recall: you can integrate 2x² directly; that is the term to move.')], turn='Write a, then b.'),
 dict(n=12, text='', cols=1, parts=[('a', f'Differentiate {x} {cos(x)} with respect to {x}.', YD), ('b', f'{HF} {I(f"{x} {sin(x)}")}.', 'Answer:')],
      dyna=[('Echo', 'Say part a in words: “cos x minus x sin x”.'),
            ('Roots', '[W]Ask why you rearrange: you can integrate cos x, so the x sin x term is left on its own.')], turn='Write a, then b.'),
 dict(n=13, text='', cols=1, parts=[('a', f'Given that {y} = {E(f"2{x}")}({sin(f"2{x}")} + {cos(f"2{x}")}), show that {DYDX} = 4{E(f"2{x}")} {cos(f"2{x}")}.', 'Shown by:'),
                                   ('b', f'{HF} {I(f"{E(f"2{x}")} {cos(f"2{x}")}")}.', 'Answer:')],
      dyna=[('Starter', 'Begin with the product rule: e²ˣ times the bracket.'.replace('²ˣ', '<sup>2x</sup>')),
            ('Translator', '[W]Turn b into part a divided by 4.')], turn='Show a, then write b.'),
 dict(n=14, text='<b>CHALLENGE QUESTION</b>', cols=1, parts=[('a', f'Find {DXF}({X2}{rt(f"2{x} − 7")}).', YD),
                                   ('b', f'{HF} {I(fr(f"5{X2} − 14{x} + 3", rt(f"2{x} − 7")))}.', 'Answer:')],
      dyna=[('Bridge', 'Like making change: part a covers most of the top; the 3 left over needs its own integral.'),
            ('Slicer', '[W]Step 1: write part a as one fraction. Step 2: split the top of b. Step 3: integrate the extra term with 15.3.')],
      turn='Write a, then b.'),
]
check_skills(Q)
SPOT = None
SUPP = []
PAGES = [('opener1',), ('opener2',), ('questions', [1, 2], True, 'space'), ('questions', [3, 4], False, 'space'),
         ('questions', [5, 6, 7], False, 'space'), ('questions', [8, 9, 10], False, 'space'), ('questions', [11, 12, 13], False, 'space'),
         ('questions', [14], False, 'spaceqr')]
