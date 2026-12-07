"""Chapter 12: Calculus – Differentiation 1, Chapter Summary (2 pages before Exercise 12.1).
Key ideas follow the coursebook's Summary (p. 318) and Sections 12.1 to 12.10, in short form.
The Watch Out! cautions collect the traps of Exercises 12.1 to 12.10 (coursebook pp. 282-318, read 1 Dec 2026).
Exercises 12.1 and 12.2 are built (multi-part blocks are named by label, e.g. 'Q 1 a–e'). For Exercises 12.3 to 12.10, which are not
built yet, the cautions name whole question numbers; review these references when each exercise is built and its own
Watch out! table is written.
Question Alerts (red flags) are set on the questions themselves (key 'flag' in the exercise files)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))

from glyphs_svg import sym
DL = sym('δ')
x = '<i>x</i>'; y = '<i>y</i>'; n = '<i>n</i>'; t = '<i>t</i>'; m = '<i>m</i>'
DD = f'd{y}/d{x}'
def pw(b, p): return f'{b}<sup>{p}</sup>'
def rt(e): return f'√<span style="text-decoration:overline">{e}</span>'

CH = dict(num=12, title='Calculus – Differentiation 1', exercise='Summary', first_page=86,
          subject='Cambridge IGCSE &amp; O Level Additional Mathematics',
          lecture_qr=None, dyna_qr=None,   # Chapter 12 Dyna code (Cognoo pathway for Exercises 12.1 to 12.10) not issued yet
          count_line='')

KEY = [
    ('grad', 'The gradient function', [
        f'If {y} = {pw(x, n)}, then {DD} = {n}{pw(x, f"{n} − 1")}.',
        'Differentiate term by term; a number on its own gives 0.',
        f'{DD} at a point is the gradient of the curve there.']),
    ('chain', 'Chain, product and quotient rules', [
        f'Chain: {DD} = d{y}/d<i>u</i> × d<i>u</i>/d{x}. Outside first, times the inside.',
        'Product (<i>uv</i>): <i>u</i> × d<i>v</i>/d' + x + ' + <i>v</i> × d<i>u</i>/d' + x + '.',
        'Quotient (<i>u</i>/<i>v</i>): (<i>v</i> d<i>u</i> − <i>u</i> d<i>v</i>) over <i>v</i><sup>2</sup>.']),
    ('tan', 'Tangents, small changes and rates', [
        f'Tangent: {y} − {y}<sub>1</sub> = {m}({x} − {x}<sub>1</sub>). Normal gradient: −1/{m}.',
        f'Small change: {DL}{y} ≈ {DD} × {DL}{x}.',
        f'Rate: d{y}/d{t} = {DD} × d{x}/d{t}.']),
    ('stat', 'Stationary points', [
        f'At a stationary point, {DD} = 0.',
        f'Second derivative &gt; 0: minimum; &lt; 0: maximum.',
        'Practical problems: one variable, differentiate, set to 0.']),
]

# id, caution, example, where (exercise: question numbers or block labels)
CAUTIONS = [
    ('C1', 'Write roots and fractions as powers first.', f'{rt(x)} = {pw(x, "½")}, 1/{pw(x, 2)} = {pw(x, "−2")}, 1/({x} + 4) = ({x} + 4)<sup>−1</sup>.',
     {'12.1': ['Q 1 f–j', 'Q 1 k–o', 'Q 1 p–t', 'Q 2 d–f', 'Q 2 g–i'], '12.2': [2, 3, 5, 8], '12.3': [1, 2, 6], '12.4': [5, 6, 7]}),
    ('C2', 'A negative power goes <b>further</b> from 0.', f'{pw(x, "−2")} gives −2{pw(x, "−3")}, not −2{pw(x, "−1")}.',
     {'12.1': ['Q 1 a–e', 'Q 1 f–j', 'Q 1 k–o', 'Q 2 d–f'], '12.2': [2]}),
    ('C3', '<b>Never</b> differentiate the top and bottom, or each bracket, on its own.', f'Simplify or expand first, or use the product or quotient rule.',
     {'12.1': ['Q 1 p–t', 'Q 2 g–i', 'Q 2 j–l', 'Q 2 m–o'], '12.3': [1], '12.4': [1, 5]}),
    ('C4', 'A number on its own differentiates to 0.', f'{pw(x, 3)} + 4 gives 3{pw(x, 2)}, not 3{pw(x, 2)} + 4.', {'12.1': ['Q 2 a–c', 3]}),
    ('C5', f'Differentiate first, then put in the {x}-coordinate.', f'At (1, −1), use {x} = 1 in {DD}, not {y} = −1.',
     {'12.1': [3, 4, 5, 6, 7, 10, 11], '12.2': [4, 5, 6, 7], '12.3': [2, 3, 4], '12.4': [2, 4, 6]}),
    ('C6', 'Chain rule: multiply by the derivative of the inside.', f'(2{x} + 3)<sup>8</sup> gives 8(2{x} + 3)<sup>7</sup> × 2.', {'12.2': [1, 2, 3, 4, 8]}),
    ('C7', 'Product rule has <b>two</b> terms: never just multiply the two derivatives.', f'{x}<sup>2</sup>({x} + 4): {x}<sup>2</sup> × 1 + ({x} + 4) × 2{x}.',
     {'12.3': [1, 2, 3, 4, 5, 6]}),
    ('C8', 'Quotient rule: the order on top matters, and the bottom is squared.', f'<i>v</i> d<i>u</i>/d{x} − <i>u</i> d<i>v</i>/d{x}, over <i>v</i><sup>2</sup>.',
     {'12.4': [1, 2, 3, 4, 5, 6, 7, 8]}),
    ('C9', f'The normal is at right angles: its gradient is −1/{m}.', 'Tangent gradient 4 gives normal gradient −¼.',
     {'12.5': [2, 3, 4, 5, 8, 9, 10, 11, 12, 13]}),
    ('C10', f'Small change: use {DD} at the <b>starting</b> value of {x}.', f'From {x} = 2 to 2.01: {DL}{y} ≈ ({DD} at {x} = 2) × 0.01.', {'12.6': [1, 2, 3, 4, 5, 6, 7, 8]}),
    ('C11', 'Rates: link them with the chain rule. Given a volume or area, find the length first.', f'd<i>V</i>/d{t} = d<i>V</i>/d<i>r</i> × d<i>r</i>/d{t}.',
     {'12.7': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]}),
    ('C12', f'Stationary point: {DD} = 0. Then decide its nature.', 'Use the second derivative or the gradient on each side.',
     {'12.8': [4, 5], '12.9': [1, 2, 3, 4, 5, 6, 7, 8], '12.10': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]}),
]

KEY_H = 145   # shorter key-idea cards, so the seven Question Alerts fit above the footer
PAGES = [('summary1',), ('summary2',)]
