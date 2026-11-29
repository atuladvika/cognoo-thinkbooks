"""Chapter 1: Functions, Chapter Summary (2 pages before the first exercise).
Key ideas follow the coursebook's Summary (p. 21), in short form. The Watch Out! cautions collect the traps of
Exercises 1.1 to 1.7; questions they apply to carry the eyes symbol and the caution number (refs below).
Question Alerts (red flags) are set on the questions themselves (key 'flag' in the exercise files)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_class'))
from glyphs_svg import MAP, IN, R

x = '<i>x</i>'; y = '<i>y</i>'
INV = '<sup>−1</sup>'
def md(e): return f'<span class="mod"><span>{e}</span></span>'

CH = dict(num=1, title='Functions', exercise='Summary', first_page=12, subject='Cambridge IGCSE &amp; O Level Additional Mathematics',
          lecture_qr=None, dyna_qr='CGN000024', count_line='')

KEY = [
    ('map', 'Functions', [
        f'A <b>function</b> maps each input to exactly one output.',
        'One-one and many-one mappings are functions; one-many is not.',
        f'<b>Domain</b>: the inputs. <b>Range</b>: the outputs.']),
    ('mod', 'Modulus', [
        f'{md(x)} is the size of {x} without its sign: never negative.',
        f'{md("<i>A</i>")} = <i>k</i> (<i>k</i> ≥ 0) means <i>A</i> = <i>k</i> or <i>A</i> = −<i>k</i>.',
        f'{y} = {md("f(" + x + ")")}: reflect the part below the {x}-axis.']),
    ('comp', 'Composite functions', [
        f'fg({x}) means g acts first, then f.',
        f'f<sup>2</sup>({x}) means f(f({x})).',
        'g’s outputs must lie in the domain of f.']),
    ('inv', 'Inverse functions', [
        f'f{INV} undoes f; it exists only if f is one-one.',
        f'Domain of f{INV} = range of f, and the other way round.',
        f'f and f{INV} are reflections in {y} = {x}.']),
]

# id, caution, example, where (exercise: question numbers or block labels)
CAUTIONS = [
    ('C1', 'Try opposite inputs.', f'{x}<sup>2</sup> and {md(x)} give 2 and −2 the same output; {x}<sup>3</sup> does not.', {'1.1': [2, 3, 6]}),
    ('C2', 'Read the domain first: it can change the answer.', f'{x} = −3 is not allowed when {x} &gt; 0.', {'1.1': [5, 7], '1.2': [6], '1.3': [9, 11, 12]}),
    ('C3', 'One input with two outputs is one-many: not a function.', '± gives two outputs for each input.', {'1.1': [8], '1.2': [1]}),
    ('C4', 'Check the turning point or corner inside the domain, not only the ends.', f'For {x}<sup>2</sup> on −1 ≤ {x} ≤ 3, check {x} = 0 too.',
     {'1.2': ['Q 2 d–f', 7], '1.5': [4, 5, 7]}),
    ('C5', f'Write a range in terms of f({x}), not {x}.', f'“f({x}) ≥ 2”, not “{x} ≥ 2”.', {'1.2': [4, 5]}),
    ('C6', 'Order matters in a composite.', f'fg(2) = f(g(2)): g acts first. f<sup>2</sup>(3) is not f(3) × f(3).', {'1.3': [1, 2, 3]}),
    ('C7', 'The inner output must be allowed in the outer function.', f'If g needs inputs &gt; 3, then you need f({x}) &gt; 3 for gf.', {'1.3': [14, 15, 16, 19, 20, 21]}),
    ('C8', 'A modulus is never negative: check every answer.', f'{md("<i>A</i>")} = <i>B</i> needs <i>B</i> ≥ 0.',
     {'1.4': ['Q 1 g–i', 'Q 2 d–f', 'Q 3 a–c', 'Q 3 d–f', 'Q 3 g–i'], '1.5': [6, 8]}),
    ('C9', f'{x} can never make a denominator 0.', f'If the bottom is {x} + 3, then {x} ≠ −3.', {'1.4': ['Q 2 a–c']}),
    ('C10', 'A number outside the modulus moves the V; a minus in front flips it.', f'{y} = 4 − {md(x)} has its highest point at (0, 4).',
     {'1.5': ['Q 3 a–c', 'Q 3 d–e']}),
    ('C11', 'Keep the square root the domain allows.', f'{x} ≥ −5 means {x} + 5 ≥ 0, so use the + root.', {'1.6': [1, 3, 6, 7]}),
    ('C12', 'Only one-one functions have an inverse; domain and range swap.', f'{md(x)} on −1 ≤ {x} ≤ 1 has no inverse.', {'1.6': [12, 14, 15], '1.7': [7]}),
    ('C13', f'Reflect every key point in {y} = {x}, including the end points.', f'(4, 1) on f gives (1, 4) on f{INV}.', {'1.7': [1, 2, 3, 5, 6]}),
]

PAGES = [('summary1',), ('summary2',)]
