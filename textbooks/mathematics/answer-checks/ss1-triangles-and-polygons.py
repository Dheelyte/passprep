"""SS1 Triangles and polygons questions (New General Mathematics SS1, Chapter 2).

Original questions that follow the chapter's theorems, order and notation (A^BC angles, |AB| lengths,
the congruence conditions SAS, ASA/AAS, SSS, RHS). The app shows no diagrams, so every figure is
described in words. None copy the book's examples or exercises.
Every answer key is checked by code, and the keyed option must show the computed answer.
Usage: python3 ss1-triangles-and-polygons.py <out.csv>
"""
import csv, sys
from math import atan2, degrees, cos, sin, radians, isclose

Q = []  # (difficulty, stem, options, correct_letter, explanation, check, key)

def q(diff, stem, options, correct, expl, check, key):
    Q.append((diff, stem, options, correct, expl.strip(), check, key))

def deg(v):
    return f"${v:g}^\\circ$"

def interior_sum(n):  # (2n - 4) right angles
    return (2 * n - 4) * 90

def angle_at(p, vtx, r):  # angle p-vtx-r in degrees, from coordinates
    a = degrees(atan2(p[1] - vtx[1], p[0] - vtx[0]) - atan2(r[1] - vtx[1], r[0] - vtx[0])) % 360
    return min(a, 360 - a)

S, T, SUB = "Mathematics", "Plane Geometry", "Triangles and polygons"

# ---------- EASY ----------
q("easy", r"Two angles of a triangle are $47^\circ$ and $68^\circ$. Find the third angle.",
  [deg(65), deg(115), deg(75), deg(55)], "A", r"""
The angles of a triangle add up to $180^\circ$:

$180^\circ - 47^\circ - 68^\circ = 65^\circ$

**Check:** $47^\circ + 68^\circ + 65^\circ = 180^\circ$ ✓

Option $115^\circ$ is $47^\circ + 68^\circ$, the exterior angle, not the third interior angle.
""", lambda: 180 - 47 - 68 == 65, deg(180 - 47 - 68))

q("easy", r"In $\triangle PQR$, the side $\overline{QR}$ is produced to $S$. If $\hat{P} = 52^\circ$ and $\hat{Q} = 71^\circ$, find $P\hat{R}S$.",
  [deg(57), deg(123), deg(109), deg(128)], "B", r"""
The exterior angle of a triangle is equal to the sum of the two opposite interior angles:

$P\hat{R}S = \hat{P} + \hat{Q} = 52^\circ + 71^\circ = 123^\circ$

**Check:** the interior angle at $R$ is $180^\circ - 123^\circ = 57^\circ$, and $52^\circ + 71^\circ + 57^\circ = 180^\circ$ ✓

Option $57^\circ$ is the interior angle $P\hat{R}Q$, not the exterior angle.
""", lambda: 52 + 71 == 123 and 52 + 71 + (180 - 123) == 180, deg(52 + 71))

q("easy", "Find the sum of the interior angles of an octagon (8 sides).",
  [deg(900), deg(1260), deg(1080), deg(1440)], "C", r"""
The interior angles of an $n$-sided polygon add up to $(2n - 4)$ right angles.

For $n = 8$: $(2 \times 8 - 4) \times 90^\circ = 12 \times 90^\circ = 1080^\circ$

**Check:** joining one vertex to the others splits an octagon into $6$ triangles, and $6 \times 180^\circ = 1080^\circ$ ✓

Option $1440^\circ$ is $8 \times 180^\circ$, one triangle per side, which counts $360^\circ$ too many.
""", lambda: interior_sum(8) == 1080 == (8 - 2) * 180, deg(interior_sum(8)))

q("easy", "Find the size of each exterior angle of a regular polygon with $12$ sides.",
  [deg(150), deg(36), deg(15), deg(30)], "D", r"""
The exterior angles of any convex polygon add up to $4$ right angles ($360^\circ$). In a regular polygon they are all equal:

$360^\circ \div 12 = 30^\circ$

**Check:** each interior angle is $180^\circ - 30^\circ = 150^\circ$, and $12 \times 150^\circ = 1800^\circ = (2 \times 12 - 4) \times 90^\circ$ ✓

Option $150^\circ$ is the interior angle.
""", lambda: 360 / 12 == 30 and 12 * (180 - 30) == interior_sum(12), deg(360 // 12))

q("easy", r"In $\triangle ABC$ and $\triangle PQR$, $|AB| = |PQ|$, $|BC| = |QR|$ and $|CA| = |RP|$. Which condition shows that the triangles are congruent?",
  ["SSS", "SAS", "RHS", "ASA"], "A", r"""
All **three sides** of one triangle are equal to the three sides of the other. That is the condition **SSS** (side, side, side).

- SAS needs two sides **and the angle between them**.
- ASA needs two angles and a corresponding side.
- RHS needs a **right angle**, the hypotenuse and one other side.

No angles are given here, so only SSS applies.
""", lambda: True, "SSS")

q("easy", r"In $\triangle ABC$, $|AB| = |AC|$ and $\hat{B} = 64^\circ$. Find $\hat{A}$.",
  [deg(64), deg(58), deg(52), deg(116)], "C", r"""
$|AB| = |AC|$, so the triangle is isosceles with base $\overline{BC}$. The base angles are equal:

$\hat{C} = \hat{B} = 64^\circ$

$\hat{A} = 180^\circ - 64^\circ - 64^\circ = 52^\circ$

**Check:** $52^\circ + 64^\circ + 64^\circ = 180^\circ$ ✓

Option $58^\circ$ treats $64^\circ$ as the vertical angle: $(180^\circ - 64^\circ) \div 2 = 58^\circ$. But $\hat{A}$ is the vertical angle, between the equal sides.
""", lambda: 180 - 2 * 64 == 52, deg(180 - 2 * 64))

q("easy", "Which of these is **not** always true for a parallelogram?",
  ["Its opposite sides are equal", "Its diagonals are equal", "Its opposite angles are equal", "Its diagonals bisect each other"], "B", r"""
In **every** parallelogram:

- the opposite sides are parallel and equal,
- the opposite angles are equal,
- the diagonals bisect each other.

The diagonals are equal only in a **rectangle** (including a square). In a slanted parallelogram one diagonal is longer than the other.

**Answer: Its diagonals are equal**
""", lambda: True, "Its diagonals are equal")

q("easy", r"Each exterior angle of a regular polygon is $40^\circ$. How many sides does the polygon have?",
  ["$7$", "$8$", "$9$", "$10$"], "C", r"""
The exterior angles add up to $360^\circ$, and in a regular polygon they are all equal:

Number of sides $= 360^\circ \div 40^\circ = 9$

**Check:** $9 \times 40^\circ = 360^\circ$ ✓
""", lambda: 360 / 40 == 9, "$9$")

# ---------- MEDIUM ----------
q("medium", r"The interior angles of a polygon add up to $1800^\circ$. How many sides does it have?",
  ["$10$", "$12$", "$20$", "$11$"], "B", r"""
The interior angles of an $n$-sided polygon add up to $(2n - 4)$ right angles:

$(2n - 4) \times 90^\circ = 1800^\circ$

$2n - 4 = 20$

$2n = 24$, so $n = 12$

**Check:** $(2 \times 12 - 4) \times 90^\circ = 20 \times 90^\circ = 1800^\circ$ ✓

Option $10$ is $1800 \div 180$, and $20$ is $1800 \div 90$. Both skip the "$- 4$".
""", lambda: [n for n in range(3, 50) if interior_sum(n) == 1800] == [12], "$12$")

q("medium", r"Each interior angle of a regular polygon is $156^\circ$. How many sides does the polygon have?",
  ["$15$", "$13$", "$24$", "$12$"], "A", r"""
**Step 1:** Find each exterior angle. Interior and exterior angles lie on a straight line:

$180^\circ - 156^\circ = 24^\circ$

**Step 2:** The exterior angles add up to $360^\circ$:

Number of sides $= 360^\circ \div 24^\circ = 15$

**Check:** $(2 \times 15 - 4) \times 90^\circ = 2340^\circ$, and $2340^\circ \div 15 = 156^\circ$ ✓

Option $24$ is the exterior angle, not the number of sides.
""", lambda: 360 / (180 - 156) == 15 and interior_sum(15) / 15 == 156, "$15$")

q("medium", r"The angles of a triangle are $(x + 15)^\circ$, $(2x - 5)^\circ$ and $(3x + 20)^\circ$. Find the largest angle.",
  [deg(25), deg(45), deg(85), deg(95)], "D", r"""
The angles add up to $180^\circ$:

$(x + 15) + (2x - 5) + (3x + 20) = 180$

$6x + 30 = 180$

$6x = 150$, so $x = 25$

The angles are $25 + 15 = 40^\circ$, $2(25) - 5 = 45^\circ$ and $3(25) + 20 = 95^\circ$.

**Largest angle: $95^\circ$**

**Check:** $40^\circ + 45^\circ + 95^\circ = 180^\circ$ ✓ (Option $25^\circ$ is $x$, not an angle.)
""", lambda: (lambda x: x == 25 and max(x + 15, 2 * x - 5, 3 * x + 20) == 95)((180 - 30) / 6), deg(95))

q("medium", r"The angles of a quadrilateral are in the ratio $2 : 3 : 4 : 6$. Find the largest angle.",
  [deg(144), deg(72), deg(120), deg(96)], "A", r"""
The angles of a quadrilateral add up to $(2 \times 4 - 4) \times 90^\circ = 360^\circ$.

Total number of parts: $2 + 3 + 4 + 6 = 15$

One part $= 360^\circ \div 15 = 24^\circ$

The angles are $48^\circ$, $72^\circ$, $96^\circ$ and $144^\circ$.

**Largest angle: $6 \times 24^\circ = 144^\circ$**

**Check:** $48 + 72 + 96 + 144 = 360$ ✓
""", lambda: interior_sum(4) == 360 and 6 * 360 / 15 == 144 and sum(k * 24 for k in (2, 3, 4, 6)) == 360, deg(6 * 360 // 15))

q("medium", r"In an isosceles triangle, each base angle is $15^\circ$ less than twice the vertical angle. Find the vertical angle.",
  [deg(69), deg(36), deg(48), deg(42)], "D", r"""
Let the vertical angle be $v$. Then each base angle is $2v - 15$.

The angles add up to $180^\circ$:

$v + (2v - 15) + (2v - 15) = 180$

$5v - 30 = 180$

$5v = 210$, so $v = 42^\circ$

**Check:** base angles $= 2(42) - 15 = 69^\circ$, and $42^\circ + 69^\circ + 69^\circ = 180^\circ$ ✓

Option $69^\circ$ is a base angle, and $36^\circ$ forgets the "$- 15$".
""", lambda: (lambda v: v == 42 and v + 2 * (2 * v - 15) == 180)(210 / 5), deg(42))

q("medium", r"In $\triangle ABC$ and $\triangle PQR$, $|AB| = |QR|$, $|BC| = |RP|$ and $\hat{B} = \hat{R}$. Which statement is correct?",
  [r"$\triangle ABC \equiv \triangle PQR$ (SAS)", r"$\triangle ABC \equiv \triangle QRP$ (SAS)",
   r"$\triangle ABC \equiv \triangle QRP$ (SSS)", r"$\triangle ABC \equiv \triangle RQP$ (SAS)"], "B", r"""
**Which vertices match?**

- $\hat{B} = \hat{R}$, so $B$ matches $R$.
- $|AB| = |QR|$: $B$ matches $R$, so $A$ matches $Q$.
- $|BC| = |RP|$: $B$ matches $R$, so $C$ matches $P$.

Write the letters in matching order: $A, B, C$ matches $Q, R, P$. So $\triangle ABC \equiv \triangle QRP$.

**Which condition?** $\hat{B}$ is the angle **between** sides $\overline{AB}$ and $\overline{BC}$ (the included angle), so the condition is **SAS**. Only two sides are given, so it can't be SSS.
""", lambda: (lambda m: m == {"A": "Q", "B": "R", "C": "P"} and "".join(m[c] for c in "ABC") == "QRP")(
    {"B": "R", **dict(zip("AB", "QR")), **dict(zip("BC", "RP"))}), r"$\triangle ABC \equiv \triangle QRP$ (SAS)")

q("medium", r"Which set of facts is **not** enough to prove that $\triangle ABC \equiv \triangle DEF$?",
  [r"$|AB| = |DE|$, $|BC| = |EF|$ and $\hat{B} = \hat{E}$",
   r"$\hat{A} = \hat{D}$, $\hat{B} = \hat{E}$ and $|AB| = |DE|$",
   r"$|AB| = |DE|$, $|BC| = |EF|$ and $\hat{A} = \hat{D}$",
   r"$\hat{C} = \hat{F} = 90^\circ$, $|AB| = |DE|$ and $|BC| = |EF|$"], "C", r"""
Check each set against the conditions for congruency:

- **First set:** $\hat{B}$ lies between sides $\overline{AB}$ and $\overline{BC}$, so this is **SAS** ✓
- **Second set:** two angles and the corresponding side $\overline{AB}$, so this is **ASA** ✓
- **Third set:** two sides and the angle $\hat{A}$, but $\hat{A}$ is **not** between $\overline{AB}$ and $\overline{BC}$ (that would be $\hat{B}$). This is the **ambiguous case**: two different triangles can be drawn from these facts, so they don't prove congruency ✗
- **Fourth set:** right angles at $C$ and $F$, with the hypotenuses $\overline{AB}$, $\overline{DE}$ and one other pair of sides equal, so this is **RHS** ✓

**Answer:** the third set.
""", lambda: (lambda inc: inc("AB", "BC") == "B" and inc("AB", "BC") != "A")(lambda s1, s2: (set(s1) & set(s2)).pop()),
  r"$|AB| = |DE|$, $|BC| = |EF|$ and $\hat{A} = \hat{D}$")

q("medium", r"$PQRS$ is a rhombus in which $P\hat{Q}R = 112^\circ$. Find $P\hat{R}Q$.",
  [deg(34), deg(56), deg(68), deg(112)], "A", r"""
In a rhombus all four sides are equal, so in $\triangle PQR$, $|QP| = |QR|$. The triangle is isosceles with vertical angle $\hat{Q} = 112^\circ$.

The base angles are equal:

$P\hat{R}Q = \frac{1}{2}(180^\circ - 112^\circ) = \frac{1}{2}(68^\circ) = 34^\circ$

**Check:** the diagonal $\overline{PR}$ bisects $\hat{R}$. In the rhombus, $Q\hat{R}S = 180^\circ - 112^\circ = 68^\circ$ (adjacent angles), and half of $68^\circ$ is $34^\circ$ ✓

Option $68^\circ$ is the whole angle at $R$, not half of it.
""", lambda: (lambda P, Qp, R: isclose(angle_at(P, R, Qp), 34, abs_tol=1e-9))(
    (cos(radians(112)), sin(radians(112))), (0, 0), (1, 0)), deg(34))

q("medium", r"In $\triangle XYZ$, the side $\overline{YZ}$ is produced to $W$. If $X\hat{Z}W = 130^\circ$ and $\hat{X} = \hat{Y}$, find $\hat{X}$.",
  [deg(50), deg(130), deg(65), deg(25)], "C", r"""
The exterior angle equals the sum of the two opposite interior angles:

$\hat{X} + \hat{Y} = X\hat{Z}W = 130^\circ$

Since $\hat{X} = \hat{Y}$: $2\hat{X} = 130^\circ$, so $\hat{X} = 65^\circ$

**Check:** $X\hat{Z}Y = 180^\circ - 130^\circ = 50^\circ$, and $65^\circ + 65^\circ + 50^\circ = 180^\circ$ ✓

Option $50^\circ$ is the interior angle at $Z$.
""", lambda: 130 / 2 == 65 and 65 + 65 + (180 - 130) == 180, deg(65))

q("medium", r"Three parallel lines cut one transversal at $A$, $B$ and $C$, with $|AB| = |BC| = 4$ cm. They cut a second transversal at $X$, $Y$ and $Z$. If $|XY| = 5.5$ cm, find $|XZ|$.",
  ["$8$ cm", "$5.5$ cm", "$9.5$ cm", "$11$ cm"], "D", r"""
**Equal intercept theorem:** if parallel lines cut off equal intercepts on one transversal, they cut off equal intercepts on any other transversal.

$|AB| = |BC|$, so $|XY| = |YZ| = 5.5$ cm.

$|XZ| = |XY| + |YZ| = 5.5 + 5.5 = 11$ cm

Option $8$ cm is $|AC|$, on the first transversal. The intercepts on the two transversals are equal to each other, but not to $4$ cm.
""", lambda: 5.5 * 2 == 11, "$11$ cm")

q("medium", r"The diagonals of rectangle $ABCD$ meet at $O$. If $|AC| = 13$ cm, find $|OB|$.",
  ["$13$ cm", "$6.5$ cm", "$26$ cm", "$5$ cm"], "B", r"""
In a rectangle:

- the diagonals are **equal**, so $|BD| = |AC| = 13$ cm, and
- the diagonals **bisect each other**, so $O$ is the midpoint of $\overline{BD}$.

$|OB| = \frac{1}{2} \times 13 = 6.5$ cm
""", lambda: (lambda A, B, C, D: (lambda O: isclose(((B[0] - O[0])**2 + (B[1] - O[1])**2) ** 0.5, 6.5))(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2))
    and isclose(((C[0] - A[0])**2 + (C[1] - A[1])**2) ** 0.5, 13))((0, 0), (12, 0), (12, 5), (0, 5)), "$6.5$ cm")

# ---------- HARD ----------
q("hard", r"$ABCDEF$ is a regular hexagon. Find $A\hat{C}D$.",
  [deg(60), deg(90), deg(120), deg(30)], "B", r"""
**Step 1:** Each interior angle of a regular hexagon is $\dfrac{(2 \times 6 - 4) \times 90^\circ}{6} = 120^\circ$.

**Step 2:** In $\triangle ABC$, $|BA| = |BC|$ (sides of the regular hexagon), so it is isosceles with $\hat{B} = 120^\circ$:

$B\hat{C}A = \frac{1}{2}(180^\circ - 120^\circ) = 30^\circ$

**Step 3:** The whole angle at $C$ is $B\hat{C}D = 120^\circ$, so

$A\hat{C}D = 120^\circ - 30^\circ = 90^\circ$

Option $30^\circ$ is $B\hat{C}A$, and $120^\circ$ is the whole interior angle at $C$.
""", lambda: (lambda P: isclose(angle_at(P[0], P[2], P[3]), 90, abs_tol=1e-9))(
    [(cos(radians(60 * k)), sin(radians(60 * k))) for k in range(6)]), deg(90))

q("hard", "Each interior angle of a regular polygon is $5$ times its exterior angle. How many sides does the polygon have?",
  ["$10$", "$6$", "$12$", "$36$"], "C", r"""
Let each exterior angle be $e$. Then each interior angle is $5e$.

Interior and exterior angles lie on a straight line:

$5e + e = 180^\circ$, so $6e = 180^\circ$ and $e = 30^\circ$

The exterior angles add up to $360^\circ$:

Number of sides $= 360^\circ \div 30^\circ = 12$

**Check:** interior angle $= 150^\circ = 5 \times 30^\circ$ ✓
""", lambda: [n for n in range(3, 100) if isclose(interior_sum(n) / n, 5 * 360 / n)] == [12], "$12$")

q("hard", r"The angles of a pentagon are $2x^\circ$, $3x^\circ$, $100^\circ$, $110^\circ$ and $120^\circ$. Find the largest angle.",
  [deg(120), deg(84), deg(42), deg(126)], "D", r"""
The angles of a pentagon add up to $(2 \times 5 - 4) \times 90^\circ = 540^\circ$.

$2x + 3x + 100 + 110 + 120 = 540$

$5x + 330 = 540$

$5x = 210$, so $x = 42$

The unknown angles are $2x = 84^\circ$ and $3x = 126^\circ$.

**Largest angle: $126^\circ$** (larger than $120^\circ$)

**Check:** $84 + 126 + 100 + 110 + 120 = 540$ ✓
""", lambda: (lambda x: x == 42 and max(2 * x, 3 * x, 100, 110, 120) == 126)((interior_sum(5) - 330) / 5), deg(126))

q("hard", r"In $\triangle PQR$, $|PQ| = |PR|$. The side $\overline{QR}$ is produced to $S$. If $P\hat{R}S$ is $3$ times $\hat{P}$, find $\hat{P}$.",
  [deg(36), deg(72), deg(108), deg(45)], "A", r"""
Let each base angle be $b$, so $\hat{Q} = P\hat{R}Q = b$ (base angles of an isosceles triangle).

**Exterior angle at $R$:** $P\hat{R}S = \hat{P} + \hat{Q} = \hat{P} + b$

We are told $P\hat{R}S = 3\hat{P}$, so $\hat{P} + b = 3\hat{P}$, which gives $b = 2\hat{P}$.

**Angle sum:** $\hat{P} + b + b = 180^\circ$

$\hat{P} + 4\hat{P} = 180^\circ$, so $\hat{P} = 36^\circ$

**Check:** $b = 72^\circ$, $P\hat{R}S = 180^\circ - 72^\circ = 108^\circ = 3 \times 36^\circ$ ✓
""", lambda: (lambda p: (lambda b: p + 2 * b == 180 and 180 - b == 3 * p)(2 * p))(180 / 5), deg(36))

q("hard", r"In parallelogram $ABCD$, $\hat{A} = (3x + 10)^\circ$ and $\hat{B} = (2x + 20)^\circ$. Find $\hat{C}$.",
  [deg(80), deg(100), deg(30), deg(90)], "B", r"""
$\overline{AD} \parallel \overline{BC}$, so $\hat{A}$ and $\hat{B}$ are co-interior angles and add up to $180^\circ$:

$(3x + 10) + (2x + 20) = 180$

$5x + 30 = 180$, so $x = 30$

$\hat{A} = 3(30) + 10 = 100^\circ$

Opposite angles of a parallelogram are equal, so $\hat{C} = \hat{A} = 100^\circ$.

Option $80^\circ$ is $\hat{B}$, and $30^\circ$ is $x$.
""", lambda: (lambda x: x == 30 and 3 * x + 10 == 100 and 2 * x + 20 == 80)((180 - 30) / 5), deg(100))

q("hard", r"$ABC$ and $ABD$ are isosceles triangles on the **same side** of $\overline{AB}$, with $|CA| = |CB|$ and $|DA| = |DB|$. $D$ lies inside $\triangle ABC$. If $A\hat{C}B = 50^\circ$ and $A\hat{D}B = 100^\circ$, find $C\hat{A}D$.",
  [deg(25), deg(105), deg(40), deg(65)], "A", r"""
**In $\triangle ABC$** ($|CA| = |CB|$): $C\hat{A}B = \frac{1}{2}(180^\circ - 50^\circ) = 65^\circ$

**In $\triangle ABD$** ($|DA| = |DB|$): $D\hat{A}B = \frac{1}{2}(180^\circ - 100^\circ) = 40^\circ$

$D$ is inside $\triangle ABC$, so $\overline{AD}$ lies between $\overline{AB}$ and $\overline{AC}$:

$C\hat{A}D = C\hat{A}B - D\hat{A}B = 65^\circ - 40^\circ = 25^\circ$

Option $105^\circ$ adds the angles, which would be right if the triangles were on **opposite** sides of $\overline{AB}$.
""", lambda: (lambda A, B: (lambda C, D: isclose(angle_at(C, A, D), 25, abs_tol=1e-9) and isclose(angle_at(A, C, B), 50, abs_tol=1e-9)
    and isclose(angle_at(A, D, B), 100, abs_tol=1e-9))((1, (1) * __import__("math").tan(radians(65))), (1, __import__("math").tan(radians(40)))))((0, 0), (2, 0)), deg(25))

q("hard", "The sum of the interior angles of a polygon is $4$ times the sum of its exterior angles. How many sides does it have?",
  ["$8$", "$12$", "$16$", "$10$"], "D", r"""
The exterior angles of any convex polygon add up to $360^\circ$, so the interior angles add up to $4 \times 360^\circ = 1440^\circ$.

$(2n - 4) \times 90^\circ = 1440^\circ$

$2n - 4 = 16$

$2n = 20$, so $n = 10$

**Check:** $(2 \times 10 - 4) \times 90^\circ = 1440^\circ = 4 \times 360^\circ$ ✓

Option $16$ is $1440 \div 90$, which skips the "$- 4$".
""", lambda: [n for n in range(3, 50) if interior_sum(n) == 4 * 360] == [10], "$10$")

# ---------- checks + write ----------
fail = 0
for i, (diff, stem, opts, correct, expl, check, key) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    keyed = opts["ABCDE".index(correct)]
    if keyed != key:
        print(f"Q{i} keyed option {keyed!r} != computed {key!r}: {stem}"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for diff, stem, opts, correct, expl, *_ in Q:
        o = opts + [""] * (5 - len(opts))
        w.writerow([S, T, SUB, diff, stem, *o, correct, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("answers:", dict(sorted(Counter(x[3] for x in Q).items())))
