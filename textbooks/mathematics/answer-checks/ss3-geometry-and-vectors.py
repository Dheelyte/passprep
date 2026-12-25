r"""SS3 Geometry and vectors (revision) questions (New General Mathematics SS3, Chapter 19).

Original questions that follow the chapter: mixed exam-style questions on angles, triangles, polygons, circles, transformations
and vectors. (No drawings: each figure is described in words.)
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-geometry-and-vectors.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt, sin, cos, radians, degrees, atan2, dist, hypot
from mcq import Paper, Column, Pair, LETTERS as L

paper = Paper("Mathematics", "Plane Geometry")
q = paper.q
AP, TP, CT = "Angles and parallel lines", "Triangles and polygons", "Circle theorems"
VE, TF = "Vectors and Transformation / Vectors in a plane", "Vectors and Transformation / Transformations in the Cartesian plane"
def col(a, b): return rf"$\begin{{pmatrix}} {a} \\ {b} \end{{pmatrix}}$"
def pt(p): return "$(" + ", ".join(str(v) if F(v).denominator == 1 else ("-" if v < 0 else "") + rf"\frac{{{abs(F(v)).numerator}}}{{{F(v).denominator}}}" for v in p) + ")$"
def angle(a, b, c):
    t = abs(degrees(atan2(a[1] - b[1], a[0] - b[0]) - atan2(c[1] - b[1], c[0] - b[0]))) % 360; return round(min(t, 360 - t), 6)
def on(d, r=1): return (r * cos(radians(d)), r * sin(radians(d)))
def mirror_x(p, a): return (2 * a - p[0], p[1])  # reflection in the line x = a
def enlarge(p, c, k): return tuple(F(ci) + F(k) * (F(pi) - ci) for pi, ci in zip(p, c))
def dm(m): return f"{m // 60}° {m % 60}′"

# ======================= EASY =======================
a1, a2 = 35 * 60 + 24, 18 * 60 + 50
q("easy", AP, r"$1^\circ = 60'$ ($60$ minutes). Add $35^\circ\,24'$ and $18^\circ\,50'$.",
  "54° 14′", ["53° 74′", "53° 14′", "16° 34′"], "A", r"""
- Minutes: $24' + 50' = 74' = 1^\circ\,14'$. Write $14'$ and carry $1^\circ$.
- Degrees: $35^\circ + 18^\circ + 1^\circ = 54^\circ$

The sum is $54^\circ\,14'$.

Option 53° 74′ doesn't change $60'$ into $1^\circ$. Option 53° 14′ forgets to carry the $1^\circ$. Option 16° 34′ subtracts instead of adding.
""", dm(a1 + a2), [f"{35 + 18}° {24 + 50}′", dm(a1 + a2 - 60), dm(a1 - a2)])

q("easy", TF, "Find the image of the origin, $(0, 0)$, after a reflection in the line $x = 3$.",
  "$(6, 0)$", ["$(3, 0)$", "$(0, 6)$", "$(-6, 0)$"], "B", r"""
The line $x = 3$ is vertical, and the origin is $3$ units to its left. The image is $3$ units to its right:

$3 + 3 = 6$, so the image is $(6, 0)$

Option $(3, 0)$ is on the mirror line. Option $(0, 6)$ reflects in the line $y = 3$. Option $(-6, 0)$ moves in the wrong direction.
""", pt(mirror_x((0, 0), 3)), ["$(3, 0)$", "$(0, 6)$", pt(mirror_x((0, 0), -3))])

angles = [55, 70, 180 - 55 - 70]
kind = "right-angled" if 90 in angles else {1: "equilateral", 2: "isosceles", 3: "scalene"}[len(set(angles))]
q("easy", TP, r"Two angles of a triangle are $55^\circ$ and $70^\circ$. What kind of triangle is it?",
  "isosceles", ["equilateral", "right-angled", "scalene"], "C", r"""
Third angle: $180^\circ - 55^\circ - 70^\circ = 55^\circ$

Two of the angles are equal, so two of the sides are equal. The triangle is **isosceles**.

Option "equilateral" needs three angles of $60^\circ$. Option "right-angled" needs an angle of $90^\circ$. Option "scalene" needs three different angles.
""", kind, ["equilateral", "right-angled", "scalene"])

q("easy", VE, r"If $\overrightarrow{AB} = \begin{pmatrix} 4 \\ -3 \end{pmatrix}$, write $\overrightarrow{BA}$ as a column vector.",
  col(-4, 3), [col(-4, -3), col(4, 3), col(-3, 4)], "D", r"""
$\overrightarrow{BA}$ has the same length as $\overrightarrow{AB}$ but the **opposite** direction, so change both signs:

$\overrightarrow{BA} = -\overrightarrow{AB} = \begin{pmatrix} -4 \\ 3 \end{pmatrix}$

Option $\begin{pmatrix} -4 \\ -3 \end{pmatrix}$ changes only the first sign. Option $\begin{pmatrix} 4 \\ 3 \end{pmatrix}$ changes only the second sign. Option $\begin{pmatrix} -3 \\ 4 \end{pmatrix}$ changes the two numbers round.
""", Column((0 - 4, 0 + 3)), [Column((-4, -3)), Column((4, 3)), Column((-3, 4))])

q("easy", CT, "Two circles of radii $5$ cm and $3$ cm touch each other **externally**. How far apart are their centres?",
  "$8$ cm", ["$2$ cm", "$4$ cm", "$16$ cm"], "A", r"""
The point where the circles touch is on the line that joins the centres. So the distance between the centres is the sum of the radii:

$5 + 3 = 8$ cm

Option $2$ cm is for circles that touch **internally**: $5 - 3$. Option $4$ cm is the mean of the radii. Option $16$ cm adds the diameters.
""", 5 + 3, [5 - 3, F(5 + 3, 2), 10 + 6])

q("easy", AP, "Through what angle does the **hour** hand of a clock turn in $2\\frac{1}{2}$ hours?",
  r"$75^\circ$", [r"$150^\circ$", r"$30^\circ$", r"$900^\circ$"], "B", r"""
The hour hand turns through $360^\circ$ in $12$ hours, so it turns through $360^\circ \div 12 = 30^\circ$ in $1$ hour.

$2\dfrac{1}{2} \times 30^\circ = 75^\circ$

Option $150^\circ$ takes a full turn as $6$ hours. Option $30^\circ$ is for only $1$ hour. Option $900^\circ$ is the angle turned by the **minute** hand.
""", F(5, 2) * F(360, 12), [F(5, 2) * F(360, 6), 30, F(5, 2) * 360])

q("easy", TF, "An enlargement has its centre at the origin and a scale factor of $-1$. Which transformation has the same effect?",
  "a rotation through 180° about the origin", ["a reflection in the x-axis", "a rotation through 90° about the origin", "a translation"], "C", r"""
A scale factor of $-1$ takes $(x, y)$ to $(-x, -y)$. The size doesn't change, but every point goes to the opposite side of the origin, at the same distance.

This is **a rotation through 180° about the origin**.

Option "a reflection in the x-axis" takes $(x, y)$ to $(x, -y)$. Option "a rotation through 90° about the origin" takes $(x, y)$ to $(-y, x)$ or $(y, -x)$. Option "a translation" moves every point by the same distance, but here the origin doesn't move.
""", "a rotation through 180° about the origin", ["a reflection in the x-axis", "a rotation through 90° about the origin", "a translation"], hand=True)

q("easy", TP, "Which of these **cannot** be the exterior angle of a regular polygon?",
  r"$50^\circ$", [r"$24^\circ$", r"$36^\circ$", r"$45^\circ$"], "D", r"""
The exterior angles add up to $360^\circ$, so $360$ divided by the exterior angle must be a **whole number** of sides.

$360 \div 50 = 7.2$, which is not a whole number.

- Option $24^\circ$ gives $360 \div 24 = 15$ sides.
- Option $36^\circ$ gives $360 \div 36 = 10$ sides.
- Option $45^\circ$ gives $360 \div 45 = 8$ sides.
""", next(e for e in (24, 36, 45, 50) if 360 % e), [24, 36, 45])

# ======================= MEDIUM =======================
q("medium", VE, r"Find $x$ and $y$ if $x\begin{pmatrix} 3 \\ 1 \end{pmatrix} + y\begin{pmatrix} 1 \\ -2 \end{pmatrix} = \begin{pmatrix} 9 \\ -4 \end{pmatrix}$.",
  "$x = 2, y = 3$", ["$x = 3, y = 2$", "$x = 2, y = -3$", "$x = 9, y = -4$"], "A", r"""
Write one equation for each row:

- $3x + y = 9$
- $x - 2y = -4$

From the first, $y = 9 - 3x$. Put this into the second:

$x - 2(9 - 3x) = -4$

$7x = 14$, so $x = 2$ and $y = 9 - 6 = 3$

Option $x = 3, y = 2$ has the values the wrong way round. Option $x = 2, y = -3$ has a sign mistake; it gives $3$ in the first row. Option $x = 9, y = -4$ just copies the vector on the right.
""", next(Pair((x, y)) for x in range(-20, 21) for y in range(-20, 21) if (3 * x + y, x - 2 * y) == (9, -4)), [Pair((3, 2)), Pair((2, -3)), Pair((9, -4))])

arc = angle(on(0), on(200), on(72))
q("medium", CT, r"$A$ and $B$ are points on a circle, and the minor arc $AB$ is $\frac{1}{5}$ of the circumference. $C$ is a point on the major arc. Find $\angle ACB$.",
  r"$36^\circ$", [r"$72^\circ$", r"$144^\circ$", r"$18^\circ$"], "B", r"""
Angle at the centre: $\dfrac{1}{5} \times 360^\circ = 72^\circ$

The angle at the circumference is half of the angle at the centre:

$\angle ACB = 72^\circ \div 2 = 36^\circ$

Option $72^\circ$ is the angle at the centre. Option $144^\circ$ is for a point on the **minor** arc, or doubles instead of halving. Option $18^\circ$ halves twice.
""", arc, [72, 144, 18])

q("medium", TP, "A **diagonal** of a polygon joins two corners that are not next to each other. How many diagonals does an octagon ($8$ sides) have?",
  "$20$", ["$5$", "$40$", "$28$"], "C", r"""
From each corner you can draw diagonals to $8 - 3 = 5$ other corners. (Not to itself, and not to the two corners next to it.)

$8 \times 5 = 40$, but this counts each diagonal from both of its ends:

$40 \div 2 = 20$

Option $5$ is the number of diagonals from one corner. Option $40$ counts each diagonal twice. Option $28$ includes the $8$ sides.
""", sum((j - i) % 8 not in (1, 7) for i in range(8) for j in range(i + 1, 8)), [5, 40, 8 * 7 // 2])

move = lambda p, v: (F(p[0]) + v[0], F(p[1]) + v[1])
q("medium", TF, r"The point $(4, -6)$ is enlarged with centre the origin and scale factor $\frac{1}{2}$. The image is then translated by $\begin{pmatrix} 1 \\ 5 \end{pmatrix}$. Find the final image.",
  "$(3, 2)$", [r"$(\frac{5}{2}, -\frac{1}{2})$", "$(9, -7)$", "$(1, -8)$"], "D", r"""
- Enlargement: $\dfrac{1}{2} \times (4, -6) = (2, -3)$
- Translation: $(2 + 1, -3 + 5) = (3, 2)$

Option $(\frac{5}{2}, -\frac{1}{2})$ does the translation first. Option $(9, -7)$ uses a scale factor of $2$. Option $(1, -8)$ subtracts the vector instead of adding it.
""", pt(move(enlarge((4, -6), (0, 0), F(1, 2)), (1, 5))), [pt(enlarge(move((4, -6), (1, 5)), (0, 0), F(1, 2))), pt(move(enlarge((4, -6), (0, 0), 2), (1, 5))), pt(move((2, -3), (-1, -5)))])

q("medium", VE, r"The vector $\begin{pmatrix} -5 \\ 5 \end{pmatrix}$ gives a journey in km. The top number is the distance **east**, and the bottom number is the distance **north**. Find the bearing of this journey.",
  r"$315^\circ$", [r"$135^\circ$", r"$045^\circ$", r"$225^\circ$"], "A", r"""
$-5$ km east means $5$ km **west**. So the journey is $5$ km west and $5$ km north, which is exactly north-west.

Bearing: $360^\circ - 45^\circ = 315^\circ$

Option $135^\circ$ is the opposite direction, south-east. Option $045^\circ$ ignores the minus sign. Option $225^\circ$ is south-west.
""", round(degrees(atan2(-5, 5)) % 360, 6), [135, 45, 225])

x0 = next(x for x in range(1, 100) if 5 * x - 20 == 3 * x + 30)
q("medium", AP, r"Two straight lines cross. Two **vertically opposite** angles are $(5x - 20)^\circ$ and $(3x + 30)^\circ$. Find the size of each of the **other** two angles.",
  r"$75^\circ$", [r"$105^\circ$", r"$25^\circ$", r"$15^\circ$"], "B", r"""
Vertically opposite angles are equal:

$5x - 20 = 3x + 30$

$2x = 50$, so $x = 25$

Each of these angles is $5 \times 25 - 20 = 105$ degrees. Each of the other two is on a straight line with one of them:

$180^\circ - 105^\circ = 75^\circ$

Option $105^\circ$ is the size of the given angles. Option $25^\circ$ is the value of $x$. Option $15^\circ$ is $105^\circ - 90^\circ$.
""", 180 - (5 * x0 - 20), [5 * x0 - 20, x0, 15])

q("medium", CT, "Two chords $AB$ and $CD$ of a circle cross at $X$, inside the circle. $AX = 4$ cm, $XB = 9$ cm and $CX = 3$ cm. Find $XD$.",
  "$12$ cm", ["$10$ cm", r"$\frac{27}{4}$ cm", r"$\frac{4}{3}$ cm"], "C", r"""
$\angle CAB = \angle CDB$ (angles in the same segment), and the angles at $X$ are vertically opposite. So triangles $AXC$ and $DXB$ are similar:

$\dfrac{AX}{XD} = \dfrac{CX}{XB}$

$\dfrac{4}{XD} = \dfrac{3}{9}$

$XD = \dfrac{4 \times 9}{3} = 12$ cm

Option $10$ cm makes the two chords equal: $4 + 9 - 3$. Option $\frac{27}{4}$ cm multiplies the wrong pair: $\frac{9 \times 3}{4}$. Option $\frac{4}{3}$ cm also multiplies the wrong pair: $\frac{4 \times 3}{9}$.
""", F(4 * 9, 3), [4 + 9 - 3, F(9 * 3, 4), F(4 * 3, 9)])

q("medium", TP, r"In triangle $ABC$, $\angle ABC = 90^\circ$, $AB = 10$ cm and $BC = 24$ cm. $M$ is the mid-point of $AC$. Find $BM$.",
  "$13$ cm", ["$26$ cm", "$6.5$ cm", "$17$ cm"], "D", r"""
$AC = \sqrt{10^2 + 24^2} = \sqrt{676} = 26$ cm

The angle at $B$ is a right angle, so $B$ is on the circle with $AC$ as diameter. $M$ is the centre of this circle, and $BM$ is a radius:

$BM = 26 \div 2 = 13$ cm

Option $26$ cm is $AC$. Option $6.5$ cm halves $26$ twice. Option $17$ cm is the mean of $AB$ and $BC$.
""", round(dist((0, 0), (12, 5)), 9), [26, F("6.5"), 17])

q("medium", TF, "The point $(0, 5)$ is reflected in the line $x = 1$, and the image is then reflected in the line $x = 4$. Find the final image.",
  "$(6, 5)$", ["$(2, 5)$", "$(-6, 5)$", "$(5, 5)$"], "A", r"""
- $(0, 5)$ is $1$ unit to the left of $x = 1$, so its image is $1$ unit to the right: $(2, 5)$
- $(2, 5)$ is $2$ units to the left of $x = 4$, so its image is $2$ units to the right: $(6, 5)$

(The two reflections together are a translation through **twice** the distance between the lines: $2 \times 3 = 6$.)

Option $(2, 5)$ stops after the first reflection. Option $(-6, 5)$ does the reflections in the wrong order. Option $(5, 5)$ adds $1$ and $4$.
""", pt(mirror_x(mirror_x((0, 5), 1), 4)), [pt(mirror_x((0, 5), 1)), pt(mirror_x(mirror_x((0, 5), 4), 1)), "$(5, 5)$"])

q("medium", VE, r"The position vector of $A$ is $\begin{pmatrix} 2 \\ 7 \end{pmatrix}$. $M$ is the mid-point of $AB$, and its position vector is $\begin{pmatrix} 5 \\ 3 \end{pmatrix}$. Find the position vector of $B$.",
  col(8, -1), [col(3, -4), col(7, 10), col(r"\frac{7}{2}", 5)], "B", r"""
$\overrightarrow{AM} = \begin{pmatrix} 5 - 2 \\ 3 - 7 \end{pmatrix} = \begin{pmatrix} 3 \\ -4 \end{pmatrix}$

$\overrightarrow{MB}$ is equal to $\overrightarrow{AM}$, so go the same way again from $M$:

$\begin{pmatrix} 5 + 3 \\ 3 - 4 \end{pmatrix} = \begin{pmatrix} 8 \\ -1 \end{pmatrix}$

Option $\begin{pmatrix} 3 \\ -4 \end{pmatrix}$ is $\overrightarrow{AM}$. Option $\begin{pmatrix} 7 \\ 10 \end{pmatrix}$ adds the two position vectors. Option $\begin{pmatrix} \frac{7}{2} \\ 5 \end{pmatrix}$ is the mid-point of $AM$.
""", next(Column((x, y)) for x in range(-30, 31) for y in range(-30, 31) if (2 + x, 7 + y) == (10, 6)), [Column((3, -4)), Column((7, 10)), Column((F(7, 2), 5))])

# a cyclic trapezium: A, B on one horizontal chord and D, C on another, with the angle at A made equal to 72 degrees
def trapezium(low, high): # corners at angles below and above the horizontal diameter
    A, B, C, D = on(180 + low), on(-low), on(high), on(180 - high); return angle(D, A, B), angle(A, B, C)
low, high = next((l, h) for l in range(1, 90) for h in range(1, 90) if abs(trapezium(l, h)[0] - 72) < 1e-6)
q("medium", CT, r"$ABCD$ is a cyclic quadrilateral in which $AB$ is parallel to $DC$. If $\angle DAB = 72^\circ$, find $\angle ABC$.",
  r"$72^\circ$", [r"$108^\circ$", r"$36^\circ$", r"$90^\circ$"], "C", r"""
- $AB$ is parallel to $DC$, so $\angle ADC = 180^\circ - 72^\circ = 108^\circ$ (co-interior angles)
- $\angle ABC$ and $\angle ADC$ are opposite angles of a cyclic quadrilateral, so $\angle ABC = 180^\circ - 108^\circ = 72^\circ$

Option $108^\circ$ is $\angle ADC$. Option $36^\circ$ halves $72^\circ$. Option $90^\circ$ would be right only if $ABCD$ were a rectangle.
""", trapezium(low, high)[1], [108, 36, 90])

# ======================= HARD =======================
q("hard", TP, r"All the interior angles of a **convex** polygon except one add up to $1\,000^\circ$. How many sides does the polygon have?",
  "$8$", ["$7$", "$6$", "$9$"], "D", r"""
The sum of all the interior angles is a multiple of $180^\circ$, and the missing angle is between $0^\circ$ and $180^\circ$. So the sum is between $1\,000^\circ$ and $1\,180^\circ$.

$6 \times 180^\circ = 1\,080^\circ$ is the only multiple of $180^\circ$ there.

$n - 2 = 6$, so $n = 8$

(The missing angle is $80^\circ$.)

Option $7$ gives a sum of $900^\circ$, which is less than $1\,000^\circ$. Option $6$ is the value of $n - 2$. Option $9$ gives $1\,260^\circ$; the missing angle would be $260^\circ$, which is not possible in a convex polygon.
""", next(n for n in range(3, 50) if 0 < 180 * (n - 2) - 1000 < 180), [7, 6, 9])

q("hard", VE, "A boat is steered due north at $8$ km/h in still water. A current carries it due east at $6$ km/h at the same time. Find the actual speed of the boat.",
  "$10$ km/h", ["$14$ km/h", "$2$ km/h", "$7$ km/h"], "A", r"""
Add the two velocities as vectors:

$\begin{pmatrix} 0 \\ 8 \end{pmatrix} + \begin{pmatrix} 6 \\ 0 \end{pmatrix} = \begin{pmatrix} 6 \\ 8 \end{pmatrix}$

The speed is the magnitude: $\sqrt{6^2 + 8^2} = \sqrt{100} = 10$ km/h

Option $14$ km/h adds the speeds, which is right only if the directions are the same. Option $2$ km/h subtracts them, which is right only if the directions are opposite. Option $7$ km/h is the mean of the two speeds.
""", round(hypot(0 + 6, 8 + 0), 9), [14, 2, 7])

found = [(x, y) for x in range(-20, 21) for y in range(-20, 21) if enlarge((x, y), (1, 1), -2) == (-5, 7)]
q("hard", TF, "An enlargement with centre $(1, 1)$ and scale factor $-2$ maps the point $P$ onto $(-5, 7)$. Find $P$.",
  "$(4, -2)$", ["$(-2, 4)$", "$(13, -11)$", r"$(\frac{5}{2}, -\frac{7}{2})$"], "B", r"""
From the centre to the image: $\begin{pmatrix} -5 - 1 \\ 7 - 1 \end{pmatrix} = \begin{pmatrix} -6 \\ 6 \end{pmatrix}$

This is $-2$ times the vector from the centre to $P$. So divide by $-2$: $\begin{pmatrix} 3 \\ -3 \end{pmatrix}$

$P$ is $(1 + 3, 1 - 3) = (4, -2)$

Option $(-2, 4)$ uses a scale factor of $+2$. Option $(13, -11)$ enlarges the image again instead of going back. Option $(\frac{5}{2}, -\frac{7}{2})$ takes the origin as the centre.
""", pt(found[0]), [pt(enlarge((-5, 7), (1, 1), F(1, 2))), pt(enlarge((-5, 7), (1, 1), -2)), pt(enlarge((-5, 7), (0, 0), F(-1, 2)))])

q("hard", CT, "Two circles, with radii $13$ cm and $15$ cm, cut each other at $P$ and $Q$. $PQ = 24$ cm, and the centres are on **opposite** sides of $PQ$. How far apart are the centres?",
  "$14$ cm", ["$4$ cm", "$28$ cm", "$24$ cm"], "C", r"""
The line that joins the centres cuts $PQ$ in half at right angles, so half of $PQ$ is $12$ cm.

- First centre to $PQ$: $\sqrt{13^2 - 12^2} = \sqrt{25} = 5$ cm
- Second centre to $PQ$: $\sqrt{15^2 - 12^2} = \sqrt{81} = 9$ cm

The centres are on opposite sides, so add: $5 + 9 = 14$ cm

Option $4$ cm is for centres on the **same** side of $PQ$. Option $28$ cm adds the two radii. Option $24$ cm is the length of $PQ$.
""", next(a + b for a in range(1, 50) for b in range(1, 50) if a * a + 144 == 169 and b * b + 144 == 225), [9 - 5, 13 + 15, 24])

gap = lambda t: abs(120 + F(t) / 2 - 6 * F(t))
times = [F(n, 11) for n in range(0, 660) if gap(F(n, 11)) == 90]
q("hard", AP, "At 4 o'clock the angle between the hands of a clock is $120^\\circ$. How many minutes **after** 4 o'clock are the hands at right angles for the **first** time?",
  r"$\frac{60}{11}$ minutes", ["$5$ minutes", "$15$ minutes", r"$\frac{420}{11}$ minutes"], "D", r"""
In one minute, the minute hand turns through $6^\circ$ and the hour hand through $\dfrac{1}{2}^\circ$. So the minute hand gains $5\dfrac{1}{2}^\circ$ every minute.

The angle must go down from $120^\circ$ to $90^\circ$, so the minute hand must gain $30^\circ$:

$30 \div \dfrac{11}{2} = \dfrac{60}{11}$ minutes, which is about $5\dfrac{1}{2}$ minutes

Option $5$ minutes forgets that the hour hand moves too: $30 \div 6$. Option $15$ minutes is the time in which the minute hand turns through $90^\circ$. Option $\frac{420}{11}$ minutes is the **second** time that the hands are at right angles.
""", times[0], [F(30, 6), F(90, 6), times[1]])

hexa = [on(60 * k, 6) for k in range(6)]
mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
q("hard", TP, "Each side of a regular hexagon is $6$ cm long. Find the distance between two **opposite sides**.",
  r"$6\sqrt{3}$ cm", ["$12$ cm", "$6$ cm", r"$3\sqrt{3}$ cm"], "A", r"""
Lines from the centre to the corners cut the hexagon into $6$ equilateral triangles with sides of $6$ cm.

Height of one triangle: $\sqrt{6^2 - 3^2} = \sqrt{27} = 3\sqrt{3}$ cm

The distance between opposite sides is two of these heights: $2 \times 3\sqrt{3} = 6\sqrt{3}$ cm

Option $12$ cm is the distance between two opposite **corners**. Option $6$ cm is the distance from the centre to a corner. Option $3\sqrt{3}$ cm is the distance from the centre to a side.
""", dist(mid(hexa[0], hexa[1]), mid(hexa[3], hexa[4])), [12, 6, 3 * sqrt(3)])

p, qq = F(L["p"]), F(L["q"])
q("hard", VE, r"$ABCD$ is a parallelogram with $\overrightarrow{AB} = \mathbf{p}$ and $\overrightarrow{AD} = \mathbf{q}$. $F$ is the point on $DC$ such that $DF : FC = 1 : 2$. Express $\overrightarrow{BF}$ in terms of $\mathbf{p}$ and $\mathbf{q}$.",
  r"$\mathbf{q} - \frac{2}{3}\mathbf{p}$", [r"$\mathbf{q} + \frac{1}{3}\mathbf{p}$", r"$\frac{2}{3}\mathbf{p} - \mathbf{q}$", r"$\mathbf{q} - \frac{1}{3}\mathbf{p}$"], "B", r"""
$DC$ is equal and parallel to $AB$, so $\overrightarrow{DC} = \mathbf{p}$ and $\overrightarrow{DF} = \dfrac{1}{3}\mathbf{p}$.

Go from $B$ to $F$ through $A$ and $D$:

$\overrightarrow{BF} = \overrightarrow{BA} + \overrightarrow{AD} + \overrightarrow{DF} = -\mathbf{p} + \mathbf{q} + \dfrac{1}{3}\mathbf{p} = \mathbf{q} - \dfrac{2}{3}\mathbf{p}$

Option $\mathbf{q} + \frac{1}{3}\mathbf{p}$ is $\overrightarrow{AF}$. Option $\frac{2}{3}\mathbf{p} - \mathbf{q}$ is $\overrightarrow{FB}$, the opposite direction. Option $\mathbf{q} - \frac{1}{3}\mathbf{p}$ takes $F$ nearer to $C$, with $DF : FC = 2 : 1$.
""", (qq + p / 3) - p, [qq + p / 3, p - (qq + p / 3), (qq + 2 * p / 3) - p])

paper.write(sys.argv[1])
