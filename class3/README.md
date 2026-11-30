# Class 3 CT ThinkBook, Chapter 1: source of record (v14)

Build:  `pip install playwright pymupdf` (and a Chromium/Chrome), then
        `python3 make.py ../Class3_CT_ThinkBook_Ch1_v7.pdf`

What is here
- `pages/p01.svg … p22.svg`: one SVG per page (real Poppins text, vector art).
  Card stock: p01 front cover, p02 inside front (copyright), p21 inside back cover, p22 back cover. Paper: p03–p20 (inner pages, kept even; p20 is a Notes page that makes 18).
- `overlays/pNN.html`: HTML layers printed on top of page NN (redrawn arrows/ticks on pages 13, 15, 16, 17; inside back cover content on page 21; back-cover QR section on page 22). Change text here, not in the PDF.
- `assets/`: images used by the pages, including the QR Manager codes `CGN0000xx.png` (Deep Navy).
- `fonts/`: Poppins (Regular, Medium, Bold, Italic, Bold Italic) and DejaVu Sans Mono, loaded by `book.css`.
- `book.css`: page size (A4 + 9 pt bleed), fonts, brand colours.
- `make.py`: assembles `book.html` and prints the PDF with Chromium, trimmed to 613.276 × 859.89 pt.
- `QR_Code_Map_Class3.csv`: which QR Manager code goes where.
- `_migration/`: the one-time scripts that converted v6 PDF to this source (24 Nov 2026). Not needed for builds.

Changes from v6
- All QR codes replaced by Cognoo QR Manager codes (CGN000002, 008–017).
- Discover page (Student Tour, Mentor Guide) removed.
- Four cover pages on card: front, inside front, inside back, back. Chapter content stays on the paper pages 3–20; a Notes page keeps the inner page count even.
- Old back cover split: inside back = A Common Thinking Language, Dyna Thinking Coach (NEP/NCF-SE), as two Pale Mint cards (no notes lines); back = Learning to Think Starts Early, What This ThinkBook Develops, Scan to Get Started (explainer CGN000016 + Dyna CGN000002).
- Fallback-font arrows and ticks on pages 13, 15, 16, 17 redrawn as SVG (Poppins and DejaVu Sans Mono only).

Changes in v11 (30 Nov 2026)
- Pages 4-5 "The Thinking Coach: From Answers to Thinking" redrawn as infographics with little text, in the style of the
  approved IGCSE Add Maths pages 6-7: `python3 _class/coach_c3.py .` writes pages/p04.svg, p05.svg (plain frames) and
  overlays/p04.html, p05.html. Page 4: why thinking matters (FROM -> TO the four habits), when to use it, the seven parts
  of each chapter opener, "Look for the eyes". Page 5: every question (A-D), 24/7 Dyna support, Gap analysis (A-D),
  note for parents and teachers. Page 4 carries the explainer QR CGN000016 (also on the back cover).
- Watch out! in the caution style (Caution Amber #F2A33A, Cream #FFF4E0, Tint #FCE3B0; used for nothing else):
  `python3 _class/caution_c3.py` redraws opener section 5 on page 11 (overlays/p11.html, old table removed from
  pages/p11.svg) and puts the eyes badge under Q 1, 8, 9, 10 and 13 (overlays p12, p15, p16, p17).
- Both scripts import helpers from ../igcse-addmath/_class (coach_pages.py, svgtext.py, svgtree.py, frames).

Changes in v12 (30 Nov 2026)
- Practice pages 18-19: each THINKING HINT card shows the skill by its icon only, with one hint line that applies the
  skill to that question (stops one step short, no answers). `python3 _class/hints_c3.py` removes the old skill names
  and standard Thinking Questions from pages/p18.svg, p19.svg and writes the lines to overlays/p18.html, p19.html.

Changes in v13 (30 Nov 2026)
- Practice questions in the same block style as the chapter questions (number badge, question, options + My answer,
  Dyna Thinking Coach box with two skill rows and guidance for that question, YOUR TURN): `python3 _class/practice_c3.py`.
  They now take pages 18-21 (2 + 3 + 3 + 2, then How did I do?). Notes moved to p22; inside back cover p23, back cover p24
  (24 pages; inner pages 3-22 = 20). overlays/p22.html is an empty placeholder (Notes has no overlay).
  This replaces the v12 THINKING HINT lines (hints_c3.py is no longer used).
- Dyna's face (assets/dyna_face.png) replaces the robot icon on every Dyna Thinking Coach title: `python3 _class/dyna_c3.py`
  (chapter pages 12-17); practice_c3.py and coach_c3.py (page 5) use it directly.
- _class/svgbox.py: page-space bounding boxes that follow parent transforms (used to clear page 18).

Changes in v14 (30 Nov 2026)
- Page 4 QR "Scan to see how this ThinkBook works" now opens the Introduction Demo for Classes 3 to 8 (CGN000032,
  lectures/intro_demo/CBSE_CT_Classes3-8_Introduction_Demo_v2.mp4); CGN000016 stays on the back cover only.
