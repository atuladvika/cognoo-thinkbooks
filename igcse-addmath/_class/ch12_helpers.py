"""Shared maths helpers and skill tables for the Chapter 12 exercise files (12.3 onwards)."""
x = '<i>x</i>'; y = '<i>y</i>'; a = '<i>a</i>'; b = '<i>b</i>'; n = '<i>n</i>'; u = '<i>u</i>'; v = '<i>v</i>'; t = '<i>t</i>'
def fr(p, q):
    return f'<span class="frac"><span>{p}</span><span>{q}</span></span>'
def rt(e):
    return f'√<span style="text-decoration:overline">{e}</span>'
def cbrt(e):
    return f'<sup>3</sup>√<span style="text-decoration:overline">{e}</span>'
def pw(base, p):
    return f'{base}<sup>{p}</sup>'
X2, X3 = pw(x, 2), pw(x, 3)
DYDX = fr(f'd{y}', f'd{x}')
DD = f'd{y}/d{x}'
D2 = fr(f'd<sup>2</sup>{y}', f'd{x}<sup>2</sup>')
DD2 = f'd<sup>2</sup>{y}/d{x}<sup>2</sup>'
D1 = 'Derivative:'
DIFF = f'Differentiate with respect to {x}.'
SUBJ = 'Cambridge IGCSE &amp; O Level Additional Mathematics'
TITLE = 'Calculus – Differentiation 1'
def count_line(ex, nq, topic):
    return f'Exercise {ex} · {nq} questions · {topic} · Goes with Chapter 12 of your Additional Mathematics Coursebook'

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
def q(num, text, write, dyna, turn, **kw):
    return dict(n=num, text=text, write=write, dyna=dyna, turn=turn, **kw)
def check_skills(Q):
    """Every one of the 7 skills is used in the exercise."""
    used = {s for q_ in Q for s, _ in q_['dyna']}
    assert used == set(SK), f'skills missing: {set(SK) - used}'
