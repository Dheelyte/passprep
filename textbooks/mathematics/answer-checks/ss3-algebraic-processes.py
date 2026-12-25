r"""SS3 Algebraic processes and calculus (revision) questions (New General Mathematics SS3, Chapter 15).

Original questions that follow the chapter: mixed exam-style questions on expanding, factorising, polynomials, algebraic fractions,
substitution, variation and calculus.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-algebraic-processes.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Formula, formula, LETTERS as L

paper = Paper("Mathematics", "Algebra")
q = paper.q
EX, PO, AF, VA = "Algebraic expressions", "Polynomials", "Algebraic fractions", "Variation"
DI, AP, IN = "Calculus / Differentiation", "Calculus / Applications of differentiation", "Calculus / Integration"
a, b, p, x, y = (F(L[c]) for c in "abpxy")

def coeffs(f, n):
    """The coefficients of a polynomial of degree n, constant first, found from its values only."""
    pts = [F(k) for k in range(n + 1)]; m = [[t**j for j in range(n + 1)] + [F(f(t))] for t in pts]
    for i in range(n + 1):
        k = next(r for r in range(i, n + 1) if m[r][i]); m[i], m[k] = m[k], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(n + 1):
            if r != i: m[r] = [u - m[r][i] * v for u, v in zip(m[r], m[i])]
    return [r[-1] for r in m]
def slope(f, t):
    """The gradient of f at t: the limit of the gradient of a short chord, for polynomials up to x^3 and terms like 1/x."""
    h = F(1, 10**6); v = (f(F(t) + h) - f(F(t) - h)) / (2 * h); return v.limit_denominator(1000)

# ======================= EASY =======================
q("easy", EX, "Simplify $5(2a - b) - 3(a - 4b)$.",
  "$7a + 7b$", ["$7a - 17b$", "$7a - 9b$", "$13a + 7b$"], "A", r"""
$10a - 5b - 3a + 12b$

$= 7a + 7b$

Remember that $-3 \times (-4b) = +12b$.

Option $7a - 17b$ writes $-12b$ instead of $+12b$. Option $7a - 9b$ doesn't multiply $4b$ by $3$ and also loses the sign. Option $13a + 7b$ adds $3a$ instead of subtracting it.
""", 5 * (2 * a - b) - 3 * (a - 4 * b), [7 * a - 17 * b, 7 * a - 9 * b, 13 * a + 7 * b])

q("easy", PO, "Subtract $x^2 + 6x - 8$ from $3x^2 - 2x + 5$.",
  "$2x^2 - 8x + 13$", ["$2x^2 + 4x - 3$", "$2x^2 - 8x - 3$", "$-2x^2 + 8x - 13$"], "B", r"""
Change **every** sign in the polynomial that is subtracted:

$3x^2 - 2x + 5 - x^2 - 6x + 8$

$= 2x^2 - 8x + 13$

Option $2x^2 + 4x - 3$ changes only the first sign. Option $2x^2 - 8x - 3$ forgets to change the sign of $-8$. Option $-2x^2 + 8x - 13$ subtracts in the wrong order.
""", (3 * x * x - 2 * x + 5) - (x * x + 6 * x - 8), [3 * x * x - 2 * x + 5 - x * x + 6 * x - 8, 2 * x * x - 8 * x - 3, (x * x + 6 * x - 8) - (3 * x * x - 2 * x + 5)])

q("easy", AF, r"Simplify $\dfrac{6ab^2}{9a^2b}$.",
  r"$\frac{2b}{3a}$", [r"$\frac{2a}{3b}$", r"$\frac{2ab}{3}$", r"$\frac{b}{3a}$"], "C", r"""
Divide the top and the bottom by the common factor $3ab$:

$\dfrac{6ab^2}{9a^2b} = \dfrac{2b}{3a}$

Option $\frac{2a}{3b}$ has $a$ and $b$ the wrong way round. Option $\frac{2ab}{3}$ puts both letters on the top. Option $\frac{b}{3a}$ divides $6$ by $6$ but $9$ by $3$.
""", 6 * a * b**2 / (9 * a**2 * b), [2 * a / (3 * b), 2 * a * b / 3, b / (3 * a)])

k = F(12, 2**2)
q("easy", VA, r"$y \propto x^2$, and $y = 12$ when $x = 2$. Find $y$ when $x = 5$.",
  "$75$", ["$30$", "$300$", "$15$"], "D", r"""
$y = kx^2$

$12 = k \times 4$, so $k = 3$

When $x = 5$: $y = 3 \times 25 = 75$

Option $30$ takes $y \propto x$. Option $300$ forgets to find $k$: $12 \times 25$. Option $15$ forgets to square: $3 \times 5$.
""", k * 5**2, [12 * F(5, 2), 12 * 25, 3 * 5])

q("easy", EX, "Evaluate $2p^2 - 3q$ when $p = -3$ and $q = 4$.",
  "$6$", ["$-30$", "$24$", "$30$"], "A", r"""
$2 \times (-3)^2 - 3 \times 4 = 2 \times 9 - 12 = 18 - 12 = 6$

Option $-30$ takes $(-3)^2$ as $-9$. Option $24$ squares $2 \times (-3)$ instead of squaring only $-3$. Option $30$ adds $12$ instead of subtracting it.
""", (lambda p, q: 2 * p * p - 3 * q)(-3, 4), [2 * -9 - 12, 36 - 12, 18 + 12])

f = lambda t: 4 * t**3 - 7 * t + 2
assert all(slope(f, t) == 12 * t * t - 7 for t in range(-3, 4))
q("easy", DI, "Differentiate $4x^3 - 7x + 2$ with respect to $x$.",
  "$12x^2 - 7$", ["$12x^2 - 5$", "$4x^2 - 7$", "$12x^2 - 7x$"], "B", r"""
- $4x^3$ gives $12x^2$
- $-7x$ gives $-7$
- the constant, $2$, gives $0$

Option $12x^2 - 5$ keeps the $2$: $-7 + 2$. Option $4x^2 - 7$ forgets to multiply by the power, $3$. Option $12x^2 - 7x$ doesn't differentiate $-7x$.
""", 12 * x * x - 7, [12 * x * x - 5, 4 * x * x - 7, 12 * x * x - 7 * x])

q("easy", EX, "Factorise $2ax + 6a - bx - 3b$.",
  "$(x + 3)(2a - b)$", ["$(x + 3)(2a + b)$", "$(x - 3)(2a - b)$", "$(x - 3)(2a + b)$"], "C", r"""
Group the terms in pairs:

$2a(x + 3) - b(x + 3)$

$= (x + 3)(2a - b)$

Option $(x + 3)(2a + b)$ has the wrong sign for $b$; it gives $+bx + 3b$. Option $(x - 3)(2a - b)$ gives $-6a$. Option $(x - 3)(2a + b)$ gives $-6a$ and $+bx$.
""", 2 * a * x + 6 * a - b * x - 3 * b, [(x + 3) * (2 * a + b), (x - 3) * (2 * a - b), (x - 3) * (2 * a + b)])

q("easy", PO, "Find the coefficient of $x^2$ in the expansion of $(x + 3)(x^2 - 4x + 1)$.",
  "$-1$", ["$-4$", "$3$", "$-12$"], "D", r"""
Two products give $x^2$:

- $x \times (-4x) = -4x^2$
- $3 \times x^2 = 3x^2$

$-4 + 3 = -1$

Option $-4$ counts only the first product. Option $3$ counts only the second. Option $-12$ multiplies them.
""", coeffs(lambda t: (t + 3) * (t * t - 4 * t + 1), 3)[2], [-4, 3, -12])

# ======================= MEDIUM =======================
q("medium", AF, r"Express $\dfrac{2x + 1}{3} - \dfrac{x - 2}{4}$ as a single fraction.",
  r"$\frac{5x + 10}{12}$", [r"$\frac{5x - 2}{12}$", r"$\frac{x + 3}{12}$", r"$\frac{11x - 2}{12}$"], "A", r"""
The common denominator is $12$:

$\dfrac{4(2x + 1) - 3(x - 2)}{12} = \dfrac{8x + 4 - 3x + 6}{12} = \dfrac{5x + 10}{12}$

Option $\frac{5x - 2}{12}$ writes $-3 \times (-2)$ as $-6$. Option $\frac{x + 3}{12}$ subtracts the tops without multiplying them. Option $\frac{11x - 2}{12}$ adds the fractions.
""", (2 * x + 1) / 3 - (x - 2) / 4, [(5 * x - 2) / 12, (2 * x + 1 - x + 2) / 12, (2 * x + 1) / 3 + (x - 2) / 4])

k = F(6 * 2**2, 4)
q("medium", VA, "$z$ varies directly as $x$ and inversely as the **square** of $y$. $z = 6$ when $x = 4$ and $y = 2$. Find $z$ when $x = 12$ and $y = 6$.",
  "$2$", ["$6$", "$72$", "$162$"], "B", r"""
$z = \dfrac{kx}{y^2}$

$6 = \dfrac{k \times 4}{4}$, so $k = 6$

$z = \dfrac{6 \times 12}{6^2} = \dfrac{72}{36} = 2$

Option $6$ forgets to square $y$. Option $72$ forgets to divide by $y^2$. Option $162$ takes $z$ as varying **directly** as the square of $y$.
""", k * 12 / 6**2, [F(6 * 2, 4) * 12 / 6, 72, F(6, 4 * 4) * 12 * 36])

q("medium", EX, "Factorise $12x^2 - 7x - 10$.",
  "$(4x - 5)(3x + 2)$", ["$(4x + 5)(3x - 2)$", "$(4x - 5)(3x - 2)$", "$(6x - 5)(2x + 2)$"], "C", r"""
Find two numbers that multiply to $12 \times (-10) = -120$ and add up to $-7$. They are $-15$ and $8$.

$12x^2 - 15x + 8x - 10$

$= 3x(4x - 5) + 2(4x - 5)$

$= (4x - 5)(3x + 2)$

Option $(4x + 5)(3x - 2)$ gives $+7x$. Option $(4x - 5)(3x - 2)$ gives $+10$ at the end. Option $(6x - 5)(2x + 2)$ gives $+2x$ in the middle.
""", 12 * x * x - 7 * x - 10, [(4 * x + 5) * (3 * x - 2), (4 * x - 5) * (3 * x - 2), (6 * x - 5) * (2 * x + 2)])

q("medium", PO, "If $(x - 2)(x^2 + 3x - 4) = x^3 + ax^2 + bx + 8$, find $b$.",
  "$-10$", ["$-4$", "$1$", "$2$"], "D", r"""
$x(x^2 + 3x - 4) - 2(x^2 + 3x - 4)$

$= x^3 + 3x^2 - 4x - 2x^2 - 6x + 8$

$= x^3 + x^2 - 10x + 8$

So $b = -10$.

Option $-4$ leaves out $-2 \times 3x$. Option $1$ is the value of $a$. Option $2$ adds $6x$ instead of subtracting it: $-4 + 6$.
""", coeffs(lambda t: (t - 2) * (t * t + 3 * t - 4), 3)[1], [-4, 1, -4 + 6])

q("medium", AF, r"Simplify $\dfrac{x^2 - 9}{x^2 + 5x + 6}$.",
  r"$\frac{x - 3}{x + 2}$", [r"$\frac{x + 3}{x + 2}$", r"$-\frac{9}{5x + 6}$", r"$\frac{x - 3}{x + 3}$"], "A", r"""
Factorise the top and the bottom:

$\dfrac{(x - 3)(x + 3)}{(x + 2)(x + 3)} = \dfrac{x - 3}{x + 2}$

Option $\frac{x + 3}{x + 2}$ cancels the wrong factor. Option $-\frac{9}{5x + 6}$ cancels $x^2$, but $x^2$ is a term, not a factor. Option $\frac{x - 3}{x + 3}$ cancels $x + 2$, which is not on the top.
""", (x * x - 9) / (x * x + 5 * x + 6), [(x + 3) / (x + 2), -9 / (5 * x + 6), (x - 3) / (x + 3)])

each = F(16500 - 9000, 250 - 100); fixed = 9000 - 100 * each
q("medium", VA, "The cost of printing a magazine is partly constant and partly varies as the number of copies. $100$ copies cost ₦9,000 and $250$ copies cost ₦16,500. Find the cost of $400$ copies.",
  "₦24,000", ["₦36,000", "₦20,000", "₦25,500"], "B", r"""
Let the cost be $C = a + kn$ for $n$ copies:

- $a + 100k = 9\,000$
- $a + 250k = 16\,500$

Subtract: $150k = 7\,500$, so $k = 50$ and $a = 4\,000$.

For $400$ copies: $4\,000 + 400 \times 50 = 24\,000$

Option ₦36,000 multiplies the cost of $100$ copies by $4$. Option ₦20,000 leaves out the constant part. Option ₦25,500 adds the two given costs, so it counts the constant part twice.
""", fixed + 400 * each, [4 * 9000, 400 * each, 9000 + 16500])

f = lambda t: 2 * t**3 - 6 * t + 1
q("medium", AP, "Find the **minimum** value of $y$ at a turning point of the curve $y = 2x^3 - 6x + 1$.",
  "$-3$", ["$1$", "$5$", "$-4$"], "C", r"""
$\dfrac{dy}{dx} = 6x^2 - 6 = 0$, so $x^2 = 1$ and $x = 1$ or $x = -1$

- When $x = 1$: $y = 2 - 6 + 1 = -3$
- When $x = -1$: $y = -2 + 6 + 1 = 5$

Near $x = 1$ the gradient changes from negative to positive, so $-3$ is the minimum value.

Option $1$ is the value of $x$. Option $5$ is the maximum value. Option $-4$ leaves out the $1$ in the equation.
""", next(f(t) for t in range(-9, 10) if slope(f, t) == 0 and slope(f, t + F(1, 10)) > 0), [1, 5, -4])

q("medium", IN, r"Evaluate $\displaystyle\int_0^2 (3x^2 + 2x - 1)\,dx$.",
  "$10$", ["$15$", "$11$", "$14$"], "D", r"""
$\Big[x^3 + x^2 - x\Big]_0^2 = 8 + 4 - 2 = 10$

Option $15$ puts $x = 2$ into $3x^2 + 2x - 1$ without integrating. Option $11$ doesn't integrate the $-1$: $8 + 4 - 1$. Option $14$ adds the last $2$ instead of subtracting it.
""", sum((3 * t * t + 2 * t - 1) * w for t, w in ((F(0), F(1, 3)), (F(1), F(4, 3)), (F(2), F(1, 3)))), [15, 11, 14])

q("medium", EX, "Without using a calculator, evaluate $87.5^2 - 12.5^2$.",
  "$7\\,500$", ["$5\\,625$", "$10\\,000$", "$75$"], "A", r"""
Use the difference of two squares:

$(87.5 + 12.5)(87.5 - 12.5) = 100 \times 75 = 7\,500$

Option $5\,625$ subtracts first and then squares: $75^2$. Option $10\,000$ adds first and then squares: $100^2$. Option $75$ is only the difference of the two numbers.
""", F("87.5") ** 2 - F("12.5") ** 2, [75**2, 100**2, 75])

q("medium", AF, r"Simplify $\dfrac{x^2 - 4}{3x} \div \dfrac{x + 2}{6x^2}$.",
  "$2x(x - 2)$", ["$2(x - 2)$", "$2x(x + 2)$", r"$\frac{(x - 2)(x + 2)^2}{18x^3}$"], "B", r"""
Turn the second fraction upside down and multiply. Factorise $x^2 - 4$ as well:

$\dfrac{(x - 2)(x + 2)}{3x} \times \dfrac{6x^2}{x + 2}$

Cancel $x + 2$ and $3x$:

$= 2x(x - 2)$

Option $2(x - 2)$ cancels $x^2$ with $x$ and leaves nothing. Option $2x(x + 2)$ cancels the wrong factor. Option $\frac{(x - 2)(x + 2)^2}{18x^3}$ multiplies without turning the second fraction upside down.
""", ((x * x - 4) / (3 * x)) / ((x + 2) / (6 * x * x)), [2 * (x - 2), 2 * x * (x + 2), ((x * x - 4) / (3 * x)) * ((x + 2) / (6 * x * x))])

q("medium", DI, r"Find the gradient of the curve $y = 3x + \dfrac{12}{x}$ at the point where $x = 2$.",
  "$0$", ["$6$", "$12$", "$3$"], "C", r"""
$\dfrac{12}{x} = 12x^{-1}$, which gives $-\dfrac{12}{x^2}$:

$\dfrac{dy}{dx} = 3 - \dfrac{12}{x^2}$

When $x = 2$: $3 - \dfrac{12}{4} = 3 - 3 = 0$

Option $6$ loses the minus sign: $3 + 3$. Option $12$ is the value of $y$. Option $3$ leaves out the second term.
""", slope(lambda t: 3 * t + 12 / t, 2), [6, 12, 3])

# ======================= HARD =======================
# P = Q^2 and Q = 1/sqrt(R): find the power n with P = R^n from two values of R
n = round(math.log((1 / math.sqrt(9)) ** 2 / (1 / math.sqrt(4)) ** 2) / math.log(9 / 4), 9)
def vary(n): return Formula(("P", r"\propto", F(L["R"]) ** int(n) if n == int(n) else float(L["R"]) ** n))
q("hard", VA, r"$P \propto Q^2$ and $Q \propto \dfrac{1}{\sqrt{R}}$. How does $P$ vary with $R$?",
  r"$P \propto \frac{1}{R}$", [r"$P \propto R$", r"$P \propto \frac{1}{R^2}$", r"$P \propto \frac{1}{\sqrt{R}}$"], "D", r"""
Let $Q = \dfrac{k}{\sqrt{R}}$. Then $Q^2 = \dfrac{k^2}{R}$.

$P \propto Q^2$, so $P \propto \dfrac{1}{R}$.

Option $P \propto R$ loses the "inversely". Option $P \propto \frac{1}{R^2}$ squares $R$ but forgets the square root. Option $P \propto \frac{1}{\sqrt{R}}$ forgets to square $Q$.
""", vary(n), [vary(1), vary(-2), vary(-0.5)])

q("hard", AF, r"Simplify $\dfrac{\frac{1}{x} - \frac{1}{y}}{x - y}$.",
  r"$-\frac{1}{xy}$", [r"$\frac{1}{xy}$", r"$-\frac{(x - y)^2}{xy}$", r"$\frac{1}{(x - y)^2}$"], "A", r"""
Top: $\dfrac{1}{x} - \dfrac{1}{y} = \dfrac{y - x}{xy}$

Divide by $x - y$:

$\dfrac{y - x}{xy(x - y)}$

$y - x = -(x - y)$, so the answer is $-\dfrac{1}{xy}$.

Option $\frac{1}{xy}$ takes $y - x$ as the same as $x - y$. Option $-\frac{(x - y)^2}{xy}$ multiplies by $x - y$ instead of dividing. Option $\frac{1}{(x - y)^2}$ takes $\frac{1}{x} - \frac{1}{y}$ as $\frac{1}{x - y}$.
""", (1 / x - 1 / y) / (x - y), [1 / (x * y), -(x - y) ** 2 / (x * y), 1 / (x - y) ** 2])

q("hard", PO, "$x^2 + kx + 9$ is a perfect square, and $k$ is **negative**. Find $k$.",
  "$-6$", ["$6$", "$-3$", "$-18$"], "B", r"""
$9 = 3^2$, so the square is $(x + 3)^2$ or $(x - 3)^2$:

- $(x + 3)^2 = x^2 + 6x + 9$
- $(x - 3)^2 = x^2 - 6x + 9$

$k$ is negative, so $k = -6$.

Option $6$ is the positive value. Option $-3$ forgets to double: the middle term is $2 \times x \times (-3)$. Option $-18$ doubles $9$ instead of $3$.
""", next(k for k in range(-99, 0) if any(all((t + r) ** 2 == t * t + k * t + 9 for t in range(5)) for r in range(-20, 21))), [6, -3, -18])

vol = lambda t: t * (18 - 2 * t) ** 2
q("hard", AP, "Equal squares are cut from the corners of a square sheet of card with sides of $18$ cm. The sides are then folded up to make an open box. Find the **greatest** possible volume of the box.",
  "$432$ cm³", ["$3$ cm³", "$144$ cm³", "$972$ cm³"], "C", r"""
Let the side of each square be $x$ cm. The base of the box is $18 - 2x$ cm by $18 - 2x$ cm, and its height is $x$ cm:

$V = x(18 - 2x)^2 = 324x - 72x^2 + 4x^3$

$\dfrac{dV}{dx} = 324 - 144x + 12x^2 = 12(x - 3)(x - 9) = 0$

$x = 3$ or $x = 9$. When $x = 9$ there is no card left, so $x = 3$.

$V = 3 \times 12^2 = 432$ cm³

Option $3$ cm³ is the value of $x$. Option $144$ cm³ is the size of the area of the base. Option $972$ cm³ doesn't make the base smaller: $3 \times 18^2$.
""", max(vol(F(t, 20)) for t in range(0, 181)), [3, 144, 3 * 18**2])

dist = lambda t0, t1: sum((3 * t * t - 6 * t + 4) * w for t, w in ((F(t0), F(t1 - t0, 6)), (F(t0 + t1, 2), F(4 * (t1 - t0), 6)), (F(t1), F(t1 - t0, 6))))
q("hard", IN, "The velocity of a particle after $t$ seconds is $(3t^2 - 6t + 4)$ m/s. How far does it travel in the **third** second?",
  "$8$ m", ["$12$ m", "$4$ m", "$13$ m"], "D", r"""
The third second is from $t = 2$ to $t = 3$:

$\displaystyle\int_2^3 (3t^2 - 6t + 4)\,dt = \Big[t^3 - 3t^2 + 4t\Big]_2^3$

$= (27 - 27 + 12) - (8 - 12 + 8) = 12 - 4 = 8$ m

Option $12$ m is the distance in the first $3$ seconds. Option $4$ m is the distance in the first $2$ seconds. Option $13$ m is the size of the velocity after $3$ seconds.
""", dist(2, 3), [dist(0, 3), dist(0, 2), 27 - 18 + 4])

q("hard", EX, "If $a + b = 7$ and $ab = 10$, find the value of $a^2 + b^2$.",
  "$29$", ["$49$", "$69$", "$39$"], "A", r"""
$(a + b)^2 = a^2 + 2ab + b^2$

$49 = a^2 + b^2 + 20$

$a^2 + b^2 = 29$

**Check:** $a = 5$ and $b = 2$ fit, and $25 + 4 = 29$ ✓

Option $49$ takes $(a + b)^2$ as $a^2 + b^2$. Option $69$ adds $20$ instead of subtracting it. Option $39$ subtracts $ab$ only once.
""", next(m * m + n * n for m in range(-20, 21) for n in range(-20, 21) if m + n == 7 and m * n == 10), [49, 49 + 20, 49 - 10])

q("hard", VA, r"$y$ varies as the square of $x$. By what percentage does $y$ increase when $x$ increases by $20\%$?",
  r"$44\%$", [r"$20\%$", r"$40\%$", r"$144\%$"], "B", r"""
$x$ is multiplied by $1.2$, so $y$ is multiplied by $1.2^2 = 1.44$.

The new $y$ is $144\%$ of the old one, so the increase is $44\%$.

Option $20\%$ takes $y$ as varying directly as $x$. Option $40\%$ doubles $20\%$. Option $144\%$ is the new value, not the **increase**.
""", 100 * F(12**2 - 10**2, 10**2), [20, 40, 144])

paper.write(sys.argv[1])
