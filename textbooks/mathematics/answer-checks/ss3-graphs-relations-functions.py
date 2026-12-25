r"""SS3 Algebraic graphs, relations and functions (revision) questions (New General Mathematics SS3, Chapter 17).

Original questions that follow the chapter: functions and relations, linear and quadratic graphs, regions, linear programming
and quadratic inequalities. (No drawings: each graph is described in words.)
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-graphs-relations-functions.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Roots, formula, region

paper = Paper("Mathematics", "Algebra")
q = paper.q
FN, GR, QI, LI = "Functions and relations", "Graphs of linear and quadratic functions", "Quadratic inequalities", "Linear inequalities"
def sets(v): return r"$\lbrace " + ", ".join(map(str, v)) + r" \rbrace$"
def pairs(v): return r"$\lbrace " + ", ".join(f"({a}, {b})" for a, b in v) + r" \rbrace$"
def kind(ps):
    images = max(sum(a == x for a, _ in ps) for x, _ in ps); sources = max(sum(b == y for _, b in ps) for _, y in ps)
    return ("many" if sources > 1 else "one") + "-to-" + ("many" if images > 1 else "one")
def curve(f): return formula("y", lambda v: f(F(v["x"])))

# ======================= EASY =======================
f = lambda x: 3 * x * x - 4
q("easy", FN, "If $f(x) = 3x^2 - 4$, find $f(-2)$.",
  "$8$", ["$-16$", "$32$", "$-10$"], "A", r"""
Put $-2$ in the place of $x$:

$f(-2) = 3 \times (-2)^2 - 4 = 3 \times 4 - 4 = 8$

Option $-16$ takes $(-2)^2$ as $-4$. Option $32$ squares $3 \times (-2)$ instead of squaring only $-2$. Option $-10$ forgets to square: $3 \times (-2) - 4$.
""", f(-2), [3 * -4 - 4, 36 - 4, -6 - 4])

q("easy", FN, r"The function $f : x \to 2x - 1$ has the domain $\lbrace 0, 1, 2, 3 \rbrace$. Find its range.",
  sets([-1, 1, 3, 5]), [sets([0, 1, 2, 3]), sets([1, 3, 5]), sets([1, 3, 5, 7])], "B", r"""
The range is the set of images. Work out $2x - 1$ for each $x$ in the domain:

- $x = 0$ gives $-1$
- $x = 1$ gives $1$
- $x = 2$ gives $3$
- $x = 3$ gives $5$

The range is $\lbrace -1, 1, 3, 5 \rbrace$.

Option $\lbrace 0, 1, 2, 3 \rbrace$ is the domain. Option $\lbrace 1, 3, 5 \rbrace$ leaves out the image of $0$. Option $\lbrace 1, 3, 5, 7 \rbrace$ uses $2x + 1$.
""", sets(sorted(2 * x - 1 for x in range(4))), [sets(range(4)), sets(2 * x - 1 for x in range(1, 4)), sets(2 * x + 1 for x in range(4))])

q("easy", GR, "Where does the curve $y = (x - 3)(x + 5)$ cut the $y$-axis?",
  "$y = -15$", ["$y = 15$", "$y = 2$", "$y = 3$"], "C", r"""
On the $y$-axis, $x = 0$:

$y = (0 - 3)(0 + 5) = -3 \times 5 = -15$

Option $y = 15$ loses the minus sign. Option $y = 2$ adds $-3$ and $5$ instead of multiplying them. Option $y = 3$ is one of the values of $x$ where the curve cuts the **$x$-axis**.
""", curve(lambda x: F((0 - 3) * (0 + 5))), [curve(lambda x: F(15)), curve(lambda x: F(2)), curve(lambda x: F(3))])

rel = [[(1, 4), (2, 4), (3, 4)], [(1, 2), (2, 3), (3, 1)], [(0, 0), (1, 1), (-1, 1)], [(1, 2), (1, 3), (2, 4)]]
q("easy", FN, "Which of these relations is **not** a function?",
  pairs(rel[3]), [pairs(rel[0]), pairs(rel[1]), pairs(rel[2])], "D", r"""
In a function, every element of the domain has **exactly one** image.

In $\lbrace (1, 2), (1, 3), (2, 4) \rbrace$, the element $1$ has two images, $2$ and $3$. So it is not a function.

- Option $\lbrace (1, 4), (2, 4), (3, 4) \rbrace$ is a function. Different elements may have the same image.
- Option $\lbrace (1, 2), (2, 3), (3, 1) \rbrace$ is a function. Each element has one image.
- Option $\lbrace (0, 0), (1, 1), (-1, 1) \rbrace$ is a function. It is part of $y = x^2$.
""", next(pairs(r) for r in rel if len({a for a, _ in r}) < len(r)), [pairs(r) for r in rel[:3]])

q("easy", FN, r"$A = \lbrace -2, -1, 1, 2 \rbrace$ and $B = \lbrace 1, 4 \rbrace$. The relation from $A$ to $B$ is $x \to x^2$. What kind of relation is it?",
  "many-to-one", ["one-to-one", "one-to-many", "many-to-many"], "A", r"""
- $-2$ and $2$ both go to $4$
- $-1$ and $1$ both go to $1$

Many elements of $A$ can have the same image, but each element has only one image. So the relation is **many-to-one**.

Option "one-to-one" needs a different image for each element. Option "one-to-many" needs an element of $A$ with more than one image. Option "many-to-many" needs both.
""", kind([(x, x * x) for x in (-2, -1, 1, 2)]), ["one-to-one", "one-to-many", "many-to-many"])

q("easy", LI, "On a number line, a thick line joins an **open** circle at $-2$ to a **solid** dot at $4$. Which inequality does this show?",
  r"$-2 < x \le 4$", [r"$-2 \le x < 4$", "$-2 < x < 4$", r"$-2 \le x \le 4$"], "B", r"""
- An open circle means that the number is **not** included, so $x > -2$.
- A solid dot means that the number **is** included, so $x \le 4$.

Together: $-2 < x \le 4$

Option $-2 \le x < 4$ has the two ends the wrong way round. Option $-2 < x < 4$ leaves out $4$. Option $-2 \le x \le 4$ includes $-2$.
""", region(lambda x: x > -2 and x <= 4), [region(lambda x: -2 <= x < 4), region(lambda x: -2 < x < 4), region(lambda x: -2 <= x <= 4)])

four = {"$y = 4 + 3x - x^2$": lambda x: 4 + 3 * x - x * x, "$y = x^2 - 3x - 4$": lambda x: x * x - 3 * x - 4, "$y = 4 - 3x - x^2$": lambda x: 4 - 3 * x - x * x, "$y = 4 + 3x + x^2$": lambda x: 4 + 3 * x + x * x}
hit = [k for k, g in four.items() if g(-1) == g(4) == 0 and g(1) > 0]; assert len(hit) == 1
q("easy", GR, r"A curve is shaped like an upside-down U ($\cap$). It cuts the $x$-axis at $x = -1$ and $x = 4$. Which of these could be its equation?",
  "$y = 4 + 3x - x^2$", ["$y = x^2 - 3x - 4$", "$y = 4 - 3x - x^2$", "$y = 4 + 3x + x^2$"], "C", r"""
The roots are $-1$ and $4$, so the factors are $(x + 1)$ and $(x - 4)$:

$(x + 1)(x - 4) = x^2 - 3x - 4$

The curve is $\cap$-shaped, so the $x^2$ term must be negative. Change all the signs:

$y = 4 + 3x - x^2$

Option $y = x^2 - 3x - 4$ has the right roots, but it is U-shaped. Option $y = 4 - 3x - x^2$ has the roots $-4$ and $1$. Option $y = 4 + 3x + x^2$ is U-shaped and never cuts the $x$-axis.
""", curve(four[hit[0]]), [curve(four[k]) for k in list(four)[1:]])

q("easy", FN, r"For which value of $x$ is the function $f(x) = \dfrac{5}{2x - 6}$ **not** defined?",
  "$x = 3$", ["$x = 0$", "$x = 6$", "$x = -3$"], "D", r"""
A fraction is not defined when its denominator is $0$:

$2x - 6 = 0$, so $x = 3$

Option $x = 0$ gives $-\frac{5}{6}$, which is a proper value. Option $x = 6$ forgets to divide by $2$. Option $x = -3$ has the wrong sign; it gives $-\frac{5}{12}$.
""", next(formula("x", lambda _: F(x)) for x in range(-50, 50) if 2 * x - 6 == 0), [formula("x", lambda _: F(0)), formula("x", lambda _: F(6)), formula("x", lambda _: F(-3))])

# ======================= MEDIUM =======================
q("medium", FN, "If $f(x) = 2x + 5$ and $f(k) = 17$, find $k$.",
  "$6$", ["$39$", "$11$", "$12$"], "A", r"""
$f(k) = 2k + 5$, so

$2k + 5 = 17$

$2k = 12$, and $k = 6$

Option $39$ finds $f(17)$. Option $11$ adds $5$ to $17$ instead of subtracting it: $22 \div 2$. Option $12$ is the value of $2k$.
""", next(k for k in range(-50, 50) if 2 * k + 5 == 17), [2 * 17 + 5, F(17 + 5, 2), 12])

q("medium", QI, "For what range of values of $x$ is the curve $y = x^2 + x - 6$ **below** the $x$-axis?",
  "$-3 < x < 2$", ["$-2 < x < 3$", "$x < -3$ or $x > 2$", "$x < 2$"], "B", r"""
The curve cuts the $x$-axis where $(x + 3)(x - 2) = 0$, at $x = -3$ and $x = 2$.

It is U-shaped, so it is below the $x$-axis between these points:

$-3 < x < 2$

Option $-2 < x < 3$ has the signs of the roots wrong. Option $x < -3$ or $x > 2$ is where the curve is **above** the $x$-axis. Option $x < 2$ includes values such as $x = -5$, where $y = 14$.
""", region(lambda x: x * x + x - 6 < 0), [region(lambda x: -2 < x < 3), region(lambda x: x < -3 or x > 2), region(lambda x: x < 2)])

four = {"$y = 6 + 4x - 2x^2$": lambda x: 6 + 4 * x - 2 * x * x, "$y = 3 + 2x - x^2$": lambda x: 3 + 2 * x - x * x, "$y = 6 - 4x - 2x^2$": lambda x: 6 - 4 * x - 2 * x * x, "$y = 2x^2 - 4x - 6$": lambda x: 2 * x * x - 4 * x - 6}
hit = [k for k, g in four.items() if (g(-1), g(3), g(0)) == (0, 0, 6)]; assert len(hit) == 1
q("medium", GR, "A quadratic curve cuts the $x$-axis at $(-1, 0)$ and $(3, 0)$, and the $y$-axis at $(0, 6)$. Find its equation.",
  "$y = 6 + 4x - 2x^2$", ["$y = 3 + 2x - x^2$", "$y = 6 - 4x - 2x^2$", "$y = 2x^2 - 4x - 6$"], "C", r"""
The roots are $-1$ and $3$, so $y = a(x + 1)(x - 3)$.

At $(0, 6)$: $6 = a \times 1 \times (-3)$, so $a = -2$

$y = -2(x^2 - 2x - 3) = 6 + 4x - 2x^2$

Option $y = 3 + 2x - x^2$ has the right roots, but it cuts the $y$-axis at $3$. Option $y = 6 - 4x - 2x^2$ has the roots $-3$ and $1$. Option $y = 2x^2 - 4x - 6$ cuts the $y$-axis at $-6$.
""", curve(four[hit[0]]), [curve(four[k]) for k in list(four)[1:]])

X = F(formula("x", lambda v: v["x"])[2])
m, c = next((m, c) for m in range(-9, 10) for c in range(-9, 10) if [m * t + c for t in (1, 2, 3, 4)] == [5, 8, 11, 14])
q("medium", FN, r"A mapping takes $1 \to 5$, $2 \to 8$, $3 \to 11$ and $4 \to 14$. Find the image of $x$.",
  "$3x + 2$", ["$x + 4$", "$5x$", "$2x + 3$"], "D", r"""
When $x$ goes up by $1$, the image goes up by $3$. So the rule starts with $3x$.

$x = 1$ gives $3$, but the image is $5$, so add $2$:

$x \to 3x + 2$

**Check:** $x = 4$ gives $12 + 2 = 14$ ✓

Option $x + 4$ is right only for $x = 1$. Option $5x$ is also right only for $x = 1$. Option $2x + 3$ mixes up the $3$ and the $2$.
""", m * X + c, [X + 4, 5 * X, 2 * X + 3])

m, c = next((m, c) for m in range(-20, 21) for c in range(-20, 21) if 2 * m + c == 1 and 5 * m + c == 10)
q("medium", FN, "$f(x) = ax + b$, where $a$ and $b$ are constants. If $f(2) = 1$ and $f(5) = 10$, find $f(-1)$.",
  "$-8$", ["$-2$", "$8$", "$-5$"], "A", r"""
- $2a + b = 1$
- $5a + b = 10$

Subtract: $3a = 9$, so $a = 3$ and $b = 1 - 6 = -5$

$f(x) = 3x - 5$, so $f(-1) = -3 - 5 = -8$

Option $-2$ uses $x = 1$ instead of $x = -1$. Option $8$ loses the minus sign. Option $-5$ is the value of $b$, which is $f(0)$.
""", m * -1 + c, [m + c, 8, c])

four = [(2, 4), (0, 5), (1, 3), (3, 0)]
q("medium", LI, r"Which of these points is in the region where $y < 2x + 1$ **and** $x + y \ge 4$?",
  "$(2, 4)$", ["$(0, 5)$", "$(1, 3)$", "$(3, 0)$"], "B", r"""
Test each point in both inequalities.

$(2, 4)$: $4 < 5$ ✓ and $6 \ge 4$ ✓

- Option $(0, 5)$: $5 < 1$ is false.
- Option $(1, 3)$: $3 < 3$ is false. The point is on the line $y = 2x + 1$, which is not in the region.
- Option $(3, 0)$: $0 < 7$ is true, but $3 \ge 4$ is false.
""", next(f"$({a}, {b})$" for a, b in four if b < 2 * a + 1 and a + b >= 4), ["$(0, 5)$", "$(1, 3)$", "$(3, 0)$"])

g = lambda x: x * x - 6 * x + 2
q("medium", GR, "What is the equation of the line of symmetry of the curve $y = x^2 - 6x + 2$?",
  "$x = 3$", ["$x = -3$", "$x = 6$", "$y = 3$"], "C", r"""
The line of symmetry goes through the lowest point of the curve. Complete the square:

$y = (x - 3)^2 - 7$

$y$ is least when $x = 3$, so the line of symmetry is $x = 3$.

**Check:** $x = 2$ and $x = 4$ are the same distance from the line, and both give $y = -6$ ✓

Option $x = -3$ has the wrong sign. Option $x = 6$ forgets to halve the $6$. Option $y = 3$ is a horizontal line, but the line of symmetry is vertical.
""", next(formula("x", lambda _: F(s)) for s in range(-20, 21) if all(g(s - d) == g(s + d) for d in range(5))), [formula("x", lambda _: F(-3)), formula("x", lambda _: F(6)), formula("y", lambda _: F(3))])

q("medium", LI, "A trader has ₦60,000 to spend on goods. A bag of maize costs ₦4,000 and a bag of beans costs ₦6,000. The trader buys $x$ bags of maize and $y$ bags of beans. Which inequality must be true?",
  r"$2x + 3y \le 30$", [r"$3x + 2y \le 30$", r"$2x + 3y \ge 30$", r"$x + y \le 30$"], "D", r"""
The total cost can't be more than ₦60,000:

$4\,000x + 6\,000y \le 60\,000$

Divide every term by $2\,000$:

$2x + 3y \le 30$

Option $3x + 2y \le 30$ mixes up the two prices. Option $2x + 3y \ge 30$ means spending ₦60,000 **or more**. Option $x + y \le 30$ ignores the prices.
""", region(lambda x, y: 4000 * x + 6000 * y <= 60000), [region(lambda x, y: 3 * x + 2 * y <= 30), region(lambda x, y: 2 * x + 3 * y >= 30), region(lambda x, y: x + y <= 30)])

q("medium", GR, "The curve $y = x^2 - 3x - 4$ and the line $y = x + 1$ are drawn on the same axes. What are the values of $x$ where they meet?",
  "$x = -1$ or $x = 5$", ["$x = 1$ or $x = -5$", "$x = -1$ or $x = 4$", "$x = 0$ or $x = 4$"], "A", r"""
At the points where they meet, the values of $y$ are equal:

$x^2 - 3x - 4 = x + 1$

$x^2 - 4x - 5 = 0$

$(x + 1)(x - 5) = 0$, so $x = -1$ or $x = 5$

Option $x = 1$ or $x = -5$ has the wrong signs. Option $x = -1$ or $x = 4$ is where the curve cuts the $x$-axis. Option $x = 0$ or $x = 4$ loses the numbers $-4$ and $1$: $x^2 - 4x = 0$.
""", Roots(*[x for x in range(-50, 50) if x * x - 3 * x - 4 == x + 1]), [Roots(1, -5), Roots(-1, 4), Roots(0, 4)])

dom = (2, 4, 6)
q("medium", FN, r"A relation $x \to y$ is given by $x + 2y = 10$. Its domain is $\lbrace 2, 4, 6 \rbrace$. Find its range.",
  sets([2, 3, 4]), [sets([-2, 2, 6]), sets([2, 4, 6]), sets([4, 6, 8])], "B", r"""
Make $y$ the subject: $y = \dfrac{10 - x}{2}$

- $x = 2$ gives $y = 4$
- $x = 4$ gives $y = 3$
- $x = 6$ gives $y = 2$

The range is $\lbrace 2, 3, 4 \rbrace$.

Option $\lbrace -2, 2, 6 \rbrace$ uses $y = 10 - 2x$. Option $\lbrace 2, 4, 6 \rbrace$ is the domain. Option $\lbrace 4, 6, 8 \rbrace$ forgets to divide by $2$.
""", sets(sorted(y for x in dom for y in range(-20, 21) if x + 2 * y == 10)), [sets(sorted(10 - 2 * x for x in dom)), sets(dom), sets(sorted(10 - x for x in dom))])

q("medium", QI, "How many whole numbers $n$ satisfy $n^2 - 7n + 6 < 0$?",
  "$4$", ["$6$", "$5$", "$2$"], "C", r"""
$n^2 - 7n + 6 = (n - 1)(n - 6)$

This is negative when $1 < n < 6$. The whole numbers are $2, 3, 4, 5$, so there are $4$.

Option $6$ includes $1$ and $6$, but these make the expression equal to $0$. Option $5$ is $6 - 1$. Option $2$ is the number of roots.
""", sum(n * n - 7 * n + 6 < 0 for n in range(200)), [6, 5, 2])

# ======================= HARD =======================
plan = [(x, y) for x in range(30) for y in range(30) if 2 * x + 3 * y <= 24 and x + y <= 10]
q("hard", LI, "A tailor uses $2$ m of cloth for a shirt and $3$ m for a gown. The tailor has $24$ m of cloth and can sew at most $10$ items. The profit is ₦500 on a shirt and ₦600 on a gown. Find the greatest possible profit.",
  "₦5,400", ["₦5,000", "₦4,800", "₦6,000"], "D", r"""
Let there be $x$ shirts and $y$ gowns:

- cloth: $2x + 3y \le 24$
- items: $x + y \le 10$

The greatest profit is at a corner of the region. The two lines meet where $2x + 3y = 24$ and $x + y = 10$, which gives $y = 4$ and $x = 6$.

- $(10, 0)$: $10 \times 500 = 5\,000$
- $(0, 8)$: $8 \times 600 = 4\,800$
- $(6, 4)$: $6 \times 500 + 4 \times 600 = 3\,000 + 2\,400 = 5\,400$

Option ₦5,000 makes only shirts. Option ₦4,800 makes only gowns. Option ₦6,000 needs $10$ gowns, but they would use $30$ m of cloth.
""", max(500 * x + 600 * y for x, y in plan), [max(500 * x for x, y in plan if y == 0), max(600 * y for x, y in plan if x == 0), 10 * 600])

q("hard", QI, "A rectangle is $x$ m wide and $(x + 3)$ m long. Its area is **less than** $40$ m². Find the range of values of $x$.",
  "$0 < x < 5$", ["$-8 < x < 5$", "$0 < x < 8$", "$x > 5$"], "A", r"""
$x(x + 3) < 40$

$x^2 + 3x - 40 < 0$

$(x - 5)(x + 8) < 0$, so $-8 < x < 5$

A width must be positive, so $0 < x < 5$.

Option $-8 < x < 5$ includes negative widths. Option $0 < x < 8$ has the signs of the roots wrong. Option $x > 5$ makes the area **more** than $40$ m².
""", region(lambda x: x > 0 and x * (x + 3) < 40), [region(lambda x: -8 < x < 5), region(lambda x: 0 < x < 8), region(lambda x: x > 5)])

b, c = next((b, c) for b in range(-20, 21) for c in range(-20, 21) if c == 6 and 4 + 2 * b + c == 0)
q("hard", FN, "$f(x) = x^2 + px + q$, where $p$ and $q$ are constants. If $f(0) = 6$ and $f(2) = 0$, find $f(5)$.",
  "$6$", ["$56$", "$0$", "$31$"], "B", r"""
- $f(0) = q$, so $q = 6$
- $f(2) = 4 + 2p + 6 = 0$, so $2p = -10$ and $p = -5$

$f(x) = x^2 - 5x + 6$

$f(5) = 25 - 25 + 6 = 6$

Option $56$ uses $p = +5$. Option $0$ leaves out $q$: $25 - 25$. Option $31$ leaves out $px$: $25 + 6$.
""", 25 + 5 * b + c, [25 + 25 + 6, 25 - 25, 25 + 6])

g = next(lambda x, a=a: a * (x - 1) * (x - 5) for a in range(-9, 10) if a * 5 == 10)
q("hard", GR, "A quadratic curve cuts the $x$-axis at $x = 1$ and $x = 5$, and the $y$-axis at $y = 10$. Find the least value of $y$.",
  "$-8$", ["$-4$", "$3$", "$8$"], "C", r"""
$y = a(x - 1)(x - 5)$

When $x = 0$: $10 = a \times (-1) \times (-5) = 5a$, so $a = 2$

The least value is halfway between the roots, at $x = 3$:

$y = 2 \times (3 - 1) \times (3 - 5) = 2 \times 2 \times (-2) = -8$

Option $-4$ takes $a$ as $1$. Option $3$ is the value of $x$. Option $8$ loses the minus sign.
""", min(g(F(n, 10)) for n in range(-100, 200)), [-4, 3, 8])

def count(ok): return sum(ok(x, y) for x in range(-30, 31) for y in range(-30, 31))
q("hard", LI, r"$x$ and $y$ are whole numbers such that $x \ge 1$, $y \ge 2$ and $x + y < 6$. How many points $(x, y)$ satisfy all three inequalities?",
  "$6$", ["$10$", "$3$", "$1$"], "D", r"""
$x + y < 6$ means that $x + y$ is $5$ or less. List the points for each $y$:

- $y = 2$: $x = 1, 2, 3$
- $y = 3$: $x = 1, 2$
- $y = 4$: $x = 1$

Total: $3 + 2 + 1 = 6$ points

Option $10$ uses $x + y \le 6$. Option $3$ leaves out the points where $y = 2$. Option $1$ leaves out the points where $x = 1$ as well.
""", count(lambda x, y: x >= 1 and y >= 2 and x + y < 6), [count(lambda x, y: x >= 1 and y >= 2 and x + y <= 6), count(lambda x, y: x >= 1 and y > 2 and x + y < 6), count(lambda x, y: x > 1 and y > 2 and x + y < 6)])

b, c = next((b, c) for b in range(-30, 31) for c in range(-30, 31) if all(t * t + b * t + c == (t - 3) ** 2 - 4 for t in range(4)))
q("hard", GR, "The lowest point of the curve $y = x^2 + bx + c$ is $(3, -4)$. Find $c$.",
  "$5$", ["$-4$", "$9$", "$13$"], "A", r"""
The lowest point is $(3, -4)$, so

$y = (x - 3)^2 - 4$

$= x^2 - 6x + 9 - 4$

$= x^2 - 6x + 5$

So $c = 5$. (It is the value of $y$ when $x = 0$.)

Option $-4$ is the least value of $y$. Option $9$ forgets to subtract the $4$. Option $13$ adds the $4$ instead of subtracting it.
""", c, [-4, 9, 13])

A, B = (2, 3, 4, 6), (6, 8, 12)
arrows = [(a, b) for a in A for b in B if b % a == 0]
q("hard", FN, r"$A = \lbrace 2, 3, 4, 6 \rbrace$ and $B = \lbrace 6, 8, 12 \rbrace$. An arrow diagram shows the relation \"is a factor of\" from $A$ to $B$. How many arrows does it have?".replace('\\"', '"'),
  "$9$", ["$12$", "$4$", "$7$"], "B", r"""
Draw one arrow for each pair where the first number divides the second:

- $2 \to 6, 8, 12$: $3$ arrows
- $3 \to 6, 12$: $2$ arrows
- $4 \to 8, 12$: $2$ arrows
- $6 \to 6, 12$: $2$ arrows

Total: $3 + 2 + 2 + 2 = 9$

Option $12$ joins every element of $A$ to every element of $B$: $4 \times 3$. Option $4$ gives each element of $A$ only one arrow. Option $7$ adds the numbers of elements in the two sets.
""", len(arrows), [len(A) * len(B), len(A), len(A) + len(B)])

paper.write(sys.argv[1])
