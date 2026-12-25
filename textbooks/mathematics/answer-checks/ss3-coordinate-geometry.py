r"""SS3 Coordinate geometry of straight lines questions (New General Mathematics SS3, Chapter 9).

Original questions that follow the chapter: gradients, parallel and perpendicular lines, distance, mid-points,
intercepts and the angle between two lines.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-coordinate-geometry.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt, hypot, atan, degrees
from mcq import Paper, formula

paper = Paper("Mathematics", "Coordinate Geometry")
q = paper.q
MI, EQ = "Midpoint, distance and gradient", "Equation of a straight line"
def line(m, c): return formula("y", lambda v: F(m) * v["x"] + F(c))
def through(m, p): return line(m, p[1] - F(m) * p[0])
def grad(p, r): return F(r[1] - p[1], r[0] - p[0])
def dist(p, r): return hypot(p[0] - r[0], p[1] - r[1])
def num(v):
    v = F(v); s = "-" if v < 0 else ""; v = abs(v)
    return f"{s}{v.numerator}" if v.denominator == 1 else rf"{s}\frac{{{v.numerator}}}{{{v.denominator}}}"
def pt(x, y): return f"$({num(x)}, {num(y)})$"

# ======================= EASY =======================
q("easy", MI, "What is the gradient of a line that is **perpendicular** to $y = 4x - 7$?",
  r"$-\frac{1}{4}$", ["$4$", "$-4$", r"$\frac{1}{4}$"], "A", r"""
The gradient of $y = 4x - 7$ is $4$. The gradients of perpendicular lines multiply to $-1$:

$m \times 4 = -1$, so $m = -\dfrac{1}{4}$

Option $4$ is for a **parallel** line. Option $-4$ only changes the sign. Option $\frac{1}{4}$ only turns the gradient upside down.
""", F(-1, 4), [4, -4, F(1, 4)])

q("easy", MI, "Find the distance of the point $(8, -15)$ from the origin.",
  "$17$ units", ["$23$ units", "$7$ units", r"$\sqrt{161}$ units"], "B", r"""
$\sqrt{8^2 + (-15)^2} = \sqrt{64 + 225} = \sqrt{289} = 17$ units

Option $23$ units adds $8$ and $15$. Option $7$ units subtracts them. Option $\sqrt{161}$ units subtracts the squares; $(-15)^2$ is positive.
""", dist((0, 0), (8, -15)), [23, 7, sqrt(225 - 64)])

q("easy", EQ, "Find the equation of the line through $(3, -5)$ that is parallel to the $x$-axis.",
  "$y = -5$", ["$x = 3$", "$x = -5$", "$y = 3$"], "C", r"""
Every point on a line parallel to the $x$-axis has the same $y$-coordinate. Here it is $-5$, so the equation is $y = -5$.

Option $x = 3$ is the line through $(3, -5)$ parallel to the **$y$-axis**. Option $x = -5$ mixes up the two coordinates. Option $y = 3$ uses the $x$-coordinate.
""", line(0, -5), [formula("x", lambda _: F(3)), formula("x", lambda _: F(-5)), line(0, 3)])

four = {F(-1, 2): line(F(-1, 2), 1), 2: line(2, -1), -2: line(-2, 3), F(1, 2): line(F(1, 2), 3)}
q("easy", EQ, "Which line is perpendicular to $y = 2x + 3$?",
  r"$y = -\frac{1}{2}x + 1$", ["$y = 2x - 1$", "$y = -2x + 3$", r"$y = \frac{1}{2}x + 3$"], "D", r"""
The product of the gradients of perpendicular lines is $-1$:

$2 \times \left(-\dfrac{1}{2}\right) = -1$

So the line must have a gradient of $-\dfrac{1}{2}$. The number at the end doesn't matter.

Option $y = 2x - 1$ is parallel to the line. Option $y = -2x + 3$ gives a product of $-4$. Option $y = \frac{1}{2}x + 3$ gives a product of $+1$.
""", next(l for m, l in four.items() if m * 2 == -1), [four[2], four[-2], four[F(1, 2)]])

P, K = (-1, 4), (3, 1)
q("easy", MI, "$M(3, 1)$ is the mid-point of $PQ$, and $P$ is the point $(-1, 4)$. Find the coordinates of $Q$.",
  "$(7, -2)$", [r"$(1, \frac{5}{2})$", "$(4, -3)$", "$(2, 5)$"], "A", r"""
From $P$ to $M$, $x$ goes up by $4$ and $y$ goes down by $3$. Do the same again from $M$:

$Q = (3 + 4, 1 - 3) = (7, -2)$

**Check:** the mid-point of $(-1, 4)$ and $(7, -2)$ is $\left(\dfrac{6}{2}, \dfrac{2}{2}\right) = (3, 1)$ ✓

Option $(1, \frac{5}{2})$ is the mid-point of $P$ and $M$. Option $(4, -3)$ is only the change from $P$ to $M$. Option $(2, 5)$ adds the coordinates of $P$ and $M$.
""", next(pt(x, y) for x in range(-20, 21) for y in range(-20, 21) if (x + P[0], y + P[1]) == (2 * K[0], 2 * K[1])), [pt(F(P[0] + K[0], 2), F(P[1] + K[1], 2)), pt(K[0] - P[0], K[1] - P[1]), pt(K[0] + P[0], K[1] + P[1])])

q("easy", MI, "Find the distance between the points $(2, -3)$ and $(2, 8)$.",
  "$11$ units", ["$5$ units", "$4$ units", r"$\sqrt{11}$ units"], "B", r"""
The $x$-coordinates are equal, so the line is vertical. Its length is the difference between the $y$-coordinates:

$8 - (-3) = 11$ units

Option $5$ units works out $8 - 3$ and loses the minus sign. Option $4$ units adds the $x$-coordinates. Option $\sqrt{11}$ units takes a square root without squaring first.
""", dist((2, -3), (2, 8)), [8 - 3, 2 + 2, sqrt(11)])

q("easy", EQ, "Find the gradient of the line $3x - 4y + 8 = 0$.",
  r"$\frac{3}{4}$", [r"$-\frac{3}{4}$", r"$\frac{4}{3}$", "$3$"], "C", r"""
Make $y$ the subject:

$4y = 3x + 8$

$y = \dfrac{3}{4}x + 2$

The gradient is $\dfrac{3}{4}$.

Option $-\frac{3}{4}$ has a sign mistake from moving the terms. Option $\frac{4}{3}$ is upside down. Option $3$ forgets to divide by $4$.
""", grad((0, 2), (4, F(3 * 4 + 8, 4))), [F(-3, 4), F(4, 3), 3])

q("easy", MI, r"A straight line makes an angle of $45^\circ$ with the positive direction of the $x$-axis. What is its gradient?",
  "$1$", ["$45$", "$0$", r"$\frac{\sqrt{2}}{2}$"], "D", r"""
The gradient is the **tangent** of the angle:

$\tan 45^\circ = 1$

Option $45$ is the angle itself. Option $0$ is the gradient of a horizontal line. Option $\frac{\sqrt{2}}{2}$ is $\sin 45^\circ$.
""", round(math.tan(math.radians(45)), 12), [45, 0, math.sin(math.radians(45))])

# ======================= MEDIUM =======================
q("medium", EQ, "Find the equation of the line through $(4, 3)$ that is perpendicular to $y = 2x + 1$.",
  r"$y = -\frac{1}{2}x + 5$", ["$y = 2x - 5$", "$y = -2x + 11$", r"$y = \frac{1}{2}x + 1$"], "A", r"""
The gradient must be $-\dfrac{1}{2}$, because $2 \times \left(-\dfrac{1}{2}\right) = -1$.

$y - 3 = -\dfrac{1}{2}(x - 4)$

$y = -\dfrac{1}{2}x + 2 + 3 = -\dfrac{1}{2}x + 5$

Option $y = 2x - 5$ is the **parallel** line through $(4, 3)$. Option $y = -2x + 11$ only changes the sign of the gradient. Option $y = \frac{1}{2}x + 1$ only turns the gradient upside down.
""", through(F(-1, 2), (4, 3)), [through(2, (4, 3)), through(-2, (4, 3)), through(F(1, 2), (4, 3))])

q("medium", MI, r"Find the acute angle between the lines $y = x + 2$ and $y = \sqrt{3}x$.",
  r"$15^\circ$", [r"$105^\circ$", r"$45^\circ$", r"$60^\circ$"], "B", r"""
Find the angle that each line makes with the $x$-axis:

- $\tan\alpha = 1$, so $\alpha = 45^\circ$
- $\tan\beta = \sqrt{3}$, so $\beta = 60^\circ$

Angle between the lines: $60^\circ - 45^\circ = 15^\circ$

Option $105^\circ$ adds the two angles. Options $45^\circ$ and $60^\circ$ are the angles with the $x$-axis: option $45^\circ$ is for the first line, and option $60^\circ$ is for the second.
""", round(degrees(atan(sqrt(3))) - degrees(atan(1)), 9), [105, 45, 60])

q("medium", EQ, "The lines $kx + 2y = 7$ and $4x - 3y = 6$ are perpendicular. Find $k$.",
  r"$\frac{3}{2}$", [r"$-\frac{3}{2}$", r"$-\frac{8}{3}$", r"$\frac{8}{3}$"], "C", r"""
- $kx + 2y = 7$ gives $y = -\dfrac{k}{2}x + \dfrac{7}{2}$, with gradient $-\dfrac{k}{2}$
- $4x - 3y = 6$ gives $y = \dfrac{4}{3}x - 2$, with gradient $\dfrac{4}{3}$

$-\dfrac{k}{2} \times \dfrac{4}{3} = -1$

$\dfrac{2k}{3} = 1$, so $k = \dfrac{3}{2}$

Option $-\frac{3}{2}$ uses $\frac{k}{2}$ for the first gradient. Option $-\frac{8}{3}$ makes the lines **parallel**. Option $\frac{8}{3}$ does the same with a sign mistake.
""", next(k for k in (F(n, 6) for n in range(-60, 60)) if k * 4 + 2 * -3 == 0), [F(-3, 2), F(-8, 3), F(8, 3)])

A, B, C = (1, 1), (4, 5), (1, 5)
q("medium", MI, "The vertices of a triangle are $A(1, 1)$, $B(4, 5)$ and $C(1, 5)$. Find the perimeter of the triangle.",
  "$12$ units", ["$5$ units", "$7$ units", "$6$ units"], "D", r"""
- $AB = \sqrt{(4 - 1)^2 + (5 - 1)^2} = \sqrt{9 + 16} = 5$
- $BC = 4 - 1 = 3$ (a horizontal line)
- $AC = 5 - 1 = 4$ (a vertical line)

Perimeter: $5 + 3 + 4 = 12$ units

Option $5$ units is only the side $AB$. Option $7$ units leaves out $AB$. Option $6$ units is the size of the **area**, $\frac{1}{2} \times 3 \times 4$.
""", dist(A, B) + dist(B, C) + dist(A, C), [5, 7, 6])

q("medium", MI, "The distance between the points $(2, 1)$ and $(5, r)$ is $5$ units, and $r$ is positive. Find $r$.",
  "$5$", ["$4$", "$-3$", "$3$"], "A", r"""
$(5 - 2)^2 + (r - 1)^2 = 5^2$

$9 + (r - 1)^2 = 25$

$(r - 1)^2 = 16$

$r - 1 = 4$ or $r - 1 = -4$

$r = 5$ or $r = -3$

$r$ is positive, so $r = 5$.

Option $4$ is the value of $r - 1$. Option $-3$ is the negative value. Option $3$ subtracts $1$ from $4$ instead of adding it.
""", next(r for r in range(1, 50) if abs(dist((2, 1), (5, r)) - 5) < 1e-9), [4, -3, 4 - 1])

P, R = (1, 2), (5, 4)
q("medium", EQ, "Find the equation of the perpendicular bisector of the line joining $(1, 2)$ and $(5, 4)$.",
  "$y = -2x + 9$", [r"$y = \frac{1}{2}x + \frac{3}{2}$", "$y = 2x - 3$", "$y = -2x + 4$"], "B", r"""
- Mid-point: $\left(\dfrac{1 + 5}{2}, \dfrac{2 + 4}{2}\right) = (3, 3)$
- Gradient of the line: $\dfrac{4 - 2}{5 - 1} = \dfrac{1}{2}$, so the perpendicular gradient is $-2$

$y - 3 = -2(x - 3)$

$y = -2x + 9$

Option $y = \frac{1}{2}x + \frac{3}{2}$ is the line that joins the two points. Option $y = 2x - 3$ has the wrong sign for the gradient. Option $y = -2x + 4$ goes through $(1, 2)$ instead of the mid-point.
""", through(-1 / grad(P, R), (3, 3)), [through(grad(P, R), P), through(2, (3, 3)), through(-2, P)])
assert all(abs(dist((x, 9 - 2 * x), P) - dist((x, 9 - 2 * x), R)) < 1e-9 for x in range(-9, 9))

q("medium", EQ, "The line $3x + 4y = 24$ cuts the $x$-axis at $A$ and the $y$-axis at $B$. Find the length of $AB$.",
  "$10$ units", ["$14$ units", r"$2\sqrt{7}$ units", "$24$ units"], "C", r"""
- When $y = 0$, $3x = 24$, so $A$ is $(8, 0)$.
- When $x = 0$, $4y = 24$, so $B$ is $(0, 6)$.

$AB = \sqrt{8^2 + 6^2} = \sqrt{100} = 10$ units

Option $14$ units adds $8$ and $6$. Option $2\sqrt{7}$ units subtracts the squares: $\sqrt{64 - 36}$. Option $24$ units uses the number in the equation; it is also the size of the area of triangle $OAB$.
""", dist((F(24, 3), 0), (0, F(24, 4))), [14, sqrt(28), 24])

q("medium", EQ, "A line cuts the $x$-axis at $(4, 0)$ and the $y$-axis at $(0, -6)$. Find its equation.",
  r"$y = \frac{3}{2}x - 6$", [r"$y = -\frac{3}{2}x - 6$", r"$y = \frac{2}{3}x - 6$", r"$y = \frac{3}{2}x + 4$"], "D", r"""
Gradient: $\dfrac{0 - (-6)}{4 - 0} = \dfrac{6}{4} = \dfrac{3}{2}$

The line cuts the $y$-axis at $-6$, so $c = -6$:

$y = \dfrac{3}{2}x - 6$

Option $y = -\frac{3}{2}x - 6$ has a sign mistake in the gradient. Option $y = \frac{2}{3}x - 6$ has the gradient upside down. Option $y = \frac{3}{2}x + 4$ uses the $x$-intercept for $c$.
""", through(grad((4, 0), (0, -6)), (4, 0)), [line(F(-3, 2), -6), line(F(2, 3), -6), line(F(3, 2), 4)])

A, B, C = (1, 2), (5, 3), (7, 8)
q("medium", MI, "$ABCD$ is a parallelogram. $A$ is $(1, 2)$, $B$ is $(5, 3)$ and $C$ is $(7, 8)$. Find the coordinates of $D$.",
  "$(3, 7)$", ["$(11, 9)$", "$(-1, -3)$", "$(4, 5)$"], "A", r"""
The diagonals $AC$ and $BD$ have the same mid-point:

mid-point of $AC$: $\left(\dfrac{1 + 7}{2}, \dfrac{2 + 8}{2}\right) = (4, 5)$

If $D$ is $(x, y)$, then $\dfrac{5 + x}{2} = 4$ and $\dfrac{3 + y}{2} = 5$, so $D$ is $(3, 7)$.

**Check:** from $A$ to $B$ is $4$ right and $1$ up, and from $D(3, 7)$ to $C(7, 8)$ is the same ✓

Option $(11, 9)$ makes the parallelogram $ABDC$. Option $(-1, -3)$ makes $ACBD$. Option $(4, 5)$ is the point where the diagonals cross.
""", next(pt(x, y) for x in range(-20, 21) for y in range(-20, 21) if (C[0] - x, C[1] - y) == (B[0] - A[0], B[1] - A[1])), [pt(B[0] + C[0] - A[0], B[1] + C[1] - A[1]), pt(A[0] + B[0] - C[0], A[1] + B[1] - C[1]), pt(4, 5)])

meet = next((x, y) for x in range(-20, 21) for y in range(-20, 21) if x + y == 5 and x - y == 1)
q("medium", EQ, "Find the equation of the line with gradient $3$ that passes through the point where $x + y = 5$ and $x - y = 1$ meet.",
  "$y = 3x - 7$", ["$y = 3x - 3$", "$y = 3x + 7$", "$y = 3x - 11$"], "B", r"""
Find the point first. Adding the equations gives $2x = 6$, so $x = 3$ and $y = 2$.

$y - 2 = 3(x - 3)$

$y = 3x - 9 + 2 = 3x - 7$

Option $y = 3x - 3$ goes through $(2, 3)$, with the coordinates the wrong way round. Option $y = 3x + 7$ has the wrong sign for the $7$. Option $y = 3x - 11$ uses $(3, -2)$.
""", through(3, meet), [through(3, meet[::-1]), line(3, 7), through(3, (3, -2))])

q("medium", MI, "$A(-2, 1)$ and $B(6, 7)$ are the ends of a diameter of a circle. Find the **radius** of the circle.",
  "$5$ units", ["$10$ units", "$7$ units", r"$\sqrt{10}$ units"], "C", r"""
Length of the diameter:

$AB = \sqrt{(6 - (-2))^2 + (7 - 1)^2} = \sqrt{64 + 36} = 10$

Radius: $10 \div 2 = 5$ units

Option $10$ units is the diameter. Option $7$ units is half of $8 + 6$. Option $\sqrt{10}$ units takes the square root of $10$ instead of half.
""", dist((-2, 1), (2, 4)), [10, F(8 + 6, 2), sqrt(10)])

# ======================= HARD =======================
q("hard", MI, r"Find the acute angle between the lines $y = 3x - 1$ and $x - 2y + 4 = 0$. (Take $\tan 71.6^\circ = 3$ and $\tan 26.6^\circ = 0.5$.)",
  r"$45^\circ$", [r"$98.2^\circ$", r"$71.6^\circ$", r"$26.6^\circ$"], "D", r"""
- The gradient of $y = 3x - 1$ is $3$, so the line makes an angle of $71.6^\circ$ with the $x$-axis.
- $x - 2y + 4 = 0$ gives $y = \dfrac{1}{2}x + 2$. Its gradient is $0.5$, so the angle is $26.6^\circ$.

Angle between the lines: $71.6^\circ - 26.6^\circ = 45^\circ$

Option $98.2^\circ$ adds the angles. Option $71.6^\circ$ is the angle of the first line with the $x$-axis, and option $26.6^\circ$ is the angle of the second.
""", round(degrees(atan(3)) - degrees(atan(0.5)), 9), [F("98.2"), F("71.6"), F("26.6")])

q("hard", MI, "Find the shortest distance from the origin to the line $3x + 4y = 25$.",
  "$5$ units", ["$25$ units", r"$\frac{25}{4}$ units", r"$\frac{25}{3}$ units"], "A", r"""
The shortest distance is along the **perpendicular** from the origin.

The gradient of $3x + 4y = 25$ is $-\dfrac{3}{4}$, so the perpendicular is $y = \dfrac{4}{3}x$. Substitute:

$3x + \dfrac{16}{3}x = 25$

$\dfrac{25}{3}x = 25$, so $x = 3$ and $y = 4$

Distance: $\sqrt{3^2 + 4^2} = 5$ units

Option $25$ units is the number in the equation. Option $\frac{25}{4}$ units is the distance to the line along the $y$-axis, and option $\frac{25}{3}$ units is the distance along the $x$-axis. Both are longer.
""", min(dist((0, 0), (x, (25 - 3 * x) / 4)) for x in (n / 100 for n in range(-1000, 1001))), [25, F(25, 4), F(25, 3)])

q("hard", EQ, "A triangle is made by the $x$-axis and the lines $y = x$ and $x + y = 8$. Find its area.",
  "$16$ square units", ["$32$ square units", "$8$ square units", "$64$ square units"], "B", r"""
Find the three vertices:

- $y = x$ meets the $x$-axis at $(0, 0)$
- $x + y = 8$ meets the $x$-axis at $(8, 0)$
- $y = x$ and $x + y = 8$ meet where $2x = 8$, at $(4, 4)$

The base on the $x$-axis is $8$ units, and the height is $4$ units:

area $= \dfrac{1}{2} \times 8 \times 4 = 16$ square units

Option $32$ square units forgets the $\frac{1}{2}$. Option $8$ square units uses $4$ for the base as well as the height. Option $64$ square units squares $8$.
""", F(abs(0 * (0 - 4) + 8 * (4 - 0) + 4 * (0 - 0)), 2), [8 * 4, F(4 * 4, 2), 64])

q("hard", MI, r"$A$ is $(1, 2)$, $B$ is $(4, 3)$ and $C$ is $(k, 9)$. Angle $ABC$ is $90^\circ$. Find $k$.",
  "$2$", ["$22$", "$6$", "$-14$"], "C", r"""
Gradient of $AB$: $\dfrac{3 - 2}{4 - 1} = \dfrac{1}{3}$

$BC$ is perpendicular to $AB$, so its gradient is $-3$:

$\dfrac{9 - 3}{k - 4} = -3$

$6 = -3(k - 4)$

$k - 4 = -2$, so $k = 2$

Option $22$ makes $BC$ **parallel** to $AB$. Option $6$ uses a gradient of $+3$. Option $-14$ uses a gradient of $-\frac{1}{3}$.
""", next(k for k in range(-50, 50) if (1 - 4) * (k - 4) + (2 - 3) * (9 - 3) == 0), [4 + 6 * 3, 4 + F(6, 3), 4 - 6 * 3])

q("hard", EQ, "A straight line cuts the $x$-axis at $P$ and the $y$-axis at $Q$. The mid-point of $PQ$ is $(3, -2)$. Find the equation of the line.",
  r"$y = \frac{2}{3}x - 4$", [r"$y = -\frac{2}{3}x$", r"$y = \frac{3}{2}x - 4$", r"$y = \frac{2}{3}x - 2$"], "D", r"""
Let $P$ be $(p, 0)$ and $Q$ be $(0, q)$. Their mid-point is $\left(\dfrac{p}{2}, \dfrac{q}{2}\right)$:

- $\dfrac{p}{2} = 3$, so $p = 6$
- $\dfrac{q}{2} = -2$, so $q = -4$

Gradient: $\dfrac{0 - (-4)}{6 - 0} = \dfrac{2}{3}$

The line cuts the $y$-axis at $-4$: $y = \dfrac{2}{3}x - 4$

Option $y = -\frac{2}{3}x$ joins the mid-point to the origin. Option $y = \frac{3}{2}x - 4$ has the gradient upside down. Option $y = \frac{2}{3}x - 2$ uses the mid-point's $y$-coordinate as the intercept.
""", through(grad((2 * 3, 0), (0, 2 * -2)), (3, -2)), [through(grad((0, 0), (3, -2)), (0, 0)), line(F(3, 2), -4), line(F(2, 3), -2)])

q("hard", MI, "A point on the $x$-axis is the same distance from $(2, 3)$ as from $(6, 5)$. Find its $x$-coordinate.",
  "$6$", ["$4$", "$5$", "$2$"], "A", r"""
Let the point be $(x, 0)$. The two distances are equal, so their squares are equal:

$(x - 2)^2 + 3^2 = (x - 6)^2 + 5^2$

$x^2 - 4x + 13 = x^2 - 12x + 61$

$8x = 48$, so $x = 6$

**Check:** the distances are $\sqrt{16 + 9} = 5$ and $\sqrt{0 + 25} = 5$ ✓

Option $4$ is the $x$-coordinate of the mid-point, but the mid-point is not on the $x$-axis. Option $5$ is the distance. Option $2$ is directly below the first point.
""", next(x for x in range(-50, 50) if (x - 2) ** 2 + 9 == (x - 6) ** 2 + 25), [4, 5, 2])

px, py = next((x, y) for x in range(-20, 21) for y in range(-20, 21) if x + y == 4 and 2 * x - y == 5)
q("hard", EQ, "The lines $x + y = 4$, $2x - y = 5$ and $kx + 2y = 14$ all pass through the same point. Find $k$.",
  "$4$", [r"$\frac{16}{3}$", r"$\frac{14}{3}$", "$8$"], "B", r"""
Find where the first two lines meet. Adding them gives $3x = 9$, so $x = 3$ and $y = 1$.

The third line also passes through $(3, 1)$:

$3k + 2 \times 1 = 14$

$3k = 12$, so $k = 4$

Option $\frac{16}{3}$ adds $2$ to $14$ instead of subtracting it. Option $\frac{14}{3}$ leaves out $2y$. Option $8$ uses $(1, 3)$, with the coordinates the wrong way round.
""", next(k for k in range(-50, 50) if k * px + 2 * py == 14), [F(16, 3), F(14, 3), 14 - 6])

paper.write(sys.argv[1])
