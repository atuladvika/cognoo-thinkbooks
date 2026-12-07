# Cognoo ThinkBook Guide: Cambridge IGCSE & O Level Additional Mathematics (source)

Build: `python3 build_chapter.py chapters/ch1_summary.py chapters/ch1_ex1.py chapters/ch1_ex2.py chapters/ch1_ex3.py chapters/ch1_ex4.py` then `python3 make.py <output.pdf>`
and `python3 _class/check_flow.py` (every page must show `over: 0`).

## Structure: one unit per exercise
A JEE chapter has several exercises (1.1, 1.2, ...). Each exercise is its own unit, in coursebook order:
1. Exercise opener, 2 facing pages (even + odd): what you need to know, STCA concepts, Dyna skills per question,
   starting routine, Watch out!, a warm-up with hints, and the exercise's own lecture QR (Atul Sir, one lecture per exercise).
2. Exercise questions: every coursebook question in order, each with two Dyna skills and YOUR TURN.
   Questions with many parts (e.g. 1.2 Q2 a–f) are split into blocks of three parts.
3. 10 supplementary questions from the i2K / Dynamind question bank, printed exactly as in the bank with their Q-IDs.
4. A Notes page only when needed so the next exercise's opener starts on an even (left-hand) page.

One content file per exercise: `chapters/ch<chapter>_ex<n>.py`. Pages are numbered continuously by `build_chapter.py`.
Answers are kept in each file's docstring and never printed.

`_class/measure.py` prints the height of every question block, to plan which questions go on which page.

## Page plan
Pages 1-2 cover and copyright (card); 3-5 contents for all 16 chapters (from `_class/coursebook_toc.py`; page numbers appear only for built exercises); 6-7 The Thinking Coach; 8-11 Thinking Skills; chapters from page 12 (exercise openers always on even pages).

## Front and end matter
After building the chapters, build pages 1-9 and the end pages from the Class 5 book:
`python3 _class/adapt_front.py ../class5 <last chapter page>` (e.g. 49). It adds a Notes page only when the inner page
count needs one, then the inside back cover and the back cover. Re-run it whenever chapters or exercises are added,
so the contents page and the end-page numbers stay right.

Full rebuild:
```
python3 build_chapter.py chapters/ch1_summary.py chapters/ch1_ex1.py chapters/ch1_ex2.py chapters/ch1_ex3.py chapters/ch1_ex4.py chapters/ch1_ex5.py chapters/ch1_ex6.py chapters/ch1_ex7.py chapters/ch2_summary.py chapters/ch2_ex1.py chapters/ch12_summary.py chapters/ch12_ex1.py chapters/ch12_ex2.py chapters/ch12_ex3.py chapters/ch12_ex4.py chapters/ch12_ex5.py chapters/ch12_ex6.py chapters/ch12_ex7.py chapters/ch12_ex8.py chapters/ch12_ex9.py chapters/ch12_ex10.py chapters/ch14_summary.py chapters/ch14_ex1.py chapters/ch14_ex2.py chapters/ch14_ex3.py chapters/ch14_ex4.py chapters/ch15_summary.py chapters/ch15_ex1.py chapters/ch15_ex2.py chapters/ch15_ex3.py chapters/ch15_ex4.py chapters/ch15_ex5.py chapters/ch15_ex6.py chapters/ch15_ex7.py chapters/ch15_ex8.py chapters/ch15_ex9.py chapters/ch15_ex10.py chapters/ch15_ex11.py
python3 _class/adapt_front.py ../class5 317
python3 make.py ../outputs/books/<name>.pdf
```

## Building chapter by chapter (from 29 Nov 2026)
Each chapter is built and reviewed on its own, then merged:
1. Build the pages of every chapter so far (cheap; it also fixes the page numbers). A Chapter Summary or exercise opener that
   would start on an odd page gets a Notes page automatically (`_class/pagemap.py`), so finished chapters are never edited
   to fix the next chapter's page parity.
2. Chapter check PDF: `python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch<c>_Ex<first>-<last>_check_v<k>.pdf <first page>-<last page>`
   (only that chapter's pages, with their real page numbers). Review and approve this.
3. Merge: run `_class/adapt_front.py` and `make.py` without a page range for the full book (contents, covers, end matter),
   only when approved chapters are added or a complete copy is wanted.

Chapter 2 (29 Nov 2026): Chapter Summary (pp. 76-77) and Exercise 2.1 (pp. 78-85); check PDF: `python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch2_Ex2.1_check_v1.pdf 76-85`.
Exercise 1.7 is followed by an automatic Notes page (p. 75). Exercise 2.1 prints Q 1 to 18 as nine blocks of two (shared
instruction), with a pill badge such as "1–2" (`badge` key). Long chapter titles: the band title shrinks to fit and the
exercise name moves into the kick line; question-page kicks drop the chapter title when it cannot fit. Chapter 2 Dyna code and
the Exercise 2.1 lecture QR are not issued yet (dashed "coming soon" placeholders). No practice questions yet: no bank chapter
for this topic was found.

Chapter 12 (1 Dec 2026): Chapter Summary (pp. 86-87) and Exercise 12.1 (pp. 88-99); check PDF:
`python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch12_Ex12.1_check_v1.pdf 86-99`. Chapter 12 is built before Chapters 3 to 11, so its
page numbers are provisional: they move when those chapters are added (pagemap numbers everything in the order the files are given).
Exercise 12.1 prints Q 1 and Q 2 in three-column part grids (`cols=3`, new in guide_gen.py) and Q 3 a–f as one block, so the
opener grid stays within 21 cells. Practice questions: 2 from "4 First Derivatives Obj.pdf" (49472, 49480). For Exercises 12.5 to
12.10 the bank is "5 Application of Derivative Obj.pdf". Chapter 12 Dyna code and the Exercise 12.1 lecture QR are not issued yet.
New summary icons in guide_gen.py SICON: grad, chain, tan, stat.
Exercise 12.2 (1 Dec 2026): pp. 100-106; chapter check PDF so far: `python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch12_Ex12.1-12.2_check_v1.pdf 86-106`.
No practice questions: no chain-rule question in "4 First Derivatives Obj.pdf" is within scope and of comparable hardness (see the
docstring of chapters/ch12_ex2.py). Exercise 12.3 will start on p. 108 after an automatic Notes page (p. 107).

Exercises 12.3 to 12.10 (1 Dec 2026): 12.3 pp. 108-112, 12.4 pp. 114-119, 12.5 pp. 120-128, 12.6 pp. 130-136, 12.7 pp. 138-146,
12.8 pp. 148-154, 12.9 pp. 156-164, 12.10 pp. 166-181 (automatic Notes pages at 107, 113, 129, 137, 147, 155, 165). Whole chapter
check PDF: `python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch12_Ex12.1-12.10_check_v1.pdf 86-181`.
Shared helpers for the Chapter 12 files: `_class/ch12_helpers.py`. Redrawn diagrams: `_class/figs_ch12.py` -> `assets/ch12/`.
Practice questions (each file's docstring lists the near misses): 12.1 49472, 49480; 12.2-12.4 none; 12.5 49669, 59564, 49567;
12.6 49653; 12.7 59557; 12.8 49451; 12.9 59561, 49591; 12.10 73885.
Question Alerts: 12.1 Q 14; 12.4 Q 8; 12.5 Q 9 and Q 11 (the coursebook's Q(9, 1) slip); 12.9 Q 8 d; 12.10 Q 3 (part c says
"maximum" but the stationary value is a minimum) and Q 9 (r m and r cm). 12.10 Q 7: the coursebook diagram labels the rectangle
EFGH but the text says ABCD; the redrawn diagram uses ABCD.
Lectures (Atul Sir's guided lecture, one per exercise): `lectures/ex12_N/` (mp4, script, source); shared engine `lectures/lec12.py`
(12.3 onwards). Lecture QR codes and the Chapter 12 Dyna code are not issued yet.

Chapter 14 (1 Dec 2026; Chapter 13 not built yet, so pages are provisional): Summary pp. 182-183, 14.1 pp. 184-191, 14.2 pp. 192-199,
14.3 pp. 200-209, 14.4 pp. 210-223. Check PDF: `python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch14_Ex14.1-14.4_check_v1.pdf 182-223`.
Helpers `_class/ch14_helpers.py` (e, ln, sin, cos, tan; theta, delta and arrow glyphs as SVG); diagrams `_class/figs_ch14.py`.
Practice questions: 14.1 49479, 49478; 14.2 none; 14.3 49467; 14.4 49483. Question Alert: 14.3 Q 8 (B cannot be found: both facts give
only A = 3). Lectures `lectures/ex14_N/` use `lectures/lec14.py` (Chapter 14 line, italic superscripts for e-powers) on `lec12.py`.

Chapter 15 (1 Dec 2026): Calculus – Integration. Chapter Summary (pp. 224-225) and Exercises 15.1 to 15.11 (pp. 226-317;
Notes pages 253, 263, 271 are added by pagemap). Check PDF: `python3 make.py ../outputs/books/IGCSE_AddMath_Guide_Ch15_Ex15.1-15.11_check_v1.pdf 224-317`.
Helpers in `_class/ch15_helpers.py`: `I(e)` indefinite and `DI(lo, hi, e)` definite integrals (the ∫ sign is an inline DejaVu SVG at
1.5 em, limits stacked with `LIM`), `SQB(e, lo, hi)` for [F(x)] with limits, `sec2()`. All Exercise 15.10 and 15.11 diagrams and the
bank 3810 diagram are redrawn from their equations in `_class/figs_ch15.py` (assets/ch15/; Q 1 and Q 2 of 15.10 carry red part letters).
Question Alert: Exercise 15.7 Q 4 (part a gives a derivative over x², part b has x³). Coursebook slip outside the questions: Section 15.4
says "In Chapter 15, you learned…" for Chapter 14.
Practice questions: banks 7 (Indefinite Integral), 8 (Definite Integral) and 9 (Area Bounded By Curves). In bank 7 the 6-digit Qb Ids
are cut off at the right edge of every page of the scan ("10452…"), so those questions print the bank's Source reference instead
(e.g. "Q-ID XII-M-integration-Q16"); swap in the real Qb Ids when known. Exercises 15.7 and 15.9 have no practice questions.
Chapter 15 Dyna code and the lecture QRs are not issued yet.
Chapter 15 lectures (1 Dec 2026): lectures/ex15_1 to ex15_11 (MP4, script, lecture_ex15N.py), built with lectures/lec15.py on lec14/lec12.
lec15.py adds maths-part kinds "I" (tall ∫), "L" (stacked limits), "O"/"B" (tall [ and ] with limits) and shading between two
curves in graph items (shade entries with a sixth element, the lower curve). Exercise 15.7's lecture shows the Q 4 Question Alert.
Lecture QR codes are not issued yet.
