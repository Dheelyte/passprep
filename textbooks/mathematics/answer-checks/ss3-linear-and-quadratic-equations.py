r"""SS3 Linear and quadratic equations questions (New General Mathematics SS3, Chapter 3).

Original questions that follow the chapter: quadratic equations, word problems, and one linear with one
quadratic equation, by algebra and by graph.
None copy the book's examples or exercises, and none repeat the SS1 and SS2 questions.

Checks: see mcq.py.
Usage: python3 ss3-linear-and-quadratic-equations.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt
from mcq import Paper, Roots, Equation, formula

paper = Paper("Mathematics", "Algebra")
q = paper.q
QU, LI, SI = "Quadratic equations", "Linear equations", "Simultaneous equations"
W = range(-200, 201)  # whole numbers to search
def only(xs):
    xs = list(xs); assert len(xs) == 1, xs
    return xs[0]
def line(v): return formula("x", lambda _: F(v))

# ======================= EASY =======================
q("easy", QU, "Solve $5x^2 = 45x$.",
  "$x = 0$ or $x = 9$", ["$x = 0$ or $x = -9$", "$x = 5$ or $x = 9$", "$x = 9$ or $x = -9$"], "A", r"""
Bring every term to one side and factorise:

$5x^2 - 45x = 0$

$5x(x - 9) = 0$

So $x = 0$ or $x = 9$. (Never divide both sides by $x$, because that loses the root $x = 0$.)

Option $x = 0$ or $x = -9$ has the wrong sign for the second root. Option $x = 5$ or $x = 9$ uses the $5$ outside the bracket as a root. Option $x = 9$ or $x = -9$ treats the equation as $x^2 = 81$.
""", Roots(*[x for x in W if 5 * x * x == 45 * x]), [Roots(0, -9), Roots(5, 9), Roots(9, -9)])

q("easy", QU, "Solve $49 - 16x^2 = 0$.",
  r"$x = \frac{7}{4}$ or $x = -\frac{7}{4}$", [r"$x = \frac{7}{16}$ or $x = -\frac{7}{16}$", r"$x = \frac{49}{16}$ or $x = -\frac{49}{16}$", r"$x = \frac{4}{7}$ or $x = -\frac{4}{7}$"], "B", r"""
$49 - 16x^2$ is a difference of two squares, $7^2 - (4x)^2$:

$(7 - 4x)(7 + 4x) = 0$

$4x = 7$ or $4x = -7$

$x = \frac{7}{4}$ or $x = -\frac{7}{4}$

Option $x = \frac{7}{16}$ or $x = -\frac{7}{16}$ doesn't take the square root of $16$. Option $x = \frac{49}{16}$ or $x = -\frac{49}{16}$ takes no square root at all. Option $x = \frac{4}{7}$ or $x = -\frac{4}{7}$ is upside down.
""", Roots(*[x for x in (F(n, 16) for n in W) if 49 - 16 * x * x == 0]), [Roots(F(7, 16), F(-7, 16)), Roots(F(49, 16), F(-49, 16)), Roots(F(4, 7), F(-4, 7))])

q("easy", LI, "A rope $96$ m long is cut into two pieces. One piece is $3$ times as long as the other. Find the length of the **longer** piece.",
  "$72$ m", ["$24$ m", "$32$ m", "$64$ m"], "C", r"""
Let the shorter piece be $x$ m. Then the longer piece is $3x$ m.

$x + 3x = 96$

$4x = 96$, so $x = 24$

Longer piece: $3 \times 24 = 72$ m

Option $24$ m is the shorter piece. Option $32$ m divides $96$ by $3$ instead of $4$. Option $64$ m is $96 - 32$, from the same mistake.
""", only(3 * x for x in W if x + 3 * x == 96), [24, F(96, 3), 96 - F(96, 3)])

r1, r2 = [x for x in W if x * x - 2 * x - 8 == 0]
q("easy", QU, "The graph of $y = x^2 - 2x - 8$ cuts the $x$-axis at $x = -2$ and $x = 4$. What is the equation of its line of symmetry?",
  "$x = 1$", ["$x = 3$", "$x = 2$", "$x = -1$"], "D", r"""
The line of symmetry is half-way between the two points where the graph cuts the $x$-axis:

$x = \dfrac{-2 + 4}{2} = 1$

Option $x = 3$ is half of the distance between the points, $\frac{6}{2}$. Option $x = 2$ forgets to divide by $2$. Option $x = -1$ has the wrong sign.
""", line(F(r1 + r2, 2)), [line(F(r2 - r1, 2)), line(r1 + r2), line(-1)])

q("easy", SI, "The graphs of $y = x^2$ and $y = x + 6$ are drawn on the same axes. Which equation is satisfied by the $x$-coordinates of the points where they meet?",
  "$x^2 - x - 6 = 0$", ["$x^2 + x + 6 = 0$", "$x^2 + x - 6 = 0$", "$x^2 - x + 6 = 0$"], "A", r"""
Where the graphs meet, the two values of $y$ are equal:

$x^2 = x + 6$

$x^2 - x - 6 = 0$

Option $x^2 + x + 6 = 0$ moves both terms across without changing their signs. Option $x^2 + x - 6 = 0$ doesn't change the sign of $x$. Option $x^2 - x + 6 = 0$ doesn't change the sign of $6$.
""", Equation(1, -1, -6), [Equation(1, 1, 6), Equation(1, 1, -6), Equation(1, -1, 6)])
assert [x for x in W if x * x == x + 6] == [x for x in W if x * x - x - 6 == 0] == [-2, 3]

q("easy", LI, "A mother is $26$ years older than her daughter. The sum of their ages is $54$ years. How old is the daughter?",
  "$14$ years", ["$40$ years", "$27$ years", "$28$ years"], "B", r"""
Let the daughter be $x$ years old. Then the mother is $x + 26$.

$x + x + 26 = 54$

$2x = 28$, so $x = 14$

Option $40$ years is the mother's age. Option $27$ years is half of $54$, as if the ages were equal. Option $28$ years is the value of $2x$.
""", only(x for x in W if x + x + 26 == 54), [40, 27, 54 - 26])

q("easy", QU, "When $3$ times a number, $x$, is subtracted from the square of the number, the result is $10$. Which equation shows this?",
  "$x^2 - 3x - 10 = 0$", ["$x^2 - 3x + 10 = 0$", "$x^2 + 3x - 10 = 0$", "$3x^2 - x - 10 = 0$"], "C", r"""
The square of the number is $x^2$. Subtract $3x$ from it:

$x^2 - 3x = 10$

$x^2 - 3x - 10 = 0$

Option $x^2 - 3x + 10 = 0$ moves $10$ across without changing its sign. Option $x^2 + 3x - 10 = 0$ adds $3x$. Option $3x^2 - x - 10 = 0$ subtracts the number from $3$ times its square.
""", Equation(1, -3, -10), [Equation(1, -3, 10), Equation(1, 3, -10), Equation(3, -1, -10)])

pts = {"$(2, 5)$": (2, 5), "$(0, 1)$": (0, 1), "$(3, 8)$": (3, 8), "$(3, 10)$": (3, 10)}
q("easy", SI, "Which point lies on **both** the curve $y = x^2 + 1$ and the line $y = 3x - 1$?",
  "$(2, 5)$", ["$(0, 1)$", "$(3, 8)$", "$(3, 10)$"], "D", r"""
Put $x = 2$ into both equations:

- curve: $y = 2^2 + 1 = 5$
- line: $y = 3 \times 2 - 1 = 5$

Both give $5$, so $(2, 5)$ is on both graphs.

Option $(0, 1)$ is on the curve only; the line gives $-1$. Option $(3, 8)$ is on the line only; the curve gives $10$. Option $(3, 10)$ is on the curve only; the line gives $8$.
""", only(s for s, (x, y) in pts.items() if y == x * x + 1 and y == 3 * x - 1), ["$(0, 1)$", "$(3, 8)$", "$(3, 10)$"])

# ======================= MEDIUM =======================
q("medium", QU, "Solve $6x^2 + x - 2 = 0$.",
  r"$x = \frac{1}{2}$ or $x = -\frac{2}{3}$", [r"$x = -\frac{1}{2}$ or $x = \frac{2}{3}$", r"$x = 2$ or $x = -\frac{3}{2}$", r"$x = \frac{1}{3}$ or $x = -1$"], "A", r"""
Find two numbers that multiply to $6 \times (-2) = -12$ and add up to $1$: they are $4$ and $-3$.

$6x^2 + 4x - 3x - 2 = 0$

$2x(3x + 2) - 1(3x + 2) = 0$

$(2x - 1)(3x + 2) = 0$

$x = \frac{1}{2}$ or $x = -\frac{2}{3}$

Option $x = -\frac{1}{2}$ or $x = \frac{2}{3}$ has the wrong signs. Option $x = 2$ or $x = -\frac{3}{2}$ has both fractions upside down. Option $x = \frac{1}{3}$ or $x = -1$ comes from $(3x - 1)(2x + 2)$, which gives $4x$ in the middle, not $x$.
""", Roots(*[x for x in (F(n, 6) for n in W) if 6 * x * x + x - 2 == 0]), [Roots(F(-1, 2), F(2, 3)), Roots(2, F(-3, 2)), Roots(F(1, 3), -1)])

def quad(a, b, c, den=None): return [round((-b + s * sqrt(b * b - 4 * a * c)) / (den or 2 * a), 2) for s in (1, -1)]
q("medium", QU, r"Solve $2x^2 - 6x + 3 = 0$, giving the roots correct to $2$ decimal places. (Take $\sqrt{12} = 3.464$.)",
  "$x = 2.37$ or $x = 0.63$", ["$x = 4.73$ or $x = 1.27$", "$x = -0.63$ or $x = -2.37$", "$x = 3.44$ or $x = -0.44$"], "B", r"""
Use $x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ with $a = 2$, $b = -6$, $c = 3$:

$b^2 - 4ac = 36 - 24 = 12$

$x = \dfrac{6 \pm 3.464}{4}$

$x = \dfrac{9.464}{4} = 2.37$ or $x = \dfrac{2.536}{4} = 0.63$

Option $x = 4.73$ or $x = 1.27$ divides by $2$ instead of $2a = 4$. Option $x = -0.63$ or $x = -2.37$ uses $b$ instead of $-b$. Option $x = 3.44$ or $x = -0.44$ uses $36 + 24 = 60$ under the root.
""", Roots(*quad(2, -6, 3)), [Roots(*quad(2, -6, 3, 2)), Roots(*quad(2, 6, 3)), Roots(*quad(2, -6, -3))])

q("medium", QU, "Solve $x^2 = 4(x + 1)$, leaving the roots in surd form.",
  r"$x = 2 \pm 2\sqrt{2}$", [r"$x = -2 \pm 2\sqrt{2}$", r"$x = 2 \pm \sqrt{2}$", r"$x = 4 \pm 4\sqrt{2}$"], "C", r"""
$x^2 - 4x - 4 = 0$

Complete the square:

$(x - 2)^2 = 4 + 4 = 8$

$x - 2 = \pm\sqrt{8} = \pm 2\sqrt{2}$

$x = 2 \pm 2\sqrt{2}$

Option $x = -2 \pm 2\sqrt{2}$ has the wrong sign for the $2$. Option $x = 2 \pm \sqrt{2}$ simplifies $\sqrt{8}$ wrongly. Option $x = 4 \pm 4\sqrt{2}$ uses the formula but forgets to divide by $2$.
""", Roots(2 + sqrt(8), 2 - sqrt(8)), [Roots(-2 + sqrt(8), -2 - sqrt(8)), Roots(2 + sqrt(2), 2 - sqrt(2)), Roots(4 + sqrt(32), 4 - sqrt(32))])
assert all(abs(x * x - 4 * (x + 1)) < 1e-9 for x in (2 + sqrt(8), 2 - sqrt(8)))

q("medium", LI, "A farmer has only goats and hens. The animals have $38$ heads and $112$ legs altogether. How many goats are there?",
  "$18$", ["$20$", "$28$", "$37$"], "D", r"""
Let there be $g$ goats. Then there are $38 - g$ hens. A goat has $4$ legs and a hen has $2$:

$4g + 2(38 - g) = 112$

$4g + 76 - 2g = 112$

$2g = 36$, so $g = 18$

Option $20$ is the number of hens. Option $28$ divides $112$ by $4$, as if every animal were a goat. Option $37$ is $(112 - 38) \div 2$: it takes away $1$ leg for each head instead of $2$.
""", only(g for g in range(39) if 4 * g + 2 * (38 - g) == 112), [20, F(112, 4), F(112 - 38, 2)])

side = only(2 * x + 3 for x in range(1, 40) for y in range(1, 40) if 2 * x + 3 == x + y == 3 * y - 11)
q("medium", SI, "The sides of an equilateral triangle are $(2x + 3)$ cm, $(x + y)$ cm and $(3y - 11)$ cm long. Find the **perimeter** of the triangle.",
  "$39$ cm", ["$13$ cm", "$26$ cm", "$52$ cm"], "A", r"""
All three sides are equal.

- $2x + 3 = x + y$ gives $y = x + 3$
- $2x + 3 = 3y - 11$ gives $2x + 3 = 3(x + 3) - 11 = 3x - 2$, so $x = 5$ and $y = 8$

Each side is $2 \times 5 + 3 = 13$ cm. (Check: $5 + 8 = 13$ and $3 \times 8 - 11 = 13$ ✓)

Perimeter: $3 \times 13 = 39$ cm

Option $13$ cm is one side. Option $26$ cm adds only two sides. Option $52$ cm multiplies by $4$, as for a square.
""", 3 * side, [side, 2 * side, 4 * side])

x = only(x for x in range(1, 200) if x**2 + (x + 7) ** 2 == (x + 8) ** 2)
q("medium", QU, "The sides of a right-angled triangle are $x$ cm, $(x + 7)$ cm and $(x + 8)$ cm long. Find the length of the **hypotenuse**.",
  "$13$ cm", ["$5$ cm", "$12$ cm", "$11$ cm"], "B", r"""
The hypotenuse is the longest side, $x + 8$. By Pythagoras' theorem:

$x^2 + (x + 7)^2 = (x + 8)^2$

$x^2 + x^2 + 14x + 49 = x^2 + 16x + 64$

$x^2 - 2x - 15 = 0$

$(x - 5)(x + 3) = 0$, so $x = 5$ (a length can't be negative)

Hypotenuse: $5 + 8 = 13$ cm

Option $5$ cm is $x$, the shortest side. Option $12$ cm is $x + 7$. Option $11$ cm uses $x = 3$, which has the wrong sign.
""", x + 8, [x, x + 7, 3 + 8])

q("medium", QU, "Two taps are opened together and fill a tank in $6$ hours. Alone, the slower tap takes $5$ hours longer than the faster one to fill the tank. How long does the **faster** tap take alone?",
  "$10$ hours", ["$15$ hours", "$3$ hours", "$12$ hours"], "C", r"""
Let the faster tap take $x$ hours. In $1$ hour the taps fill $\dfrac{1}{x}$ and $\dfrac{1}{x + 5}$ of the tank:

$\dfrac{1}{x} + \dfrac{1}{x + 5} = \dfrac{1}{6}$

$6(x + 5) + 6x = x(x + 5)$

$x^2 - 7x - 30 = 0$

$(x - 10)(x + 3) = 0$, so $x = 10$

**Check:** $\frac{1}{10} + \frac{1}{15} = \frac{1}{6}$ ✓

Option $15$ hours is the slower tap. Option $3$ hours comes from the root $-3$, and one tap can't be faster than both together. Option $12$ hours doubles $6$, as if the taps were equally fast.
""", only(x for x in range(1, 200) if F(1, x) + F(1, x + 5) == F(1, 6)), [15, 3, 12])

def points(f): return " and ".join(f"$({x}, {y})$" for x, y in sorted(((x, y) for x in range(-50, 51) for y in range(-50, 51) if f(x, y)), reverse=True))
q("medium", SI, "Solve the simultaneous equations $x - y = 3$ and $xy + y = 12$. Give the solutions as points $(x, y)$.",
  "$(5, 2)$ and $(-3, -6)$", ["$(2, 5)$ and $(-6, -3)$", "$(-5, -2)$ and $(3, 6)$", "$(5, 2)$ and $(9, 6)$"], "D", r"""
From the first equation, $x = y + 3$. Substitute into the second:

$y(y + 3) + y = 12$

$y^2 + 4y - 12 = 0$

$(y - 2)(y + 6) = 0$, so $y = 2$ or $y = -6$

- $y = 2$ gives $x = 5$
- $y = -6$ gives $x = -3$

Solutions: $(5, 2)$ and $(-3, -6)$

Option $(2, 5)$ and $(-6, -3)$ has $x$ and $y$ the wrong way round. Option $(-5, -2)$ and $(3, 6)$ has all the signs changed. Option $(5, 2)$ and $(9, 6)$ uses $y = 6$ instead of $y = -6$.
""", points(lambda x, y: x - y == 3 and x * y + y == 12), ["$(2, 5)$ and $(-6, -3)$", "$(-5, -2)$ and $(3, 6)$", "$(5, 2)$ and $(9, 6)$"])

disc = (1 - 2) ** 2 - 4 * 1 * (-3 + 5)
q("medium", SI, "At how many points does the line $y = 2x - 5$ meet the curve $y = x^2 + x - 3$?",
  "$0$", ["$1$", "$2$", "$3$"], "A", r"""
Where they meet, $x^2 + x - 3 = 2x - 5$:

$x^2 - x + 2 = 0$

$b^2 - 4ac = 1 - 8 = -7$

This is negative, so the equation has no real roots, and the graphs don't meet.

Option $1$ would need $b^2 - 4ac = 0$ (the line touches the curve). Option $2$ would need $b^2 - 4ac$ to be positive. Option $3$ is impossible, because a quadratic equation has at most two roots.
""", 0 if disc < 0 else 1 if disc == 0 else 2, [1, 2, 3])

n = max(x for x in (F(a, b) for a in range(1, 20) for b in range(1, 20)) if x + 1 / x == F(13, 6))
q("medium", QU, r"The sum of a number and its reciprocal is $\frac{13}{6}$. If the number is greater than $1$, find the number.",
  r"$\frac{3}{2}$", [r"$\frac{2}{3}$", r"$\frac{13}{12}$", r"$\frac{5}{6}$"], "B", r"""
Let the number be $x$. Its reciprocal is $\dfrac{1}{x}$:

$x + \dfrac{1}{x} = \dfrac{13}{6}$

Multiply every term by $6x$:

$6x^2 - 13x + 6 = 0$

$(2x - 3)(3x - 2) = 0$

$x = \frac{3}{2}$ or $x = \frac{2}{3}$

The number is greater than $1$, so it is $\frac{3}{2}$.

Option $\frac{2}{3}$ is the reciprocal, which is less than $1$. Option $\frac{13}{12}$ is half of $\frac{13}{6}$. Option $\frac{5}{6}$ is the difference between the number and its reciprocal.
""", n, [1 / n, F(13, 12), n - 1 / n])

q("medium", QU, "In the relation $y = px^2 + 3x - 1$, $p$ is a constant. If $y = 5$ when $x = -2$, find $p$.",
  "$3$", ["$0$", "$-3$", "$6$"], "C", r"""
Put $x = -2$ and $y = 5$:

$5 = p(-2)^2 + 3(-2) - 1$

$5 = 4p - 7$

$4p = 12$, so $p = 3$

Option $0$ uses $+6$ instead of $-6$. Option $-3$ uses $-4$ for $(-2)^2$; the square of a negative number is positive. Option $6$ uses $2$ for $(-2)^2$.
""", only(p for p in W if p * 4 - 6 - 1 == 5), [F(5 - 6 + 1, 4), F(12, -4), F(12, 2)])

# ======================= HARD =======================
q("hard", QU, "In a two-digit number, the units digit is $2$ more than the tens digit. The number is $3$ times the product of its digits. Find the number.",
  "$24$", ["$42$", "$8$", "$4$"], "D", r"""
Let the units digit be $u$. Then the tens digit is $u - 2$.

- the number: $10(u - 2) + u = 11u - 20$
- the product of the digits: $u(u - 2)$

$11u - 20 = 3u(u - 2)$

$3u^2 - 17u + 20 = 0$

$(u - 4)(3u - 5) = 0$

A digit is a whole number, so $u = 4$. The number is $24$.

**Check:** $3 \times 2 \times 4 = 24$ ✓

Option $42$ has the digits reversed. Option $8$ is the product of the digits. Option $4$ is only the units digit.
""", only(n for n in range(10, 100) if n % 10 == n // 10 + 2 and n == 3 * (n // 10) * (n % 10)), [42, 2 * 4, 4])

q("hard", QU, "Equal squares are cut from the four corners of a rectangular sheet of card that measures $20$ cm by $16$ cm. The sides are then folded up to make an open box. The base of the box has an area of $140$ cm². Find the side of each square.",
  "$3$ cm", ["$15$ cm", "$6$ cm", "$9$ cm"], "A", r"""
Let the side of each square be $x$ cm. A square is cut from **both** ends of each side, so the base measures $(20 - 2x)$ cm by $(16 - 2x)$ cm:

$(20 - 2x)(16 - 2x) = 140$

$4x^2 - 72x + 180 = 0$

$x^2 - 18x + 45 = 0$

$(x - 3)(x - 15) = 0$

$x = 15$ is impossible, because the card is only $16$ cm wide. So $x = 3$.

Option $15$ cm is the root that must be rejected. Option $6$ cm takes $x$ off each side only once: $(20 - x)(16 - x) = 140$. Option $9$ cm is half of $18$, the mean of the two roots.
""", only(x for x in range(1, 8) if (20 - 2 * x) * (16 - 2 * x) == 140), [15, only(x for x in range(1, 16) if (20 - x) * (16 - x) == 140), F(3 + 15, 2)])

x, y = only((x, y) for x in range(1, 50) for y in range(-50, 50) if 2 * x - y == 1 and x * x + x * y == 24)
q("hard", SI, "$x$ and $y$ satisfy $2x - y = 1$ and $x^2 + xy = 24$. If $x$ is positive, find the value of $x + y$.",
  "$8$", ["$3$", "$5$", "$15$"], "B", r"""
From the first equation, $y = 2x - 1$. Substitute into the second:

$x^2 + x(2x - 1) = 24$

$3x^2 - x - 24 = 0$

$(x - 3)(3x + 8) = 0$

$x$ is positive, so $x = 3$ and $y = 5$.

$x + y = 8$

(Quick check: $x^2 + xy = x(x + y) = 3 \times 8 = 24$ ✓)

Option $3$ is only $x$. Option $5$ is only $y$. Option $15$ is $xy$.
""", x + y, [x, y, x * y])

meet = [x for x in range(-50, 51) if x * x - 3 * x - 2 == 2 * x - 6]
def spot(x, y): return "$(" + ", ".join(str(v) if v.denominator == 1 else ("-" if v < 0 else "") + rf"\frac{{{abs(v).numerator}}}{{{v.denominator}}}" for v in (x, y)) + ")$"
q("hard", SI, "The line $y = 2x - 6$ cuts the curve $y = x^2 - 3x - 2$ at two points. Find the **mid-point** of the line joining them.",
  r"$(\frac{5}{2}, -1)$", ["$(5, -2)$", r"$(\frac{3}{2}, -3)$", r"$(\frac{5}{2}, -\frac{13}{4})$"], "C", r"""
Where the graphs meet, the two values of $y$ are equal:

$x^2 - 3x - 2 = 2x - 6$

$x^2 - 5x + 4 = 0$

$(x - 1)(x - 4) = 0$, so $x = 1$ or $x = 4$

From $y = 2x - 6$, the points are $(1, -4)$ and $(4, 2)$.

Mid-point: $\left(\dfrac{1 + 4}{2}, \dfrac{-4 + 2}{2}\right) = \left(\dfrac{5}{2}, -1\right)$

Option $(5, -2)$ forgets to divide by $2$. Option $(\frac{3}{2}, -3)$ subtracts the coordinates instead of adding them. Option $(\frac{5}{2}, -\frac{13}{4})$ puts $x = \frac{5}{2}$ into the equation of the **curve**, but the mid-point is on the line.
""", spot(F(sum(meet), 2), F(sum(2 * x - 6 for x in meet), 2)), [spot(F(5), F(-2)), spot(F(4 - 1, 2), F(-4 - 2, 2)), spot(F(5, 2), F(5, 2) ** 2 - 3 * F(5, 2) - 2)])

q("hard", LI, "A trader bought $40$ shirts, all at the same price. The trader sold $30$ of them at a profit of ₦500 each and the other $10$ at a loss of ₦200 each, and received ₦133,000 altogether. What did each shirt cost the trader?",
  "₦3,000", ["₦3,325", "₦2,900", "₦2,950"], "D", r"""
Let each shirt cost ₦$x$.

$30(x + 500) + 10(x - 200) = 133\,000$

$30x + 15\,000 + 10x - 2\,000 = 133\,000$

$40x = 120\,000$, so $x = 3\,000$

Option ₦3,325 is $133\,000 \div 40$, the average **selling** price. Option ₦2,900 adds the loss instead of subtracting it. Option ₦2,950 leaves the loss out.
""", only(x for x in range(1, 9000) if 30 * (x + 500) + 10 * (x - 200) == 133000), [F(133000, 40), F(133000 - 15000 - 2000, 40), F(133000 - 15000, 40)])

q("hard", QU, "One root of the equation $x^2 - 12x + k = 0$ is twice the other. Find $k$.",
  "$32$", ["$36$", "$8$", "$24$"], "A", r"""
Let the roots be $r$ and $2r$.

- The sum of the roots is $12$: $3r = 12$, so $r = 4$
- The roots are $4$ and $8$

The product of the roots is $k$: $k = 4 \times 8 = 32$

Option $36$ makes the two roots **equal** ($6$ and $6$). Option $8$ is the larger root. Option $24$ is $2 \times 12$.
""", only(k for k in range(1, 100) for a in range(1, 12) if a * a - 12 * a + k == 0 and 4 * a * a - 24 * a + k == 0), [36, 8, 24])

q("hard", SI, "The sum of the squares of two positive numbers is $74$, and their product is $35$. Find the sum of the two numbers.",
  "$12$", ["$2$", "$144$", "$109$"], "B", r"""
Use $(x + y)^2 = x^2 + y^2 + 2xy$:

$(x + y)^2 = 74 + 2 \times 35 = 144$

$x + y = 12$

(The numbers are $5$ and $7$.)

Option $2$ is the **difference** of the numbers: $(x - y)^2 = 74 - 70 = 4$. Option $144$ forgets to take the square root. Option $109$ adds $74$ and $35$.
""", {x + y for x in range(1, 40) for y in range(1, 40) if x * x + y * y == 74 and x * y == 35}.pop(), [2, 144, 74 + 35])

paper.write(sys.argv[1])
