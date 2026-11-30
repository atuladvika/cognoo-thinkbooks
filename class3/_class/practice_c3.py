"""Class 3 Chapter 1: the 10 supplementary (practice) questions in the SAME block style as the chapter questions
(set by Atul, 30 Nov 2026): number badge, question, options + "My answer", a Dyna Thinking Coach box with two skill
rows (icon, skill name, tag line, guidance for this question) and a YOUR TURN line. Sizes as the chapter pages
(question 9.15 Bold, options 9.15, box title 9.38 Bold, skill 8.25 Bold, tag 6.3, guidance 8.1, YOUR TURN 7.1/8.2 Bold).

The practice set now runs over pages 18-21 (2 + 3 + 3 + 2 questions, then "How did I do?"); the Notes page moves to 22
so the inner pages (3-22) stay even; inside back cover and back cover move to 23 and 24.
Run once from class3/: python3 _class/practice_c3.py   (re-running only rewrites pages 18-21)

Answers, for checking only (never printed): 1 a, 2 d, 3 c, 4 d, 5 b, 6 b, 7 b, 8 b, 9 d, 10 d."""
import os, re, sys, shutil
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(HERE)
AM = os.path.join(os.path.dirname(HERE), 'igcse-addmath', '_class')
sys.path.insert(0, AM)
from svgtext import remove_where, texts
sys.path.insert(0, os.path.join(HERE, '_class'))
import svgbox

NAVY, OCEAN, TURQ, MINT, GREY = '#1e436d', '#007fa3', '#00cfb4', '#d6f7f3', '#cccccc'
ARR = ('<svg viewBox="0 0 8.1 6" style="width:8.1pt;height:6pt;vertical-align:0"><path d="M0.6 3H7.1M4.9 1L7.3 3L4.9 5" fill="none" '
       'stroke="#1e436d" stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/></svg>')   # Poppins has no arrow glyph
TAG = {'Bridge': 'connect to everyday life', 'Starter': 'decide how to begin', 'Slicer': 'break it into small parts',
       'Echo': 'say it in your own words', 'Vault': 'pick what you already know', 'Roots': 'ask why it works',
       'Translator': 'turn words into numbers, pictures or steps'}

Q = [  # (number, Q-ID, question html, extra html, options, (skill, guidance), (skill, guidance), your turn)
 (1, '107808', 'In a certain language, if 1 is coded as A, 2 as B, 3 as C, and so on, how is FLOWER coded in that code?', '',
  ['6121523518', '6121823515', '6211523518', '6218123515'],
  ('Translator', 'Turn each letter into its place in the ABC. A is 1 and B is 2, so <b>F is 6</b>. Count on to find L, O, W, E and R.'),
  ('Slicer', 'Do <b>one letter at a time</b>. Write the six numbers side by side, with no gaps, in the order of the letters.'),
  'Match your long number with the options, digit by digit.'),
 (2, '107809', 'In a certain code, 15789 is written as AXBTC, 2346 is written as MPDU. How is 23549 written in that code?', '',
  ['MPXDT', 'MPADC', 'MPXCD', 'MPXDC'],
  ('Starter', f'Start with the two clues. Pair each digit with the letter under it: in 15789 {ARR} AXBTC, <b>1 is A, 5 is X, 7 is B</b> … Do 2346 {ARR} MPDU the same way.'),
  ('Slicer', 'Now take <b>23549 one digit at a time</b>. Find each digit in your list and write its letter, in order.'),
  'Read your five letters and find the option that matches exactly.'),
 (3, '107811', "If 'knr lin hen' stands for 'everything is fine'; 'nso ons lin' stands for 'there is something' and 'ksa nso wno' stands for 'ask something now'; what would 'there' stand for?", '',
  ['lin', 'nso', 'ons', 'kse'],
  ('Starter', "Begin with a word that is in <b>two sentences</b>. 'is' is in sentence 1 and sentence 2. Which code word is in both of those codes?"),
  ('Slicer', "Do the same for <b>'something'</b> (sentences 2 and 3). Now you know two of the three codes in 'nso ons lin'."),
  "Which code word is left for 'there'?"),
 (4, '107802', 'In a code language if TRAINS is coded as RTIASN, how will PISTOL be coded in the same language?', '',
  ['SITLOP', 'IPSTLO', 'SIFTLO', 'IPTSLO'],
  ('Roots', 'Find the rule. Look at TRAINS in <b>pairs</b>: TR, AI, NS. In RTIASN they are RT, IA, SN. What happens to each pair?'),
  ('Slicer', 'Split PISTOL into pairs too: <b>PI, ST, OL</b>. Use the rule on one pair at a time.'),
  'Join your three new pairs and find that word in the options.'),
 (5, '107806', 'If RAT = 42 and CAT = 57, then LATE = ?', '',
  ['60', '70', '64', '74'],
  ('Roots', 'With A = 1, RAT is 18 + 1 + 20 = 39, not 42. So try counting <b>from the end</b>: Z = 1, Y = 2, X = 3 … Does RAT make 42 now? Does CAT make 57?'),
  ('Translator', 'Turn LATE into four numbers with the rule that works: L, A, T and E, each counted from Z.'),
  'Add your four numbers. Which option is your total?'),
 (6, '107923', 'Arrange the given words in the sequence in which they occur in the dictionary and choose the correct sequence.',
  '<div class="strip">1. Precede&nbsp;&nbsp; 2. Precision&nbsp;&nbsp; 3. Precise&nbsp;&nbsp; 4. Precept&nbsp;&nbsp; 5. Preach&nbsp;&nbsp; 6. Prelude</div>',
  ['5, 3, 1, 4, 2, 6', '5, 1, 4, 3, 2, 6', '5, 1, 3, 4, 2, 6', '5, 1, 4, 2, 3, 6'],
  ('Vault', 'Dictionary order means comparing <b>letter by letter</b>. All six start with PRE, so the 4th letter decides first: Preach (a) and Prelude (l) are easy to place.'),
  ('Slicer', 'Now sort the four <b>PREC</b> words. Look at the next letter (e or i), then the next, until each word has its place.'),
  'Write the six numbers in your order and find the matching option.'),
 (7, '107927', 'Choose the one word which can be formed from the letters of the given word:', '<div class="word">RATIONALISATION</div>',
  ['NATIONALISTIC', 'NATIONALIST', 'SITUATION', 'REALISATION'],
  ('Starter', 'Begin with the long word. Write each letter of RATIONALISATION and <b>how many times</b> it appears (A appears 3 times).'),
  ('Slicer', 'Check <b>one option at a time</b>. Tick each letter you use. Cross the option out if it needs a letter that is missing or used up.'),
  'Which option still has every letter ticked?'),
 (8, '108010', 'Choose the word which is least like the other words in the group.', '',
  ['Apple', 'Carrot', 'Orange', 'Guava'],
  ('Bridge', 'Think of a <b>fruit shop</b> and a <b>vegetable shop</b>. Where would you buy each one?'),
  ('Roots', 'Find what three of the words <b>share</b>. The odd one out is the one that does not share it.'),
  'Which word belongs in the other shop?'),
 (9, '108026', 'In the question four numbers are given; out of these, three are alike in some way but the rest one is different. Choose the one which is different from the others.', '',
  ['27', '18', '15', '14'],
  ('Vault', 'Open your times tables. In which tables do <b>27, 18, 15 and 14</b> appear?'),
  ('Roots', 'Find a rule that fits <b>three</b> of the numbers. Then test it on the fourth one too.'),
  'Which number breaks the rule?'),
 (10, '107845', 'Complete the series: 7, 12, 19, 28, 39, ___', '',
  ['49', '57', '50', '52'],
  ('Slicer', 'Find the <b>gap</b> between neighbours: 7 to 12, 12 to 19, 19 to 28, 28 to 39. Write each gap.'),
  ('Roots', 'Look at the gaps. <b>How do they grow?</b> Use that rule to find the next gap.'),
  'Add the next gap to 39. Which option is it?'),
]
PAGES = {18: (222, [1, 2]), 19: (80, [3, 4, 5]), 20: (80, [6, 7, 8]), 21: (80, [9, 10])}
BOTTOM = 797

DYNA = '<img src="assets/dyna_face.png" style="width:12.75pt;height:12.75pt;display:block">'   # Dyna, not a robot (Atul, 30 Nov 2026)
CSS = f'''<style>
.pq{{position:relative;font-family:Poppins;color:{NAVY}}}
.pq .bd{{position:absolute;left:-28.5pt;top:-3pt;width:21pt;height:21pt;border-radius:50%;background:{NAVY};color:#fff;font-size:10.12pt;font-weight:700;display:flex;align-items:center;justify-content:center}}
.pq .qt{{font-size:9.15pt;font-weight:700;line-height:13.5pt;padding-right:52pt}}
.pq .qid{{position:absolute;right:0;top:1pt;font-size:6.45pt;color:{OCEAN}}}
.pq .strip{{display:inline-block;margin-top:6pt;background:{MINT};border-radius:3pt;padding:3pt 8pt;font-size:9.15pt;line-height:13pt}}
.pq .word{{margin-top:3pt;font-size:9.15pt;font-weight:700;letter-spacing:.14em;color:{OCEAN}}}
.pq .op{{display:flex;align-items:center;margin-top:9pt;height:17.2pt;font-size:9.15pt}}
.pq .op span{{width:105pt}} .pq .op b{{color:{OCEAN};margin-right:4.5pt}}
.pq .ma{{margin-left:auto;display:flex;align-items:center;gap:7pt;font-size:7.5pt;font-weight:500;color:{OCEAN};width:auto}}
.pq .ma i{{display:block;width:21.8pt;height:17.2pt;box-sizing:border-box;border:1pt solid {NAVY};border-radius:4pt}}
.pq .dy{{margin-top:6pt;background:{MINT};border-left:1.9pt solid {TURQ};border-radius:7pt;padding:6pt 10.5pt 5.2pt 12.4pt}}
.pq .dy .h{{display:flex;align-items:center;gap:5pt;font-size:9.38pt;font-weight:700;color:{OCEAN};height:14pt;padding-left:1.6pt}}
.pq .dy .r{{display:flex;border-top:.75pt dashed {GREY};padding:5pt 0 6pt}}
.pq .dy .ic{{flex:none;width:21pt;height:21pt}}
.pq .dy .ic img{{width:21pt;height:21pt;display:block}}
.pq .dy .sk{{flex:none;width:85.5pt;box-sizing:border-box;padding:0 6pt 0 4.5pt;line-height:8pt}}
.pq .dy .sk b{{display:block;font-size:8.25pt;line-height:10pt}} .pq .dy .sk span{{font-size:6.29pt;color:{OCEAN};line-height:7.5pt;display:block}}
.pq .dy .g{{font-size:8.1pt;line-height:11.6pt}}
.pq .dy .yt{{display:flex;align-items:center;gap:6pt;border-top:.75pt dashed {GREY};padding-top:5pt}}
.pq .dy .yt span{{flex:none;background:{TURQ};border-radius:6pt;width:58.5pt;height:11.3pt;font-size:7.12pt;font-weight:700;display:flex;align-items:center;justify-content:center}}
.pq .dy .yt div{{font-size:8.18pt;font-weight:700;line-height:11pt}}
.tsp{{position:relative;border:1pt dashed {GREY};border-radius:8pt;overflow:hidden;min-height:0}}
.tsp .l{{position:absolute;left:13pt;top:9pt;font-family:Poppins;font-size:7.5pt;font-weight:700;letter-spacing:.18em;color:{OCEAN};background:#fff;padding:0 3pt}}
</style>'''

def block(n, qid, qt, extra, opts, s1, s2, yt):
    ops = ''.join(f'<span><b>{"abcd"[i]})</b>{o}</span>' for i, o in enumerate(opts))
    row = lambda sk, g: (f'<div class="r"><div class="ic"><img src="assets/icons/icon_{sk.lower()}.png"></div>'
                         f'<div class="sk"><b>{sk}</b><span>{TAG[sk]}</span></div><div class="g">{g}</div></div>')
    return (f'<div class="pq"><div class="bd">{n}</div><div class="qid">Q-ID {qid}</div><div class="qt">{qt}</div>{extra}'
            f'<div class="op">{ops}<span class="ma">My answer<i></i></span></div>'
            f'<div class="dy"><div class="h">{DYNA}Dyna Thinking Coach</div>{row(*s1)}{row(*s2)}'
            f'<div class="yt"><span>YOUR TURN</span><div>{yt}</div></div></div></div>')

def space(pg):
    return (f'<div class="tsp" style="flex:1"><svg style="position:absolute;inset:0" width="100%" height="100%"><defs>'
            f'<pattern id="dots{pg}" width="13" height="13" patternUnits="userSpaceOnUse"><circle cx="6.5" cy="6.5" r=".8" fill="{GREY}"/></pattern></defs>'
            f'<rect width="100%" height="100%" fill="url(#dots{pg})"/></svg><div class="l">MY THINKING SPACE</div></div>')

HOW = f'''<div style="position:relative;border:1.4pt solid {OCEAN};border-radius:10pt;padding:12pt 14pt;height:118pt;box-sizing:border-box;margin-left:-28.5pt;font-family:Poppins;color:{NAVY}">
  <div style="font-size:11.2pt;font-weight:700;color:{OCEAN};margin-bottom:6pt">How did I do?</div>
  <div style="font-size:8.2pt;line-height:18.5pt">Questions I tried <span style="display:inline-block;width:42pt;border-bottom:.75pt dashed {NAVY}"></span> /10</div>
  <div style="font-size:8.2pt;line-height:18.5pt">Questions I got right online <span style="display:inline-block;width:42pt;border-bottom:.75pt dashed {NAVY}"></span> /10</div>
  <div style="font-size:8.2pt;line-height:18.5pt">The thinking skill that helped me most <span style="display:inline-block;width:200pt;border-bottom:.75pt dashed {NAVY}"></span></div>
  <div style="position:absolute;right:12pt;top:10pt;width:84pt;height:96pt;box-sizing:border-box;border:1.4pt solid {TURQ};border-radius:8pt;background:#fff;display:flex;flex-direction:column;align-items:center;padding-top:6pt">
    <img src="assets/CGN000002.png" style="width:60pt;height:60pt;display:block">
    <div style="font-size:5.8pt;font-weight:700;line-height:7pt;text-align:center;margin-top:3pt">Scan to get help from<br>Dyna Thinking Coach</div>
  </div>
</div>'''

def footer_num(p):
    cx = 61.18 if p % 2 == 0 else 551.67
    return (f'<div class="abs" style="left:{cx-17:.2f}pt;top:807.73pt;width:34pt;height:21pt;box-sizing:border-box;border:1.1pt solid {TURQ};'
            f'background:{MINT};border-radius:6pt;display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:700;font-size:10.49pt;color:{NAVY}">{p}</div>')

# ---------- move Notes, inside back cover and back cover (first run only) ----------
if not os.path.exists('pages/p24.svg'):
    for old, new in ((22, 24), (21, 23)):
        shutil.move(f'pages/p{old}.svg', f'pages/p{new}.svg')
        if os.path.exists(f'overlays/p{old}.html'): shutil.move(f'overlays/p{old}.html', f'overlays/p{new}.html')
    s = open('pages/p20.svg').read()                       # Notes: page number 20 -> 22 (even page, same side)
    s = re.sub(r'(<tspan[^>]*>)2(</tspan>\s*<tspan[^>]*>)0(</tspan>)', r'\g<1>2\g<2>2\3', s, count=1) if '>20<' not in s else s.replace('>20<', '>22<', 1)
    open('pages/p22.svg', 'w').write(s); os.remove('pages/p20.svg')
    for f in ('overlays/p18.html', 'overlays/p19.html'):  # the v12 hint-line overlays are replaced below
        if os.path.exists(f): os.remove(f)
    # page 18: keep band and GO ONLINE box, remove the old question blocks
    s = open('pages/p18.svg').read()
    s, _ = remove_where(s, lambda t: 214 < t['y'] < 800)
    s, _ = svgbox.remove(s, lambda bb, e: bb[1] > 214 and bb[3] < 802)     # follows parent transforms (skill icons)
    open('pages/p18.svg', 'w').write(s)
    for pg in (19, 20, 21):
        fs = open(f'{AM}/frame_{"even" if pg % 2 == 0 else "odd"}.svg').read().replace('PFX_', f'pr{pg}_')
        open(f'pages/p{pg}.svg', 'w').write(fs)

# ---------- practice pages ----------
byn = {q[0]: q for q in Q}
for pg, (top, nums) in PAGES.items():
    body = ''.join(f'<div style="margin-bottom:21pt">{block(*byn[n])}</div>' for n in nums)
    tail = (f'<div style="margin-left:-28.5pt;flex:1;display:flex">{space(pg)}</div>' if pg != 21 else
            f'<div style="flex:1;display:flex;flex-direction:column;gap:12pt"><div style="margin-left:-28.5pt;flex:1;display:flex">{space(pg)}</div>{HOW}</div>')
    html = (f'<!-- Practice questions in the chapter-question style (from _class/practice_c3.py) -->\n<div class="ov">\n{CSS}\n'
            + (footer_num(pg) if pg != 18 else '') +
            f'<div class="abs" style="left:76.9pt;top:{top}pt;width:487.5pt;height:{BOTTOM - top}pt;display:flex;flex-direction:column">{body}{tail}</div>\n</div>\n')
    open(f'overlays/p{pg}.html', 'w').write(html)
print('practice pages 18-21 written; Notes 22, inside back cover 23, back cover 24')
