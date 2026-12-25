r"""SS3 Equations and inequalities (revision) questions (New General Mathematics SS3, Chapter 16).

Original questions that follow the chapter: mixed exam-style questions on linear, simultaneous and quadratic equations,
change of subject, inequalities and word problems.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-equations-and-inequalities.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt, pi
from mcq import Paper, Pair, Roots, Equation, formula, region

paper = Paper("Mathematics", "Algebra")
q = paper.q
LE, CS, LI, SI, QE, QI = "Linear equations", "Change of subject of a formula", "Linear inequalities", "Simultaneous equations", "Quadratic equations", "Quadratic inequalities"
def solve(f, lo=-60, hi=61, d=1): return [F(n, d) for n in range(lo * d, hi * d) if f(F(n, d))]
def isx(v): return formula("x", lambda _: v)

# ======================= EASY =======================
q("easy", LE, "Solve $5 - 3x = 17$.",
  "$x = -4$", ["$x = 4$", r"$x = -\frac{22}{3}$", "$x = 12$"], "A", r"""
Subtract $5$ from both sides: $-3x = 12$

Divide by $-3$: $x = -4$

Option $x = 4$ loses the minus sign. Option $x = -\frac{22}{3}$ adds $5$ instead of subtracting it. Option $x = 12$ is the value of $-3x$.
""", isx(solve(lambda x: 5 - 3 * x == 17)[0]), [isx(F(4)), isx(F(-22, 3)), isx(F(12))])

q("easy", LE, r"Solve $\dfrac{15}{x} + 2 = 7$.",
  "$x = 3$", ["$x = 75$", r"$x = \frac{5}{3}$", "$x = 5$"], "B", r"""
$\dfrac{15}{x} = 5$

Multiply both sides by $x$: $15 = 5x$

$x = 3$

Option $x = 75$ multiplies $15$ by $5$ instead of dividing. Option $x = \frac{5}{3}$ adds $2$ to $7$ instead of subtracting it: $\frac{15}{9}$. Option $x = 5$ is the value of $\frac{15}{x}$.
""", isx(solve(lambda x: x and 15 / x + 2 == 7)[0]), [isx(F(75)), isx(F(15, 9)), isx(F(5))])

q("easy", CS, r"Make $R$ the subject of the formula $I = \dfrac{PRT}{100}$.",
  r"$R = \frac{100I}{PT}$", [r"$R = \frac{PTI}{100}$", r"$R = \frac{I}{100PT}$", r"$R = \frac{PT}{100I}$"], "C", r"""
Multiply both sides by $100$: $100I = PRT$

Divide both sides by $PT$: $R = \dfrac{100I}{PT}$

Option $R = \frac{PTI}{100}$ just changes $R$ and $I$ round. Option $R = \frac{I}{100PT}$ divides by $100$ instead of multiplying. Option $R = \frac{PT}{100I}$ is upside down.
""", formula("R", lambda v: F(v["I"]) / (F(v["P"] * v["T"], 100))), [formula("R", lambda v: F(v["P"] * v["T"] * v["I"], 100)), formula("R", lambda v: F(v["I"], 100 * v["P"] * v["T"])), formula("R", lambda v: F(v["P"] * v["T"], 100 * v["I"]))])

q("easy", LI, "Solve the inequality $2x - 7 < 5$.",
  "$x < 6$", ["$x < -1$", "$x > 6$", "$x < 12$"], "D", r"""
Add $7$ to both sides: $2x < 12$

Divide by $2$: $x < 6$

Dividing by a **positive** number doesn't change the sign $<$.

Option $x < -1$ subtracts $7$ instead of adding it. Option $x > 6$ turns the sign round when there is no need to. Option $x < 12$ forgets to divide by $2$.
""", region(lambda x: 2 * x - 7 < 5), [region(lambda x: x < -1), region(lambda x: x > 6), region(lambda x: x < 12)])

q("easy", SI, "Solve the simultaneous equations $x + y = 9$ and $x - y = 5$.",
  "$x = 7, y = 2$", ["$x = 2, y = 7$", "$x = 7, y = -2$", "$x = 14, y = -5$"], "A", r"""
Add the equations: $2x = 14$, so $x = 7$

Put $x = 7$ into the first equation: $7 + y = 9$, so $y = 2$

Option $x = 2, y = 7$ has the two values the wrong way round. Option $x = 7, y = -2$ has a sign mistake; $7 + (-2)$ is $5$, not $9$. Option $x = 14, y = -5$ forgets to divide $14$ by $2$.
""", next(Pair((x, y)) for x in range(-20, 21) for y in range(-20, 21) if x + y == 9 and x - y == 5), [Pair((2, 7)), Pair((7, -2)), Pair((14, -5))])

none = [(a, b, c) for a, b, c in ((1, 0, 9), (1, 0, -9), (1, 9, 0), (1, -6, 9)) if b * b - 4 * a * c < 0]
q("easy", QE, "Which of these equations has **no** real roots?",
  "$x^2 + 9 = 0$", ["$x^2 - 9 = 0$", "$x^2 + 9x = 0$", "$x^2 - 6x + 9 = 0$"], "B", r"""
$x^2 + 9 = 0$ gives $x^2 = -9$. The square of a real number is never negative, so there are no real roots.

- Option $x^2 - 9 = 0$ gives $x^2 = 9$, so $x = 3$ or $x = -3$.
- Option $x^2 + 9x = 0$ gives $x(x + 9) = 0$, so $x = 0$ or $x = -9$.
- Option $x^2 - 6x + 9 = 0$ gives $(x - 3)^2 = 0$, so $x = 3$ twice.
""", Equation(*none[0]), [Equation(1, 0, -9), Equation(1, 9, 0), Equation(1, -6, 9)])

q("easy", QE, "Solve $x^2 - 2x - 15 = 0$.",
  "$x = 5$ or $x = -3$", ["$x = -5$ or $x = 3$", "$x = 5$ or $x = 3$", "$x = 15$ or $x = -1$"], "C", r"""
Find two numbers that multiply to $-15$ and add up to $-2$. They are $-5$ and $3$:

$(x - 5)(x + 3) = 0$

$x = 5$ or $x = -3$

Option $x = -5$ or $x = 3$ doesn't change the signs from the brackets. Option $x = 5$ or $x = 3$ loses a minus sign; the product of the roots must be $-15$. Option $x = 15$ or $x = -1$ has the right product, but its sum is $14$ instead of $2$.
""", Roots(*solve(lambda x: x * x - 2 * x - 15 == 0)), [Roots(-5, 3), Roots(5, 3), Roots(15, -1)])

q("easy", CS, r"Make $r$ the subject of the formula $A = \pi r^2$. ($r$ is positive.)",
  r"$r = \sqrt{\frac{A}{\pi}}$", [r"$r = \frac{\sqrt{A}}{\pi}$", r"$r = \frac{A}{2\pi}$", r"$r = \frac{A^2}{\pi^2}$"], "D", r"""
Divide both sides by $\pi$: $r^2 = \dfrac{A}{\pi}$

Take the square root of **both** sides: $r = \sqrt{\dfrac{A}{\pi}}$

Option $r = \frac{\sqrt{A}}{\pi}$ takes the square root of $A$ only. Option $r = \frac{A}{2\pi}$ divides by $2$ instead of finding the square root. Option $r = \frac{A^2}{\pi^2}$ squares instead of finding the square root.
""", formula("r", lambda v: sqrt(v["A"] / pi)), [formula("r", lambda v: sqrt(v["A"]) / pi), formula("r", lambda v: v["A"] / (2 * pi)), formula("r", lambda v: v["A"] ** 2 / pi**2)])

# ======================= MEDIUM =======================
q("medium", LE, r"Solve $\dfrac{x + 4}{3} - \dfrac{x - 1}{2} = 1$.",
  "$x = 5$", ["$x = -1$", "$x = 10$", r"$x = \frac{1}{5}$"], "A", r"""
Multiply every term by $6$:

$2(x + 4) - 3(x - 1) = 6$

$2x + 8 - 3x + 3 = 6$

$-x = -5$, so $x = 5$

**Check:** $\dfrac{9}{3} - \dfrac{4}{2} = 3 - 2 = 1$ ✓

Option $x = -1$ writes $-3 \times (-1)$ as $-3$. Option $x = 10$ forgets to multiply the $1$ on the right by $6$. Option $x = \frac{1}{5}$ adds the fractions.
""", isx(solve(lambda x: (x + 4) / 3 - (x - 1) / 2 == 1)[0]), [isx(F(-1)), isx(F(10)), isx(F(1, 5))])

def inv(v): # b such that a/b = c/(b + d)
    b = F(v["a"] * v["d"], v["c"] - v["a"]); assert F(v["a"]) / b == F(v["c"]) / (b + v["d"]); return b
q("medium", CS, r"Make $b$ the subject of the formula $\dfrac{a}{b} = \dfrac{c}{b + d}$.",
  r"$b = \frac{ad}{c - a}$", [r"$b = \frac{ad}{c + a}$", r"$b = \frac{c - a}{ad}$", r"$b = \frac{d}{c - a}$"], "B", r"""
Multiply both sides by $b(b + d)$:

$a(b + d) = bc$

$ab + ad = bc$

Bring the terms in $b$ to one side: $ad = bc - ab$

Factorise: $ad = b(c - a)$

$b = \dfrac{ad}{c - a}$

Option $b = \frac{ad}{c + a}$ has a sign mistake with $ab$. Option $b = \frac{c - a}{ad}$ is upside down. Option $b = \frac{d}{c - a}$ doesn't multiply $d$ by $a$.
""", formula("b", inv), [formula("b", lambda v: F(v["a"] * v["d"], v["c"] + v["a"])), formula("b", lambda v: 1 / inv(v)), formula("b", lambda v: F(v["d"], v["c"] - v["a"]))])

q("medium", LI, r"Solve the inequality $\dfrac{2x - 1}{3} - x \ge 2$.",
  r"$x \le -7$", [r"$x \ge -7$", r"$x \le -3$", r"$x \le 7$"], "C", r"""
Multiply every term by $3$:

$2x - 1 - 3x \ge 6$

$-x \ge 7$

Multiply by $-1$ **and turn the sign round**: $x \le -7$

**Check:** $x = -10$ gives $-7 + 10 = 3 \ge 2$ ✓, and $x = 2$ gives $1 - 2 = -1 \ge 2$ ✗

Option $x \ge -7$ forgets to turn the sign round. Option $x \le -3$ forgets to multiply the $2$ by $3$. Option $x \le 7$ loses the minus sign.
""", region(lambda x: (2 * x - 1) / 3 - x >= 2), [region(lambda x: x >= -7), region(lambda x: x <= -3), region(lambda x: x <= 7)])

q("medium", SI, "A boat travels $24$ km down a river in $2$ hours. It takes $3$ hours to come back against the current. Find the speed of the **current**.",
  "$2$ km/h", ["$10$ km/h", "$4$ km/h", "$12$ km/h"], "D", r"""
Let the speed of the boat in still water be $x$ km/h, and the speed of the current $y$ km/h.

- Down the river: $x + y = 24 \div 2 = 12$
- Against the current: $x - y = 24 \div 3 = 8$

Subtract: $2y = 4$, so $y = 2$

**Check:** $x = 10$, $10 + 2 = 12$ and $10 - 2 = 8$ ✓

Option $10$ km/h is the speed of the boat in still water. Option $4$ km/h forgets to divide by $2$. Option $12$ km/h is the speed down the river.
""", next(y for x in range(1, 60) for y in range(1, x) if 2 * (x + y) == 24 and 3 * (x - y) == 24), [10, 4, 12])

rts = Roots(2 + sqrt(7), 2 - sqrt(7)); assert all(abs(r * r - 4 * r - 3) < 1e-9 for r in rts)
q("medium", QE, "Solve $x^2 - 4x - 3 = 0$, leaving your answer in surd form.",
  r"$x = 2 \pm \sqrt{7}$", ["$x = 1$ or $x = 3$", r"$x = -2 \pm \sqrt{7}$", r"$x = 4 \pm \sqrt{7}$"], "A", r"""
Complete the square:

$x^2 - 4x = 3$

$x^2 - 4x + 4 = 3 + 4$

$(x - 2)^2 = 7$

$x = 2 \pm \sqrt{7}$

Option $x = 1$ or $x = 3$ solves $x^2 - 4x + 3 = 0$, with the wrong sign for the $3$. Option $x = -2 \pm \sqrt{7}$ has the wrong sign for the $2$. Option $x = 4 \pm \sqrt{7}$ forgets to halve the $4$.
""", rts, [Roots(1, 3), Roots(-2 + sqrt(7), -2 - sqrt(7)), Roots(4 + sqrt(7), 4 - sqrt(7))])

q("medium", SI, "$x$ and $y$ are positive numbers, $x - y = 2$ and $xy = 24$. Find $x$ and $y$.",
  "$x = 6, y = 4$", ["$x = 4, y = 6$", "$x = 8, y = 3$", "$x = 13, y = 11$"], "B", r"""
From the first equation, $x = y + 2$. Substitute into the second:

$y(y + 2) = 24$

$y^2 + 2y - 24 = 0$

$(y + 6)(y - 4) = 0$, so $y = 4$ ($y$ is positive)

$x = 4 + 2 = 6$

Option $x = 4, y = 6$ gives $x - y = -2$. Option $x = 8, y = 3$ has the right product, but the difference is $5$. Option $x = 13, y = 11$ has a **sum** of $24$, not a product.
""", next(Pair((x, y)) for x in range(1, 50) for y in range(1, 50) if x - y == 2 and x * y == 24), [Pair((4, 6)), Pair((8, 3)), Pair((13, 11))])

q("medium", CS, r"Make $g$ the subject of the formula $T = 2\pi\sqrt{\dfrac{l}{g}}$.",
  r"$g = \frac{4\pi^2l}{T^2}$", [r"$g = \frac{2\pi l}{T^2}$", r"$g = \frac{T^2l}{4\pi^2}$", r"$g = \frac{T^2}{4\pi^2l}$"], "C", r"""
Square both sides:

$T^2 = \dfrac{4\pi^2 l}{g}$

Multiply by $g$: $gT^2 = 4\pi^2 l$

Divide by $T^2$: $g = \dfrac{4\pi^2 l}{T^2}$

Option $g = \frac{2\pi l}{T^2}$ forgets to square $2\pi$. Option $g = \frac{T^2l}{4\pi^2}$ has $T^2$ and $4\pi^2$ the wrong way round. Option $g = \frac{T^2}{4\pi^2l}$ is $\frac{1}{g}$.
""", formula("g", lambda v: v["l"] / (v["T"] / (2 * pi)) ** 2), [formula("g", lambda v: 2 * pi * v["l"] / v["T"] ** 2), formula("g", lambda v: v["T"] ** 2 * v["l"] / (4 * pi**2)), formula("g", lambda v: v["T"] ** 2 / (4 * pi**2 * v["l"]))])

q("medium", LE, "When $5$ is added to half of a number, the result is $2$ less than three-quarters of the number. Find the number.",
  "$28$", ["$12$", "$7$", r"$\frac{28}{5}$"], "D", r"""
Let the number be $n$:

$\dfrac{n}{2} + 5 = \dfrac{3n}{4} - 2$

Multiply every term by $4$: $2n + 20 = 3n - 8$

$n = 28$

**Check:** $14 + 5 = 19$ and $21 - 2 = 19$ ✓

Option $12$ uses $+2$ instead of $-2$. Option $7$ is a quarter of the number. Option $\frac{28}{5}$ adds $\frac{n}{2}$ and $\frac{3n}{4}$ instead of subtracting them.
""", solve(lambda n: n / 2 + 5 == 3 * n / 4 - 2)[0], [solve(lambda n: n / 2 + 5 == 3 * n / 4 + 2)[0], 7, solve(lambda n: n / 2 + 3 * n / 4 == 7, d=5)[0]])

q("medium", LI, r"Find the range of values of $x$ for which $2x + 1 > -5$ **and** $3x - 4 \le 5$.",
  r"$-3 < x \le 3$", [r"$-3 \le x < 3$", r"$-2 < x \le 3$", "$x > -3$"], "A", r"""
Solve each inequality:

- $2x > -6$, so $x > -3$
- $3x \le 9$, so $x \le 3$

Both must be true: $-3 < x \le 3$

Option $-3 \le x < 3$ puts the $\le$ at the wrong end. Option $-2 < x \le 3$ adds $1$ to $-5$ instead of subtracting it. Option $x > -3$ uses only the first inequality.
""", region(lambda x: 2 * x + 1 > -5 and 3 * x - 4 <= 5), [region(lambda x: -3 <= x < 3), region(lambda x: -2 < x <= 3), region(lambda x: x > -3)])

q("medium", QI, "Solve the inequality $x^2 - x - 12 < 0$.",
  "$-3 < x < 4$", ["$-4 < x < 3$", "$x < -3$ or $x > 4$", "$x < 4$"], "B", r"""
$x^2 - x - 12 = (x - 4)(x + 3)$, which is $0$ when $x = 4$ or $x = -3$.

The graph of $y = x^2 - x - 12$ is U-shaped, so it is **below** the $x$-axis between these two values:

$-3 < x < 4$

**Check:** $x = 0$ gives $-12 < 0$ ✓

Option $-4 < x < 3$ has the signs of the roots wrong. Option $x < -3$ or $x > 4$ is where the expression is **positive**. Option $x < 4$ uses only one of the roots.
""", region(lambda x: x * x - x - 12 < 0), [region(lambda x: -4 < x < 3), region(lambda x: x < -3 or x > 4), region(lambda x: x < 4)])

q("medium", QE, "One root of $x^2 + kx - 12 = 0$ is $x = 3$. Find the other root.",
  "$x = -4$", ["$x = 4$", "$x = 1$", "$x = -15$"], "C", r"""
Put $x = 3$ into the equation to find $k$:

$9 + 3k - 12 = 0$, so $3k = 3$ and $k = 1$

$x^2 + x - 12 = 0$

$(x - 3)(x + 4) = 0$, so the other root is $x = -4$

**Check:** the product of the roots is $3 \times (-4) = -12$ ✓

Option $x = 4$ loses the minus sign. Option $x = 1$ is the value of $k$. Option $x = -15$ subtracts $3$ from $-12$ instead of dividing.
""", next(isx(F(r)) for r in range(-50, 50) if all((t - 3) * (t - r) == t * t + (-3 - r) * t - 12 for t in range(4))), [isx(F(4)), isx(F(1)), isx(F(-15))])

# ======================= HARD =======================
q("hard", QE, "A rectangular field is $10$ m longer than it is wide. Its diagonal is $50$ m long. Find the **width** of the field.",
  "$30$ m", ["$40$ m", "$20$ m", "$35$ m"], "D", r"""
Let the width be $w$ m. The length is $(w + 10)$ m, and the diagonal is the hypotenuse of a right-angled triangle:

$w^2 + (w + 10)^2 = 50^2$

$2w^2 + 20w + 100 = 2\,500$

$w^2 + 10w - 1\,200 = 0$

$(w - 30)(w + 40) = 0$, so $w = 30$ (a width can't be negative)

**Check:** $30^2 + 40^2 = 900 + 1\,600 = 50^2$ ✓

Option $40$ m is the length. Option $20$ m takes $50$ m as the width **plus** the length. Option $35$ m is halfway between the width and the length.
""", next(w for w in range(1, 100) if w * w + (w + 10) ** 2 == 2500), [40, F(50 - 10, 2), 35])

def pp(v): # p such that 1/R = 1/p + 2/q
    p = 1 / (F(1, v["R"]) - F(2, v["q"])); return p
q("hard", CS, r"Make $p$ the subject of the formula $\dfrac{1}{R} = \dfrac{1}{p} + \dfrac{2}{q}$.",
  r"$p = \frac{qR}{q - 2R}$", [r"$p = R - \frac{q}{2}$", r"$p = \frac{q - 2R}{qR}$", r"$p = \frac{qR}{q + 2R}$"], "A", r"""
$\dfrac{1}{p} = \dfrac{1}{R} - \dfrac{2}{q} = \dfrac{q - 2R}{qR}$

Turn both sides upside down:

$p = \dfrac{qR}{q - 2R}$

Option $p = R - \frac{q}{2}$ turns each fraction upside down separately, which is not allowed. Option $p = \frac{q - 2R}{qR}$ is $\frac{1}{p}$. Option $p = \frac{qR}{q + 2R}$ adds the fractions instead of subtracting.
""", formula("p", pp), [formula("p", lambda v: v["R"] - F(v["q"], 2)), formula("p", lambda v: 1 / pp(v)), formula("p", lambda v: F(v["q"] * v["R"], v["q"] + 2 * v["R"]))])

pts = sorted(((x, y) for x in range(-20, 21) for y in range(-20, 21) if y == x + 3 and x * x + y * y == 29), reverse=True)
q("hard", SI, "Find the points $(x, y)$ at which $y = x + 3$ and $x^2 + y^2 = 29$ are both true.",
  "$(2, 5)$ and $(-5, -2)$", ["$(5, 2)$ and $(-2, -5)$", "$(-2, 1)$ and $(5, 8)$", "$(2, 5)$ and $(-2, 1)$"], "B", r"""
Substitute $x + 3$ for $y$:

$x^2 + (x + 3)^2 = 29$

$2x^2 + 6x + 9 = 29$

$x^2 + 3x - 10 = 0$

$(x - 2)(x + 5) = 0$, so $x = 2$ or $x = -5$

$y = x + 3$ gives $y = 5$ or $y = -2$. The points are $(2, 5)$ and $(-5, -2)$.

Option $(5, 2)$ and $(-2, -5)$ has $x$ and $y$ the wrong way round. Option $(-2, 1)$ and $(5, 8)$ has the wrong signs for $x$. Option $(2, 5)$ and $(-2, 1)$ has one right point, but $(-2)^2 + 1^2 = 5$, not $29$.
""", f"$({pts[0][0]}, {pts[0][1]})$ and $({pts[1][0]}, {pts[1][1]})$", ["$(5, 2)$ and $(-2, -5)$", "$(-2, 1)$ and $(5, 8)$", "$(2, 5)$ and $(-2, 1)$"])

q("hard", QE, "The roots of $x^2 - 7x + k = 0$ **differ** by $3$. Find $k$.",
  "$10$", ["$40$", "$21$", "$-10$"], "C", r"""
The sum of the roots is $7$ and their difference is $3$. Let the roots be $p$ and $q$:

- $p + q = 7$
- $p - q = 3$

So $p = 5$ and $q = 2$.

$k$ is the product of the roots: $k = 5 \times 2 = 10$

**Check:** $x^2 - 7x + 10 = (x - 5)(x - 2)$ ✓

Option $40$ is $7^2 - 3^2$, which is $4k$. Option $21$ is $7 \times 3$. Option $-10$ has the wrong sign.
""", next(r * (r + 3) for r in range(-50, 50) if r + r + 3 == 7), [40, 21, -10])

q("hard", LI, "Ada has ₦5,000. A pen costs ₦800 and an exercise book costs ₦350. Ada buys one pen, and spends the rest on exercise books. What is the greatest number of exercise books Ada can buy?",
  "$12$", ["$14$", "$11$", "$16$"], "D", r"""
Let the number of exercise books be $n$:

$800 + 350n \le 5\,000$

$350n \le 4\,200$

$n \le 12$

The greatest number is $12$. (Ada spends all the money.)

Option $14$ forgets the pen: $5\,000 \div 350 = 14.28\ldots$ Option $11$ uses $<$ instead of $\le$, but Ada may spend exactly ₦5,000. Option $16$ adds the price of the pen instead of subtracting it: $5\,800 \div 350 = 16.57\ldots$
""", max(n for n in range(100) if 800 + 350 * n <= 5000), [5000 // 350, 11, 5800 // 350])

q("hard", QI, r"Solve the inequality $2x^2 + 5x \ge 3$.",
  r"$x \le -3$ or $x \ge \frac{1}{2}$", [r"$-3 \le x \le \frac{1}{2}$", r"$x \ge \frac{1}{2}$", r"$x \le -\frac{1}{2}$ or $x \ge 3$"], "A", r"""
$2x^2 + 5x - 3 \ge 0$

$(2x - 1)(x + 3) \ge 0$

The expression is $0$ when $x = \dfrac{1}{2}$ or $x = -3$. The graph is U-shaped, so it is above the $x$-axis **outside** these values:

$x \le -3$ or $x \ge \dfrac{1}{2}$

**Check:** $x = 1$ gives $7 \ge 3$ ✓, $x = -4$ gives $12 \ge 3$ ✓ and $x = 0$ gives $0 \ge 3$ ✗

Option $-3 \le x \le \frac{1}{2}$ is where the expression is $0$ or **negative**. Option $x \ge \frac{1}{2}$ leaves out half of the answer. Option $x \le -\frac{1}{2}$ or $x \ge 3$ has the signs of the roots wrong.
""", region(lambda x: 2 * x * x + 5 * x >= 3), [region(lambda x: -3 <= x <= F(1, 2)), region(lambda x: x >= F(1, 2)), region(lambda x: x <= F(-1, 2) or x >= 3)])

q("hard", LE, "One tap fills a tank in $4$ hours, and a second tap fills it in $6$ hours. A drain empties the full tank in $12$ hours. The tank is empty. Both taps are turned on and the drain is left open. How long does it take to fill the tank?",
  "$3$ hours", ["$2$ hours", r"$\frac{12}{5}$ hours", "$22$ hours"], "B", r"""
Work out the part of the tank that is filled in $1$ hour:

$\dfrac{1}{4} + \dfrac{1}{6} - \dfrac{1}{12} = \dfrac{3 + 2 - 1}{12} = \dfrac{4}{12} = \dfrac{1}{3}$

The tank is full after $3$ hours.

Option $2$ hours adds the drain instead of subtracting it: $\frac{6}{12} = \frac{1}{2}$. Option $\frac{12}{5}$ hours ignores the drain. Option $22$ hours adds the three times.
""", next(t for t in range(1, 100) if F(t, 4) + F(t, 6) - F(t, 12) == 1), [1 / (F(1, 4) + F(1, 6) + F(1, 12)), 1 / (F(1, 4) + F(1, 6)), 4 + 6 + 12])

paper.write(sys.argv[1])
