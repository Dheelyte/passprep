r"""SS2 Gradients of straight lines and curves questions (New General Mathematics SS2, Chapter 16).

Original questions that follow the chapter: gradient, intercepts, lines parallel to the axes, the
equation of a straight line, tangents and turning points. Three questions on mid-points and
distances (Chapter 13 methods) complete the syllabus subtopic.
None copy the book's examples or exercises.

Checks: see mcq.py. Lines in the form ax + by = c are built from two points by general().
Usage: python3 ss2-gradients.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, formula

paper = Paper("Mathematics", "Coordinate Geometry")
GRAD, LINE = "Midpoint, distance and gradient", "Equation of a straight line"
q = paper.q

def m(p, r): return F(r[1] - p[1], r[0] - p[0])
def line(g, c): return formula("y", lambda v: g * v["x"] + c)
def pt(x, y): return f"$({x}, {y})$"
def general(g, p):
    """The line with gradient g through p as "ax + by = c", in whole numbers with a > 0."""
    g = F(g); a, b = -g.numerator, g.denominator
    if a < 0: a, b = -a, -b
    c = a * p[0] + b * p[1]
    t = lambda k, x: ("" if abs(k) == 1 else str(abs(k))) + x
    return f"${t(a, 'x')} {'-' if b < 0 else '+'} {t(b, 'y')} = {c}$"

# ======================= EASY =======================
q("easy", GRAD, "Find the gradient of the line joining the points $(1, 3)$ and $(4, 15)$.",
  "$4$", [r"$\frac{1}{4}$", r"$\frac{18}{5}$", "$-4$"], "A", r"""
Gradient $= \dfrac{\text{increase in } y}{\text{increase in } x} = \dfrac{15 - 3}{4 - 1} = \dfrac{12}{3} = 4$

Option $\frac{1}{4}$ is upside down. Option $\frac{18}{5}$ adds the coordinates instead of subtracting. Option $-4$ subtracts in one order for $y$ and in the other order for $x$.
""", m((1, 3), (4, 15)), [1 / m((1, 3), (4, 15)), F(15 + 3, 4 + 1), F(15 - 3, 1 - 4)])

q("easy", LINE, "What is the gradient of the line $y = 5 - 2x$?",
  "$-2$", ["$5$", "$2$", r"$-\frac{2}{5}$"], "B", r"""
Compare with $y = mx + c$, where $m$ is the gradient:

$y = -2x + 5$, so $m = -2$

Option $5$ is the $y$-intercept, $c$. Option $2$ loses the minus sign. Option $-\frac{2}{5}$ divides by the $5$; the gradient is just the number that multiplies $x$.
""", m((0, 5), (1, 3)), [5, 2, F(-2, 5)])

A, B = (-2, 7), (6, 3)
q("easy", GRAD, "Find the mid-point of the line joining $(-2, 7)$ and $(6, 3)$.",
  "$(2, 5)$", ["$(4, -2)$", "$(4, 10)$", "$(8, -4)$"], "C", r"""
The mid-point has the **average** of the $x$ values and the average of the $y$ values:

$\left(\dfrac{-2 + 6}{2}, \dfrac{7 + 3}{2}\right) = (2, 5)$

Option $(4, -2)$ takes half of the **differences**. Option $(4, 10)$ adds but forgets to divide by $2$. Option $(8, -4)$ gives the differences.
""", pt((-2 + 6) // 2, (7 + 3) // 2), [pt((6 + 2) // 2, (3 - 7) // 2), pt(-2 + 6, 7 + 3), pt(6 + 2, 3 - 7)])

q("easy", LINE, "Which is the equation of the line with gradient $3$ that cuts the $y$-axis at $(0, -4)$?",
  "$y = 3x - 4$", ["$y = -4x + 3$", "$y = 3x + 4$", "$y = -3x - 4$"], "D", r"""
Use $y = mx + c$ with $m = 3$ (the gradient) and $c = -4$ (the $y$-intercept):

$y = 3x - 4$

Option $y = -4x + 3$ has $m$ and $c$ the wrong way round. Option $y = 3x + 4$ cuts the $y$-axis at $(0, 4)$. Option $y = -3x - 4$ has a gradient of $-3$.
""", line(3, -4), [line(-4, 3), line(3, 4), line(-3, -4)])

q("easy", GRAD, "What is the gradient of the line joining $(2, 5)$ and $(9, 5)$?",
  "$0$", ["$7$", "$1$", "It can't be found"], "A", r"""
Gradient $= \dfrac{5 - 5}{9 - 2} = \dfrac{0}{7} = 0$

The two points have the same $y$, so the line is parallel to the $x$-axis. It doesn't go up or down.

Option $7$ is the increase in $x$. Option $1$ divides the $y$ values, $\frac{5}{5}$, instead of subtracting them. Option "It can't be found" is for a line parallel to the $y$-axis, where the increase in $x$ is $0$.
""", m((2, 5), (9, 5)), [9 - 2, F(5, 5), "It can't be found"])

q("easy", LINE, "Where does the line $3x + 4y = 24$ cross the $y$-axis?",
  "$(0, 6)$", ["$(8, 0)$", "$(6, 0)$", "$(0, 24)$"], "B", r"""
On the $y$-axis, $x = 0$:

$4y = 24$, so $y = 6$

The point is $(0, 6)$.

Option $(8, 0)$ is where the line crosses the $x$-axis ($3x = 24$). Option $(6, 0)$ has the coordinates the wrong way round. Option $(0, 24)$ forgets to divide by $4$.
""", pt(0, 24 // 4), [pt(24 // 3, 0), pt(24 // 4, 0), pt(0, 24)])

q("easy", GRAD, "Find the distance between the points $(1, 2)$ and $(6, 14)$.",
  "$13$", ["$17$", r"$\sqrt{305}$", r"$\sqrt{119}$"], "C", r"""
The difference in $x$ is $6 - 1 = 5$ and the difference in $y$ is $14 - 2 = 12$. Use Pythagoras' rule:

$\sqrt{5^2 + 12^2} = \sqrt{25 + 144} = \sqrt{169} = 13$

Option $17$ adds the differences, $5 + 12$. Option $\sqrt{305}$ adds the coordinates first: $\sqrt{7^2 + 16^2}$. Option $\sqrt{119}$ subtracts the squares, $144 - 25$.
""", math.dist((1, 2), (6, 14)), [5 + 12, math.hypot(6 + 1, 14 + 2), math.sqrt(144 - 25)])

opts = [(4, 3), (3, 4), (1, 3), (0, 5)]; assert [y == 2 * x - 5 for x, y in opts] == [True, False, False, False]
q("easy", LINE, "Which of these points lies on the line $y = 2x - 5$?",
  "$(4, 3)$", ["$(3, 4)$", "$(1, 3)$", "$(0, 5)$"], "D", r"""
Put the value of $x$ into the equation and see whether it gives the value of $y$:

$x = 4$: $y = 2 \times 4 - 5 = 3$ ✓

Option $(3, 4)$ has the coordinates the wrong way round; $x = 3$ gives $y = 1$. Option $(1, 3)$ has the wrong sign; $x = 1$ gives $y = -3$. Option $(0, 5)$ also has the wrong sign; $x = 0$ gives $y = -5$.
""", pt(4, 2 * 4 - 5), [pt(2 * 4 - 5, 4), pt(1, 5 - 2 * 1), pt(0, 5)])

# ======================= MEDIUM =======================
q("medium", LINE, "Find the gradient of the line $5x + 2y = 8$.",
  r"$-\frac{5}{2}$", [r"$\frac{5}{2}$", "$5$", r"$-\frac{2}{5}$"], "A", r"""
Make $y$ the subject:

$2y = -5x + 8$

$y = -\dfrac{5}{2}x + 4$

The gradient is the number that multiplies $x$: $-\dfrac{5}{2}$

Option $\frac{5}{2}$ forgets that $5x$ changes sign when it moves to the other side. Option $5$ reads the number in front of $x$ before $y$ is the subject. Option $-\frac{2}{5}$ is upside down.
""", m((0, 4), (2, -1)), [F(5, 2), 5, F(-2, 5)])

q("medium", LINE, "Find the equation of the line with gradient $4$ that passes through the point $(2, -1)$.",
  "$y = 4x - 9$", ["$y = 4x - 1$", "$y = 4x + 7$", "$y = 4x + 6$"], "B", r"""
$y - y_1 = m(x - x_1)$

$y - (-1) = 4(x - 2)$

$y + 1 = 4x - 8$

$y = 4x - 9$

**Check:** when $x = 2$, $y = 8 - 9 = -1$ ✓

Option $y = 4x - 1$ takes the $y$-coordinate of the point as the intercept. Option $y = 4x + 7$ adds the $8$ instead of subtracting it. Option $y = 4x + 6$ uses the point $(-1, 2)$.
""", line(4, -1 - 4 * 2), [line(4, -1), line(4, -1 + 8), line(4, 2 - 4 * -1)])

A, B = (-2, -1), (2, 11); g = m(A, B)
q("medium", LINE, "Find the equation of the line that passes through the points $(-2, -1)$ and $(2, 11)$.",
  "$y = 3x + 5$", [r"$y = \frac{1}{3}x - \frac{1}{3}$", "$y = 3x - 7$", "$y = 3x + 11$"], "C", r"""
Gradient $= \dfrac{11 - (-1)}{2 - (-2)} = \dfrac{12}{4} = 3$

Use $y = 3x + c$ and the point $(2, 11)$:

$11 = 6 + c$, so $c = 5$

$y = 3x + 5$

**Check with the other point:** $3 \times (-2) + 5 = -1$ ✓

Option $y = \frac{1}{3}x - \frac{1}{3}$ has the gradient upside down. Option $y = 3x - 7$ makes a sign mistake with $(-2, -1)$: $c = -1 - 6$. Option $y = 3x + 11$ takes the $y$-coordinate of a point as the intercept.
""", line(g, B[1] - g * B[0]), [line(1 / g, A[1] - A[0] / g), line(g, A[1] + g * A[0]), line(g, B[1])])

k = next(k for k in range(-50, 50) if m((3, k), (7, 9)) == -2)
q("medium", GRAD, "The line joining $(3, k)$ and $(7, 9)$ has a gradient of $-2$. Find $k$.",
  "$17$", ["$1$", "$11$", "$-17$"], "D", r"""
$\dfrac{9 - k}{7 - 3} = -2$

$9 - k = -8$

$k = 9 + 8 = 17$

**Check:** from $(3, 17)$ to $(7, 9)$, $y$ goes down $8$ while $x$ goes up $4$ ✓

Option $1$ uses a gradient of $+2$. Option $11$ has the gradient fraction upside down: $\frac{4}{9 - k} = -2$. Option $-17$ makes a sign mistake at the last step.
""", k, [9 - 2 * 4, 9 + F(4, 2), -8 - 9])

q("medium", LINE, "Find the equation of the line that is parallel to $y = 3x + 7$ and passes through $(2, 1)$.",
  "$y = 3x - 5$", ["$y = 3x + 1$", r"$y = -\frac{1}{3}x + \frac{5}{3}$", "$y = 3x + 5$"], "A", r"""
Parallel lines have the **same gradient**, so $m = 3$:

$y - 1 = 3(x - 2)$

$y = 3x - 6 + 1 = 3x - 5$

Option $y = 3x + 1$ takes the $y$-coordinate of the point as the intercept. Option $y = -\frac{1}{3}x + \frac{5}{3}$ is the line **perpendicular** to $y = 3x + 7$. Option $y = 3x + 5$ makes a sign mistake: $6 - 1$ instead of $-6 + 1$.
""", line(3, 1 - 3 * 2), [line(3, 1), line(F(-1, 3), 1 + F(2, 3)), line(3, 3 * 2 - 1)])

q("medium", GRAD, "A tangent is drawn to a curve at the point $P$. The tangent passes through $(1, 0)$ and $(5, 6)$. Estimate the gradient of the curve at $P$.",
  r"$\frac{3}{2}$", [r"$\frac{2}{3}$", r"$\frac{6}{5}$", "$2$"], "B", r"""
The gradient of a curve at a point is the gradient of its **tangent** at that point:

$\dfrac{6 - 0}{5 - 1} = \dfrac{6}{4} = \dfrac{3}{2}$

Option $\frac{2}{3}$ is upside down. Option $\frac{6}{5}$ divides the coordinates of one point and forgets the $1$. Option $2$ subtracts, $6 - 4$, instead of dividing.
""", m((1, 0), (5, 6)), [1 / m((1, 0), (5, 6)), F(6, 5), 6 - 4])

q("medium", GRAD, "What angle does the line $x + y = 3$ make with the positive direction of the $x$-axis?",
  r"$135^\circ$", [r"$45^\circ$", r"$90^\circ$", r"$120^\circ$"], "C", r"""
$y = -x + 3$, so the gradient is $-1$.

If the angle is $\theta$, then $\tan \theta = -1$. The line slopes downwards, so $\theta$ is obtuse:

$\theta = 180^\circ - 45^\circ = 135^\circ$

Option $45^\circ$ is for a gradient of $+1$. Option $90^\circ$ is for a line parallel to the $y$-axis, such as $x = 3$. Option $120^\circ$ is for a gradient of $-\sqrt{3}$.
""", math.degrees(math.atan2(1, -1)), [45, 90, math.degrees(math.atan2(math.sqrt(3), -1))])

q("medium", LINE, "The line $2x + 5y = 20$ cuts the $x$-axis at $A$ and the $y$-axis at $B$. $O$ is the origin. Find the area of triangle $OAB$.",
  "$20$ square units", ["$40$ square units", "$14$ square units", "$5$ square units"], "D", r"""
- on the $x$-axis, $y = 0$: $2x = 20$, so $x = 10$ and $OA = 10$
- on the $y$-axis, $x = 0$: $5y = 20$, so $y = 4$ and $OB = 4$

The angle at $O$ is a right angle:

Area $= \dfrac{1}{2} \times 10 \times 4 = 20$ square units

Option $40$ square units forgets the $\frac{1}{2}$. Option $14$ square units adds $OA$ and $OB$. Option $5$ square units uses the numbers in the equation, $\frac{1}{2} \times 2 \times 5$.
""", F(1, 2) * F(20, 2) * F(20, 5), [10 * 4, 10 + 4, F(1, 2) * 2 * 5])

curve = lambda x: x * x - 8 * x + 19
assert min(range(-20, 21), key=curve) == 4
q("medium", GRAD, "The curve $y = x^2 - 8x + 19$ has its lowest point at $x = 4$. What is the gradient of the curve at this point?",
  "$0$", ["$3$", "$4$", "$-8$"], "A", r"""
The lowest point is a **turning point**. The tangent there is parallel to the $x$-axis, so its gradient is $0$.

Option $3$ is the value of $y$ at the turning point, $16 - 32 + 19$. Option $4$ is the value of $x$ there. Option $-8$ is the number in front of $x$; that is the gradient only for a straight line.
""", (curve(5) - curve(3)) // 2, [curve(4), 4, -8])

x = next(x for x in range(-20, 21) if 2 * x - 1 == -x + 8)
q("medium", LINE, "At which point do the lines $y = 2x - 1$ and $y = -x + 8$ meet?",
  "$(3, 5)$", ["$(5, 3)$", "$(7, 1)$", "$(9, -1)$"], "B", r"""
At the point where they meet, the values of $y$ are equal:

$2x - 1 = -x + 8$

$3x = 9$, so $x = 3$

$y = 2 \times 3 - 1 = 5$

The lines meet at $(3, 5)$.

Option $(5, 3)$ has the coordinates the wrong way round. Option $(7, 1)$ makes sign mistakes: $2x - x = 8 - 1$. Option $(9, -1)$ forgets to divide by $3$.
""", pt(x, 2 * x - 1), [pt(2 * x - 1, x), pt(8 - 1, -(8 - 1) + 8), pt(9, -9 + 8)])

q("medium", GRAD, "The volume of water in a tank, in litres, is plotted against the time in minutes. The graph is a straight line through $(2, 50)$ and $(8, 20)$. At what rate is the tank emptying?",
  "$5$ litres per minute", ["$30$ litres per minute", "$2.5$ litres per minute", "$0.2$ litres per minute"], "C", r"""
Gradient $= \dfrac{20 - 50}{8 - 2} = \dfrac{-30}{6} = -5$

The gradient is the rate of change. It is negative because the volume is going **down**: the tank loses $5$ litres every minute.

Option $30$ litres per minute is the total loss in $6$ minutes. Option $2.5$ litres per minute divides $20$ by $8$, the coordinates of one point. Option $0.2$ litres per minute has the gradient upside down.
""", -m((2, 50), (8, 20)), [50 - 20, F(20, 8), -1 / m((2, 50), (8, 20))])

# ======================= HARD =======================
A, C = (1, -2), (9, 14); g = m(A, C)
q("hard", GRAD, "The points $(1, -2)$, $(4, k)$ and $(9, 14)$ lie on one straight line. Find $k$.",
  "$4$", ["$6$", r"$-\frac{1}{2}$", "$24$"], "D", r"""
Gradient from the first point to the last $= \dfrac{14 - (-2)}{9 - 1} = \dfrac{16}{8} = 2$

The gradient from $(1, -2)$ to $(4, k)$ is the same:

$\dfrac{k + 2}{3} = 2$

$k + 2 = 6$, so $k = 4$

**Check:** from $(4, 4)$ to $(9, 14)$ the gradient is $\frac{10}{5} = 2$ ✓

Option $6$ is the value of $k + 2$. Option $-\frac{1}{2}$ uses a gradient of $\frac{1}{2}$, which is upside down. Option $24$ adds $10$ to $14$; going back from $(9, 14)$, $y$ goes down.
""", A[1] + g * 3, [g * 3, A[1] + 3 / g, 14 + g * 5])

a = next(a for a in range(-30, 31) if F(-a, 3) == m((1, 5), (4, -1)))
q("hard", LINE, "The line $ax + 3y = 12$ is parallel to the line joining $(1, 5)$ and $(4, -1)$. Find $a$.",
  "$6$", ["$-6$", "$2$", r"$\frac{3}{2}$"], "A", r"""
Gradient of the line joining the points $= \dfrac{-1 - 5}{4 - 1} = \dfrac{-6}{3} = -2$

Make $y$ the subject of $ax + 3y = 12$:

$y = -\dfrac{a}{3}x + 4$, so its gradient is $-\dfrac{a}{3}$

Parallel lines have equal gradients:

$-\dfrac{a}{3} = -2$, so $a = 6$

Option $-6$ takes the gradient of $ax + 3y = 12$ as $+\frac{a}{3}$. Option $2$ takes the gradient as $-a$ and forgets the $3$. Option $\frac{3}{2}$ has the gradient of the first line upside down, $-\frac{1}{2}$.
""", a, [3 * -2, 2, 3 * F(1, 2)])

y = lambda x: x * x + 2 * x
q("hard", GRAD, "$P$ and $Q$ are the points on the curve $y = x^2 + 2x$ where $x = 1$ and $x = 4$. Find the gradient of the straight line $PQ$.",
  "$7$", [r"$\frac{1}{7}$", "$21$", "$6$"], "B", r"""
Find the $y$-coordinates:

- $x = 1$: $y = 1 + 2 = 3$, so $P$ is $(1, 3)$
- $x = 4$: $y = 16 + 8 = 24$, so $Q$ is $(4, 24)$

Gradient of $PQ = \dfrac{24 - 3}{4 - 1} = \dfrac{21}{3} = 7$

Option $\frac{1}{7}$ is upside down. Option $21$ is only the increase in $y$. Option $6$ divides the coordinates of $Q$, $\frac{24}{4}$, which is the gradient of $OQ$.
""", m((1, y(1)), (4, y(4))), [1 / m((1, y(1)), (4, y(4))), y(4) - y(1), F(y(4), 4)])

k = next(k for k in range(1, 60) if (k - 1) ** 2 + (3 + 2) ** 2 == 169)
q("hard", GRAD, "The distance between the points $(k, 3)$ and $(1, -2)$ is $13$ units, and $k$ is positive. Find $k$.",
  "$13$", ["$12$", "$11$", "$9$"], "C", r"""
$(k - 1)^2 + (3 - (-2))^2 = 13^2$

$(k - 1)^2 + 25 = 169$

$(k - 1)^2 = 144$

$k - 1 = 12$ or $k - 1 = -12$, so $k = 13$ or $k = -11$

$k$ is positive, so $k = 13$.

Option $12$ is the value of $k - 1$. Option $11$ uses $k + 1 = 12$. Option $9$ adds the differences instead of their squares: $(k - 1) + 5 = 13$.
""", k, [k - 1, 12 - 1, 13 - 5 + 1])

A, B = (-1, 4), (3, -2); g = m(A, B)
q("hard", LINE, "Find the equation of the line that passes through $(-1, 4)$ and $(3, -2)$.",
  "$3x + 2y = 5$", ["$2x + 3y = 10$", "$3x - 2y = -11$", "$3x + 2y = 11$"], "D", r"""
Gradient $= \dfrac{-2 - 4}{3 - (-1)} = \dfrac{-6}{4} = -\dfrac{3}{2}$

Use the point $(-1, 4)$:

$y - 4 = -\dfrac{3}{2}(x + 1)$

$2y - 8 = -3x - 3$

$3x + 2y = 5$

**Check with $(3, -2)$:** $9 - 4 = 5$ ✓

Option $2x + 3y = 10$ has the gradient upside down. Option $3x - 2y = -11$ loses the minus sign of the gradient. Option $3x + 2y = 11$ uses $(x - 1)$ instead of $(x + 1)$. All three fail the check with $(3, -2)$.
""", general(g, A), [general(1 / g, A), general(-g, A), general(g, (1, 4))])

y = lambda x: F(x * x, 2)
q("hard", LINE, r"The tangent to the curve $y = \frac{1}{2}x^2$ at the point where $x = 4$ has a gradient of $4$. Where does this tangent cross the $y$-axis?",
  "$(0, -8)$", ["$(2, 0)$", "$(0, 24)$", "$(0, -14)$"], "A", r"""
At the point on the curve, $y = \dfrac{1}{2} \times 4^2 = 8$, so the tangent passes through $(4, 8)$.

Its equation is $y = 4x + c$:

$8 = 16 + c$, so $c = -8$

The tangent crosses the $y$-axis at $(0, -8)$.

Option $(2, 0)$ is where the tangent crosses the $x$-axis. Option $(0, 24)$ adds $16$ to $8$ instead of subtracting. Option $(0, -14)$ forgets to square the $4$: it uses the point $(4, 2)$.
""", pt(0, y(4) - 16), [pt(4 - y(4) / 4, 0), pt(0, y(4) + 16), pt(0, 2 - 16)])
assert all(y(x) >= 4 * x - 8 for x in range(-20, 21))

rate = F(16500 - 9000, 5 - 2); fixed = 9000 - 2 * rate
q("hard", LINE, "A plumber charges a fixed amount plus an amount for each hour. The graph of the cost against the time is a straight line. A job of 2 hours costs ₦9,000 and a job of 5 hours costs ₦16,500. How much does a job of 8 hours cost?",
  "₦24,000", ["₦26,400", "₦36,000", "₦20,000"], "B", r"""
The gradient is the amount for each hour:

$\dfrac{16\,500 - 9\,000}{5 - 2} = \dfrac{7\,500}{3} = 2\,500$

From 5 hours to 8 hours is $3$ more hours, which cost $3 \times 2\,500 = 7\,500$:

₦16,500 + ₦7,500 = ₦24,000

(The fixed amount is ₦9,000 − ₦5,000 = ₦4,000, so $C = 2\,500h + 4\,000$.)

Option ₦26,400 takes the cost as proportional to the time, from the 5-hour job. Option ₦36,000 does the same from the 2-hour job, $4 \times 9\,000$. Both forget the fixed amount. Option ₦20,000 leaves out the fixed amount: $8 \times 2\,500$.
""", 8 * rate + fixed, [F(16500, 5) * 8, 4 * 9000, 8 * rate])

paper.write(sys.argv[1])
