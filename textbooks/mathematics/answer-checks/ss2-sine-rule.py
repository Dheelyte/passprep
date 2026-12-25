r"""SS2 Sine rule and bearings questions (New General Mathematics SS2, Chapter 5).

Original questions that follow the chapter: the sine rule for a side and for an angle, compass and
3-figure bearings, distances found from bearings, and angles of elevation. The cosine rule is left
for Chapter 9. Figures are described in words, because the app shows no diagrams.
None copy the book's examples or exercises.

Checks: see mcq.py. Any sine the student needs is given in the question; sn() works with that
4-figure value, and side() makes sure it leads to the same rounded answer as the true value.
Usage: python3 ss2-sine-rule.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, LETTERS

paper = Paper("Mathematics", "Trigonometry")
SINE, BEAR, ELEV = "Sine and cosine rules", "Bearings", "Angles of elevation and depression"
q = paper.q

def true(d): return math.sin(math.radians(d))
def sn(d): return F(f"{true(d):.4f}")

def side(a, A, B):
    """The side opposite angle B, given side a opposite angle A."""
    x, y = float(a * sn(B) / sn(A)), a * true(B) / true(A)
    assert f"{x:.1f}" == f"{y:.1f}", (x, y)
    return y

R2, R3 = math.sqrt(2), math.sqrt(3)

# ======================= EASY =======================
a1, d1 = r"$\frac{q}{\sin Q}$", [r"$\frac{\sin Q}{q}$", r"$\frac{p}{\sin Q}$", r"$\frac{q}{\sin P}$"]
q("easy", SINE, r"In triangle $PQR$, the sides opposite angles $P$, $Q$ and $R$ are $p$, $q$ and $r$. Which of these is equal to $\dfrac{p}{\sin P}$?",
  a1, d1, "A", r"""
The **sine rule** says that each side divided by the sine of the angle **opposite** it gives the same value:

$\dfrac{p}{\sin P} = \dfrac{q}{\sin Q} = \dfrac{r}{\sin R}$

Option $\frac{\sin Q}{q}$ is upside down; it is equal to $\frac{\sin P}{p}$. Option $\frac{p}{\sin Q}$ and option $\frac{q}{\sin P}$ match a side with an angle that is not opposite it.
""", a1, d1, hand=True)

q("easy", SINE, r"In triangle $ABC$, $A = 30^\circ$, $B = 45^\circ$ and $a = 8$ cm. Find $b$. (Take $\sin 45^\circ = \frac{\sqrt{2}}{2}$.)",
  r"$8\sqrt{2}$ cm", [r"$4\sqrt{2}$ cm", "$12$ cm", "$16$ cm"], "B", r"""
$\dfrac{b}{\sin B} = \dfrac{a}{\sin A}$

$b = \dfrac{8 \times \sin 45^\circ}{\sin 30^\circ} = 8 \times \dfrac{\sqrt{2}}{2} \div \dfrac{1}{2} = 8\sqrt{2}$ cm

Option $4\sqrt{2}$ cm forgets to divide by $\sin 30^\circ$. Option $12$ cm uses the angles themselves, $\frac{8 \times 45}{30}$, instead of their sines. Option $16$ cm is $\frac{8}{\sin 30^\circ}$, without multiplying by $\sin 45^\circ$.
""", 8 * true(45) / true(30), [8 * true(45), F(8 * 45, 30), 16])

q("easy", SINE, r"In triangle $ABC$, $A = 30^\circ$, $a = 10$ cm and $b = 6$ cm. Find the value of $\sin B$.",
  "$0.3$", ["$0.8333$", "$3$", "$0.6$"], "C", r"""
To find an angle, put the sines on top:

$\dfrac{\sin B}{b} = \dfrac{\sin A}{a}$

$\sin B = \dfrac{6 \times \sin 30^\circ}{10} = \dfrac{6 \times 0.5}{10} = 0.3$

Option $0.8333$ mixes up $a$ and $b$, $\frac{10 \times 0.5}{6}$. Option $3$ forgets to divide by $10$; a sine can never be more than $1$. Option $0.6$ leaves out $\sin 30^\circ$.
""", 6 * F(1, 2) / 10, [F(10, 2) / 6, 3, F(6, 10)], rounded=True)

a4, d4 = "Two angles and one side", ["Three sides", "Two sides and the angle between them", "Three angles"]
q("easy", SINE, "Which information about a triangle lets you use the sine rule straight away to find another side?",
  a4, d4, "D", r"""
The sine rule needs a **side and the angle opposite it**, and one more angle or side. With two angles you can always find the third, so you will know the angle opposite the given side.

Option "Three sides": no angle is known, so use the cosine rule. Option "Two sides and the angle between them": the angle is not opposite either of the known sides, so use the cosine rule. Option "Three angles": this gives the shape but not the size, so no side can be found.
""", a4, d4, hand=True)

q("easy", BEAR, r"Write the compass bearing S$40^\circ$E as a 3-figure bearing.",
  r"$140^\circ$", [r"$040^\circ$", r"$220^\circ$", r"$320^\circ$"], "A", r"""
S$40^\circ$E means: face south, then turn $40^\circ$ towards the east.

South is $180^\circ$, and turning towards the east makes the bearing smaller:

$180^\circ - 40^\circ = 140^\circ$

Option $040^\circ$ is N$40^\circ$E. Option $220^\circ$ is S$40^\circ$W, $180^\circ + 40^\circ$. Option $320^\circ$ is N$40^\circ$W, $360^\circ - 40^\circ$.
""", 180 - 40, [40, 180 + 40, 360 - 40])

q("easy", BEAR, r"The bearing of a church from a school is $065^\circ$. What is the bearing of the school from the church?",
  r"$245^\circ$", [r"$065^\circ$", r"$295^\circ$", r"$115^\circ$"], "B", r"""
Going back is the opposite direction, so add $180^\circ$:

$065^\circ + 180^\circ = 245^\circ$

Option $065^\circ$ is the bearing in the first direction. Option $295^\circ$ is $360^\circ - 65^\circ$. Option $115^\circ$ is $180^\circ - 65^\circ$.
""", 65 + 180, [65, 360 - 65, 180 - 65])

q("easy", SINE, r"In triangle $XYZ$, $X = 48^\circ$ and $Y = 67^\circ$. To find side $z$ with the sine rule, you first need the angle opposite it. What is the size of this angle?",
  r"$65^\circ$", [r"$115^\circ$", r"$19^\circ$", r"$245^\circ$"], "C", r"""
Side $z$ is opposite angle $Z$. The angles of a triangle add up to $180^\circ$:

$Z = 180^\circ - 48^\circ - 67^\circ = 65^\circ$

Option $115^\circ$ is $48^\circ + 67^\circ$, which still has to be taken from $180^\circ$. Option $19^\circ$ is $67^\circ - 48^\circ$. Option $245^\circ$ uses $360^\circ$ as the total.
""", 180 - 48 - 67, [48 + 67, 67 - 48, 360 - 48 - 67])

q("easy", SINE, r"In an obtuse-angled triangle you may need $\sin 130^\circ$. Which of these is equal to it?",
  r"$\sin 50^\circ$", [r"$-\sin 50^\circ$", r"$\sin 40^\circ$", r"$\cos 130^\circ$"], "D", r"""
$130^\circ$ is in the second quadrant, where sine is **positive**:

$\sin 130^\circ = \sin(180^\circ - 130^\circ) = \sin 50^\circ$

Option $-\sin 50^\circ$ has the wrong sign; it is cosine and tangent that are negative there. Option $\sin 40^\circ$ uses $130^\circ - 90^\circ$ instead of $180^\circ - 130^\circ$. Option $\cos 130^\circ$ is negative, so it can't be equal to $\sin 130^\circ$.
""", true(130), [-true(50), true(40), math.cos(math.radians(130))])

# ======================= MEDIUM =======================
q("medium", SINE, r"In triangle $ABC$, $A = 40^\circ$, $B = 75^\circ$ and $a = 9$ cm. Find $b$, correct to $1$ decimal place. (Take $\sin 40^\circ = 0.6428$ and $\sin 75^\circ = 0.9659$.)",
  "$13.5$ cm", ["$6.0$ cm", "$16.9$ cm", "$8.7$ cm"], "A", r"""
$\dfrac{b}{\sin 75^\circ} = \dfrac{9}{\sin 40^\circ}$

$b = \dfrac{9 \times 0.9659}{0.6428} = 13.52\ldots \approx 13.5$ cm

**Check:** $B$ is bigger than $A$, so $b$ must be longer than $a$ ✓

Option $6.0$ cm has the two sines the wrong way round. Option $16.9$ cm uses the angles instead of their sines, $\frac{9 \times 75}{40}$. Option $8.7$ cm forgets to divide by $0.6428$.
""", side(9, 40, 75), [side(9, 75, 40), F(9 * 75, 40), 9 * sn(75)], rounded=True)

q("medium", SINE, r"In triangle $PQR$, $P = 50^\circ$, $Q = 60^\circ$ and $p = 12$ cm. Find $r$, correct to $1$ decimal place. (Take $\sin 50^\circ = 0.7660$, $\sin 60^\circ = 0.8660$ and $\sin 70^\circ = 0.9397$.)",
  "$14.7$ cm", ["$13.6$ cm", "$9.8$ cm", "$11.3$ cm"], "B", r"""
Side $r$ is opposite angle $R$, so find $R$ first:

$R = 180^\circ - 50^\circ - 60^\circ = 70^\circ$

$\dfrac{r}{\sin 70^\circ} = \dfrac{12}{\sin 50^\circ}$

$r = \dfrac{12 \times 0.9397}{0.7660} = 14.72\ldots \approx 14.7$ cm

Option $13.6$ cm uses $\sin 60^\circ$, which gives $q$. Option $9.8$ cm has the sines the wrong way round. Option $11.3$ cm forgets to divide by $\sin 50^\circ$.
""", side(12, 50, 70), [side(12, 50, 60), side(12, 70, 50), 12 * sn(70)], rounded=True)

B = math.degrees(math.asin(6 * true(45) / (6 * R2)))
q("medium", SINE, r"In triangle $ABC$, $A = 45^\circ$, $a = 6\sqrt{2}$ cm and $b = 6$ cm. Find $B$.",
  r"$30^\circ$", [r"$150^\circ$", r"$105^\circ$", r"$60^\circ$"], "C", r"""
$\sin B = \dfrac{b \sin A}{a} = \dfrac{6 \times \sin 45^\circ}{6\sqrt{2}} = \dfrac{6}{6\sqrt{2}} \times \dfrac{\sqrt{2}}{2} = \dfrac{1}{2}$

So $B = 30^\circ$ or $150^\circ$. But $b$ is shorter than $a$, so $B$ must be smaller than $A$:

$B = 30^\circ$

Option $150^\circ$ has the right sine, but $45^\circ + 150^\circ$ is more than $180^\circ$. Option $105^\circ$ is angle $C$. Option $60^\circ$ is the angle whose **cosine** is $\frac{1}{2}$.
""", round(B, 9), [150, 180 - 45 - 30, 60])

q("medium", SINE, r"In triangle $ABC$, $A = 120^\circ$, $B = 30^\circ$ and $a = 12\sqrt{3}$ cm. Find $b$.",
  "$12$ cm", ["$36$ cm", r"$6\sqrt{3}$ cm", "$18$ cm"], "D", r"""
$\sin 120^\circ = \sin 60^\circ = \dfrac{\sqrt{3}}{2}$

$b = \dfrac{a \sin B}{\sin A} = 12\sqrt{3} \times \dfrac{1}{2} \div \dfrac{\sqrt{3}}{2} = 6\sqrt{3} \times \dfrac{2}{\sqrt{3}} = 12$ cm

Option $36$ cm has the two sines the wrong way round; $b$ must be shorter than $a$, which is opposite the obtuse angle. Option $6\sqrt{3}$ cm forgets to divide by $\sin 120^\circ$. Option $18$ cm multiplies $a$ by $\sin 120^\circ$ only.
""", 12 * R3 * true(30) / true(120), [12 * R3 * true(120) / true(30), 6 * R3, 12 * R3 * true(120)])

BT = 40 * true(30) / true(30)
q("medium", ELEV, r"$A$ and $B$ are two points on level ground, $40$ m apart, in a straight line with the foot of a tower and on the same side of it. The angles of elevation of the top $T$ of the tower are $30^\circ$ from $A$ and $60^\circ$ from $B$. Find the distance $BT$.",
  "$40$ m", [r"$40\sqrt{3}$ m", r"$20\sqrt{3}$ m", "$20$ m"], "A", r"""
$\angle ABT = 180^\circ - 60^\circ = 120^\circ$

$\angle ATB = 180^\circ - 30^\circ - 120^\circ = 30^\circ$

$\angle ATB = \angle TAB$, so triangle $ABT$ is isosceles and $BT = AB = 40$ m.

(The sine rule gives the same: $BT = \frac{40 \sin 30^\circ}{\sin 30^\circ}$.)

Option $40\sqrt{3}$ m is $AT$. Option $20\sqrt{3}$ m is the height of the tower, $40 \sin 60^\circ$. Option $20$ m is the distance from $B$ to the foot of the tower.
""", BT, [40 * true(120) / true(30), BT * true(60), BT * true(30)])

q("medium", SINE, r"In triangle $ABC$, $\sin A : \sin B = 3 : 5$ and $a = 12$ cm. Find $b$.",
  "$20$ cm", ["$7.2$ cm", "$14$ cm", "$4$ cm"], "B", r"""
By the sine rule, the sides are in the same ratio as the sines of the opposite angles:

$a : b = \sin A : \sin B = 3 : 5$

$b = 12 \times \dfrac{5}{3} = 20$ cm

Option $7.2$ cm uses the ratio upside down, $12 \times \frac{3}{5}$. Option $14$ cm adds the difference, $5 - 3 = 2$. Option $4$ cm is one part, $12 \div 3$.
""", 12 * F(5, 3), [12 * F(3, 5), 12 + 2, F(12, 3)])

q("medium", BEAR, r"$Y$ is $100$ m due east of $X$. The bearing of a tree from $X$ is $060^\circ$, and its bearing from $Y$ is $330^\circ$. Find the distance of the tree from $X$.",
  r"$50\sqrt{3}$ m", ["$50$ m", "$200$ m", r"$\frac{200\sqrt{3}}{3}$ m"], "C", r"""
Let the tree be $T$. Find the angles of triangle $XYT$:

- at $X$: from north to east is $90^\circ$, so $\angle TXY = 90^\circ - 60^\circ = 30^\circ$
- at $Y$: west is $270^\circ$, so $\angle TYX = 330^\circ - 270^\circ = 60^\circ$
- at $T$: $180^\circ - 30^\circ - 60^\circ = 90^\circ$

$XT = \dfrac{100 \sin 60^\circ}{\sin 90^\circ} = 100 \times \dfrac{\sqrt{3}}{2} = 50\sqrt{3}$ m

Option $50$ m is the distance from $Y$. Option $200$ m is $\frac{100}{\sin 30^\circ}$, which is longer than the longest side of the triangle. Option $\frac{200\sqrt{3}}{3}$ m divides by $\sin 60^\circ$ instead of multiplying.
""", 100 * true(60) / true(90), [100 * true(30), 100 / true(30), 100 / true(60)])

q("medium", BEAR, r"From a point $P$, the bearing of $A$ is $047^\circ$ and the bearing of $B$ is $122^\circ$. Find $\angle APB$.",
  r"$75^\circ$", [r"$169^\circ$", r"$105^\circ$", r"$285^\circ$"], "D", r"""
Both bearings are measured clockwise from the same north line at $P$, so subtract:

$\angle APB = 122^\circ - 47^\circ = 75^\circ$

Option $169^\circ$ adds the two bearings. Option $105^\circ$ is $180^\circ - 75^\circ$. Option $285^\circ$ is the reflex angle, $360^\circ - 75^\circ$; use the smaller angle, which is the angle of triangle $APB$.
""", 122 - 47, [122 + 47, 180 - 75, 360 - 75])

q("medium", BEAR, r"A boat sails from $P$ to $Q$ on a bearing of $070^\circ$, and then from $Q$ to $R$ on a bearing of $130^\circ$. Find $\angle PQR$, the one that is less than $180^\circ$.",
  r"$120^\circ$", [r"$60^\circ$", r"$160^\circ$", r"$110^\circ$"], "A", r"""
At $Q$, find the bearing of $P$:

$070^\circ + 180^\circ = 250^\circ$

The bearing of $R$ from $Q$ is $130^\circ$, so

$\angle PQR = 250^\circ - 130^\circ = 120^\circ$

Option $60^\circ$ is $130^\circ - 70^\circ$, the angle that the boat turns through. Option $160^\circ$ is $360^\circ - 70^\circ - 130^\circ$. Option $110^\circ$ is $180^\circ - 70^\circ$, the angle between $QP$ and the north line at $Q$.
""", 70 + 180 - 130, [130 - 70, 360 - 70 - 130, 180 - 70])

q("medium", ELEV, r"A tower stands between two points $A$ and $B$ on level ground, in a straight line with them. $AB = 30$ m. The angles of elevation of the top $T$ are $45^\circ$ from $A$ and $75^\circ$ from $B$. Find the distance $AT$, correct to $1$ decimal place. (Take $\sin 45^\circ = 0.7071$, $\sin 60^\circ = 0.8660$ and $\sin 75^\circ = 0.9659$.)",
  "$33.5$ m", ["$24.5$ m", "$26.9$ m", "$29.0$ m"], "B", r"""
$\angle ATB = 180^\circ - 45^\circ - 75^\circ = 60^\circ$, and it is opposite $AB$.

$AT$ is opposite the angle at $B$, which is $75^\circ$:

$\dfrac{AT}{\sin 75^\circ} = \dfrac{30}{\sin 60^\circ}$

$AT = \dfrac{30 \times 0.9659}{0.8660} = 33.46\ldots \approx 33.5$ m

Option $24.5$ m uses $\sin 45^\circ$, which gives $BT$. Option $26.9$ m has the sines the wrong way round. Option $29.0$ m forgets to divide by $\sin 60^\circ$.
""", side(30, 60, 75), [side(30, 60, 45), side(30, 75, 60), 30 * sn(75)], rounded=True)

q("medium", SINE, r"In triangle $ABC$, $A = 35^\circ$ and $B = 62^\circ$. Which is the longest side?",
  "$c$", ["$a$", "$b$", "All three are equal"], "C", r"""
$C = 180^\circ - 35^\circ - 62^\circ = 83^\circ$

In any triangle, the longest side is opposite the **largest** angle. The largest angle is $C$, so the longest side is $c$.

Option $a$ is opposite the smallest angle, so it is the shortest side. Option $b$ is opposite the larger of the two angles that were given, but $C$ is larger still. Option "All three are equal" would need all the angles to be $60^\circ$.
""", LETTERS["c"], [LETTERS["a"], LETTERS["b"], "All three are equal"])

# ======================= HARD =======================
BT = 60 * sn(30) / sn(15)
h = 60 * true(30) / true(15) * true(45)
assert f"{float(BT * sn(45)):.1f}" == f"{h:.1f}"
q("hard", ELEV, r"$A$ and $B$ are two points on level ground, $60$ m apart, in a straight line with the foot of a mast and on the same side of it. The angles of elevation of the top of the mast are $30^\circ$ from $A$ and $45^\circ$ from $B$. Find the height of the mast, correct to $1$ decimal place. (Take $\sin 15^\circ = 0.2588$ and $\sin 45^\circ = 0.7071$.)",
  "$82.0$ m", ["$115.9$ m", "$42.4$ m", "$34.6$ m"], "D", r"""
Let $T$ be the top of the mast.

$\angle ABT = 180^\circ - 45^\circ = 135^\circ$, so $\angle ATB = 180^\circ - 30^\circ - 135^\circ = 15^\circ$

**Sine rule in triangle $ABT$:**

$BT = \dfrac{60 \times \sin 30^\circ}{\sin 15^\circ} = \dfrac{30}{0.2588} = 115.9$ m

**Height:** $BT \times \sin 45^\circ = 115.92 \times 0.7071 = 81.96\ldots \approx 82.0$ m

Option $115.9$ m is $BT$, not the height. Option $42.4$ m is $60 \sin 45^\circ$, which takes $AB$ as if it were $BT$. Option $34.6$ m is $60 \tan 30^\circ$, which takes $B$ as the foot of the mast.
""", h, [BT, 60 * sn(45), 60 * math.tan(math.radians(30))], rounded=True)

q("hard", BEAR, r"$B$ is $20$ km due east of $A$. The bearing of a village $C$ is $135^\circ$ from $A$ and $195^\circ$ from $B$. Find $AC$, correct to $1$ decimal place. (Take $\sin 45^\circ = 0.7071$, $\sin 60^\circ = 0.8660$ and $\sin 75^\circ = 0.9659$.)",
  "$22.3$ km", ["$16.3$ km", "$17.9$ km", "$19.3$ km"], "A", r"""
**Angles of triangle $ABC$:**

- at $A$: $B$ is on bearing $090^\circ$, so $\angle BAC = 135^\circ - 90^\circ = 45^\circ$
- at $B$: $A$ is on bearing $270^\circ$, so $\angle ABC = 270^\circ - 195^\circ = 75^\circ$
- at $C$: $180^\circ - 45^\circ - 75^\circ = 60^\circ$

$AC$ is opposite $B$, and $AB$ is opposite $C$:

$AC = \dfrac{20 \times \sin 75^\circ}{\sin 60^\circ} = \dfrac{20 \times 0.9659}{0.8660} = 22.30\ldots \approx 22.3$ km

Option $16.3$ km uses $\sin 45^\circ$, which gives $BC$. Option $17.9$ km has the sines the wrong way round. Option $19.3$ km forgets to divide by $\sin 60^\circ$.
""", side(20, 60, 75), [side(20, 60, 45), side(20, 75, 60), 20 * sn(75)], rounded=True)

def two(x, y): return rf"${x}^\circ$ or ${y}^\circ$"
b1 = round(math.degrees(math.asin(10 * R2 * true(30) / 10)))
q("hard", SINE, r"In triangle $ABC$, $A = 30^\circ$, $a = 10$ cm and $b = 10\sqrt{2}$ cm. Find all the possible sizes of angle $B$.",
  two(45, 135), [r"$45^\circ$ only", two(45, 315), two(30, 150)], "B", r"""
$\sin B = \dfrac{b \sin A}{a} = \dfrac{10\sqrt{2} \times \frac{1}{2}}{10} = \dfrac{\sqrt{2}}{2}$

Two angles between $0^\circ$ and $180^\circ$ have this sine: $45^\circ$ and $180^\circ - 45^\circ = 135^\circ$.

$b$ is longer than $a$, so $B$ must be bigger than $30^\circ$. Both values are, and both leave a positive angle $C$:

- $B = 45^\circ$ gives $C = 105^\circ$
- $B = 135^\circ$ gives $C = 15^\circ$

So $B$ is $45^\circ$ or $135^\circ$.

Option $45^\circ$ only leaves out the obtuse angle. Option $45^\circ$ or $315^\circ$ uses $360^\circ - 45^\circ$, which is the rule for cosine and is too big for a triangle. Option $30^\circ$ or $150^\circ$ gives the angles whose sine is $\sin A$, not $\sin B$.
""", two(b1, 180 - b1), [45, two(b1, 360 - b1), two(30, 180 - 30)])
assert 180 - 30 - 135 > 0

s = 12 * true(30) / true(120)
q("hard", SINE, r"In triangle $ABC$, $A = B = 30^\circ$ and $c = 12$ cm. Find the perimeter of the triangle.",
  r"$(12 + 8\sqrt{3})$ cm", [r"$8\sqrt{3}$ cm", r"$(12 + 4\sqrt{3})$ cm", r"$(12 + 24\sqrt{3})$ cm"], "C", r"""
$C = 180^\circ - 30^\circ - 30^\circ = 120^\circ$, and $\sin 120^\circ = \sin 60^\circ = \dfrac{\sqrt{3}}{2}$

$a = \dfrac{12 \sin 30^\circ}{\sin 120^\circ} = 6 \div \dfrac{\sqrt{3}}{2} = \dfrac{12}{\sqrt{3}} = 4\sqrt{3}$ cm

$A = B$, so $b = a = 4\sqrt{3}$ cm.

Perimeter $= 12 + 4\sqrt{3} + 4\sqrt{3} = (12 + 8\sqrt{3})$ cm

Option $8\sqrt{3}$ cm leaves out side $c$. Option $(12 + 4\sqrt{3})$ cm adds only one of the equal sides. Option $(12 + 24\sqrt{3})$ cm has the sines the wrong way round, which makes $a = 12\sqrt{3}$ cm.
""", 12 + 2 * s, [2 * s, 12 + s, 12 + 2 * 12 * true(120) / true(30)])

q("hard", ELEV, r"A vertical pole stands on a hillside that slopes at $15^\circ$ to the horizontal. From a point $50$ m straight down the slope from the foot of the pole, the angle of elevation of the top of the pole is $40^\circ$. Find the height of the pole, correct to $1$ decimal place. (Take $\sin 25^\circ = 0.4226$ and $\sin 50^\circ = 0.7660$.)",
  "$27.6$ m", ["$42.0$ m", "$90.6$ m", "$23.3$ m"], "D", r"""
Let $P$ be the point, $F$ the foot of the pole and $T$ the top. $PF = 50$ m.

- $\angle TPF = 40^\circ - 15^\circ = 25^\circ$
- $PT$ is at $40^\circ$ to the horizontal and the pole is vertical, so $\angle PTF = 90^\circ - 40^\circ = 50^\circ$

**Sine rule:** $\dfrac{FT}{\sin 25^\circ} = \dfrac{50}{\sin 50^\circ}$

$FT = \dfrac{50 \times 0.4226}{0.7660} = 27.58\ldots \approx 27.6$ m

Option $42.0$ m is $50 \tan 40^\circ$, which ignores the slope. Option $90.6$ m has the sines the wrong way round. Option $23.3$ m is $50 \tan 25^\circ$, which needs a right angle at $F$, but the ground slopes.
""", side(50, 50, 25), [50 * math.tan(math.radians(40)), side(50, 25, 50), 50 * math.tan(math.radians(25))], rounded=True)

q("hard", BEAR, r"Two ships $A$ and $B$ leave a port $P$. $A$ sails $15$ km on a bearing of $040^\circ$, and $B$ sails on a bearing of $100^\circ$. The bearing of $B$ from $A$ is then $175^\circ$. Find the distance of $B$ from $P$, correct to $1$ decimal place. (Take $\sin 45^\circ = 0.7071$, $\sin 60^\circ = 0.8660$ and $\sin 75^\circ = 0.9659$.)",
  "$11.0$ km", ["$20.5$ km", "$13.4$ km", "$10.6$ km"], "A", r"""
**Angles of triangle $PAB$:**

- at $P$: $100^\circ - 40^\circ = 60^\circ$
- at $A$: $P$ is on bearing $40^\circ + 180^\circ = 220^\circ$, so $\angle PAB = 220^\circ - 175^\circ = 45^\circ$
- at $B$: $180^\circ - 60^\circ - 45^\circ = 75^\circ$

$PB$ is opposite $A$, and $PA$ is opposite $B$:

$PB = \dfrac{15 \times \sin 45^\circ}{\sin 75^\circ} = \dfrac{15 \times 0.7071}{0.9659} = 10.98\ldots \approx 11.0$ km

Option $20.5$ km has the sines the wrong way round. Option $13.4$ km uses $\sin 60^\circ$, which gives $AB$. Option $10.6$ km forgets to divide by $\sin 75^\circ$.
""", side(15, 75, 45), [side(15, 45, 75), side(15, 75, 60), 15 * sn(45)], rounded=True)

R = round(math.degrees(math.asin(10 * true(60) / (5 * math.sqrt(6)))), 9)
q("hard", BEAR, r"$Q$ is $10$ km from $P$ on a bearing of $060^\circ$. $R$ is due south of $Q$, and $PR = 5\sqrt{6}$ km. Find the bearing of $P$ from $R$.",
  r"$315^\circ$", [r"$045^\circ$", r"$135^\circ$", r"$225^\circ$"], "B", r"""
**Angle at $Q$:** the bearing of $P$ from $Q$ is $240^\circ$ and $R$ is due south ($180^\circ$), so $\angle PQR = 60^\circ$.

**Sine rule:** $\dfrac{\sin R}{PQ} = \dfrac{\sin Q}{PR}$

$\sin R = \dfrac{10 \times \sin 60^\circ}{5\sqrt{6}} = \dfrac{5\sqrt{3}}{5\sqrt{6}} = \dfrac{1}{\sqrt{2}}$, so $\angle PRQ = 45^\circ$

($135^\circ$ is not possible, because $60^\circ + 135^\circ$ is more than $180^\circ$.)

**Bearing:** $Q$ is due north of $R$, and $P$ is to the **west** of the line $RQ$. So the bearing of $P$ is $360^\circ - 45^\circ = 315^\circ$.

Option $045^\circ$ puts $P$ to the east of $RQ$. Option $135^\circ$ is the bearing of $R$ from $P$. Option $225^\circ$ measures the $45^\circ$ from south instead of north.
""", 360 - R, [R, 360 - R - 180, 180 + R])

paper.write(sys.argv[1])
