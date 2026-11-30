# Class 7 CT ThinkBook, Chapter 1: source of record (v3)

Build (from this folder): `python3 make.py <absolute path of the output PDF>`
Needs Python 3 with `playwright`, `pymupdf`, `fonttools`, `pillow`, and Chromium/Chrome.

## What is here
- `pages/pNN.svg`: one SVG per page. Pages 1–9 and 21–22 come from the Class 3 book with the class-specific text taken out; pages 10–20 are blank page frames (running header and footer).
- `overlays/pNN.html` and `overlays/pNN_front.html`: the HTML printed on top of each page. Chapter pages 10–20 are generated; do not edit them by hand.
- `chapters/ch1.py`: **all Chapter 1 content** (opener, every handbook question with its two Dyna skills and YOUR TURN, the Thinking Spot, the 10 supplementary questions with Q-IDs and hints, and which questions go on which page). Edit here, then regenerate.
- `chapter.css`: styles of the chapter pages (sizes measured from the Class 3 book).
- `_class/config.json`: Class 7 text for pages 1–9 and the back cover (chapter list, first and last chapter, page 5 mock question and concept, the seven Try it examples, back-cover intro).
- `_class/chapter_gen.py`: writes pages 10–20 from `chapters/ch1.py`. `_class/check_flow.py` reports any page that overflows.
- `_class/adapt_front.py`, `_class/make_frames.py`, `_class/svgtext.py`: one-time scripts used to make this class folder from `class3/` (keep them for Class 8).
- `assets/`: images. `assets/ch1/` holds the Chapter 1 figures (from the Student Handbook and the supplementary scan); `assets/icons/` the 7 skill icons; `CGN0000xx.png` the QR Manager codes (Deep Navy).
- `QR_Code_Map_Class7.csv`: which QR Manager code goes where.

## Changes in v3 (30 Nov 2026): brought to the Class 3 v14 spec (same steps as Classes 4, 5 and 6)
- Pages 4-5 as infographics: `python3 _class/coach_c7.py .` (Class 7 words: routine Read, Mark, Write, Check; page 5 mock =
  Chapter 1, Q 2 (telephone dial pad) with Bridge and Vault; Concept to improve "Analytical Reasoning"). Page 4 carries the
  Introduction Demo QR CGN000032.
- Opener Watch out! in the caution style, eyes badges under Q 1, 2, 3, 6, 9; Dyna's face on every Dyna Thinking Coach title.
- Practice questions in the chapter-question style (`dyna` and `turn` in each SUPP entry; answers in the docstring only).
  They take pages 18-21 (2, 3, 3, 2 + How did I do?), so a Notes page (p22) keeps the paper page count even: 24 pages now
  (was 22). After `chapter_gen.py`, run `python3 _class/place_end.py 21`, then rename the id prefixes in p22 (p20_ to p22n_),
  p23 (p21_ to p23c_) and p24 (p22_ to p24c_).
- Supplementary Q 1 symbols are set in DejaVu Sans Mono so no fallback fonts are embedded.

## Page structure (24 pages)
- Card: p1 front cover, p2 copyright page, p23 inside back cover, p24 back cover.
- Paper: p3–p22 (20 pages). Chapter 1: opener p10–11, questions p12–16, Thinking Spot p17, supplementary p18–21 (v3), Notes p22.
- Contents (p3) lists the 8 CT chapters only (Part 2 of the handbook, Artificial Intelligence, is not covered).
- End matter templates: `pages/end_notes.svg`, `end_ibc.svg`, `end_back.svg` (+ `overlays/end_*.html`). After regenerating chapters run `python3 _class/place_end.py <last chapter page>`: it adds a Notes page if needed and places the two back covers.

## To change Chapter 1 or add Chapter 2
1. Edit `chapters/ch1.py` (or create `chapters/ch2.py` with the same structure and the next free page as `first_page`).
2. `python3 _class/chapter_gen.py chapters/ch1.py` (and each other chapter file).
3. `python3 make.py <output.pdf>` then `python3 _class/check_flow.py` (every page must show `over: 0`).
4. Move the inside back cover and back cover to the last two page numbers and add a Notes page if the paper page count is odd.
