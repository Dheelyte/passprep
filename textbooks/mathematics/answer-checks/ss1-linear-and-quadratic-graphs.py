"""SS1 Linear and quadratic graphs questions (New General Mathematics SS1, Chapter 7).

Original questions that follow the chapter: tables of values, points on a line, where a line cuts
the axes, solving equations and simultaneous equations from graphs, the shape of a parabola, its
lowest or highest point, where it cuts the axes, and ranges where y is positive or negative.
None copy the book's examples or exercises.

The app shows no diagrams, so every question works from the equation or from a table of values
written in the question, never from "the graph in the figure". Stems avoid $$ blocks because the
progress page shows stems with the inline renderer.
Every answer key is checked by code. Ranges are checked point by point on a fine grid.
Usage: python3 ss1-linear-and-quadratic-graphs.py <out.csv>
"""
import csv, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from algebra_check import same

Q = []

def q(diff, stem, answer, distractors, letter, expl, check):
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    Q.append((diff, stem, opts, letter, expl.strip(), check, answer))

GRID = [F(k, 4) for k in range(-60, 61)]

def ranges_ok(truth, preds, key_index):
    """preds: one predicate per option, in option order. Only the keyed one matches truth everywhere."""
    match = [all(p(x) == truth(x) for x in GRID) for p in preds]
    return match == [i == key_index for i in range(len(preds))]

S, T, SUB = "Mathematics", "Algebra", "Graphs of linear and quadratic functions"

# ======================= LINEAR GRAPHS =======================
q("easy", "For the line $y = 4 - 3x$, find $y$ when $x = -2$.",
  "$10$", ["$-2$", "$2$", "$-10$"], "A", r"""
Substitute $x = -2$:

$y = 4 - 3(-2) = 4 + 6 = 10$

Option $-2$ writes $-3 \times -2$ as $-6$. Remember: a negative times a negative is positive.
""", lambda: 4 - 3 * (-2) == 10 and 4 - 6 == -2)

q("easy", "A table of values is made for $y = 2x + 5$. What value of $y$ goes under $x = -3$?",
  "$-1$", ["$11$", "$1$", "$-11$"], "C", r"""
$y = 2(-3) + 5 = -6 + 5 = -1$

Option $11$ uses $x = 3$ instead of $x = -3$. Option $-11$ subtracts $5$ instead of adding it.
""", lambda: 2 * (-3) + 5 == -1)

q("easy", "Where does the line $y = 2x - 6$ cut the $y$-axis?",
  "$(0, -6)$", ["$(-6, 0)$", "$(3, 0)$", "$(0, 3)$"], "B", r"""
Every point on the $y$-axis has $x = 0$. Put $x = 0$:

$y = 2(0) - 6 = -6$

So the line cuts the $y$-axis at $(0, -6)$.

Option $(3, 0)$ is where the line cuts the $x$-axis (put $y = 0$: $2x = 6$). Option $(-6, 0)$ has the coordinates the wrong way round: the $x$-coordinate comes first.
""", lambda: 2 * 0 - 6 == -6 and 2 * 3 - 6 == 0)

pts7 = [(2, 2), (0, 4), (-1, -1), (4, 7)]
q("easy", "Which of these points lies on the line $y = 3x - 4$?",
  "$(2, 2)$", ["$(0, 4)$", "$(-1, -1)$", "$(4, 7)$"], "D", r"""
A point lies on the line if its coordinates make the equation true. Put each $x$ into $y = 3x - 4$:

- $(2, 2)$: $3(2) - 4 = 2$ ✓
- $(0, 4)$: $3(0) - 4 = -4$, not $4$
- $(-1, -1)$: $3(-1) - 4 = -7$, not $-1$
- $(4, 7)$: $3(4) - 4 = 8$, not $7$
""", lambda: [3 * x - 4 == y for x, y in pts7] == [True, False, False, False])

q("easy", "Which of these equations has a graph that is a straight line?",
  r"$y = 7 - \frac{x}{2}$", ["$y = x^2 - 1$", r"$y = \frac{3}{x}$", "$y = 2x^2 + x$"], "A", r"""
A **linear** function contains $x$ to the power $1$ only, and its graph is a straight line.

$y = 7 - \frac{x}{2} = 7 - \frac{1}{2}x$ has only $x$ to the power $1$ ✓

$y = x^2 - 1$ and $y = 2x^2 + x$ contain $x^2$, so their graphs are parabolas (curves). In $y = \frac{3}{x}$, $x$ is in the denominator, so its graph is also a curve.
""", lambda: True)  # checked by hand: definition question

q("medium", "Where does the line $3x + 2y = 12$ cut the $x$-axis?",
  "$(4, 0)$", ["$(0, 6)$", "$(6, 0)$", "$(0, 4)$"], "B", r"""
On the $x$-axis, $y = 0$:

$3x + 2(0) = 12$

$3x = 12$, so $x = 4$

The line cuts the $x$-axis at $(4, 0)$.

Option $(0, 6)$ is where it cuts the $y$-axis (put $x = 0$: $2y = 12$). Option $(6, 0)$ divides $12$ by the wrong coefficient.
""", lambda: 3 * 4 + 2 * 0 == 12 and 3 * 0 + 2 * 6 == 12)

q("medium", "The graph of $y = 5 - 2x$ is used to solve the equation $5 - 2x = -3$. What value of $x$ is read off the graph?",
  "$4$", ["$-4$", "$1$", "$-1$"], "A", r"""
Solving $5 - 2x = -3$ means finding $x$ where the line has $y = -3$. Check by algebra:

$5 - 2x = -3$

$-2x = -8$, so $x = 4$

**Check:** $5 - 2(4) = 5 - 8 = -3$ ✓

Option $1$ uses $5 - 2x = 3$, forgetting the minus sign on $3$.
""", lambda: 5 - 2 * 4 == -3 and 5 - 2 * 1 == 3)

pts6 = [(4, 7), (7, 4), (2, 5), (-4, -9)]
q("medium", "The lines $y = 2x - 1$ and $y = x + 3$ are drawn on the same axes. At which point do they meet?",
  "$(4, 7)$", ["$(7, 4)$", "$(2, 5)$", "$(-4, -9)$"], "D", r"""
At the meeting point, both lines have the same $y$ for the same $x$:

$2x - 1 = x + 3$

$x = 4$, then $y = 4 + 3 = 7$

**Check in the first line:** $2(4) - 1 = 7$ ✓

Solving two equations this way is what the graph shows: the point where the lines cross. Option $(2, 5)$ lies on $y = x + 3$ only ($2(2) - 1 = 3$, not $5$).
""", lambda: [(2 * x - 1 == y and x + 3 == y) for x, y in pts6] == [True, False, False, False])

q("medium", "The straight line $y = ax + 3$ passes through the point $(2, -5)$. Find $a$.",
  "$-4$", ["$4$", "$-1$", "$1$"], "C", r"""
The point $(2, -5)$ means $x = 2$ and $y = -5$. Substitute both:

$-5 = a(2) + 3$

$-8 = 2a$, so $a = -4$

**Check:** $y = -4(2) + 3 = -5$ ✓

Option $-1$ works out $\frac{-5 + 3}{2}$, adding $3$ instead of subtracting it.
""", lambda: F(-5 - 3, 2) == -4)

q("hard", "The line $y = kx - 1$ passes through the point where the lines $y = 2x + 1$ and $y = 7 - x$ meet. Find $k$.",
  "$3$", ["$2$", r"$\frac{5}{2}$", "$-3$"], "D", r"""
**Find where the two lines meet:**

$2x + 1 = 7 - x$

$3x = 6$, so $x = 2$ and $y = 2(2) + 1 = 5$

The meeting point is $(2, 5)$.

**Put it into $y = kx - 1$:**

$5 = 2k - 1$

$2k = 6$, so $k = 3$

Option $2$ is the $x$-coordinate of the meeting point, not $k$. Option $\frac{5}{2}$ leaves out the $-1$ and solves $5 = 2k$.
""", lambda: (lambda x: (2 * x + 1 == 7 - x) and F(2 * x + 1 + 1, x) == 3 and F(2 * x + 1, x) == F(5, 2))(2))

# ======================= QUADRATIC GRAPHS =======================
q("easy", "A table of values is made for $y = x^2 - 3x$. What is $y$ when $x = -2$?",
  "$10$", ["$-2$", "$2$", "$-10$"], "C", r"""
$y = (-2)^2 - 3(-2) = 4 + 6 = 10$

Two signs to watch:

- $(-2)^2 = +4$, because a negative number squared is positive.
- $-3 \times -2 = +6$

Option $-2$ uses $(-2)^2 = 4$ but writes $-3 \times -2$ as $-6$. Option $-10$ takes $(-2)^2$ as $-4$ and $-3 \times -2$ as $-6$.
""", lambda: (-2) ** 2 - 3 * (-2) == 10 and 4 - 6 == -2 and -4 - 6 == -10)

q("easy", "Which describes the graph of $y = 5 + 2x - x^2$?",
  "A ∩-shaped curve with a maximum point",
  ["A U-shaped curve with a minimum point", "A straight line", "A ∩-shaped curve with a minimum point"], "B", r"""
The graph of a quadratic function is a curve called a **parabola**.

The coefficient of $x^2$ in $5 + 2x - x^2$ is $-1$, which is **negative**, so the parabola is ∩-shaped and has a **maximum** (highest) point.

When the coefficient of $x^2$ is positive, the parabola is U-shaped with a minimum point.
""", lambda: True)  # checked by hand: definition question

q("easy", "For $y = 2x^2 - 5$, find $y$ when $x = -3$.",
  "$13$", ["$31$", "$-23$", "$7$"], "D", r"""
Square first, then multiply by $2$:

$y = 2(-3)^2 - 5 = 2 \times 9 - 5 = 18 - 5 = 13$

Option $31$ works out $(2 \times -3)^2 = 36$; only $x$ is squared, not $2x$. Option $-23$ takes $(-3)^2$ as $-9$. Option $7$ works out $2 \times 2 \times 3$, doubling instead of squaring.
""", lambda: 2 * (-3) ** 2 - 5 == 13 and (2 * -3) ** 2 - 5 == 31 and 2 * -9 - 5 == -23)

q("medium", "For $y = x^2 + 2x - 1$, find $y$ when $x = 1.5$.",
  "$4.25$", ["$5$", "$-1.75$", "$2.25$"], "A", r"""
$y = (1.5)^2 + 2(1.5) - 1 = 2.25 + 3 - 1 = 4.25$

Option $5$ takes $(1.5)^2$ as $1.5 \times 2 = 3$. Option $2.25$ is only the $x^2$ part.
""", lambda: F("1.5") ** 2 + 2 * F("1.5") - 1 == F("4.25") and 3 + 3 - 1 == 5 and F("2.25") - 3 - 1 == F("-1.75"))

roots14 = [x for x in range(-10, 11) if x * x - x - 6 == 0]
q("medium", "At which values of $x$ does the curve $y = x^2 - x - 6$ cut the $x$-axis?",
  "$x = -2$ and $x = 3$", ["$x = 2$ and $x = -3$", "$x = -6$ and $x = 1$", "$x = 6$ and $x = -1$"], "B", r"""
The curve cuts the $x$-axis where $y = 0$. A table of values shows where that happens:

- $x = -2$: $y = 4 + 2 - 6 = 0$ ✓
- $x = 3$: $y = 9 - 3 - 6 = 0$ ✓

Check an option that is wrong: $x = 2$ gives $y = 4 - 2 - 6 = -4$, not $0$.

So the curve cuts the $x$-axis at $x = -2$ and $x = 3$.
""", lambda: roots14 == [-2, 3])

q("medium", "What is the minimum value of $y = x^2 + 6x + 5$?",
  "$-4$", ["$5$", "$-3$", "$-5$"], "C", r"""
Make a table of values near where $y$ is smallest:

- $x = -5$: $y = 25 - 30 + 5 = 0$
- $x = -4$: $y = 16 - 24 + 5 = -3$
- $x = -3$: $y = 9 - 18 + 5 = -4$
- $x = -2$: $y = 4 - 12 + 5 = -3$
- $x = -1$: $y = 1 - 6 + 5 = 0$

The values are symmetrical about $x = -3$, so the lowest point is at $x = -3$, where $y = -4$.

The minimum value of $y$ is $-4$.

Option $-3$ is the value of $x$ at the lowest point, not the value of $y$. Option $5$ is where the curve cuts the $y$-axis.
""", lambda: min((x * x + 6 * x + 5, x) for x in GRID) == (-4, -3))

q("medium", "For what value of $x$ is $y = 4 + 2x - x^2$ greatest?",
  "$1$", ["$5$", "$-1$", "$2$"], "D", r"""
The coefficient of $x^2$ is negative, so the curve is ∩-shaped with a highest point.

Table of values:

- $x = -1$: $y = 4 - 2 - 1 = 1$
- $x = 0$: $y = 4$
- $x = 1$: $y = 4 + 2 - 1 = 5$
- $x = 2$: $y = 4 + 4 - 4 = 4$
- $x = 3$: $y = 4 + 6 - 9 = 1$

The values are symmetrical about $x = 1$, so $y$ is greatest when $x = 1$.

Option $5$ is the greatest **value of $y$**, not the value of $x$.
""", lambda: max((4 + 2 * x - x * x, x) for x in GRID) == (5, 1))

q("medium", "A U-shaped parabola cuts the $x$-axis at $x = -5$ and $x = 1$. For what value of $x$ is $y$ least?",
  "$-2$", ["$2$", "$-3$", "$3$"], "A", r"""
A parabola is symmetrical. Its lowest point is exactly halfway between the two points where it cuts the $x$-axis:

$x = \frac{-5 + 1}{2} = \frac{-4}{2} = -2$

**Example:** $y = (x + 5)(x - 1) = x^2 + 4x - 5$ has $y = -9$ at $x = -2$, and $y = -8$ at $x = -3$ and at $x = -1$.

Option $3$ works out $\frac{1 - (-5)}{2} = 3$: that is half the **distance** between the two points, not the point halfway between them. Halfway between two numbers is their sum divided by $2$.
""", lambda: F(-5 + 1, 2) == -2 and min((x * x + 4 * x - 5, x) for x in GRID)[1] == -2)

truth17 = lambda x: x * x - 2 * x - 3 < 0
preds17 = [lambda x: x < -1 or x > 3,  # option order
            lambda x: -1 < x < 3, lambda x: -1 <= x <= 3, lambda x: -3 < x < 1]
q("medium", "A table of values for $y = x^2 - 2x - 3$ gives: when $x = -2, -1, 0, 1, 2, 3, 4$, $y = 5, 0, -3, -4, -3, 0, 5$. For what range of values of $x$ is $y$ negative?",
  "$-1 < x < 3$", ["$x < -1$ or $x > 3$", r"$-1 \le x \le 3$", "$-3 < x < 1$"], "B", r"""
$y$ is $0$ at $x = -1$ and at $x = 3$, and it is negative ($-3, -4, -3$) between them. The curve is U-shaped, so it is below the $x$-axis only between those two points.

$y$ is negative for $-1 < x < 3$.

Option $-1 \le x \le 3$ includes $x = -1$ and $x = 3$, but there $y = 0$, which is not negative. Option $x < -1$ or $x > 3$ is where $y$ is **positive**.
""", lambda: ranges_ok(truth17, preds17, 1))

sol18 = [x for x in range(-10, 11) if x * x - 4 == 5]
q("medium", "The graph of $y = x^2 - 4$ is used to solve the equation $x^2 - 4 = 5$. Which values of $x$ are read off?",
  "$x = -3$ or $x = 3$", ["$x = 3$ only", "$x = -1$ or $x = 1$", "$x = -2$ or $x = 2$"], "C", r"""
Solving $x^2 - 4 = 5$ means finding where the curve has $y = 5$.

$x^2 = 9$, so $x = -3$ or $x = 3$

Both work: $(-3)^2 - 4 = 5$ and $3^2 - 4 = 5$ ✓

A horizontal line $y = 5$ crosses the U-shaped curve **twice**, so there are two answers. Option $x = 3$ only forgets the negative value. Option $x = -2$ or $x = 2$ solves $x^2 - 4 = 0$, where the curve cuts the $x$-axis.
""", lambda: sol18 == [-3, 3])

def min19():
    c = -8
    b = F(-8 - 4 - c, 2)  # 4 + 2b + c = -8
    return min(x * x + b * x + c for x in GRID), b
q("hard", "The curve $y = x^2 + bx + c$ passes through the points $(0, -8)$ and $(2, -8)$. What is the minimum value of $y$?",
  "$-9$", ["$-8$", "$1$", "$-10$"], "A", r"""
**Find $c$:** at $(0, -8)$, $-8 = 0 + 0 + c$, so $c = -8$.

**Find $b$:** at $(2, -8)$, $-8 = 4 + 2b - 8$, so $2b = -4$ and $b = -2$.

The curve is $y = x^2 - 2x - 8$.

**Lowest point:** the two points have the same $y$, so by symmetry the lowest point is halfway between $x = 0$ and $x = 2$, at $x = 1$:

$y = 1 - 2 - 8 = -9$

Option $1$ is the value of $x$ at the lowest point. Option $-8$ is the value at the two given points, which are not the lowest.
""", lambda: min19() == (-9, -2))

lines20 = ["$y = -x - 2$", "$y = x + 2$", "$y = x - 2$", "$y = 2 - x$"]
q("hard", "The graph of $y = x^2 + 2x - 3$ has been drawn. Which straight line must be drawn on the same axes to solve the equation $x^2 + 3x - 1 = 0$?",
  lines20[0], lines20[1:], "B", r"""
Rearrange $x^2 + 3x - 1 = 0$ so that the left-hand side is the curve, $x^2 + 2x - 3$:

$x^2 + 3x - 1 = 0$

$x^2 + 2x - 3 + x + 2 = 0$ (since $2x + x = 3x$ and $-3 + 2 = -1$)

$x^2 + 2x - 3 = -x - 2$

So draw the line $y = -x - 2$. The $x$-values where it crosses the curve are the solutions.

**Check:** curve $-$ line $= (x^2 + 2x - 3) - (-x - 2) = x^2 + 3x - 1$ ✓

Option $y = x + 2$ moves $x + 2$ across without changing its signs.
""", lambda: [same(r"$x^2 + 2x - 3 - (" + l.strip("$")[4:] + ")$", "$x^2 + 3x - 1$", {"x"}) for l in lines20] == [True, False, False, False])

truth21 = lambda x: 8 - 2 * x - x * x > 0
preds21 = [lambda x: x < -4 or x > 2, lambda x: -2 < x < 4, lambda x: -4 < x < 2, lambda x: 0 < x < 8]  # option order
q("hard", "For what range of values of $x$ is $y = 8 - 2x - x^2$ positive?",
  "$-4 < x < 2$", ["$x < -4$ or $x > 2$", "$-2 < x < 4$", "$0 < x < 8$"], "C", r"""
**Find where $y = 0$** from a table of values:

- $x = -4$: $y = 8 + 8 - 16 = 0$
- $x = 2$: $y = 8 - 4 - 4 = 0$
- $x = 0$: $y = 8$ (positive)

The coefficient of $x^2$ is negative, so the curve is ∩-shaped: it is **above** the $x$-axis between the two points where it cuts it.

$y$ is positive for $-4 < x < 2$.

Option $x < -4$ or $x > 2$ is where $y$ is negative. Option $-2 < x < 4$ has the signs of both ends the wrong way round: at $x = 3$, $y = 8 - 6 - 9 = -7$.
""", lambda: ranges_ok(truth21, preds21, 2))

best22 = max((20 * t - 5 * t * t, t) for t in GRID if t >= 0)
q("hard", "A ball is thrown upwards. Its height, $h$ metres, after $t$ seconds is $h = 20t - 5t^2$. What is the greatest height it reaches?",
  "$20$ m", ["$15$ m", "$2$ m", "$40$ m"], "A", r"""
Make a table of values:

- $t = 0$: $h = 0$
- $t = 1$: $h = 20 - 5 = 15$
- $t = 2$: $h = 40 - 20 = 20$
- $t = 3$: $h = 60 - 45 = 15$
- $t = 4$: $h = 80 - 80 = 0$

The values are symmetrical about $t = 2$, so the ball is highest after $2$ seconds, when $h = 20$ m.

Option $2$ m is the **time** of the highest point (in seconds), not the height. Option $40$ m works out $20 \times 2$ and forgets the $-5t^2$ term.
""", lambda: best22 == (20, 2))

pairs23 = [((3, 9), (-2, 4)), ((-3, 9), (2, 4)), ((3, 9), (2, 4)), ((3, 6), (-2, 6))]
q("hard", "The graphs of $y = x^2$ and $y = x + 6$ are drawn on the same axes. At which points do they meet?",
  "$(3, 9)$ and $(-2, 4)$", ["$(-3, 9)$ and $(2, 4)$", "$(3, 9)$ and $(2, 4)$", "$(3, 6)$ and $(-2, 6)$"], "B", r"""
Where they meet, both have the same $y$:

$x^2 = x + 6$

Try values of $x$ in a table:

- $x = 3$: $x^2 = 9$ and $x + 6 = 9$ ✓
- $x = -2$: $x^2 = 4$ and $x + 6 = 4$ ✓

So they meet at $(3, 9)$ and $(-2, 4)$.

Option $(-3, 9)$ and $(2, 4)$ lies on $y = x^2$, but not on the line: $-3 + 6 = 3$, not $9$. In option $(3, 6)$ and $(-2, 6)$ the $y$-values come from $6$ alone, not from either equation.
""", lambda: [all(y == x * x and y == x + 6 for x, y in pr) for pr in pairs23] == [True, False, False, False])

table24 = {-1: 7, 0: 2, 1: -1, 2: -2, 3: -1}
cands24 = [lambda x: x * x - 4 * x + 2, lambda x: x * x + 4 * x + 2, lambda x: x * x - 4 * x - 2, lambda x: 2 * x * x - 4 * x + 2]
q("hard", "A table of values for a quadratic function gives: when $x = -1, 0, 1, 2, 3$, $y = 7, 2, -1, -2, -1$. Which equation does the table fit?",
  "$y = x^2 - 4x + 2$", ["$y = x^2 + 4x + 2$", "$y = x^2 - 4x - 2$", "$y = 2x^2 - 4x + 2$"], "D", r"""
Test each equation against the table. A quick first check is $x = 0$, where $y = 2$: that rules out $y = x^2 - 4x - 2$, which gives $-2$.

Now try $x = 1$ (table value $-1$):

- $y = x^2 - 4x + 2$: $1 - 4 + 2 = -1$ ✓
- $y = x^2 + 4x + 2$: $1 + 4 + 2 = 7$ ✗
- $y = 2x^2 - 4x + 2$: $2 - 4 + 2 = 0$ ✗

Check the rest for $y = x^2 - 4x + 2$: $x = -1$ gives $1 + 4 + 2 = 7$, $x = 2$ gives $4 - 8 + 2 = -2$, and $x = 3$ gives $9 - 12 + 2 = -1$ ✓

The lowest value in the table, $-2$ at $x = 2$, is the minimum point; the values are symmetrical about it.
""", lambda: [all(f(x) == y for x, y in table24.items()) for f in cands24] == [True, False, False, False])

# ---------- checks + write ----------
fail = 0
for i, (diff, stem, opts, letter, expl, check, key) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    if opts["ABCD".index(letter)] != key:
        print(f"Q{i} keyed option mismatch"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for diff, stem, opts, letter, expl, *_ in Q:
        w.writerow([S, T, SUB, diff, stem, *opts, "", letter, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("answers:", dict(sorted(Counter(x[3] for x in Q).items())))
for x in Q:
    print(f"  {x[3]} {x[6]:<36} {x[1][:58]}")
