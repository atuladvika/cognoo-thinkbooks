# Class 4 CT ThinkBook, Chapter 1: source of record (v3)

Build (from this folder): `python3 make.py <absolute path of the output PDF>`
Needs Python 3 with `playwright`, `pymupdf`, `fonttools`, `pillow`, and Chromium/Chrome.

## What is here
- `pages/pNN.svg`: one SVG per page. Pages 1–9 and 21–22 come from the Class 3 book with the class-specific text taken out; pages 10–20 are blank page frames (running header and footer).
- `overlays/pNN.html` and `overlays/pNN_front.html`: the HTML printed on top of each page. Chapter pages 10–20 are generated; do not edit them by hand.
- `chapters/ch1.py`: **all Chapter 1 content** (opener, every handbook question with its two Dyna skills and YOUR TURN, the Thinking Spot, the 10 supplementary questions with Q-IDs and hints, and which questions go on which page). Edit here, then regenerate.
- `chapter.css`: styles of the chapter pages (sizes measured from the Class 3 book).
- `_class/config.json`: Class 4 text for pages 1–9 and the back cover (chapter list, first and last chapter, page 5 mock question and concept, the seven Try it examples, back-cover intro).
- `_class/chapter_gen.py`: writes pages 10–20 from `chapters/ch1.py`. `_class/check_flow.py` reports any page that overflows.
- `_class/adapt_front.py`, `_class/make_frames.py`, `_class/svgtext.py`: one-time scripts used to make this class folder from `class3/` (keep them for Classes 5–8).
- `assets/`: images. `assets/ch1/` holds the Chapter 1 figures (from the Student Handbook and the supplementary scan); `assets/icons/` the 7 skill icons; `CGN0000xx.png` the QR Manager codes (Deep Navy).
- `QR_Code_Map_Class4.csv`: which QR Manager code goes where.

## Page structure (24 pages, v3)
- Card: p1 front cover, p2 copyright page, p23 inside back cover, p24 back cover.
- Paper: p3–p22 (20 pages). Chapter 1: opener p10–11, questions p12–17 (Thinking Spot on p17), supplementary p18–22. No Notes page needed.

## To change Chapter 1 or add Chapter 2
1. Edit `chapters/ch1.py` (or create `chapters/ch2.py` with the same structure and the next free page as `first_page`).
2. `python3 _class/chapter_gen.py chapters/ch1.py` (and each other chapter file).
3. `python3 make.py <output.pdf>` then `python3 _class/check_flow.py` (every page must show `over: 0`).
4. Move the inside back cover and back cover to the last two page numbers and add a Notes page if the paper page count is odd.

## Changes in v3 (30 Nov 2026): brought to the Class 3 v14 spec
- Pages 4-5 "The Thinking Coach: From Answers to Thinking" as infographics: `python3 _class/coach_c4.py .` (copy of
  class3/_class/coach_c3.py with Class 4 words: routine Read, Mark, Draw, Check; page 5 mock = Chapter 1, Q 7 with Bridge and
  Slicer; Concept to improve "Cubes and Dice"). Page 4 carries the Introduction Demo QR CGN000032. p04_front.html and
  p05_front.html are now empty.
- Opener section 5 Watch out! in the caution style (Cream, Amber bar and badge, eye, Tint header) and an eyes badge under
  every Watch out! question (Q 1, 3, 7, 9, 10): both in `_class/chapter_gen.py`.
- Dyna's face (assets/dyna_face.png) on every Dyna Thinking Coach title, never the robot icon.
- Practice questions in exactly the chapter-question style (number, Q-ID, options + My answer, Dyna box with two skills
  and guidance for that question, YOUR TURN): `dyna` and `turn` in each SUPP entry of chapters/ch1.py. They need five
  pages (18-22: 2, 2, 2, 2, 2 + How did I do?) because of the large figures, so the inner pages 3-22 are 20 (even) and no
  Notes page is needed. Inside back cover p23, back cover p24 (24 pages). p22_front.html is an empty placeholder.
- Supplementary answers and two TB disagreements (Q-ID 108120, 108121) are noted in the docstring of chapters/ch1.py.
