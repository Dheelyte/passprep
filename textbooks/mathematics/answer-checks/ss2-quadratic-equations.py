r"""SS2 Quadratic equations questions (New General Mathematics SS2, Chapter 3).

Original questions that follow the chapter: equations with irrational roots, completing the square,
the quadratic formula, the sum and product of roots, and word problems. A few use b^2 - 4ac and
symmetric functions of the roots, which WAEC and JAMB ask at this level. Solving by factorisation
alone is covered by the SS1 file.
None copy the book's examples or exercises, and none repeat the SS1 or seed questions.

Checks: see mcq.py. Roots are worked out from the coefficients with solve().
Usage: python3 ss2-quadratic-equations.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Roots, Equation, LETTERS, formula

paper = Paper("Mathematics", "Algebra")
def q(diff, *rest, **kw): paper.q(diff, "Quadratic equations", *rest, **kw)

def solve(a, b, c):
    """The two real roots of ax^2 + bx + c = 0, larger first (a > 0)."""
    s = math.sqrt(b * b - 4 * a * c)
    return (-b + s) / (2 * a), (-b - s) / (2 * a)

def two(rs):
    return Roots(*[round(r, 2) for r in rs])

X = LETTERS["x"]

# ======================= EASY =======================
q("easy", "Solve $(x - 4)^2 = 25$.",
  "$x = 9$ or $x = -1$", ["$x = 9$ or $x = 1$", "$x = 29$ or $x = -21$", "$x = 1$ or $x = -9$"], "A", r"""
Take the square root of both sides:

$x - 4 = \pm 5$

$x = 4 + 5 = 9$ or $x = 4 - 5 = -1$

**Check:** $(9 - 4)^2 = 25$ and $(-1 - 4)^2 = 25$ ✓

Option $x = 9$ or $x = 1$ works out $5 - 4$ instead of $4 - 5$. Option $x = 29$ or $x = -21$ forgets to take the square root of $25$. Option $x = 1$ or $x = -9$ uses $-4$ instead of $+4$.
""", Roots(*solve(1, -8, 16 - 25)), [Roots(4 + 5, 5 - 4), Roots(4 + 25, 4 - 25), Roots(-4 + 5, -4 - 5)])

q("easy", "What must be added to $x^2 + 12x$ to make it a perfect square?",
  "$36$", ["$6$", "$144$", "$24$"], "B", r"""
Add the **square of half the coefficient of $x$**:

- half of $12$ is $6$
- $6^2 = 36$

**Check:** $x^2 + 12x + 36 = (x + 6)^2$ ✓

Option $6$ forgets to square. Option $144$ squares $12$ without halving it. Option $24$ doubles $12$.
""", F(12, 2) ** 2, [F(12, 2), 12 ** 2, 2 * 12])

q("easy", "Which of these is equal to $x^2 - 14x + 49$?",
  "$(x - 7)^2$", ["$(x + 7)^2$", "$(x - 49)^2$", "$(x - 14)^2$"], "C", r"""
Half of $-14$ is $-7$, and $(-7)^2 = 49$, so this is a perfect square:

$x^2 - 14x + 49 = (x - 7)^2$

**Check:** $(x - 7)(x - 7) = x^2 - 7x - 7x + 49$ ✓

Option $(x + 7)^2$ is $x^2 + 14x + 49$. Option $(x - 49)^2$ uses the constant term without taking its square root. Option $(x - 14)^2$ uses the coefficient of $x$ without halving it.
""", X ** 2 - 14 * X + 49, [(X + 7) ** 2, (X - 49) ** 2, (X - 14) ** 2])

q("easy", "For the equation $2x^2 - 5x - 4 = 0$, find the value of $b^2 - 4ac$ in the quadratic formula.",
  "$57$", ["$-7$", "$17$", "$22$"], "D", r"""
Compare with $ax^2 + bx + c = 0$: $a = 2$, $b = -5$, $c = -4$.

$b^2 - 4ac = (-5)^2 - 4 \times 2 \times (-4)$

$= 25 + 32 = 57$

Option $-7$ is $25 - 32$, which uses $c = 4$ instead of $-4$. Option $17$ leaves out $c$: $25 - 4 \times 2$. Option $22$ doubles $-5$ instead of squaring it: $-10 + 32$.
""", (-5) ** 2 - 4 * 2 * -4, [25 - 4 * 2 * 4, 25 - 4 * 2, 2 * -5 + 32])

q("easy", "Without solving the equation, find the **sum** of the roots of $x^2 - 9x + 5 = 0$.",
  "$9$", ["$-9$", "$5$", "$-5$"], "A", r"""
An equation can be written as

$x^2 - (\text{sum of roots})x + (\text{product of roots}) = 0$

Compare with $x^2 - 9x + 5 = 0$: the sum of the roots is $9$.

Option $-9$ is the coefficient of $x$; the sum has the opposite sign. Option $5$ is the **product** of the roots. Option $-5$ is the product with its sign changed.
""", round(sum(solve(1, -9, 5)), 9), [-9, 5, -5])

q("easy", "Find the **product** of the roots of $3x^2 + 7x - 12 = 0$.",
  "$-4$", ["$4$", r"$-\frac{7}{3}$", "$-12$"], "B", r"""
Divide throughout by $3$:

$x^2 + \dfrac{7}{3}x - 4 = 0$

The product of the roots is the constant term, $-4$. (In general it is $\dfrac{c}{a} = \dfrac{-12}{3}$.)

Option $4$ changes the sign; only the **sum** of the roots has its sign changed. Option $-\frac{7}{3}$ is the sum of the roots. Option $-12$ forgets to divide by $3$.
""", F(-12, 3), [F(12, 3), F(-7, 3), -12])
is_product = math.prod(solve(3, 7, -12)); assert abs(is_product + 4) < 1e-9

q("easy", "Solve $(x + 1)^2 = 6$.",
  r"$x = -1 \pm \sqrt{6}$", [r"$x = 1 \pm \sqrt{6}$", r"$x = -1 \pm 6$", r"$x = \pm\sqrt{5}$"], "C", r"""
Take the square root of both sides:

$x + 1 = \pm\sqrt{6}$

$x = -1 \pm \sqrt{6}$

$6$ is not a perfect square, so the roots are irrational and can be left like this.

Option $x = 1 \pm \sqrt{6}$ doesn't change the sign of the $1$ when it moves to the other side. Option $x = -1 \pm 6$ forgets to take the square root of $6$. Option $x = \pm\sqrt{5}$ takes $1$ from $6$ **inside** the root.
""", Roots(*solve(1, 2, 1 - 6)), [Roots(1 + 6 ** .5, 1 - 6 ** .5), Roots(-1 + 6, -1 - 6), Roots(5 ** .5, -5 ** .5)])

s = math.sqrt(41)
q("easy", "Use the quadratic formula to solve $2x^2 - 3x - 4 = 0$.",
  r"$x = \frac{3 \pm \sqrt{41}}{4}$", [r"$x = \frac{-3 \pm \sqrt{41}}{4}$", r"$x = \frac{3 \pm \sqrt{41}}{2}$", r"$x = 3 \pm \frac{\sqrt{41}}{4}$"], "D", r"""
$x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, with $a = 2$, $b = -3$, $c = -4$

$x = \dfrac{-(-3) \pm \sqrt{(-3)^2 - 4 \times 2 \times (-4)}}{2 \times 2}$

$x = \dfrac{3 \pm \sqrt{9 + 32}}{4} = \dfrac{3 \pm \sqrt{41}}{4}$

Option $x = \frac{-3 \pm \sqrt{41}}{4}$ uses $b$ instead of $-b$. Option $x = \frac{3 \pm \sqrt{41}}{2}$ divides by $a$ instead of $2a$. Option $x = 3 \pm \frac{\sqrt{41}}{4}$ divides only the square root; the **whole** top line is divided by $2a$.
""", Roots(*solve(2, -3, -4)), [Roots((-3 + s) / 4, (-3 - s) / 4), Roots((3 + s) / 2, (3 - s) / 2), Roots(3 + s / 4, 3 - s / 4)])

# ======================= MEDIUM =======================
q("medium", "Solve $x^2 - 6x + 2 = 0$ by completing the square.",
  r"$x = 3 \pm \sqrt{7}$", [r"$x = -3 \pm \sqrt{7}$", r"$x = 3 \pm \sqrt{11}$", r"$x = 6 \pm \sqrt{34}$"], "A", r"""
Move the $2$ to the other side:

$x^2 - 6x = -2$

Half of $-6$ is $-3$, and $(-3)^2 = 9$. Add $9$ to both sides:

$x^2 - 6x + 9 = -2 + 9$

$(x - 3)^2 = 7$

$x = 3 \pm \sqrt{7}$

Option $x = -3 \pm \sqrt{7}$ doesn't change the sign of the $3$. Option $x = 3 \pm \sqrt{11}$ uses $+2$ on the right-hand side instead of $-2$. Option $x = 6 \pm \sqrt{34}$ doesn't halve the $6$.
""", Roots(*solve(1, -6, 2)), [Roots(-3 + 7 ** .5, -3 - 7 ** .5), Roots(3 + 11 ** .5, 3 - 11 ** .5), Roots(6 + 34 ** .5, 6 - 34 ** .5)])

q("medium", "What must be added to $y^2 - 9y$ to make it a perfect square?",
  r"$\frac{81}{4}$", [r"$\frac{9}{2}$", "$81$", r"$-\frac{81}{4}$"], "B", r"""
Add the square of half the coefficient of $y$:

$\left(-\dfrac{9}{2}\right)^2 = \dfrac{81}{4}$

**Check:** $y^2 - 9y + \dfrac{81}{4} = \left(y - \dfrac{9}{2}\right)^2$ ✓

Option $\frac{9}{2}$ forgets to square. Option $81$ squares $9$ without halving it. Option $-\frac{81}{4}$ keeps the minus sign, but the square of a negative number is positive.
""", F(-9, 2) ** 2, [F(9, 2), 81, -F(81, 4)])

s = F("8.718"); assert round(math.sqrt(76), 3) == float(s)
q("medium", r"Solve $3x^2 + 4x - 5 = 0$, giving the roots correct to $2$ decimal places. (Take $\sqrt{76} = 8.718$.)",
  "$x = 0.79$ or $x = -2.12$", ["$x = 2.12$ or $x = -0.79$", "$x = 2.36$ or $x = -6.36$", "$x = -2.55$ or $x = -5.45$"], "C", r"""
Use the formula with $a = 3$, $b = 4$, $c = -5$:

$x = \dfrac{-4 \pm \sqrt{4^2 - 4 \times 3 \times (-5)}}{2 \times 3} = \dfrac{-4 \pm \sqrt{76}}{6}$

$x = \dfrac{-4 + 8.718}{6} = \dfrac{4.718}{6} \approx 0.79$

or $x = \dfrac{-4 - 8.718}{6} = \dfrac{-12.718}{6} \approx -2.12$

Option $x = 2.12$ or $x = -0.79$ uses $+4$ instead of $-4$ for $-b$. Option $x = 2.36$ or $x = -6.36$ divides by $2$ instead of $6$. Option $x = -2.55$ or $x = -5.45$ divides only the $8.718$ by $6$, not the $-4$.
""", two(solve(3, 4, -5)), [two([(4 + s) / 6, (4 - s) / 6]), two([(-4 + s) / 2, (-4 - s) / 2]), two([-4 + s / 6, -4 - s / 6])])

q("medium", "Find the quadratic equation whose roots have a sum of $-3$ and a product of $-10$.",
  "$x^2 + 3x - 10 = 0$", ["$x^2 - 3x - 10 = 0$", "$x^2 + 3x + 10 = 0$", "$x^2 + 10x - 3 = 0$"], "D", r"""
Use $x^2 - (\text{sum})x + (\text{product}) = 0$:

$x^2 - (-3)x + (-10) = 0$

$x^2 + 3x - 10 = 0$

**Check:** the roots are $2$ and $-5$. Their sum is $-3$ and their product is $-10$ ✓

Option $x^2 - 3x - 10 = 0$ forgets that the formula has **minus** the sum. Option $x^2 + 3x + 10 = 0$ changes the sign of the product too. Option $x^2 + 10x - 3 = 0$ swaps the sum and the product.
""", Equation(1, 3, -10), [Equation(1, -3, -10), Equation(1, 3, 10), Equation(1, 10, -3)])

S, Pr = F(3, 4), F(-1, 2)
q("medium", r"The sum of the roots of a quadratic equation is $\frac{3}{4}$ and their product is $-\frac{1}{2}$. Which is the equation?",
  "$4x^2 - 3x - 2 = 0$", ["$4x^2 + 3x - 2 = 0$", "$4x^2 - 3x + 2 = 0$", "$4x^2 + 2x + 3 = 0$"], "A", r"""
Use $x^2 - (\text{sum})x + (\text{product}) = 0$:

$x^2 - \dfrac{3}{4}x - \dfrac{1}{2} = 0$

Multiply **every** term by $4$:

$4x^2 - 3x - 2 = 0$

Option $4x^2 + 3x - 2 = 0$ has a sum of $-\frac{3}{4}$. Option $4x^2 - 3x + 2 = 0$ has a product of $+\frac{1}{2}$. Option $4x^2 + 2x + 3 = 0$ swaps the sum and the product.
""", Equation(1, -S, Pr), [Equation(1, S, Pr), Equation(1, -S, -Pr), Equation(1, -Pr, S)])

n = next(n for n in range(2, 300, 2) if n * (n + 2) == 288)
q("medium", "The product of two consecutive positive **even** numbers is $288$. Find the larger number.",
  "$18$", ["$16$", "$17$", "$144$"], "B", r"""
Let the numbers be $x$ and $x + 2$:

$x(x + 2) = 288$

$x^2 + 2x - 288 = 0$

$(x + 18)(x - 16) = 0$

$x = 16$ (the numbers are positive), so the larger number is $16 + 2 = 18$.

**Check:** $16 \times 18 = 288$ ✓

Option $16$ is the smaller number. Option $17$ is about $\sqrt{288}$, but it is odd. Option $144$ is $288 \div 2$.
""", n + 2, [n, round(math.sqrt(288)), F(288, 2)])

k = next(k for k in range(1, 200) if k * k - 4 * 25 == 0)
q("medium", "The equation $x^2 + kx + 25 = 0$ has two equal roots, and $k$ is positive. Find $k$.",
  "$10$", ["$5$", "$100$", "$20$"], "C", r"""
For equal roots, the left-hand side must be a perfect square, so $25$ is the square of half of $k$:

$\left(\dfrac{k}{2}\right)^2 = 25$

$\dfrac{k}{2} = 5$, so $k = 10$

**Check:** $x^2 + 10x + 25 = (x + 5)^2$ ✓

(You can also use $b^2 - 4ac = 0$: $k^2 = 100$.)

Option $5$ is half of $k$. Option $100$ is $k^2$. Option $20$ is $4 \times 5$, which takes the square root of $25$ but not of the $4$ in $4ac$.
""", k, [math.isqrt(25), 4 * 25, 4 * 5])

q("medium", r"Solve $x - \dfrac{6}{x} = 5$.",
  "$x = 6$ or $x = -1$", ["$x = 3$ or $x = 2$", "$x = 1$ or $x = -6$", "$x = 11$ or $x = 5$"], "D", r"""
Multiply every term by $x$:

$x^2 - 6 = 5x$

$x^2 - 5x - 6 = 0$

$(x - 6)(x + 1) = 0$

$x = 6$ or $x = -1$

**Check:** $6 - \dfrac{6}{6} = 5$ and $-1 - \dfrac{6}{-1} = -1 + 6 = 5$ ✓

Option $x = 3$ or $x = 2$ changes the sign of the $6$, $x^2 - 5x + 6 = 0$. Option $x = 1$ or $x = -6$ solves $x^2 + 5x - 6 = 0$. Option $x = 11$ or $x = 5$ writes $x(x - 6) = 5$ and then makes each factor equal to $5$.
""", Roots(*solve(1, -5, -6)), [Roots(*solve(1, -5, 6)), Roots(*solve(1, 5, -6)), Roots(5, 5 + 6)])

w = next(w for w in range(1, 100) if w * (w + 5) == 84)
q("medium", "A rectangular garden is $5$ m longer than it is wide, and its area is $84$ m². Find the **perimeter** of the garden.",
  "$38$ m", ["$19$ m", "$7$ m", "$12$ m"], "A", r"""
Let the width be $x$ metres. The length is $(x + 5)$ m:

$x(x + 5) = 84$

$x^2 + 5x - 84 = 0$

$(x + 12)(x - 7) = 0$

A width can't be negative, so $x = 7$. The garden is $7$ m by $12$ m.

Perimeter $= 2(7 + 12) = 38$ m

Option $19$ m adds only one length and one width. Option $7$ m is the width. Option $12$ m is the length.
""", 2 * (w + w + 5), [w + w + 5, w, w + 5])

n = next(n for n in range(1, 100) if n * n + (n + 1) ** 2 == 145)
q("medium", "The sum of the squares of two consecutive positive whole numbers is $145$. Find the **smaller** number.",
  "$8$", ["$9$", "$17$", "$72$"], "B", r"""
Let the numbers be $x$ and $x + 1$:

$x^2 + (x + 1)^2 = 145$

$2x^2 + 2x + 1 = 145$

$2x^2 + 2x - 144 = 0$

$x^2 + x - 72 = 0$

$(x + 9)(x - 8) = 0$

$x = 8$ (the numbers are positive)

**Check:** $64 + 81 = 145$ ✓

Option $9$ is the larger number. Option $17$ is the sum of the two numbers. Option $72$ is their product.
""", n, [n + 1, 2 * n + 1, n * (n + 1)])

q("medium", "Find the sum of the roots of $4x^2 = 3 - 8x$.",
  "$-2$", ["$2$", r"$-\frac{3}{4}$", "$-8$"], "C", r"""
First write the equation in the form $ax^2 + bx + c = 0$:

$4x^2 + 8x - 3 = 0$

Divide throughout by $4$:

$x^2 + 2x - \dfrac{3}{4} = 0$

The sum of the roots is **minus** the coefficient of $x$, so it is $-2$.

Option $2$ doesn't change the sign, or uses $-8x$ without moving it to the left-hand side. Option $-\frac{3}{4}$ is the product of the roots. Option $-8$ forgets to divide by $4$.
""", F(round(sum(solve(4, 8, -3)), 9)), [F(8, 4), F(-3, 4), -8])

# ======================= HARD =======================
a, b = solve(1, -5, 3)
q("hard", r"$\alpha$ and $\beta$ are the roots of $x^2 - 5x + 3 = 0$. Find the value of $\alpha^2 + \beta^2$.",
  "$19$", ["$25$", "$31$", "$22$"], "D", r"""
From the equation, $\alpha + \beta = 5$ and $\alpha\beta = 3$.

$(\alpha + \beta)^2 = \alpha^2 + 2\alpha\beta + \beta^2$, so

$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$

$= 5^2 - 2 \times 3 = 19$

Option $25$ is $(\alpha + \beta)^2$, which leaves out $2\alpha\beta$. Option $31$ adds $2\alpha\beta$ instead of subtracting it. Option $22$ subtracts $\alpha\beta$ only once.
""", round(a * a + b * b, 9), [25, 25 + 6, 25 - 3])

a, b = solve(2, -9, 6)
q("hard", r"$\alpha$ and $\beta$ are the roots of $2x^2 - 9x + 6 = 0$. Find the value of $\dfrac{1}{\alpha} + \dfrac{1}{\beta}$.",
  r"$\frac{3}{2}$", [r"$\frac{2}{3}$", r"$\frac{2}{9}$", r"$-\frac{3}{2}$"], "A", r"""
$\alpha + \beta = \dfrac{9}{2}$ and $\alpha\beta = \dfrac{6}{2} = 3$

Put the fractions over a common denominator:

$\dfrac{1}{\alpha} + \dfrac{1}{\beta} = \dfrac{\alpha + \beta}{\alpha\beta} = \dfrac{9}{2} \div 3 = \dfrac{3}{2}$

Option $\frac{2}{3}$ is $\frac{\alpha\beta}{\alpha + \beta}$, which is upside down. Option $\frac{2}{9}$ is $\frac{1}{\alpha + \beta}$; fractions can't be added like that. Option $-\frac{3}{2}$ uses $-\frac{9}{2}$ as the sum of the roots.
""", 1 / a + 1 / b, [F(3) / F(9, 2), 1 / F(9, 2), F(-9, 2) / 3])

w = next(w for w in range(1, 50) if (10 + 2 * w) * (8 + 2 * w) == 168)
q("hard", "A rectangular lawn measures $10$ m by $8$ m. A path of the same width runs all the way round the outside of it. The total area of the lawn and the path is $168$ m². Find the width of the path.",
  "$2$ m", ["$4$ m", "$11$ m", "$1$ m"], "B", r"""
Let the path be $x$ metres wide. It adds $x$ at **both** ends of each side:

$(10 + 2x)(8 + 2x) = 168$

$80 + 36x + 4x^2 = 168$

$4x^2 + 36x - 88 = 0$

$x^2 + 9x - 22 = 0$

$(x + 11)(x - 2) = 0$

A width can't be negative, so $x = 2$.

**Check:** $14 \times 12 = 168$ ✓

Option $4$ m is $2x$, the total added to each side. Option $11$ m comes from the root $-11$ with its sign dropped. Option $1$ m halves the answer again; the $2x$ already counts both sides of the lawn.
""", w, [2 * w, round(-solve(1, 9, -22)[1]), F(w, 2)])

son = next(n for n in range(1, 60) if (n + 4) * (n + 28 + 4) == 480)
q("hard", "A mother is $28$ years older than her son. In $4$ years' time, the product of their ages will be $480$. How old is the mother **now**?",
  "$36$ years", ["$8$ years", "$40$ years", "$12$ years"], "C", r"""
Let the son be $x$ years old now. The mother is $(x + 28)$ years old.

In $4$ years they will be $(x + 4)$ and $(x + 32)$:

$(x + 4)(x + 32) = 480$

$x^2 + 36x + 128 = 480$

$x^2 + 36x - 352 = 0$

$(x + 44)(x - 8) = 0$

$x = 8$, because an age can't be negative. The mother is $8 + 28 = 36$ years old.

**Check:** in $4$ years, $12 \times 40 = 480$ ✓

Option $8$ years is the son's age now. Option $40$ years is the mother's age in $4$ years' time. Option $12$ years is the son's age in $4$ years' time.
""", son + 28, [son, son + 32, son + 4])

v = next(v for v in range(1, 500) if F(240, v) - F(240, v + 20) == 1)
q("hard", "A bus travels $240$ km at a steady speed. If it went $20$ km/h faster, the journey would take $1$ hour less. Find the speed of the bus.",
  "$60$ km/h", ["$80$ km/h", "$240$ km/h", "$12$ km/h"], "D", r"""
Let the speed be $x$ km/h. Time $=$ distance $\div$ speed:

$\dfrac{240}{x} - \dfrac{240}{x + 20} = 1$

Multiply every term by $x(x + 20)$:

$240(x + 20) - 240x = x(x + 20)$

$4\,800 = x^2 + 20x$

$x^2 + 20x - 4\,800 = 0$

$(x + 80)(x - 60) = 0$, so $x = 60$

**Check:** $240 \div 60 = 4$ hours and $240 \div 80 = 3$ hours ✓

Option $80$ km/h is the faster speed. Option $240$ km/h divides $240$ km by $1$ hour, but $1$ hour is only the time saved. Option $12$ km/h divides $240$ by $20$.
""", v, [v + 20, F(240, 1), F(240, 20)])

q("hard", "Find the values of $k$ for which $x^2 + kx + (k + 3) = 0$ has equal roots.",
  "$k = 6$ or $k = -2$", ["$k = 2$ or $k = -6$", "$k = 4$ or $k = 0$", "$k = 6$"], "A", r"""
For equal roots, $b^2 - 4ac = 0$. Here $a = 1$, $b = k$ and $c = k + 3$:

$k^2 - 4(k + 3) = 0$

$k^2 - 4k - 12 = 0$

$(k - 6)(k + 2) = 0$

$k = 6$ or $k = -2$

**Check:** $k = 6$ gives $x^2 + 6x + 9 = (x + 3)^2$, and $k = -2$ gives $x^2 - 2x + 1 = (x - 1)^2$ ✓

Option $k = 2$ or $k = -6$ takes the wrong signs from the factors. Option $k = 4$ or $k = 0$ leaves out the $3$: $k^2 - 4k = 0$. Option $k = 6$ leaves out the negative value, but $k$ is not a length or an age, so $-2$ is allowed.
""", Roots(*solve(1, -4, -12)), [Roots(*[-r for r in solve(1, -4, -12)]), Roots(*solve(1, -4, 0)), formula("k", lambda v: F(6))])
for k in (6, -2): assert k * k - 4 * (k + 3) == 0

c = 11 - 2 * 3 ** 2
assert all(2 * x * x - 12 * x + 11 == 2 * (x - 3) ** 2 + c for x in range(-5, 6))
q("hard", "$2x^2 - 12x + 11$ can be written in the form $2(x - 3)^2 + c$. Find $c$.",
  "$-7$", ["$2$", "$29$", "$20$"], "B", r"""
Expand the given form:

$2(x - 3)^2 + c = 2(x^2 - 6x + 9) + c = 2x^2 - 12x + 18 + c$

Compare the constant terms:

$18 + c = 11$, so $c = -7$

Option $2$ is $11 - 9$; the $9$ is inside the bracket, so it must be multiplied by $2$. Option $29$ is $11 + 18$. Option $20$ is $11 + 9$.
""", c, [11 - 9, 11 + 18, 11 + 9])

paper.write(sys.argv[1])
