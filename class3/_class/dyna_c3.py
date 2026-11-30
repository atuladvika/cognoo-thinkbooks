"""Class 3 Chapter 1: every "Dyna Thinking Coach" box title shows Dyna's face (assets/dyna_face.png, cut from
Dyna-Face-Transparent BG.png), not the robot icon (Atul, 30 Nov 2026).
Removes the robot icon (Ocean Blue 24-grid icon scaled .53125) from the chapter-question pages 12-17 and puts Dyna's
face in its place, 12.75 pt, left of each title. Run from class3/: python3 _class/dyna_c3.py  (safe to re-run)."""
import os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'igcse-addmath', '_class'))
from svgtext import texts

ROBOT = re.compile(r'<path transform="matrix\(\.53124997,0,0,\.53124997,[^)]*\)"[^>]*#007fa3[^>]*/>')
MARK = '<!-- Dyna face on Dyna Thinking Coach titles (from _class/dyna_c3.py) -->'
for pg in range(12, 18):
    s = open(f'pages/p{pg}.svg').read()
    titles = [(t['x'], t['y']) for t in texts(s) if t['text'].startswith('Dyna Thinking Coach') and t['size'] > 9]
    s, n = ROBOT.subn('', s)
    if n:
        open(f'pages/p{pg}.svg', 'w').write(s)
    f = f'overlays/p{pg}.html'
    old = open(f).read() if os.path.exists(f) else ''
    old = re.sub(re.escape(MARK) + r'\n<div class="ov">.*?</div>\n', '', old, flags=re.S)      # drop this script's earlier block only
    faces = ''.join(f'<img class="abs" src="assets/dyna_face.png" style="left:{x - 17.2:.2f}pt;top:{y - 9.0:.2f}pt;width:12.75pt;height:12.75pt">'
                    for x, y in titles)
    open(f, 'w').write(old + MARK + f'\n<div class="ov">{faces}</div>\n')
    print(f'page {pg}: removed {n} robot paths, {len(titles)} Dyna faces')
