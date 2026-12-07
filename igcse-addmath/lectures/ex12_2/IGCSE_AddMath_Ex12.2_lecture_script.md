# Exercise 12.2 (the chain rule): concept-led lecture script, draft for approval

Atul Sir's guided lecture · Exercise 12.2. Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1.
Voice en-IN-PrabhatNeural, one phrase per call. Planned length about 6 minutes.
Every worked example is from outside the exercise. None is the Try-one-first warm-up (y = (3x − 2)⁵ at (1, 1)) or an example in the opener's Watch out! table ((4x + 1)⁵, (2 − x)³, 7/(x + 3)², 5(x + 1)³). Exercise 12.2 has no practice questions. Exercise questions get pointers only, never answers.
Concepts follow the order of the opener's "Concepts this exercise tests" bars: Composite functions, the chain rule (Q 1, 2, 3) → Tangents and Normals, the gradient at a point (Q 4 to 8). The routine chips are the opener's REWRITE, OUTSIDE, INSIDE, CHECK.

Delivery tags: **K** key line (rate −12%, pitch −2 Hz) · **Q** question to the student (rate −10%, pitch +3 Hz) · **A** aside or quick working (rate +6%, pitch +1 Hz) · **O** ordinary (rate −4%, pitch 0). Pauses in seconds after the phrase.

---

## 1. open · title card
**Screen:** navy title card, Atul Sir's approved cut-out at the right. "Exercise 12.2 · The chain rule", "Atul Sir's guided lecture · Exercise 12.2". Three concept chips fade in: Outside, then inside · Fractions and roots · Gradient at a point.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 1 | Hello, young thinkers! | O, pitch +3 Hz | 0.35 |
| 2 | Atul Sir, your Thinking Mentor, has guided this lesson. | O | 0.55 |
| 3 | Exercise 12.2 is about brackets raised to a power. | O | 0.3 |
| 4 | The chain rule differentiates them without expanding. | K | 1.0 |

## 2. need · What you need to know (about 30 s)
**Screen:** the four ① cards, one at a time. Card 1: dy/dx = dy/du × du/dx, with u circled inside a bracket. Card 2: a bracket (…)ⁿ with "outside" over the power and "inside" under the bracket. Card 3: a fraction k/(…)ⁿ turning into k(…)⁻ⁿ, and a root turning into (…)^½. Card 4: a point on a curve, an x-value dropping into dy/dx.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 5 | Four things to have ready. | O | 0.5 |
| 6 | One. The chain rule: d y by d x equals d y by d u, times d u by d x. | K | 0.6 |
| 7 | Two. Differentiate the outside first, then multiply by the derivative of the inside. | K | 0.6 |
| 8 | Three. Rewrite fractions and roots as powers before you start. | O | 0.6 |
| 9 | Four. For the gradient at a point, find d y by d x first, then put in the x-coordinate. | O | 1.0 |

## 3. idea · Why the chain rule? (animation, about 45 s)
**Screen, part 1:** (2x + 1)¹⁰ appears. Ten copies of the bracket stack up and a counter of terms races upwards: "expand? far too long". A red cross.
**Screen, part 2:** two meshing gears. The small gear is labelled x, the middle one u, the large one y. Turning x turns u twice as fast ("du/dx = 2"); u turns y three times as fast ("dy/du = 3"). A third label writes itself: "dy/dx = 3 × 2 = 6". Rates along a chain multiply.
**Screen, part 3:** y = (x² + 1)³. The inside x² + 1 is circled and labelled u. Two cards: y = u³, so dy/du = 3u²; u = x² + 1, so du/dx = 2x. They join: 3u² × 2x, then u is put back: 6x(x² + 1)².

| # | Narration | Tag | Pause |
|---|---|---|---|
| 10 | Take two x plus one, all to the power ten. | O | 0.4 |
| 11 | Would you expand it? | Q | 1.5 |
| 12 | That would take far too long. There is a better way. | O | 0.6 |
| 13 | Think of gears in a chain. | O | 0.3 |
| 14 | If u turns twice as fast as x, and y turns three times as fast as u, | O | 0.3 |
| 15 | then y turns six times as fast as x. | K | 0.6 |
| 16 | Rates along a chain multiply. That is the chain rule. | K | 0.8 |
| 17 | Now take x squared plus one, all cubed. | O | 0.4 |
| 18 | Call the inside u. Then y is u cubed. | O | 0.4 |
| 19 | d y by d u is three u squared. d u by d x is two x. | A | 0.4 |
| 20 | Multiply them, and put the inside back: six x, times x squared plus one, all squared. | A | 1.0 |

## 4. chain · Concept 1: outside, then inside (Q 1)
**Screen:** the routine chips REWRITE, OUTSIDE, INSIDE, CHECK light in turn. Three cards, one at a time.
- (3x + 4)⁶: the power 6 drops to the front and becomes 5 (OUTSIDE, the bracket stays the same colour), then "× 3" slides in from the inside (INSIDE): 18(3x + 4)⁵.
- (7 − 2x)⁴: same steps; the inside's derivative "−2" glows: −8(7 − 2x)³.
- (x² − 4x)³: the inside's derivative is "2x − 4", a whole bracket: 3(x² − 4x)²(2x − 4).

| # | Narration | Tag | Pause |
|---|---|---|---|
| 21 | Concept one: outside, then inside. | O | 0.5 |
| 22 | With practice, you can do it in your head, in three steps. | O | 0.4 |
| 23 | Take three x plus four, to the power six. | O | 0.3 |
| 24 | Outside first: six, times the bracket to the power five. Keep the bracket as it is. | A | 0.4 |
| 25 | Then inside: the derivative of three x plus four is three. | A | 0.3 |
| 26 | Multiply: eighteen, times three x plus four, to the power five. | K | 0.6 |
| 27 | Now seven minus two x, to the power four. | O | 0.3 |
| 28 | The inside has a minus two x, so its derivative is minus two. | K | 0.3 |
| 29 | So the answer starts with minus eight. | A | 0.6 |
| 30 | When the inside is a quadratic, its derivative has an x in it. | O | 0.3 |
| 31 | x squared minus four x, all cubed, gives three times the bracket squared, times two x minus four. | A | 0.6 |
| 32 | Atul Sir's expert tip: never forget the inside. | K | 1.1 |

## 5. rewrite · Concept 2: fractions and roots (Q 2, 3)
**Screen, part 1:** 6/(4x − 1)². REWRITE: the bracket lifts to the top and its power turns to −2: 6(4x − 1)⁻². OUTSIDE: −12(4x − 1)⁻³; a number line shows −2 stepping to −3. INSIDE: × 4. CHECK: the bracket moves back down: −48/(4x − 1)³.
**Screen, part 2:** √(6x + 1). REWRITE: (6x + 1)^½. OUTSIDE: ½(6x + 1)^−½. INSIDE: × 6. CHECK: 3/√(6x + 1), the root back on the bottom.
**Screen, part 3:** a small card: a cube root is the power ⅓; a root on the bottom gives a negative power.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 33 | Concept two: fractions and roots. | O | 0.5 |
| 34 | Take six over four x minus one, all squared. | O | 0.4 |
| 35 | Rewrite it first: six, times the bracket to the minus two. | K | 0.4 |
| 36 | Outside: minus twelve, times the bracket to the minus three. | A | 0.3 |
| 37 | Inside: times four. | A | 0.3 |
| 38 | Then move the bracket back down. Minus forty-eight, over the bracket cubed. | O | 0.6 |
| 39 | Roots work the same way. The root of six x plus one is the bracket to the power one half. | O | 0.4 |
| 40 | Outside gives a half, times the bracket to the minus one half. Inside gives six. | A | 0.4 |
| 41 | Tidy it up: three, over the root of six x plus one. | A | 0.6 |
| 42 | A cube root is the power one third. A root on the bottom gives a negative power. | K | 1.1 |

## 6. point · Concept 3: the gradient at a point (Q 4 to 8)
**Screen, part 1:** the curve y = √(x² + 9) on a grid, the point (4, 5) glowing. dy/dx = x/√(x² + 9) writes itself, then x = 4 drops in: 4/√25 = 4/5. A tangent of gradient 0.8 draws through (4, 5).
**Screen, part 2:** the curve y = (x² − 4x + 7)³, a U-shaped curve with its lowest point. dy/dx = 3(x² − 4x + 7)²(2x − 4) writes itself. The question "dy/dx = 0?" appears; the squared bracket is marked "never 0 here" and the factor (2x − 4) glows: x = 2. Then x = 2 drops into the curve: the bracket becomes 3, and y = 27. A flat tangent sits at the lowest point (2, 27).

| # | Narration | Tag | Pause |
|---|---|---|---|
| 43 | Concept three: the gradient at a point. | O | 0.5 |
| 44 | Take the root of x squared plus nine, at the point four, five. | O | 0.4 |
| 45 | The chain rule gives x, over the root of x squared plus nine. | A | 0.3 |
| 46 | Put in x equals four. The gradient is four fifths. | A | 0.6 |
| 47 | Now, where is the gradient zero on y equals x squared minus four x plus seven, all cubed? | Q | 1.5 |
| 48 | d y by d x is three times the bracket squared, times two x minus four. | O | 0.3 |
| 49 | That bracket is never zero here, so only two x minus four can be zero. | K | 0.4 |
| 50 | x is two. And a point needs y too: put x equals two into the curve. | O | 0.3 |
| 51 | The bracket is three, so y is twenty-seven. The point is two, twenty-seven. | A | 0.6 |
| 52 | Atul Sir's expert tip: differentiate first, then substitute. And find y from the curve. | K | 1.1 |

## 7. watch · Watch out! (caution style)
**Screen:** amber eye icon and "Watch out!" heading. Six cream cards with amber bars drop in, each with its question tags and its Chapter Summary caution ID. No answers on screen. Exercise 12.2 has no Question Alert.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 53 | Now, the traps in this exercise. | O | 0.5 |
| 54 | Questions one, two and three: multiply by the derivative of the inside. | O | 0.7 |
| 55 | Question one c and g, two c, and three e and h: a minus in front of x inside makes its derivative negative. | O | 0.7 |
| 56 | Questions two and three, five and eight: rewrite roots and fractions as powers first. | O | 0.7 |
| 57 | Question one e to h, two h, and three f: a number in front stays in front. | O | 0.7 |
| 58 | Questions four to seven: differentiate first, then put in the x-coordinate. On the y-axis, x is zero. | O | 0.7 |
| 59 | And question seven: coordinates need both x and y. | O | 1.0 |

Card wording on screen (from the opener ⑤ table and the Chapter Summary cautions):
- Q 1, 2, 3 · C6 · Multiply by the derivative of the inside.
- Q 1 c, g; Q 2 c; Q 3 e, h · A minus in front of x inside: its derivative is negative.
- Q 2; Q 3; Q 5, 8 · C1 · Rewrite roots and fractions as powers first.
- Q 1 e–h; Q 2 h; Q 3 f · A number in front stays in front.
- Q 4 to 7 · C5 · Differentiate first, then put in the x-coordinate. y-axis: x = 0. x-axis: y = 0.
- Q 7 · Coordinates need both x and y.

## 8. turn · Your turn
**Screen:** the concept-to-question map, Dyna's portrait and the "Pause the video and try!" pill.
- Outside, then inside → Q 1
- Fractions and roots → Q 2, 3
- The gradient at a point → Q 4 to 8

| # | Narration | Tag | Pause |
|---|---|---|---|
| 60 | Your turn. | K | 0.4 |
| 61 | Here is which idea opens which question. | O | 0.9 |
| 62 | Stuck? Die-na's hints are in your ThinkBook. | O | 0.5 |
| 63 | Pause the video, and try! | Q | 3.0 |

## 9. end
**Screen:** "Atul Sir's guided lecture · Exercise 12.2 · The chain rule", then the Cognoo logo card.

---

Hand-off: MP4 and this script to ~/Documents/Cognoo-ThinkBooks/igcse-addmath/lectures/ex12_2/. QR: the Exercise 12.2 opener lecture QR is still a "coming soon" placeholder; once the video is attached in QR Manager, its code goes into `lecture_qr` in chapters/ch12_ex2.py.

Worked examples checked (SymPy): (x² + 1)³ → 6x(x² + 1)². (3x + 4)⁶ → 18(3x + 4)⁵. (7 − 2x)⁴ → −8(7 − 2x)³. (x² − 4x)³ → 3(x² − 4x)²(2x − 4). 6/(4x − 1)² → −48/(4x − 1)³. √(6x + 1) → 3/√(6x + 1). √(x² + 9): at x = 4, y = 5 and dy/dx = 4/5. (x² − 4x + 7)³: dy/dx = 3(x² − 4x + 7)²(2x − 4); x² − 4x + 7 = (x − 2)² + 3 is never 0, so dy/dx = 0 only at x = 2, where y = 3³ = 27. Gears: 3 × 2 = 6.
