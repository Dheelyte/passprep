r"""SS2 Simultaneous linear and quadratic equations questions (New General Mathematics SS2, Chapter 7).

Original questions that follow the chapter: harder linear pairs (fractions, reciprocals, indices),
one linear and one quadratic equation solved by substitution or by factors, word problems, and
graphical methods. Graphs are described by their equations, because the app shows no diagrams.
None copy the book's examples or exercises, and none repeat the SS1 questions.

Checks: see mcq.py. sols() finds every solution of a pair of equations by searching fractions.
Usage: python3 ss2-linear-and-quadratic-simultaneous.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Pair, Equation, formula

paper = Paper("Mathematics", "Algebra")
SIM, GRAPH = "Simultaneous equations", "Graphs of linear and quadratic functions"
q = paper.q
GRID = sorted({F(n, d) for d in (1, 2, 3) for n in range(-20 * d, 20 * d + 1)})

def sols(line, other):
    """All (x, y) in GRID with y = line(x) and other(x, y) = 0, largest x first."""
    return [(x, line(x)) for x in reversed(GRID) if other(x, line(x)) == 0]

def tex(v):
    v = F(v)
    return str(v) if v.denominator == 1 else ("-" if v < 0 else "") + rf"\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"

def pts(ps): return " and ".join(f"$({tex(x)}, {tex(y)})$" for x, y in ps)
def swap(ps): return [(y, x) for x, y in ps]

# ======================= EASY =======================
s = sols(lambda x: 7 - x, lambda x, y: x * y - 10)
q("easy", SIM, "$x + y = 7$ and $xy = 10$, and $x$ is greater than $y$. Find $x$.",
  "$5$", ["$2$", "$3$", "$7$"], "A", r"""
From the first equation, $y = 7 - x$. Substitute into the second:

$x(7 - x) = 10$

$x^2 - 7x + 10 = 0$

$(x - 5)(x - 2) = 0$, so $x = 5$ or $x = 2$

If $x = 5$ then $y = 2$, and $x$ is the greater ✓

Option $2$ is the value of $y$. Option $3$ is $x - y$. Option $7$ is $x + y$.
""", max(x for x, y in s), [2, 5 - 2, 5 + 2])

q("easy", SIM, "To solve $y = x + 3$ and $x^2 + y^2 = 29$, substitute for $y$ in the second equation. Which equation do you get?",
  "$2x^2 + 6x - 20 = 0$", ["$2x^2 - 20 = 0$", "$2x^2 + 3x - 20 = 0$", "$2x^2 + 6x - 29 = 0$"], "B", r"""
Put $x + 3$ in place of $y$:

$x^2 + (x + 3)^2 = 29$

$x^2 + x^2 + 6x + 9 = 29$

$2x^2 + 6x - 20 = 0$

Option $2x^2 - 20 = 0$ uses $x^2 + 9$ for $(x + 3)^2$, which loses the middle term. Option $2x^2 + 3x - 20 = 0$ uses $3x$ for the middle term instead of $2 \times 3x$. Option $2x^2 + 6x - 29 = 0$ loses the $9$.
""", Equation(2, 6, 9 - 29), [Equation(2, 0, 9 - 29), Equation(2, 3, 9 - 29), Equation(2, 6, -29)])

q("easy", SIM, "If $x^2 - y^2 = 21$ and $x - y = 3$, find $x + y$.",
  "$7$", ["$18$", "$63$", "$24$"], "C", r"""
Factorise the difference of two squares:

$x^2 - y^2 = (x - y)(x + y)$

$21 = 3(x + y)$

$x + y = 7$

Option $18$ subtracts $3$ from $21$. Option $63$ multiplies $21$ by $3$. Option $24$ adds $3$ to $21$.
""", F(21, 3), [21 - 3, 21 * 3, 21 + 3])

q("easy", SIM, "$x = 3$ is one solution of the simultaneous equations $y = x^2 - 1$ and $y = x + 5$. What is the value of $y$ at this solution?",
  "$8$", ["$5$", "$9$", "$15$"], "D", r"""
Put $x = 3$ into the linear equation, which is the easier one:

$y = 3 + 5 = 8$

**Check in the other equation:** $3^2 - 1 = 9 - 1 = 8$ ✓

Option $5$ uses $3 \times 2 - 1$, but $3^2$ is $3 \times 3$. Option $9$ is $3^2$ without the $-1$. Option $15$ multiplies $3$ by $5$ instead of adding.
""", 3 + 5, [3 * 2 - 1, 9, 3 * 5])
assert 3 ** 2 - 1 == 3 + 5

n = len([x for x in GRID if x * x == 4])
q("easy", GRAPH, "The graphs of $y = x^2$ and $y = 4$ are drawn on the same axes. At how many points do they meet?",
  "$2$", ["$1$", "$0$", "$4$"], "A", r"""
At the points where they meet, both equations are true:

$x^2 = 4$, so $x = 2$ or $x = -2$

They meet at two points, $(2, 4)$ and $(-2, 4)$.

Option $1$ leaves out the negative value of $x$. Option $0$ would be right for a line below the curve, such as $y = -4$. Option $4$ is the value of $y$, not the number of points.
""", n, [1, 0, 4])

x, y = 1 / F(5 + 1, 2), 1 / F(5 - 1, 2)
q("easy", SIM, r"Solve $\dfrac{1}{x} + \dfrac{1}{y} = 5$ and $\dfrac{1}{x} - \dfrac{1}{y} = 1$.",
  r"$x = \frac{1}{3}, y = \frac{1}{2}$", ["$x = 3, y = 2$", r"$x = \frac{1}{2}, y = \frac{1}{3}$", r"$x = \frac{1}{3}, y = \frac{1}{4}$"], "B", r"""
Take $\dfrac{1}{x}$ and $\dfrac{1}{y}$ as the unknowns. Add the equations:

$\dfrac{2}{x} = 6$, so $\dfrac{1}{x} = 3$ and $x = \dfrac{1}{3}$

From the first equation, $\dfrac{1}{y} = 5 - 3 = 2$, so $y = \dfrac{1}{2}$

Option $x = 3, y = 2$ gives the values of $\frac{1}{x}$ and $\frac{1}{y}$; turn them upside down. Option $x = \frac{1}{2}, y = \frac{1}{3}$ has the values the wrong way round. Option $x = \frac{1}{3}, y = \frac{1}{4}$ uses $\frac{1}{y} = 3 + 1$ from the second equation, but $\frac{1}{y} = 3 - 1$.
""", Pair((x, y)), [Pair((1 / x, 1 / y)), Pair((y, x)), Pair((x, 1 / F(3 + 1)))])

q("easy", GRAPH, "The graph of $y = x^2 + 2x - 3$ has been drawn. Which line should be drawn on the same axes to solve $x^2 + 2x - 3 = 5$?",
  "$y = 5$", ["$x = 5$", "$y = -3$", "$y = 8$"], "C", r"""
The left-hand side of the equation is already $y$. So the equation says $y = 5$.

Draw the line $y = 5$ and read off the values of $x$ where it cuts the curve.

Option $x = 5$ is a vertical line; it would give the value of $y$ when $x$ is $5$. Option $y = -3$ solves $x^2 + 2x - 3 = -3$. Option $y = 8$ adds the $3$ to the $5$, but the $-3$ is already part of the curve.
""", formula("y", lambda v: F(5)), [formula("x", lambda v: F(5)), formula("y", lambda v: F(-3)), formula("y", lambda v: F(8))])

s = [(a, b) for a in range(1, 30) for b in range(1, a) if a - b == 3 and a * a + b * b == 29]
q("easy", SIM, "Two positive whole numbers have a difference of $3$, and the sum of their squares is $29$. Find the larger number.",
  "$5$", ["$2$", "$7$", "$26$"], "D", r"""
Let the numbers be $x$ and $y$, with $x = y + 3$:

$(y + 3)^2 + y^2 = 29$

$2y^2 + 6y - 20 = 0$, so $y^2 + 3y - 10 = 0$

$(y + 5)(y - 2) = 0$

$y = 2$ (the numbers are positive), so $x = 5$.

**Check:** $5^2 + 2^2 = 25 + 4 = 29$ ✓

Option $2$ is the smaller number. Option $7$ is the sum of the two numbers. Option $26$ is $29 - 3$.
""", s[0][0], [s[0][1], sum(s[0]), 29 - 3])

# ======================= MEDIUM =======================
s = sols(lambda x: x + 1, lambda x, y: x * x + y * y - 25)
q("medium", SIM, "Solve the simultaneous equations $y = x + 1$ and $x^2 + y^2 = 25$. Give the solutions as points $(x, y)$.",
  "$(3, 4)$ and $(-4, -3)$", ["$(4, 3)$ and $(-3, -4)$", "$(3, 4)$ and $(-4, 3)$", "$(3, 4)$ only"], "A", r"""
Substitute $x + 1$ for $y$:

$x^2 + (x + 1)^2 = 25$

$2x^2 + 2x - 24 = 0$, so $x^2 + x - 12 = 0$

$(x - 3)(x + 4) = 0$

- $x = 3$ gives $y = 4$
- $x = -4$ gives $y = -3$

Option $(4, 3)$ and $(-3, -4)$ has $x$ and $y$ the wrong way round. Option $(3, 4)$ and $(-4, 3)$ loses the minus sign: $-4 + 1 = -3$. Option $(3, 4)$ only leaves out the solution with negative values.
""", pts(s), [pts(swap(s)), pts([s[0], (s[1][0], -s[1][1])]), pts(s[:1]) + " only"])

s = sols(lambda x: 7 - 2 * x, lambda x, y: x * y - 6)
q("medium", SIM, "Solve the simultaneous equations $2x + y = 7$ and $xy = 6$. Give the solutions as points $(x, y)$.",
  r"$(2, 3)$ and $(\frac{3}{2}, 4)$", ["$(2, 3)$ and $(3, 2)$", r"$(3, 2)$ and $(4, \frac{3}{2})$", r"$(-2, -3)$ and $(-\frac{3}{2}, -4)$"], "B", r"""
From the first equation, $y = 7 - 2x$. Substitute into the second:

$x(7 - 2x) = 6$

$2x^2 - 7x + 6 = 0$

$(x - 2)(2x - 3) = 0$

- $x = 2$ gives $y = 7 - 4 = 3$
- $x = \frac{3}{2}$ gives $y = 7 - 3 = 4$

Option $(2, 3)$ and $(3, 2)$ just swaps the numbers for the second solution, but $2 \times 3 + 2 = 8$, not $7$. Option $(3, 2)$ and $(4, \frac{3}{2})$ has $x$ and $y$ the wrong way round. Option $(-2, -3)$ and $(-\frac{3}{2}, -4)$ takes the wrong signs from the factors.
""", pts(s), [pts([s[0], s[0][::-1]]), pts(swap(s)), pts([(-x, -y) for x, y in s])])

s = Pair((F(4 + F(32, 4), 4), F(F(32, 4) - 4, 2)))
assert 4 * s[0] ** 2 - s[1] ** 2 == 32 and 2 * s[0] - s[1] == 4
q("medium", SIM, "Solve the simultaneous equations $4x^2 - y^2 = 32$ and $2x - y = 4$.",
  "$x = 3, y = 2$", ["$x = 2, y = 3$", "$x = 3, y = -2$", "$x = 9, y = 14$"], "C", r"""
Factorise the first equation:

$(2x - y)(2x + y) = 32$

$4(2x + y) = 32$, so $2x + y = 8$

Now solve $2x + y = 8$ and $2x - y = 4$. Add them:

$4x = 12$, so $x = 3$ and $y = 8 - 6 = 2$

**Check:** $4 \times 9 - 4 = 32$ ✓

Option $x = 2, y = 3$ has the values the wrong way round. Option $x = 3, y = -2$ gives $2x - y = 8$, not $4$. Option $x = 9, y = 14$ uses $2x + y = 32$; divide $32$ by $4$ first.
""", s, [Pair(s[::-1]), Pair((s[0], -s[1])), Pair((F(32 + 4, 4), F(32 - 4, 2)))])

q("medium", SIM, r"If $2^x \times 4^y = 32$ and $3^{x - y} = \dfrac{1}{3}$, find $x$ and $y$.",
  "$x = 1, y = 2$", ["$x = 2, y = 1$", "$x = 3, y = 1$", "$x = 2, y = 3$"], "D", r"""
Write each equation in powers of one base, then compare the powers:

- $2^x \times 2^{2y} = 2^5$, so $x + 2y = 5$ … (1)
- $3^{x - y} = 3^{-1}$, so $x - y = -1$ … (2)

Subtract (2) from (1): $3y = 6$, so $y = 2$

From (2): $x = 2 - 1 = 1$

**Check:** $2^1 \times 4^2 = 2 \times 16 = 32$ ✓

Option $x = 2, y = 1$ has the values the wrong way round. Option $x = 3, y = 1$ fits only the first equation. Option $x = 2, y = 3$ writes $4^y$ as $2^y$ instead of $2^{2y}$.
""", Pair((1, 2)), [Pair((2, 1)), Pair((5 - 2 * 1, 1)), Pair((F(5 - 1, 2), F(5 + 1, 2)))])
assert 2 ** 1 * 4 ** 2 == 32 and 1 - 2 == -1 and 2 ** 3 * 4 == 32

L = max(a for a in range(1, 17) if a * (17 - a) == 60)
q("medium", SIM, "A rectangle has a perimeter of $34$ cm and an area of $60$ cm². Find its **length** (the longer side).",
  "$12$ cm", ["$5$ cm", "$17$ cm", "$13$ cm"], "A", r"""
Let the sides be $x$ cm and $y$ cm:

$2(x + y) = 34$, so $y = 17 - x$

$xy = 60$, so $x(17 - x) = 60$

$x^2 - 17x + 60 = 0$

$(x - 12)(x - 5) = 0$

The sides are $12$ cm and $5$ cm, so the length is $12$ cm.

Option $5$ cm is the width. Option $17$ cm is half the perimeter, the length and width together. Option $13$ cm is the diagonal, $\sqrt{12^2 + 5^2}$.
""", L, [17 - L, 17, math.isqrt(L ** 2 + (17 - L) ** 2)])

q("medium", SIM, "The line $y = 2x + k$ touches the curve $y = x^2$ at exactly one point. Find $k$.",
  "$-1$", ["$1$", "$-2$", "$4$"], "B", r"""
Where they meet, $x^2 = 2x + k$:

$x^2 - 2x - k = 0$

For exactly one point, this equation must have equal roots, so $b^2 - 4ac = 0$:

$(-2)^2 - 4 \times 1 \times (-k) = 0$

$4 + 4k = 0$, so $k = -1$

**Check:** $x^2 - 2x + 1 = (x - 1)^2$, so they touch at $x = 1$ ✓

Option $1$ loses the minus sign. Option $-2$ is the coefficient of $x$. Option $4$ is $b^2$.
""", next(k for k in range(-20, 20) if 4 + 4 * k == 0), [1, -2, 4])

s = sorted(sols(lambda x: x - 1, lambda x, y: x * x - 4 * x + 3 - y))
q("medium", GRAPH, "The graphs of $y = x^2 - 4x + 3$ and $y = x - 1$ are drawn on the same axes. At which points do they meet?",
  "$(1, 0)$ and $(4, 3)$", ["$(-1, -2)$ and $(-4, -5)$", "$(1, 0)$ and $(3, 0)$", "$(0, 1)$ and $(3, 4)$"], "C", r"""
At the points where they meet, the two values of $y$ are equal:

$x^2 - 4x + 3 = x - 1$

$x^2 - 5x + 4 = 0$

$(x - 1)(x - 4) = 0$, so $x = 1$ or $x = 4$

Use $y = x - 1$: the points are $(1, 0)$ and $(4, 3)$.

Option $(-1, -2)$ and $(-4, -5)$ takes the wrong signs from the factors. Option $(1, 0)$ and $(3, 0)$ gives the points where the curve cuts the $x$-axis. Option $(0, 1)$ and $(3, 4)$ has $x$ and $y$ the wrong way round.
""", pts(s), [pts([(-x, -x - 1) for x, y in s]), pts([(x, 0) for x in range(0, 9) if x * x - 4 * x + 3 == 0]), pts(swap(s))])

curve = lambda x: 2 * x * x - x - 6
assert all(curve(x) - (2 * x - 2) == 2 * x * x - 3 * x - 4 for x in range(-5, 6))
q("medium", GRAPH, "The graph of $y = 2x^2 - x - 6$ has been drawn. Which straight line should be drawn on the same axes to solve $2x^2 - 3x - 4 = 0$?",
  "$y = 2x - 2$", ["$y = -2x + 2$", "$y = 2x - 10$", "$y = -4x - 10$"], "D", r"""
Change the equation so that the left-hand side is $2x^2 - x - 6$. Add $2x$ and subtract $2$ on both sides:

$2x^2 - 3x - 4 + 2x - 2 = 2x - 2$

$2x^2 - x - 6 = 2x - 2$

So draw $y = 2x - 2$.

Option $y = -2x + 2$ has all the signs the wrong way round. Option $y = 2x - 10$ uses $-6 - 4$ instead of $-6 + 4$. Option $y = -4x - 10$ adds the two expressions instead of finding their difference.
""", formula("y", lambda v: 2 * v["x"] - 2), [formula("y", lambda v: -2 * v["x"] + 2), formula("y", lambda v: 2 * v["x"] - 10), formula("y", lambda v: -4 * v["x"] - 10)])

q("medium", SIM, "Solve $x + 2y = 3x - y = 7$.",
  "$x = 3, y = 2$", ["$x = 2, y = 3$", "$x = 5, y = 1$", "$x = 2, y = -1$"], "A", r"""
This is two equations:

- $x + 2y = 7$ … (1)
- $3x - y = 7$ … (2)

From (2), $y = 3x - 7$. Substitute into (1):

$x + 2(3x - 7) = 7$

$7x = 21$, so $x = 3$ and $y = 9 - 7 = 2$

Option $x = 2, y = 3$ has the values the wrong way round. Option $x = 5, y = 1$ fits only $x + 2y = 7$. Option $x = 2, y = -1$ fits only $3x - y = 7$.
""", Pair((3, 2)), [Pair((2, 3)), Pair((7 - 2 * 1, 1)), Pair((2, 3 * 2 - 7))])
assert 3 + 2 * 2 == 7 == 3 * 3 - 2

f = next(f for f in range(26, 45) if (f - 5) * (50 - f - 5) == 300)
q("medium", SIM, "The ages of a father and his son add up to $50$ years. Five years ago, the product of their ages was $300$. How old is the father now?",
  "$35$ years", ["$15$ years", "$30$ years", "$45$ years"], "B", r"""
Let the father be $x$ years old and the son $y$ years old:

$x + y = 50$ and $(x - 5)(y - 5) = 300$

Put $y = 50 - x$:

$(x - 5)(45 - x) = 300$

$-x^2 + 50x - 225 = 300$

$x^2 - 50x + 525 = 0$

$(x - 35)(x - 15) = 0$

The father is the older one, so he is $35$ years old.

**Check:** $30 \times 10 = 300$ ✓

Option $15$ years is the son's age. Option $30$ years is the father's age five years ago. Option $45$ years takes $5$ from the total of the two ages.
""", f, [50 - f, f - 5, 50 - 5])

c, w = 20, 3
assert F(20, c) + F(3, w) == 2 and F(10, c) + F(9, w) == F(7, 2)
q("medium", SIM, r"Musa cycles $20$ km and walks $3$ km in a total of $2$ hours. At the same speeds, he cycles $10$ km and walks $9$ km in $3\frac{1}{2}$ hours. Find his cycling speed.",
  "$20$ km/h", ["$3$ km/h", "$10$ km/h", "$11.5$ km/h"], "C", r"""
Let the cycling speed be $x$ km/h and the walking speed $y$ km/h:

- $\dfrac{20}{x} + \dfrac{3}{y} = 2$ … (1)
- $\dfrac{10}{x} + \dfrac{9}{y} = \dfrac{7}{2}$ … (2)

(1) $\times\ 3$: $\dfrac{60}{x} + \dfrac{9}{y} = 6$

Subtract (2): $\dfrac{50}{x} = \dfrac{5}{2}$, so $x = 20$

**Check:** (1) gives $\frac{3}{y} = 1$, so $y = 3$; then $\frac{10}{20} + \frac{9}{3} = 3\frac{1}{2}$ ✓

Option $3$ km/h is his walking speed. Option $10$ km/h divides $20$ km by $2$ hours, but part of the time is spent walking. Option $11.5$ km/h is his average speed, $23 \div 2$.
""", c, [w, F(20, 2), F(23, 2)])

# ======================= HARD =======================
s = sols(lambda x: 5 - x, lambda x, y: x * x + x * y + y * y - 19)
v = {x * x + y * y for x, y in s}; assert len(v) == 1
q("hard", SIM, "If $x + y = 5$ and $x^2 + xy + y^2 = 19$, find the value of $x^2 + y^2$.",
  "$13$", ["$25$", "$14$", "$31$"], "D", r"""
Square the first equation:

$(x + y)^2 = x^2 + 2xy + y^2 = 25$

Subtract the second equation from this:

$xy = 25 - 19 = 6$

$x^2 + y^2 = 19 - xy = 19 - 6 = 13$

**Check:** $x = 3$, $y = 2$ fits both equations, and $9 + 4 = 13$ ✓

Option $25$ is $(x + y)^2$, which includes $2xy$. Option $14$ is $19 - 5$, using $x + y$ in place of $xy$. Option $31$ is $25 + 6$; take $2xy$ away from $25$ instead.
""", v.pop(), [5 ** 2, 19 - 5, 25 + 6])

ys = [y for y in range(20, -21, -1) if (2 * y + 1) ** 2 - 3 * y * y == 13]
s = [(2 * y + 1, y) for y in ys]
q("hard", SIM, "Solve the simultaneous equations $x - 2y = 1$ and $x^2 - 3y^2 = 13$. Give the solutions as points $(x, y)$.",
  "$(5, 2)$ and $(-11, -6)$", ["$(2, 5)$ and $(-6, -11)$", "$(5, 2)$ and $(13, 6)$", "$(-3, -2)$ and $(13, 6)$"], "A", r"""
From the first equation, $x = 2y + 1$. Substitute into the second:

$(2y + 1)^2 - 3y^2 = 13$

$4y^2 + 4y + 1 - 3y^2 = 13$

$y^2 + 4y - 12 = 0$

$(y - 2)(y + 6) = 0$

- $y = 2$ gives $x = 5$
- $y = -6$ gives $x = -12 + 1 = -11$

**Check:** $25 - 12 = 13$ and $121 - 108 = 13$ ✓

Option $(2, 5)$ and $(-6, -11)$ has $x$ and $y$ the wrong way round. Option $(5, 2)$ and $(13, 6)$ uses $y = 6$ instead of $-6$. Option $(-3, -2)$ and $(13, 6)$ takes both signs wrongly from the factors.
""", pts(s), [pts(swap(s)), pts([s[0], (13, 6)]), pts([(2 * -2 + 1, -2), (2 * 6 + 1, 6)])])

legs = [(a, 17 - a) for a in range(1, 9) if a * a + (17 - a) ** 2 == 169]
q("hard", SIM, "The perimeter of a right-angled triangle is $30$ cm, and its hypotenuse is $13$ cm. Find the length of the shortest side.",
  "$5$ cm", ["$12$ cm", "$17$ cm", "$8.5$ cm"], "B", r"""
Let the other two sides be $x$ cm and $y$ cm:

- $x + y = 30 - 13 = 17$
- $x^2 + y^2 = 13^2 = 169$

Put $y = 17 - x$:

$x^2 + 289 - 34x + x^2 = 169$

$2x^2 - 34x + 120 = 0$, so $x^2 - 17x + 60 = 0$

$(x - 5)(x - 12) = 0$

The sides are $5$ cm and $12$ cm, so the shortest is $5$ cm.

Option $12$ cm is the other side. Option $17$ cm is the sum of the two shorter sides. Option $8.5$ cm shares the $17$ cm equally, but $8.5^2 + 8.5^2$ is not $169$.
""", legs[0][0], [legs[0][1], 17, F(17, 2)])

two = [10 * a + b for a in range(1, 10) for b in range(1, 10) if a * b == 24 and 10 * b + a - 10 * a - b == 18]
q("hard", SIM, "The product of the digits of a two-digit number is $24$. When the digits are reversed, the new number is $18$ more than the old one. Find the original number.",
  "$46$", ["$64$", "$38$", "$35$"], "C", r"""
Let the tens digit be $x$ and the units digit $y$. The number is $10x + y$.

- $xy = 24$ … (1)
- $(10y + x) - (10x + y) = 18$, so $9y - 9x = 18$ and $y = x + 2$ … (2)

Put (2) into (1):

$x(x + 2) = 24$

$x^2 + 2x - 24 = 0$

$(x - 4)(x + 6) = 0$

A digit can't be negative, so $x = 4$ and $y = 6$. The number is $46$.

**Check:** $4 \times 6 = 24$ and $64 - 46 = 18$ ✓

Option $64$ is the number after reversing. For option $38$, the product is $24$, but $83 - 38 = 45$. For option $35$, $53 - 35 = 18$, but the product is $15$.
""", two[0], [int(str(two[0])[::-1]), 38, 35])

s = sols(lambda x: 7 - x, lambda x, y: x * x + y * y - 25)
q("hard", SIM, "The line $x + y = 7$ cuts the circle $x^2 + y^2 = 25$ at two points. Find the distance between these points.",
  r"$\sqrt{2}$", ["$2$", "$1$", r"$5\sqrt{2}$"], "D", r"""
Put $y = 7 - x$ into the equation of the circle:

$x^2 + 49 - 14x + x^2 = 25$

$2x^2 - 14x + 24 = 0$, so $x^2 - 7x + 12 = 0$

$(x - 3)(x - 4) = 0$

The points are $(3, 4)$ and $(4, 3)$.

By Pythagoras' rule, the distance is $\sqrt{(4 - 3)^2 + (3 - 4)^2} = \sqrt{1 + 1} = \sqrt{2}$

Option $2$ forgets to take the square root. Option $1$ is the difference in $x$ only. Option $5\sqrt{2}$ adds the $x$ values instead of subtracting them, $\sqrt{7^2 + 1^2}$.
""", math.dist(*[tuple(map(float, p)) for p in s]), [2, 1, math.sqrt(7 ** 2 + 1)])

n = next(n for n in range(5, 200) if F(12000, n - 4) - F(12000, n) == 100)
q("hard", SIM, "Some students agree to share a cost of ₦12,000 equally. Then $4$ of them drop out, and each of the others has to pay ₦100 more. How many students were there at first?",
  "$24$", ["$20$", "$28$", "$30$"], "A", r"""
Let there be $x$ students, each paying ₦$y$:

- $xy = 12\,000$ … (1)
- $(x - 4)(y + 100) = 12\,000$ … (2)

Expand (2): $xy + 100x - 4y - 400 = 12\,000$, so $100x - 4y = 400$ and $y = 25x - 100$

Put this into (1):

$x(25x - 100) = 12\,000$

$x^2 - 4x - 480 = 0$

$(x - 24)(x + 20) = 0$, so $x = 24$

**Check:** $12\,000 \div 24 = 500$ and $12\,000 \div 20 = 600$ ✓

Option $20$ is the number who paid in the end. Option $28$ adds the $4$ instead of taking them away. Option $30$ is $12\,000 \div 400$, using $4 \times 100$ as each person's share.
""", n, [n - 4, n + 4, F(12000, 400)])

L = [(x, F(60, x)) for x in range(1, 61) if (x + 5) * (F(60, x) - 2) == 60]
q("hard", SIM, "A rectangle has an area of $60$ cm². If its length is increased by $5$ cm and its width is reduced by $2$ cm, the area stays the same. Find the original length.",
  "$10$ cm", ["$6$ cm", "$15$ cm", "$4$ cm"], "B", r"""
Let the length be $x$ cm and the width $y$ cm:

- $xy = 60$ … (1)
- $(x + 5)(y - 2) = 60$ … (2)

Expand (2): $xy - 2x + 5y - 10 = 60$. Since $xy = 60$, $5y = 2x + 10$ and $x = \dfrac{5y - 10}{2}$

Put this into (1):

$y(5y - 10) = 120$

$y^2 - 2y - 24 = 0$

$(y - 6)(y + 4) = 0$, so $y = 6$ and $x = 10$

**Check:** $15 \times 4 = 60$ ✓

Option $6$ cm is the original width. Option $15$ cm is the new length. Option $4$ cm is the new width.
""", L[0][0], [L[0][1], L[0][0] + 5, L[0][1] - 2])

paper.write(sys.argv[1])
