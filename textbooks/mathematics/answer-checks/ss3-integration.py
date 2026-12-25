r"""SS3 Integration questions (New General Mathematics SS3, Chapter 11).

Original questions that follow the chapter: integration as the reverse of differentiation, the arbitrary constant, equations of curves,
velocity and acceleration, definite integrals and the area under a curve.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-integration.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, formula, LETTERS as L

paper = Paper("Mathematics", "Calculus")
def q(diff, *rest, **kw): paper.q(diff, "Integration", *rest, **kw)

def total(f, a, b, n=60):
    """Add up thin strips under the curve (Simpson's rule: exact for powers up to x^3), without integrating by rule."""
    a, b = F(a), F(b); h = (b - a) / (2 * n)
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, 2 * n))
    v = s * h / 3
    return v.limit_denominator(1000) if abs(v - v.limit_denominator(1000)) < F(1, 10**6) else v
def anti(G, f):
    """G(x) + c at the test values of x and c, once G has been shown to grow by exactly the area under f."""
    for a, b in ((1, 2), (2, 5), (3, 4)): assert abs(G(F(b)) - G(F(a)) - total(f, a, b)) < F(1, 10**5), (a, b)
    return G(X) + C
X, C = L["x"], L["c"]
def curve(G): return formula("y", lambda v: G(v["x"]))

# ======================= EASY =======================
q("easy", r"Find $\displaystyle\int 6x^2\,dx$.",
  "$2x^3 + c$", ["$12x + c$", "$6x^3 + c$", "$3x^3 + c$"], "A", r"""
Add $1$ to the power, then divide by the new power:

$\dfrac{6x^3}{3} + c = 2x^3 + c$

Option $12x + c$ differentiates instead of integrating. Option $6x^3 + c$ forgets to divide by $3$. Option $3x^3 + c$ divides by the old power, $2$.
""", anti(lambda x: 2 * x**3, lambda x: 6 * x**2), [12 * X + C, 6 * X**3 + C, 3 * X**3 + C])

q("easy", r"Find $\displaystyle\int 5\,dx$.",
  "$5x + c$", ["$0$", "$5 + c$", r"$\frac{5x^2}{2} + c$"], "B", r"""
Think: what do we differentiate to get $5$? The answer is $5x$, and any constant can be added to it:

$\displaystyle\int 5\,dx = 5x + c$

Option $0$ differentiates $5$. Option $5 + c$ doesn't change the $5$ at all. Option $\frac{5x^2}{2} + c$ is the integral of $5x$.
""", anti(lambda x: 5 * x, lambda x: x * 0 + 5), [0, 5 + C, 5 * X**2 / 2 + C])

q("easy", r"Evaluate $\displaystyle\int_0^3 2x\,dx$.",
  "$9$", ["$6$", "$18$", "$3$"], "C", r"""
$\Big[x^2\Big]_0^3 = 3^2 - 0^2 = 9$

Option $6$ puts $x = 3$ into $2x$ without integrating. Option $18$ integrates $2x$ as $2x^2$. Option $3$ only subtracts the limits.
""", total(lambda x: 2 * x, 0, 3), [6, 18, 3])

q("easy", r"Find the general solution of $\dfrac{dy}{dx} = 4x - 1$.",
  "$y = 2x^2 - x + c$", ["$y = 4x^2 - x + c$", "$y = 2x^2 - 1 + c$", "$y = 4x + c$"], "D", r"""
Integrate each term:

- $4x$ gives $\dfrac{4x^2}{2} = 2x^2$
- $-1$ gives $-x$

$y = 2x^2 - x + c$

Option $y = 4x^2 - x + c$ forgets to divide by $2$. Option $y = 2x^2 - 1 + c$ doesn't integrate the $-1$. Option $y = 4x + c$ doesn't integrate $4x$ and loses the $-1$.
""", formula("y", lambda v: anti(lambda x: 2 * x**2 - x, lambda x: 4 * x - 1)), [curve(lambda x: 4 * x**2 - x + C), curve(lambda x: 2 * x**2 - 1 + C), curve(lambda x: 4 * x + C)])

q("easy", r"Find $\displaystyle\int x^4\,dx$.",
  r"$\frac{x^5}{5} + c$", ["$4x^3 + c$", r"$\frac{x^5}{4} + c$", "$x^5 + c$"], "A", r"""
The power goes up by $1$, from $4$ to $5$. Then divide by $5$:

$\displaystyle\int x^4\,dx = \dfrac{x^5}{5} + c$

Option $4x^3 + c$ differentiates. Option $\frac{x^5}{4} + c$ divides by the old power. Option $x^5 + c$ forgets to divide.
""", anti(lambda x: x**5 / 5, lambda x: x**4), [4 * X**3 + C, X**5 / 4 + C, X**5 + C])

q("easy", r"Evaluate $\displaystyle\int_1^4 3\,dx$.",
  "$9$", ["$12$", "$3$", "$15$"], "B", r"""
$\Big[3x\Big]_1^4 = 3 \times 4 - 3 \times 1 = 12 - 3 = 9$

This is also the area of a rectangle $3$ units wide and $3$ units high.

Option $12$ forgets to subtract the value at the lower limit. Option $3$ doesn't integrate. Option $15$ adds the two values instead of subtracting.
""", total(lambda x: 3 + 0 * x, 1, 4), [12, 3, 15])

q("easy", "A line has a gradient of $3$ at every point, and it passes through $(0, -2)$. Find its equation by integrating.",
  "$y = 3x - 2$", ["$y = 3x + 2$", "$y = -2x + 3$", "$y = 3x$"], "C", r"""
$\dfrac{dy}{dx} = 3$, so $y = 3x + c$

When $x = 0$, $y = -2$, so $c = -2$:

$y = 3x - 2$

Option $y = 3x + 2$ has the wrong sign for $c$. Option $y = -2x + 3$ swaps the gradient and the constant. Option $y = 3x$ forgets the constant.
""", next(curve(lambda x, c=c: 3 * x + c) for c in range(-9, 10) if 3 * 0 + c == -2), [curve(lambda x: 3 * x + 2), curve(lambda x: -2 * x + 3), curve(lambda x: 3 * x)])

q("easy", r"Find $\displaystyle\int (2x + 3)\,dx$.",
  "$x^2 + 3x + c$", ["$2 + c$", "$2x^2 + 3x + c$", "$x^2 + 3 + c$"], "D", r"""
Integrate each term:

- $2x$ gives $x^2$
- $3$ gives $3x$

$\displaystyle\int (2x + 3)\,dx = x^2 + 3x + c$

Option $2 + c$ differentiates. Option $2x^2 + 3x + c$ forgets to divide by $2$. Option $x^2 + 3 + c$ doesn't integrate the $3$.
""", anti(lambda x: x**2 + 3 * x, lambda x: 2 * x + 3), [2 + C, 2 * X**2 + 3 * X + C, X**2 + 3 + C])

# ======================= MEDIUM =======================
q("medium", r"Find $\displaystyle\int (x^2 - 4x + 3)\,dx$.",
  r"$\frac{x^3}{3} - 2x^2 + 3x + c$", ["$2x - 4 + c$", "$x^3 - 4x^2 + 3x + c$", r"$\frac{x^3}{3} - 4x^2 + 3x + c$"], "A", r"""
- $x^2$ gives $\dfrac{x^3}{3}$
- $-4x$ gives $-\dfrac{4x^2}{2} = -2x^2$
- $3$ gives $3x$

So the integral is $\dfrac{x^3}{3} - 2x^2 + 3x + c$.

Option $2x - 4 + c$ differentiates. Option $x^3 - 4x^2 + 3x + c$ doesn't divide by the new powers. Option $\frac{x^3}{3} - 4x^2 + 3x + c$ forgets to divide the second term by $2$.
""", anti(lambda x: x**3 / 3 - 2 * x**2 + 3 * x, lambda x: x**2 - 4 * x + 3), [2 * X - 4 + C, X**3 - 4 * X**2 + 3 * X + C, X**3 / 3 - 4 * X**2 + 3 * X + C])

q("medium", r"Find $\displaystyle\int \dfrac{4}{x^3}\,dx$.",
  r"$-\frac{2}{x^2} + c$", [r"$\frac{2}{x^2} + c$", r"$-\frac{1}{x^4} + c$", r"$-\frac{12}{x^4} + c$"], "B", r"""
Write it with a negative power: $4x^{-3}$

Add $1$ to the power: $-3 + 1 = -2$. Then divide by $-2$:

$\dfrac{4x^{-2}}{-2} + c = -\dfrac{2}{x^2} + c$

Option $\frac{2}{x^2} + c$ loses the minus sign. Option $-\frac{1}{x^4} + c$ takes $1$ from the power instead of adding it, and divides by $-4$. Option $-\frac{12}{x^4} + c$ differentiates.
""", anti(lambda x: -2 / x**2, lambda x: 4 / x**3), [2 / X**2 + C, -1 / X**4 + C, -12 / X**4 + C])

q("medium", r"Evaluate $\displaystyle\int_1^3 (x^2 + 2)\,dx$.",
  r"$\frac{38}{3}$", ["$15$", r"$\frac{52}{3}$", "$8$"], "C", r"""
$\left[\dfrac{x^3}{3} + 2x\right]_1^3 = (9 + 6) - \left(\dfrac{1}{3} + 2\right) = 15 - \dfrac{7}{3} = \dfrac{38}{3}$

Option $15$ is only the value at $x = 3$. Option $\frac{52}{3}$ adds the two values instead of subtracting. Option $8$ subtracts the values of $x^2 + 2$ without integrating: $11 - 3$.
""", total(lambda x: x**2 + 2, 1, 3), [15, 15 + F(7, 3), 11 - 3])

q("medium", "A curve passes through the point $(2, 3)$. Its gradient at any point is $4x - 3$. Find the equation of the curve.",
  "$y = 2x^2 - 3x + 1$", ["$y = 2x^2 - 3x + 3$", "$y = 2x^2 - 3x$", "$y = 5x - 7$"], "D", r"""
$y = \displaystyle\int (4x - 3)\,dx = 2x^2 - 3x + c$

Put $x = 2$ and $y = 3$:

$3 = 8 - 6 + c$, so $c = 1$

$y = 2x^2 - 3x + 1$

Option $y = 2x^2 - 3x + 3$ uses the $y$-coordinate as $c$. Option $y = 2x^2 - 3x$ leaves out the constant. Option $y = 5x - 7$ is the **tangent** at $(2, 3)$, not the curve.
""", next(curve(lambda x, c=c: anti(lambda t: 2 * t**2 - 3 * t, lambda t: 4 * t - 3) - C + c) for c in range(-20, 21) if 2 * 4 - 3 * 2 + c == 3), [curve(lambda x: 2 * x**2 - 3 * x + 3), curve(lambda x: 2 * x**2 - 3 * x), curve(lambda x: 5 * x - 7)])

q("medium", "The velocity of a particle after $t$ seconds is $(6t + 2)$ m/s. How far does it travel in the first $3$ seconds?",
  "$33$ m", ["$20$ m", "$60$ m", "$29$ m"], "A", r"""
Distance is the integral of velocity:

$s = \displaystyle\int_0^3 (6t + 2)\,dt = \Big[3t^2 + 2t\Big]_0^3 = 27 + 6 = 33$ m

Option $20$ m is the size of the velocity after $3$ seconds. Option $60$ m multiplies that velocity by $3$, but the particle was slower than this at the start. Option $29$ m doesn't integrate the $2$: $27 + 2$.
""", total(lambda t: 6 * t + 2, 0, 3), [20, 60, 27 + 2])

q("medium", "Find the area between the curve $y = x^2 + 1$ and the $x$-axis, from $x = 0$ to $x = 3$.",
  "$12$ square units", ["$10$ square units", "$30$ square units", "$9$ square units"], "B", r"""
Area $= \displaystyle\int_0^3 (x^2 + 1)\,dx = \left[\dfrac{x^3}{3} + x\right]_0^3 = 9 + 3 = 12$ square units

Option $10$ square units is the value of $y$ at $x = 3$. Option $30$ square units is the area of the whole rectangle, $3 \times 10$. Option $9$ square units leaves out the $1$.
""", total(lambda x: x**2 + 1, 0, 3), [10, 30, 9])

q("medium", "A car moves with a constant acceleration of $4$ m/s². Its velocity after $1$ second is $9$ m/s. Find its velocity after $6$ seconds.",
  "$29$ m/s", ["$24$ m/s", "$33$ m/s", "$54$ m/s"], "C", r"""
$\dfrac{dv}{dt} = 4$, so $v = 4t + c$

When $t = 1$, $v = 9$: $9 = 4 + c$, so $c = 5$

$v = 4t + 5$. When $t = 6$: $v = 24 + 5 = 29$ m/s

Option $24$ m/s leaves out the constant. Option $33$ m/s uses $c = 9$. Option $54$ m/s multiplies $9$ by $6$.
""", 9 + total(lambda t: 4 + 0 * t, 1, 6), [24, 24 + 9, 54])

q("medium", r"Find $\displaystyle\int (2x - 1)^2\,dx$.",
  r"$\frac{4x^3}{3} - 2x^2 + x + c$", [r"$\frac{(2x - 1)^3}{3} + c$", r"$\frac{4x^3}{3} + x + c$", "$4x^2 - 4x + 1 + c$"], "D", r"""
Expand the bracket first:

$(2x - 1)^2 = 4x^2 - 4x + 1$

Then integrate each term:

$\dfrac{4x^3}{3} - 2x^2 + x + c$

Option $\frac{(2x - 1)^3}{3} + c$ treats $2x - 1$ as if it were just $x$; differentiating it gives $2(2x - 1)^2$. Option $\frac{4x^3}{3} + x + c$ expands the bracket as $4x^2 + 1$. Option $4x^2 - 4x + 1 + c$ expands but doesn't integrate.
""", anti(lambda x: 4 * x**3 / 3 - 2 * x**2 + x, lambda x: (2 * x - 1) ** 2), [(2 * X - 1) ** 3 / 3 + C, 4 * X**3 / 3 + X + C, 4 * X**2 - 4 * X + 1 + C])

q("medium", r"Evaluate $\displaystyle\int_{-1}^{2} 3x^2\,dx$.",
  "$9$", ["$7$", "$12$", "$15$"], "A", r"""
$\Big[x^3\Big]_{-1}^{2} = 2^3 - (-1)^3 = 8 - (-1) = 9$

Option $7$ takes $(-1)^3$ as $1$. Option $12$ puts $x = 2$ into $3x^2$ without integrating. Option $15$ adds the values of $3x^2$ at the two limits: $12 + 3$.
""", total(lambda x: 3 * x**2, -1, 2), [8 - 1, 12, 12 + 3])

q("medium", "Find the area enclosed by the curve $y = 4x - x^2$ and the $x$-axis.",
  r"$\frac{32}{3}$ square units", ["$4$ square units", "$16$ square units", "$32$ square units"], "B", r"""
The curve cuts the $x$-axis where $x(4 - x) = 0$, at $x = 0$ and $x = 4$.

Area $= \displaystyle\int_0^4 (4x - x^2)\,dx = \left[2x^2 - \dfrac{x^3}{3}\right]_0^4 = 32 - \dfrac{64}{3} = \dfrac{32}{3}$ square units

Option $4$ square units is the greatest value of $y$. Option $16$ square units is the area of the rectangle around the curve, $4 \times 4$. Option $32$ square units is only the first term.
""", total(lambda x: 4 * x - x**2, 0, 4), [4, 16, 32])

q("medium", r"If $\displaystyle\int_0^k 2x\,dx = 49$ and $k$ is positive, find $k$.",
  "$7$", ["$49$", r"$\frac{49}{2}$", "$14$"], "C", r"""
$\Big[x^2\Big]_0^k = k^2$

$k^2 = 49$, so $k = 7$ ($k$ is positive)

Option $49$ is the value of $k^2$. Option $\frac{49}{2}$ solves $2k = 49$, which doesn't integrate. Option $14$ doubles $7$.
""", next(k for k in range(1, 60) if total(lambda x: 2 * x, 0, k) == 49), [49, F(49, 2), 14])

# ======================= HARD =======================
q("hard", "Find the area enclosed by the curve $y = x^2 - 3x$ and the $x$-axis.",
  r"$\frac{9}{2}$ square units", [r"$-\frac{9}{2}$ square units", r"$\frac{45}{2}$ square units", r"$\frac{27}{2}$ square units"], "D", r"""
The curve cuts the $x$-axis where $x(x - 3) = 0$, at $x = 0$ and $x = 3$.

$\displaystyle\int_0^3 (x^2 - 3x)\,dx = \left[\dfrac{x^3}{3} - \dfrac{3x^2}{2}\right]_0^3 = 9 - \dfrac{27}{2} = -\dfrac{9}{2}$

The integral is negative because this part of the curve is **below** the $x$-axis. An area is positive, so the area is $\dfrac{9}{2}$ square units.

Option $-\frac{9}{2}$ square units gives a negative area. Option $\frac{45}{2}$ square units adds $9$ and $\frac{27}{2}$. Option $\frac{27}{2}$ square units is only the second term.
""", total(lambda x: abs(x**2 - 3 * x), 0, 3), [F(-9, 2), 9 + F(27, 2), F(27, 2)])

q("hard", r"Evaluate $\displaystyle\int_1^2 \left(x + \dfrac{1}{x^2}\right)dx$.",
  "$2$", ["$1$", r"$\frac{3}{2}$", r"$\frac{1}{4}$"], "A", r"""
$\dfrac{1}{x^2} = x^{-2}$, which gives $\dfrac{x^{-1}}{-1} = -\dfrac{1}{x}$

$\left[\dfrac{x^2}{2} - \dfrac{1}{x}\right]_1^2 = \left(2 - \dfrac{1}{2}\right) - \left(\dfrac{1}{2} - 1\right) = \dfrac{3}{2} + \dfrac{1}{2} = 2$

Option $1$ integrates $\frac{1}{x^2}$ as $+\frac{1}{x}$. Option $\frac{3}{2}$ is only the value at the upper limit. Option $\frac{1}{4}$ subtracts the values of $x + \frac{1}{x^2}$ without integrating.
""", round(float(total(lambda x: x + 1 / x**2, 1, 2)), 5), [F(5, 2) - F(3, 2), F(3, 2), F(9, 4) - 2])

v = lambda t: total(lambda u: 6 * u, 0, t)
q("hard", "A particle starts from rest. Its acceleration after $t$ seconds is $6t$ m/s². How far does it move in the first $4$ seconds?",
  "$64$ m", ["$24$ m", "$48$ m", "$192$ m"], "B", r"""
Integrate the acceleration to find the velocity:

$v = 3t^2 + c$. The particle starts from rest, so $c = 0$.

Integrate the velocity to find the distance:

$s = \displaystyle\int_0^4 3t^2\,dt = \Big[t^3\Big]_0^4 = 64$ m

Option $24$ m is the size of the acceleration after $4$ seconds. Option $48$ m is the size of the velocity after $4$ seconds. Option $192$ m multiplies that velocity by $4$.
""", total(v, 0, 4, 4), [24, 48, 48 * 4])

q("hard", "The gradient of a curve at any point is $2x + k$. The curve passes through $(0, 5)$ and $(2, 3)$. Find $k$.",
  "$-3$", ["$3$", r"$-\frac{1}{2}$", "$-1$"], "C", r"""
$y = \displaystyle\int (2x + k)\,dx = x^2 + kx + c$

- At $(0, 5)$: $c = 5$
- At $(2, 3)$: $4 + 2k + 5 = 3$, so $2k = -6$ and $k = -3$

Option $3$ loses the minus sign. Option $-\frac{1}{2}$ leaves out the constant: $4 + 2k = 3$. Option $-1$ makes the **gradient** equal to $3$ at $x = 2$: $4 + k = 3$.
""", next(k for k in range(-20, 21) if 5 + total(lambda x: 2 * x + k, 0, 2) == 3), [3, F(-1, 2), -1])

q("hard", r"If $\displaystyle\int_0^k (2x + 1)\,dx = 12$ and $k$ is positive, find $k$.",
  "$3$", ["$4$", "$12$", r"$\frac{11}{2}$"], "D", r"""
$\Big[x^2 + x\Big]_0^k = k^2 + k$

$k^2 + k = 12$

$k^2 + k - 12 = 0$

$(k - 3)(k + 4) = 0$, so $k = 3$ or $k = -4$

$k$ is positive, so $k = 3$.

Option $4$ has the wrong sign for the other root. Option $12$ is the value of the integral. Option $\frac{11}{2}$ solves $2k + 1 = 12$, which doesn't integrate.
""", next(k for k in range(1, 60) if total(lambda x: 2 * x + 1, 0, k) == 12), [4, 12, F(11, 2)])

q("hard", "A ball is thrown straight up from the ground. Its velocity after $t$ seconds is $(30 - 10t)$ m/s. Find the greatest height that it reaches.",
  "$45$ m", ["$3$ m", "$90$ m", "$30$ m"], "A", r"""
At its greatest height, the ball stops for an instant:

$30 - 10t = 0$, so $t = 3$

Height $= \displaystyle\int_0^3 (30 - 10t)\,dt = \Big[30t - 5t^2\Big]_0^3 = 90 - 45 = 45$ m

Option $3$ m uses the time as the height. Option $90$ m multiplies the first velocity by $3$, but the ball slows down. Option $30$ m uses the size of the first velocity.
""", max(total(lambda t: 30 - 10 * t, 0, F(n, 10), 2) for n in range(1, 60)), [3, 90, 30])

f = lambda x: 3 * x + F(1, 2)
assert total(f, 0, 2) == 7
q("hard", r"Given that $\displaystyle\int_0^2 f(x)\,dx = 7$, find $\displaystyle\int_0^2 \left(3f(x) + 4\right)dx$.",
  "$29$", ["$25$", "$21$", "$33$"], "B", r"""
Integrate the two parts separately:

- $\displaystyle\int_0^2 3f(x)\,dx = 3 \times 7 = 21$
- $\displaystyle\int_0^2 4\,dx = \Big[4x\Big]_0^2 = 8$

Total: $21 + 8 = 29$

Option $25$ adds $4$ without integrating it. Option $21$ leaves out the $4$. Option $33$ works out $3 \times (7 + 4)$.
""", total(lambda x: 3 * f(x) + 4, 0, 2), [21 + 4, 21, 3 * (7 + 4)])

paper.write(sys.argv[1])
