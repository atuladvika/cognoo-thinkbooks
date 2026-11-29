"""Pages 6 and 7: "The Thinking Coach: From Answers to Thinking" (approved review v3, 29 Nov 2026), drawn as
infographics with very little text. Called from adapt_front.py; returns the overlay HTML for each page
(the page SVG is a plain frame with the running header and footer)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glyphs_svg import MAP, IN, R, TO

NAVY, OCEAN, TURQ, MINT, GREY, RED = '#1e436d', '#007fa3', '#00cfb4', '#d6f7f3', '#8a99a8', '#e0453a'

# ---------- simple line icons (24 x 24 grid) ----------
def ic(body, size=22, color=NAVY, sw=1.8):
    return (f'<svg viewBox="0 0 24 24" width="{size}pt" height="{size}pt" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" style="display:block">{body}</svg>')
I = {
 'question': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7"/><circle cx="12" cy="16.8" r=".6" fill="currentColor"/>',
 'formula':  '<path d="M5 18c2 0 2-2 2.6-6S9 6 11 6"/><path d="M5 11h6"/><path d="M14 10l5 6M19 10l-5 6"/>',
 'pencil':   '<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
 'book':     '<path d="M3 5c3-1 6-1 9 1 3-2 6-2 9-1v14c-3-1-6-1-9 1-3-2-6-2-9-1z"/><path d="M12 6v14"/>',
 'search':   '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
 'signpost': '<path d="M12 3v18"/><path d="M5 6h10l3 2.5-3 2.5H5z"/><path d="M19 13H9l-3 2.5L9 18h10z"/>',
 'check':    '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/>',
 'play':     '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z" fill="currentColor"/>',
 'bulb':     '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2v.6h5v-.6c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
 'bars':     '<path d="M4 20h16"/><rect x="5" y="11" width="3" height="7"/><rect x="10.5" y="6" width="3" height="12"/><rect x="16" y="13" width="3" height="5"/>',
 'chat2':    '<path d="M3 5h12v8H8l-3 3v-3H3z"/><path d="M15 9h6v8h-2v3l-3-3h-5v-2"/>',
 'steps':    '<path d="M4 19h4v-4h4v-4h4V7h4"/><path d="M17 4l3 3-3 3"/>',
 'eyes':     '<ellipse cx="7.5" cy="12" rx="4.5" ry="5"/><ellipse cx="16.5" cy="12" rx="4.5" ry="5"/><circle cx="8.5" cy="13" r="1.6" fill="currentColor"/><circle cx="17.5" cy="13" r="1.6" fill="currentColor"/>',
 'target':   '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/>',
 'flag':     '<path d="M5 21V4"/><path d="M5 4h12l-2.5 4L17 12H5" fill="currentColor"/>',
 'qr':       '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M20 14v.01M14 20h.01M17 20h4v-3"/>',
 'phone':    '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
 'moon':     '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
 'send':     '<path d="M4 12l16-8-6 16-2.5-6.5z"/>',
 'repeat':   '<path d="M4 9a8 8 0 0 1 14-3l2 2"/><path d="M20 4v4h-4"/><path d="M20 15a8 8 0 0 1-14 3l-2-2"/><path d="M4 20v-4h4"/>',
 'hand':     '<path d="M7 11V5.5a1.5 1.5 0 0 1 3 0V11M10 10V4a1.5 1.5 0 0 1 3 0v6M13 10V5a1.5 1.5 0 0 1 3 0v6M16 11V8a1.5 1.5 0 0 1 3 0v6a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-3l-2.5-4a1.5 1.5 0 0 1 2.5-1.6L7 14"/>',
 'speech':   '<path d="M4 5h16v10H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
 'star':     '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 'people':   '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.5 2.2-6 5-6s5 2.5 5 6"/><path d="M14 20c0-2.8 1.3-5 3-5s4 1.6 4 5"/>',
}
EYE_BIG = ('<svg viewBox="0 0 24 24" width="22pt" height="22pt" fill="none" stroke="#1e436d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3" fill="#1e436d"/></svg>')
def icon(name, size=22, color=NAVY, sw=1.8): return ic(I[name], size, color, sw)

def badge(n):
    return (f'<div style="flex:none;width:20pt;height:20pt;border-radius:50%;background:{NAVY};color:#fff;font-weight:700;font-size:10.5pt;'
            f'display:flex;align-items:center;justify-content:center">{n}</div>')
def section(n, title, sub=''):
    s = f'<div style="font-size:8.6pt;color:{OCEAN};margin-top:1pt">{sub}</div>' if sub else ''
    return (f'<div style="display:flex;gap:8pt;align-items:center"><div>{badge(n)}</div>'
            f'<div><div style="font-size:13pt;font-weight:700;line-height:15pt">{title}</div>{s}</div></div>')
ARROW = f'<svg viewBox="0 0 24 12" width="16pt" height="8pt" style="flex:none"><path d="M1 6h19M15 1l6 5-6 5" fill="none" stroke="{OCEAN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
GARROW = ARROW.replace(OCEAN, '#b8c3cc')
def qr_placeholder(w, label):
    return (f'<div style="width:{w}pt;height:{w}pt;border:1pt dashed {OCEAN};border-radius:5pt;background:#fff;display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;gap:3pt;font-size:6.6pt;font-weight:700;line-height:8pt;color:{OCEAN};text-align:center">'
            f'{icon("play", 16, OCEAN)}<span>{label}<br>coming soon</span></div>')

STYLE = f'''<style>
.tc{{position:absolute;left:48.4pt;width:516.6pt;font-family:Poppins;color:{NAVY}}}
.tc b{{font-weight:700}}
.tc .chip{{display:flex;align-items:center;gap:5pt;border-radius:14pt;padding:5pt 10pt 5pt 7pt;font-size:8.8pt;white-space:nowrap}}
.tc .node{{display:flex;flex-direction:column;align-items:center;width:84pt;text-align:center}}
.tc .node .c{{width:46pt;height:46pt;border-radius:50%;background:#fff;border:1.6pt solid {TURQ};display:flex;align-items:center;justify-content:center}}
.tc .node .t{{font-size:9.8pt;font-weight:700;margin-top:5pt;line-height:12pt}}
.tc .node .s{{font-size:7.8pt;color:{OCEAN};line-height:10pt}}
.tc .part{{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:5pt;background:#fff;border:1pt solid #cfe3ea;border-radius:8pt;padding:10pt 8pt 9pt;box-sizing:border-box}}
.tc .part .num{{position:absolute;left:-6pt;top:-6pt;width:15pt;height:15pt;border-radius:50%;background:{TURQ};color:{NAVY};font-size:8pt;font-weight:700;display:flex;align-items:center;justify-content:center}}
.tc .part .ib{{flex:none;width:34pt;height:34pt;border-radius:7pt;background:{MINT};display:flex;align-items:center;justify-content:center}}
.tc .part .t{{font-size:9.2pt;font-weight:700;line-height:11pt}}
.tc .part .s{{font-size:7.8pt;line-height:9.8pt;color:#3d5b7c;margin-top:1.5pt}}
.tc .step{{display:flex;flex-direction:column;align-items:center;text-align:center;width:132pt}}
.tc .step .c{{width:54pt;height:54pt;border-radius:14pt;background:{MINT};display:flex;align-items:center;justify-content:center;overflow:hidden}}
.tc .step .t{{font-size:9.6pt;font-weight:700;margin-top:5pt;line-height:12pt}}
.tc .step .s{{font-size:7.8pt;color:#3d5b7c;line-height:10pt;margin-top:1pt}}
</style>'''

# ======================= page 6 =======================
def page6():
    o = [STYLE]
    # title + Introduction Demo QR
    o.append(f'''<div class="tc" style="top:78pt;height:96pt">
  <div style="font-size:24pt;font-weight:700;line-height:28pt">The Thinking Coach:</div>
  <div style="font-size:24pt;font-weight:700;line-height:28pt;color:{OCEAN}">From Answers to Thinking</div>
  <div style="font-size:9.4pt;margin-top:6pt;width:380pt;line-height:13pt">How this ThinkBook turns <b>“What is the answer?”</b> into <b>“How do I think it through?”</b></div>
  <div style="position:absolute;right:0;top:-4pt;width:112pt;display:flex;flex-direction:column;align-items:center;border:1.4pt solid {OCEAN};border-radius:9pt;padding:7pt 0 6pt;background:#fff">
    <img src="assets/CGN000031.png" style="width:64pt;height:64pt;display:block">  <!-- Introduction Demo video, CGN000031, issued 29 Nov 2026 -->
    <div style="font-size:6.4pt;font-weight:700;line-height:8pt;text-align:center;margin-top:4pt">Scan to see how<br>this ThinkBook works</div>
  </div>
</div>''')
    # 1. why thinking matters
    from_chips = ''.join(
        (GARROW if i else '') + f'<div class="chip" style="background:#eef1f4;color:#5b6b7b">{icon(n, 17, "#7a8a99")}{t}</div>'
        for i, (n, t) in enumerate([('question', 'See a question'), ('formula', 'Remember a formula'), ('pencil', 'Solve it')]))
    nodes = ''.join(
        (f'<div style="height:46pt;display:flex;align-items:center">{ARROW}</div>' if i else '') +
        f'<div class="node"><div class="c">{icon(n, 24, NAVY)}</div><div class="t">{t}</div><div class="s">{s}</div></div>'
        for i, (n, t, s) in enumerate([('book', 'Understand', 'the question'), ('search', 'Identify', 'the concept'),
                                       ('signpost', 'Decide', 'the method'), ('pencil', 'Solve', 'step by step'),
                                       ('check', 'Verify', 'the answer')]))
    o.append(f'''<div class="tc" style="top:192pt">
  {section(1, "Why thinking matters in Additional Mathematics", "Not just formulas: understand, choose a method, check.")}
  <div style="display:flex;align-items:center;gap:8pt;margin-top:12pt;padding:9pt 12pt;border-radius:10pt;background:#f6f8fa">
    <div style="font-size:7.2pt;font-weight:700;letter-spacing:.12em;color:#7a8a99;width:40pt">FROM</div>{from_chips}
  </div>
  <div style="margin-top:9pt;padding:10pt 6pt 12pt;border-radius:12pt;background:{MINT};border:1.2pt solid {TURQ}">
    <div style="font-size:7.2pt;font-weight:700;letter-spacing:.12em;color:{OCEAN};text-align:center;margin-bottom:6pt">THE THINKING SHIFT</div>
    <div style="display:flex;justify-content:center;align-items:flex-start;gap:1pt">{nodes}</div>
  </div>
  <div style="display:flex;align-items:center;gap:8pt;margin-top:11pt;font-size:9.4pt">{icon("target", 19, OCEAN)}
    <div><b>The goal:</b> know <b>how</b> and <b>why</b> a solution works, and become an independent mathematical thinker.</div></div>
</div>''')
    # 2. how to use: the seven parts of every exercise
    parts = [('play', 'Atul Sir’s Guided Lecture', 'An overview of the exercise'),
             ('bulb', 'What You Need to Know', 'The basics to revise first'),
             ('bars', 'Concepts This Exercise Tests', 'The key ideas in the questions'),
             ('chat2', 'Dyna’s Thinking Skills', 'Two skill prompts for every question'),
             ('steps', 'My Starting Routine', 'One way to get going, every time'),
             ('eyes', 'Watch Out!', 'Common traps, linked to the Chapter Summary'),
             ('target', 'Try One First, with Dyna', 'Attempt it, then grow your thinking')]
    def tile(i, n, t, s, w):
        return (f'<div class="part" style="width:{w}pt' + (';background:#FFF4E0;border-color:#F2A33A' if n == 'eyes' else '') + f'"><div class="num">{i}</div>'
                + (f'<div class="ib" style="background:#F2A33A">{EYE_BIG}</div>' if n == 'eyes' else f'<div class="ib">{icon(n, 21, NAVY)}</div>')
                + f'<div><div class="t">{t}</div><div class="s">{s}</div></div></div>')
    row1 = ''.join(tile(i + 1, *p, 123) for i, p in enumerate(parts[:4]))
    row2 = ''.join(tile(i + 5, *p, 165) for i, p in enumerate(parts[4:]))
    o.append(f'''<div class="tc" style="top:446pt">
  {section(2, "How to use this ThinkBook", "Every exercise follows the same seven parts.")}
  <div style="display:flex;justify-content:space-between;align-items:stretch;margin-top:16pt">{row1}</div>
  <div style="display:flex;justify-content:space-between;align-items:stretch;margin-top:14pt">{row2}</div>
</div>''')
    # symbol legend
    o.append(f'''<div class="tc" style="top:708pt">
  <div style="font-size:7.2pt;font-weight:700;letter-spacing:.12em;color:{OCEAN};margin-bottom:6pt">TWO SYMBOLS TO LOOK FOR</div>
  <div style="display:flex;gap:10pt">
    <div style="flex:1;display:flex;gap:9pt;align-items:center;padding:9pt 11pt;border-radius:10pt;background:#FFF4E0;border-left:3.1pt solid #F2A33A">
      <div style="flex:none;width:36pt;height:36pt;border-radius:50%;background:#F2A33A;display:flex;align-items:center;justify-content:center">{EYE_BIG}</div>
      <div><div style="font-size:9.4pt;font-weight:700">Watch Out!</div><div style="font-size:7.8pt;line-height:10pt">The eyes point to a caution in the <b>Chapter Summary</b> at the start of the chapter.</div></div></div>
    <div style="flex:1;display:flex;gap:9pt;align-items:center;padding:9pt 11pt;border-radius:10pt;background:#fdecea">
      <div style="flex:none;width:36pt;height:36pt;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center">{icon("flag", 22, RED)}</div>
      <div><div style="font-size:9.4pt;font-weight:700;color:#b3261e">Red Flag: Question Alert</div><div style="font-size:7.8pt;line-height:10pt">The wording may be unclear. Read the note before you start.</div></div></div>
  </div>
</div>''')
    return '\n'.join(o)

# ======================= page 7 =======================
def page7(dyna_img):
    X = '<i>x</i>'
    o = [STYLE]
    steps = [('qr', 'Scan the Dyna QR', 'Questions page, practice pages or back cover', None),
             ('phone', 'Tap AI Tutoring', 'Find your question by exercise or Q-ID', None),
             (None, 'Pick a Thinking Question', 'Dyna guides you to the last step; you finish it', dyna_img)]
    st = ''.join((f'<div style="height:54pt;display:flex;align-items:center">{ARROW}</div>' if i else '') +
                 f'<div class="step"><div class="c">' + (f'<img src="{img}" style="width:54pt;height:54pt;object-fit:cover">' if img else icon(n, 28, NAVY)) +
                 f'</div><div class="t">{t}</div><div class="s">{s}</div></div>'
                 for i, (n, t, s, img) in enumerate(steps))
    skills = ''.join(f'<img src="assets/icons/icon_{k}.png" style="width:17pt;height:17pt;border-radius:4pt;background:#fff">'
                     for k in ('bridge', 'starter', 'slicer', 'echo', 'vault', 'roots', 'translator'))
    o.append(f'''<div class="tc" style="top:78pt">
  {section(3, "24/7 online Thinking Coach", "Stuck, even late in the evening? Dyna is there.")}
  <div style="display:flex;justify-content:center;align-items:flex-start;gap:6pt;margin-top:16pt">{st}</div>
  <div style="margin:18pt auto 0;width:440pt;border:1.2pt solid #cfe3ea;border-radius:12pt;background:#f6fbfc;padding:13pt 16pt;box-sizing:border-box">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <div style="font-size:7pt;font-weight:700;letter-spacing:.08em;color:{OCEAN}">CHAPTER 1 · FUNCTIONS · EXERCISE 1.1</div>
      <div style="display:flex;align-items:center;gap:4pt;font-size:7pt;font-weight:700;color:{OCEAN}">{icon("moon", 12, OCEAN)}24 × 7</div>
    </div>
    <div style="font-size:9.6pt;margin-top:5pt">Is the mapping <b>{X} {MAP} {X}<sup>3</sup>, {X} {IN} {R}</b> one-one, many-one or one-many?</div>
    <div style="display:flex;align-items:center;gap:10pt;margin-top:8pt">
      <div style="background:{NAVY};color:#fff;font-size:8pt;font-weight:700;border-radius:12pt;padding:4pt 12pt;letter-spacing:.06em">AI TUTORING</div>
      <div style="font-size:7.2pt;color:{OCEAN}">Choose a hint:</div><div style="display:flex;gap:4pt">{skills}</div>
    </div>
  </div>
</div>''')
    # 4. gap analysis: numbered flow 1 -> 2 -> 3 -> 4 with headed arrows (set by Atul, 29 Nov 2026)
    def nb(n):   # 5.5 mm Deep Navy number badge at the stage's top-left corner
        return (f'<div style="position:absolute;left:-6pt;top:-6pt;width:15.6pt;height:15.6pt;border-radius:50%;background:{NAVY};color:#fff;'
                f'font-size:8pt;font-weight:700;display:flex;align-items:center;justify-content:center">{n}</div>')
    def box(x, y, w, h, inner, style):
        return f'<div style="position:absolute;left:{x}pt;top:{y}pt;width:{w}pt;height:{h}pt;box-sizing:border-box;{style}">{inner}</div>'
    pill = f'background:{MINT};border:1.2pt solid {TURQ};border-radius:10pt;display:flex;align-items:center;gap:8pt;padding:0 12pt'
    lab = lambda t: f'<div style="font-size:8.9pt;font-weight:700;letter-spacing:.04em">{t}</div>'
    mon = ic('<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16v4"/>', 18, NAVY)
    tiles = ic('<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>', 18, TURQ)
    W, R1, R2 = 516.6, 40, 100
    y2 = R1 + 44
    st1 = box(0, 0, 190, R1, nb(1) + icon('send', 18, NAVY) + lab('SUBMIT ATTEMPTS'), pill)
    st2 = box(230, 0, 190, R1, nb(2) + icon('search', 18, NAVY) + lab('DYNA REVIEWS'), pill)
    q = (f'<div style="flex:none;width:30pt;height:30pt;border-radius:50%;background:#fff;color:{NAVY};font-size:15.4pt;font-weight:700;'
         f'display:flex;align-items:center;justify-content:center">?</div>')
    bl = ''.join(f'<div style="display:flex;gap:4pt;font-size:8.5pt;line-height:10.6pt"><span>•</span><span>{t}</span></div>' for t in
                 ['Correct / incorrect / not attempted', '<b>Concept for improvement</b><br>e.g. Composite functions', 'More than just a score'])
    st3 = box(0, y2, 200, R2, nb(3) + f'<div style="display:flex;gap:8pt;align-items:center">{q}<div style="font-size:11.3pt;font-weight:700;line-height:12.5pt">INTELLIGENT<br>GAP ANALYSIS</div></div>'
              f'<div style="margin-top:5pt">{bl}</div>', f'background:{TURQ};border-radius:10pt;padding:9pt 11pt')
    route = lambda ico_, t, d, bg, fg: (f'<div style="flex:1;border-radius:8pt;background:{bg};color:{fg};padding:8pt 9pt">{ico_}'
                                        f'<div style="font-size:9.6pt;font-weight:700;line-height:11.2pt;margin-top:4pt">{t}</div>'
                                        f'<div style="font-size:7.6pt;line-height:9.6pt;margin-top:2pt">{d}</div></div>')
    st4 = box(240, y2, W - 240, R2, nb(4) + f'<div style="display:flex;gap:7pt;height:100%">'
              + route(mon, 'CUSTOMISED ONLINE<br>CONTENT ACCESS', 'Focused help on the online platform', '#fff', NAVY)
              + route(tiles, 'TARGETED REMEDIAL<br>PRACTICE', 'Questions picked to match what you found hard', NAVY, '#fff') + '</div>',
              f'border:1.4pt solid {NAVY};border-radius:11pt;padding:6pt')
    def head(x, y, d):   # filled triangle ~2.5 x 2.5 mm (7 pt), pointing right ('r') or down ('d')
        pts = {'r': f'{x-7},{y-3.6} {x},{y} {x-7},{y+3.6}', 'd': f'{x-3.6},{y-7} {x},{y} {x+3.6},{y-7}'}[d]
        return f'<polygon points="{pts}" fill="{NAVY}"/>'
    ln = lambda d: f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"/>'
    m1 = R1 / 2; m4 = y2 + R2 / 2
    arrows = (f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="{W}pt" height="{y2 + R2}pt" viewBox="0 0 {W} {y2 + R2}">'
              + ln(f'M{190 + 8.5} {m1}H{230 - 8.5 - 6}') + head(230 - 8.5, m1, 'r')                       # 1 -> 2
              + ln(f'M325 {R1 + 8.5}V{R1 + 22}H100V{y2 - 8.5 - 6}') + head(100, y2 - 8.5, 'd')           # 2 -> 3 (elbow)
              + ln(f'M{200 + 8.5} {m4}H{240 - 8.5 - 6}') + head(240 - 8.5, m4, 'r')                     # 3 -> 4
              + '</svg>')
    o.append(f'''<div class="tc" style="top:356pt">
  {section(4, "Gap Analysis", "Dyna’s report goes beyond a score: four steps, in order.")}
  <div style="position:relative;height:{y2 + R2}pt;margin-top:14pt">{arrows}{st1}{st2}{st3}{st4}</div>
</div>''')
    # note for parents and teachers
    tips = [('hand', 'Let them try each question alone first'), ('speech', 'Ask them to explain their approach'),
            ('chat2', 'Use the Thinking Questions when they are stuck'), ('repeat', 'Learn from mistakes; check the reasoning'),
            ('star', 'Praise clear thinking and effort, not only answers')]
    tl = ''.join(f'<div style="display:flex;gap:7pt;align-items:center;width:200pt">{icon(n, 16, TURQ)}<div style="font-size:8.8pt;line-height:11pt">{t}</div></div>'
                 for n, t in tips)
    o.append(f'''<div class="tc" style="top:600pt">
  <div style="border-radius:12pt;background:{NAVY};color:#fff;padding:15pt 18pt">
    <div style="display:flex;align-items:center;gap:8pt">{icon("people", 20, TURQ)}<div style="font-size:7.6pt;font-weight:700;letter-spacing:.12em;color:{TURQ}">A NOTE FOR PARENTS AND TEACHERS</div></div>
    <div style="display:flex;flex-wrap:wrap;gap:10pt 24pt;margin-top:11pt">{tl}</div>
    <div style="margin-top:10pt;padding-top:8pt;border-top:.8pt solid #3d6590;font-size:9pt"><b style="color:{TURQ}">The guiding principle:</b> help students become independent thinkers, not answer-seekers.</div>
  </div>
</div>''')
    return '\n'.join(o)
