"""Chapter 2: Simultaneous equations and quadratics, Chapter Summary (2 pages before Exercise 2.1).
Key ideas follow the coursebook's Summary (p. 48) and Sections 2.1 to 2.6, in short form.
The Watch Out! cautions collect the traps of Exercises 2.1 to 2.6 (coursebook pp. 30-48, read 29 Nov 2026).
Exercise 2.1 is built (its pair blocks are named by label, e.g. 'Q 3–4'). For Exercises 2.2 to 2.6, which are not built yet,
the cautions name whole question numbers; they mark every block of that question once its file exists. Review these
references when each exercise is built and its own Watch out! table is written.
Question Alerts (red flags) are set on the questions themselves (key 'flag' in the exercise files).
Coursebook slips noticed while reading (worth a word in the lectures, never printed here):
 - Worked example 1 states x^2 + 4y^2 = 8 but works with x^2 - 4y^2 = 8 (p. 30).
 - Completing the square for 2x^2 - 8x - 14 (p. 33) switches between +14, +7, +3 and +6 part-way through.
 - Section 2.4 (p. 40): "Solve 2x - 5 < 9 / expand brackets / 2x - 10 < 9" should start from 2(x - 5) < 9.
 - Worked example 9 writes (k - 2^2) for (k - 2)^2; Worked example 10 writes (-6^2) for (-6)^2."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))

x = '<i>x</i>'; y = '<i>y</i>'; k = '<i>k</i>'
a, b, c = '<i>a</i>', '<i>b</i>', '<i>c</i>'
def md(e): return f'<span class="mod"><span>{e}</span></span>'
DISC = f'{b}<sup>2</sup> − 4{a}{c}'

CH = dict(num=2, title='Simultaneous equations and quadratics', exercise='Summary', first_page=76,
          subject='Cambridge IGCSE &amp; O Level Additional Mathematics',
          lecture_qr=None, dyna_qr=None,   # Chapter 2 Dyna code (Cognoo pathway for Exercises 2.1 to 2.6) not issued yet
          count_line='')

KEY = [
    ('sim', 'Simultaneous equations', [
        f'Make {x} or {y} the subject of the <b>linear</b> equation.',
        'Substitute it into the other equation and solve the quadratic.',
        f'Each solution is a pair ({x}, {y}): find {y} from the linear equation.']),
    ('turn', 'Completing the square', [
        f'f({x}) = {a}({x} − <i>h</i>)<sup>2</sup> + <i>k</i> has its turning point at (<i>h</i>, <i>k</i>).',
        f'{a} &gt; 0: a minimum point. {a} &lt; 0: a maximum point.',
        'It gives the range, the line of symmetry and the sketch.']),
    ('ineq', 'Moduli and inequalities', [
        f'{y} = {md("f(" + x + ")")}: reflect the part below the {x}-axis.',
        f'To solve f({x}) &gt; 0, sketch {y} = f({x}) and find its roots.',
        f'Above the {x}-axis, f({x}) &gt; 0. Below it, f({x}) &lt; 0.']),
    ('disc', 'Roots and the discriminant', [
        f'{DISC} &gt; 0: two distinct roots; = 0: two equal roots; &lt; 0: no real roots.',
        f'Line and curve: substitute, then look at {DISC}.',
        f'{DISC} = 0 means the line is a <b>tangent</b> to the curve.']),
]

# id, caution, example, where (exercise: question numbers or block labels)
CAUTIONS = [
    ('C1', f'Find each partner from the <b>linear</b> equation.', f'{y}<sup>2</sup> = 9 gives {y} = 3 or −3; the line keeps only one.',
     {'2.1': ['Q 3–4', 'Q 11–12', 'Q 13–14', 19]}),
    ('C2', 'Never divide by an unknown: it may be 0. Factorise.', f'{x}<sup>2</sup> = 5{x} gives {x}({x} − 5) = 0, so keep {x} = 0.', {'2.1': ['Q 5–6']}),
    ('C3', 'Square the <b>whole</b> bracket.', f'({y} + 3)<sup>2</sup> = {y}<sup>2</sup> + 6{y} + 9, not {y}<sup>2</sup> + 9.',
     {'2.1': ['Q 7–8', 'Q 9–10', 'Q 15–16', 19, 22, 24], '2.5': [8, 9, 10]}),
    ('C4', 'Expand brackets first: a part you know may appear.', f'If {x}{y} = 5, then {x}{y} + 3{x} = 5 + 3{x}.', {'2.1': ['Q 17–18']}),
    ('C5', '<b>Both</b> points first, then length, midpoint or ratio.', 'Label A and B as the question describes them.', {'2.1': [22, 23, 24, 25, 26]}),
    ('C6', f'Take out the number in front of {x}<sup>2</sup> first.', f'2{x}<sup>2</sup> − 8{x} + 3 = 2({x}<sup>2</sup> − 4{x}) + 3.',
     {'2.2': [4, 7, 8, 9, 11, 12, 14, 15], '2.3': [3]}),
    ('C7', f'A minus in front of {x}<sup>2</sup> gives a <b>maximum</b> point.', f'{y} = 10 − 2({x} − 2)<sup>2</sup> is highest at (2, 10).',
     {'2.2': [1, 5, 6, 7, 11, 12, 13, 16], '2.3': [2]}),
    ('C8', 'For an inverse, the domain must start at the turning point.', f'{x}<sup>2</sup> − 2{x} has an inverse for {x} ≥ 1, not for all {x}.',
     {'2.2': [10, 13, 14, 15, 16]}),
    ('C9', f'For {y} = {md("f(" + x + ")")}, reflect only the part below the {x}-axis.', 'A minimum point (1, −4) becomes (1, 4).',
     {'2.3': [1, 2, 3, 4, 5, 6]}),
    ('C10', f'{md("f(" + x + ")")} = {k} means f({x}) = {k} or f({x}) = −{k}. Check each root.', 'One of the cases may have no real roots.',
     {'2.3': [7, 8], '2.4': [5]}),
    ('C11', 'Sketch the curve, then read where it is above or below the axis.', f'({x} + 1)({x} − 4) &gt; 0 gives two separate ranges.',
     {'2.4': [1, 2, 3, 4, 6], '2.6': [4, 7, 8]}),
    ('C12', 'Multiply or divide by a negative number: reverse the sign.', f'−3{x} ≥ 12 gives {x} ≤ −4.', {'2.4': [3], '2.5': [3, 4]}),
    ('C13', f'Rearrange to {a}{x}<sup>2</sup> + {b}{x} + {c} = 0 before you read {a}, {b} and {c}.', f'In 3{x}<sup>2</sup> − 4{x} + 5 − {k} = 0, {c} = 5 − {k}.',
     {'2.5': [5, 7, 8, 9, 10, 11], '2.6': [1, 2, 3, 4, 5, 6, 7, 8, 9]}),
    ('C14', f'“Meets” or “intersects” includes touching: {DISC} ≥ 0.', 'Tangent: = 0. Two distinct points: &gt; 0. Does not meet: &lt; 0.',
     {'2.5': [1, 2, 3, 4, 6], '2.6': [1, 2, 3, 5, 7, 9]}),
    ('C15', f'If the {x}<sup>2</sup> term contains {k}, check that it is not 0.', f'{k}{x}<sup>2</sup> − 4{x} + 8 = 0 is not a quadratic when {k} = 0.',
     {'2.5': [3, 5, 6, 11]}),
]

PAGES = [('summary1',), ('summary2',)]
