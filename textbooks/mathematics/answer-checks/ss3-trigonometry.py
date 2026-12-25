r"""SS3 Trigonometry (revision) questions (New General Mathematics SS3, Chapter 21).

Original questions that follow the chapter: mixed exam-style questions on Pythagoras' theorem, trigonometric ratios, elevation and
depression, bearings, the sine and cosine rules and angles up to 360 degrees.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-trigonometry.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sin, cos, tan, atan2, degrees, radians, sqrt, hypot, asin, acos, dist
from mcq import Paper

paper = Paper("Mathematics", "Trigonometry")
q = paper.q
TR, AE, BE = "Trigonometric ratios", "Angles of elevation and depression", "Bearings"
SC, AN = "Sine and cosine rules", "Angles from 0° to 360° and trigonometric graphs"
def go(p, d, b): return (p[0] + d * sin(radians(b)), p[1] + d * cos(radians(b)))
def bearing(p, q): return round(degrees(atan2(q[0] - p[0], q[1] - p[1])) % 360, 6)
def angle(a, b, c): # the angle ABC
    t = abs(bearing(b, a) - bearing(b, c)); return round(min(t, 360 - t), 6)
def meet(p, b, q, c): # where the line from p on bearing b meets the line from q on bearing c
    (a1, b1), (a2, b2) = go((0, 0), 1, b), go((0, 0), 1, c); d = a1 * b2 - b1 * a2
    t = ((q[0] - p[0]) * b2 - (q[1] - p[1]) * a2) / d; return (p[0] + t * a1, p[1] + t * b1)
S, C, T = (lambda d, f=f: round(f(radians(d)), 12) for f in (sin, cos, tan))

# ======================= EASY =======================
q("easy", TR, r"If $\sin\theta = \frac{5}{13}$ and $\theta$ is an acute angle, find $\cos\theta$.",
  r"$\frac{12}{13}$", [r"$\frac{5}{12}$", r"$\frac{8}{13}$", r"$\frac{13}{12}$"], "A", r"""
Draw a right-angled triangle with opposite side $5$ and hypotenuse $13$. By Pythagoras' theorem:

adjacent side $= \sqrt{13^2 - 5^2} = \sqrt{144} = 12$

$\cos\theta = \dfrac{\text{adjacent}}{\text{hypotenuse}} = \dfrac{12}{13}$

Option $\frac{5}{12}$ is $\tan\theta$. Option $\frac{8}{13}$ subtracts $5$ from $13$ to get the third side. Option $\frac{13}{12}$ is upside down.
""", round(cos(asin(5 / 13)), 12), [round(tan(asin(5 / 13)), 12), F(8, 13), F(13, 12)])

q("easy", TR, r"Without using tables, evaluate $2\sin 60^\circ \cos 30^\circ$.",
  r"$\frac{3}{2}$", [r"$\sqrt{3}$", r"$\frac{3}{4}$", "$3$"], "B", r"""
$\sin 60^\circ = \dfrac{\sqrt{3}}{2}$ and $\cos 30^\circ = \dfrac{\sqrt{3}}{2}$

$2 \times \dfrac{\sqrt{3}}{2} \times \dfrac{\sqrt{3}}{2} = 2 \times \dfrac{3}{4} = \dfrac{3}{2}$

Option $\sqrt{3}$ **adds** $\sin 60^\circ$ and $\cos 30^\circ$. Option $\frac{3}{4}$ forgets the $2$. Option $3$ multiplies the bottoms wrongly, as $2$ instead of $4$.
""", round(2 * S(60) * C(30), 9), [S(60) + C(30), round(S(60) * C(30), 9), 3])

q("easy", AE, r"$A$ is a point on level ground. The angle of elevation of the top of a wall from $A$ is $35^\circ$. What is the angle of depression of $A$ from the top of the wall?",
  r"$35^\circ$", [r"$55^\circ$", r"$145^\circ$", r"$70^\circ$"], "C", r"""
The horizontal line through the top of the wall is parallel to the ground. So the angle of elevation and the angle of depression are **alternate angles**, and they are equal: $35^\circ$.

Option $55^\circ$ is the angle between the line of sight and the **wall**. Option $145^\circ$ is $180^\circ - 35^\circ$. Option $70^\circ$ doubles the angle.
""", round(degrees(atan2(tan(radians(35)) * 10, 10)), 6), [55, 145, 70])

q("easy", BE, "A student is facing south-west. Write this direction as a three-figure bearing.",
  r"$225^\circ$", [r"$135^\circ$", r"$045^\circ$", r"$315^\circ$"], "D", r"""
Bearings are measured clockwise from north. South is $180^\circ$ and west is $270^\circ$.

South-west is halfway between them: $180^\circ + 45^\circ = 225^\circ$

Option $135^\circ$ is south-east. Option $045^\circ$ is north-east. Option $315^\circ$ is north-west.
""", bearing((0, 0), (-1, -1)), [bearing((0, 0), (1, -1)), bearing((0, 0), (1, 1)), bearing((0, 0), (-1, 1))])

tri = [(8, 15, 17), (5, 6, 8), (9, 12, 16), (7, 10, 17)]
show = lambda t: ", ".join(f"${v}$ cm" for v in t)
q("easy", TR, "Which of these could be the lengths of the sides of a **right-angled** triangle?",
  show(tri[0]), [show(t) for t in tri[1:]], "A", r"""
The square of the longest side must be equal to the sum of the squares of the other two:

$8^2 + 15^2 = 64 + 225 = 289 = 17^2$ ✓

- Option $5$ cm, $6$ cm, $8$ cm: $25 + 36 = 61$, but $8^2 = 64$.
- Option $9$ cm, $12$ cm, $16$ cm: $81 + 144 = 225$, but $16^2 = 256$.
- Option $7$ cm, $10$ cm, $17$ cm: $7 + 10 = 17$, so these lengths make a straight line, not a triangle.
""", next(show(t) for t in tri if t[0] ** 2 + t[1] ** 2 == t[2] ** 2), [show(t) for t in tri[1:]])

q("easy", AE, r"The angle of elevation of the sun is $45^\circ$. How long is the shadow of a vertical pole that is $6$ m high?",
  "$6$ m", ["$3$ m", "$12$ m", r"$6\sqrt{2}$ m"], "B", r"""
$\tan 45^\circ = \dfrac{\text{height}}{\text{shadow}} = \dfrac{6}{\text{shadow}}$

$\tan 45^\circ = 1$, so the shadow is $6$ m long.

Option $3$ m halves the height. Option $12$ m doubles the height. Option $6\sqrt{2}$ m is the distance from the top of the pole to the end of the shadow.
""", round(6 / tan(radians(45)), 9), [3, 12, hypot(6, 6)])

q("easy", AN, r"Which angle between $0^\circ$ and $360^\circ$ is in the same position as $-60^\circ$?",
  r"$300^\circ$", [r"$60^\circ$", r"$120^\circ$", r"$240^\circ$"], "C", r"""
A negative angle is measured clockwise. Add one full turn:

$-60^\circ + 360^\circ = 300^\circ$

Option $60^\circ$ drops the minus sign. Option $120^\circ$ adds $180^\circ$, which is only half a turn. Option $240^\circ$ subtracts $60^\circ$ from $300^\circ$.
""", -60 % 360, [60, 120, 240])

q("easy", SC, r"In triangle $ABC$, $A = 90^\circ$, $b = 4$ cm and $c = 5$ cm. Use the cosine rule to find $a$.",
  r"$\sqrt{41}$ cm", ["$9$ cm", "$3$ cm", "$1$ cm"], "D", r"""
$a^2 = b^2 + c^2 - 2bc\cos A$

$\cos 90^\circ = 0$, so the last term is $0$:

$a^2 = 16 + 25 = 41$, and $a = \sqrt{41}$ cm

So Pythagoras' theorem is a special case of the cosine rule.

Option $9$ cm adds the two sides. Option $3$ cm subtracts the squares, as if $c$ were the hypotenuse. Option $1$ cm takes $\cos 90^\circ$ as $1$: $41 - 40 = 1$.
""", dist((4, 0), (0, 5)), [9, 3, 1])

# ======================= MEDIUM =======================
q("medium", TR, r"The diagonal of a rectangle is $10$ cm long, and it makes an angle of $30^\circ$ with the longer side. Find the **perimeter** of the rectangle.",
  r"$10 + 10\sqrt{3}$ cm", [r"$5 + 5\sqrt{3}$ cm", r"$25\sqrt{3}$ cm", "$20$ cm"], "A", r"""
- Longer side: $10\cos 30^\circ = 10 \times \dfrac{\sqrt{3}}{2} = 5\sqrt{3}$ cm
- Shorter side: $10\sin 30^\circ = 10 \times \dfrac{1}{2} = 5$ cm

Perimeter: $2(5 + 5\sqrt{3}) = 10 + 10\sqrt{3}$ cm

Option $5 + 5\sqrt{3}$ cm adds only two sides. Option $25\sqrt{3}$ cm is the size of the **area**. Option $20$ cm adds the two diagonals.
""", 2 * (10 * C(30) + 10 * S(30)), [5 + 5 * sqrt(3), 25 * sqrt(3), 20])

q("medium", AE, r"A student stands $20$ m from a tree on level ground. The student's eyes are $1.5$ m above the ground, and from there the angle of elevation of the top of the tree is $45^\circ$. How high is the tree?",
  "$21.5$ m", ["$20$ m", "$18.5$ m", "$30$ m"], "B", r"""
Height above the student's eyes: $20 \times \tan 45^\circ = 20$ m

Add the height of the eyes: $20 + 1.5 = 21.5$ m

Option $20$ m forgets the height of the student's eyes. Option $18.5$ m subtracts it instead of adding it. Option $30$ m multiplies $20$ by $1.5$.
""", round(1.5 + 20 * tan(radians(45)), 9), [20, F("18.5"), 30])

end = go(go((0, 0), 5, 0), 5, 270)
q("medium", BE, "A hunter walks $5$ km due north and then $5$ km due west. On what bearing must the hunter walk to go **straight back** to the starting point?",
  r"$135^\circ$", [r"$315^\circ$", r"$045^\circ$", r"$225^\circ$"], "C", r"""
The hunter is now north-west of the starting point. To go straight back, the hunter must walk south-east.

The two distances are equal, so the direction is exactly halfway between south ($180^\circ$) and east ($090^\circ$): $135^\circ$

Option $315^\circ$ is the bearing of the hunter **from** the starting point. Option $045^\circ$ is north-east. Option $225^\circ$ is south-west.
""", bearing(end, (0, 0)), [bearing((0, 0), end), 45, 225])

q("medium", AE, r"From a window $10$ m above level ground, the angle of elevation of the top of a tower is $30^\circ$, and the angle of depression of its foot is $45^\circ$. Find the height of the tower.",
  r"$10 + \frac{10\sqrt{3}}{3}$ m", [r"$10 + 10\sqrt{3}$ m", "$20$ m", r"$\frac{10\sqrt{3}}{3}$ m"], "D", r"""
Let the tower be $d$ m away.

- Looking down: $\tan 45^\circ = \dfrac{10}{d}$, so $d = 10$
- Looking up: the top is $10\tan 30^\circ = \dfrac{10}{\sqrt{3}} = \dfrac{10\sqrt{3}}{3}$ m above the window

Height: $10 + \dfrac{10\sqrt{3}}{3}$ m

Option $10 + 10\sqrt{3}$ m uses $\tan 60^\circ$ instead of $\tan 30^\circ$. Option $20$ m takes the top to be as far above the window as the foot is below it. Option $\frac{10\sqrt{3}}{3}$ m is only the part above the window.
""", 10 + 10 / tan(radians(45)) * tan(radians(30)), [10 + 10 * sqrt(3), 20, 10 * sqrt(3) / 3])

q("medium", TR, r"If $\cos\theta = \frac{2}{3}$, find the value of $\sin^2\theta$.",
  r"$\frac{5}{9}$", [r"$\frac{1}{3}$", r"$\frac{4}{9}$", r"$\frac{\sqrt{5}}{3}$"], "A", r"""
$\sin^2\theta + \cos^2\theta = 1$

$\sin^2\theta = 1 - \left(\dfrac{2}{3}\right)^2 = 1 - \dfrac{4}{9} = \dfrac{5}{9}$

Option $\frac{1}{3}$ is $1 - \frac{2}{3}$; it forgets the squares. Option $\frac{4}{9}$ is $\cos^2\theta$. Option $\frac{\sqrt{5}}{3}$ is $\sin\theta$, for an acute angle.
""", round(sin(acos(2 / 3)) ** 2, 12), [F(1, 3), F(4, 9), sqrt(5) / 3])

end = go(go((0, 0), 10, 90), 10, 150)
q("medium", BE, r"A ship sails $10$ km on a bearing of $090^\circ$, and then $10$ km on a bearing of $150^\circ$. Find the bearing of the ship from its starting point.",
  r"$120^\circ$", [r"$240^\circ$", r"$060^\circ$", r"$030^\circ$"], "B", r"""
The two distances are equal, so the ship ends exactly halfway between the two directions:

$\dfrac{90^\circ + 150^\circ}{2} = 120^\circ$

(The path and the straight line back form an isosceles triangle with angles of $120^\circ$, $30^\circ$ and $30^\circ$, and $90^\circ + 30^\circ = 120^\circ$.)

Option $240^\circ$ adds the two bearings. Option $060^\circ$ is the angle through which the ship turns. Option $030^\circ$ is the angle at the starting point, measured from east instead of north.
""", bearing((0, 0), end), [240, 60, angle((10, 0), (0, 0), end)])

q("medium", SC, r"Two sides of a triangle are $8$ cm and $10$ cm long. The angle between them is **acute**, and the area of the triangle is $20$ cm². Find this angle.",
  r"$30^\circ$", [r"$60^\circ$", r"$45^\circ$", r"$150^\circ$"], "C", r"""
$\dfrac{1}{2} \times 8 \times 10 \times \sin\theta = 20$

$40\sin\theta = 20$

$\sin\theta = \dfrac{1}{2}$, so $\theta = 30^\circ$

Option $60^\circ$ takes $\frac{1}{2}$ as the **cosine**. Option $45^\circ$ is half of a right angle, but $\sin 45^\circ$ is about $0.71$. Option $150^\circ$ also has a sine of $\frac{1}{2}$, but it is obtuse.
""", next(t for t in range(1, 90) if abs(40 * sin(radians(t)) - 20) < 1e-9), [60, 45, 150])

q("medium", AN, r"$\theta$ is an acute angle, and $4\cos^2\theta = 3$. Find $\theta$, correct to the nearest degree.",
  r"$30^\circ$", [r"$60^\circ$", r"$41^\circ$", r"$45^\circ$"], "D", r"""
$\cos^2\theta = \dfrac{3}{4}$, so $\cos\theta = \dfrac{\sqrt{3}}{2}$ (the cosine of an acute angle is positive)

$\theta = 30^\circ$

Option $60^\circ$ mixes up the sine and the cosine: $\sin 60^\circ = \frac{\sqrt{3}}{2}$. Option $41^\circ$ forgets the square root: $\cos\theta = \frac{3}{4}$. Option $45^\circ$ gives $4\cos^2\theta = 2$.
""", next(t for t in range(1, 90) if abs(4 * cos(radians(t)) ** 2 - 3) < 1e-9), [60, degrees(acos(3 / 4)), 45], rounded=True)

A, B = go((0, 0), 10, 0), go((0, 0), 10, 120)
q("medium", TR, r"A chord of a circle of radius $10$ cm subtends an angle of $120^\circ$ at the centre. Find the length of the chord.",
  r"$10\sqrt{3}$ cm", ["$10$ cm", r"$5\sqrt{3}$ cm", r"$20\sqrt{3}$ cm"], "A", r"""
The perpendicular from the centre cuts the angle and the chord in half. In one of the right-angled triangles:

half of the chord $= 10\sin 60^\circ = 10 \times \dfrac{\sqrt{3}}{2} = 5\sqrt{3}$ cm

Chord: $2 \times 5\sqrt{3} = 10\sqrt{3}$ cm

Option $10$ cm uses $\sin 30^\circ$ instead of $\sin 60^\circ$. Option $5\sqrt{3}$ cm is only half of the chord. Option $20\sqrt{3}$ cm doubles once too often.
""", dist(A, B), [2 * 10 * S(30), 5 * sqrt(3), 20 * sqrt(3)])

deg = lambda a, b: degrees(atan2(a, b))
q("medium", AE, "Two vertical buildings stand $30$ m apart on level ground. Their heights are $25$ m and $55$ m. Find the angle of elevation of the top of the taller building from the top of the shorter one, correct to the nearest degree.",
  r"$45^\circ$", [r"$61^\circ$", r"$40^\circ$", r"$29^\circ$"], "B", r"""
The taller building is $55 - 25 = 30$ m higher, and it is $30$ m away:

$\tan\theta = \dfrac{30}{30} = 1$, so $\theta = 45^\circ$

Option $61^\circ$ uses the whole height, $\tan\theta = \frac{55}{30}$; that is the angle from the **ground**. Option $40^\circ$ uses $\tan\theta = \frac{25}{30}$. Option $29^\circ$ uses $\tan\theta = \frac{30}{55}$.
""", deg(55 - 25, 30), [deg(55, 30), deg(25, 30), deg(30, 55)], rounded=True)

Pp, Qq = (0, 0), (10, 0); Rr = meet(Pp, 55, Qq, 300)
q("medium", BE, r"$Q$ is due east of $P$. The bearing of $R$ is $055^\circ$ from $P$, and $300^\circ$ from $Q$. Find $\angle PRQ$.",
  r"$115^\circ$", [r"$65^\circ$", r"$30^\circ$", r"$35^\circ$"], "C", r"""
- At $P$, the bearing of $Q$ is $090^\circ$, so $\angle RPQ = 90^\circ - 55^\circ = 35^\circ$
- At $Q$, the bearing of $P$ is $270^\circ$, so $\angle RQP = 300^\circ - 270^\circ = 30^\circ$

$\angle PRQ = 180^\circ - 35^\circ - 30^\circ = 115^\circ$

Option $65^\circ$ is the sum of the other two angles. Option $30^\circ$ is $\angle RQP$. Option $35^\circ$ is $\angle RPQ$.
""", angle(Pp, Rr, Qq), [65, angle(Rr, Qq, Pp), angle(Rr, Pp, Qq)])

# ======================= HARD =======================
q("hard", AE, r"From the top of a cliff $60$ m high, the angles of depression of two boats are $30^\circ$ and $60^\circ$. The boats are in a straight line with the foot of the cliff, on the same side of it. How far apart are the boats?",
  r"$40\sqrt{3}$ m", [r"$20\sqrt{3}$ m", r"$60\sqrt{3}$ m", r"$80\sqrt{3}$ m"], "D", r"""
The distances of the boats from the foot of the cliff are

- $\dfrac{60}{\tan 30^\circ} = 60\sqrt{3}$ m
- $\dfrac{60}{\tan 60^\circ} = \dfrac{60}{\sqrt{3}} = 20\sqrt{3}$ m

Distance apart: $60\sqrt{3} - 20\sqrt{3} = 40\sqrt{3}$ m

Option $20\sqrt{3}$ m is the distance of the **nearer** boat from the cliff. Option $60\sqrt{3}$ m is the distance of the **farther** boat. Option $80\sqrt{3}$ m adds the distances; the boats would be on opposite sides.
""", 60 / T(30) - 60 / T(60), [60 / T(60), 60 / T(30), 60 / T(30) + 60 / T(60)])

end = go(go((0, 0), 12, 30), 5, 120)
q("hard", BE, r"Town $B$ is $12$ km from town $A$ on a bearing of $030^\circ$. Town $C$ is $5$ km from $B$ on a bearing of $120^\circ$. How far is $C$ from $A$?",
  "$13$ km", ["$17$ km", "$7$ km", r"$\sqrt{119}$ km"], "A", r"""
At $B$, the bearing of $A$ is $030^\circ + 180^\circ = 210^\circ$, and the bearing of $C$ is $120^\circ$.

$\angle ABC = 210^\circ - 120^\circ = 90^\circ$

So $AC$ is the hypotenuse of a right-angled triangle:

$AC = \sqrt{12^2 + 5^2} = \sqrt{169} = 13$ km

Option $17$ km adds the two distances. Option $7$ km subtracts them. Option $\sqrt{119}$ km subtracts the squares: $144 - 25$.
""", round(hypot(*end), 9), [17, 7, sqrt(119)])

t = acos(4 / 5)
q("hard", TR, r"If $5\cos\theta = 4$ and $\theta$ is acute, find the value of $\dfrac{\cos\theta + \sin\theta}{\cos\theta - \sin\theta}$.",
  "$7$", [r"$\frac{1}{7}$", r"$\frac{7}{5}$", "$-7$"], "B", r"""
$\cos\theta = \dfrac{4}{5}$. The sides of the triangle are $3$, $4$ and $5$, so $\sin\theta = \dfrac{3}{5}$.

- Top: $\dfrac{4}{5} + \dfrac{3}{5} = \dfrac{7}{5}$
- Bottom: $\dfrac{4}{5} - \dfrac{3}{5} = \dfrac{1}{5}$

$\dfrac{7}{5} \div \dfrac{1}{5} = 7$

Option $\frac{1}{7}$ is upside down. Option $\frac{7}{5}$ is only the top. Option $-7$ mixes up the sine and the cosine in the bottom.
""", round((cos(t) + sin(t)) / (cos(t) - sin(t)), 9), [F(1, 7), F(7, 5), -7])

q("hard", SC, r"Triangle $ABC$ is drawn inside a circle, with its corners on the circle. $BC = 10$ cm and $\angle BAC = 30^\circ$. Find the **radius** of the circle.",
  "$10$ cm", ["$20$ cm", "$5$ cm", r"$10\sqrt{3}$ cm"], "C", r"""
Let $O$ be the centre. The angle at the centre is twice the angle at the circumference:

$\angle BOC = 2 \times 30^\circ = 60^\circ$

$OB = OC$, so triangle $OBC$ is equilateral, and the radius is equal to $BC$: $10$ cm

(The sine rule gives the same result: $\dfrac{a}{\sin A} = \dfrac{10}{0.5} = 20$ cm is the **diameter**.)

Option $20$ cm is the diameter. Option $5$ cm is $10\sin 30^\circ$. Option $10\sqrt{3}$ cm is the length of the chord $BD$ that makes a right angle with $BC$.
""", next(r for r in range(6, 50) if abs(2 * r * sin(radians(30)) - 10) < 1e-9), [20, 10 * S(30), sqrt(20**2 - 10**2)])

top = angle((-6, 0), (0, 8), (6, 0))
q("hard", TR, "The sides of an isosceles triangle are $10$ cm, $10$ cm and $12$ cm. Find the **sine** of the angle between the two equal sides.",
  r"$\frac{24}{25}$", [r"$\frac{3}{5}$", r"$\frac{4}{5}$", r"$\frac{7}{25}$"], "D", r"""
The perpendicular to the $12$ cm side cuts it in half. Height: $\sqrt{10^2 - 6^2} = 8$ cm

Area: $\dfrac{1}{2} \times 12 \times 8 = 48$ cm²

The area is also $\dfrac{1}{2} \times 10 \times 10 \times \sin\theta = 50\sin\theta$:

$\sin\theta = \dfrac{48}{50} = \dfrac{24}{25}$

Option $\frac{3}{5}$ is the sine of **half** of the angle. Option $\frac{4}{5}$ is the sine of one of the other two angles. Option $\frac{7}{25}$ is the size of the **cosine** of the angle.
""", F(sin(radians(top))).limit_denominator(100), [F(3, 5), F(8, 10), F(7, 25)])

same = [t for t in range(361) if abs(sin(radians(t)) - cos(radians(t))) < 1e-9]
q("hard", AN, r"There are two angles between $0^\circ$ and $360^\circ$ for which $\sin\theta = \cos\theta$. Find the **sum** of these two angles.",
  r"$270^\circ$", [r"$45^\circ$", r"$180^\circ$", r"$225^\circ$"], "A", r"""
Divide both sides by $\cos\theta$: $\tan\theta = 1$

$\tan\theta$ is positive in the first and third quadrants:

- $\theta = 45^\circ$
- $\theta = 180^\circ + 45^\circ = 225^\circ$

Sum: $45^\circ + 225^\circ = 270^\circ$

Option $45^\circ$ is only the first angle. Option $180^\circ$ uses $45^\circ$ and $135^\circ$, but $\cos 135^\circ$ is negative and $\sin 135^\circ$ is positive. Option $225^\circ$ is only the second angle.
""", sum(same), [45, 180, 225])

q("hard", AE, r"A mast stands on top of a vertical building. From a point on level ground $30$ m from the foot of the building, the angles of elevation of the bottom and the top of the mast are $45^\circ$ and $60^\circ$. Find the height of the **mast**.",
  r"$30\sqrt{3} - 30$ m", [r"$30\sqrt{3}$ m", "$30$ m", r"$30 - 10\sqrt{3}$ m"], "B", r"""
- Height of the building: $30\tan 45^\circ = 30$ m
- Height of the top of the mast above the ground: $30\tan 60^\circ = 30\sqrt{3}$ m

Mast: $30\sqrt{3} - 30$ m, which is about $22$ m

Option $30\sqrt{3}$ m includes the building. Option $30$ m is the height of the building. Option $30 - 10\sqrt{3}$ m uses $30^\circ$ and $45^\circ$ as the two angles.
""", 30 * T(60) - 30 * T(45), [30 * T(60), 30, 30 * T(45) - 30 * T(30)])

paper.write(sys.argv[1])
