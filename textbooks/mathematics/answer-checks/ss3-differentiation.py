r"""SS3 Differentiation questions (New General Mathematics SS3, Chapter 10).

Original questions that follow the chapter: limits, the gradient function, rules of differentiation, tangents,
velocity and acceleration, and turning points. (The book's quotient rule is printed with a plus sign;
the correct rule, with a minus sign, is used here.)
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-differentiation.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt
from mcq import Paper, Roots, formula, LETTERS as L

paper = Paper("Mathematics", "Calculus")
q = paper.q
LI, DI, AP = "Limits", "Differentiation", "Applications of differentiation"

class D:
    """A number with its rate of change, so that a derivative is worked out exactly without using any rule in the text."""
    def __init__(s, v, d=0): s.v, s.d = F(v), F(d)
    def __add__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v + o.v, s.d + o.d)
    __radd__ = __add__
    def __neg__(s): return D(-s.v, -s.d)
    def __sub__(s, o): return s + -(o if isinstance(o, D) else D(o))
    def __rsub__(s, o): return D(o) - s
    def __mul__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v * o.v, s.v * o.d + s.d * o.v)
    __rmul__ = __mul__
    def __truediv__(s, o): o = o if isinstance(o, D) else D(o); w = s.v / o.v; return D(w, (s.d - w * o.d) / o.v)
    def __rtruediv__(s, o): return D(o) / s
    def __pow__(s, n):
        r = D(1)
        for _ in range(n): r = r * s
        return r
def diff(f, x): return f(D(x, 1)).d
def limit(f, a): # the value f(x) settles at, from both sides
    l, r = float(f(a - F(1, 10**7))), float(f(a + F(1, 10**7))); assert abs(l - r) < 1e-5
    return round((l + r) / 2, 5)
X = L["x"]

# ======================= EASY =======================
q("easy", DI, "Differentiate $x^7$ with respect to $x$.",
  "$7x^6$", ["$7x^7$", "$x^6$", "$6x^7$"], "A", r"""
If $y = x^n$, then $\dfrac{dy}{dx} = nx^{n-1}$. Multiply by the power, then make the power $1$ less:

$\dfrac{d}{dx}(x^7) = 7x^6$

Option $7x^7$ doesn't reduce the power. Option $x^6$ doesn't multiply by $7$. Option $6x^7$ multiplies by the new power and keeps the old one.
""", diff(lambda x: x**7, X), [7 * X**7, X**6, 6 * X**7])

q("easy", LI, r"Find the value of $\displaystyle\lim_{x \to 2}(3x + 4)$.",
  "$10$", ["$7$", "$6$", "$4$"], "B", r"""
As $x$ gets closer and closer to $2$, $3x$ gets closer to $6$, and $3x + 4$ gets closer to

$3 \times 2 + 4 = 10$

Option $7$ adds $3$ and $4$, as if $x$ were $1$. Option $6$ leaves out the $4$. Option $4$ uses $x = 0$.
""", limit(lambda x: 3 * x + 4, 2), [7, 6, 4])

q("easy", DI, r"If $y = 9$, what is $\dfrac{dy}{dx}$?",
  "$0$", ["$9$", "$1$", "$9x$"], "C", r"""
$y$ is a constant. It never changes, so its rate of change is $0$. The graph of $y = 9$ is a horizontal line, with gradient $0$.

Option $9$ is the value of $y$. Option $1$ is the derivative of $x$. Option $9x$ goes the wrong way: $9$ is the derivative of $9x$.
""", diff(lambda x: x * 0 + 9, X), [9, 1, 9 * X])

q("easy", DI, r"If $y = 5x^2 - 3x + 8$, find $\dfrac{dy}{dx}$.",
  "$10x - 3$", ["$10x + 5$", "$5x - 3$", "$10x$"], "D", r"""
Differentiate each term:

- $5x^2$ gives $10x$
- $-3x$ gives $-3$
- $8$ gives $0$

$\dfrac{dy}{dx} = 10x - 3$

Option $10x + 5$ keeps the $8$: $-3 + 8 = 5$. Option $5x - 3$ forgets to multiply by the power, $2$. Option $10x$ loses the derivative of $-3x$.
""", diff(lambda x: 5 * x**2 - 3 * x + 8, X), [10 * X + 5, 5 * X - 3, 10 * X])

q("easy", AP, "Find the gradient of the curve $y = x^2 - 6x$ at the point where $x = 5$.",
  "$4$", ["$-5$", "$10$", "$-1$"], "A", r"""
$\dfrac{dy}{dx} = 2x - 6$

When $x = 5$: $2 \times 5 - 6 = 4$

Option $-5$ is the value of $y$, not the gradient. Option $10$ forgets the $-6$. Option $-1$ uses $x - 6$.
""", diff(lambda x: x**2 - 6 * x, 5), [25 - 30, 10, 5 - 6])

q("easy", AP, "What is the gradient of a curve at a maximum or minimum turning point?",
  "$0$", ["$1$", "$-1$", "$90$"], "B", r"""
At a turning point the tangent is horizontal, so the gradient is $0$. On one side the curve goes up, and on the other side it goes down.

Option $1$ is the gradient of a line at $45^\circ$ to the $x$-axis. Option $-1$ is the gradient of a line that slopes down at $45^\circ$. Option $90$ is the number of degrees between the tangent and a vertical line, not a gradient.
""", diff(lambda x: x**2 - 6 * x, 3), [1, -1, 90])

q("easy", AP, "After $t$ seconds, an object has moved $s$ metres, where $s = 4t^2 + 3t$. Find its velocity after $2$ seconds.",
  "$19$ m/s", ["$22$ m/s", "$11$ m/s", "$16$ m/s"], "C", r"""
Velocity is the rate of change of distance:

$v = \dfrac{ds}{dt} = 8t + 3$

When $t = 2$: $v = 16 + 3 = 19$ m/s

Option $22$ m/s is the **distance** moved, $4 \times 4 + 3 \times 2$. Option $11$ m/s is the average speed, $22 \div 2$. Option $16$ m/s forgets the $3$.
""", diff(lambda t: 4 * t**2 + 3 * t, 2), [22, 11, 16])

q("easy", DI, r"If $y = \dfrac{6}{x}$, find $\dfrac{dy}{dx}$.",
  r"$-\frac{6}{x^2}$", [r"$\frac{6}{x^2}$", r"$-\frac{6}{x}$", "$-6x^2$"], "D", r"""
Write it with a negative power: $y = 6x^{-1}$

$\dfrac{dy}{dx} = 6 \times (-1) \times x^{-2} = -\dfrac{6}{x^2}$

Option $\frac{6}{x^2}$ loses the minus sign. Option $-\frac{6}{x}$ doesn't change the power. Option $-6x^2$ writes $x^{-2}$ as $x^2$.
""", diff(lambda x: 6 / x, X), [6 / X**2, -6 / X, -6 * X**2])

# ======================= MEDIUM =======================
q("medium", LI, r"Find the value of $\displaystyle\lim_{x \to 3}\dfrac{x^2 - 9}{x - 3}$.",
  "$6$", ["$0$", "$3$", "$9$"], "A", r"""
Putting $x = 3$ gives $\dfrac{0}{0}$, which has no value. Factorise first:

$\dfrac{(x - 3)(x + 3)}{x - 3} = x + 3$

As $x \to 3$, $x + 3 \to 6$.

Option $0$ looks only at the top, which becomes $0$. Option $3$ forgets to add the $3$ to $x$. Option $9$ divides $x^2$ by $x$ and $9$ by $3$ and adds: $3 + 3 + 3$.
""", limit(lambda x: (x * x - 9) / (x - 3), 3), [0, 3, 9])

q("medium", DI, "Differentiate $(3x - 2)^2$ with respect to $x$.",
  "$18x - 12$", ["$6x - 4$", "$18x$", "$9x - 12$"], "B", r"""
Expand first:

$(3x - 2)^2 = 9x^2 - 12x + 4$

$\dfrac{dy}{dx} = 18x - 12$

(By the chain rule: $2(3x - 2) \times 3 = 18x - 12$.)

Option $6x - 4$ is $2(3x - 2)$, which forgets to multiply by $3$. Option $18x$ expands the bracket as $9x^2 + 4$. Option $9x - 12$ forgets to multiply $9x^2$ by the power, $2$.
""", diff(lambda x: (3 * x - 2) ** 2, X), [2 * (3 * X - 2), 18 * X, 9 * X - 12])

q("medium", DI, "Differentiate $(4x + 1)^5$ with respect to $x$.",
  "$20(4x + 1)^4$", ["$5(4x + 1)^4$", "$20(4x + 1)^5$", "$4(4x + 1)^4$"], "C", r"""
Use the chain rule. Let $t = 4x + 1$, so $y = t^5$:

$\dfrac{dy}{dx} = \dfrac{dy}{dt} \times \dfrac{dt}{dx} = 5t^4 \times 4 = 20(4x + 1)^4$

Option $5(4x + 1)^4$ forgets to multiply by $\frac{dt}{dx} = 4$. Option $20(4x + 1)^5$ doesn't reduce the power. Option $4(4x + 1)^4$ forgets to multiply by the power, $5$.
""", diff(lambda x: (4 * x + 1) ** 5, X), [5 * (4 * X + 1) ** 4, 20 * (4 * X + 1) ** 5, 4 * (4 * X + 1) ** 4])

q("medium", DI, "Differentiate $(x^2 + 1)(x - 3)$ with respect to $x$.",
  "$3x^2 - 6x + 1$", ["$2x$", "$2x^2 - 6x$", "$3x^2 - 6x - 3$"], "D", r"""
Expand first:

$(x^2 + 1)(x - 3) = x^3 - 3x^2 + x - 3$

$\dfrac{dy}{dx} = 3x^2 - 6x + 1$

(By the product rule: $(x - 3) \times 2x + (x^2 + 1) \times 1$, which is the same.)

Option $2x$ multiplies the two derivatives, $2x \times 1$; that is not the product rule. Option $2x^2 - 6x$ is only the first part of the product rule. Option $3x^2 - 6x - 3$ loses the derivative of $x$ and keeps the $-3$.
""", diff(lambda x: (x**2 + 1) * (x - 3), X), [2 * X, 2 * X * (X - 3), 3 * X**2 - 6 * X - 3])

q("medium", AP, "Find the values of $x$ at which the curve $y = x^3 - 27x$ has turning points.",
  "$x = 3$ or $x = -3$", ["$x = 9$ or $x = -9$", "$x = 0$ or $x = 9$", r"$x = 3\sqrt{3}$ or $x = -3\sqrt{3}$"], "A", r"""
At a turning point, $\dfrac{dy}{dx} = 0$:

$3x^2 - 27 = 0$

$x^2 = 9$

$x = 3$ or $x = -3$

Option $x = 9$ or $x = -9$ forgets to take the square root. Option $x = 0$ or $x = 9$ solves $3x^2 - 27x = 0$. Option $x = 3\sqrt{3}$ or $x = -3\sqrt{3}$ solves $x^2 = 27$; there the curve cuts the $x$-axis.
""", Roots(*[x for x in range(-50, 50) if diff(lambda x: x**3 - 27 * x, x) == 0]), [Roots(9, -9), Roots(0, 9), Roots(27**0.5, -(27**0.5))])

q("medium", AP, "Find the minimum value of $y = x^2 - 10x + 7$.",
  "$-18$", ["$5$", "$7$", "$82$"], "B", r"""
$\dfrac{dy}{dx} = 2x - 10 = 0$, so $x = 5$

Put $x = 5$ into the equation of the curve:

$y = 25 - 50 + 7 = -18$

Option $5$ is the value of $x$, not of $y$. Option $7$ is the value of $y$ when $x = 0$. Option $82$ adds $50$ instead of subtracting it.
""", min(F(x, 4) ** 2 - 10 * F(x, 4) + 7 for x in range(-100, 100)), [5, 7, 25 + 50 + 7])

m = diff(lambda x: x**2 + 1, 2)
q("medium", AP, "Find the equation of the tangent to the curve $y = x^2 + 1$ at the point $(2, 5)$.",
  "$y = 4x - 3$", ["$y = 4x + 5$", "$y = 2x + 1$", "$y = 4x + 13$"], "C", r"""
$\dfrac{dy}{dx} = 2x$, so the gradient at $x = 2$ is $4$.

The tangent passes through $(2, 5)$:

$y - 5 = 4(x - 2)$

$y = 4x - 3$

Option $y = 4x + 5$ uses $5$ as the $y$-intercept. Option $y = 2x + 1$ uses a gradient of $2$, from $2x$ without putting $x = 2$. Option $y = 4x + 13$ adds $8$ instead of subtracting it.
""", formula("y", lambda v: m * (v["x"] - 2) + 5), [formula("y", lambda v: 4 * v["x"] + 5), formula("y", lambda v: 2 * (v["x"] - 2) + 5), formula("y", lambda v: 4 * v["x"] + 13)])

q("medium", AP, "After $t$ seconds, the velocity of a car is $v$ m/s, where $v = 3t^2 - 4t + 1$. Find its acceleration after $3$ seconds.",
  "$14$ m/s²", ["$16$ m/s²", "$18$ m/s²", "$5$ m/s²"], "D", r"""
Acceleration is the rate of change of velocity:

$a = \dfrac{dv}{dt} = 6t - 4$

When $t = 3$: $a = 18 - 4 = 14$ m/s²

Option $16$ m/s² is the size of the **velocity**, $27 - 12 + 1$. Option $18$ m/s² forgets the $-4$. Option $5$ m/s² uses $3t - 4$.
""", diff(lambda t: 3 * t**2 - 4 * t + 1, 3), [27 - 12 + 1, 18, 9 - 4])

q("medium", LI, r"Find the value of $\displaystyle\lim_{h \to 0}\dfrac{(4 + h)^2 - 16}{h}$.",
  "$8$", ["$0$", "$16$", "$4$"], "A", r"""
Expand the top:

$\dfrac{16 + 8h + h^2 - 16}{h} = \dfrac{8h + h^2}{h} = 8 + h$

As $h \to 0$, $8 + h \to 8$.

(This is the gradient of $y = x^2$ at $x = 4$.)

Option $0$ looks only at the top. Option $16$ is the value of $4^2$. Option $4$ loses the $2$ in $2 \times 4 \times h$.
""", limit(lambda h: ((4 + h) ** 2 - 16) / h, 0), [0, 16, 4])

q("medium", DI, r"If $y = 4\sqrt{x}$, find $\dfrac{dy}{dx}$.",
  r"$\frac{2}{\sqrt{x}}$", [r"$\frac{4}{\sqrt{x}}$", r"$2\sqrt{x}$", r"$8\sqrt{x}$"], "B", r"""
Write the root as a power: $y = 4x^{\frac{1}{2}}$

$\dfrac{dy}{dx} = 4 \times \dfrac{1}{2} \times x^{-\frac{1}{2}} = \dfrac{2}{\sqrt{x}}$

Option $\frac{4}{\sqrt{x}}$ forgets to multiply by $\frac{1}{2}$. Option $2\sqrt{x}$ doesn't reduce the power. Option $8\sqrt{x}$ divides by $\frac{1}{2}$ instead of multiplying, and doesn't reduce the power.
""", 2 / sqrt(X), [4 / sqrt(X), 2 * sqrt(X), 8 * sqrt(X)])
assert abs((4 * sqrt(X + F(1, 1000)) - 4 * sqrt(X - F(1, 1000))) * 500 - 2 / sqrt(X)) < 1e-6

q("medium", LI, r"Find the value of $\displaystyle\lim_{x \to \infty}\dfrac{6x + 5}{2x - 1}$.",
  "$3$", ["$-5$", "$11$", "$0$"], "C", r"""
Divide the top and the bottom by $x$:

$\dfrac{6 + \frac{5}{x}}{2 - \frac{1}{x}}$

As $x$ becomes very large, $\dfrac{5}{x}$ and $\dfrac{1}{x}$ both tend to $0$, so the fraction tends to

$\dfrac{6}{2} = 3$

Option $-5$ is the value when $x = 0$. Option $11$ is the value when $x = 1$. Option $0$ is the limit of $\frac{5}{x}$, not of the whole fraction.
""", round(float(F(6 * 10**12 + 5, 2 * 10**12 - 1)), 9), [-5, 11, 0])

# ======================= HARD =======================
q("hard", DI, r"If $y = \dfrac{x}{x + 2}$, find $\dfrac{dy}{dx}$.",
  r"$\frac{2}{(x + 2)^2}$", ["$1$", r"$-\frac{2}{(x + 2)^2}$", r"$\frac{2x + 2}{(x + 2)^2}$"], "D", r"""
Use the quotient rule, with $u = x$ and $v = x + 2$:

$\dfrac{dy}{dx} = \dfrac{v\frac{du}{dx} - u\frac{dv}{dx}}{v^2} = \dfrac{(x + 2) \times 1 - x \times 1}{(x + 2)^2} = \dfrac{2}{(x + 2)^2}$

Option $1$ divides the derivative of the top by the derivative of the bottom. Option $-\frac{2}{(x + 2)^2}$ subtracts in the wrong order. Option $\frac{2x + 2}{(x + 2)^2}$ adds the two parts instead of subtracting.
""", diff(lambda x: x / (x + 2), X), [1, -2 / (X + 2) ** 2, (2 * X + 2) / (X + 2) ** 2])

q("hard", AP, "Two positive numbers have a sum of $12$. Find the **greatest** possible value of the product of one number and the square of the other.",
  "$256$", ["$216$", "$128$", "$8$"], "A", r"""
Let the number that is squared be $x$. Then the other is $12 - x$:

$P = x^2(12 - x) = 12x^2 - x^3$

$\dfrac{dP}{dx} = 24x - 3x^2 = 3x(8 - x) = 0$

$x$ is positive, so $x = 8$, and the other number is $4$.

$P = 8^2 \times 4 = 256$

($\frac{dP}{dx}$ changes from positive to negative at $x = 8$, so this is a maximum.)

Option $216$ takes both numbers as $6$. Option $128$ squares the $4$ instead of the $8$. Option $8$ is the value of $x$.
""", max(F(x, 10) ** 2 * (12 - F(x, 10)) for x in range(1, 120)), [6**2 * 6, 4**2 * 8, 8])

f = lambda x: x**3 - 3 * x**2 - 9 * x + 5
turn = [x for x in range(-50, 50) if diff(f, x) == 0]
q("hard", AP, "Find the **maximum** value of $y$ at a turning point of the curve $y = x^3 - 3x^2 - 9x + 5$.",
  "$10$", ["$-22$", "$5$", "$-1$"], "B", r"""
$\dfrac{dy}{dx} = 3x^2 - 6x - 9 = 3(x - 3)(x + 1) = 0$

$x = 3$ or $x = -1$

- Near $x = -1$, the gradient changes from positive to negative, so this is a **maximum**.
- Near $x = 3$, it changes from negative to positive, so this is a minimum.

When $x = -1$: $y = -1 - 3 + 9 + 5 = 10$

Option $-22$ is the minimum value, at $x = 3$. Option $5$ is the value of $y$ when $x = 0$. Option $-1$ is the value of $x$.
""", next(f(x) for x in turn if diff(f, x - F(1, 9)) > 0 > diff(f, x + F(1, 9))), [f(3), f(0), -1])

q("hard", AP, r"The cost, in thousands of naira, of running a machine at speed $x$ is $C = 2x + \dfrac{200}{x}$, where $x$ is positive. Find the **least** value of $C$.",
  "$40$", ["$10$", "$20$", "$202$"], "C", r"""
$\dfrac{dC}{dx} = 2 - \dfrac{200}{x^2} = 0$

$x^2 = 100$, so $x = 10$ ($x$ is positive)

$C = 2 \times 10 + \dfrac{200}{10} = 20 + 20 = 40$

Option $10$ is the value of $x$. Option $20$ is only one of the two parts of $C$. Option $202$ is the value when $x = 1$.
""", min(2 * F(x, 10) + 200 / F(x, 10) for x in range(1, 2000)), [10, 20, 202])

q("hard", DI, r"If $y = x(2x - 1)^3$, find the value of $\dfrac{dy}{dx}$ when $x = 1$.",
  "$7$", ["$1$", "$6$", "$4$"], "D", r"""
Use the product rule, with $u = x$ and $v = (2x - 1)^3$. By the chain rule,

$\dfrac{dv}{dx} = 3(2x - 1)^2 \times 2 = 6(2x - 1)^2$

$\dfrac{dy}{dx} = (2x - 1)^3 + 6x(2x - 1)^2$

When $x = 1$: $1 + 6 = 7$

Option $1$ is only the first part. Option $6$ is only the second part. Option $4$ forgets to multiply by $2$ in the chain rule: $1 + 3$.
""", diff(lambda x: x * (2 * x - 1) ** 3, 1), [1, 6, 1 + 3])

s = lambda t: t**3 - 9 * t**2 + 24 * t
q("hard", AP, "After $t$ seconds, a particle is $s$ metres from a point $O$, where $s = t^3 - 9t^2 + 24t$. After how many seconds does the particle **first** come to rest?",
  "$2$", ["$4$", "$3$", "$8$"], "A", r"""
The particle is at rest when its velocity is $0$:

$v = \dfrac{ds}{dt} = 3t^2 - 18t + 24 = 0$

$t^2 - 6t + 8 = 0$

$(t - 2)(t - 4) = 0$, so $t = 2$ or $t = 4$

It **first** comes to rest after $2$ seconds.

Option $4$ is the second time. Option $3$ is when the **acceleration** is $0$. Option $8$ is the product of the two times.
""", next(t for t in range(0, 50) if diff(s, t) == 0), [4, 3, 2 * 4])

q("hard", AP, "The curve $y = ax^2 + bx$ passes through the point $(1, 5)$, and its gradient at that point is $8$. Find $a$.",
  "$3$", ["$2$", "$8$", "$-3$"], "B", r"""
- The curve passes through $(1, 5)$: $a + b = 5$
- $\dfrac{dy}{dx} = 2ax + b$, and it is $8$ when $x = 1$: $2a + b = 8$

Subtract the first equation from the second: $a = 3$ (and $b = 2$).

Option $2$ is the value of $b$. Option $8$ is the gradient. Option $-3$ subtracts in the wrong order.
""", next(a for a in range(-20, 21) for b in range(-20, 21) if a + b == 5 and diff(lambda x: a * x**2 + b * x, 1) == 8), [2, 8, 5 - 8])

paper.write(sys.argv[1])
