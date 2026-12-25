"""SS1 Angles and parallel lines questions (WAEC syllabus, Plane Geometry).

New General Mathematics SS1 has no chapter on this topic, so the scope comes from the WAEC syllabus:
angles at a point and on a straight line, vertically opposite angles, corresponding, alternate and
co-interior angles, and the intercept theorem. Figures are described in words, because the app
shows no diagrams.
All questions are original.

Checks: see mcq.py. Harder figures are also built with coordinates and the angle is measured.
Usage: python3 ss1-angles-and-parallel-lines.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Plane Geometry")
def q(diff, *rest, **kw): paper.q(diff, "Angles and parallel lines", *rest, **kw)

def angle(a, v, b):
    """The angle avb, up to 180 degrees."""
    t = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]) - math.atan2(b[1] - v[1], b[0] - v[0])) % 360
    return min(t, 360 - t)

def meet(p, dp, r, dr):
    """Where the line from p at dp degrees meets the line from r at dr degrees."""
    a, b = [(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in (dp, dr)]
    det = a[0] * -b[1] + a[1] * b[0]
    t = ((r[0] - p[0]) * -b[1] + (r[1] - p[1]) * b[0]) / det
    return (p[0] + t * a[0], p[1] + t * a[1])

# ======================= EASY =======================
q("easy", r"Two angles are side by side on a straight line. One of them is $63^\circ$. Find the other.",
  r"$117^\circ$", [r"$27^\circ$", r"$297^\circ$", r"$63^\circ$"], "A", r"""
Adjacent angles on a straight line add up to $180^\circ$:

$180^\circ - 63^\circ = 117^\circ$

Option $27^\circ$ uses $90^\circ$ as the total. Option $297^\circ$ uses $360^\circ$, which is the total at a **point**. Option $63^\circ$ takes the two angles as equal; that is true of vertically opposite angles.
""", 180 - 63, [90 - 63, 360 - 63, 63])

q("easy", r"Four angles meet at a point and fill the space around it. Three of them are $95^\circ$, $110^\circ$ and $80^\circ$. Find the fourth angle.",
  r"$75^\circ$", [r"$285^\circ$", r"$155^\circ$", r"$95^\circ$"], "B", r"""
Angles at a point add up to $360^\circ$.

$95^\circ + 110^\circ + 80^\circ = 285^\circ$

$360^\circ - 285^\circ = 75^\circ$

Option $285^\circ$ is the sum of the three given angles. Option $155^\circ$ leaves out the $80^\circ$ angle: $360^\circ - 95^\circ - 110^\circ$. Option $95^\circ$ is the average of the three given angles.
""", 360 - 95 - 110 - 80, [95 + 110 + 80, 360 - 95 - 110, F(285, 3)])

q("easy", r"Two straight lines $AB$ and $CD$ cross at $O$. If $\angle AOC = 48^\circ$, find $\angle BOD$.",
  r"$48^\circ$", [r"$132^\circ$", r"$42^\circ$", r"$312^\circ$"], "C", r"""
$\angle AOC$ and $\angle BOD$ are **vertically opposite** angles, so they are equal:

$\angle BOD = 48^\circ$

Option $132^\circ$ is $\angle BOC$ or $\angle AOD$, the angles next to $\angle AOC$ on a straight line. Option $42^\circ$ is $90^\circ - 48^\circ$. Option $312^\circ$ is $360^\circ - 48^\circ$, the sum of the other three angles.
""", 48, [180 - 48, 90 - 48, 360 - 48])

a4, d4 = "Co-interior angles", ["Corresponding angles", "Alternate angles", "Vertically opposite angles"]
q("easy", r"A straight line cuts two parallel lines, but not at right angles. Which pair of angles adds up to $180^\circ$ and is **not** equal?",
  a4, d4, "D", r"""
Co-interior angles are between the parallel lines, on the **same side** of the line that cuts them. They add up to $180^\circ$.

The other pairs are always equal here:

- Option "Corresponding angles": equal; they are in the same position at each parallel line (an F shape).
- Option "Alternate angles": equal; they are on opposite sides of the cutting line (a Z shape).
- Option "Vertically opposite angles": equal; they are opposite each other where two lines cross (an X shape).
""", a4, d4, hand=True)

q("easy", r"Find the complement of $37^\circ$.",
  r"$53^\circ$", [r"$143^\circ$", r"$323^\circ$", r"$37^\circ$"], "A", r"""
**Complementary** angles add up to $90^\circ$:

$90^\circ - 37^\circ = 53^\circ$

Option $143^\circ$ is the **supplement**, because supplementary angles add up to $180^\circ$. Option $323^\circ$ subtracts from $360^\circ$. Option $37^\circ$ is the angle itself.
""", 90 - 37, [180 - 37, 360 - 37, 37])

q("easy", r"A straight line cuts two parallel lines. One of the angles at the first parallel line is $72^\circ$. What is the size of the corresponding angle at the second parallel line?",
  r"$72^\circ$", [r"$108^\circ$", r"$18^\circ$", r"$36^\circ$"], "B", r"""
Corresponding angles are in the same position at each parallel line. When the lines are parallel, corresponding angles are **equal**.

So the angle is $72^\circ$.

Option $108^\circ$ is the size of the **co-interior** angle or of the angle next to it on the line, $180^\circ - 72^\circ$. Option $18^\circ$ is $90^\circ - 72^\circ$. Option $36^\circ$ is half of $72^\circ$.
""", 72, [180 - 72, 90 - 72, F(72, 2)])

q("easy", r"$PQ$ and $RS$ are parallel lines cut by a straight line. Two co-interior angles are formed. If one of them is $115^\circ$, find the other.",
  r"$65^\circ$", [r"$115^\circ$", r"$25^\circ$", r"$245^\circ$"], "C", r"""
Co-interior angles between parallel lines add up to $180^\circ$:

$180^\circ - 115^\circ = 65^\circ$

Option $115^\circ$ takes them as equal, which is true of corresponding and alternate angles. Option $25^\circ$ is $115^\circ - 90^\circ$. Option $245^\circ$ is $360^\circ - 115^\circ$.
""", 180 - 115, [115, 115 - 90, 360 - 115])

q("easy", r"$\angle AOB = 130^\circ$. Find the size of the reflex angle $AOB$.",
  r"$230^\circ$", [r"$50^\circ$", r"$310^\circ$", r"$130^\circ$"], "D", r"""
The angle and the reflex angle together make a full turn, $360^\circ$:

$360^\circ - 130^\circ = 230^\circ$

A reflex angle is between $180^\circ$ and $360^\circ$ ✓

Option $50^\circ$ subtracts from $180^\circ$; it is acute, not reflex. Option $310^\circ$ adds $180^\circ$. Option $130^\circ$ is the obtuse angle that was given.
""", 360 - 130, [180 - 130, 130 + 180, 130])

# ======================= MEDIUM =======================
q("medium", r"Two adjacent angles on a straight line are $(3x)^\circ$ and $(2x + 30)^\circ$. Find $x$.",
  "$30$", ["$66$", "$12$", "$42$"], "A", r"""
The two angles add up to $180^\circ$:

$3x + 2x + 30 = 180$

$5x = 150$, so $x = 30$

**Check:** the angles are $90^\circ$ and $90^\circ$ ✓

Option $66$ uses $360^\circ$ as the total. Option $12$ uses $90^\circ$ as the total. Option $42$ adds $30$ to $180$ instead of subtracting it.
""", F(180 - 30, 5), [F(360 - 30, 5), F(90 - 30, 5), F(180 + 30, 5)])

q("medium", r"Four angles at a point are $x^\circ$, $2x^\circ$, $3x^\circ$ and $4x^\circ$, and they make a full turn. Find the largest angle.",
  r"$144^\circ$", [r"$36^\circ$", r"$72^\circ$", r"$108^\circ$"], "B", r"""
Angles at a point add up to $360^\circ$:

$x + 2x + 3x + 4x = 360$

$10x = 360$, so $x = 36$

The largest angle is $4 \times 36^\circ = 144^\circ$.

Option $36^\circ$ is the smallest angle, $x$. Option $72^\circ$ uses $180^\circ$ as the total, which gives $x = 18$. Option $108^\circ$ is $3x$, the second largest.
""", 4 * F(360, 10), [F(360, 10), 4 * F(180, 10), 3 * F(360, 10)])

x = F(35 + 15, 4 - 2)
assert 4 * x - 15 == 2 * x + 35
q("medium", r"A straight line cuts two parallel lines. Two **alternate** angles are $(4x - 15)^\circ$ and $(2x + 35)^\circ$. Find the size of each angle.",
  r"$85^\circ$", [r"$25^\circ$", r"$95^\circ$", r"$50^\circ$"], "C", r"""
Alternate angles between parallel lines are equal:

$4x - 15 = 2x + 35$

$2x = 50$, so $x = 25$

Each angle is $4 \times 25 - 15 = 85^\circ$.

**Check:** $2 \times 25 + 35 = 85$ ✓

Option $25^\circ$ is the value of $x$, not the angle. Option $95^\circ$ is the angle next to it on a straight line, $180^\circ - 85^\circ$. Option $50^\circ$ is the value of $2x$.
""", 4 * x - 15, [x, 180 - (4 * x - 15), 2 * x])

q("medium", r"A straight line cuts two parallel lines. Two **co-interior** angles are $(2x + 25)^\circ$ and $(3x + 15)^\circ$. Find $x$.",
  "$28$", ["$10$", "$64$", "$44$"], "D", r"""
Co-interior angles between parallel lines add up to $180^\circ$:

$2x + 25 + 3x + 15 = 180$

$5x + 40 = 180$

$5x = 140$, so $x = 28$

**Check:** the angles are $81^\circ$ and $99^\circ$, and $81 + 99 = 180$ ✓

Option $10$ takes the two angles as equal. Option $64$ uses $360^\circ$ as the total. Option $44$ adds $40$ to $180$ instead of subtracting it.
""", F(180 - 40, 5), [25 - 15, F(360 - 40, 5), F(180 + 40, 5)])

B, D = (0, 1), (0, 0)                      # A and C are to the right; AB and CD are horizontal
E = meet(B, -40, D, 35)
assert E[0] > 0 and 0 < E[1] < 1
q("medium", r"$AB$ is parallel to $CD$. $E$ is a point between the two lines, and it is joined to $B$ and to $D$. $A$, $C$ and $E$ are all on the same side of the line $BD$. If $\angle ABE = 40^\circ$ and $\angle CDE = 35^\circ$, find $\angle BED$, the one that is less than $180^\circ$.",
  r"$75^\circ$", [r"$105^\circ$", r"$5^\circ$", r"$285^\circ$"], "A", r"""
Draw a line through $E$ parallel to $AB$ and $CD$. It splits $\angle BED$ into two parts:

- the upper part is alternate to $\angle ABE$, so it is $40^\circ$
- the lower part is alternate to $\angle CDE$, so it is $35^\circ$

$\angle BED = 40^\circ + 35^\circ = 75^\circ$

Option $105^\circ$ is $180^\circ - 75^\circ$. Option $5^\circ$ subtracts the two angles instead of adding them. Option $285^\circ$ is the reflex angle at $E$.
""", angle(B, E, D), [180 - 75, 40 - 35, 360 - 75])

q("medium", "Two angles are supplementary. One is $4$ times the other. Find the **smaller** angle.",
  r"$36^\circ$", [r"$144^\circ$", r"$45^\circ$", r"$18^\circ$"], "B", r"""
Supplementary angles add up to $180^\circ$. Let the smaller angle be $x$:

$x + 4x = 180^\circ$

$5x = 180^\circ$, so $x = 36^\circ$

**Check:** $4 \times 36^\circ = 144^\circ$, and $36^\circ + 144^\circ = 180^\circ$ ✓

Option $144^\circ$ is the larger angle. Option $45^\circ$ divides $180^\circ$ by $4$ instead of $5$. Option $18^\circ$ uses $90^\circ$, which is for **complementary** angles.
""", F(180, 5), [4 * F(180, 5), F(180, 4), F(90, 5)])

sol = [a for a in range(1, 90) if 180 - a == 4 * (90 - a)]
assert len(sol) == 1
q("medium", "The supplement of an angle is $4$ times its complement. Find the angle.",
  r"$60^\circ$", [r"$30^\circ$", r"$120^\circ$", r"$36^\circ$"], "C", r"""
Let the angle be $x$. Its supplement is $180^\circ - x$ and its complement is $90^\circ - x$.

$180 - x = 4(90 - x)$

$180 - x = 360 - 4x$

$3x = 180$, so $x = 60^\circ$

**Check:** the supplement is $120^\circ$, the complement is $30^\circ$, and $4 \times 30 = 120$ ✓

Option $30^\circ$ is the complement of the angle. Option $120^\circ$ is the supplement. Option $36^\circ$ makes the supplement $4$ times the **angle**, instead of $4$ times the complement.
""", sol[0], [90 - sol[0], 180 - sol[0], F(180, 5)])

q("medium", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. If $\angle BAC = 62^\circ$ and $\angle ADE = 48^\circ$, find $\angle ACB$.",
  r"$70^\circ$", [r"$48^\circ$", r"$62^\circ$", r"$110^\circ$"], "D", r"""
$DE$ is parallel to $BC$, so corresponding angles are equal:

$\angle ABC = \angle ADE = 48^\circ$

The angles of triangle $ABC$ add up to $180^\circ$:

$\angle ACB = 180^\circ - 62^\circ - 48^\circ = 70^\circ$

Option $48^\circ$ is $\angle ABC$. Option $62^\circ$ is $\angle BAC$. Option $110^\circ$ is $62^\circ + 48^\circ$, which still has to be taken from $180^\circ$.
""", 180 - 62 - 48, [48, 62, 62 + 48])

q("medium", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. If $AD = 6$ cm, $DB = 4$ cm and $AE = 9$ cm, find $EC$.",
  "$6$ cm", ["$13.5$ cm", "$7$ cm", "$3.6$ cm"], "A", r"""
**Intercept theorem:** a line parallel to one side of a triangle divides the other two sides in the same ratio.

$\dfrac{AD}{DB} = \dfrac{AE}{EC}$

$\dfrac{6}{4} = \dfrac{9}{EC}$

$EC = \dfrac{9 \times 4}{6} = 6$ cm

Option $13.5$ cm uses the ratio upside down, $\frac{9 \times 6}{4}$. Option $7$ cm subtracts $2$ because $DB$ is $2$ cm shorter than $AD$; use ratios, not differences. Option $3.6$ cm uses $AB = 10$ cm in place of $AD$, $\frac{9 \times 4}{10}$.
""", F(9 * 4, 6), [F(9 * 6, 4), 9 - (6 - 4), F(9 * 4, 10)])

q("medium", "Through what angle does the minute hand of a clock turn in 25 minutes?",
  r"$150^\circ$", [r"$12.5^\circ$", r"$125^\circ$", r"$25^\circ$"], "B", r"""
The minute hand turns through $360^\circ$ in $60$ minutes, which is $6^\circ$ each minute.

In $25$ minutes: $25 \times 6^\circ = 150^\circ$

Option $12.5^\circ$ is the angle turned by the **hour** hand, $0.5^\circ$ each minute. Option $125^\circ$ uses $5^\circ$ for each minute. Option $25^\circ$ uses $1^\circ$ for each minute.
""", F(360, 60) * 25, [F(30, 60) * 25, 5 * 25, 25])

q("medium", r"Two straight lines $AB$ and $CD$ cross at $O$. $\angle AOC = 76^\circ$, and $OE$ bisects $\angle AOC$. Find $\angle EOB$, the one that is less than $180^\circ$.",
  r"$142^\circ$", [r"$104^\circ$", r"$38^\circ$", r"$218^\circ$"], "C", r"""
$OE$ cuts $\angle AOC$ into two equal parts:

$\angle AOE = 76^\circ \div 2 = 38^\circ$

$AOB$ is a straight line, so

$\angle EOB = 180^\circ - 38^\circ = 142^\circ$

Option $104^\circ$ is $\angle COB$, which is $180^\circ - 76^\circ$. Option $38^\circ$ is $\angle AOE$. Option $218^\circ$ is $180^\circ + 38^\circ$, the reflex angle $EOB$.
""", 180 - F(76, 2), [180 - 76, F(76, 2), 180 + F(76, 2)])

# ======================= HARD =======================
E = meet(B, 180 + 50, D, 120)              # 130 below BA (to the left) and 120 above DC (to the left)
assert E[0] < 0 and 0 < E[1] < 1 and abs(angle((9, 1), B, E) - 130) < 1e-9 and abs(angle((9, 0), D, E) - 120) < 1e-9
q("hard", r"$AB$ is parallel to $CD$. $E$ is a point between the two lines, and it is joined to $B$ and to $D$. $A$ and $C$ are on one side of the line $BD$, and $E$ is on the other side. If $\angle ABE = 130^\circ$ and $\angle CDE = 120^\circ$, find $\angle BED$, the one that is less than $180^\circ$.",
  r"$110^\circ$", [r"$250^\circ$", r"$10^\circ$", r"$70^\circ$"], "D", r"""
Draw a line through $E$ parallel to $AB$ and $CD$, going towards $A$ and $C$. It splits $\angle BED$ into two parts, and each part is **co-interior** with one of the given angles:

- upper part: $180^\circ - 130^\circ = 50^\circ$
- lower part: $180^\circ - 120^\circ = 60^\circ$

$\angle BED = 50^\circ + 60^\circ = 110^\circ$

**Check:** the three angles add up to $130 + 120 + 110 = 360^\circ$ ✓

Option $250^\circ$ adds the two given angles, as if they were alternate angles. Option $10^\circ$ subtracts them. Option $70^\circ$ is $180^\circ - 110^\circ$.
""", angle(B, E, D), [130 + 120, 130 - 120, 180 - 110])

for t in (50, 77, 120):                    # P at the top, Q below; the cutting line slopes at t degrees
    Q = (0, 0); P = meet(Q, t, (0, 1), 0)
    R = meet(P, -(180 - t) / 2, Q, t / 2)
    assert abs(angle(P, R, Q) - 90) < 1e-9
q("hard", r"Two parallel lines are cut by a straight line at $P$ and $Q$. The bisectors of a pair of co-interior angles at $P$ and $Q$ meet at $R$. Find $\angle PRQ$.",
  r"$90^\circ$", [r"$45^\circ$", r"$180^\circ$", r"$60^\circ$"], "A", r"""
Let the co-interior angles be $2a$ and $2b$. They add up to $180^\circ$:

$2a + 2b = 180^\circ$, so $a + b = 90^\circ$

In triangle $PRQ$, the angles at $P$ and $Q$ are $a$ and $b$:

$\angle PRQ = 180^\circ - (a + b) = 180^\circ - 90^\circ = 90^\circ$

This is true for **any** line that cuts the parallel lines.

Option $45^\circ$ halves the right angle again. Option $180^\circ$ is the sum of the two co-interior angles. Option $60^\circ$ takes triangle $PRQ$ as equilateral, but nothing says that its sides are equal.
""", angle(P, R, Q), [F(90, 2), 180, F(180, 3)])

xx = F(80 + (180 - 80), 5); yy = 80 - 2 * xx
assert 2 * xx + yy == 80 and 3 * xx - yy == 100
xe = F(160, 5)
q("hard", r"A straight line cuts two parallel lines, and one of the angles between the parallel lines is $80^\circ$. The angle **alternate** to it is $(2x + y)^\circ$, and the angle **co-interior** with it is $(3x - y)^\circ$. Find $y$.",
  "$8$", ["$36$", "$16$", "$152$"], "B", r"""
- Alternate angles are equal: $2x + y = 80$ … (1)
- Co-interior angles add up to $180^\circ$: $3x - y = 180 - 80 = 100$ … (2)

Add (1) and (2): $5x = 180$, so $x = 36$

From (1): $y = 80 - 72 = 8$

**Check:** $3 \times 36 - 8 = 100$ ✓

Option $36$ is the value of $x$. Option $16$ takes the co-interior angles as equal, so that $3x - y = 80$. Option $152$ adds $72$ to $80$ instead of subtracting it.
""", yy, [xx, 80 - 2 * xe, 80 + 2 * xx])

Bq, Cq = (0, 0), (1, 0)
Aq = meet(Bq, 54, Cq, 180 - 66)
Dq = meet(Aq, 180 + 54 + 30, Bq, 0)
assert 0 < Dq[0] < 1 and abs(angle(Bq, Aq, Dq) - angle(Dq, Aq, Cq)) < 1e-9
q("hard", r"A line $PAQ$ passes through the corner $A$ of triangle $ABC$ and is parallel to $BC$, with $P$ on the same side as $B$. $\angle PAB = 54^\circ$ and $\angle QAC = 66^\circ$. The bisector of $\angle BAC$ meets $BC$ at $D$. Find $\angle ADC$.",
  r"$84^\circ$", [r"$96^\circ$", r"$60^\circ$", r"$30^\circ$"], "C", r"""
$PAQ$ is a straight line:

$\angle BAC = 180^\circ - 54^\circ - 66^\circ = 60^\circ$

The bisector makes $\angle DAC = 30^\circ$.

$PQ$ is parallel to $BC$, so alternate angles are equal: $\angle ACB = \angle QAC = 66^\circ$

In triangle $ADC$: $\angle ADC = 180^\circ - 30^\circ - 66^\circ = 84^\circ$

Option $96^\circ$ is $\angle ADB$, the angle next to it on $BC$. Option $60^\circ$ is $\angle BAC$. Option $30^\circ$ is $\angle DAC$.
""", angle(Aq, Dq, Cq), [angle(Aq, Dq, Bq), 60, 30])

mh, hh = 40 * 6, F(3 * 30) + F(40, 2)
q("hard", "What is the angle between the hour hand and the minute hand of a clock at 3:40? Give the angle that is less than $180^\\circ$.",
  r"$130^\circ$", [r"$150^\circ$", r"$230^\circ$", r"$110^\circ$"], "D", r"""
Measure each angle clockwise from $12$:

- **Minute hand:** $40 \times 6^\circ = 240^\circ$
- **Hour hand:** it turns $30^\circ$ each hour and $0.5^\circ$ each minute, so it is at $3 \times 30^\circ + 40 \times 0.5^\circ = 110^\circ$

Angle between them $= 240^\circ - 110^\circ = 130^\circ$

Option $150^\circ$ leaves the hour hand exactly at $3$, but it has moved on in the $40$ minutes. Option $230^\circ$ is the reflex angle, $360^\circ - 130^\circ$. Option $110^\circ$ is the position of the hour hand only.
""", mh - hh, [mh - 90, 360 - (mh - hh), hh])

x = F(4 * 3, 6 - 4)
assert x / (x + 3) == F(4, 6)
q("hard", r"In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. $AD = x$ cm, $DB = (x + 3)$ cm, $AE = 4$ cm and $EC = 6$ cm. Find the length of $AB$.",
  "$15$ cm", ["$6$ cm", "$9$ cm", "$12$ cm"], "A", r"""
By the intercept theorem:

$\dfrac{AD}{DB} = \dfrac{AE}{EC}$

$\dfrac{x}{x + 3} = \dfrac{4}{6}$

$6x = 4x + 12$, so $x = 6$

$AD = 6$ cm and $DB = 9$ cm, so $AB = 6 + 9 = 15$ cm

**Check:** $\frac{6}{9} = \frac{4}{6}$ ✓

Option $6$ cm is $AD$ only. Option $9$ cm is $DB$ only. Option $12$ cm is $2x$, which leaves out the extra $3$ cm.
""", x + x + 3, [x, x + 3, 2 * x])

H = (0, 0); G = meet(H, 70, (0, 1), 0); K = (2 * G[0], 0)   # GH = GK
assert abs(math.dist(G, H) - math.dist(G, K)) < 1e-9 and K[0] > 0
Eg = (2 * G[0], 2 * G[1])
assert abs(angle(Eg, G, (9, 1)) - 70) < 1e-9
q("hard", r"$AB$ and $CD$ are parallel lines. A straight line $EGHF$ cuts $AB$ at $G$ and $CD$ at $H$, with $B$ and $D$ on the same side of it. $\angle EGB = 70^\circ$. $K$ is a point on $HD$ such that $GH = GK$. Find $\angle HGK$.",
  r"$40^\circ$", [r"$70^\circ$", r"$55^\circ$", r"$110^\circ$"], "B", r"""
$AB$ is parallel to $CD$, so corresponding angles are equal:

$\angle GHK = \angle EGB = 70^\circ$

$GH = GK$, so triangle $GHK$ is isosceles and its base angles are equal:

$\angle GKH = \angle GHK = 70^\circ$

$\angle HGK = 180^\circ - 70^\circ - 70^\circ = 40^\circ$

Option $70^\circ$ is a base angle, not the angle at $G$. Option $55^\circ$ takes $70^\circ$ as the angle at $G$ and finds a base angle, $\frac{180^\circ - 70^\circ}{2}$. Option $110^\circ$ subtracts only one of the base angles.
""", angle(H, G, K), [70, F(180 - 70, 2), 180 - 70])

paper.write(sys.argv[1])
