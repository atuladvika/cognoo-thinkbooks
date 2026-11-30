"""Class 3 Chapter 1, practice pages 18-19: THINKING HINT cards answer the skill for each question.
Set by Atul, 30 Nov 2026: the skill is shown by its icon only (no name, no standard Thinking Question); beside it, one
hint line that applies that skill to this question, in the way of the Dyna boxes, stopping one step short (no answer).

Removes the old skill name and simple-words question from pages/p18.svg, p19.svg (icons and cards stay) and writes the
hint lines to overlays/p18.html, p19.html. Run from class3/: python3 _class/hints_c3.py  (safe to re-run)

Answers, for checking only (never printed): 1 a, 2 d, 3 c, 4 d, 5 b, 6 b, 7 b, 8 b, 9 d, 10 d."""
import os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'igcse-addmath', '_class'))
from svgtext import texts, remove_where
from fontTools.ttLib import TTFont

NAVY = '#1e436d'
SIZE, LEAD, WIDTH = 7.4, 9.4, 176.0        # type as before (7.4 pt Regular); card text column 160.2 / 382.2 pt
# (page, card centre y in pt, left hint, right hint); card order = the icons already printed
HINTS = [
 (18, 298.0, 'Give each letter its place in the ABC: F is 6. Now write L, O, W, E and R as numbers too.',
             'Write the numbers side by side, one letter at a time. Then check the options digit by digit.'),
 (18, 409.0, 'Start by pairing each digit with its letter: in 15789 = AXBTC, 1 is A and 5 is X. Make a full list.',
             'Take 23549 one digit at a time. Find each digit in your list and write its letter, in order.'),
 (18, 520.0, 'Begin with a word that is in two sentences, like "is". Which code word is in both of those codes?',
             'Find the code for "something" the same way. Then look at "nso ons lin" again.'),
 (18, 631.5, 'Look at TRAINS in pairs: TR, AI, NS. What happens to each pair in RTIASN?',
             'Split PISTOL into pairs too: PI, ST, OL. Use the same rule on each pair, one at a time.'),
 (18, 735.0, 'A = 1 to Z = 26 does not give 42 for RAT. Try counting from the end: Z = 1, Y = 2, X = 3 …',
             'Write L, A, T and E as numbers with the rule that works for RAT and CAT. Then add them.'),
 (19, 179.0, 'ABC order means letter by letter. All six start with PRE, so compare the 4th letters first.',
             'Group the words that start with PREC. Sort them by the next letter, then the next, until all fit.'),
 (19, 287.0, 'Begin by writing each letter of RATIONALISATION and how many times it appears.',
             'Check one option at a time. Cross it out when it needs a letter that is missing or used up.'),
 (19, 390.5, 'Think of a fruit shop and a vegetable shop. Where would you buy each of these?',
             'Find what three of them share. The odd one out is the one that does not share it.'),
 (19, 504.0, 'Use your times tables. In which tables do 27, 18, 15 and 14 appear?',
             'Find a rule that fits three of the numbers. Then test it on the fourth.'),
 (19, 605.0, 'Find the gap between neighbours: 7 to 12, 12 to 19, 19 to 28, 28 to 39.',
             'Look at the gaps you found. What rule do they follow? Use it to find the next gap.'),
]

f = TTFont('fonts/Poppins-Regular.ttf'); cm, hm, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
w = lambda s: sum(hm[cm.get(ord(c), cm[ord('?')])][0] for c in s) * SIZE / upm
def lines(s):
    out, cur = [], ''
    for word in s.split():
        t = (cur + ' ' + word).strip()
        if w(t) <= WIDTH: cur = t
        else: out.append(cur); cur = word
    return out + [cur]

for pg in (18, 19):
    s = open(f'pages/p{pg}.svg').read()
    s, gone = remove_where(s, lambda t: (abs(t['x'] - 160.2) < 0.6 or abs(t['x'] - 382.2) < 0.6) and 7.2 < t['size'] < 8.4)
    if gone:
        open(f'pages/p{pg}.svg', 'w').write(s)
    divs = []
    for p, cy, *pair in HINTS:
        if p != pg: continue
        for x, text in zip((160.2, 382.2), pair):
            n = len(lines(text)); assert n <= 3, (text, n)
            divs.append(f'<div class="abs" style="left:{x}pt;top:{cy - n * LEAD / 2:.1f}pt;width:{WIDTH + 4}pt;font-family:Poppins;font-size:{SIZE}pt;'
                        f'line-height:{LEAD}pt;color:{NAVY}">{text}</div>')
    open(f'overlays/p{pg}.html', 'w').write('<!-- THINKING HINT lines (from _class/hints_c3.py) -->\n<div class="ov">\n' + '\n'.join(divs) + '\n</div>\n')
    print(f'page {pg}: removed {len(gone)} old text items, wrote {len(divs)} hint lines')
