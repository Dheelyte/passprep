"""SS1 Constructions and locus questions (New General Mathematics SS1, Chapter 16).

Original questions that follow the chapter: bisecting lines and angles, special angles with ruler
and compasses, perpendiculars and parallels, constructing triangles, the four common loci, and
points where two loci meet. The app has no drawing tools, so questions ask about methods, lengths
that a correct drawing would give, and descriptions of loci.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks: see mcq.py. Lengths, angles and numbers of points are worked out with coordinates.
Questions about wording or method are marked hand=True.
Usage: python3 ss1-constructions-and-loci.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Plane Geometry")
q = paper.q
CON, LOC = "Construction", "Loci"
P7 = F(22, 7)
dist = math.dist

def circles(c1, r1, c2, r2):
    """Points where two circles meet."""
    d = dist(c1, c2)
    if d > r1 + r2 + 1e-12 or d < abs(r1 - r2) - 1e-12:
        return []
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(0, r1 * r1 - a * a))
    ux, uy = (c2[0] - c1[0]) / d, (c2[1] - c1[1]) / d
    m = (c1[0] + a * ux, c1[1] + a * uy)
    return [(m[0] - h * uy, m[1] + h * ux), (m[0] + h * uy, m[1] - h * ux)] if h > 1e-9 else [m]

def angle(a, v, b):
    t = math.atan2(a[1] - v[1], a[0] - v[0]) - math.atan2(b[1] - v[1], b[0] - v[0])
    t = abs(math.degrees(t)) % 360
    return min(t, 360 - t)

def words(diff, sub, stem, answer, distractors, letter, expl):
    """A question about wording or method: checked by hand."""
    q(diff, sub, stem, answer, distractors, letter, expl, answer, distractors, hand=True)

# ======================= EASY =======================
q("easy", CON, "You construct a right angle and bisect it. Then you bisect one of the two halves. What is the size of the smallest angle you now have?",
  r"$22.5^\circ$", [r"$45^\circ$", r"$30^\circ$", r"$11.25^\circ$"], "A", r"""
To **bisect** is to cut into two equal parts.

- First bisector: $90^\circ \div 2 = 45^\circ$
- Second bisector: $45^\circ \div 2 = 22.5^\circ$

Option $45^\circ$ is the angle after only one bisection. Option $30^\circ$ divides $90^\circ$ into three. Option $11.25^\circ$ bisects three times.
""", F(90, 4), [F(90, 2), F(90, 3), F(90, 8)])

ok = [r for r in (3, 4, 5, 6) if len(circles((0, 0), r, (10, 0), r)) == 2]
assert ok == [6]
q("easy", CON, "A line AB is 10 cm long. To construct its perpendicular bisector, you draw arcs of the same radius with centres A and B. Which of these radii will work?",
  "$6$ cm", ["$3$ cm", "$5$ cm", "$4$ cm"], "B", r"""
The arcs must cross at **two** points, one on each side of AB. This needs a radius of **more than half** of AB, that is, more than $5$ cm.

Only $6$ cm is more than $5$ cm.

Option $3$ cm and option $4$ cm are too short, so the arcs never meet. With option $5$ cm, the arcs only touch at the mid-point of AB, so there is no second point to join.
""", ok[0], [3, 5, 4])

C = circles((0, 0), 4, (4, 0), 4)[0]
q("easy", CON, "A point A is on a line. With centre A, an arc is drawn to cut the line at B. With centre B and the **same** radius, a second arc is drawn to cut the first arc at C. What is the size of angle CAB?",
  r"$60^\circ$", [r"$45^\circ$", r"$90^\circ$", r"$30^\circ$"], "C", r"""
The radius is the same each time, so $AB = AC = BC$. Triangle ABC is **equilateral**, and each of its angles is $60^\circ$.

This is the standard construction for $60^\circ$.

Option $45^\circ$ comes from bisecting a right angle. Option $90^\circ$ needs arcs from two points on the line, one on each side of A. Option $30^\circ$ comes from bisecting the $60^\circ$ angle afterwards.
""", angle(C, (0, 0), (4, 0)), [45, 90, 30])

words("easy", LOC, "A point P moves on a flat surface so that it is always 5 cm from a fixed point O. What is the locus of P?",
  "A circle with centre O and radius 5 cm", ["A circle with centre O and diameter 5 cm", "A straight line 5 cm from O", "A single point 5 cm from O"], "D", r"""
A locus is the set of **all** positions that fit the rule. All the points that are $5$ cm from O make a circle with centre O and radius $5$ cm.

Option "A circle with centre O and diameter 5 cm" would put P only $2.5$ cm from O. On option "A straight line 5 cm from O", only the nearest point is $5$ cm from O; the others are further away. Option "A single point 5 cm from O" is just one position of P, not all of them.
""")

words("easy", LOC, "X and Y are two fixed points on a flat surface. What is the locus of points that are the same distance from X as from Y?",
  "The perpendicular bisector of XY", ["The circle with diameter XY", "The line through X and Y", "A line parallel to XY"], "A", r"""
The mid-point of XY is equally far from X and Y. So is every point on the line through the mid-point at right angles to XY, the **perpendicular bisector** of XY.

On option "The circle with diameter XY", most points are closer to one end than to the other. Option "The line through X and Y" has only one point that fits, the mid-point. Option "A line parallel to XY" also has only one such point, the one opposite the mid-point.
""")

words("easy", LOC, "AB is a straight line that goes on for ever in both directions. What is the locus of points on the same flat surface that are 3 cm from AB?",
  "Two lines parallel to AB, each 3 cm from it", ["One line parallel to AB", "A circle of radius 3 cm", "The perpendicular bisector of AB"], "B", r"""
Points $3$ cm from the line can be on **either side** of it. On each side they make a line parallel to AB, so the locus is two parallel lines.

Option "One line parallel to AB" forgets the other side. Option "A circle of radius 3 cm" is the locus of points $3$ cm from a fixed **point**. Option "The perpendicular bisector of AB" is for points that are equidistant from two points.
""")

words("easy", LOC, "Two straight lines cross each other. What is the locus of points that are equidistant from the two lines?",
  "The two bisectors of the angles between the lines", ["A circle with its centre where the lines cross", "A line parallel to one of the lines", "Only the bisector of the acute angle"], "C", r"""
A point on the bisector of an angle is the same distance from both arms of the angle. Two crossing lines make two pairs of angles, so there are **two** bisectors, and they cross at right angles.

Points on option "A circle with its centre where the lines cross" are the same distance from the crossing point, not from the two lines. Points on option "A line parallel to one of the lines" stay the same distance from that line, but not from the other. Option "Only the bisector of the acute angle" leaves out the bisector of the obtuse angle.
""")

q("easy", CON, r"Which pair of angles can be put side by side to make an angle of $75^\circ$?",
  r"$60^\circ + 15^\circ$", [r"$60^\circ + 30^\circ$", r"$45^\circ + 15^\circ$", r"$90^\circ + 15^\circ$"], "D", r"""
$60^\circ + 15^\circ = 75^\circ$

Both can be made with ruler and compasses. Construct $60^\circ$, and get $15^\circ$ by bisecting $60^\circ$ twice.

Another way is to construct $90^\circ$ with $60^\circ$ inside it, and bisect the $30^\circ$ between them.

Option $60^\circ + 30^\circ$ makes $90^\circ$. Option $45^\circ + 15^\circ$ makes $60^\circ$. Option $90^\circ + 15^\circ$ makes $105^\circ$.
""", 75, [90, 60, 105])

# ======================= MEDIUM =======================
# a whole number of degrees can be constructed exactly when it is a multiple of 3
cannot = [a for a in (40, 75, 105, 135) if a % 3]
assert cannot == [40]
q("medium", CON, "Which of these angles **cannot** be constructed with ruler and compasses only?",
  r"$40^\circ$", [r"$75^\circ$", r"$105^\circ$", r"$135^\circ$"], "A", r"""
With ruler and compasses you can construct $60^\circ$ and $90^\circ$, bisect any angle, and add angles together:

- $75^\circ = 60^\circ + 15^\circ$
- $105^\circ = 90^\circ + 15^\circ$
- $135^\circ = 90^\circ + 45^\circ$

There is no way to get $40^\circ$ from these steps; you need a protractor.

Option $75^\circ$, option $105^\circ$ and option $135^\circ$ can all be constructed, as shown above.
""", 40, [75, 105, 135])

q("medium", CON, r"To construct an angle of $105^\circ$ at a point E on a line, you first construct a right angle at E. What angle must you add to the right angle?",
  r"$15^\circ$", [r"$45^\circ$", r"$30^\circ$", r"$75^\circ$"], "B", r"""
$105^\circ - 90^\circ = 15^\circ$

On the other side of the right angle there is another $90^\circ$. Construct $60^\circ$ in it, measured from the line. This leaves $30^\circ$ next to the perpendicular. Bisect it to get the $15^\circ$ you need.

Option $45^\circ$ would make $135^\circ$. Option $30^\circ$ would make $120^\circ$; it still has to be bisected. Option $75^\circ$ is the angle left on the other side, $180^\circ - 105^\circ$.
""", 105 - 90, [135 - 90, 90 - 60, 180 - 105])

A, B, C = (0, 6), (0, 0), (8, 0)
M = (4, 3)
assert dist(A, M) == dist(M, C)
q("medium", CON, r"Triangle ABC is constructed with AB = 6 cm, BC = 8 cm and $\angle ABC = 90^\circ$. M is the mid-point of AC. If the drawing is accurate, what is the length of BM?",
  "$5$ cm", ["$10$ cm", "$7$ cm", "$4$ cm"], "C", r"""
By Pythagoras, $AC = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$ cm, so $AM = MC = 5$ cm.

A right-angled triangle is half of a rectangle. The diagonals of a rectangle are equal and cut each other in half, so M is the same distance from A, B and C:

$BM = 5$ cm

Option $10$ cm is the length of AC. Option $7$ cm is the average of AB and BC. Option $4$ cm is half of BC.
""", dist(B, M), [dist(A, C), F(6 + 8, 2), F(8, 2)])

words("medium", CON, "M is a point outside a line AB. You want to construct the perpendicular from M to AB. What should you do first?",
  "With centre M, draw an arc that cuts AB at two points", ["With centre A, draw an arc that passes through M", "Bisect AB", "Join M to the mid-point of AB"], "D", r"""
1. With centre M, draw an arc that cuts AB at two points, P and Q. Now $MP = MQ$.
2. With centres P and Q and equal radii, draw two arcs that cross at R.
3. Join MR. This line is perpendicular to AB.

It works because M and R are both equidistant from P and Q, so MR is the perpendicular bisector of PQ.

Option "With centre A, draw an arc that passes through M" does not give two points on AB that are equally far from M. Option "Bisect AB" gives a perpendicular through the mid-point of AB, which usually misses M. Option "Join M to the mid-point of AB" usually gives a line that is not perpendicular to AB.
""")

P, Q_ = circles((0, 0), 13, (10, 0), 13)
q("medium", CON, "A and B are 10 cm apart. Arcs of radius 13 cm with centres A and B cross at P and Q. What is the length of PQ?",
  "$24$ cm", ["$12$ cm", "$26$ cm", r"$2\sqrt{69}$ cm"], "A", r"""
PQ is the perpendicular bisector of AB. Let it cross AB at M, so $AM = 5$ cm.

Triangle AMP is right-angled at M, with $AP = 13$ cm:

$PM = \sqrt{13^2 - 5^2} = \sqrt{144} = 12$ cm

Q is the same distance on the other side, so $PQ = 2 \times 12 = 24$ cm.

Option $12$ cm is PM only. Option $26$ cm is $AP + AQ$, two radii. Option $2\sqrt{69}$ cm uses the whole of AB instead of half: $2\sqrt{13^2 - 10^2}$.
""", dist(P, Q_), [12, 26, 2 * math.sqrt(69)])

words("medium", LOC, "A wheel of radius 20 cm rolls along a straight, level road. What is the locus of the centre of the wheel?",
  "A straight line 20 cm above the road", ["A circle of radius 20 cm", "A straight line 40 cm above the road", "A curve that goes up and down"], "B", r"""
While the wheel rolls, its centre is always one radius ($20$ cm) above the road. So the centre moves along a straight line parallel to the road and $20$ cm above it.

Option "A circle of radius 20 cm" is the shape of the wheel itself. Option "A straight line 40 cm above the road" is the path of the highest point, one **diameter** above the road. Option "A curve that goes up and down" is like the path of a point on the **rim**.
""")

pts = circles((0, 0), 6, (9, 0), 5)
q("medium", LOC, "A and B are two points 9 cm apart on a sheet of paper. How many points on the paper are 6 cm from A **and** 5 cm from B?",
  "$2$", ["$1$", "$0$", "$4$"], "C", r"""
- Points $6$ cm from A are on a circle with centre A and radius $6$ cm.
- Points $5$ cm from B are on a circle with centre B and radius $5$ cm.

$6 + 5 = 11$ cm is more than $9$ cm, so the circles overlap. They cross at **two** points, one on each side of AB.

Option $1$ would be right if the circles just touched, that is, if AB were $11$ cm. Option $0$ would be right if AB were more than $11$ cm. Option $4$ is not possible, because two circles cross at two points at most.
""", len(pts), [len(circles((0, 0), 6, (11, 0), 5)), len(circles((0, 0), 6, (12, 0), 5)), 4])

q("medium", LOC, r"A door handle is 84 cm from the hinges. The door opens through $90^\circ$. How far does the handle move? (Take $\pi = \frac{22}{7}$.)",
  "$132$ cm", ["$264$ cm", "$528$ cm", "$84$ cm"], "D", r"""
The handle stays $84$ cm from the line of the hinges, so its locus is an **arc** of a circle of radius $84$ cm. The angle is $90^\circ$, a quarter of a turn.

Length $= \dfrac{90}{360} \times 2 \times \dfrac{22}{7} \times 84 = \dfrac{1}{4} \times 528 = 132$ cm

Option $264$ cm is for a door that opens through $180^\circ$. Option $528$ cm is the full circle. Option $84$ cm is the radius of the arc.
""", F(1, 4) * 2 * P7 * 84, [F(1, 2) * 2 * P7 * 84, 2 * P7 * 84, 84])

q("medium", LOC, "A and B are fixed points 8 cm apart. P moves so that the area of triangle APB is always 20 cm². The locus of P is two lines parallel to AB. How far is each line from AB?",
  "$5$ cm", ["$2.5$ cm", "$10$ cm", "$12$ cm"], "A", r"""
The base AB is fixed, so for the area to stay the same, the **height** must stay the same:

$\frac{1}{2} \times 8 \times h = 20$

$4h = 20$, so $h = 5$ cm

P is always $5$ cm from the line AB, on one side or the other.

Option $2.5$ cm forgets the $\frac{1}{2}$: $20 \div 8$. Option $10$ cm is the distance between the two lines. Option $12$ cm subtracts $8$ from $20$.
""", F(2 * 20, 8), [F(20, 8), 2 * F(2 * 20, 8), 20 - 8])

words("medium", CON, "P and R are points on a line AB, and N is a point outside the line. An arc with centre N and radius PR meets an arc with centre R and radius PN at E, so that NE is parallel to AB. What kind of quadrilateral is PREN **always**?",
  "Parallelogram", ["Rhombus", "Rectangle", "Kite"], "B", r"""
From the two arcs:

- $NE = PR$ (radius of the first arc)
- $RE = PN$ (radius of the second arc)

Both pairs of opposite sides are equal, so PREN is a **parallelogram**. That is why NE is parallel to PR, and so to AB.

Option "Rhombus" would also need $PN = PR$. Option "Rectangle" would also need a right angle at P. Option "Kite" needs **adjacent** sides to be equal, not opposite sides.
""")

B, C = 70, 60
b1, c1 = math.radians(B / 2), math.radians(C / 2)
x = math.tan(c1) / (math.tan(b1) + math.tan(c1))      # bisectors from (0,0) and (1,0)
I = (x, x * math.tan(b1))
q("medium", CON, r"In triangle ABC, $\angle ABC = 70^\circ$ and $\angle ACB = 60^\circ$. The bisectors of these two angles are constructed, and they meet at I. Find $\angle BIC$.",
  r"$115^\circ$", [r"$65^\circ$", r"$130^\circ$", r"$50^\circ$"], "C", r"""
The bisectors cut the angles in half:

- $\angle IBC = 70^\circ \div 2 = 35^\circ$
- $\angle ICB = 60^\circ \div 2 = 30^\circ$

In triangle BIC: $\angle BIC = 180^\circ - (35^\circ + 30^\circ) = 115^\circ$

Option $65^\circ$ is $35^\circ + 30^\circ$, not yet taken from $180^\circ$. Option $130^\circ$ adds the two whole angles at B and C. Option $50^\circ$ is $\angle BAC$, found from the whole angles.
""", angle((0, 0), I, (1, 0)), [35 + 30, B + C, 180 - B - C])

# ======================= HARD =======================
q("hard", LOC, r"A goat is tied by a 7 m rope to the outside corner of a rectangular shed that is 10 m long and 8 m wide. The goat cannot go into the shed. What area of grass can it reach? (Take $\pi = \frac{22}{7}$.)",
  "$115.5$ m²", ["$154$ m²", "$38.5$ m²", "$33$ m²"], "D", r"""
The goat can reach every point within $7$ m of the corner, except the part inside the shed.

The shed takes up $90^\circ$ at its corner, so the goat has $360^\circ - 90^\circ = 270^\circ$, which is $\frac{3}{4}$ of a circle. The rope is shorter than both walls, so it does not bend round another corner.

Area $= \dfrac{3}{4} \times \dfrac{22}{7} \times 7^2 = \dfrac{3}{4} \times 154 = 115.5$ m²

Option $154$ m² is the full circle, which includes part of the shed. Option $38.5$ m² is the quarter circle **inside** the shed. Option $33$ is the length of the curved edge in metres, $\frac{3}{4} \times 2\pi r$.
""", F(3, 4) * P7 * 49, [P7 * 49, F(1, 4) * P7 * 49, F(3, 4) * 2 * P7 * 7])

half = math.sqrt(13 ** 2 - 5 ** 2)
q("hard", LOC, "O is a point on a straight line AB. Two points on the **same side** of AB are each 5 cm from the line and 13 cm from O. How far apart are the two points?",
  "$24$ cm", ["$12$ cm", "$26$ cm", "$16$ cm"], "A", r"""
The points are where two loci meet:

- a line parallel to AB and $5$ cm from it
- a circle with centre O and radius $13$ cm

Let N be the point on the parallel line directly opposite O, so $ON = 5$ cm. For each point P, triangle ONP is right-angled at N:

$NP = \sqrt{13^2 - 5^2} = \sqrt{144} = 12$ cm

There is one point on each side of N, so they are $2 \times 12 = 24$ cm apart.

Option $12$ cm is the distance from N to one of the points. Option $26$ cm is the diameter of the circle; the circle is that wide at AB, but not $5$ cm away from it. Option $16$ cm is $2 \times (13 - 5)$.
""", 2 * half, [half, 26, 2 * (13 - 5)])

def on_bisectors(acute, r):
    """Points at distance r from O that are equidistant from two lines through O."""
    found = 0
    a = math.radians(acute)
    f = lambda t: abs(math.sin(t)) - abs(math.sin(t - a))   # distance from line 1 minus distance from line 2
    n = 3600
    for i in range(n):
        t0, t1 = 2 * math.pi * (i + .37) / n, 2 * math.pi * (i + 1.37) / n
        found += f(t0) * f(t1) < 0
    return found
assert {on_bisectors(a, 5) for a in (25, 50, 77, 90)} == {4}
q("hard", LOC, "Two straight lines cross at O. How many points are equidistant from the two lines **and** 5 cm from O?",
  "$4$", ["$2$", "$1$", "$8$"], "B", r"""
- Points equidistant from the two lines are on the **two** bisectors of the angles between the lines. Both bisectors pass through O.
- Points $5$ cm from O are on a circle with centre O and radius $5$ cm.

Each bisector goes through the centre of the circle, so it cuts the circle at $2$ points. Altogether there are $2 \times 2 = 4$ points.

Option $2$ uses only one of the bisectors. Option $1$ uses only one half of one bisector. Option $8$ counts each point twice.
""", on_bisectors(50, 5), [2, 1, 8])

A, B, C = (0, 9), (0, 0), (12, 0)
cc = (6, 4.5)
assert dist(cc, A) == dist(cc, B) == dist(cc, C)
q("hard", LOC, "The sides of a triangle ABC are 9 cm, 12 cm and 15 cm. A point P is equidistant from A, B and C. How far is P from A?",
  "$7.5$ cm", ["$3$ cm", "$5$ cm", "$15$ cm"], "C", r"""
$9^2 + 12^2 = 81 + 144 = 225 = 15^2$, so the triangle is **right-angled**, and the $15$ cm side is the hypotenuse.

P is where the perpendicular bisectors of the sides meet. In a right-angled triangle, this is the **mid-point of the hypotenuse**.

So $PA = 15 \div 2 = 7.5$ cm

**Check:** a circle with centre P and radius $7.5$ cm passes through all three corners, because the angle in a semicircle is $90^\circ$ ✓

Option $3$ cm is the distance from the three **sides** to the point where the angle bisectors meet. Option $5$ cm takes one-third of the hypotenuse. Option $15$ cm is the diameter of the circle, not its radius.
""", dist(cc, A), [F(9 + 12 - 15, 2), F(15, 3), 15])

pt = lambda d: (6 * math.cos(math.radians(d)), 6 * math.sin(math.radians(d)))
q("hard", CON, "A circle of radius 6 cm is drawn. With the compasses still set at 6 cm, six points are marked round the circle, each 6 cm from the next. **Every second** point is joined to make a triangle. How long is each side of the triangle?",
  r"$6\sqrt{3}$ cm", ["$6$ cm", "$12$ cm", r"$6\sqrt{2}$ cm"], "D", r"""
Each step of $6$ cm makes an equilateral triangle with the centre O, so it turns through $60^\circ$ at O. Every second point is $120^\circ$ further round.

Let PQ be a side of the triangle. In triangle OPQ, $OP = OQ = 6$ cm and $\angle POQ = 120^\circ$. The perpendicular from O bisects the angle and the side:

$\frac{1}{2}PQ = 6 \sin 60^\circ = 3\sqrt{3}$, so $PQ = 6\sqrt{3}$ cm

Option $6$ cm is the side of the **hexagon** you get by joining all six points. Option $12$ cm is the diameter, the distance between opposite points. Option $6\sqrt{2}$ cm is the side of a square drawn in the circle.
""", dist(pt(0), pt(120)), [dist(pt(0), pt(60)), dist(pt(0), pt(180)), dist(pt(0), pt(90))])

rr = F(7, 2)
q("hard", LOC, r"A coin of radius 3.5 cm rolls all the way round the **outside** of a square of side 10 cm, always touching the square. How long is the path of the centre of the coin? (Take $\pi = \frac{22}{7}$.)",
  "$62$ cm", ["$40$ cm", "$51$ cm", "$68$ cm"], "A", r"""
The centre of the coin is always $3.5$ cm from the square.

- Along each side, the centre moves in a straight line $10$ cm long. The four sides give $4 \times 10 = 40$ cm.
- At each corner, the centre turns through a **quarter circle** of radius $3.5$ cm. The four corners make one full circle: $2 \times \dfrac{22}{7} \times 3.5 = 22$ cm.

Total $= 40 + 22 = 62$ cm

Option $40$ cm leaves out the corners. Option $51$ cm uses $\pi r$ instead of $2\pi r$ for the corners. Option $68$ cm is the perimeter of a square of side $17$ cm, which has sharp corners instead of curved ones.
""", 40 + 2 * P7 * rr, [40, 40 + P7 * rr, 4 * (10 + 2 * rr)])

two = circles((0, 0), 10, (16, 0), 10)
q("hard", LOC, "A and B are 16 cm apart. Two points are equidistant from A and B, and each is 10 cm from A. How far apart are the two points?",
  "$12$ cm", ["$6$ cm", "$20$ cm", "$4$ cm"], "B", r"""
Points equidistant from A and B are on the perpendicular bisector of AB. Let it cross AB at M, so $AM = 8$ cm.

Each point P is also on the circle with centre A and radius $10$ cm. Triangle AMP is right-angled at M:

$MP = \sqrt{10^2 - 8^2} = \sqrt{36} = 6$ cm

The points are on opposite sides of AB, so they are $6 + 6 = 12$ cm apart.

Option $6$ cm is the distance from AB to one of the points. Option $20$ cm is the diameter of the circle. Option $4$ cm is $2 \times (10 - 8)$; use Pythagoras instead of subtracting the lengths.
""", dist(*two), [6, 20, 2 * (10 - 8)])

paper.write(sys.argv[1])
