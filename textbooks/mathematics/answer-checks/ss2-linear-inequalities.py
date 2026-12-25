r"""SS2 Linear inequalities questions (New General Mathematics SS2, Chapter 10).

Original questions that follow the chapter: inequalities in one variable, number lines, ranges of
values, regions on the cartesian plane and linear programming. Number lines and graphs are
described in words, because the app shows no diagrams.
None copy the book's examples or exercises.

Checks: see mcq.py. region() finds the points that satisfy the original inequality, and compares
them with the points that satisfy each option. Greatest and least values are found by search.
Usage: python3 ss2-linear-inequalities.py <out.csv>
"""
import os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, region

paper = Paper("Mathematics", "Algebra")
def q(diff, *rest, **kw): paper.q(diff, "Linear inequalities", *rest, **kw)
def ints(f): return [n for n in range(-60, 61) if f(n)]

# ======================= EASY =======================
q("easy", "Solve the inequality $3x - 7 > 8$.",
  "$x > 5$", ["$x < 5$", r"$x > \frac{1}{3}$", r"$x \ge 5$"], "A", r"""
Add $7$ to both sides:

$3x > 15$

Divide both sides by $3$. This is a positive number, so the sign stays the same:

$x > 5$

Option $x < 5$ turns the sign round for no reason. Option $x > \frac{1}{3}$ subtracts $7$ from $8$ instead of adding it. Option $x \ge 5$ includes $5$, but $3 \times 5 - 7 = 8$, which is not greater than $8$.
""", region(lambda x: 3 * x - 7 > 8), [region(lambda x: 3 * x - 7 < 8), region(lambda x: 3 * x > 8 - 7), region(lambda x: 3 * x - 7 >= 8)])

q("easy", "Solve the inequality $9 - 2x < 3$.",
  "$x > 3$", ["$x < 3$", "$x > 6$", "$x > -3$"], "B", r"""
Subtract $9$ from both sides:

$-2x < -6$

Divide both sides by $-2$. When you divide by a **negative** number, the sign turns round:

$x > 3$

**Check:** try $x = 4$: $9 - 8 = 1$, and $1 < 3$ ✓

Option $x < 3$ forgets to turn the sign round. Option $x > 6$ forgets to divide by $2$. Option $x > -3$ loses a minus sign: $-6 \div -2$ is $+3$.
""", region(lambda x: 9 - 2 * x < 3), [region(lambda x: 9 - 2 * x > 3), region(lambda x: -x < -6), region(lambda x: -2 * x < 6)])

q("easy", "On a number line there is an **open** circle at $-3$ and a **solid** circle at $2$, with a line joining them. Which range of values of $x$ does it show?",
  r"$-3 < x \le 2$", [r"$-3 \le x < 2$", r"$-3 \le x \le 2$", r"$x < -3$ or $x \ge 2$"], "C", r"""
An open circle means that the number is **not** included. A solid circle means that it **is** included.

- $x$ is greater than $-3$, but not equal to it.
- $x$ is less than or equal to $2$.

Together: $-3 < x \le 2$

Option $-3 \le x < 2$ has the meanings of the circles the wrong way round. Option $-3 \le x \le 2$ would need two solid circles. Option $x < -3$ or $x \ge 2$ is the part of the number line **outside** the two circles.
""", region(lambda x: x > -3 and x <= 2), [region(lambda x: -3 <= x and x < 2), region(lambda x: -3 <= x and x <= 2), region(lambda x: x < -3 or x >= 2)])

s = ints(lambda n: 4 * n + 1 > 18)
q("easy", "Find the smallest whole number $x$ for which $4x + 1 > 18$.",
  "$5$", ["$4$", "$6$", "$17$"], "D", r"""
$4x > 17$

$x > 4.25$

The smallest whole number greater than $4.25$ is $5$.

**Check:** $4 \times 5 + 1 = 21$ ✓, but $4 \times 4 + 1 = 17$, which is not greater than $18$.

Option $4$ rounds $4.25$ down, but $4$ is not greater than $4.25$. Option $6$ also works, but it is not the smallest. Option $17$ is the number that $4x$ must be greater than.
""", s[0], [s[0] - 1, s[1], 18 - 1])

pts = {"$(1, 3)$": (1, 3), "$(2, 3)$": (2, 3), "$(3, 1)$": (3, 1), "$(0, -2)$": (0, -2)}
ok = [k for k, (x, y) in pts.items() if y > 2 * x - 1]; assert len(ok) == 1
q("easy", "Which of these points is in the region $y > 2x - 1$?",
  "$(1, 3)$", ["$(2, 3)$", "$(3, 1)$", "$(0, -2)$"], "A", r"""
Put each $x$ into $2x - 1$ and compare the result with $y$.

For $(1, 3)$: $2 \times 1 - 1 = 1$, and $3 > 1$ ✓

Option $(2, 3)$: $2 \times 2 - 1 = 3$, and $3$ is **equal** to $3$, not greater. This point is on the boundary line. Option $(3, 1)$: $2 \times 3 - 1 = 5$, and $1$ is less than $5$. Option $(0, -2)$: $2 \times 0 - 1 = -1$, and $-2$ is less than $-1$.
""", ok[0], [k for k in pts if k not in ok])

q("easy", "On a graph, the line $x + y = 4$ is drawn as a **broken** line. The region wanted is the side that contains the point $(0, 0)$. Which inequality describes it?",
  "$x + y < 4$", ["$x + y > 4$", r"$x + y \le 4$", "$x - y < 4$"], "B", r"""
Put $(0, 0)$ into $x + y$:

$0 + 0 = 0$, which is **less** than $4$.

A broken line means that points on the line are not included, so the inequality is $x + y < 4$.

Option $x + y > 4$ is the other side of the line. Option $x + y \le 4$ includes the line, which would then be drawn solid. Option $x - y < 4$ has a different boundary line, $x - y = 4$.
""", region(lambda x, y: x + y < 4), [region(lambda x, y: x + y > 4), region(lambda x, y: x + y <= 4), region(lambda x, y: x - y < 4)])

q("easy", "A bus can carry **at most** $45$ passengers. If there are $x$ passengers in the bus, which inequality is correct?",
  r"$x \le 45$", ["$x < 45$", r"$x \ge 45$", "$x > 45$"], "C", r"""
"At most $45$" means $45$ or fewer. So $x$ can be equal to $45$ or less than $45$:

$x \le 45$

Option $x < 45$ leaves out $45$, but the bus can be full. Option $x \ge 45$ means "at least $45$". Option $x > 45$ means "more than $45$".
""", region(lambda x: not x > 45), [region(lambda x: x < 45), region(lambda x: not x < 45), region(lambda x: x > 45)])

q("easy", r"Solve the inequality $-\dfrac{x}{3} \ge 2$.",
  r"$x \le -6$", [r"$x \ge -6$", r"$x \le 6$", r"$x \le -\frac{2}{3}$"], "D", r"""
Multiply both sides by $-3$. When you multiply by a negative number, the sign turns round:

$x \le -6$

**Check:** try $x = -9$: $-\dfrac{-9}{3} = 3$, and $3 \ge 2$ ✓

Option $x \ge -6$ forgets to turn the sign round. Option $x \le 6$ loses the minus sign: $2 \times (-3) = -6$. Option $x \le -\frac{2}{3}$ divides by $-3$ instead of multiplying.
""", region(lambda x: -x / 3 >= 2), [region(lambda x: x >= -6), region(lambda x: x <= 6), region(lambda x: x <= F(2, -3))])

# ======================= MEDIUM =======================
q("medium", "Solve the inequality $3(x - 2) > 7x + 10$.",
  "$x < -4$", ["$x > -4$", "$x < 4$", "$x < -3$"], "A", r"""
Expand the bracket:

$3x - 6 > 7x + 10$

Collect the terms:

$3x - 7x > 10 + 6$

$-4x > 16$

Divide by $-4$ and turn the sign round:

$x < -4$

Option $x > -4$ forgets to turn the sign round. Option $x < 4$ loses the minus sign. Option $x < -3$ expands the bracket as $3x - 2$; multiply the $2$ by $3$ as well.
""", region(lambda x: 3 * (x - 2) > 7 * x + 10), [region(lambda x: x > -4), region(lambda x: x < 4), region(lambda x: 3 * x - 2 > 7 * x + 10)])

q("medium", r"Solve the inequality $\dfrac{x + 1}{2} - \dfrac{x - 2}{3} \le 3$.",
  r"$x \le 11$", [r"$x \ge 11$", r"$x \le 19$", r"$x \le -4$"], "B", r"""
Multiply **every** term by $6$:

$3(x + 1) - 2(x - 2) \le 18$

$3x + 3 - 2x + 4 \le 18$

$x + 7 \le 18$

$x \le 11$

Option $x \ge 11$ turns the sign round, but both sides were multiplied by a positive number. Option $x \le 19$ expands $-2(x - 2)$ as $-2x - 4$. Option $x \le -4$ forgets to multiply the $3$ on the right by $6$.
""", region(lambda x: (x + 1) / 2 - (x - 2) / 3 <= 3),
  [region(lambda x: x >= 11), region(lambda x: 3 * x + 3 - 2 * x - 4 <= 18), region(lambda x: 3 * x + 3 - 2 * x + 4 <= 3)])

q("medium", r"For what range of values of $x$ are $2x + 7 > 1$ and $5 - x \ge 1$ **both** true?",
  r"$-3 < x \le 4$", [r"$-3 \le x < 4$", r"$-3 < x \le 6$", r"$3 < x \le 4$"], "C", r"""
Solve each one:

- $2x + 7 > 1$ gives $2x > -6$, so $x > -3$
- $5 - x \ge 1$ gives $-x \ge -4$, so $x \le 4$

Both are true when $-3 < x \le 4$.

Option $-3 \le x < 4$ has the two signs mixed up; $4$ is included and $-3$ is not. Option $-3 < x \le 6$ adds $1$ to $5$ instead of subtracting it. Option $3 < x \le 4$ loses the minus sign of $-3$.
""", region(lambda x: 2 * x + 7 > 1 and 5 - x >= 1),
  [region(lambda x: -3 <= x and x < 4), region(lambda x: 2 * x + 7 > 1 and x <= 5 + 1), region(lambda x: x > 3 and x <= 4)])

s = ints(lambda n: -4 < 3 * n - 1 <= 11)
q("medium", r"How many integers $x$ satisfy $-4 < 3x - 1 \le 11$?",
  "$5$", ["$4$", "$6$", "$15$"], "D", r"""
Add $1$ to all three parts:

$-3 < 3x \le 12$

Divide by $3$:

$-1 < x \le 4$

The integers are $0, 1, 2, 3, 4$. There are $5$ of them.

Option $4$ leaves out $0$, which is an integer too. Option $6$ includes $-1$, but $x$ must be **greater** than $-1$. Option $15$ counts the integers from $-3$ to $11$ without solving for $x$.
""", len(s), [len([n for n in s if n != 0]), len(s) + 1, len(ints(lambda n: -4 < n <= 11))])

q("medium", "On a graph, a **solid** straight line passes through $(0, 3)$ and $(6, 0)$. The region wanted is the side that contains the point $(0, 0)$. Which inequality describes it?",
  r"$x + 2y \le 6$", [r"$x + 2y \ge 6$", "$x + 2y < 6$", r"$2x + y \le 6$"], "A", r"""
The line cuts the axes at $x = 6$ and $y = 3$, so its equation is

$\dfrac{x}{6} + \dfrac{y}{3} = 1$, which is $x + 2y = 6$

At $(0, 0)$, $x + 2y = 0$, which is less than $6$. The line is solid, so it is included:

$x + 2y \le 6$

Option $x + 2y \ge 6$ is the other side of the line. Option $x + 2y < 6$ would need a broken line. Option $2x + y \le 6$ has a line through $(0, 6)$ and $(3, 0)$.
""", region(lambda x, y: y <= 3 - F(3, 6) * x), [region(lambda x, y: y >= 3 - F(3, 6) * x), region(lambda x, y: y < 3 - F(3, 6) * x), region(lambda x, y: y <= 6 - 2 * x)])

q("medium", r"Find the range of values of $x$ for which $x + 3 < 4x \le 2x + 14$.",
  r"$1 < x \le 7$", [r"$1 \le x < 7$", r"$1 < x \le \frac{7}{3}$", r"$-1 < x \le 7$"], "B", r"""
Split it into two inequalities:

- $x + 3 < 4x$ gives $3 < 3x$, so $x > 1$
- $4x \le 2x + 14$ gives $2x \le 14$, so $x \le 7$

Together: $1 < x \le 7$

Option $1 \le x < 7$ has the two signs mixed up. Option $1 < x \le \frac{7}{3}$ adds $2x$ to $4x$ instead of subtracting it. Option $-1 < x \le 7$ makes a sign mistake in the first part; try $x = 0$: $3 < 0$ is false.
""", region(lambda x: x + 3 < 4 * x and 4 * x <= 2 * x + 14),
  [region(lambda x: 1 <= x and x < 7), region(lambda x: x > 1 and 6 * x <= 14), region(lambda x: x > -1 and x <= 7)])

s = ints(lambda n: 5 * n + 8 < 2 * n - 3)
q("medium", "Find the greatest integer $x$ for which $5x + 8 < 2x - 3$.",
  "$-4$", ["$-3$", "$-5$", "$1$"], "C", r"""
$5x - 2x < -3 - 8$

$3x < -11$

$x < -3\frac{2}{3}$

The greatest integer less than $-3\frac{2}{3}$ is $-4$.

**Check:** $x = -4$ gives $-12 < -11$ ✓, but $x = -3$ gives $-7 < -9$, which is false.

Option $-3$ is greater than $-3\frac{2}{3}$, not less. Option $-5$ also works, but it is not the greatest. Option $1$ uses $3x < 5$, from $-3 + 8$; the $8$ must be subtracted.
""", s[-1], [s[-1] + 1, s[-2], ints(lambda n: 3 * n < 5)[-1]])

s = ints(lambda n: 1400 + 250 * n <= 5000)
q("medium", "Ada has ₦5,000. She buys a book for ₦1,400 and spends some of the rest on pens at ₦250 each. What is the greatest number of pens she can buy?",
  "$14$", ["$15$", "$20$", "$25$"], "D", r"""
Let her buy $x$ pens. The total can't be more than ₦5,000:

$1\,400 + 250x \le 5\,000$

$250x \le 3\,600$

$x \le 14.4$

The number of pens is a whole number, so the greatest is $14$.

Option $15$ rounds $14.4$ up, but $15$ pens and the book cost ₦5,150. Option $20$ forgets the cost of the book. Option $25$ adds ₦1,400 to her money instead of subtracting it.
""", s[-1], [s[-1] + 1, 5000 // 250, (5000 + 1400) // 250])

def pairs(f): return [(x, y) for x in range(0, 40) for y in range(0, 40) if f(x, y)]
q("medium", r"How many points $(x, y)$, where $x$ and $y$ are integers, satisfy all three of $x \ge 1$, $y \ge 1$ and $x + y \le 5$?",
  "$10$", ["$6$", "$21$", "$4$"], "A", r"""
Take each value of $x$ in turn:

- $x = 1$: $y$ can be $1, 2, 3, 4$ (4 points)
- $x = 2$: $y$ can be $1, 2, 3$ (3 points)
- $x = 3$: $y$ can be $1, 2$ (2 points)
- $x = 4$: $y$ can be $1$ (1 point)

Total $= 4 + 3 + 2 + 1 = 10$

Option $6$ leaves out the points on the line $x + y = 5$, but $\le$ includes them. Option $21$ includes points where $x$ or $y$ is $0$. Option $4$ counts only the points on the line $x + y = 5$.
""", len(pairs(lambda x, y: x >= 1 and y >= 1 and x + y <= 5)),
  [len(pairs(lambda x, y: x >= 1 and y >= 1 and x + y < 5)), len(pairs(lambda x, y: x + y <= 5)), len(pairs(lambda x, y: x >= 1 and y >= 1 and x + y == 5))])

q("medium", r"A rectangle is $x$ cm wide and $(x + 4)$ cm long. Its width is more than $3$ cm, and its perimeter is not more than $40$ cm. Find the range of values of $x$.",
  r"$3 < x \le 8$", [r"$3 \le x < 8$", r"$3 < x \le 18$", r"$3 < x \le 12$"], "B", r"""
The width is more than $3$ cm, so $x > 3$.

Perimeter: $2(x + x + 4) \le 40$

$4x + 8 \le 40$

$4x \le 32$, so $x \le 8$

Together: $3 < x \le 8$

Option $3 \le x < 8$ has the two signs mixed up. Option $3 < x \le 18$ adds only one length and one width, $2x + 4 \le 40$. Option $3 < x \le 12$ adds $8$ to $40$ instead of subtracting it.
""", region(lambda x: x > 3 and 2 * (x + x + 4) <= 40),
  [region(lambda x: 3 <= x and x < 8), region(lambda x: x > 3 and x + x + 4 <= 40), region(lambda x: x > 3 and 4 * x <= 48)])

q("medium", "A tailor makes $x$ shirts and $y$ gowns. Each shirt needs $2$ m of cloth and each gown needs $5$ m. The tailor has $60$ m of cloth. Which inequality must be true?",
  r"$2x + 5y \le 60$", [r"$5x + 2y \le 60$", r"$2x + 5y \ge 60$", r"$x + y \le 60$"], "C", r"""
- cloth for $x$ shirts: $2x$ metres
- cloth for $y$ gowns: $5y$ metres

The total can't be more than $60$ m:

$2x + 5y \le 60$

Option $5x + 2y \le 60$ gives $5$ m to each shirt and $2$ m to each gown. Option $2x + 5y \ge 60$ says that at least $60$ m is used, which is more than the tailor may have. Option $x + y \le 60$ is about the number of clothes, not the length of cloth.
""", region(lambda x, y: x * 2 + y * 5 <= 60), [region(lambda x, y: x * 5 + y * 2 <= 60), region(lambda x, y: x * 2 + y * 5 >= 60), region(lambda x, y: x + y <= 60)])

# ======================= HARD =======================
P = {(x, y): 3 * x + 2 * y for x, y in pairs(lambda x, y: x + y <= 8 and 2 * x + y <= 10)}
q("hard", r"$x$ and $y$ satisfy $x \ge 0$, $y \ge 0$, $x + y \le 8$ and $2x + y \le 10$. Find the greatest value of $3x + 2y$.",
  "$18$", ["$16$", "$15$", "$31$"], "D", r"""
The greatest value is at a corner of the region.

The lines $x + y = 8$ and $2x + y = 10$ meet where $x = 2$ and $y = 6$. The corners are $(0, 0)$, $(5, 0)$, $(2, 6)$ and $(0, 8)$.

- $(0, 0)$: $0$
- $(5, 0)$: $15$
- $(2, 6)$: $6 + 12 = 18$
- $(0, 8)$: $16$

The greatest value is $18$.

Option $16$ is the value at $(0, 8)$. Option $15$ is the value at $(5, 0)$. Option $31$ uses $x = 5$ and $y = 8$ together, but $(5, 8)$ is outside the region.
""", max(P.values()), [P[0, 8], P[5, 0], 3 * 5 + 2 * 8])

C = {(b, m): 30000 * b + 12000 * m for b, m in pairs(lambda b, m: 40 * b + 15 * m >= 100)}
assert min(C, key=C.get) == (1, 4)
q("hard", "A school must carry $100$ students. A bus carries $40$ students and costs ₦30,000 to hire. A minibus carries $15$ students and costs ₦12,000. What is the least it can cost to carry all the students?",
  "₦78,000", ["₦84,000", "₦90,000", "₦75,000"], "A", r"""
Let there be $x$ buses and $y$ minibuses, with $40x + 15y \ge 100$. Take each number of buses and find the fewest minibuses that will do:

- $x = 0$: $y = 7$, cost ₦84,000
- $x = 1$: $15y \ge 60$, so $y = 4$, cost $30\,000 + 48\,000$ = ₦78,000
- $x = 2$: $15y \ge 20$, so $y = 2$, cost $60\,000 + 24\,000$ = ₦84,000
- $x = 3$: $y = 0$, cost ₦90,000

The least cost is ₦78,000, with $1$ bus and $4$ minibuses. No seat is empty.

Option ₦84,000 is the cost with no bus, or with two buses. Option ₦90,000 is the cost of three buses. Option ₦75,000 is the cost of $2.5$ buses, which is impossible.
""", min(C.values()), [C[0, 7], C[3, 0], F(100, 40) * 30000])

a = next(F(n, 4) for n in range(-60, 60) if n and region(lambda x: F(n, 4) * x + 3 > 11) == region(lambda x: x < -4))
q("hard", "The solution of the inequality $ax + 3 > 11$ is $x < -4$. Find the value of $a$.",
  "$-2$", ["$2$", r"$-\frac{1}{2}$", r"$-\frac{7}{2}$"], "B", r"""
$ax > 8$

In the solution the sign has turned round, so $a$ must be **negative**. Dividing by $a$ gives

$x < \dfrac{8}{a}$

$\dfrac{8}{a} = -4$, so $a = -2$

**Check:** $-2x + 3 > 11$ gives $-2x > 8$, so $x < -4$ ✓

Option $2$ would give $x > 4$. Option $-\frac{1}{2}$ is $-4 \div 8$, which is upside down. Option $-\frac{7}{2}$ adds $3$ to $11$ instead of subtracting it: $14 \div (-4)$.
""", a, [2, F(-4, 8), F(14, -4)])

def area(p): return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]))) / F(2)
full = area([(0, 0), (9, 0), (0, 9)]); ans = area([(0, 0), (9, 0), (3, 6)])
q("hard", r"Find the area, in square units, of the region where $y \ge 0$, $y \le 2x$ and $x + y \le 9$ are all true.",
  "$27$", ["$54$", "$40.5$", "$13.5$"], "C", r"""
Find the corners, where the boundary lines meet:

- $y = 0$ and $y = 2x$ meet at $(0, 0)$
- $y = 0$ and $x + y = 9$ meet at $(9, 0)$
- $y = 2x$ and $x + y = 9$: $3x = 9$, so they meet at $(3, 6)$

The region is a triangle with base $9$ (along the $x$-axis) and height $6$:

Area $= \dfrac{1}{2} \times 9 \times 6 = 27$

Option $54$ leaves out the $\frac{1}{2}$. Option $40.5$ is the area between $x + y = 9$ and the two axes, which ignores $y \le 2x$. Option $13.5$ is the part of that triangle **above** the line $y = 2x$.
""", ans, [2 * ans, full, full - ans])

D = [x - y for x in range(2, 7) for y in range(-3, 5)]
q("hard", r"If $2 \le x \le 6$ and $-3 \le y \le 4$, find the greatest possible value of $x - y$.",
  "$9$", ["$2$", "$5$", "$10$"], "D", r"""
To make $x - y$ as great as possible, take the **greatest** $x$ and the **least** $y$:

$6 - (-3) = 6 + 3 = 9$

Option $2$ takes the greatest value of both, $6 - 4$. Option $5$ takes the least value of both, $2 - (-3)$. Option $10$ is the greatest value of $x + y$, not $x - y$.
""", max(D), [6 - 4, 2 + 3, 6 + 4])

P = {(x, y): 300 * x + 500 * y for x in range(61) for y in range(61) if x + y <= 40 and 1500 * x + 3000 * y <= 90000}
assert max(P, key=P.get) == (20, 20)
q("hard", "A trader has space for at most $40$ bags and has ₦90,000 to spend. Small bags cost ₦1,500 each and give a profit of ₦300 each. Large bags cost ₦3,000 each and give a profit of ₦500 each. Find the greatest possible profit.",
  "₦16,000", ["₦15,000", "₦12,000", "₦20,000"], "A", r"""
Let there be $x$ small bags and $y$ large bags:

- space: $x + y \le 40$
- money: $1\,500x + 3\,000y \le 90\,000$, which is $x + 2y \le 60$

The two lines meet where $y = 20$ and $x = 20$. The profit is $300x + 500y$. At the corners:

- $(40, 0)$: ₦12,000
- $(0, 30)$: ₦15,000
- $(20, 20)$: $6\,000 + 10\,000$ = ₦16,000

The greatest profit is ₦16,000.

Option ₦15,000 is the profit from $30$ large bags only. Option ₦12,000 is the profit from $40$ small bags only. Option ₦20,000 is for $40$ large bags, which would cost ₦120,000.
""", max(P.values()), [P[0, 30], P[40, 0], 40 * 500])

s = ints(lambda n: n - 2 <= 3 * n + 4 < 19 - 2 * n)
q("hard", r"Find the **sum** of all the integers $x$ for which $x - 2 \le 3x + 4 < 19 - 2x$.",
  "$-3$", ["$0$", "$6$", "$3$"], "B", r"""
Split it into two inequalities:

- $x - 2 \le 3x + 4$ gives $-6 \le 2x$, so $x \ge -3$
- $3x + 4 < 19 - 2x$ gives $5x < 15$, so $x < 3$

So $-3 \le x < 3$, and the integers are $-3, -2, -1, 0, 1, 2$.

Sum $= -3 - 2 - 1 + 0 + 1 + 2 = -3$

Option $0$ includes $3$ as well, but $x$ must be **less** than $3$. Option $6$ is how many integers there are, not their sum. Option $3$ mixes up the two signs: it includes $3$ and leaves out $-3$.
""", sum(s), [sum(s) + 3, len(s), sum(range(-2, 4))])

paper.write(sys.argv[1])
