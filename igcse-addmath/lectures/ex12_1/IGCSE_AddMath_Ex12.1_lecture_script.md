# Exercise 12.1 (the gradient function): concept-led lecture script, draft for approval

Atul Sir's guided lecture · Exercise 12.1. Cambridge IGCSE & O Level Additional Mathematics, Chapter 12: Calculus – Differentiation 1.
Voice en-IN-PrabhatNeural, one phrase per call. Planned length about 6 to 7 minutes.
Every worked example is from outside the exercise. None is the Try-one-first warm-up (y = x³ − 4√x at (4, 56)), a practice question (49472, 49480) or an example in the opener's Watch out! table (x⁻², √x, 1/x, x⁴/x², x³ + 4). Exercise questions get pointers only, never answers.
Concepts follow the order of the opener's "Concepts this exercise tests" bars: Theorems on Derivative (Q 1, 2) → Tangents and Normals, the gradient at a point (Q 3 to 11) → Monotonicity (Q 12, 13, 14). The routine chips are the opener's REWRITE, SIMPLIFY, DIFFERENTIATE, SUBSTITUTE.

Delivery tags: **K** key line (rate −12%, pitch −2 Hz) · **Q** question to the student (rate −10%, pitch +3 Hz) · **A** aside or quick working (rate +6%, pitch +1 Hz) · **O** ordinary (rate −4%, pitch 0). Pauses in seconds after the phrase.

---

## 1. open · title card
**Screen:** navy title card, Atul Sir's approved cut-out at the right. "Exercise 12.1 · The gradient function", "Atul Sir's guided lecture · Exercise 12.1". Three concept chips fade in: Power rule · Gradient at a point · Uphill or downhill.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 1 | Hello, young thinkers! | O, pitch +3 Hz | 0.35 |
| 2 | Atul Sir, your Thinking Mentor, has guided this lesson. | O | 0.55 |
| 3 | Exercise 12.1 starts calculus. | O | 0.3 |
| 4 | We find how steep a curve is, at any point we choose. | K | 1.0 |

## 2. need · What you need to know (about 30 s)
**Screen:** the four ① cards, one at a time. Card 1: y = xⁿ, with "× n" dropping in front and "n − 1" replacing the power. Card 2: the three notations dy/dx, f '(x) and d/dx side by side, joined by "all mean the gradient function". Card 3: a sum of three terms, each with its own arrow; the lone number's arrow ends at 0. Card 4: a point on a curve, an x-value dropping into dy/dx.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 5 | Four things to have ready. | O | 0.5 |
| 6 | One. If y equals x to the power n, then d y by d x is n times x to the power n minus one. | K | 0.6 |
| 7 | Two. d y by d x, and f dash of x, both mean the gradient function. | O | 0.6 |
| 8 | Three. Differentiate term by term. A number on its own gives zero. | O | 0.6 |
| 9 | Four. For the gradient at a point, find d y by d x first, then put in the x-coordinate. | K | 1.0 |

## 3. idea · Why a gradient function? (animation, about 40 s)
**Screen:** the curve y = x² on a grid. A point A sits at x = 1. A second point B starts at x = 3; the chord AB is drawn and its gradient shows in a small box. B slides towards A; the chord turns and its gradient box counts down (4, 3, 2.5, 2.1, 2.01). The chord becomes the tangent at A, drawn in turquoise. Then A moves to x = 2 and x = 3, and the tangent follows, steeper each time; a small table fills in: x = 1, 2, 3 against gradient 2, 4, 6. "Gradient = 2x" writes itself under the table.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 10 | Look at the curve y equals x squared. | O | 0.4 |
| 11 | How steep is it at the point where x is one? | Q | 1.5 |
| 12 | Join it to a second point, and slide that point closer. | O | 0.3 |
| 13 | The line between them turns, and becomes the tangent. | O | 0.6 |
| 14 | Its gradient settles at two. | A | 0.6 |
| 15 | Move along the curve. The gradient keeps changing. | O | 0.4 |
| 16 | At one it is two, at two it is four, at three it is six. | A | 0.5 |
| 17 | So the gradient is two x. That rule is the gradient function. | K | 1.0 |

## 4. power · Concept 1: the power rule, term by term (Q 1, 2)
**Screen, part 1:** three cards in a row. y = x⁷: the 7 hops down in front, the power becomes 6: 7x⁶. y = 1/x⁴: the REWRITE chip lights, it becomes x⁻⁴, then −4x⁻⁵; a number line shows −4 stepping one place left to −5. y = ⁴√(x³): REWRITE turns it into x^(3/4), then (3/4)x^(−1/4).
**Screen, part 2:** y = 4x³ − 6/x + 7. REWRITE: 6/x becomes 6x⁻¹. DIFFERENTIATE: each term gets its own arrow: 12x², +6x⁻², and the 7 fades to 0.
**Screen, part 3:** y = (x⁴ + 3x)/x². A red cross over "differentiate top and bottom". SIMPLIFY: the fraction splits into x⁴/x² + 3x/x², which tidy to x² + 3x⁻¹. DIFFERENTIATE: 2x − 3x⁻².

| # | Narration | Tag | Pause |
|---|---|---|---|
| 18 | Concept one: the power rule. | O | 0.5 |
| 19 | Multiply by the power, then take one off the power. | K | 0.5 |
| 20 | x to the seven gives seven x to the six. | A | 0.5 |
| 21 | One over x to the four? Rewrite it first, as x to the minus four. | O | 0.3 |
| 22 | Multiply by minus four. Then one less than minus four is minus five. | A | 0.6 |
| 23 | Roots work the same way. The fourth root of x cubed is x to the three quarters. | O | 0.3 |
| 24 | So the answer is three quarters, times x to the minus one quarter. | A | 0.6 |
| 25 | Now a sum: four x cubed, minus six over x, plus seven. | O | 0.4 |
| 26 | Differentiate term by term. | K | 0.3 |
| 27 | Twelve x squared. Plus six x to the minus two. And the seven? | A | 1.2 |
| 28 | A number on its own does not change, so its gradient is zero. | K | 0.6 |
| 29 | Last, a fraction: x to the four plus three x, all over x squared. | O | 0.4 |
| 30 | Never differentiate the top and the bottom on their own. | K | 0.4 |
| 31 | Split it, simplify, and you get x squared plus three x to the minus one. | O | 0.3 |
| 32 | Now it is easy: two x, minus three x to the minus two. | A | 0.6 |
| 33 | Atul Sir's expert tip: rewrite and simplify before you differentiate. | K | 1.1 |

## 5. point · Concept 2: the gradient at a point (Q 3 to 11)
**Screen, part 1:** the curve y = x³ − 3x² + 2 on a grid. The point (1, 0) glows. dy/dx = 3x² − 6x writes itself (DIFFERENTIATE chip). Then x = 1 drops into it (SUBSTITUTE chip): 3 − 6 = −3. A tangent of gradient −3 draws through (1, 0), sloping downhill.
**Screen, part 2:** "Where is the gradient 9?" The equation 3x² − 6x = 9 writes itself, then x² − 2x − 3 = 0, then (x − 3)(x + 1) = 0: x = 3 or x = −1. Each x-value drops into the curve to give its y: (3, 2) and (−1, −2). Both points glow, each with a steep tangent.
**Screen, part 3:** y = ax³ + b. Two facts as two cards: "gradient 12 when x = 2" and "passes through (2, 5)". Each card turns into an equation: 12a = 12, and 8a + b = 5. Then a = 1 and b = −3 write themselves.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 34 | Concept two: the gradient at a point. | O | 0.5 |
| 35 | Take y equals x cubed, minus three x squared, plus two. | O | 0.4 |
| 36 | How steep is it at the point one, zero? | Q | 1.5 |
| 37 | Differentiate first: three x squared, minus six x. | O | 0.3 |
| 38 | Then put in the x-coordinate, one. | K | 0.3 |
| 39 | Three minus six: the gradient is minus three. The curve is going downhill there. | A | 0.7 |
| 40 | Now turn it round. Where is the gradient nine? | Q | 1.5 |
| 41 | Set d y by d x equal to nine, and solve the quadratic. | O | 0.3 |
| 42 | x is three, or minus one. | A | 0.4 |
| 43 | A point needs both coordinates, so find each y from the curve. | K | 0.4 |
| 44 | Three, two, and minus one, minus two. | A | 0.7 |
| 45 | Sometimes the curve has unknown numbers, like y equals a x cubed plus b. | O | 0.3 |
| 46 | Each fact gives you one equation. | K | 0.3 |
| 47 | The gradient fact uses d y by d x. The point fact uses the curve itself. | O | 0.4 |
| 48 | Solve them together: a is one, and b is minus three. | A | 0.6 |
| 49 | Atul Sir's expert tip: differentiate first, then substitute. Never the other way round. | K | 1.1 |

## 6. uphill · Concept 3: uphill or downhill? (Q 12, 13, 14)
**Screen, part 1:** two panels. Top: the curve y = x³ − 12x, with a small walker moving along it; the path glows turquoise where it climbs and grey where it falls. Bottom: the graph of dy/dx = 3x² − 12, a U-shape crossing the axis at −2 and 2. The parts above the axis shade turquoise, lined up under the climbing parts of the top curve. The answer x ≤ −2 or x ≥ 2 writes itself.
**Screen, part 2:** y = x³ + 3x. dy/dx = 3x² + 3 writes itself. A "squared" badge lights over the 3x²: "never negative". The U-shaped graph of 3x² + 3 sits wholly above the axis. "Always uphill" appears.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 50 | Concept three: uphill or downhill? | O | 0.5 |
| 51 | When d y by d x is positive, the curve climbs. When it is negative, the curve falls. | K | 0.6 |
| 52 | Take y equals x cubed, minus twelve x. | O | 0.4 |
| 53 | Its gradient function is three x squared, minus twelve. | A | 0.4 |
| 54 | Where is that greater than or equal to zero? | Q | 1.5 |
| 55 | It is a quadratic inequality, just like Chapter 2. | O | 0.3 |
| 56 | Find the roots, minus two and two, and sketch it. | O | 0.3 |
| 57 | It is on or above the axis when x is at most minus two, or at least two. | A | 0.7 |
| 58 | One more idea. Take y equals x cubed plus three x. | O | 0.3 |
| 59 | Its gradient is three x squared plus three. | A | 0.3 |
| 60 | A square is never negative. So this gradient is never negative either. | K | 0.6 |
| 61 | The curve is always going uphill. | K | 1.1 |

## 7. watch · Watch out! (caution style) and the Question Alert
**Screen:** amber eye icon and "Watch out!" heading. Six cream cards with amber bars drop in, each with its question tags and its Chapter Summary caution ID. Then the red-flag card for Q 14, worded as in the guide. No answers on screen.

| # | Narration | Tag | Pause |
|---|---|---|---|
| 62 | Now, the traps in this exercise. | O | 0.5 |
| 63 | Question one, c to f, and l: a negative power goes further from zero when you take one off. | O | 0.7 |
| 64 | Questions one and two: change roots and fractions into powers first. | O | 0.7 |
| 65 | Questions one p to t, and two f to o: never differentiate the top and bottom, or each bracket, on its own. | O | 0.7 |
| 66 | Question two a to c, and three d: a number on its own differentiates to zero. | O | 0.7 |
| 67 | Questions three to seven, ten and eleven: differentiate first, then put in the x-coordinate. | O | 0.7 |
| 68 | Questions four, ten and eleven: coordinates need both x and y. | O | 0.9 |
| 69 | And one red flag. Question fourteen is a challenge. | O | 0.3 |
| 70 | You need to write d y by d x as a sum of squares, a step not shown in this section. | K | 1.1 |

Card wording on screen (from the opener ⑤ table, the Chapter Summary cautions and the guide's flag):
- Q 1 c–f, l · C2 · A negative power goes further from 0.
- Q 1 g–o, s, t; Q 2 e, f, h, i · C1 · Change roots and fractions into powers first.
- Q 1 p–t; Q 2 f–o · C3 · Never differentiate the top and bottom, or each bracket, on its own.
- Q 2 a–c; Q 3 d · C4 · A number on its own differentiates to 0.
- Q 3 to 7, 10, 11 · C5 · Differentiate first, then put in the x-coordinate.
- Q 4, 10, 11 · Coordinates need both x and y.
- Red flag, Question Alert · Q 14 · Challenge: you need to write dy/dx as a sum of squares, a step not shown in this section.

## 8. turn · Your turn
**Screen:** the concept-to-question map, Dyna's portrait and the "Pause the video and try!" pill.
- The power rule, term by term → Q 1, 2
- The gradient at a point → Q 3 to 11
- Uphill or downhill → Q 12, 13, 14

| # | Narration | Tag | Pause |
|---|---|---|---|
| 71 | Your turn. | K | 0.4 |
| 72 | Here is which idea opens which question. | O | 0.9 |
| 73 | Stuck? Die-na's hints are in your ThinkBook. | O | 0.5 |
| 74 | Pause the video, and try! | Q | 3.0 |

## 9. end
**Screen:** "Atul Sir's guided lecture · Exercise 12.1 · The gradient function", then the Cognoo logo card.

---

Hand-off: MP4 and this script to ~/Documents/Cognoo-ThinkBooks/igcse-addmath/lectures/ex12_1/. QR: the Exercise 12.1 opener lecture QR is still a "coming soon" placeholder; once the video is attached in QR Manager, its code goes into `lecture_qr` in chapters/ch12_ex1.py.

Worked examples checked: y = x²: chord gradient from x = 1 to 1 + h is 2 + h → 2; gradient 2x gives 2, 4, 6 at x = 1, 2, 3. x⁷ → 7x⁶; x⁻⁴ → −4x⁻⁵; x^(3/4) → (3/4)x^(−1/4). 4x³ − 6x⁻¹ + 7 → 12x² + 6x⁻². (x⁴ + 3x)/x² = x² + 3x⁻¹ → 2x − 3x⁻². y = x³ − 3x² + 2: (1, 0) is on it (1 − 3 + 2 = 0); dy/dx = 3x² − 6x = −3 at x = 1; 3x² − 6x = 9 gives x = 3 or −1, y = 2 and −2. y = ax³ + b: 3a(2)² = 12 gives a = 1; 8 + b = 5 gives b = −3. y = x³ − 12x: 3x² − 12 ≥ 0 for x ≤ −2 or x ≥ 2. y = x³ + 3x: 3x² + 3 ≥ 3 > 0.
