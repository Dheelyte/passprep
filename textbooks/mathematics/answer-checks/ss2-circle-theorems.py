r"""SS2 Circle theorems questions (New General Mathematics SS2, Chapter 2).

Original questions that follow the chapter: the mid-point of a chord, the angle at the centre,
angles in the same segment, the angle in a semicircle, and cyclic quadrilaterals. Tangents are
left for Chapter 12. Figures are described in words, because the app shows no diagrams.
None copy the book's examples or exercises.

Checks: see mcq.py. The figures are also built on a circle with coordinates and measured.
Usage: python3 ss2-circle-theorems.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Plane Geometry")
def q(diff, *rest, **kw): paper.q(diff, "Circle theorems", *rest, **kw)

O = (0, 0)
def on(deg):
    """The point at this angle on the circle with centre O and radius 1."""
    return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))

def angle(a, v, b):
    """The angle avb, up to 180 degrees."""
    t = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]) - math.atan2(b[1] - v[1], b[0] - v[0])) % 360
    return min(t, 360 - t)

def meet(a, b, c, d):
    """Where line ab meets line cd."""
    r, s = (b[0] - a[0], b[1] - a[1]), (d[0] - c[0], d[1] - c[1])
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / (r[0] * s[1] - r[1] * s[0])
    return (a[0] + t * r[0], a[1] + t * r[1])

def is_(x, y):
    assert abs(x - y) < 1e-9, (x, y)

# ======================= EASY =======================
A, B, P = on(0), on(76), on(200)
is_(angle(A, P, B), 38)
q("easy", r"$A$, $B$ and $P$ are points on a circle with centre $O$. $\angle APB = 38^\circ$. Find $\angle AOB$, the one that is less than $180^\circ$.",
  r"$76^\circ$", [r"$19^\circ$", r"$38^\circ$", r"$142^\circ$"], "A", r"""
The angle that an arc makes at the **centre** is twice the angle it makes at the circumference:

$\angle AOB = 2 \times \angle APB = 2 \times 38^\circ = 76^\circ$

Option $19^\circ$ halves the angle instead of doubling it. Option $38^\circ$ takes the two angles as equal; that is true of two angles at the circumference. Option $142^\circ$ is $180^\circ - 38^\circ$, the rule for opposite angles of a cyclic quadrilateral.
""", angle(A, O, B), [F(38, 2), 38, 180 - 38])

A, B, C = on(180), on(0), on(68)
is_(angle(B, A, C), 34)
q("easy", r"$AB$ is a diameter of a circle and $C$ is another point on the circle. If $\angle BAC = 34^\circ$, find $\angle ABC$.",
  r"$56^\circ$", [r"$34^\circ$", r"$146^\circ$", r"$90^\circ$"], "B", r"""
The angle in a semicircle is a right angle, so $\angle ACB = 90^\circ$.

In triangle $ABC$:

$\angle ABC = 180^\circ - 90^\circ - 34^\circ = 56^\circ$

Option $34^\circ$ takes triangle $ABC$ as isosceles. Option $146^\circ$ is $180^\circ - 34^\circ$, which leaves out the right angle at $C$. Option $90^\circ$ is $\angle ACB$.
""", angle(A, B, C), [34, 180 - 34, 90])

P, Q, R, S = on(0), on(80), on(150), on(274)
is_(angle(Q, P, S), 97)
q("easy", r"$PQRS$ is a cyclic quadrilateral. If $\angle SPQ = 97^\circ$, find $\angle QRS$.",
  r"$83^\circ$", [r"$97^\circ$", r"$263^\circ$", r"$7^\circ$"], "C", r"""
$\angle SPQ$ and $\angle QRS$ are **opposite** angles of a cyclic quadrilateral, so they add up to $180^\circ$:

$\angle QRS = 180^\circ - 97^\circ = 83^\circ$

Option $97^\circ$ takes opposite angles as equal, which is true of a parallelogram. Option $263^\circ$ is $360^\circ - 97^\circ$; $360^\circ$ is the sum of all four angles. Option $7^\circ$ is $97^\circ - 90^\circ$.
""", angle(Q, R, S), [97, 360 - 97, 97 - 90])

A, B, P, Q = on(0), on(94), on(150), on(290)
is_(angle(A, P, B), 47)
q("easy", r"$AB$ is a chord of a circle. $P$ and $Q$ are two points on the circle, on the **same side** of $AB$. If $\angle APB = 47^\circ$, find $\angle AQB$.",
  r"$47^\circ$", [r"$94^\circ$", r"$133^\circ$", r"$43^\circ$"], "D", r"""
$\angle APB$ and $\angle AQB$ stand on the same chord $AB$ and are on the same side of it, so they are angles in the **same segment**. Angles in the same segment are equal:

$\angle AQB = \angle APB = 47^\circ$

Option $94^\circ$ is the angle that $AB$ makes at the centre, $2 \times 47^\circ$. Option $133^\circ$ is $180^\circ - 47^\circ$, which is correct when $P$ and $Q$ are on **opposite** sides of $AB$. Option $43^\circ$ is $90^\circ - 47^\circ$.
""", angle(A, Q, B), [2 * 47, 180 - 47, 90 - 47])

q("easy", "A chord of a circle is $8$ cm from the centre. The radius of the circle is $17$ cm. Find the length of the chord.",
  "$30$ cm", ["$15$ cm", "$18$ cm", "$9$ cm"], "A", r"""
The line from the centre at right angles to the chord bisects it. Half the chord, the distance and the radius make a right-angled triangle:

$(\text{half the chord})^2 = 17^2 - 8^2 = 289 - 64 = 225$

Half the chord $= 15$ cm, so the chord is $2 \times 15 = 30$ cm.

Option $15$ cm is only half the chord. Option $18$ cm is $2 \times (17 - 8)$; use Pythagoras' rule, not subtraction. Option $9$ cm is $17 - 8$.
""", 2 * math.isqrt(17 ** 2 - 8 ** 2), [math.isqrt(17 ** 2 - 8 ** 2), 2 * (17 - 8), 17 - 8])

q("easy", "A chord $14$ cm long is $24$ cm from the centre of a circle. Find the radius of the circle.",
  "$25$ cm", ["$31$ cm", "$38$ cm", "$50$ cm"], "B", r"""
The perpendicular from the centre bisects the chord, so half the chord is $7$ cm.

By Pythagoras' rule:

$r^2 = 7^2 + 24^2 = 49 + 576 = 625$

$r = 25$ cm

Option $31$ cm is $7 + 24$, without squaring. Option $38$ cm is $14 + 24$. Option $50$ cm is the diameter.
""", math.isqrt(7 ** 2 + 24 ** 2), [7 + 24, 14 + 24, 2 * math.isqrt(7 ** 2 + 24 ** 2)])

a7, d7 = "Its opposite angles add up to $180^\\circ$", ["Its opposite angles are equal", "Its diagonals are equal", "Its four sides are equal"]
q("easy", "Which statement is true of **every** cyclic quadrilateral?",
  a7, d7, "C", r"""
The four vertices of a cyclic quadrilateral are on a circle. Its opposite angles are in opposite segments, so they always add up to $180^\circ$.

The other statements are true only for some of them:

- Option "Its opposite angles are equal": this is true only when each of those angles is $90^\circ$.
- Option "Its diagonals are equal": this is true for a rectangle, but not for every cyclic quadrilateral.
- Option "Its four sides are equal": a square is cyclic, but four points anywhere on a circle need not be equally spaced.
""", a7, d7, hand=True)

A, B, C, D = on(0), on(82), on(148), on(230)
E = (2 * B[0] - A[0], 2 * B[1] - A[1])
is_(angle(C, B, E), 74)
q("easy", r"$ABCD$ is a cyclic quadrilateral. The side $AB$ is produced to $E$, and $\angle CBE = 74^\circ$. Find $\angle ADC$.",
  r"$74^\circ$", [r"$106^\circ$", r"$148^\circ$", r"$16^\circ$"], "D", r"""
$\angle CBE$ is an **exterior** angle of the cyclic quadrilateral. It is equal to the interior opposite angle, which is $\angle ADC$:

$\angle ADC = 74^\circ$

**Why:** $\angle ABC = 180^\circ - 74^\circ = 106^\circ$, and $\angle ADC = 180^\circ - 106^\circ = 74^\circ$.

Option $106^\circ$ is $\angle ABC$. Option $148^\circ$ is $2 \times 74^\circ$, the rule for the angle at the centre. Option $16^\circ$ is $90^\circ - 74^\circ$.
""", angle(A, D, C), [180 - 74, 2 * 74, 90 - 74])

# ======================= MEDIUM =======================
A, B, C = on(0), on(124), on(250)
is_(angle(O, A, B), 28)
q("medium", r"$A$, $B$ and $C$ are points on a circle with centre $O$, and $C$ is on the major arc $AB$. If $\angle OAB = 28^\circ$, find $\angle ACB$.",
  r"$62^\circ$", [r"$124^\circ$", r"$56^\circ$", r"$28^\circ$"], "A", r"""
$OA = OB$ (radii), so triangle $OAB$ is isosceles and $\angle OBA = 28^\circ$.

$\angle AOB = 180^\circ - 28^\circ - 28^\circ = 124^\circ$

The angle at the centre is twice the angle at the circumference:

$\angle ACB = 124^\circ \div 2 = 62^\circ$

Option $124^\circ$ is $\angle AOB$, which still has to be halved. Option $56^\circ$ is $2 \times 28^\circ$, but $\angle OAB$ is not an angle at the circumference standing on arc $AB$. Option $28^\circ$ is the base angle of triangle $OAB$.
""", angle(A, C, B), [124, 2 * 28, 28])

A, B, C = on(0), on(50), on(134)
is_(angle(A, O, C), 134)
q("medium", r"$A$, $B$ and $C$ are points on a circle with centre $O$. $B$ is on the **minor** arc $AC$, and $\angle AOC = 134^\circ$. Find $\angle ABC$.",
  r"$113^\circ$", [r"$67^\circ$", r"$46^\circ$", r"$226^\circ$"], "B", r"""
$B$ is on the minor arc, so $\angle ABC$ stands on the **major** arc $AC$. Use the reflex angle at the centre:

reflex $\angle AOC = 360^\circ - 134^\circ = 226^\circ$

$\angle ABC = 226^\circ \div 2 = 113^\circ$

Option $67^\circ$ is $134^\circ \div 2$, which is the angle at a point on the major arc. Option $46^\circ$ is $180^\circ - 134^\circ$. Option $226^\circ$ is the reflex angle at the centre, which still has to be halved.
""", angle(A, B, C), [F(134, 2), 180 - 134, 360 - 134])

x = F(180 - 30, 5)
assert (3 * x + 10) + (2 * x + 20) == 180
q("medium", r"In the cyclic quadrilateral $ABCD$, $\angle A = (3x + 10)^\circ$ and $\angle C = (2x + 20)^\circ$. Find $x$.",
  "$30$", ["$10$", "$66$", "$42$"], "C", r"""
$\angle A$ and $\angle C$ are opposite angles of a cyclic quadrilateral, so they add up to $180^\circ$:

$3x + 10 + 2x + 20 = 180$

$5x + 30 = 180$

$5x = 150$, so $x = 30$

**Check:** the angles are $100^\circ$ and $80^\circ$, and $100 + 80 = 180$ ✓

Option $10$ takes the two angles as equal. Option $66$ uses $360^\circ$ as the total. Option $42$ adds $30$ to $180$ instead of subtracting it.
""", x, [20 - 10, F(360 - 30, 5), F(180 + 30, 5)])

q("medium", "A circle has radius $25$ cm. How far from the centre is a chord that is $40$ cm long?",
  "$15$ cm", ["$5$ cm", "$20$ cm", "$30$ cm"], "D", r"""
The line from the centre to the mid-point of the chord is at right angles to the chord. Half the chord is $20$ cm.

By Pythagoras' rule:

$d^2 = 25^2 - 20^2 = 625 - 400 = 225$

$d = 15$ cm

Option $5$ cm is $25 - 20$, without squaring. Option $20$ cm is half the chord. Option $30$ cm doubles the distance; only the half-chord is ever doubled.
""", math.isqrt(25 ** 2 - 20 ** 2), [25 - 20, 20, 2 * math.isqrt(25 ** 2 - 20 ** 2)])

A, B, C, D = on(0), on(80), on(150), on(246)
is_(angle(B, A, C), 35); is_(angle(C, A, D), 48)
q("medium", r"$ABCD$ is a cyclic quadrilateral. $\angle BAC = 35^\circ$ and $\angle CAD = 48^\circ$. Find $\angle BCD$.",
  r"$97^\circ$", [r"$83^\circ$", r"$132^\circ$", r"$145^\circ$"], "A", r"""
The diagonal $AC$ splits $\angle BAD$ into two parts:

$\angle BAD = 35^\circ + 48^\circ = 83^\circ$

$\angle BAD$ and $\angle BCD$ are opposite angles of a cyclic quadrilateral:

$\angle BCD = 180^\circ - 83^\circ = 97^\circ$

Option $83^\circ$ is $\angle BAD$. Option $132^\circ$ subtracts only the $48^\circ$. Option $145^\circ$ subtracts only the $35^\circ$.
""", angle(B, C, D), [35 + 48, 180 - 48, 180 - 35])

A, B, C, D = on(180), on(0), on(64), on(270)
is_(angle(B, A, C), 32)
q("medium", r"$AB$ is a diameter of a circle. $C$ and $D$ are points on the circle on **opposite** sides of $AB$. If $\angle BAC = 32^\circ$, find $\angle ADC$.",
  r"$58^\circ$", [r"$32^\circ$", r"$122^\circ$", r"$90^\circ$"], "B", r"""
$\angle ACB = 90^\circ$ (angle in a semicircle), so in triangle $ABC$:

$\angle ABC = 180^\circ - 90^\circ - 32^\circ = 58^\circ$

$\angle ADC$ and $\angle ABC$ stand on the same chord $AC$, and $B$ and $D$ are on the same side of $AC$. They are angles in the same segment, so

$\angle ADC = \angle ABC = 58^\circ$

Option $32^\circ$ is $\angle BDC$, which stands on arc $BC$ like $\angle BAC$. Option $122^\circ$ is $180^\circ - 58^\circ$, which would need $B$ and $D$ on opposite sides of $AC$. Option $90^\circ$ is $\angle ADB$.
""", angle(A, D, C), [angle(B, D, C), 180 - 58, angle(A, D, B)])

A, B, C, D = on(0), on(110), on(180), on(250)
is_(angle(B, C, D), 110); is_(math.dist(A, B), math.dist(A, D))
q("medium", r"$ABCD$ is a cyclic quadrilateral with $AB = AD$. If $\angle BCD = 110^\circ$, find $\angle ABD$.",
  r"$55^\circ$", [r"$70^\circ$", r"$35^\circ$", r"$110^\circ$"], "C", r"""
Opposite angles of a cyclic quadrilateral add up to $180^\circ$:

$\angle BAD = 180^\circ - 110^\circ = 70^\circ$

$AB = AD$, so triangle $ABD$ is isosceles and $\angle ABD = \angle ADB$:

$\angle ABD = \dfrac{180^\circ - 70^\circ}{2} = 55^\circ$

Option $70^\circ$ is $\angle BAD$. Option $35^\circ$ is half of $70^\circ$; the $70^\circ$ must first be taken from $180^\circ$. Option $110^\circ$ is $\angle ABD + \angle ADB$, which still has to be halved.
""", angle(A, B, D), [70, F(70, 2), 180 - 70])

A, B, C, D = on(0), on(75), on(159), on(230)
X = meet(A, C, B, D)
is_(angle(B, A, C), 42); is_(angle(A, C, D), 65)
q("medium", r"$A$, $B$, $C$ and $D$ are points on a circle, in that order. The chords $AC$ and $BD$ cross at $X$. If $\angle BAC = 42^\circ$ and $\angle ACD = 65^\circ$, find $\angle AXB$.",
  r"$73^\circ$", [r"$107^\circ$", r"$23^\circ$", r"$115^\circ$"], "D", r"""
$\angle ABD$ and $\angle ACD$ stand on the same arc $AD$, so they are equal:

$\angle ABD = 65^\circ$

In triangle $ABX$, the angles at $A$ and $B$ are $42^\circ$ and $65^\circ$:

$\angle AXB = 180^\circ - 42^\circ - 65^\circ = 73^\circ$

Option $107^\circ$ is $\angle BXC$, the angle next to it on the line $AC$. Option $23^\circ$ is $65^\circ - 42^\circ$. Option $115^\circ$ leaves out the $42^\circ$: $180^\circ - 65^\circ$.
""", angle(A, X, B), [angle(B, X, C), 65 - 42, 180 - 65])

x = F(18, 5 - 4)
assert 5 * x == 2 * (2 * x + 9)
q("medium", r"$A$, $B$ and $C$ are points on a circle with centre $O$, and $C$ is on the major arc $AB$. $\angle AOB = (5x)^\circ$ and $\angle ACB = (2x + 9)^\circ$. Find the size of $\angle ACB$.",
  r"$45^\circ$", [r"$18^\circ$", r"$90^\circ$", r"$15^\circ$"], "A", r"""
The angle at the centre is twice the angle at the circumference:

$5x = 2(2x + 9)$

$5x = 4x + 18$, so $x = 18$

$\angle ACB = 2 \times 18 + 9 = 45^\circ$

**Check:** $\angle AOB = 5 \times 18 = 90^\circ$, which is $2 \times 45^\circ$ ✓

Option $18^\circ$ is the value of $x$. Option $90^\circ$ is $\angle AOB$. Option $15^\circ$ takes the two angles as equal, which gives $x = 3$.
""", 2 * x + 9, [x, 5 * x, 2 * F(9, 3) + 9])

q("medium", r"$P$, $Q$ and $R$ are points on a circle, and $PR$ is a diameter. $PQ = 10$ cm and $QR = 24$ cm. Find the **radius** of the circle.",
  "$13$ cm", ["$26$ cm", "$17$ cm", "$34$ cm"], "B", r"""
$PR$ is a diameter, so $\angle PQR = 90^\circ$ (angle in a semicircle).

By Pythagoras' rule:

$PR^2 = 10^2 + 24^2 = 100 + 576 = 676$, so $PR = 26$ cm

The radius is half the diameter: $26 \div 2 = 13$ cm

Option $26$ cm is the diameter. Option $17$ cm is half of $10 + 24$. Option $34$ cm is $10 + 24$.
""", F(math.isqrt(10 ** 2 + 24 ** 2), 2), [math.isqrt(10 ** 2 + 24 ** 2), F(10 + 24, 2), 10 + 24])

y = F(44, 2); y2 = F(180 - 44, 4)
assert 3 * y == y + 44
q("medium", r"$ABCD$ is a cyclic quadrilateral. The side $BC$ is produced to $E$. $\angle BAD = (3y)^\circ$ and $\angle DCE = (y + 44)^\circ$. Find the size of $\angle DCE$.",
  r"$66^\circ$", [r"$22^\circ$", r"$114^\circ$", r"$78^\circ$"], "C", r"""
$\angle DCE$ is an exterior angle of the cyclic quadrilateral, so it is equal to the interior opposite angle, $\angle BAD$:

$y + 44 = 3y$

$2y = 44$, so $y = 22$

$\angle DCE = 22 + 44 = 66^\circ$

**Check:** $\angle BAD = 3 \times 22 = 66^\circ$ ✓

Option $22^\circ$ is the value of $y$. Option $114^\circ$ is $\angle BCD$, the angle next to it. Option $78^\circ$ makes the two angles add up to $180^\circ$, which gives $y = 34$; that rule is for two **interior** opposite angles.
""", y + 44, [y, 180 - (y + 44), y2 + 44])

# ======================= HARD =======================
far, near = math.isqrt(25 ** 2 - 15 ** 2), math.isqrt(25 ** 2 - 24 ** 2)
q("hard", "Two parallel chords of a circle are $30$ cm and $48$ cm long. They are on the **same side** of the centre, and the radius of the circle is $25$ cm. Find the distance between the chords.",
  "$13$ cm", ["$27$ cm", "$9$ cm", "$18$ cm"], "D", r"""
Find the distance of each chord from the centre, using half of each chord:

- $30$ cm chord: $\sqrt{25^2 - 15^2} = \sqrt{400} = 20$ cm
- $48$ cm chord: $\sqrt{25^2 - 24^2} = \sqrt{49} = 7$ cm

They are on the same side of the centre, so **subtract**:

$20 - 7 = 13$ cm

Option $27$ cm adds the distances, which is correct for chords on opposite sides of the centre. Option $9$ cm is $24 - 15$, the difference of the half-chords. Option $18$ cm is $48 - 30$, the difference of the chords.
""", far - near, [far + near, 24 - 15, 48 - 30])

A, B, C, D = on(0), on(114), on(164), on(238)      # arcs AB 114, BC 50, CD 74, DA 122
E = meet(A, B, D, C)
is_(angle(B, E, C), 36); is_(angle(A, B, C), 98)
assert math.dist(A, E) > math.dist(B, E) and math.dist(D, E) > math.dist(C, E)
q("hard", r"$ABCD$ is a cyclic quadrilateral. $AB$ produced and $DC$ produced meet at $E$. If $\angle BEC = 36^\circ$ and $\angle ABC = 98^\circ$, find $\angle BAD$.",
  r"$62^\circ$", [r"$82^\circ$", r"$118^\circ$", r"$46^\circ$"], "A", r"""
$ABE$ is a straight line:

$\angle CBE = 180^\circ - 98^\circ = 82^\circ$

In triangle $BCE$:

$\angle BCE = 180^\circ - 82^\circ - 36^\circ = 62^\circ$

$\angle BCE$ is an exterior angle of the cyclic quadrilateral, so it is equal to the interior opposite angle:

$\angle BAD = 62^\circ$

Option $82^\circ$ is $\angle CBE$, which is equal to $\angle ADC$. Option $118^\circ$ is $\angle BCD$. Option $46^\circ$ uses $98^\circ$ as an angle of triangle $BCE$, $180^\circ - 98^\circ - 36^\circ$.
""", angle(B, A, D), [angle(A, D, C), angle(B, C, D), 180 - 98 - 36])

A, B, C, D, E = [on(72 * i) for i in range(5)]
q("hard", r"A regular pentagon $ABCDE$ has all its vertices on a circle. Find $\angle ACB$.",
  r"$36^\circ$", [r"$72^\circ$", r"$54^\circ$", r"$108^\circ$"], "B", r"""
Let $O$ be the centre. The five equal sides make five equal angles at the centre:

$\angle AOB = 360^\circ \div 5 = 72^\circ$

$\angle ACB$ stands on the same arc $AB$, at the circumference:

$\angle ACB = 72^\circ \div 2 = 36^\circ$

Option $72^\circ$ is the angle at the centre. Option $54^\circ$ is half an interior angle of the pentagon. Option $108^\circ$ is a whole interior angle, such as $\angle ABC$.
""", angle(A, C, B), [angle(A, O, B), angle(A, B, C) / 2, angle(A, B, C)])

A, B, C = on(0), on(60), on(25)
is_(math.dist(A, B), 1)
q("hard", r"$AB$ is a chord of a circle, and its length is equal to the radius. $C$ is a point on the **minor** arc $AB$. Find $\angle ACB$.",
  r"$150^\circ$", [r"$30^\circ$", r"$60^\circ$", r"$120^\circ$"], "C", r"""
Let $O$ be the centre. $OA = OB = AB$, so triangle $OAB$ is equilateral and $\angle AOB = 60^\circ$.

$C$ is on the minor arc, so $\angle ACB$ stands on the major arc. Use the reflex angle:

reflex $\angle AOB = 360^\circ - 60^\circ = 300^\circ$

$\angle ACB = 300^\circ \div 2 = 150^\circ$

Option $30^\circ$ is the angle at a point on the **major** arc. Option $60^\circ$ is $\angle AOB$. Option $120^\circ$ is $180^\circ - 60^\circ$; take the angle at the circumference, $30^\circ$, from $180^\circ$ instead.
""", angle(A, C, B), [F(60, 2), 60, 180 - 60])

side = 6 * math.dist(on(0), on(120))
q("hard", "An equilateral triangle has its three vertices on a circle of radius $6$ cm. Find the length of a side of the triangle.",
  r"$6\sqrt{3}$ cm", [r"$3\sqrt{3}$ cm", r"$6\sqrt{2}$ cm", "$12$ cm"], "D", r"""
Let $O$ be the centre and $AB$ a side. The three equal sides make equal angles at the centre, so $\angle AOB = 360^\circ \div 3 = 120^\circ$.

The perpendicular from $O$ bisects $AB$ at $M$ and also bisects $\angle AOB$, so $\angle AOM = 60^\circ$:

$AM = 6 \sin 60^\circ = 6 \times \dfrac{\sqrt{3}}{2} = 3\sqrt{3}$ cm

$AB = 2 \times 3\sqrt{3} = 6\sqrt{3}$ cm

Option $3\sqrt{3}$ cm is only half the side. Option $6\sqrt{2}$ cm is the side of a **square** in this circle, where the angle at the centre is $90^\circ$. Option $12$ cm is the diameter, which is longer than any other chord.
""", side, [side / 2, 6 * math.dist(on(0), on(90)), 12])

r = F(12 ** 2 + 8 ** 2, 2 * 8)
assert 12 ** 2 + (r - 8) ** 2 == r ** 2
q("hard", "The arch of a bridge is an arc of a circle. The chord across the bottom of the arch is $24$ m long, and the highest point of the arch is $8$ m above the middle of the chord. Find the radius of the circle.",
  "$13$ m", ["$12$ m", "$16$ m", "$10$ m"], "A", r"""
Let the radius be $r$ metres. The centre is $(r - 8)$ m from the chord, and half the chord is $12$ m.

By Pythagoras' rule:

$r^2 = 12^2 + (r - 8)^2$

$r^2 = 144 + r^2 - 16r + 64$

$16r = 208$, so $r = 13$ m

**Check:** $12^2 + 5^2 = 169 = 13^2$ ✓

Option $12$ m is half the chord. That would be the radius only if the arch were a semicircle, $12$ m high. Option $16$ m is $24 - 8$. Option $10$ m is the average of $12$ and $8$.
""", r, [12, 24 - 8, F(12 + 8, 2)])

A, D, B, C = on(180), on(0), on(130), on(80)       # AD is a diameter, AB = BC (arcs of 50 degrees)
is_(math.dist(A, B), math.dist(B, C)); is_(angle(A, D, C), 50)
q("hard", r"$ABCD$ is a cyclic quadrilateral. $AD$ is a diameter of the circle, and $AB = BC$. If $\angle ADC = 50^\circ$, find $\angle BAD$.",
  r"$65^\circ$", [r"$25^\circ$", r"$40^\circ$", r"$115^\circ$"], "B", r"""
**Triangle $ACD$:** $\angle ACD = 90^\circ$ (angle in a semicircle), so $\angle CAD = 180^\circ - 90^\circ - 50^\circ = 40^\circ$.

**Triangle $ABC$:** $\angle ABC = 180^\circ - 50^\circ = 130^\circ$ (opposite angles of a cyclic quadrilateral). $AB = BC$, so $\angle BAC = \dfrac{180^\circ - 130^\circ}{2} = 25^\circ$.

$\angle BAD = 25^\circ + 40^\circ = 65^\circ$

Option $25^\circ$ is $\angle BAC$ only. Option $40^\circ$ is $\angle CAD$ only. Option $115^\circ$ is $\angle BCD$, the angle opposite $\angle BAD$.
""", angle(B, A, D), [angle(B, A, C), angle(C, A, D), angle(B, C, D)])

paper.write(sys.argv[1])
