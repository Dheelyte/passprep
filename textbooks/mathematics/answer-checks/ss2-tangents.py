r"""SS2 Tangents to a circle questions (New General Mathematics SS2, Chapter 12).

Original questions that follow the chapter: a tangent and the radius to its point of contact,
tangents from an external point, and the alternate segment theorem. Figures are described in
words, because the app shows no diagrams. None copy the book's examples or exercises, and none
repeat Chapter 2 (circle theorems).

Checks: see mcq.py. Figures are built on a circle with coordinates, and the answers are measured.
Usage: python3 ss2-tangents.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Plane Geometry")
def q(diff, *rest, **kw): paper.q(diff, "Circle theorems", *rest, **kw)

O = (0.0, 0.0)
def pt(d, r=1): return r * math.cos(math.radians(d)), r * math.sin(math.radians(d))
def along(d, side):
    """A point on the tangent at pt(d); side is +1 (anticlockwise) or -1."""
    (x, y), t = pt(d), math.radians(d)
    return x - side * math.sin(t), y + side * math.cos(t)
def meet(a, b, r=1):
    """Where the tangents at a and b meet, on the side of the shorter arc from a to b."""
    return pt((a + b) / 2, r / math.cos(math.radians((b - a) / 2)))
def cross(p, r, s, t):
    """Where the lines pr and st meet."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p, r, s, t
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    m, n = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return (m * (x3 - x4) - (x1 - x2) * n) / d, (m * (y3 - y4) - (y1 - y2) * n) / d
def ang(p, v, r):
    d = math.degrees(math.atan2(p[1] - v[1], p[0] - v[0]) - math.atan2(r[1] - v[1], r[0] - v[0])) % 360
    return min(d, 360 - d)

# ======================= EASY =======================
T = pt(0, 1 / math.cos(math.radians(63)))
q("easy", r"$TA$ is a tangent to a circle with centre $O$, touching it at $A$. If $\angle AOT = 63^\circ$, find $\angle ATO$.",
  r"$27^\circ$", [r"$63^\circ$", r"$117^\circ$", r"$31.5^\circ$"], "A", r"""
A tangent is **perpendicular** to the radius at the point of contact, so $\angle OAT = 90^\circ$.

In triangle $OAT$:

$\angle ATO = 180^\circ - 90^\circ - 63^\circ = 27^\circ$

Option $63^\circ$ takes $\angle ATO$ as equal to $\angle AOT$. Option $117^\circ$ is $180^\circ - 63^\circ$, which leaves out the right angle at $A$. Option $31.5^\circ$ is half of $63^\circ$, but $T$ is not on the circle.
""", ang(pt(63), T, O), [63, 180 - 63, F(63, 2)])

q("easy", r"$TA$ is a tangent to a circle with centre $O$ and radius $8$ cm, touching it at $A$. If $OT = 17$ cm, find $TA$.",
  "$15$ cm", ["$9$ cm", r"$\sqrt{353}$ cm", "$25$ cm"], "B", r"""
$\angle OAT = 90^\circ$, so $OT$ is the hypotenuse of triangle $OAT$:

$TA^2 = OT^2 - OA^2 = 17^2 - 8^2 = 289 - 64 = 225$

$TA = 15$ cm

Option $9$ cm is $17 - 8$. Option $\sqrt{353}$ cm adds the squares, but $OT$ is the longest side. Option $25$ cm is $17 + 8$.
""", math.sqrt(17 ** 2 - 8 ** 2), [17 - 8, math.sqrt(17 ** 2 + 8 ** 2), 17 + 8])

A, B, C = pt(0), pt(112), pt(230)
q("easy", r"$TA$ is a tangent to a circle at $A$, and $AB$ is a chord with $\angle TAB = 56^\circ$. $C$ is a point on the circle, on the opposite side of $AB$ from $T$. Find $\angle ACB$.",
  r"$56^\circ$", [r"$34^\circ$", r"$112^\circ$", r"$124^\circ$"], "C", r"""
**Alternate segment theorem:** the angle between a tangent and a chord is equal to the angle in the alternate (opposite) segment.

$\angle ACB = \angle TAB = 56^\circ$

Option $34^\circ$ is $90^\circ - 56^\circ$, the angle between the chord and the radius at $A$. Option $112^\circ$ is the angle at the **centre**, $2 \times 56^\circ$. Option $124^\circ$ is $180^\circ - 56^\circ$, the angle at a point on the **same** side of $AB$ as $T$.
""", ang(A, C, B), [ang(O, A, B), ang(A, O, B), ang(A, pt(50), B)])
assert abs(ang(along(0, 1), A, B) - 56) < 1e-9

A, B = pt(0), pt(130); T = meet(0, 130)
q("easy", r"$TA$ and $TB$ are tangents to a circle with centre $O$, touching it at $A$ and $B$. If $\angle ATB = 50^\circ$, find $\angle AOB$, the one that is less than $180^\circ$.",
  r"$130^\circ$", [r"$50^\circ$", r"$100^\circ$", r"$65^\circ$"], "D", r"""
In the quadrilateral $OATB$, $\angle OAT = \angle OBT = 90^\circ$ (radius and tangent).

The four angles add up to $360^\circ$:

$\angle AOB = 360^\circ - 90^\circ - 90^\circ - 50^\circ = 130^\circ$

Option $50^\circ$ takes the two angles as equal; they add up to $180^\circ$. Option $100^\circ$ is $2 \times 50^\circ$, but $T$ is not on the circle. Option $65^\circ$ is $\angle AOT$, half of $\angle AOB$.
""", ang(A, O, B), [ang(A, T, B), 2 * ang(A, T, B), ang(A, O, T)])
assert abs(ang(A, T, B) - 50) < 1e-9

A, B = pt(0), pt(132); T = meet(0, 132)
q("easy", r"$TA$ and $TB$ are tangents to a circle, touching it at $A$ and $B$. If $\angle ATB = 48^\circ$, find $\angle TAB$.",
  r"$66^\circ$", [r"$48^\circ$", r"$132^\circ$", r"$42^\circ$"], "A", r"""
Tangents from the same point are equal, so $TA = TB$ and triangle $TAB$ is isosceles:

$\angle TAB = \dfrac{180^\circ - 48^\circ}{2} = 66^\circ$

Option $48^\circ$ would need $TB = AB$. Option $132^\circ$ is the sum of the two equal angles; divide it by $2$. Option $42^\circ$ is $90^\circ - 48^\circ$, but the right angle is between $TA$ and the radius, not in triangle $TAB$.
""", ang(T, A, B), [ang(A, T, B), 180 - ang(A, T, B), 90 - ang(A, T, B)])

x = next(x for x in range(1, 50) if 3 * x - 1 == x + 9)
q("easy", r"$TA$ and $TB$ are tangents to a circle from the point $T$. If $TA = (3x - 1)$ cm and $TB = (x + 9)$ cm, find $x$.",
  "$5$", ["$4$", "$2.5$", "$14$"], "B", r"""
Tangents from the same point are equal:

$3x - 1 = x + 9$

$2x = 10$, so $x = 5$

**Check:** $3 \times 5 - 1 = 14$ and $5 + 9 = 14$ ✓

Option $4$ subtracts $1$ from $9$ instead of adding it: $2x = 8$. Option $2.5$ adds $x$ to $3x$ instead of subtracting it: $4x = 10$. Option $14$ is the length of each tangent in centimetres.
""", x, [F(9 - 1, 2), F(9 + 1, 4), x + 9])

a7, d7 = "It is perpendicular to the radius at $T$", ["It passes through the centre of the circle", "It cuts the circle at two points", "It is parallel to the radius at $T$"]
q("easy", "A line is a tangent to a circle at the point $T$. Which statement is true of the line?",
  a7, d7, "C", r"""
A tangent touches the circle at one point only, and it makes an angle of $90^\circ$ with the radius drawn to that point. So it is perpendicular to the radius at $T$.

Option "It passes through the centre of the circle" describes a diameter. Option "It cuts the circle at two points" describes a chord that is produced. Option "It is parallel to the radius at $T$" can't be true, because the line and the radius meet at $T$.
""", a7, d7, hand=True)

A, B = pt(0), pt(84)
q("easy", r"$AB$ is a chord of a circle with centre $O$, and $AT$ is the tangent at $A$. If $\angle AOB = 84^\circ$, find the **acute** angle between $AB$ and $AT$.",
  r"$42^\circ$", [r"$84^\circ$", r"$48^\circ$", r"$96^\circ$"], "D", r"""
$OA = OB$, so in triangle $OAB$:

$\angle OAB = \dfrac{180^\circ - 84^\circ}{2} = 48^\circ$

$\angle OAT = 90^\circ$, so $\angle BAT = 90^\circ - 48^\circ = 42^\circ$

(The angle between a tangent and a chord is always half of the angle at the centre.)

Option $84^\circ$ is the angle at the centre. Option $48^\circ$ is the angle between the chord and the radius. Option $96^\circ$ is $180^\circ - 84^\circ$, which is $\angle OAB + \angle OBA$.
""", ang(B, A, along(0, 1)), [84, ang(O, A, B), 180 - 84])

# ======================= MEDIUM =======================
A, B = pt(0), pt(136); T = meet(0, 136)
q("medium", r"$TA$ and $TB$ are tangents to a circle, touching it at $A$ and $B$. $C$ is a point on the **major** arc $AB$. If $\angle ATB = 44^\circ$, find $\angle ACB$.",
  r"$68^\circ$", [r"$136^\circ$", r"$112^\circ$", r"$44^\circ$"], "A", r"""
$TA = TB$, so $\angle TAB = \dfrac{180^\circ - 44^\circ}{2} = 68^\circ$

By the alternate segment theorem, $\angle ACB = \angle TAB = 68^\circ$.

Option $136^\circ$ is the angle at the centre, $180^\circ - 44^\circ$; halve it. Option $112^\circ$ is the angle for a point on the **minor** arc. Option $44^\circ$ takes $\angle ACB$ as equal to $\angle ATB$.
""", ang(A, pt(250), B), [ang(A, O, B), ang(A, pt(60), B), ang(A, T, B)])

A, B = pt(0), pt(116); T = meet(0, 116)
q("medium", r"$TA$ and $TB$ are tangents to a circle with centre $O$, touching it at $A$ and $B$. $C$ is a point on the **minor** arc $AB$. If $\angle ATB = 64^\circ$, find $\angle ACB$.",
  r"$122^\circ$", [r"$58^\circ$", r"$116^\circ$", r"$64^\circ$"], "B", r"""
In the quadrilateral $OATB$: $\angle AOB = 180^\circ - 64^\circ = 116^\circ$

For a point $D$ on the **major** arc, $\angle ADB = \dfrac{116^\circ}{2} = 58^\circ$

$ACBD$ is a cyclic quadrilateral, so $\angle ACB = 180^\circ - 58^\circ = 122^\circ$

Option $58^\circ$ is the angle for a point on the major arc. Option $116^\circ$ is the angle at the centre, $\angle AOB$. Option $64^\circ$ takes $\angle ACB$ as equal to $\angle ATB$.
""", ang(A, pt(40), B), [ang(A, pt(240), B), ang(A, O, B), ang(A, T, B)])

q("medium", "Two circles have the same centre. Their radii are $10$ cm and $26$ cm. A chord of the larger circle is a tangent to the smaller circle. Find the length of the chord.",
  "$48$ cm", ["$24$ cm", "$16$ cm", "$36$ cm"], "C", r"""
Let the chord $PQ$ touch the smaller circle at $M$. $OM = 10$ cm, $OP = 26$ cm and $\angle OMP = 90^\circ$:

$PM^2 = 26^2 - 10^2 = 676 - 100 = 576$

$PM = 24$ cm

The perpendicular from the centre bisects the chord, so $PQ = 2 \times 24 = 48$ cm.

Option $24$ cm is only half of the chord. Option $16$ cm is the difference between the radii. Option $36$ cm is the sum of the radii.
""", 2 * math.sqrt(26 ** 2 - 10 ** 2), [math.sqrt(26 ** 2 - 10 ** 2), 26 - 10, 26 + 10])

s = F(9 + 12 + 11, 2)
q("medium", "A circle touches the three sides of triangle $ABC$. $AB = 9$ cm, $BC = 12$ cm and $CA = 11$ cm. The circle touches $AB$ at $P$. Find $AP$.",
  "$4$ cm", ["$5$ cm", "$4.5$ cm", "$7$ cm"], "D", r"""
Tangents from the same point are equal. Let the lengths from $A$, $B$ and $C$ be $x$, $y$ and $z$:

$x + y = 9$, $y + z = 12$ and $z + x = 11$

Add the three equations: $2(x + y + z) = 32$, so $x + y + z = 16$

$AP = x = 16 - (y + z) = 16 - 12 = 4$ cm

Option $5$ cm is $BP$, the other part of $AB$. Option $4.5$ cm takes $P$ as the mid-point of $AB$. Option $7$ cm is the length of the tangents from $C$.
""", s - 12, [s - 11, F(9, 2), s - 9])

q("medium", "A circle touches all four sides of the quadrilateral $ABCD$. $AB = 8$ cm, $BC = 11$ cm and $CD = 9$ cm. Find $DA$.",
  "$6$ cm", ["$10$ cm", "$12$ cm", "$28$ cm"], "A", r"""
Tangents from the same point are equal. Let the lengths from $A$, $B$, $C$ and $D$ be $a$, $b$, $c$ and $d$:

$AB + CD = (a + b) + (c + d)$

$BC + DA = (b + c) + (d + a)$

These are the same, so the sums of **opposite** sides are equal:

$8 + 9 = 11 + DA$, so $DA = 6$ cm

Option $10$ cm uses the sums of adjacent sides, $8 + 11 = 9 + DA$. Option $12$ cm takes $AB$ as opposite $DA$: $11 + 9 = 8 + DA$. Option $28$ cm is the sum of the three given sides.
""", 8 + 9 - 11, [8 + 11 - 9, 11 + 9 - 8, 8 + 11 + 9])

A, B, C = pt(0), pt(108), pt(230)
assert abs(ang(along(0, 1), A, B) - 54) < 1e-9 and abs(ang(B, A, C) - 61) < 1e-9
q("medium", r"$A$, $B$ and $C$ are points on a circle, and $AT$ is the tangent at $A$. $B$ is on the same side of $AC$ as $T$. If $\angle TAB = 54^\circ$ and $\angle BAC = 61^\circ$, find $\angle ABC$.",
  r"$65^\circ$", [r"$54^\circ$", r"$61^\circ$", r"$126^\circ$"], "B", r"""
By the alternate segment theorem:

$\angle ACB = \angle TAB = 54^\circ$

In triangle $ABC$:

$\angle ABC = 180^\circ - 61^\circ - 54^\circ = 65^\circ$

Option $54^\circ$ is $\angle ACB$, the angle in the alternate segment. Option $61^\circ$ takes $\angle ABC$ as equal to $\angle BAC$. Option $126^\circ$ is $180^\circ - 54^\circ$, which leaves out the angle at $A$.
""", ang(A, B, C), [ang(A, C, B), ang(B, A, C), 180 - 54])

A, B = pt(0, 6), pt(120, 6); T = meet(0, 120, 6)
assert abs(ang(A, T, B) - 60) < 1e-9
q("medium", r"$TA$ and $TB$ are tangents to a circle with radius $6$ cm. If $\angle ATB = 60^\circ$, find $TA$. (Take $\tan 30^\circ = \frac{1}{\sqrt{3}}$.)",
  r"$6\sqrt{3}$ cm", [r"$2\sqrt{3}$ cm", "$12$ cm", "$6$ cm"], "C", r"""
$OT$ bisects the angle between the tangents, so $\angle ATO = 30^\circ$. In triangle $OAT$, $\angle OAT = 90^\circ$:

$\tan 30^\circ = \dfrac{OA}{TA}$

$TA = \dfrac{6}{\tan 30^\circ} = 6\sqrt{3}$ cm

Option $2\sqrt{3}$ cm multiplies by $\tan 30^\circ$ instead of dividing. Option $12$ cm is $OT$, $6 \div \sin 30^\circ$. Option $6$ cm takes $TA$ as equal to the radius, which is true only when $\angle ATB = 90^\circ$.
""", math.dist(T, A), [6 / math.sqrt(3), math.dist(T, O), 6])

A, B, C = pt(180), pt(0), pt(64); T = cross(A, C, B, along(0, 1))
assert abs(ang(B, A, C) - 32) < 1e-9
q("medium", r"$AB$ is a diameter of a circle, and $C$ is a point on the circle. $AC$ produced meets the tangent at $B$ at the point $T$. If $\angle BAC = 32^\circ$, find $\angle ATB$.",
  r"$58^\circ$", [r"$32^\circ$", r"$64^\circ$", r"$90^\circ$"], "D", r"""
$AB$ is a diameter, so it passes through the centre. The tangent at $B$ is perpendicular to it: $\angle ABT = 90^\circ$.

In triangle $ABT$:

$\angle ATB = 180^\circ - 90^\circ - 32^\circ = 58^\circ$

Option $32^\circ$ is $\angle CBT$, which equals $\angle BAC$ by the alternate segment theorem. Option $64^\circ$ is the angle at the centre, $\angle BOC$. Option $90^\circ$ is $\angle ACB$, the angle in the semicircle.
""", ang(A, T, B), [ang(C, B, T), ang(B, O, C), ang(A, C, B)])

A, B, C = pt(90), pt(230), pt(310)
assert abs(ang(B, A, C) - 40) < 1e-9 and abs(B[1] - C[1]) < 1e-9
q("medium", r"$A$, $B$ and $C$ are points on a circle. The tangent at $A$ is parallel to $BC$. If $\angle BAC = 40^\circ$, find the acute angle between $AB$ and the tangent.",
  r"$70^\circ$", [r"$40^\circ$", r"$140^\circ$", r"$50^\circ$"], "A", r"""
Let the angle between $AB$ and the tangent be $x$.

- Alternate angles (the tangent is parallel to $BC$): $\angle ABC = x$
- Alternate segment theorem: $\angle ACB = x$

In triangle $ABC$: $x + x + 40^\circ = 180^\circ$

$2x = 140^\circ$, so $x = 70^\circ$

Option $40^\circ$ takes the angle as equal to $\angle BAC$. Option $140^\circ$ is $2x$. Option $50^\circ$ is $90^\circ - 40^\circ$, but $AC$ is not perpendicular to the tangent.
""", ang(B, A, along(90, 1)), [40, 180 - 40, 90 - 40])

A, B, C = pt(0), pt(84), pt(216); T = cross(C, B, A, along(0, 1))
assert abs(ang(A, T, B) - 30) < 1e-9 and abs(ang(T, A, B) - 42) < 1e-9 and math.dist(T, B) < math.dist(T, C)
q("medium", r"$TA$ is a tangent to a circle at $A$. A straight line from $T$ cuts the circle at $B$ and then at $C$. If $\angle ATB = 30^\circ$ and $\angle TAB = 42^\circ$, find $\angle ABC$.",
  r"$72^\circ$", [r"$108^\circ$", r"$42^\circ$", r"$66^\circ$"], "B", r"""
$TBC$ is a straight line, so $\angle ABC$ is an exterior angle of triangle $TAB$. It equals the sum of the two opposite interior angles:

$\angle ABC = 30^\circ + 42^\circ = 72^\circ$

Option $108^\circ$ is $\angle ABT$, the third angle of triangle $TAB$. Option $42^\circ$ is $\angle ACB$, by the alternate segment theorem. Option $66^\circ$ is $\angle BAC$, $180^\circ - 72^\circ - 42^\circ$.
""", ang(A, B, C), [ang(A, B, T), ang(A, C, B), ang(B, A, C)])

q("medium", "A point $P$ is $8$ cm from the **nearest** point of a circle with radius $5$ cm. Find the length of a tangent from $P$ to the circle.",
  "$12$ cm", [r"$\sqrt{39}$ cm", r"$\sqrt{89}$ cm", "$13$ cm"], "C", r"""
The nearest point of the circle is on the line from $P$ to the centre $O$, so

$OP = 8 + 5 = 13$ cm

The tangent, the radius and $OP$ make a right-angled triangle with $OP$ as the hypotenuse:

tangent$^2 = 13^2 - 5^2 = 169 - 25 = 144$

tangent $= 12$ cm

Option $\sqrt{39}$ cm uses $8$ cm as the distance to the centre: $\sqrt{8^2 - 5^2}$. Option $\sqrt{89}$ cm is $\sqrt{8^2 + 5^2}$, which also uses $8$ cm. Option $13$ cm is the distance $OP$.
""", math.sqrt((8 + 5) ** 2 - 25), [math.sqrt(64 - 25), math.sqrt(64 + 25), 13])

# ======================= HARD =======================
P, Q_, R = pt(0), pt(126), pt(250); V = meet(126, 250)
q("hard", r"A circle touches the sides $BC$, $CA$ and $AB$ of triangle $ABC$ at $P$, $Q$ and $R$. If $\angle QPR = 62^\circ$, find $\angle BAC$.",
  r"$56^\circ$", [r"$62^\circ$", r"$124^\circ$", r"$59^\circ$"], "D", r"""
$AQ$ and $AR$ are tangents from $A$. By the alternate segment theorem:

$\angle AQR = \angle QPR = 62^\circ$

$AQ = AR$, so $\angle ARQ = 62^\circ$ too.

In triangle $AQR$: $\angle BAC = 180^\circ - 62^\circ - 62^\circ = 56^\circ$

Option $62^\circ$ takes $\angle BAC$ as equal to $\angle QPR$. Option $124^\circ$ is the angle at the centre, $\angle QOR$. Option $59^\circ$ takes $PQ = PR$ and finds $\angle PQR$, which is a different angle.
""", ang(Q_, V, R), [ang(Q_, P, R), ang(Q_, O, R), F(180 - 62, 2)])

# circle of radius 6 with TA = 8: OT = 10, so the line through O gives TB = 4 and TC = 16
assert 10 - 6 == 4 and 10 + 6 == 16
q("hard", r"$TA$ is a tangent to a circle at $A$. A straight line from $T$ cuts the circle at $B$ and then at $C$. If $TB = 4$ cm and $BC = 12$ cm, find $TA$.",
  "$8$ cm", [r"$4\sqrt{3}$ cm", "$16$ cm", r"$8\sqrt{2}$ cm"], "A", r"""
$\angle TAB = \angle ACB$ (alternate segment), and $\angle ATB$ is shared by triangles $TAB$ and $TCA$. So the triangles are similar:

$\dfrac{TA}{TC} = \dfrac{TB}{TA}$, which gives $TA^2 = TB \times TC$

$TC = 4 + 12 = 16$ cm

$TA^2 = 4 \times 16 = 64$, so $TA = 8$ cm

Option $4\sqrt{3}$ cm uses $BC$ instead of $TC$: $\sqrt{4 \times 12}$. Option $16$ cm is the length of $TC$. Option $8\sqrt{2}$ cm is $\sqrt{12^2 - 4^2}$, but there is no right angle to use.
""", math.sqrt(10 ** 2 - 6 ** 2), [math.sqrt(4 * 12), 4 + 12, math.sqrt(12 ** 2 - 4 ** 2)])

q("hard", "Two circles with radii $9$ cm and $4$ cm touch each other externally. A straight line touches the first circle at $P$ and the second circle at $Q$, with both circles on the same side of the line. Find $PQ$.",
  "$12$ cm", ["$13$ cm", r"$\sqrt{194}$ cm", "$5$ cm"], "B", r"""
Let the centres be $A$ and $B$. $AB = 9 + 4 = 13$ cm.

$AP$ and $BQ$ are both perpendicular to $PQ$. Draw a line through $B$ parallel to $PQ$, meeting $AP$ at $M$. Then $BM = PQ$, and $AM = 9 - 4 = 5$ cm.

In the right-angled triangle $AMB$:

$BM^2 = 13^2 - 5^2 = 144$, so $PQ = 12$ cm

Option $13$ cm is the distance between the centres. Option $\sqrt{194}$ cm is $\sqrt{13^2 + 5^2}$; $AB$ is the hypotenuse, so subtract. Option $5$ cm is the difference between the radii.
""", math.sqrt((9 + 4) ** 2 - (9 - 4) ** 2), [9 + 4, math.sqrt(13 ** 2 + 5 ** 2), 9 - 4])

h = math.degrees(math.acos(5 / 13)); A, B = pt(-h, 5), pt(h, 5); T = (13.0, 0.0)
assert abs(ang(O, A, T) - 90) < 1e-9
q("hard", "$TA$ and $TB$ are tangents to a circle with centre $O$ and radius $5$ cm. If $OT = 13$ cm, find the length of the chord $AB$.",
  r"$\frac{120}{13}$ cm", [r"$\frac{60}{13}$ cm", "$10$ cm", "$24$ cm"], "C", r"""
In triangle $OAT$, $\angle OAT = 90^\circ$, so $TA = \sqrt{13^2 - 5^2} = 12$ cm.

Let $AB$ cut $OT$ at $M$. $OT$ is a line of symmetry, so $AM$ is perpendicular to $OT$ and $AB = 2 \times AM$.

Find the area of triangle $OAT$ in two ways:

$\dfrac{1}{2} \times 13 \times AM = \dfrac{1}{2} \times 5 \times 12$

$AM = \dfrac{60}{13}$ cm, so $AB = \dfrac{120}{13}$ cm

Option $\frac{60}{13}$ cm is only half of the chord. Option $10$ cm is the diameter, but $AB$ doesn't pass through $O$. Option $24$ cm is $TA + TB$.
""", math.dist(A, B), [math.dist(A, B) / 2, 10, 2 * math.dist(T, A)])

r_ = F(8 + 15 - 17, 2); assert F(8 * 15, 2) == r_ * F(8 + 15 + 17, 2)
q("hard", "A circle is drawn inside a right-angled triangle, touching all three sides. The sides of the triangle are $8$ cm, $15$ cm and $17$ cm. Find the radius of the circle.",
  "$3$ cm", ["$6$ cm", "$8.5$ cm", "$4$ cm"], "D", r"""
Let the radius be $r$ cm. At the right-angled corner, the two radii and the two tangents make a **square**, so each tangent from that corner is $r$ cm long.

- the rest of the $8$ cm side is $(8 - r)$ cm
- the rest of the $15$ cm side is $(15 - r)$ cm

Tangents from the same point are equal, so these two lengths make up the hypotenuse:

$(8 - r) + (15 - r) = 17$

$23 - 2r = 17$, so $r = 3$

Option $6$ cm is $2r$, the diameter. Option $8.5$ cm is half of the hypotenuse, the radius of the circle through the three **corners**. Option $4$ cm is half of the shortest side.
""", r_, [2 * r_, F(17, 2), F(8, 2)])

A, B, C, D = pt(0), pt(80), pt(158), pt(236)
assert abs(ang(along(0, 1), A, B) - 40) < 1e-9 and abs(ang(along(0, -1), A, D) - 62) < 1e-9 and abs(math.dist(B, C) - math.dist(C, D)) < 1e-9
q("hard", r"$ABCD$ is a cyclic quadrilateral, and $SAT$ is the tangent at $A$. $\angle TAB = 40^\circ$, $\angle SAD = 62^\circ$ and $BC = CD$. Find $\angle CBD$.",
  r"$39^\circ$", [r"$78^\circ$", r"$102^\circ$", r"$51^\circ$"], "A", r"""
$SAT$ is a straight line:

$\angle BAD = 180^\circ - 40^\circ - 62^\circ = 78^\circ$

Opposite angles of a cyclic quadrilateral add up to $180^\circ$:

$\angle BCD = 180^\circ - 78^\circ = 102^\circ$

$BC = CD$, so triangle $BCD$ is isosceles:

$\angle CBD = \dfrac{180^\circ - 102^\circ}{2} = 39^\circ$

Option $78^\circ$ is $\angle BAD$. Option $102^\circ$ is $\angle BCD$. Option $51^\circ$ is half of $\angle BCD$, which is an angle that $CA$ would make only if it bisected $\angle BCD$.
""", ang(C, B, D), [ang(B, A, D), ang(B, C, D), ang(B, C, D) / 2])

x = 20; A, B = pt(0), pt(180 - 4 * x); T = meet(0, 180 - 4 * x)
assert abs(ang(A, T, B) - 4 * x) < 1e-9 and abs(ang(A, pt(230), B) - (x + 30)) < 1e-9
q("hard", r"$TA$ and $TB$ are tangents to a circle, touching it at $A$ and $B$. $C$ is a point on the **major** arc $AB$. $\angle ATB = (4x)^\circ$ and $\angle ACB = (x + 30)^\circ$. Find the size of $\angle ACB$.",
  r"$50^\circ$", [r"$20^\circ$", r"$80^\circ$", r"$40^\circ$"], "B", r"""
$TA = TB$, and $\angle TAB = \angle ACB$ (alternate segment). So in triangle $TAB$:

$\angle TAB = \angle TBA = (x + 30)^\circ$

$4x + 2(x + 30) = 180$

$6x + 60 = 180$, so $x = 20$

$\angle ACB = 20^\circ + 30^\circ = 50^\circ$

**Check:** $\angle ATB = 80^\circ$, and $80 + 50 + 50 = 180$ ✓

Option $20^\circ$ is the value of $x$. Option $80^\circ$ is $\angle ATB$. Option $40^\circ$ takes $\angle ATB$ and $\angle ACB$ as equal: $4x = x + 30$.
""", ang(A, pt(230), B), [x, 4 * x, 4 * F(30, 3)])

paper.write(sys.argv[1])
