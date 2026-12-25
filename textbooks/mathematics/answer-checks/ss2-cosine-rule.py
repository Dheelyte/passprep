r"""SS2 Cosine rule questions (New General Mathematics SS2, Chapter 9).

Original questions that follow the chapter: the cosine rule for a side and for an angle, using it
with the sine rule, and bearings and distances. Figures are described in words, because the app
shows no diagrams. None copy the book's examples or exercises, and none repeat Chapter 5.

Checks: see mcq.py. third() is the cosine rule and angle() turns three sides into an angle. Any
cosine the student needs is given in the question; side() makes sure the 4-figure value leads to
the same rounded answer as the true value.
Usage: python3 ss2-cosine-rule.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Trigonometry")
RULE, BEAR = "Sine and cosine rules", "Bearings"
q = paper.q
root = math.sqrt

def cos(d): return math.cos(math.radians(d))
def third(b, c, A): return root(b * b + c * c - 2 * b * c * cos(A))
def cosine(a, b, c): return F(b * b + c * c - a * a, 2 * b * c)       # angle opposite side a
def angle(a, b, c): return math.degrees(math.acos(cosine(a, b, c)))

def side(b, c, A):
    """third(), after checking that the 4-figure cosine gives the same answer to 1 decimal place."""
    x, y = root(b * b + c * c - 2 * b * c * round(cos(A), 4)), third(b, c, A)
    assert f"{x:.1f}" == f"{y:.1f}", (x, y)
    return y

def at(start, dist, bearing):
    t = math.radians(bearing)
    return start[0] + dist * math.sin(t), start[1] + dist * math.cos(t)
def bearing(p, r): return math.degrees(math.atan2(r[0] - p[0], r[1] - p[1])) % 360
O = (0.0, 0.0)

# ======================= EASY =======================
a1, d1 = r"$a^2 = b^2 + c^2 - 2bc \cos A$", [r"$a^2 = b^2 + c^2 + 2bc \cos A$", r"$a^2 = b^2 + c^2 - 2bc \cos B$", r"$a^2 = b^2 + c^2 - bc \cos A$"]
a, b, c = 5, 6, 8
CA, CB = cosine(a, b, c), cosine(b, a, c)
assert [a * a == b * b + c * c - t for t in (2 * b * c * CA, -2 * b * c * CA, 2 * b * c * CB, b * c * CA)] == [True, False, False, False]
q("easy", RULE, r"In triangle $ABC$, the sides opposite angles $A$, $B$ and $C$ are $a$, $b$ and $c$. Which of these is the cosine rule?",
  a1, d1, "A", r"""
The **cosine rule** gives one side from the other two sides and the angle **between** them:

$a^2 = b^2 + c^2 - 2bc \cos A$

The angle $A$ is opposite the side $a$, and it lies between $b$ and $c$.

Option $a^2 = b^2 + c^2 + 2bc \cos A$ has the wrong sign. Option $a^2 = b^2 + c^2 - 2bc \cos B$ uses an angle that is not between $b$ and $c$. Option $a^2 = b^2 + c^2 - bc \cos A$ leaves out the $2$.
""", a1, d1, hand=True)

q("easy", RULE, r"In triangle $ABC$, $b = 8$ cm, $c = 15$ cm and $A = 60^\circ$. Find $a$.",
  "$13$ cm", ["$17$ cm", r"$\sqrt{409}$ cm", "$169$ cm"], "B", r"""
$a^2 = b^2 + c^2 - 2bc \cos A$

$= 8^2 + 15^2 - 2 \times 8 \times 15 \times \cos 60^\circ$

$= 64 + 225 - 240 \times 0.5 = 289 - 120 = 169$

$a = \sqrt{169} = 13$ cm

Option $17$ cm uses Pythagoras' rule, but there is no right angle. Option $\sqrt{409}$ cm adds the $120$ instead of subtracting it. Option $169$ cm is $a^2$; take the square root.
""", third(8, 15, 60), [root(8 ** 2 + 15 ** 2), third(8, 15, 120), 169])

q("easy", RULE, r"In triangle $ABC$, $a = 5$ cm, $b = 6$ cm and $c = 7$ cm. Find $\cos C$.",
  r"$\frac{1}{5}$", [r"$-\frac{1}{5}$", r"$\frac{2}{5}$", r"$\frac{5}{7}$"], "C", r"""
Make $\cos C$ the subject of $c^2 = a^2 + b^2 - 2ab \cos C$:

$\cos C = \dfrac{a^2 + b^2 - c^2}{2ab} = \dfrac{25 + 36 - 49}{2 \times 5 \times 6} = \dfrac{12}{60} = \dfrac{1}{5}$

Option $-\frac{1}{5}$ subtracts the wrong way round, $49 - 25 - 36$. Option $\frac{2}{5}$ divides by $ab$ instead of $2ab$. Option $\frac{5}{7}$ is $\cos A$, with $a^2$ taken away instead of $c^2$.
""", cosine(7, 5, 6), [-cosine(7, 5, 6), 2 * cosine(7, 5, 6), cosine(5, 6, 7)])

a4, d4 = "Two sides and the angle between them", ["Two angles and one side", "Three angles", "One side and one angle"]
q("easy", RULE, "Which information about a triangle lets you use the cosine rule straight away to find another side?",
  a4, d4, "D", r"""
In $a^2 = b^2 + c^2 - 2bc \cos A$ you need two sides, $b$ and $c$, and the angle $A$ **between** them.

Option "Two angles and one side" is for the sine rule. Option "Three angles" fixes the shape but not the size, so no side can be found. Option "One side and one angle" is not enough for either rule.
""", a4, d4, hand=True)

q("easy", RULE, r"In triangle $ABC$, $a = 3$ cm, $b = 5$ cm and $c = 7$ cm. Find $C$.",
  r"$120^\circ$", [r"$60^\circ$", r"$150^\circ$", r"$90^\circ$"], "A", r"""
$\cos C = \dfrac{a^2 + b^2 - c^2}{2ab} = \dfrac{9 + 25 - 49}{2 \times 3 \times 5} = \dfrac{-15}{30} = -\dfrac{1}{2}$

The cosine is negative, so $C$ is **obtuse**:

$C = 180^\circ - 60^\circ = 120^\circ$

Option $60^\circ$ loses the minus sign. Option $150^\circ$ uses $\frac{1}{2}$ as a sine, $180^\circ - 30^\circ$. Option $90^\circ$ would need $a^2 + b^2 = c^2$, but $34$ is not $49$.
""", angle(7, 3, 5), [180 - angle(7, 3, 5), 150, 90])

a6, d6 = r"$-\cos 70^\circ$", [r"$\cos 70^\circ$", r"$\cos 20^\circ$", r"$-\cos 20^\circ$"]
q("easy", RULE, r"Which of these is equal to $\cos 110^\circ$?",
  a6, d6, "B", r"""
For an obtuse angle, $\cos \theta = -\cos(180^\circ - \theta)$:

$\cos 110^\circ = -\cos(180^\circ - 110^\circ) = -\cos 70^\circ$

Option $\cos 70^\circ$ loses the minus sign; the cosine of an obtuse angle is negative. Options $\cos 20^\circ$ and $-\cos 20^\circ$ use $110^\circ - 90^\circ$ instead of $180^\circ - 110^\circ$.
""", cos(110), [cos(70), cos(20), -cos(20)])

a7, d7 = "Obtuse-angled", ["Acute-angled", "Right-angled", "Equilateral"]
assert 8 ** 2 > 5 ** 2 + 6 ** 2 and 8 < 5 + 6
q("easy", RULE, "A triangle has sides of $5$ cm, $6$ cm and $8$ cm. Which word describes it?",
  a7, d7, "C", r"""
Look at the longest side, because the largest angle is opposite it. Compare its square with the sum of the other two squares:

$8^2 = 64$ and $5^2 + 6^2 = 61$

$64$ is **greater** than $61$, so the cosine of the largest angle is negative and the angle is obtuse.

Option "Acute-angled" would need the longest side squared to be less than $61$. Option "Right-angled" would need it to be equal to $61$. Option "Equilateral" would need three equal sides.
""", a7, d7, hand=True)

d = math.dist(at(O, 15, 30), at(O, 40, 90))
q("easy", BEAR, r"From a port $P$, ship $A$ is $15$ km away on a bearing of $030^\circ$, and ship $B$ is $40$ km away on a bearing of $090^\circ$. How far apart are the ships?",
  "$35$ km", ["$55$ km", r"$5\sqrt{73}$ km", r"$5\sqrt{97}$ km"], "D", r"""
$\angle APB = 90^\circ - 30^\circ = 60^\circ$

By the cosine rule:

$AB^2 = 15^2 + 40^2 - 2 \times 15 \times 40 \times \cos 60^\circ$

$= 225 + 1\,600 - 600 = 1\,225$

$AB = \sqrt{1\,225} = 35$ km

Option $55$ km adds the two distances. Option $5\sqrt{73}$ km uses Pythagoras' rule, but the angle is not $90^\circ$. Option $5\sqrt{97}$ km adds the $600$ instead of subtracting it.
""", d, [15 + 40, root(15 ** 2 + 40 ** 2), third(15, 40, 120)])

# ======================= MEDIUM =======================
q("medium", RULE, r"In triangle $ABC$, $b = 7$ cm, $c = 8$ cm and $A = 120^\circ$. Find $a$.",
  "$13$ cm", [r"$\sqrt{57}$ cm", r"$\sqrt{113}$ cm", "$15$ cm"], "A", r"""
$\cos 120^\circ = -\cos 60^\circ = -0.5$

$a^2 = 7^2 + 8^2 - 2 \times 7 \times 8 \times (-0.5)$

$= 49 + 64 + 56 = 169$

$a = 13$ cm

Option $\sqrt{57}$ cm uses $+0.5$ for $\cos 120^\circ$. Option $\sqrt{113}$ cm uses Pythagoras' rule, as if $A$ were $90^\circ$. Option $15$ cm adds the two sides; the third side must be shorter than that.
""", third(7, 8, 120), [third(7, 8, 60), root(7 ** 2 + 8 ** 2), 7 + 8])

q("medium", RULE, r"In triangle $ABC$, $b = 6$ cm, $c = 9$ cm and $A = 40^\circ$. Find $a$, correct to $1$ decimal place. (Take $\cos 40^\circ = 0.7660$.)",
  "$5.9$ cm", ["$10.8$ cm", "$2.6$ cm", "$14.1$ cm"], "B", r"""
$a^2 = 6^2 + 9^2 - 2 \times 6 \times 9 \times \cos 40^\circ$

$= 117 - 108 \times 0.7660$

$= 117 - 82.73 = 34.27$

$a = \sqrt{34.27} = 5.9$ cm (check: $5.85^2 = 34.2$ and $5.9^2 = 34.8$)

Option $10.8$ cm is $\sqrt{117}$, which uses Pythagoras' rule. Option $2.6$ cm works out $117 - 108$ first; multiply before you subtract. Option $14.1$ cm adds $82.73$ instead of subtracting it.
""", side(6, 9, 40), [root(117), root((117 - 108) * cos(40)), third(6, 9, 140)], rounded=True)

q("medium", RULE, r"The sides of a parallelogram are $6$ cm and $10$ cm, and one of its angles is $60^\circ$. Find the length of its **longer** diagonal.",
  "$14$ cm", [r"$2\sqrt{19}$ cm", r"$2\sqrt{34}$ cm", "$16$ cm"], "C", r"""
The angles of the parallelogram are $60^\circ$ and $180^\circ - 60^\circ = 120^\circ$. The longer diagonal is opposite the larger angle, $120^\circ$:

$d^2 = 6^2 + 10^2 - 2 \times 6 \times 10 \times \cos 120^\circ$

$= 136 - 120 \times (-0.5) = 136 + 60 = 196$

$d = 14$ cm

Option $2\sqrt{19}$ cm is the shorter diagonal, opposite $60^\circ$. Option $2\sqrt{34}$ cm is $\sqrt{136}$, which is right only for a rectangle. Option $16$ cm adds the two sides.
""", third(6, 10, 120), [third(6, 10, 60), root(136), 6 + 10])

q("medium", RULE, r"In triangle $ABC$, $a = 19$ cm, $b = 16$ cm and $c = 21$ cm. Find $A$.",
  r"$60^\circ$", [r"$120^\circ$", r"$30^\circ$", r"$90^\circ$"], "D", r"""
$\cos A = \dfrac{b^2 + c^2 - a^2}{2bc} = \dfrac{256 + 441 - 361}{2 \times 16 \times 21} = \dfrac{336}{672} = \dfrac{1}{2}$

$A = 60^\circ$

Option $120^\circ$ has a cosine of $-\frac{1}{2}$; it comes from subtracting the wrong way round. Option $30^\circ$ has a **sine** of $\frac{1}{2}$. Option $90^\circ$ would need $b^2 + c^2 = a^2$, but $697$ is not $361$.
""", angle(19, 16, 21), [180 - angle(19, 16, 21), 30, 90])

assert abs(third(5, 16, 120) - 19) < 1e-9
sB = 5 * root(3) / 2 / 19
q("medium", RULE, r"In triangle $ABC$, $b = 5$ cm, $c = 16$ cm and $A = 120^\circ$. Find the exact value of $\sin B$. (Take $\sin 120^\circ = \frac{\sqrt{3}}{2}$ and $\cos 120^\circ = -\frac{1}{2}$.)",
  r"$\frac{5\sqrt{3}}{38}$", [r"$\frac{8\sqrt{3}}{19}$", r"$\frac{5}{38}$", r"$\frac{19\sqrt{3}}{10}$"], "A", r"""
First find $a$ with the cosine rule:

$a^2 = 5^2 + 16^2 - 2 \times 5 \times 16 \times \left(-\dfrac{1}{2}\right) = 25 + 256 + 80 = 361$

$a = 19$ cm

Now use the sine rule:

$\dfrac{\sin B}{5} = \dfrac{\sin 120^\circ}{19}$

$\sin B = \dfrac{5}{19} \times \dfrac{\sqrt{3}}{2} = \dfrac{5\sqrt{3}}{38}$

Option $\frac{8\sqrt{3}}{19}$ is $\sin C$; it uses $16$ instead of $5$. Option $\frac{5}{38}$ uses $\frac{1}{2}$ for $\sin 120^\circ$. Option $\frac{19\sqrt{3}}{10}$ has $\frac{5}{19}$ upside down, and it is more than $1$, which is impossible for a sine.
""", sB, [16 * root(3) / 2 / 19, F(5, 38), 19 * root(3) / 10])

q("medium", RULE, "The hour hand of a clock is $5$ cm long and the minute hand is $8$ cm long. How far apart are the tips of the hands at 2 o'clock?",
  "$7$ cm", [r"$\sqrt{89}$ cm", r"$\sqrt{129}$ cm", "$3$ cm"], "B", r"""
The $12$ hours are spread over $360^\circ$, so each hour is $30^\circ$. At 2 o'clock the angle between the hands is $2 \times 30^\circ = 60^\circ$.

$d^2 = 5^2 + 8^2 - 2 \times 5 \times 8 \times \cos 60^\circ$

$= 89 - 40 = 49$

$d = 7$ cm

Option $\sqrt{89}$ cm uses Pythagoras' rule, which is right only at 3 o'clock and 9 o'clock. Option $\sqrt{129}$ cm adds the $40$ instead of subtracting it. Option $3$ cm subtracts the lengths, which is right only when the hands point the same way.
""", third(5, 8, 60), [root(89), third(5, 8, 120), 8 - 5])

A = at(O, 9, 40); B = at(A, 15, 100)
q("medium", BEAR, r"Bola walks $9$ km from $P$ to $Q$ on a bearing of $040^\circ$. Then Bola walks $15$ km from $Q$ to $R$ on a bearing of $100^\circ$. Find the distance $PR$.",
  "$21$ km", [r"$3\sqrt{19}$ km", r"$3\sqrt{34}$ km", "$24$ km"], "C", r"""
Find $\angle PQR$ first. At $Q$, the bearing back to $P$ is $040^\circ + 180^\circ = 220^\circ$, and the bearing of $R$ is $100^\circ$:

$\angle PQR = 220^\circ - 100^\circ = 120^\circ$

By the cosine rule:

$PR^2 = 9^2 + 15^2 - 2 \times 9 \times 15 \times \cos 120^\circ$

$= 306 + 135 = 441$

$PR = 21$ km

Option $3\sqrt{19}$ km uses $60^\circ$, the change of direction, instead of $120^\circ$. Option $3\sqrt{34}$ km uses Pythagoras' rule. Option $24$ km is the distance walked.
""", math.dist(O, B), [third(9, 15, 60), root(306), 9 + 15])

x = next(x for x in range(1, 100) if x * x + 49 - 7 * x == 169)
q("medium", RULE, r"In triangle $ABC$, $A = 60^\circ$, $a = 13$ cm and $c = 7$ cm. Find $b$.",
  "$15$ cm", ["$8$ cm", r"$2\sqrt{30}$ cm", r"$\sqrt{218}$ cm"], "D", r"""
Put the values into $a^2 = b^2 + c^2 - 2bc \cos A$:

$169 = b^2 + 49 - 2 \times b \times 7 \times 0.5$

$b^2 - 7b - 120 = 0$

$(b - 15)(b + 8) = 0$

A length can't be negative, so $b = 15$ cm.

Option $8$ cm takes the root $-8$ without its sign. Option $2\sqrt{30}$ cm is $\sqrt{13^2 - 7^2}$, which uses Pythagoras' rule. Option $\sqrt{218}$ cm is $\sqrt{13^2 + 7^2}$, also Pythagoras' rule.
""", x, [8, root(13 ** 2 - 7 ** 2), root(13 ** 2 + 7 ** 2)])

q("medium", BEAR, r"From a village $V$, town $A$ is $12$ km away on a bearing of $020^\circ$, and town $B$ is $20$ km away on a bearing of $260^\circ$. Find the distance between the towns.",
  "$28$ km", [r"$4\sqrt{19}$ km", r"$4\sqrt{34}$ km", "$32$ km"], "A", r"""
Going round from $020^\circ$ to $260^\circ$ is $240^\circ$, so the angle inside the triangle is

$\angle AVB = 360^\circ - 240^\circ = 120^\circ$

By the cosine rule:

$AB^2 = 12^2 + 20^2 - 2 \times 12 \times 20 \times \cos 120^\circ$

$= 544 + 240 = 784$

$AB = 28$ km

Option $4\sqrt{19}$ km uses $+0.5$ for $\cos 120^\circ$. Option $4\sqrt{34}$ km is $\sqrt{544}$, which uses Pythagoras' rule. Option $32$ km adds the two distances.
""", math.dist(at(O, 12, 20), at(O, 20, 260)), [third(12, 20, 60), root(544), 12 + 20])

q("medium", RULE, "The sides of a triangle are in the ratio $4 : 5 : 6$. Find the cosine of its **smallest** angle.",
  r"$\frac{3}{4}$", [r"$\frac{1}{8}$", r"$\frac{9}{16}$", r"$-\frac{3}{4}$"], "B", r"""
The angles depend only on the ratio, so use sides of $4$, $5$ and $6$ units. The smallest angle is opposite the shortest side, $4$:

$\cos \theta = \dfrac{5^2 + 6^2 - 4^2}{2 \times 5 \times 6} = \dfrac{45}{60} = \dfrac{3}{4}$

Option $\frac{1}{8}$ is the cosine of the largest angle, opposite $6$. Option $\frac{9}{16}$ is the cosine of the angle opposite $5$. Option $-\frac{3}{4}$ subtracts the wrong way round; the smallest angle is always acute.
""", cosine(4, 5, 6), [cosine(6, 4, 5), cosine(5, 4, 6), -cosine(4, 5, 6)])

q("medium", RULE, r"In triangle $ABC$, $AB = AC = 6$ cm and $\angle BAC = 120^\circ$. Find $BC$.",
  r"$6\sqrt{3}$ cm", ["$6$ cm", r"$6\sqrt{2}$ cm", "$12$ cm"], "C", r"""
$BC^2 = 6^2 + 6^2 - 2 \times 6 \times 6 \times \cos 120^\circ$

$= 72 - 72 \times (-0.5) = 72 + 36 = 108$

$BC = \sqrt{108} = \sqrt{36 \times 3} = 6\sqrt{3}$ cm

Option $6$ cm uses $+0.5$ for $\cos 120^\circ$, which would make the triangle equilateral. Option $6\sqrt{2}$ cm is $\sqrt{72}$, which uses Pythagoras' rule. Option $12$ cm adds $AB$ and $AC$.
""", third(6, 6, 120), [third(6, 6, 60), root(72), 12])

# ======================= HARD =======================
Q_ = at(O, 10, 40); R = at(Q_, 10, 100)
q("hard", BEAR, r"A boat sails $10$ km from $P$ to $Q$ on a bearing of $040^\circ$, and then $10$ km from $Q$ to $R$ on a bearing of $100^\circ$. On what bearing must it sail to go straight back from $R$ to $P$?",
  r"$250^\circ$", [r"$070^\circ$", r"$280^\circ$", r"$220^\circ$"], "D", r"""
At $Q$, the bearing of $P$ is $040^\circ + 180^\circ = 220^\circ$, so $\angle PQR = 220^\circ - 100^\circ = 120^\circ$.

$PQ = QR$, so the other two angles are equal:

$\angle QPR = \dfrac{180^\circ - 120^\circ}{2} = 30^\circ$

Bearing of $R$ from $P = 040^\circ + 30^\circ = 070^\circ$

Bearing of $P$ from $R = 070^\circ + 180^\circ = 250^\circ$

Option $070^\circ$ is the bearing of $R$ from $P$. Option $280^\circ$ is the bearing of $Q$ from $R$. Option $220^\circ$ is the bearing of $P$ from $Q$.
""", bearing(R, O), [bearing(O, R), bearing(R, Q_), bearing(Q_, O)])

AC = third(3, 5, 120)
x = next(x for x in range(1, 50) if abs(third(5, x, 60) - AC) < 1e-9)
q("hard", RULE, r"$ABCD$ is a cyclic quadrilateral with $AB = 3$ cm, $BC = 5$ cm, $AD = 5$ cm and $\angle ABC = 120^\circ$. Find $CD$.",
  "$8$ cm", ["$3$ cm", r"$2\sqrt{6}$ cm", "$7$ cm"], "A", r"""
In triangle $ABC$:

$AC^2 = 3^2 + 5^2 - 2 \times 3 \times 5 \times \cos 120^\circ = 34 + 15 = 49$

Opposite angles of a cyclic quadrilateral add up to $180^\circ$, so $\angle ADC = 60^\circ$. Let $CD = x$ cm. In triangle $ACD$:

$49 = 5^2 + x^2 - 2 \times 5 \times x \times \cos 60^\circ$

$x^2 - 5x - 24 = 0$

$(x - 8)(x + 3) = 0$, so $x = 8$

Option $3$ cm uses $120^\circ$ for $\angle ADC$ as well. Option $2\sqrt{6}$ cm uses Pythagoras' rule in triangle $ACD$. Option $7$ cm is the length of $AC$.
""", x, [next(x for x in range(1, 50) if abs(third(5, x, 120) - AC) < 1e-9), root(49 - 25), AC])

m = third(7, 7, angle(11, 7, 14))
q("hard", RULE, r"In triangle $ABC$, $AB = 7$ cm, $AC = 11$ cm and $BC = 14$ cm. $M$ is the mid-point of $BC$. Find $AM$.",
  "$6$ cm", ["$9$ cm", r"$7\sqrt{2}$ cm", r"$4\sqrt{10}$ cm"], "B", r"""
Find $\cos B$ in triangle $ABC$:

$\cos B = \dfrac{7^2 + 14^2 - 11^2}{2 \times 7 \times 14} = \dfrac{124}{196} = \dfrac{31}{49}$

$BM = 14 \div 2 = 7$ cm. Now use triangle $ABM$:

$AM^2 = 7^2 + 7^2 - 2 \times 7 \times 7 \times \dfrac{31}{49} = 98 - 62 = 36$

$AM = 6$ cm

Option $9$ cm is the mean of $AB$ and $AC$. Option $7\sqrt{2}$ cm is $\sqrt{98}$, which uses Pythagoras' rule in triangle $ABM$. Option $4\sqrt{10}$ cm is $\sqrt{98 + 62}$; the $62$ should be subtracted.
""", m, [F(7 + 11, 2), root(98), root(98 + 62)])

d = math.dist(at(O, 30, 35), at(O, 48, 95))
q("hard", BEAR, r"Two ships leave a port at the same time. One sails at $10$ km/h on a bearing of $035^\circ$. The other sails at $16$ km/h on a bearing of $095^\circ$. How far apart are they after $3$ hours?",
  "$42$ km", ["$14$ km", r"$6\sqrt{89}$ km", "$78$ km"], "C", r"""
After $3$ hours the ships have sailed $30$ km and $48$ km. The angle between their paths is $95^\circ - 35^\circ = 60^\circ$.

$d^2 = 30^2 + 48^2 - 2 \times 30 \times 48 \times \cos 60^\circ$

$= 900 + 2\,304 - 1\,440 = 1\,764$

$d = 42$ km

Option $14$ km is their distance apart after only $1$ hour. Option $6\sqrt{89}$ km is $\sqrt{3\,204}$, which uses Pythagoras' rule. Option $78$ km adds the distances sailed.
""", d, [third(10, 16, 60), root(900 + 2304), 30 + 48])

cB = cosine(15, 13, 14); sB = F(12, 13); assert cB ** 2 + sB ** 2 == 1
s = F(13 + 14 + 15, 2); assert s * (s - 13) * (s - 14) * (s - 15) == 84 ** 2
q("hard", RULE, r"In triangle $ABC$, $AB = 13$ cm, $BC = 14$ cm and $AC = 15$ cm. Use $\cos B$ to find the area of the triangle.",
  "$84$ cm²", ["$35$ cm²", "$168$ cm²", "$91$ cm²"], "D", r"""
$\cos B = \dfrac{13^2 + 14^2 - 15^2}{2 \times 13 \times 14} = \dfrac{140}{364} = \dfrac{5}{13}$

In a right-angled triangle with hypotenuse $13$ and adjacent side $5$, the opposite side is $\sqrt{13^2 - 5^2} = 12$. So $\sin B = \dfrac{12}{13}$.

Area $= \dfrac{1}{2} \times AB \times BC \times \sin B = \dfrac{1}{2} \times 13 \times 14 \times \dfrac{12}{13} = 84$ cm²

Option $35$ cm² uses $\cos B$ in the area formula instead of $\sin B$. Option $168$ cm² leaves out the $\frac{1}{2}$. Option $91$ cm² is $\frac{1}{2} \times 13 \times 14$, as if $B$ were $90^\circ$.
""", F(13 * 14, 2) * sB, [F(13 * 14, 2) * cB, 13 * 14 * sB, F(13 * 14, 2)])

d = side(7, 9, 70)
assert abs(d - math.dist(at(O, 7, 60), at(O, 9, 130))) < 1e-9
q("hard", BEAR, r"$B$ is $7$ km from $A$ on a bearing of $060^\circ$, and $C$ is $9$ km from $A$ on a bearing of $130^\circ$. How much shorter is it to go straight from $B$ to $C$ than to go through $A$? Give your answer correct to $1$ decimal place. (Take $\cos 70^\circ = 0.3420$.)",
  "$6.7$ km", ["$9.3$ km", "$4.6$ km", "$2.8$ km"], "A", r"""
$\angle BAC = 130^\circ - 60^\circ = 70^\circ$

$BC^2 = 7^2 + 9^2 - 2 \times 7 \times 9 \times 0.3420$

$= 130 - 43.09 = 86.91$

$BC = \sqrt{86.91} = 9.32$ km

Through $A$, the distance is $7 + 9 = 16$ km.

Difference $= 16 - 9.32 = 6.7$ km

Option $9.3$ km is the distance $BC$ itself. Option $4.6$ km uses Pythagoras' rule for $BC$, which gives $11.4$ km. Option $2.8$ km adds the $43.09$ instead of subtracting it, which gives $13.2$ km.
""", 16 - d, [d, 16 - root(130), 16 - third(7, 9, 110)], rounded=True)

t = angle(19, 5, 21)
q("hard", BEAR, r"$B$ is $5$ km due east of $A$. $C$ is $21$ km from $A$ and $19$ km from $B$, and it is on the **north** side of the line $AB$. Find the bearing of $C$ from $A$.",
  r"$030^\circ$", [r"$060^\circ$", r"$150^\circ$", r"$120^\circ$"], "B", r"""
Find the angle at $A$ with the cosine rule:

$\cos A = \dfrac{5^2 + 21^2 - 19^2}{2 \times 5 \times 21} = \dfrac{105}{210} = \dfrac{1}{2}$

$\angle BAC = 60^\circ$

$B$ is due east, on a bearing of $090^\circ$. $C$ is $60^\circ$ from this line, on the north side:

Bearing of $C = 090^\circ - 60^\circ = 030^\circ$

Option $060^\circ$ is the angle between $AB$ and $AC$; a bearing is measured from north. Option $150^\circ$ is $090^\circ + 60^\circ$, for $C$ on the **south** side. Option $120^\circ$ takes $\cos A$ as $-\frac{1}{2}$.
""", 90 - t, [t, 90 + t, 180 - t])

paper.write(sys.argv[1])
