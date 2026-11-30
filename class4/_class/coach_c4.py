"""Class 4 pages 4 and 5 (copied from class3/_class/coach_c3.py, class words changed only): "The Thinking Coach: From Answers to Thinking", redrawn as infographics with very
little text, in the style of the approved IGCSE Add Maths pages 6-7 (igcse-addmath/_class/coach_pages.py).
Reviewed by Atul 30 Nov 2026 (v2: FROM -> TO link; letter tags A-D for sub-parts); used from v11.

Usage: python3 _class/coach_c4.py .        (from class4/)
Writes <out>/pages/p04.svg, p05.svg (plain frames with running header and footer) and
<out>/overlays/p04.html, p05.html. Copy them over the class3 build to print the two pages. Page 5 mock: Chapter 1, Q 7 with its printed skills (Bridge, Slicer)."""
import os, sys, shutil
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))           # class4/
AM = os.path.join(os.path.dirname(HERE), 'igcse-addmath', '_class')
sys.path.insert(0, AM)
from coach_pages import STYLE, ic, I, icon, section, ARROW, EYE_BIG, NAVY, OCEAN, TURQ, MINT
from svgtext import remove_where

AMBER, CREAM, TINT = '#F2A33A', '#FFF4E0', '#FCE3B0'      # Watch out! caution colours only
I.update({
 'blocks':  '<rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><rect x="13" y="13" width="8" height="8" rx="1.5"/>',
 'pattern': '<circle cx="5" cy="8" r="2.4"/><rect x="9.6" y="5.6" width="4.8" height="4.8" rx=".6"/><circle cx="19" cy="8" r="2.4"/><rect x="2.6" y="14.6" width="4.8" height="4.8" rx=".6"/><circle cx="12" cy="17" r="2.4"/><path d="M16.6 19.4h4.8v-4.8h-4.8z" stroke-dasharray="1.6 1.4"/>',
 'cube':    '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
 'clock':   '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'tick':    '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'routine': '<path d="M10 6h10M10 12h10M10 18h10"/><path d="M3.5 6l1.5 1.5L7.5 4.5M3.5 12l1.5 1.5L7.5 10.5M3.5 18l1.5 1.5L7.5 16.5"/>',
})
DYNA = ('<svg viewBox="110 10 500 500" width="44pt" height="44pt" style="display:block"><defs><mask id="dynam"><image href="assets/img_d7d2f40ca195.png" width="720" height="885"/></mask></defs>'
        '<image href="assets/img_7f7e767a697f.png" width="720" height="885" mask="url(#dynam)"/></svg>')   # same art and mask as the old page-4 Dyna

def footer_num(p):
    cx = 61.18 if p % 2 == 0 else 551.67
    return (f'<div class="abs" style="left:{cx-17:.2f}pt;top:807.73pt;width:34pt;height:21pt;box-sizing:border-box;border:1.1pt solid {TURQ};'
            f'background:{MINT};border-radius:6pt;display:flex;align-items:center;justify-content:center;'
            f'font-family:Poppins;font-weight:700;font-size:10.49pt;color:{NAVY}">{p}</div>')

EXTRA = f'''<style>
.tc .hab{{display:flex;flex-direction:column;align-items:center;width:112pt;text-align:center}}
.tc .hab .c{{width:46pt;height:46pt;border-radius:50%;background:#fff;border:1.6pt solid {TURQ};display:flex;align-items:center;justify-content:center}}
.tc .hab .t{{font-size:9.8pt;font-weight:700;margin-top:5pt;line-height:12pt}}
.tc .hab .s{{font-size:7pt;font-weight:700;letter-spacing:.06em;color:{OCEAN};line-height:9pt;margin-top:1pt}}
.tc .cl{{position:absolute;width:16pt;height:16pt;border-radius:4pt;background:{TURQ};color:{NAVY};font-size:8.6pt;font-weight:700;display:flex;align-items:center;justify-content:center}}
.tc .lt{{flex:none;width:17pt;height:17pt;border-radius:4pt;background:{TURQ};color:{NAVY};font-size:8.8pt;font-weight:700;display:flex;align-items:center;justify-content:center}}
</style>'''

# ======================= page 4 =======================
def page4():
    o = [STYLE, EXTRA]
    o.append(f'''<div class="tc" style="top:78pt;height:96pt">
  <div style="font-size:24pt;font-weight:700;line-height:28pt">The Thinking Coach:</div>
  <div style="font-size:24pt;font-weight:700;line-height:28pt;color:{OCEAN}">From Answers to Thinking</div>
  <div style="font-size:9.4pt;margin-top:6pt;width:370pt;line-height:13pt">How this ThinkBook turns <b>“What is the answer?”</b> into <b>“How did I work it out?”</b></div>
  <div style="position:absolute;right:0;top:-4pt;width:112pt;display:flex;flex-direction:column;align-items:center;border:1.4pt solid {OCEAN};border-radius:9pt;padding:7pt 0 6pt;background:#fff">
    <img src="assets/CGN000032.png" style="width:64pt;height:64pt;display:block">  <!-- Introduction Demo, Classes 3-8 (CBSE_CT_Classes3-8_Introduction_Demo_v2), CGN000032, issued 30 Nov 2026 -->
    <div style="font-size:6.4pt;font-weight:700;line-height:8pt;text-align:center;margin-top:4pt">Scan to see how<br>this ThinkBook works</div>
  </div>
</div>''')
    # 1. why thinking matters
    chips = ''.join((f'<svg viewBox="0 0 24 12" width="16pt" height="8pt" style="flex:none"><path d="M1 6h19M15 1l6 5-6 5" fill="none" stroke="#b8c3cc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>' if i else '')
                    + f'<div class="chip" style="background:#eef1f4;color:#5b6b7b">{icon(n, 17, "#7a8a99")}{t}</div>'
                    for i, (n, t) in enumerate([('question', 'Read the question'), ('pencil', 'Guess an answer')]))
    habits = ''.join(f'<div class="hab"><div class="c">{icon(n, 24, NAVY)}</div><div class="t">{t}</div><div class="s">{s}</div></div>'
                     for n, t, s in [('blocks', 'Break it down', 'DECOMPOSITION'), ('pattern', 'Spot the pattern', 'PATTERN RECOGNITION'),
                                     ('cube', 'See what’s hidden', 'ABSTRACT THINKING'), ('steps', 'Follow the steps', 'ALGORITHMIC THINKING')])
    when = ''.join((f'<div style="display:flex;align-items:center">{ARROW}</div>' if i else '')
                   + f'<div style="display:flex;align-items:center;gap:6pt;font-size:9pt;{w}">{icon(n, 18, c)}{t}</div>'
                   for i, (n, t, c, w) in enumerate([('book', '<b>ThinkBook first</b>', NAVY, ''), ('people', 'Class discusses', NAVY, ''),
                                                     ('check', 'Answers shared', NAVY, '')]))
    o.append(f'''<div class="tc" style="top:190pt">
  {section(1, "Why thinking matters, even in Class 4", "CBSE now asks how you worked it out, not what you memorised.")}
  <div style="display:flex;align-items:center;gap:8pt;margin-top:12pt;padding:9pt 12pt;border-radius:10pt;background:#f6f8fa">
    <div style="font-size:7.2pt;font-weight:700;letter-spacing:.12em;color:#7a8a99;width:40pt">FROM</div>{chips}
    <div style="margin-left:auto;font-size:8.4pt;color:#7a8a99">just finding the answer</div>
  </div>
  <div style="display:flex;justify-content:center;margin:-3pt 0 -3pt;position:relative;z-index:1">
    <div style="display:flex;align-items:center;gap:5pt;background:{NAVY};color:#fff;border-radius:11pt;padding:3pt 12pt 3pt 9pt;font-size:8pt;font-weight:700;letter-spacing:.12em">
      <svg viewBox="0 0 12 14" width="9pt" height="10.5pt"><path d="M6 1v11M1.5 7.5L6 12l4.5-4.5" fill="none" stroke="{TURQ}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>TO</div>
  </div>
  <div style="padding:12pt 6pt 12pt;border-radius:12pt;background:{MINT};border:1.2pt solid {TURQ}">
    <div style="display:flex;align-items:center;margin:0 6pt 6pt">
      <div style="font-size:9.4pt;font-weight:700">Four big thinking habits</div>
      <div style="margin-left:auto;font-size:8.4pt;color:{OCEAN}">working out how</div></div>
    <div style="display:flex;justify-content:space-around;align-items:flex-start">{habits}</div>
  </div>
  <div style="display:flex;align-items:center;gap:12pt;margin-top:11pt;padding:8pt 12pt;border-radius:10pt;border:1pt solid #cfe3ea">
    <div style="font-size:7.2pt;font-weight:700;letter-spacing:.12em;color:{OCEAN};width:62pt;line-height:9pt">WHEN TO<br>USE IT</div>{when}
  </div>
</div>''')
    # 2. the seven parts of every chapter opener
    parts = [('play', 'Atul Sir’s guided lecture', 'Scan the QR and watch first'),
             ('bulb', 'What you need to know', 'Tick what you already know'),
             ('bars', 'CT skills this chapter tests', 'The habits this chapter uses most'),
             ('chat2', 'Dyna’s thinking skills, question by question', 'Two helper skills for every question'),
             ('routine', 'My starting routine', 'Read, Mark, Draw, Check'),
             ('eyes', 'Watch out!', 'Tricky spots where students slip'),
             ('target', 'Try one first, with Dyna', 'One puzzle, one hint at a time')]
    def tile(i, n, t, s, w):
        amber = n == 'eyes'
        return (f'<div class="part" style="width:{w}pt' + (f';background:{CREAM};border-color:{AMBER}' if amber else '') + f'"><div class="num"'
                + (f' style="background:{AMBER}"' if amber else '') + f'>{i}</div>'
                + (f'<div class="ib" style="background:{AMBER}">{EYE_BIG}</div>' if amber else f'<div class="ib">{icon(n, 21, NAVY)}</div>')
                + f'<div><div class="t">{t}</div><div class="s">{s}</div></div></div>')
    row1 = ''.join(tile(i + 1, *p, 123) for i, p in enumerate(parts[:4]))
    row2 = ''.join(tile(i + 5, *p, 165) for i, p in enumerate(parts[4:]))
    o.append(f'''<div class="tc" style="top:463pt">
  {section(2, "How each chapter is organised", "Every chapter opens with the same seven parts.")}
  <div style="display:flex;justify-content:space-between;align-items:stretch;margin-top:16pt">{row1}</div>
  <div style="display:flex;justify-content:space-between;align-items:stretch;margin-top:14pt">{row2}</div>
</div>''')
    # symbol to look for
    o.append(f'''<div class="tc" style="top:726pt">
  <div style="display:flex;gap:11pt;align-items:center;padding:9pt 13pt;border-radius:10pt;background:{CREAM};border-left:3.1pt solid {AMBER}">
    <div style="flex:none;width:36pt;height:36pt;border-radius:50%;background:{AMBER};display:flex;align-items:center;justify-content:center">{EYE_BIG}</div>
    <div><div style="font-size:7.2pt;font-weight:700;letter-spacing:.12em;color:{NAVY}">LOOK FOR THE EYES</div>
    <div style="font-size:8.8pt;line-height:11.5pt;margin-top:1pt">When you see the eyes, slow down. It is a trap from <b>Watch out!</b> at the start of the chapter.</div></div>
  </div>
</div>''')
    return '\n'.join(o)

# ======================= page 5 =======================
def page5():
    o = [STYLE, EXTRA]
    # 3. every question: your turn (mock of Chapter 1, Q 12 with numbered callouts)
    sk = lambda img, name, tag, txt: (f'<div style="display:flex;gap:7pt;align-items:flex-start;padding:4pt 0;border-bottom:.6pt dashed #9fd9d0">'
                                      f'<img src="assets/icons/icon_{img}.png" style="width:15pt;height:15pt;border-radius:3pt;background:#fff;flex:none">'
                                      f'<div style="width:62pt;flex:none"><div style="font-size:8pt;font-weight:700;line-height:9.5pt">{name}</div>'
                                      f'<div style="font-size:6.3pt;color:{OCEAN};line-height:7.6pt">{tag}</div></div>'
                                      f'<div style="font-size:7.6pt;line-height:9.6pt">{txt}</div></div>')
    card = f'''<div style="position:relative;width:318pt;border:1.2pt solid #cfe3ea;border-radius:12pt;background:#fff;padding:11pt 12pt 10pt 14pt;box-sizing:border-box">
  <div class="cl" style="left:-8pt;top:9pt">A</div><div class="cl" style="left:-8pt;top:76pt">B</div>
  <div class="cl" style="left:-8pt;top:172pt">C</div><div class="cl" style="right:-8pt;top:52pt">D</div>
  <div style="font-size:7pt;font-weight:700;letter-spacing:.08em;color:{OCEAN}">CHAPTER 1 · QUESTION 7</div>
  <div style="font-size:8.6pt;font-weight:700;line-height:11pt;margin-top:3pt">Each face of a triangular prism is coloured with a colour in such a way that no two adjacent faces have the same colour. What is the MINIMUM number of colours required to do this?</div>
  <div style="display:flex;align-items:center;gap:16pt;font-size:8.6pt;margin-top:5pt"><span><b style="color:{OCEAN}">a)</b> 2</span><span><b style="color:{OCEAN}">b)</b> 3</span>
    <span><b style="color:{OCEAN}">c)</b> 4</span><span><b style="color:{OCEAN}">d)</b> 5</span>
    <span style="margin-left:auto;display:flex;align-items:center;gap:5pt;font-size:7pt;color:{OCEAN}">My answer<span style="width:20pt;height:14pt;border:1pt solid {NAVY};border-radius:4pt"></span></span></div>
  <div style="margin-top:7pt;background:{MINT};border-radius:8pt;padding:6pt 9pt 7pt">
    <div style="display:flex;align-items:center;gap:5pt;font-size:8.4pt;font-weight:700;color:{OCEAN}"><img src="assets/dyna_face.png" style="width:12.75pt;height:12.75pt">Dyna Thinking Coach</div>
    {sk('bridge', 'Bridge', 'connect to everyday life', 'Picture a tent: 2 triangle ends and 3 rectangle sides.')}
    {sk('slicer', 'Slicer', 'break it into small parts', 'Colour the 3 rectangles first. Then the two triangles.')}
    <div style="display:flex;align-items:center;gap:7pt;margin-top:5pt"><span style="flex:none;white-space:nowrap;background:{TURQ};border-radius:8pt;padding:1.5pt 8pt;font-size:7pt;font-weight:700">YOUR TURN</span>
    <span style="font-size:7.8pt;font-weight:700">Can the two triangles share a colour? Count your colours.</span></div>
  </div>
</div>'''
    steps = [('Try it', 'on your own first.'), ('Stuck?', 'Read Dyna’s two skills.'), ('Your turn:', 'take the last step.'), ('Write', 'your answer in the box.')]
    st = ''.join(f'<div style="display:flex;gap:8pt;align-items:center;background:{NAVY};color:#fff;border-radius:9pt;padding:8pt 10pt;font-size:8.8pt;line-height:11pt">'
                 f'<div class="lt">{"ABCD"[i]}</div>'
                 f'<div><b style="color:{TURQ}">{a}</b> {b}</div></div>' for i, (a, b) in enumerate(steps))
    o.append(f'''<div class="tc" style="top:78pt">
  {section(3, "Every question: your turn", "Dyna takes you close. You take the last step.")}
  <div style="display:flex;justify-content:space-between;align-items:center;margin-top:14pt">{card}
    <div style="width:180pt;display:flex;flex-direction:column;gap:7pt">{st}</div></div>
</div>''')
    # 4. 24/7 support: one compact row
    steps = [('qr', 'Scan the Dyna QR', 'Questions page, practice pages or back cover', None),
             ('phone', 'Tap AI tutoring', 'A grown-up can help you scan', None),
             (None, 'Dyna coaches you', 'Up to the last step; you finish it', DYNA)]
    st = ''.join((f'<div style="display:flex;align-items:center">{ARROW}</div>' if i else '') +
                 f'<div style="flex:1;display:flex;gap:8pt;align-items:center"><div style="flex:none;width:44pt;height:44pt;border-radius:12pt;background:{MINT};display:flex;align-items:center;justify-content:center;overflow:hidden">'
                 + (img if img else icon(n, 24, NAVY)) +
                 f'</div><div><div style="font-size:9.4pt;font-weight:700;line-height:11.5pt">{t}</div><div style="font-size:7.6pt;color:#3d5b7c;line-height:9.6pt">{s}</div></div></div>'
                 for i, (n, t, s, img) in enumerate(steps))
    o.append(f'''<div class="tc" style="top:347pt">
  {section(4, "24/7 Online Thinking Coach Support", "Stuck, even late in the evening? Dyna is there.")}
  <div style="display:flex;align-items:center;gap:8pt;margin-top:12pt">{st}</div>
</div>''')
    # 5. gap analysis: numbered flow 1 -> 2 -> 3 -> 4 with headed arrows (as the approved Add Maths page 7)
    def nb(n):
        return f'<div class="cl" style="left:-7pt;top:-7pt">{"ABCD"[n - 1]}</div>'     # letter tag, so sub-steps never look like section numbers
    def box(x, y, w, h, inner, style):
        return f'<div style="position:absolute;left:{x}pt;top:{y}pt;width:{w}pt;height:{h}pt;box-sizing:border-box;{style}">{inner}</div>'
    pill = f'background:{MINT};border:1.2pt solid {TURQ};border-radius:10pt;display:flex;align-items:center;gap:8pt;padding:0 12pt'
    lab = lambda t: f'<div style="font-size:8.9pt;font-weight:700;letter-spacing:.04em">{t}</div>'
    mon = ic('<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/>', 18, NAVY)
    tiles = ic('<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>', 18, TURQ)
    W, R1, R2 = 516.6, 36, 94
    y2 = R1 + 40
    st1 = box(0, 0, 190, R1, nb(1) + icon('send', 18, NAVY) + lab('SUBMIT PRACTICE'), pill)
    st2 = box(230, 0, 190, R1, nb(2) + icon('search', 18, NAVY) + lab('DYNA REVIEWS'), pill)
    q = (f'<div style="flex:none;width:30pt;height:30pt;border-radius:50%;background:#fff;color:{NAVY};font-size:15.4pt;font-weight:700;'
         f'display:flex;align-items:center;justify-content:center">?</div>')
    bl = ''.join(f'<div style="display:flex;gap:4pt;font-size:8.5pt;line-height:10.6pt"><span>•</span><span>{t}</span></div>' for t in
                 ['Right / wrong / not tried', '<b>Concept to improve</b><br>e.g. Cubes and Dice', 'More than just a score'])
    st3 = box(0, y2, 200, R2, nb(3) + f'<div style="display:flex;gap:8pt;align-items:center">{q}<div style="font-size:11.3pt;font-weight:700;line-height:12.5pt">GAP<br>ANALYSIS</div></div>'
              f'<div style="margin-top:5pt">{bl}</div>', f'background:{TURQ};border-radius:10pt;padding:9pt 11pt')
    route = lambda ico_, t, d, bg, fg: (f'<div style="flex:1;border-radius:8pt;background:{bg};color:{fg};padding:8pt 9pt">{ico_}'
                                        f'<div style="font-size:9.6pt;font-weight:700;line-height:11.2pt;margin-top:4pt">{t}</div>'
                                        f'<div style="font-size:7.6pt;line-height:9.6pt;margin-top:2pt">{d}</div></div>')
    st4 = box(240, y2, W - 240, R2, nb(4) + f'<div style="display:flex;gap:7pt;height:100%">'
              + route(mon, 'HELP FOR<br>THAT CONCEPT', 'Short lessons on the online platform', '#fff', NAVY)
              + route(tiles, 'PRACTICE<br>PICKED FOR YOU', 'Questions that match what you found hard', NAVY, '#fff') + '</div>',
              f'border:1.4pt solid {NAVY};border-radius:11pt;padding:6pt')
    def head(x, y, d):
        pts = {'r': f'{x-7},{y-3.6} {x},{y} {x-7},{y+3.6}', 'd': f'{x-3.6},{y-7} {x},{y} {x+3.6},{y-7}'}[d]
        return f'<polygon points="{pts}" fill="{NAVY}"/>'
    ln = lambda d: f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"/>'
    m1 = R1 / 2; m4 = y2 + R2 / 2
    arrows = (f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="{W}pt" height="{y2 + R2}pt" viewBox="0 0 {W} {y2 + R2}">'
              + ln(f'M{190 + 8.5} {m1}H{230 - 8.5 - 6}') + head(230 - 8.5, m1, 'r')
              + ln(f'M325 {R1 + 8.5}V{R1 + 20}H100V{y2 - 8.5 - 6}') + head(100, y2 - 8.5, 'd')
              + ln(f'M{200 + 8.5} {m4}H{240 - 8.5 - 6}') + head(240 - 8.5, m4, 'r')
              + '</svg>')
    o.append(f'''<div class="tc" style="top:453pt">
  {section(5, "Gap analysis", "After the practice questions, Dyna shows what to work on next.")}
  <div style="position:relative;height:{y2 + R2}pt;margin-top:14pt">{arrows}{st1}{st2}{st3}{st4}</div>
</div>''')
    # note for parents and teachers
    tips = [('hand', 'Let the child try first'), ('speech', 'Read the Thinking Question aloud'),
            ('clock', 'Give them a little time'), ('star', 'Praise the thinking, not only the answer')]
    tl = ''.join(f'<div style="display:flex;gap:7pt;align-items:center;width:220pt">{icon(n, 16, TURQ)}<div style="font-size:8.8pt;line-height:11pt">{t}</div></div>'
                 for n, t in tips)
    o.append(f'''<div class="tc" style="top:676pt">
  <div style="border-radius:12pt;background:{NAVY};color:#fff;padding:12pt 18pt">
    <div style="display:flex;align-items:center;gap:8pt">{icon("people", 18, TURQ)}<div style="font-size:7.6pt;font-weight:700;letter-spacing:.12em;color:{TURQ}">A NOTE FOR PARENTS AND TEACHERS</div></div>
    <div style="display:flex;flex-wrap:wrap;gap:7pt 24pt;margin-top:9pt">{tl}</div>
    <div style="margin-top:8pt;padding-top:7pt;border-top:.8pt solid #3d6590;font-size:8.8pt;line-height:11pt"><b style="color:{TURQ}">Use it before the answers:</b> the Teacher Handbook has full solutions. A wrong attempt is a step in learning.</div>
  </div>
</div>''')
    return '\n'.join(o)

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(f'{out}/pages', exist_ok=True); os.makedirs(f'{out}/overlays', exist_ok=True)
    os.makedirs(f'{out}/assets/icons', exist_ok=True)
    sys.path.insert(0, os.path.join(HERE, '_class'))
    from svgtext import texts as _texts
    for n, body in ((4, page4()), (5, page5())):
        fs = open(os.path.join(HERE, '_class', f'frame_{"even" if n % 2 == 0 else "odd"}.svg')).read().replace('PFX_', f'tc{n}_')
        for t in _texts(fs):                                  # running header: Class 3 -> Class 4
            if t['text'] == '3' and abs(t['y'] - 43.5) < 1:
                fs = fs[:t['start']] + t['el'].replace('>3</tspan>', '>4</tspan>') + fs[t['end']:]
                break
        open(f'{out}/pages/p{n:02d}.svg', 'w').write(fs)
        open(f'{out}/overlays/p{n:02d}.html', 'w').write(
            f'<!-- Thinking Coach page (from _class/coach_c4.py) -->\n<div class="ov">\n{footer_num(n)}\n{body}\n</div>\n')
        open(f'{out}/overlays/p{n:02d}_front.html', 'w').write('<!-- replaced by p%02d.html (coach_c4.py, v3) -->\n' % n)
    print('pages 4-5 written to', out)
