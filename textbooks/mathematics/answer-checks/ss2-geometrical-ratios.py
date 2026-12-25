r"""SS2 Geometrical ratios questions (New General Mathematics SS2, Chapter 6).

Original questions that follow the chapter: equal intercepts, dividing a line in a given ratio,
a line parallel to one side of a triangle, the mid-point theorem, the angle bisector theorem and
similar triangles. Filed under Triangles and polygons, the closest syllabus subtopic.
Figures are described in words, because the app shows no diagrams.
None copy the book's examples or exercises, and none repeat the SS1 questions.

Checks: see mcq.py. Harder figures are also built with coordinates and measured.
Usage: python3 ss2-geometrical-ratios.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Ratio

paper = Paper("Mathematics", "Plane Geometry")
def q(diff, *rest, **kw): paper.q(diff, "Triangles and polygons", *rest, **kw)

def tri(a, b, c):
    """A triangle ABC with BC = a, CA = b, AB = c: B at the origin, C on the x-axis."""
    x = (a * a + c * c - b * b) / (2 * a)
    return (x, math.sqrt(c * c - x * x)), (0.0, 0.0), (float(a), 0.0)

def ang(p, v, r):
    d = math.atan2(p[1] - v[1], p[0] - v[0]) - math.atan2(r[1] - v[1], r[0] - v[0])
    return abs((d + math.pi) % (2 * math.pi) - math.pi)

# ======================= EASY =======================
q("easy", r"Three parallel lines cut one straight line at $A$, $B$ and $C$, and another straight line at $X$, $Y$ and $Z$. If $AB = BC$ and $XY = 4.6$ cm, find $XZ$.",
  "$9.2$ cm", ["$4.6$ cm", "$2.3$ cm", "$13.8$ cm"], "A", r"""
**Equal intercept theorem:** if parallel lines cut off equal lengths on one line, they cut off equal lengths on any other line.

$AB = BC$, so $YZ = XY = 4.6$ cm.

$XZ = 4.6 + 4.6 = 9.2$ cm

Option $4.6$ cm is $YZ$ only. Option $2.3$ cm halves $XY$ instead of doubling it. Option $13.8$ cm is $3 \times 4.6$; there are three lines but only two spaces between them.
""", 2 * F("4.6"), [F("4.6"), F("4.6") / 2, 3 * F("4.6")])

q("easy", r"In triangle $ABC$, $M$ is the mid-point of $AB$ and $N$ is the mid-point of $AC$. If $BC = 17$ cm, find $MN$.",
  "$8.5$ cm", ["$34$ cm", "$17$ cm", "$4.25$ cm"], "B", r"""
**Mid-point theorem:** the line joining the mid-points of two sides of a triangle is parallel to the third side and is **half** as long.

$MN = 17 \div 2 = 8.5$ cm

Option $34$ cm doubles $BC$ instead of halving it. Option $17$ cm takes $MN$ as equal to $BC$; it is parallel to $BC$, not equal to it. Option $4.25$ cm halves twice.
""", F(17, 2), [34, 17, F(17, 4)])

q("easy", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. $AD = 4$ cm, $DB = 6$ cm and $AE = 5$ cm. Find $EC$.",
  "$7.5$ cm", [r"$\frac{10}{3}$ cm", "$7$ cm", "$12.5$ cm"], "C", r"""
A line parallel to one side of a triangle divides the other two sides in the same ratio:

$\dfrac{EC}{AE} = \dfrac{DB}{AD}$

$EC = \dfrac{5 \times 6}{4} = 7.5$ cm

Option $\frac{10}{3}$ cm uses the ratio upside down, $\frac{5 \times 4}{6}$. Option $7$ cm adds $2$, because $DB$ is $2$ cm longer than $AD$; use ratios, not differences. Option $12.5$ cm is the whole of $AC$.
""", F(5 * 6, 4), [F(5 * 4, 6), 5 + 2, 5 + F(5 * 6, 4)])

q("easy", r"Triangle $ABC$ is similar to triangle $PQR$, with the letters in the correct order. $AB = 6$ cm, $BC = 8$ cm and $PQ = 9$ cm. Find $QR$.",
  "$12$ cm", ["$11$ cm", r"$\frac{16}{3}$ cm", "$6.75$ cm"], "D", r"""
Corresponding sides of similar triangles are in the same ratio. $AB$ corresponds to $PQ$, and $BC$ corresponds to $QR$:

$\dfrac{QR}{BC} = \dfrac{PQ}{AB} = \dfrac{9}{6}$

$QR = \dfrac{8 \times 9}{6} = 12$ cm

Option $11$ cm adds $3$ to $8$; similar triangles have equal ratios, not equal differences. Option $\frac{16}{3}$ cm uses the ratio upside down, $\frac{8 \times 6}{9}$. Option $6.75$ cm matches the wrong sides, $\frac{6 \times 9}{8}$.
""", F(8 * 9, 6), [8 + 3, F(8 * 6, 9), F(6 * 9, 8)])

A, B, C = tri(9, 15, 12)
D = (9 * 12 / 27, 0)
assert abs(ang(B, A, D) - ang(D, A, C)) < 1e-9
q("easy", r"In triangle $ABC$, $AB = 12$ cm and $AC = 15$ cm. The bisector of $\angle BAC$ meets $BC$ at $D$. Find the ratio $BD : DC$.",
  "$4 : 5$", ["$5 : 4$", "$1 : 1$", "$4 : 9$"], "A", r"""
The bisector of an angle of a triangle divides the opposite side in the ratio of the two sides that contain the angle:

$BD : DC = AB : AC = 12 : 15 = 4 : 5$

Option $5 : 4$ is $DC : BD$, the wrong way round. Option $1 : 1$ takes $D$ as the mid-point of $BC$, which is true only when $AB = AC$. Option $4 : 9$ is $BD : BC$.
""", Ratio(12, 15), [Ratio(15, 12), Ratio(1, 1), Ratio(4, 9)])

a6, d6 = "Two angles of one are equal to two angles of the other", ["They have the same area", "They both have a right angle", "They have the same perimeter"]
q("easy", "Which fact is enough to show that two triangles are **similar**?",
  a6, d6, "B", r"""
Triangles are similar when their angles are equal. If two pairs of angles are equal, the third pair must be equal too, because the angles of a triangle add up to $180^\circ$.

Option "They have the same area": triangles of very different shapes can have the same area. Option "They both have a right angle": one pair of equal angles is not enough; the other angles can differ. Option "They have the same perimeter": this says nothing about the angles.
""", a6, d6, hand=True)

q("easy", "A line $15$ cm long is divided into two parts in the ratio $2 : 3$. Find the length of the **longer** part.",
  "$9$ cm", ["$6$ cm", "$3$ cm", "$10$ cm"], "C", r"""
There are $2 + 3 = 5$ equal parts, so each part is $15 \div 5 = 3$ cm.

Longer part $= 3 \times 3 = 9$ cm

Option $6$ cm is the shorter part. Option $3$ cm is one of the five equal parts. Option $10$ cm is $\frac{2}{3}$ of $15$; the fractions of the whole line are $\frac{2}{5}$ and $\frac{3}{5}$.
""", 15 * F(3, 5), [15 * F(2, 5), F(15, 5), 15 * F(2, 3)])

q("easy", r"To divide a line $PQ$ in the ratio $5 : 2$ by construction, you draw another line through $P$ and mark equal lengths along it with compasses. How many equal lengths should you mark?",
  "$7$", ["$5$", "$3$", "$10$"], "D", r"""
The ratio $5 : 2$ means $5 + 2 = 7$ equal parts altogether, so mark $7$ equal lengths.

Then join the seventh mark to $Q$, and draw a parallel line through the fifth mark. It cuts $PQ$ in the ratio $5 : 2$.

Option $5$ counts only the first part. Option $3$ subtracts the two numbers. Option $10$ multiplies them.
""", 5 + 2, [5, 5 - 2, 5 * 2])

# ======================= MEDIUM =======================
q("medium", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. $AD = 6$ cm, $AB = 15$ cm and $BC = 20$ cm. Find $DE$.",
  "$8$ cm", [r"$\frac{40}{3}$ cm", "$12$ cm", "$50$ cm"], "A", r"""
$DE$ is parallel to $BC$, so triangles $ADE$ and $ABC$ are similar:

$\dfrac{DE}{BC} = \dfrac{AD}{AB}$

$DE = \dfrac{20 \times 6}{15} = 8$ cm

Option $\frac{40}{3}$ cm uses $\frac{AD}{DB} = \frac{6}{9}$, but $DB$ is not a side of either triangle. Option $12$ cm uses $\frac{DB}{AB} = \frac{9}{15}$. Option $50$ cm uses the ratio upside down; $DE$ must be shorter than $BC$.
""", F(20 * 6, 15), [F(20 * 6, 9), F(20 * 9, 15), F(20 * 15, 6)])

q("medium", "A stick $1.5$ m high has a shadow $2$ m long. At the same time, a tree has a shadow $16$ m long. How tall is the tree?",
  "$12$ m", [r"$\frac{64}{3}$ m", "$15.5$ m", "$24$ m"], "B", r"""
The sun's rays are parallel, so the stick and its shadow make a triangle similar to the one made by the tree and its shadow:

$\dfrac{\text{height of tree}}{1.5} = \dfrac{16}{2} = 8$

Height of tree $= 1.5 \times 8 = 12$ m

Option $\frac{64}{3}$ m uses the ratio upside down, $\frac{16 \times 2}{1.5}$. Option $15.5$ m takes $0.5$ m off the shadow; use ratios, not differences. Option $24$ m is $16 \times 1.5$, which forgets to divide by $2$.
""", 16 * F("1.5") / 2, [16 * 2 / F("1.5"), 16 - F("0.5"), 16 * F("1.5")])

P, Q_, R = tri(10, 6, 9)
S = (6.0, 0.0)
assert abs(ang(Q_, P, S) - ang(S, P, R)) < 1e-9
q("medium", r"In triangle $PQR$, $PQ = 9$ cm, $PR = 6$ cm and $QR = 10$ cm. The bisector of $\angle QPR$ meets $QR$ at $S$. Find $QS$.",
  "$6$ cm", ["$4$ cm", "$5$ cm", r"$\frac{20}{3}$ cm"], "C", r"""
$QS : SR = PQ : PR = 9 : 6 = 3 : 2$

There are $3 + 2 = 5$ parts in $QR$:

$QS = \dfrac{3}{5} \times 10 = 6$ cm

Option $4$ cm is $SR$. Option $5$ cm takes $S$ as the mid-point of $QR$. Option $\frac{20}{3}$ cm is $\frac{6}{9}$ of $10$, which uses the ratio of the sides as a fraction of the whole.
""", 10 * F(9, 15), [10 * F(6, 15), 5, 10 * F(6, 9)])

q("medium", r"In the trapezium $ABCD$, $AB$ is parallel to $DC$, and the diagonals $AC$ and $BD$ meet at $X$. $AB = 8$ cm, $DC = 12$ cm and $AX = 6$ cm. Find $XC$.",
  "$9$ cm", ["$4$ cm", "$10$ cm", "$15$ cm"], "D", r"""
$AB$ is parallel to $DC$, so alternate angles are equal and triangles $ABX$ and $CDX$ are similar:

$\dfrac{XC}{AX} = \dfrac{DC}{AB} = \dfrac{12}{8}$

$XC = \dfrac{6 \times 12}{8} = 9$ cm

Option $4$ cm uses the ratio upside down, $\frac{6 \times 8}{12}$. Option $10$ cm adds $4$, because $DC$ is $4$ cm longer than $AB$. Option $15$ cm is the whole diagonal $AC$.
""", F(6 * 12, 8), [F(6 * 8, 12), 6 + 4, 6 + F(6 * 12, 8)])

q("medium", "Two similar triangles have corresponding sides in the ratio $3 : 5$. The area of the smaller triangle is $27$ cm². Find the area of the larger triangle.",
  "$75$ cm²", ["$45$ cm²", "$125$ cm²", "$9.72$ cm²"], "A", r"""
The areas of similar shapes are in the ratio of the **squares** of corresponding sides:

$3^2 : 5^2 = 9 : 25$

Larger area $= 27 \times \dfrac{25}{9} = 75$ cm²

Option $45$ cm² uses $3 : 5$ without squaring. Option $125$ cm² uses the cubes, $27 : 125$, which is for volumes. Option $9.72$ cm² uses the ratio upside down, $27 \times \frac{9}{25}$.
""", 27 * F(25, 9), [27 * F(5, 3), 27 * F(125, 27), 27 * F(9, 25)])

q("medium", "The sides of a triangle are $10$ cm, $14$ cm and $18$ cm. The mid-points of the three sides are joined to make a smaller triangle. Find the **perimeter** of the smaller triangle.",
  "$21$ cm", ["$42$ cm", "$10.5$ cm", "$14$ cm"], "B", r"""
By the mid-point theorem, each side of the smaller triangle is half of a side of the big one:

$5$ cm, $7$ cm and $9$ cm

Perimeter $= 5 + 7 + 9 = 21$ cm

Option $42$ cm is the perimeter of the big triangle. Option $10.5$ cm is a quarter of $42$ cm; the **area** is divided by $4$, but lengths are only halved. Option $14$ cm is a third of $42$ cm.
""", F(10 + 14 + 18, 2), [42, F(42, 4), F(42, 3)])

q("medium", r"In triangle $ABC$, $\angle ABC = 90^\circ$. $D$ is the point on $AC$ such that $BD$ is at right angles to $AC$. If $AD = 4$ cm and $DC = 9$ cm, find $BD$.",
  "$6$ cm", ["$6.5$ cm", "$36$ cm", "$13$ cm"], "C", r"""
Triangles $ADB$ and $BDC$ are similar: each has a right angle at $D$, and $\angle BAD = \angle CBD$ (both are $90^\circ - \angle ABD$).

$\dfrac{BD}{AD} = \dfrac{DC}{BD}$

$BD^2 = AD \times DC = 4 \times 9 = 36$

$BD = 6$ cm

Option $6.5$ cm is the average of $4$ and $9$. Option $36$ cm is $BD^2$; take the square root. Option $13$ cm is $AC$.
""", math.isqrt(4 * 9), [F(4 + 9, 2), 4 * 9, 4 + 9])

q("medium", r"Three parallel lines cut one straight line into two parts whose lengths are in the ratio $3 : 5$. They cut another straight line into two parts with a total length of $24$ cm. Find the longer part of the second line.",
  "$15$ cm", ["$9$ cm", "$14.4$ cm", "$40$ cm"], "D", r"""
Parallel lines divide every line that crosses them in the same ratio, so the second line is also divided in the ratio $3 : 5$.

There are $8$ parts, so each part is $24 \div 8 = 3$ cm.

Longer part $= 5 \times 3 = 15$ cm

Option $9$ cm is the shorter part. Option $14.4$ cm is $\frac{3}{5}$ of $24$, but the ratio $3 : 5$ makes $8$ parts, not $5$. Option $40$ cm takes $24$ cm as the shorter part.
""", 24 * F(5, 8), [24 * F(3, 8), 24 * F(3, 5), 24 * F(5, 3)])

q("medium", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, and $\angle ADE = \angle ACB$. $AD = 4$ cm, $AE = 5$ cm and $AC = 8$ cm. Find $AB$.",
  "$10$ cm", ["$6.4$ cm", "$9$ cm", "$2.5$ cm"], "A", r"""
Triangles $ADE$ and $ACB$ share the angle at $A$, and $\angle ADE = \angle ACB$. So they are similar, with $D$ matching $C$ and $E$ matching $B$:

$\dfrac{AD}{AC} = \dfrac{AE}{AB}$

$\dfrac{4}{8} = \dfrac{5}{AB}$, so $AB = 10$ cm

Option $6.4$ cm matches $D$ with $B$, as if $DE$ were parallel to $BC$: $\frac{4 \times 8}{5}$. Option $9$ cm uses differences, $5 + 4$. Option $2.5$ cm uses the ratio upside down, $\frac{5 \times 4}{8}$.
""", F(5 * 8, 4), [F(4 * 8, 5), 5 + 4, F(5 * 4, 8)])

a18, d18 = r"$\frac{AD}{AB} = \frac{DE}{BC}$", [r"$\frac{AD}{DB} = \frac{DE}{BC}$", r"$\frac{AD}{AB} = \frac{BC}{DE}$", r"$\frac{AD}{AE} = \frac{DB}{AC}$"]
for t in (0.3, 0.45, 0.8):                      # DE = t * BC when AD = t * AB
    AD, DB, DE, AE = t * 7, (1 - t) * 7, t * 9, t * 8    # AB = 7, BC = 9, AC = 8
    truth = [abs(x - y) < 1e-9 for x, y in ((AD / 7, DE / 9), (AD / DB, DE / 9), (AD / 7, 9 / DE), (AD / AE, DB / 8))]
    assert truth == [True, False, False, False]
q("medium", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. Which statement is always true?",
  a18, d18, "B", r"""
Triangles $ADE$ and $ABC$ are similar, so their corresponding sides are in the same ratio:

$\dfrac{AD}{AB} = \dfrac{AE}{AC} = \dfrac{DE}{BC}$

Option $\frac{AD}{DB} = \frac{DE}{BC}$ uses $DB$, which is only part of a side. Option $\frac{AD}{AB} = \frac{BC}{DE}$ has the second fraction upside down. Option $\frac{AD}{AE} = \frac{DB}{AC}$ mixes a part, $DB$, with a whole side, $AC$; the correct form is $\frac{AD}{AE} = \frac{DB}{EC}$.
""", a18, d18)

q("medium", "A photograph is $10$ cm wide and $15$ cm long. It is enlarged so that its length is $36$ cm. How wide is the enlarged photograph?",
  "$24$ cm", ["$31$ cm", "$54$ cm", "$25$ cm"], "C", r"""
An enlargement is similar to the original, so the width and the length grow by the same factor:

$\dfrac{\text{new width}}{10} = \dfrac{36}{15}$

New width $= \dfrac{10 \times 36}{15} = 24$ cm

Option $31$ cm adds $21$ cm to the width, because the length grew by $21$ cm. Option $54$ cm uses $\frac{15}{10}$ instead of $\frac{10}{15}$. Option $25$ cm adds the two sides of the photograph.
""", F(10 * 36, 15), [10 + 36 - 15, F(36 * 15, 10), 10 + 15])

# ======================= HARD =======================
q("hard", r"Two straight lines from a point $X$ outside a circle cut the circle, one at $A$ and then $B$, the other at $C$ and then $D$. $XA = 4$ cm, $XB = 12$ cm and $XC = 6$ cm. Find $CD$.",
  "$2$ cm", ["$8$ cm", "$12$ cm", r"$\frac{16}{3}$ cm"], "D", r"""
Triangles $XAD$ and $XCB$ are similar: they share the angle at $X$, and $\angle ADX = \angle CBX$ (angles in the same segment, on arc $AC$).

$\dfrac{XA}{XC} = \dfrac{XD}{XB}$, so $XA \times XB = XC \times XD$

$4 \times 12 = 6 \times XD$, so $XD = 8$ cm

$CD = XD - XC = 8 - 6 = 2$ cm

Option $8$ cm is $XD$. Option $12$ cm pairs the lengths wrongly, $\frac{12 \times 6}{4} = 18$, and then subtracts $6$. Option $\frac{16}{3}$ cm multiplies the parts between the points, $4 \times 8 = 6 \times CD$; every length must be measured from $X$.
""", F(4 * 12, 6) - 6, [F(4 * 12, 6), F(12 * 6, 4) - 6, F(4 * (12 - 4), 6)])

for d in (5, 11):                                # the height does not depend on the distance d
    x = 6 * d / (6 + 3)                          # line down from 6 m at x = 0, line up to 3 m at x = d
    assert abs(6 - 6 * x / d - 2) < 1e-9 and abs(3 * x / d - 2) < 1e-9
q("hard", "Two vertical poles, $6$ m and $3$ m high, stand on level ground. A wire runs from the top of each pole to the foot of the other. How high above the ground do the wires cross?",
  "$2$ m", ["$4.5$ m", "$1.5$ m", "$3$ m"], "A", r"""
Let the poles be $d$ metres apart, and let the wires cross at height $h$, at a distance $x$ from the foot of the $6$ m pole. Use similar triangles:

- wire up to the top of the $3$ m pole: $\dfrac{h}{3} = \dfrac{x}{d}$
- wire up to the top of the $6$ m pole: $\dfrac{h}{6} = \dfrac{d - x}{d}$

Add them: $\dfrac{h}{3} + \dfrac{h}{6} = \dfrac{x + d - x}{d} = 1$

$\dfrac{3h}{6} = 1$, so $h = 2$ m

The distance between the poles doesn't matter.

Option $4.5$ m is the average of the two heights. Option $1.5$ m is half of the shorter pole. Option $3$ m is the height of the shorter pole; the wires cross below its top.
""", 1 / (F(1, 3) + F(1, 6)), [F(6 + 3, 2), F(3, 2), 3])

A, B, C = tri(10, 12, 8)
assert abs(ang(B, A, (4, 0)) - ang((4, 0), A, C)) < 1e-9
q("hard", r"In triangle $ABC$, the bisector of $\angle BAC$ meets $BC$ at $D$. $BD = 4$ cm, $DC = 6$ cm, and the perimeter of the triangle is $30$ cm. Find $AB$.",
  "$8$ cm", ["$12$ cm", "$10$ cm", r"$\frac{40}{3}$ cm"], "B", r"""
$BC = 4 + 6 = 10$ cm, so $AB + AC = 30 - 10 = 20$ cm.

By the angle bisector theorem:

$AB : AC = BD : DC = 4 : 6 = 2 : 3$

$AB = \dfrac{2}{5} \times 20 = 8$ cm

**Check:** $AC = 12$ cm, and $8 + 12 + 10 = 30$ ✓

Option $12$ cm is $AC$. Option $10$ cm shares the $20$ cm equally, as if $AB = AC$. Option $\frac{40}{3}$ cm is $\frac{2}{3}$ of $20$; there are $5$ parts, not $3$.
""", 20 * F(4, 10), [20 * F(6, 10), 10, 20 * F(4, 6)])

s = F(6 * 12, 6 + 12)
assert F(12 - s, 12) == F(s, 6)
q("hard", r"In triangle $ABC$, $\angle B = 90^\circ$, $AB = 6$ cm and $BC = 12$ cm. A square is drawn inside the triangle with one corner at $B$, two sides along $AB$ and $BC$, and the opposite corner on $AC$. Find the length of a side of the square.",
  "$4$ cm", ["$3$ cm", "$6$ cm", "$9$ cm"], "C", r"""
Let the side of the square be $s$ cm. The side opposite $BC$ is parallel to $BC$, so it cuts off a small triangle at $A$ that is similar to triangle $ABC$. This triangle has height $(6 - s)$ cm and base $s$ cm:

$\dfrac{s}{12} = \dfrac{6 - s}{6}$

$6s = 72 - 12s$

$18s = 72$, so $s = 4$ cm

**Check:** $\frac{4}{12} = \frac{2}{6}$ ✓

Option $3$ cm is half of $AB$. Option $6$ cm is half of $BC$; a square that size would reach up to $A$. Option $9$ cm is the average of $6$ and $12$, which is longer than $AB$.
""", s, [F(6, 2), F(12, 2), F(6 + 12, 2)])

q("hard", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. $AD : DB = 2 : 3$, and the area of triangle $ADE$ is $8$ cm². Find the area of the trapezium $DBCE$.",
  "$42$ cm²", ["$50$ cm²", "$12$ cm²", "$20$ cm²"], "D", r"""
$AD : AB = 2 : 5$, and triangles $ADE$ and $ABC$ are similar. Their areas are in the ratio

$2^2 : 5^2 = 4 : 25$

Area of $ABC = 8 \times \dfrac{25}{4} = 50$ cm²

Area of $DBCE = 50 - 8 = 42$ cm²

Option $50$ cm² is the area of the whole triangle $ABC$. Option $12$ cm² uses $2 : 3$ without squaring, $8 \times \frac{3}{2}$. Option $20$ cm² uses $2 : 5$ without squaring, $8 \times \frac{5}{2}$.
""", 8 * F(25, 4) - 8, [8 * F(25, 4), 8 * F(3, 2), 8 * F(5, 2)])

q("hard", r"In triangle $ABC$, $\angle ABC = 90^\circ$, $AB = 15$ cm and $BC = 20$ cm. $D$ is the point on $AC$ such that $BD$ is at right angles to $AC$. Find $BD$.",
  "$12$ cm", ["$12.5$ cm", "$9$ cm", "$16$ cm"], "A", r"""
By Pythagoras' rule, $AC = \sqrt{15^2 + 20^2} = \sqrt{625} = 25$ cm.

Triangles $ADB$ and $ABC$ are similar: they share the angle at $A$, and each has a right angle.

$\dfrac{BD}{BC} = \dfrac{AB}{AC}$

$BD = \dfrac{20 \times 15}{25} = 12$ cm

**Check:** the area is $\frac{1}{2} \times 15 \times 20 = 150$ cm² and $\frac{1}{2} \times 25 \times 12 = 150$ cm² ✓

Option $12.5$ cm is half of $AC$. Option $9$ cm is $AD$. Option $16$ cm is $DC$.
""", F(15 * 20, 25), [F(25, 2), F(15 * 15, 25), F(20 * 20, 25)])

quad = [(0, 0), (5, -3), (12, 0), (4, 16 - 3)]     # AC = 12; BD is from (5, -3) to (4, 13)
mid = [((p[0] + r[0]) / 2, (p[1] + r[1]) / 2) for p, r in zip(quad, quad[1:] + quad[:1])]
AC, BD = math.dist(quad[0], quad[2]), math.dist(quad[1], quad[3])
assert abs(sum(math.dist(p, r) for p, r in zip(mid, mid[1:] + mid[:1])) - (AC + BD)) < 1e-9
q("hard", r"$ABCD$ is a quadrilateral with diagonals $AC = 12$ cm and $BD = 16$ cm. $P$, $Q$, $R$ and $S$ are the mid-points of $AB$, $BC$, $CD$ and $DA$. Find the perimeter of $PQRS$.",
  "$28$ cm", ["$56$ cm", "$14$ cm", "$20$ cm"], "B", r"""
Use the mid-point theorem in the triangles made by the diagonals:

- in triangle $ABC$, $PQ = \frac{1}{2}AC = 6$ cm; in triangle $ADC$, $SR = \frac{1}{2}AC = 6$ cm
- in triangle $BCD$, $QR = \frac{1}{2}BD = 8$ cm; in triangle $ABD$, $PS = \frac{1}{2}BD = 8$ cm

Perimeter $= 6 + 8 + 6 + 8 = 28$ cm

Option $56$ cm uses the whole diagonals without halving them. Option $14$ cm adds only one pair of sides, $6 + 8$. Option $20$ cm is $\sqrt{12^2 + 16^2}$, which has nothing to do with the mid-points.
""", 2 * (F(12, 2) + F(16, 2)), [2 * (12 + 16), F(12, 2) + F(16, 2), math.isqrt(12 ** 2 + 16 ** 2)])

paper.write(sys.argv[1])
