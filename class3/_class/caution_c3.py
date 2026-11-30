"""Class 3 Chapter 1: Watch out! in the caution style (as the IGCSE Add Maths guide, set by Atul 29 Nov 2026).

1. Page 11, opener section 5 "Watch out!": the old navy/mint table is removed from pages/p11.svg and redrawn in
   overlays/p11.html: Caution Cream panel, Caution Amber left bar and badge, amber eye icon, Caution Tint header row,
   amber hairlines between rows. Type sizes as before (heading 13.1, subtitle 7.5, table 8.0).
2. Question pages: every question named in the Watch out! table gets the eyes badge in the left gutter under its
   number (absolute, adds no height), as promised on page 4 ("Look for the eyes").
Run once from class3/: python3 _class/caution_c3.py   (safe to re-run: it checks markers first)"""
import os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'igcse-addmath', '_class'))
from svgtext import remove_where
from svgtree import etree, find, drop, NS

NAVY, OCEAN = '#1e436d', '#007fa3'
AMBER, CREAM, TINT = '#F2A33A', '#FFF4E0', '#FCE3B0'
EYE = lambda pt: (f'<svg viewBox="0 0 24 24" width="{pt}pt" height="{pt}pt" fill="none" stroke="{NAVY}" stroke-width="2.2" stroke-linecap="round" '
                  f'stroke-linejoin="round" style="display:block"><path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/>'
                  f'<circle cx="12" cy="12" r="3" fill="{NAVY}"/></svg>')
MONO = lambda t, hi=False: (f'<span style="font-family:\'DejaVu Sans Mono\';font-size:7.8pt;' +
                            (f'font-weight:700;color:{OCEAN}' if hi else '') + f'">{t}</span>')
ROWS = [  # (question, page, badge baseline y, Watch for, Example)
    ('Q 1', 12, 312.0, 'Letters must sit <b>together</b>, side by side.', MONO('…Q') + MONO('FIVE', 1) + MONO('Z…') + ' hides FIVE.'),
    ('Q 8', 15, 285.0, 'Use <b>only</b> the letters in the circles.', 'Letters in other shapes do not count, not even O.'),
    ('Q 9', 15, 543.7, 'Look for the whole name <b>side by side, in the same order</b>.',
     MONO('…Z') + MONO('NINE', 1) + MONO('P…') + ' hides NINE. ' + MONO('…NIXNE…') + ' does not.'),
    ('Q 10', 16, 94.5, 'A letter can be <b>used again and again</b>.', 'One E can fill every E in SEVENTEEN.'),
    ('Q 13', 17, 94.5, 'Count a repeated letter <b>each time</b> it appears.', 'ELEVEN = 6 letters, not 4.'),
]

# ---------- 1. page 11 ----------
s = open('pages/p11.svg').read()
s, gone = remove_where(s, lambda t: 205 < t['y'] < 405)
if gone:                                   # first run only; later runs find nothing left to remove
    root = etree.fromstring(s.encode())
    for e in find(root, lambda bb, e: bb[1] > 200 and bb[3] < 410 and e.getparent().tag not in (NS + 'clipPath', NS + 'mask')):
        drop(e)
    s = etree.tostring(root, encoding='unicode')
    open('pages/p11.svg', 'w').write(s)
    print('page 11: removed', len(gone), 'old Watch out! text items')

rows = ''.join(f'<tr style="border-top:.5pt solid {AMBER}"><td style="padding:0 6pt;height:26pt;font-weight:700">{q}</td>'
               f'<td style="padding:0 6pt">{w}</td><td style="padding:0 6pt">{x}</td></tr>' for q, _, _, w, x in ROWS)
p11 = f'''<!-- Watch out! in the caution style (from _class/caution_c3.py) -->
<div class="ov">
<div class="abs" style="left:46pt;top:200pt;width:521pt;height:196pt;box-sizing:border-box;background:{CREAM};border-left:3.1pt solid {AMBER};border-radius:0 8.5pt 8.5pt 0;padding:8pt 10pt 0 9pt;font-family:Poppins;color:{NAVY}">
  <div style="display:flex;align-items:center;gap:6pt;height:22pt">
    <div style="flex:none;width:19.5pt;height:19.5pt;border-radius:50%;background:{AMBER};color:{NAVY};font-size:9.8pt;font-weight:700;display:flex;align-items:center;justify-content:center">5</div>
    <div style="flex:none;width:17pt;height:17pt;border-radius:50%;background:{AMBER};display:flex;align-items:center;justify-content:center">{EYE(12.5)}</div>
    <div style="font-size:13.1pt;font-weight:700;line-height:15pt">Watch out!</div>
    <div style="font-size:7.5pt;color:{OCEAN};margin-left:6pt;margin-top:2pt">The letter rule changes from question to question.</div>
  </div>
  <table style="width:100%;margin-top:7pt;border-collapse:collapse;font-size:8pt;line-height:10.5pt;table-layout:fixed">
    <tr style="background:{TINT};font-weight:700"><td style="width:50pt;padding:0 6pt;height:22pt">Question</td><td style="width:232pt;padding:0 6pt">Watch for</td><td style="padding:0 6pt">Example</td></tr>
    {rows}
  </table>
</div>
</div>
'''
open('overlays/p11.html', 'w').write(p11)

# ---------- 2. eyes badges on the questions ----------
MARK = '<!-- eyes badges: Watch out! questions (from _class/caution_c3.py) -->'
by_page = {}
for q, pg, y, _, _ in ROWS:
    by_page.setdefault(pg, []).append(
        f'<div class="abs" title="Watch out" style="left:51.8pt;top:{y + 11:.1f}pt;width:17pt;height:17pt;border-radius:50%;background:{AMBER};'
        f'display:flex;align-items:center;justify-content:center">{EYE(12.5)}</div>')
for pg, items in by_page.items():
    f = f'overlays/p{pg}.html'
    old = open(f).read() if os.path.exists(f) else ''
    old = re.sub(re.escape(MARK) + r'\n<div class="ov">\n.*?\n</div>\n', '', old, flags=re.S)   # drop this script's earlier block only
    open(f, 'w').write(old + MARK + '\n<div class="ov">\n' + '\n'.join(items) + '\n</div>\n')
print('eyes badges on pages', sorted(by_page))
