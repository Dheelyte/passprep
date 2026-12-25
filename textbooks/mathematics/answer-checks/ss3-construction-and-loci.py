r"""SS3 Construction and loci (revision) questions (New General Mathematics SS3, Chapter 22).

Original questions that follow the chapter: ruler-and-compass constructions, loci in a plane and in space, and lengths that come
from a construction. (No drawings: each figure is described in words.)
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-construction-and-loci.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt, pi, dist, acos, degrees, hypot
from mcq import Paper, formula

paper = Paper("Mathematics", "Plane Geometry")
q = paper.q
CO, LO = "Construction", "Loci"
def cross(p, r, s, t):
    """How many points are at distance r from p and at distance t from s."""
    d = dist(p, s); return 0 if d > r + t + 1e-9 or d < abs(r - t) - 1e-9 else 1 if abs(d - r - t) < 1e-9 or abs(d - abs(r - t)) < 1e-9 else 2

# ======================= EASY =======================
q("easy", CO, r"Which angle must you construct and then **bisect** to get an angle of $67\frac{1}{2}^\circ$?",
  r"$135^\circ$", [r"$112.5^\circ$", r"$157.5^\circ$", r"$33.75^\circ$"], "A", r"""
Bisecting cuts an angle into two equal halves, so the angle must be twice as big:

$2 \times 67\dfrac{1}{2}^\circ = 135^\circ$

(To construct $135^\circ$, add $45^\circ$ to a right angle.)

Option $112.5^\circ$ is $180^\circ - 67.5^\circ$. Option $157.5^\circ$ adds $90^\circ$. Option $33.75^\circ$ halves the angle instead of doubling it.
""", F("67.5") * 2, [180 - F("67.5"), 90 + F("67.5"), F("67.5") / 2])

q("easy", LO, "What is the locus of the tip of the minute hand of a clock, as the hand moves for one hour?",
  "a circle", ["a straight line", "a semicircle", "a point"], "B", r"""
The tip is always the same distance from the centre of the clock, and in one hour the hand makes a full turn. So the locus is **a circle**.

Option "a straight line" is wrong because the tip turns round the centre. Option "a semicircle" is the locus for **half** an hour. Option "a point" is the locus of the **centre** of the clock, which doesn't move.
""", "a circle", ["a straight line", "a semicircle", "a point"], hand=True)

q("easy", CO, "To divide a line $AB$ into $5$ equal parts, you draw another line $AX$ and mark $5$ equal steps on it with your compasses, starting from $A$. What should you do next?",
  "Join the fifth mark to B.", ["Join the first mark to B.", "Join the third mark to B.", "Bisect the angle between AB and AX."], "C", r"""
Join the **last** mark, the fifth one, to $B$. Then draw lines through the other marks parallel to this line. Equal steps on $AX$ give equal steps on $AB$, so $AB$ is cut into $5$ equal parts.

Option "Join the first mark to B." would make the other parallel lines miss $AB$. Option "Join the third mark to B." would divide $AB$ into $3$ equal parts. Option "Bisect the angle between AB and AX." doesn't divide the line at all.
""", "Join the fifth mark to B.", ["Join the first mark to B.", "Join the third mark to B.", "Bisect the angle between AB and AX."], hand=True)

q("easy", LO, "Two parallel lines are $8$ cm apart. What is the locus of points on the same flat surface that are equidistant from the two lines?",
  "one line parallel to them, 4 cm from each", ["one line parallel to them, 8 cm from each", "a circle of radius 4 cm", "one line at right angles to them"], "D", r"""
A point halfway between the lines is $8 \div 2 = 4$ cm from each. All such points form **one line parallel to them, 4 cm from each**.

Option "one line parallel to them, 8 cm from each" is not possible, because the lines are only $8$ cm apart. Option "a circle of radius 4 cm" has only two points that are equidistant from the lines. Option "one line at right angles to them" has only one such point.
""", "one line parallel to them, 4 cm from each", ["one line parallel to them, 8 cm from each", "a circle of radius 4 cm", "one line at right angles to them"], hand=True)

q("easy", CO, "You construct the perpendicular bisector of a chord of a circle. Which point does it **always** pass through?",
  "the centre of the circle", ["one end of the chord", "the mid-point of a radius", "a point outside the circle only"], "A", r"""
The centre is the same distance from both ends of the chord, because both distances are radii. So **the centre of the circle** is on the perpendicular bisector.

This is how to find the centre of a circle: draw two chords, and construct their perpendicular bisectors.

Option "one end of the chord" is wrong because the bisector goes through the **middle** of the chord. Option "the mid-point of a radius" is true only for some radii. Option "a point outside the circle only" is wrong because the bisector goes through the inside of the circle.
""", "the centre of the circle", ["one end of the chord", "the mid-point of a radius", "a point outside the circle only"], hand=True)

q("easy", LO, "$O$ is a fixed point. What is the locus of all the points **in space** that are $4$ cm from $O$?",
  "a sphere of radius 4 cm", ["a circle of radius 4 cm", "a sphere of radius 8 cm", "a cylinder of radius 4 cm"], "B", r"""
On a flat surface, the points $4$ cm from $O$ form a circle. In space, they can be in any direction from $O$, so they form **a sphere of radius 4 cm**.

Option "a circle of radius 4 cm" is the locus on a flat surface only. Option "a sphere of radius 8 cm" uses $8$ cm, which is the diameter. Option "a cylinder of radius 4 cm" is the locus of points $4$ cm from a **line** in space.
""", "a sphere of radius 4 cm", ["a circle of radius 4 cm", "a sphere of radius 8 cm", "a cylinder of radius 4 cm"], hand=True)

four = [(4, 7, 12), (5, 6, 10), (6, 6, 6), (3, 8, 9)]
show = lambda t: ", ".join(f"${v}$ cm" for v in t)
q("easy", CO, "Which of these sets of lengths **cannot** be used to construct a triangle?",
  show(four[0]), [show(t) for t in four[1:]], "C", r"""
The two shorter sides together must be longer than the longest side.

$4 + 7 = 11$, which is less than $12$. The arcs would not meet, so there is no triangle.

- Option $5$ cm, $6$ cm, $10$ cm: $5 + 6 = 11 > 10$ ✓
- Option $6$ cm, $6$ cm, $6$ cm: $6 + 6 = 12 > 6$ ✓
- Option $3$ cm, $8$ cm, $9$ cm: $3 + 8 = 11 > 9$ ✓
""", next(show(t) for t in four if t[0] + t[1] <= t[2]), [show(t) for t in four[1:]])

q("easy", LO, r"$A$ and $B$ are fixed points on a flat surface. $P$ moves so that $\angle APB$ is always $90^\circ$. What is the locus of $P$?",
  "the circle with AB as diameter", ["the perpendicular bisector of AB", "the circle with centre A and radius AB", "a line parallel to AB"], "D", r"""
The angle in a semicircle is a right angle. So $P$ is on **the circle with AB as diameter** (but not at $A$ or $B$).

Option "the perpendicular bisector of AB" is the locus of points equidistant from $A$ and $B$. Option "the circle with centre A and radius AB" is the locus of points whose distance from $A$ is equal to $AB$. Option "a line parallel to AB" is part of the locus of points at a fixed distance from $AB$.
""", "the circle with AB as diameter", ["the perpendicular bisector of AB", "the circle with centre A and radius AB", "a line parallel to AB"], hand=True)

# ======================= MEDIUM =======================
q("medium", CO, "You want to construct the circle that touches all three sides of a triangle from the **inside**. Which lines must you construct to find its centre?",
  "the bisectors of the angles", ["the perpendicular bisectors of the sides", "the lines from each corner to the mid-point of the opposite side", "the perpendiculars from each corner to the opposite side"], "A", r"""
The centre must be the same distance from all three sides. The points equidistant from two sides are on the bisector of the angle between them. So construct **the bisectors of the angles**; two of them are enough.

Option "the perpendicular bisectors of the sides" gives the centre of the circle through the three **corners**. Option "the lines from each corner to the mid-point of the opposite side" gives the centre of gravity of the triangle. Option "the perpendiculars from each corner to the opposite side" gives the point where the three heights meet.
""", "the bisectors of the angles", ["the perpendicular bisectors of the sides", "the lines from each corner to the mid-point of the opposite side", "the perpendiculars from each corner to the opposite side"], hand=True)

on = {(round(x, 9), y) for y in (3, -3) for x in (sqrt(25 - y * y), -sqrt(25 - y * y))}
q("medium", LO, "$O$ is a point on a long straight line. How many points on the same flat surface are $5$ cm from $O$ **and** $3$ cm from the line?",
  "$4$", ["$2$", "$8$", "$1$"], "B", r"""
- The points $5$ cm from $O$ form a circle of radius $5$ cm.
- The points $3$ cm from the line form **two** lines parallel to it, one on each side.

$3 < 5$, so each of these lines cuts the circle at $2$ points: $2 \times 2 = 4$ points

Option $2$ counts only one side of the line. Option $8$ doubles the number once too often. Option $1$ takes the lines as just touching the circle on one side.
""", len(on), [2, 8, 1])

q("medium", CO, "$T$ is a point $10$ cm from the centre $O$ of a circle of radius $6$ cm. A tangent is constructed from $T$ to touch the circle at $P$. Find the length of $TP$.",
  "$8$ cm", ["$4$ cm", "$16$ cm", r"$2\sqrt{34}$ cm"], "C", r"""
The radius $OP$ meets the tangent at a right angle, so $OT$ is the hypotenuse of triangle $OPT$:

$TP = \sqrt{10^2 - 6^2} = \sqrt{64} = 8$ cm

(To construct it, draw the circle with $OT$ as diameter. It cuts the first circle at $P$.)

Option $4$ cm subtracts $6$ from $10$. Option $16$ cm adds them. Option $2\sqrt{34}$ cm takes $TP$ as the hypotenuse: $\sqrt{100 + 36}$.
""", round(dist((10, 0), (F(36, 10), F(48, 10))), 9), [4, 16, sqrt(136)])

q("medium", LO, "$A$ and $B$ are two points $10$ cm apart on a sheet of paper. How many points on the paper are $4$ cm from $A$ **and** $6$ cm from $B$?",
  "$1$", ["$0$", "$2$", "$4$"], "D", r"""
Draw a circle of radius $4$ cm with centre $A$, and a circle of radius $6$ cm with centre $B$.

$4 + 6 = 10$, which is exactly the distance $AB$. So the circles just touch, at **one** point on the line $AB$.

Option $0$ would be right if $A$ and $B$ were more than $10$ cm apart. Option $2$ would be right if they were a little less than $10$ cm apart. Option $4$ is not possible, because two circles can't cross at more than $2$ points.
""", cross((0, 0), 4, (10, 0), 6), [cross((0, 0), 4, (11, 0), 6), cross((0, 0), 4, (9, 0), 6), 4])

q("medium", CO, "$AB$ is $12$ cm long. $P$ is a point on the perpendicular bisector of $AB$, $8$ cm from $AB$. Find $PA + PB$.",
  "$20$ cm", ["$10$ cm", "$28$ cm", "$16$ cm"], "A", r"""
The bisector meets $AB$ at its mid-point $M$, so $AM = 6$ cm. In the right-angled triangle $AMP$:

$PA = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$ cm

$PB$ is equal to $PA$, so $PA + PB = 20$ cm

Option $10$ cm is only $PA$. Option $28$ cm adds $6 + 8$ and doubles the result. Option $16$ cm doubles the distance from $P$ to $AB$.
""", round(dist((0, 0), (6, 8)) + dist((12, 0), (6, 8)), 9), [10, 28, 16])

q("medium", LO, "A rail $8$ m long is fixed along the bottom of a very long straight wall. A dog is tied by a $5$ m rope to a ring that can slide from one end of the rail to the other. Find the area of ground that the dog can reach, in terms of $\\pi$.",
  r"$40 + \frac{25\pi}{2}$ m²", [r"$40 + 25\pi$ m²", "$40$ m²", r"$40 + 5\pi$ m²"], "B", r"""
The dog can go on only one side of the wall. The area is made of

- a rectangle along the rail: $8 \times 5 = 40$ m²
- a **quarter** of a circle of radius $5$ m at each end of the rail. Together they make half a circle: $\dfrac{1}{2} \times \pi \times 5^2 = \dfrac{25\pi}{2}$ m²

Total: $40 + \dfrac{25\pi}{2}$ m²

Option $40 + 25\pi$ m² uses half a circle at each end, but the wall is in the way. Option $40$ m² leaves out the two ends. Option $40 + 5\pi$ m² uses the length of the arcs instead of the area.
""", 8 * 5 + 2 * pi * 25 / 4, [40 + 25 * pi, 40, 40 + 5 * pi])

q("medium", CO, "A scale drawing uses $1$ cm to represent $20$ m. Two trees are $7.5$ cm apart on the drawing. What is the real distance between them?",
  "$150$ m", ["$15$ m", "$27.5$ m", "$1\\,500$ m"], "C", r"""
$7.5 \times 20 = 150$ m

Option $15$ m multiplies by $2$ instead of $20$. Option $27.5$ m adds $20$ instead of multiplying. Option $1\,500$ m multiplies by $200$.
""", F("7.5") * 20, [15, F("27.5"), 1500])

grid = [(x, y) for x in range(11) for y in range(11) if y == 10 - x]  # A(0,0) B(10,0) C(10,10) D(0,10): distance to AB is y, to BC is 10 - x
names = {"BD": all((x, y) in grid for x, y in ((10, 0), (5, 5), (0, 10))), "AC": all((x, y) in grid for x, y in ((0, 0), (5, 5), (10, 10)))}
q("medium", LO, "$ABCD$ is a square. What is the locus of points **inside** the square that are equidistant from the sides $AB$ and $BC$?",
  "the diagonal BD", ["the diagonal AC", "the side CD", "the perpendicular bisector of AB"], "D", r"""
$AB$ and $BC$ meet at $B$. The points equidistant from them are on the bisector of $\angle ABC$, and in a square this is **the diagonal BD**.

Option "the diagonal AC" is the bisector of the angles at $A$ and $C$. Its points are equidistant from $AB$ and $AD$. Option "the side CD" is always the same distance from $AB$, but not from $BC$. Option "the perpendicular bisector of AB" is the locus of points equidistant from the **points** $A$ and $B$.
""", "the diagonal " + next(k for k, v in names.items() if v), ["the diagonal AC", "the side CD", "the perpendicular bisector of AB"])

q("medium", CO, r"To copy $\angle ABC$ at a point $Q$ on a line $QP$, you draw an arc with centre $B$ that cuts $BA$ at $M$ and $BC$ at $N$. With the same radius and centre $Q$, you draw an arc that cuts $QP$ at $X$. Then you draw a second arc with centre $X$. What radius must it have?",
  "the length MN", ["the length BM", "half of the length MN", "any radius"], "A", r"""
The new triangle must be congruent to triangle $BMN$. Two of its sides are already equal to $BM$ and $BN$, so the third side must be equal to **the length MN**.

Option "the length BM" would always give an angle of $60^\circ$. Option "half of the length MN" makes the angle too small. Option "any radius" would give any angle, not a copy.
""", "the length MN", ["the length BM", "half of the length MN", "any radius"], hand=True)

q("medium", LO, "$A$ and $B$ are two towns on a flat map. Which region contains all the places that are **nearer** to $A$ than to $B$?",
  "the side of the perpendicular bisector of AB that contains A", ["the circle with centre A and radius AB", "the circle with AB as diameter", "the side of the line AB that is above A"], "B", r"""
Every point on the perpendicular bisector of $AB$ is equidistant from $A$ and $B$. So all the points nearer to $A$ are on **the side of the perpendicular bisector of AB that contains A**.

Option "the circle with centre A and radius AB" contains some places that are nearer to $B$. Option "the circle with AB as diameter" has one half nearer to $A$ and the other half nearer to $B$. Option "the side of the line AB that is above A" contains places near to both towns.
""", "the side of the perpendicular bisector of AB that contains A", ["the circle with centre A and radius AB", "the circle with AB as diameter", "the side of the line AB that is above A"], hand=True)

apex = (4, 4 * sqrt(3))
q("medium", CO, r"$AB$ is $8$ cm long. Angles of $60^\circ$ are constructed at $A$ and at $B$, on the same side of $AB$, and their arms meet at $C$. Find the perimeter of triangle $ABC$.",
  "$24$ cm", ["$16$ cm", "$64$ cm", "$32$ cm"], "C", r"""
The third angle is $180^\circ - 60^\circ - 60^\circ = 60^\circ$. All the angles are equal, so the triangle is equilateral:

$3 \times 8 = 24$ cm

Option $16$ cm counts only two sides. Option $64$ cm squares the side. Option $32$ cm is for a figure with four sides.
""", round(8 + dist((0, 0), apex) + dist((8, 0), apex), 9), [16, 64, 32])

# ======================= HARD =======================
q("hard", LO, "$A$ and $B$ are $10$ cm apart. $P$ is equidistant from $A$ and $B$, and it is $5$ cm from the line $AB$. How far is $P$ from $A$?",
  r"$5\sqrt{2}$ cm", ["$5$ cm", "$10$ cm", r"$5\sqrt{3}$ cm"], "D", r"""
$P$ is on the perpendicular bisector of $AB$, which meets $AB$ at its mid-point $M$.

$AM = 5$ cm and $MP = 5$ cm, with a right angle at $M$:

$PA = \sqrt{5^2 + 5^2} = \sqrt{50} = 5\sqrt{2}$ cm

Option $5$ cm is the distance of $P$ from the **line**. Option $10$ cm adds $AM$ and $MP$. Option $5\sqrt{3}$ cm takes $10$ cm as the hypotenuse: $\sqrt{100 - 25}$.
""", dist((0, 0), (5, 5)), [5, 10, sqrt(75)])

drop = 7 * F(1, 2)  # the distance from B to the arm of the 30 degree angle at A
q("hard", CO, r"You want to construct triangle $ABC$ with $AB = 7$ cm, $\angle BAC = 30^\circ$ and $BC = 4$ cm. How many **different** triangles can you construct?",
  "$2$", ["$1$", "$0$", "$4$"], "A", r"""
Draw $AB$, and construct the arm of the $30^\circ$ angle at $A$. $C$ is on this arm. Then draw an arc with centre $B$ and radius $4$ cm.

The shortest distance from $B$ to the arm is $7\sin 30^\circ = 3.5$ cm. The radius, $4$ cm, is **more** than $3.5$ cm but **less** than $AB$. So the arc cuts the arm at $2$ points, and there are $2$ different triangles.

Option $1$ would be right for a radius of exactly $3.5$ cm, or of $7$ cm or more. Option $0$ would be right for a radius of less than $3.5$ cm. Option $4$ is not possible, because an arc can't cut a straight line at more than $2$ points.
""", sum(x > 0 for x in {7 * sqrt(3) / 2 + s * sqrt(4**2 - drop**2) for s in (1, -1)}), [1, 0, 4])

# lines x = 0, y = 0 and 3x + 4y = 12: a point is equidistant from all three when |x| = |y| = |3x + 4y - 12| / 5
pts = set()
for s1 in (1, -1):
    for s2 in (1, -1):  # y = s1 x, and 3x + 4y - 12 = 5 s2 x
        k = 3 + 4 * s1 - 5 * s2
        if k: pts.add((F(12, k), s1 * F(12, k)))
q("hard", LO, "The three sides of a triangle are produced to form three long straight lines. How many points on the same flat surface are equidistant from all **three lines**?",
  "$4$", ["$1$", "$3$", "$6$"], "B", r"""
The points equidistant from two lines are on the two bisectors of the angles between them.

- **Inside** the triangle, the bisectors of the three angles meet at $1$ point.
- **Outside** the triangle, beyond each side, there is another point that is equidistant from the three lines. That gives $3$ more points.

Total: $1 + 3 = 4$ points

Option $1$ counts only the point inside the triangle. Option $3$ counts only the points outside it. Option $6$ is the number of angle bisectors, not the number of points.
""", len(pts), [1, 3, 6])

def corner(a, b, c):  # a triangle with angles a, b, c on a circle of radius 1, centre O
    p, q_ = (1.0, 0.0), (math.cos(math.radians(2 * a)), math.sin(math.radians(2 * a)))
    return round(degrees(acos(p[0] * q_[0] + p[1] * q_[1])), 6)
q("hard", CO, r"In triangle $ABC$, $\angle BAC = 50^\circ$ and all the angles are acute. The perpendicular bisectors of the three sides meet at $O$. Find $\angle BOC$.",
  r"$100^\circ$", [r"$50^\circ$", r"$130^\circ$", r"$115^\circ$"], "C", r"""
$O$ is equidistant from $A$, $B$ and $C$, so it is the centre of the circle through the three corners.

$\angle BOC$ is the angle at the centre, and $\angle BAC$ is the angle at the circumference on the same arc:

$\angle BOC = 2 \times 50^\circ = 100^\circ$

Option $50^\circ$ takes the two angles as equal. Option $130^\circ$ is $180^\circ - 50^\circ$. Option $115^\circ$ is for the bisectors of the **angles**: $90^\circ + 25^\circ$.
""", corner(50, 60, 70), [50, 130, 90 + 25])

mids = {round(hypot(x / 2, sqrt(100 - x * x) / 2), 9) for x in range(11)}; assert len(mids) == 1
q("hard", LO, "A ladder $10$ m long leans against a vertical wall. Its foot slides away from the wall along level ground until the ladder lies flat. As it slides, the **mid-point** of the ladder is always the same distance from the bottom of the wall. Find this distance.",
  "$5$ m", ["$10$ m", "$2.5$ m", r"$5\sqrt{2}$ m"], "D", r"""
The wall and the ground meet at a right angle, so the ladder is always the hypotenuse of a right-angled triangle.

The angle in a semicircle is a right angle. So the corner is always on the circle with the ladder as diameter, and the centre of this circle is the mid-point of the ladder. The distance is the radius: $10 \div 2 = 5$ m

So the locus of the mid-point is a quarter of a circle of radius $5$ m.

Option $10$ m is the length of the ladder. Option $2.5$ m halves it twice. Option $5\sqrt{2}$ m is the height of the top of the ladder when it makes an angle of $45^\circ$ with the ground.
""", mids.pop(), [10, F("2.5"), 5 * sqrt(2)])

q("hard", CO, "$AB$ is $14$ cm long. $P$ is constructed on $AB$ so that $AP : PB = 2 : 5$, and $M$ is the mid-point of $AB$. Find the length of $PM$.",
  "$3$ cm", ["$4$ cm", "$7$ cm", "$10$ cm"], "A", r"""
There are $2 + 5 = 7$ equal parts, and each is $14 \div 7 = 2$ cm.

- $AP = 2 \times 2 = 4$ cm
- $AM = 14 \div 2 = 7$ cm

$PM = 7 - 4 = 3$ cm

Option $4$ cm is $AP$. Option $7$ cm is $AM$. Option $10$ cm is $PB$.
""", next(7 - p for p in range(1, 14) if F(p, 14 - p) == F(2, 5)), [4, 7, 10])

line = lambda m, c: formula("y", lambda v: m * v["x"] + c)
found = [(m, c) for m in range(-5, 6) for c in range(-9, 10) if all((x - 1) ** 2 + (m * x + c) ** 2 == (x - 5) ** 2 + (m * x + c - 4) ** 2 for x in range(-5, 6))]
q("hard", LO, "$A$ is the point $(1, 0)$ and $B$ is the point $(5, 4)$. $P$ moves so that $PA = PB$. Find the equation of the locus of $P$.",
  "$y = 5 - x$", ["$y = x - 1$", "$y = 1 - x$", "$y = x + 5$"], "B", r"""
The locus is the perpendicular bisector of $AB$.

- Mid-point of $AB$: $\left(\dfrac{1 + 5}{2}, \dfrac{0 + 4}{2}\right) = (3, 2)$
- Gradient of $AB$: $\dfrac{4 - 0}{5 - 1} = 1$, so the gradient of the bisector is $-1$

$y - 2 = -1(x - 3)$, which gives $y = 5 - x$

Option $y = x - 1$ is the line $AB$ itself. Option $y = 1 - x$ is perpendicular to $AB$, but it goes through $A$ instead of the mid-point. Option $y = x + 5$ has the wrong sign for the gradient.
""", line(*found[0]) if len(found) == 1 else None, [line(1, -1), line(-1, 1), line(1, 5)])

paper.write(sys.argv[1])
