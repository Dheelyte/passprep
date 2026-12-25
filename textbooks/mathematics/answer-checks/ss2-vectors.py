r"""SS2 Vectors questions (New General Mathematics SS2, Chapter 13).

Original questions that follow the chapter: displacement and position vectors, sums, differences
and multiples, magnitude, unit vectors, components, direction and vector algebra.
None copy the book's examples or exercises.

In this script a column vector is written <3,-2>; q() turns it into LaTeX.
Checks: see mcq.py. Vector expressions are worked out with numbers in place of the letters.
Usage: python3 ss2-vectors.py <out.csv>
"""
import math, os, re, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper, Column, Pair, LETTERS as L

paper = Paper("Mathematics", "Vectors and Transformation")
def tex(s): return re.sub(r"<([^<>,]+),([^<>,]+)>", r"\\begin{pmatrix} \1 \\\\ \2 \\end{pmatrix}", s)
def q(diff, stem, answer, wrong_opts, letter, expl, *rest, **kw):
    paper.q(diff, "Vectors in a plane", tex(stem), tex(answer), [tex(d) for d in wrong_opts], letter, tex(expl), *rest, **kw)

class V(tuple):
    def __new__(cls, x, y): return super().__new__(cls, (F(x), F(y)))
    def __add__(s, o): return V(s[0] + o[0], s[1] + o[1])
    def __sub__(s, o): return V(s[0] - o[0], s[1] - o[1])
    def __rmul__(s, k): return V(F(k) * s[0], F(k) * s[1])
    def __abs__(s): return math.hypot(*s)
def point(p): return f"$({p[0]}, {p[1]})$"
a_, b_, i_, j_ = L["a"], L["b"], L["i"], L["j"]
def ij(v): return v[0] * i_ + v[1] * j_

# ======================= EASY =======================
A, B = V(2, 5), V(7, 3)
q("easy", r"$A$ is the point $(2, 5)$ and $B$ is the point $(7, 3)$. Write $\overrightarrow{AB}$ as a column vector.",
  "$<5,-2>$", ["$<-5,2>$", "$<9,8>$", "$<5,2>$"], "A", r"""
$\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA} = <7,3> - <2,5> = <5,-2>$

From $A$ to $B$ you move $5$ to the right and $2$ **down**.

Option $<-5,2>$ is $\overrightarrow{BA}$, the opposite direction. Option $<9,8>$ adds the coordinates instead of subtracting. Option $<5,2>$ loses the minus sign: $3 - 5 = -2$.
""", Column(B - A), [Column(A - B), Column(A + B), Column((5, 2))])

a, b = V(3, -1), V(2, 6)
q("easy", r"If $\mathbf{a} = <3,-1>$ and $\mathbf{b} = <2,6>$, find $\mathbf{a} + \mathbf{b}$.",
  "$<5,5>$", ["$<1,-7>$", "$<5,7>$", "$<6,-6>$"], "B", r"""
Add the top numbers, and add the bottom numbers:

$\mathbf{a} + \mathbf{b} = <3 + 2,-1 + 6> = <5,5>$

Option $<1,-7>$ is $\mathbf{a} - \mathbf{b}$. Option $<5,7>$ ignores the minus sign of $-1$. Option $<6,-6>$ multiplies the numbers instead of adding them.
""", Column(a + b), [Column(a - b), Column((5, 1 + 6)), Column((3 * 2, -1 * 6))])

q("easy", r"Find the magnitude of the vector $<-9,12>$.",
  "$15$", ["$3$", "$21$", r"$3\sqrt{7}$"], "C", r"""
The magnitude of $<x,y>$ is $\sqrt{x^2 + y^2}$:

$\sqrt{(-9)^2 + 12^2} = \sqrt{81 + 144} = \sqrt{225} = 15$

Option $3$ adds the two numbers, $-9 + 12$. Option $21$ adds their sizes, $9 + 12$. Option $3\sqrt{7}$ is $\sqrt{144 - 81}$; the square of $-9$ is $+81$, so add it.
""", abs(V(-9, 12)), [-9 + 12, 9 + 12, math.sqrt(144 - 81)])

a4, d4 = "Velocity", ["Mass", "Temperature", "Volume"]
q("easy", "Which of these is a **vector** quantity?",
  a4, d4, "D", r"""
A vector has both a size and a **direction**. Velocity is speed in a given direction, such as $60$ km/h due north, so it is a vector.

Option "Mass", option "Temperature" and option "Volume" have a size but no direction. They are scalars.
""", a4, d4, hand=True)

p = V(4, -6)
q("easy", r"If $\mathbf{p} = <4,-6>$, find $3\mathbf{p}$.",
  "$<12,-18>$", ["$<12,-6>$", "$<7,-3>$", "$<-12,18>$"], "A", r"""
Multiply **both** numbers by $3$:

$3\mathbf{p} = <3 \times 4,3 \times (-6)> = <12,-18>$

Option $<12,-6>$ multiplies only the top number. Option $<7,-3>$ adds $3$ to each number. Option $<-12,18>$ is $-3\mathbf{p}$, which points the opposite way.
""", Column(3 * p), [Column((12, -6)), Column((4 + 3, -6 + 3)), Column(-3 * p)])

q("easy", r"$\mathbf{i}$ and $\mathbf{j}$ are the unit vectors along the $x$-axis and the $y$-axis. Write $<-4,1>$ in terms of $\mathbf{i}$ and $\mathbf{j}$.",
  r"$-4\mathbf{i} + \mathbf{j}$", [r"$\mathbf{i} - 4\mathbf{j}$", r"$4\mathbf{i} + \mathbf{j}$", r"$-4\mathbf{i} - \mathbf{j}$"], "B", r"""
The top number goes with $\mathbf{i}$ and the bottom number goes with $\mathbf{j}$:

$<-4,1> = -4\mathbf{i} + 1\mathbf{j} = -4\mathbf{i} + \mathbf{j}$

Option $\mathbf{i} - 4\mathbf{j}$ has the two numbers the wrong way round. Option $4\mathbf{i} + \mathbf{j}$ loses the minus sign. Option $-4\mathbf{i} - \mathbf{j}$ gives the minus sign to both parts.
""", ij((-4, 1)), [ij((1, -4)), ij((4, 1)), ij((-4, -1))])

pt = {"P": V(1, 4), "Q": V(5, -2), "R": V(-3, 7), "S": V(6, 11)}
def arrow(s): return pt[s[1]] - pt[s[0]]
total = arrow("PQ") + arrow("QR") + arrow("RS")
a7, d7 = r"$\overrightarrow{PS}$", [r"$\overrightarrow{SP}$", r"$\overrightarrow{PR}$", r"$\overrightarrow{QS}$"]
assert [arrow(o[17:19]) == total for o in [a7, *d7]] == [True, False, False, False]
q("easy", r"$P$, $Q$, $R$ and $S$ are four points. Which vector is equal to $\overrightarrow{PQ} + \overrightarrow{QR} + \overrightarrow{RS}$?",
  a7, d7, "C", r"""
Each vector starts where the one before it ends:

$P \to Q \to R \to S$

The whole journey goes from $P$ to $S$, so the sum is $\overrightarrow{PS}$.

Option $\overrightarrow{SP}$ is the journey back, in the opposite direction. Option $\overrightarrow{PR}$ is only the first two vectors. Option $\overrightarrow{QS}$ is only the last two vectors.
""", a7, d7)

P, t = V(-3, 4), V(5, -7)
q("easy", r"The point $(-3, 4)$ is translated by the vector $<5,-7>$. Find the coordinates of its image.",
  "$(2, -3)$", ["$(-8, 11)$", "$(8, -11)$", "$(2, 11)$"], "D", r"""
Add the vector to the position vector of the point:

$<-3,4> + <5,-7> = <2,-3>$

The image is $(2, -3)$.

Option $(-8, 11)$ subtracts the vector. Option $(8, -11)$ subtracts the point from the vector. Option $(2, 11)$ adds $7$ instead of $-7$.
""", point(P + t), [point(P - t), point(t - P), point(P + V(5, 7))])

# ======================= MEDIUM =======================
a, b = V(2, -3), V(-1, 4)
q("medium", r"If $\mathbf{a} = <2,-3>$ and $\mathbf{b} = <-1,4>$, find $3\mathbf{a} - 2\mathbf{b}$.",
  "$<8,-17>$", ["$<4,-1>$", "$<8,-1>$", "$<7,-13>$"], "A", r"""
$3\mathbf{a} = <6,-9>$ and $2\mathbf{b} = <-2,8>$

$3\mathbf{a} - 2\mathbf{b} = <6 - (-2),-9 - 8> = <8,-17>$

Option $<4,-1>$ is $3\mathbf{a} + 2\mathbf{b}$. Option $<8,-1>$ subtracts the top numbers but adds the bottom ones. Option $<7,-13>$ is $3\mathbf{a} - \mathbf{b}$.
""", Column(3 * a - 2 * b), [Column(3 * a + 2 * b), Column((8, -9 + 8)), Column(3 * a - b)])

A, B = V(-1, 2), V(5, 10)
q("medium", r"$A$ is the point $(-1, 2)$ and $B$ is the point $(5, 10)$. Find $|\overrightarrow{AB}|$.",
  "$10$", [r"$4\sqrt{10}$", "$14$", "$100$"], "B", r"""
$\overrightarrow{AB} = <5 - (-1),10 - 2> = <6,8>$

$|\overrightarrow{AB}| = \sqrt{6^2 + 8^2} = \sqrt{100} = 10$

Option $4\sqrt{10}$ adds the coordinates instead of subtracting: $\sqrt{4^2 + 12^2}$. Option $14$ is $6 + 8$. Option $100$ is the square of the magnitude.
""", abs(B - A), [abs(A + B), 6 + 8, 6 ** 2 + 8 ** 2])

q("medium", r"The vectors $<k,6>$ and $<2,-3>$ are parallel. Find $k$.",
  "$-4$", ["$4$", "$-9$", "$11$"], "C", r"""
Parallel vectors are multiples of each other. Compare the bottom numbers:

$6 = -2 \times (-3)$, so the multiplier is $-2$.

$k = -2 \times 2 = -4$

**Check:** $-2<2,-3> = <-4,6>$ ✓

Option $4$ loses the minus sign of the multiplier. Option $-9$ uses the ratio upside down, $6 \times \left(-\frac{3}{2}\right)$. Option $11$ adds $9$ to both numbers of $<2,-3>$; parallel vectors are found by multiplying, not adding.
""", 2 * F(6, -3), [2 * F(6, 3), 6 * F(-3, 2), 2 + (6 + 3)])

A, B = V(1, 6), V(7, -2)
q("medium", r"The position vectors of $A$ and $B$ are $<1,6>$ and $<7,-2>$. Find the position vector of the mid-point of $AB$.",
  "$<4,2>$", ["$<3,-4>$", "$<8,4>$", "$<-3,4>$"], "D", r"""
The position vector of the mid-point is half of the **sum** of the position vectors:

$\dfrac{1}{2}\left(<1,6> + <7,-2>\right) = \dfrac{1}{2}<8,4> = <4,2>$

Option $<3,-4>$ is $\frac{1}{2}\overrightarrow{AB}$, the journey from $A$ to the mid-point, not from the origin. Option $<8,4>$ is the sum without halving. Option $<-3,4>$ is $\frac{1}{2}\overrightarrow{BA}$.
""", Column(F(1, 2) * (A + B)), [Column(F(1, 2) * (B - A)), Column(A + B), Column(F(1, 2) * (A - B))])

q("medium", r"$O$, $A$ and $B$ are three points, with $\overrightarrow{OA} = \mathbf{a}$ and $\overrightarrow{OB} = \mathbf{b}$. $P$ is the point on $AB$ such that $AP : PB = 1 : 2$. Find $\overrightarrow{OP}$.",
  r"$\frac{1}{3}(2\mathbf{a} + \mathbf{b})$", [r"$\frac{1}{3}(\mathbf{a} + 2\mathbf{b})$", r"$\frac{1}{3}(\mathbf{b} - \mathbf{a})$", r"$\frac{1}{2}(\mathbf{a} + \mathbf{b})$"], "A", r"""
$\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$

$AP : PB = 1 : 2$, so $\overrightarrow{AP} = \dfrac{1}{3}\overrightarrow{AB} = \dfrac{1}{3}(\mathbf{b} - \mathbf{a})$

$\overrightarrow{OP} = \overrightarrow{OA} + \overrightarrow{AP} = \mathbf{a} + \dfrac{1}{3}\mathbf{b} - \dfrac{1}{3}\mathbf{a} = \dfrac{1}{3}(2\mathbf{a} + \mathbf{b})$

Option $\frac{1}{3}(\mathbf{a} + 2\mathbf{b})$ is for the point with $AP : PB = 2 : 1$, which is nearer to $B$. Option $\frac{1}{3}(\mathbf{b} - \mathbf{a})$ is $\overrightarrow{AP}$, not $\overrightarrow{OP}$. Option $\frac{1}{2}(\mathbf{a} + \mathbf{b})$ is for the mid-point of $AB$.
""", a_ + (b_ - a_) / 3, [a_ + (b_ - a_) * 2 / 3, (b_ - a_) / 3, (a_ + b_) / 2])

q("medium", r"Find the angle that the vector $\mathbf{i} + \sqrt{3}\mathbf{j}$ makes with the positive $x$-axis.",
  r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$120^\circ$"], "B", r"""
Let the angle be $\theta$. The vector goes $1$ along and $\sqrt{3}$ up:

$\tan \theta = \dfrac{\sqrt{3}}{1} = \sqrt{3}$

$\theta = 60^\circ$

Option $30^\circ$ uses $\tan \theta = \frac{1}{\sqrt{3}}$, which is the angle with the **y-axis**. Option $45^\circ$ would need the two numbers to be equal. Option $120^\circ$ would be right for $-\mathbf{i} + \sqrt{3}\mathbf{j}$.
""", math.degrees(math.atan2(math.sqrt(3), 1)), [math.degrees(math.atan2(1, math.sqrt(3))), 45, math.degrees(math.atan2(math.sqrt(3), -1))])

r3 = math.sqrt(3); t = math.radians(120)
q("medium", r"A vector has a magnitude of $14$ units and makes an angle of $120^\circ$ with the positive $x$-axis, measured anticlockwise. Write it as a column vector.",
  r"$<-7,7\sqrt{3}>$", [r"$<7,7\sqrt{3}>$", r"$<-7\sqrt{3},7>$", r"$<-7,-7\sqrt{3}>$"], "C", r"""
- along the $x$-axis: $14 \cos 120^\circ = 14 \times \left(-\dfrac{1}{2}\right) = -7$
- along the $y$-axis: $14 \sin 120^\circ = 14 \times \dfrac{\sqrt{3}}{2} = 7\sqrt{3}$

The vector is $<-7,7\sqrt{3}>$. It points up and to the left.

Option $<7,7\sqrt{3}>$ forgets that $\cos 120^\circ$ is negative; it makes an angle of $60^\circ$. Option $<-7\sqrt{3},7>$ has sine and cosine the wrong way round; its angle is $150^\circ$. Option $<-7,-7\sqrt{3}>$ takes $\sin 120^\circ$ as negative.
""", Column((14 * math.cos(t), 14 * math.sin(t))), [Column((7, 7 * r3)), Column((-7 * r3, 7)), Column((-7, -7 * r3))])

q("medium", r"Find the unit vector in the same direction as $<5,-12>$.",
  r"$<\frac{5}{13},-\frac{12}{13}>$", [r"$<\frac{5}{17},-\frac{12}{17}>$", "$<1,-1>$", r"$<-\frac{5}{13},\frac{12}{13}>$"], "D", r"""
A unit vector has a magnitude of $1$. Divide the vector by its own magnitude:

$\sqrt{5^2 + (-12)^2} = \sqrt{169} = 13$

Unit vector $= \dfrac{1}{13}<5,-12> = <\frac{5}{13},-\frac{12}{13}>$

Option $<\frac{5}{17},-\frac{12}{17}>$ divides by $5 + 12$. Option $<1,-1>$ has a different direction, and its magnitude is $\sqrt{2}$. Option $<-\frac{5}{13},\frac{12}{13}>$ is a unit vector in the **opposite** direction.
""", Column(F(1, 13) * V(5, -12)), [Column(F(1, 17) * V(5, -12)), Column((1, -1)), Column(F(-1, 13) * V(5, -12))])
assert abs(V(5, -12)) == 13

q("medium", r"Find $x$ and $y$ if $<2x,y + 1> = <x + 5,3y - 7>$.",
  "$x = 5, y = 4$", ["$x = 5, y = 3$", r"$x = \frac{5}{3}, y = 4$", "$x = 4, y = 5$"], "A", r"""
Equal vectors have equal top numbers and equal bottom numbers.

- top: $2x = x + 5$, so $x = 5$
- bottom: $y + 1 = 3y - 7$, so $8 = 2y$ and $y = 4$

**Check:** both vectors are $<10,5>$ ✓

Option $x = 5, y = 3$ subtracts $1$ from $7$ instead of adding: $2y = 6$. Option $x = \frac{5}{3}, y = 4$ uses $2x + x = 5$. Option $x = 4, y = 5$ has the values the wrong way round.
""", Pair((5, F(7 + 1, 3 - 1))), [Pair((5, F(7 - 1, 2))), Pair((F(5, 3), 4)), Pair((4, 5))])

A, B, C = V(1, 2), V(4, 3), V(6, 8)
q("medium", r"$ABCD$ is a parallelogram. $A$, $B$ and $C$ are the points $(1, 2)$, $(4, 3)$ and $(6, 8)$. Find the coordinates of $D$.",
  "$(3, 7)$", ["$(9, 9)$", "$(-1, -3)$", "$(3, 1)$"], "B", r"""
In the parallelogram $ABCD$, $\overrightarrow{AD} = \overrightarrow{BC}$:

$\overrightarrow{BC} = <6 - 4,8 - 3> = <2,5>$

$\overrightarrow{OD} = \overrightarrow{OA} + \overrightarrow{AD} = <1,2> + <2,5> = <3,7>$

$D$ is the point $(3, 7)$.

Option $(9, 9)$ is the corner of the parallelogram $ABDC$, with the letters in a different order. Option $(-1, -3)$ is $\overrightarrow{OA} - \overrightarrow{BC}$, which goes the wrong way. Option $(3, 1)$ gives $\overrightarrow{AB}$, not a point of the figure.
""", point(A + C - B), [point(B + C - A), point(A - (C - B)), point(B - A)])

a, b = V(3, -4), V(9, 2)
q("medium", r"If $\mathbf{a} = <3,-4>$, $\mathbf{b} = <9,2>$ and $\mathbf{a} + 2\mathbf{x} = \mathbf{b}$, find $\mathbf{x}$.",
  "$<3,3>$", ["$<6,6>$", "$<6,-1>$", "$<-3,-3>$"], "C", r"""
$2\mathbf{x} = \mathbf{b} - \mathbf{a} = <9 - 3,2 - (-4)> = <6,6>$

$\mathbf{x} = \dfrac{1}{2}<6,6> = <3,3>$

Option $<6,6>$ is $2\mathbf{x}$. Option $<6,-1>$ is $\frac{1}{2}(\mathbf{a} + \mathbf{b})$; subtract $\mathbf{a}$, don't add it. Option $<-3,-3>$ is $\frac{1}{2}(\mathbf{a} - \mathbf{b})$.
""", Column(F(1, 2) * (b - a)), [Column(b - a), Column(F(1, 2) * (a + b)), Column(F(1, 2) * (a - b))])

# ======================= HARD =======================
A, B = V(-4, 1), V(6, 11)
q("hard", r"$A$ is the point $(-4, 1)$ and $B$ is the point $(6, 11)$. $P$ is the point on $AB$ such that $AP : PB = 2 : 3$. Find the coordinates of $P$.",
  "$(0, 5)$", ["$(2, 7)$", "$(1, 6)$", "$(4, 4)$"], "D", r"""
$\overrightarrow{AB} = <6 - (-4),11 - 1> = <10,10>$

$AP$ is $2$ of the $2 + 3 = 5$ equal parts of $AB$:

$\overrightarrow{AP} = \dfrac{2}{5}<10,10> = <4,4>$

$\overrightarrow{OP} = \overrightarrow{OA} + \overrightarrow{AP} = <-4,1> + <4,4> = <0,5>$

$P$ is the point $(0, 5)$.

Option $(2, 7)$ uses $\frac{3}{5}$ of $\overrightarrow{AB}$. Option $(1, 6)$ is the mid-point of $AB$. Option $(4, 4)$ comes from $\overrightarrow{AP}$; add it to $\overrightarrow{OA}$.
""", point(A + F(2, 5) * (B - A)), [point(A + F(3, 5) * (B - A)), point(F(1, 2) * (A + B)), point(F(2, 5) * (B - A))])

q("hard", r"$OACB$ is a parallelogram with $\overrightarrow{OA} = \mathbf{a}$ and $\overrightarrow{OB} = \mathbf{b}$. $M$ is the mid-point of $BC$. Find $\overrightarrow{AM}$.",
  r"$\mathbf{b} - \frac{1}{2}\mathbf{a}$", [r"$\mathbf{b} + \frac{1}{2}\mathbf{a}$", r"$\frac{1}{2}\mathbf{a} - \mathbf{b}$", r"$\frac{1}{2}(\mathbf{b} - \mathbf{a})$"], "A", r"""
$BC$ is parallel and equal to $OA$, so $\overrightarrow{BC} = \mathbf{a}$ and $\overrightarrow{BM} = \dfrac{1}{2}\mathbf{a}$.

Go from $A$ to $M$ through $O$ and $B$:

$\overrightarrow{AM} = \overrightarrow{AO} + \overrightarrow{OB} + \overrightarrow{BM}$

$= -\mathbf{a} + \mathbf{b} + \dfrac{1}{2}\mathbf{a} = \mathbf{b} - \dfrac{1}{2}\mathbf{a}$

Option $\mathbf{b} + \frac{1}{2}\mathbf{a}$ is $\overrightarrow{OM}$. Option $\frac{1}{2}\mathbf{a} - \mathbf{b}$ is $\overrightarrow{MA}$, the opposite direction. Option $\frac{1}{2}(\mathbf{b} - \mathbf{a})$ is half of $\overrightarrow{AB}$.
""", (b_ + a_ / 2) - a_, [b_ + a_ / 2, a_ - (b_ + a_ / 2), (b_ - a_) / 2])

a, b = V(2, 1), V(-1, 3)
sol = next((x, y) for x in range(-9, 10) for y in range(-9, 10) if x * a + y * b == V(4, 9))
q("hard", r"$\mathbf{a} = <2,1>$, $\mathbf{b} = <-1,3>$ and $\mathbf{c} = <4,9>$. Find the numbers $x$ and $y$ for which $x\mathbf{a} + y\mathbf{b} = \mathbf{c}$.",
  "$x = 3, y = 2$", ["$x = 2, y = 3$", r"$x = \frac{3}{5}, y = \frac{14}{5}$", "$x = 3, y = -2$"], "B", r"""
Write the top and the bottom numbers as two equations:

- top: $2x - y = 4$ … (1)
- bottom: $x + 3y = 9$ … (2)

(1) $\times\ 3$: $6x - 3y = 12$. Add (2):

$7x = 21$, so $x = 3$

From (1): $y = 6 - 4 = 2$

**Check:** $3<2,1> + 2<-1,3> = <4,9>$ ✓

Option $x = 2, y = 3$ has the values the wrong way round. Option $x = \frac{3}{5}, y = \frac{14}{5}$ loses the minus sign in (1): $2x + y = 4$. Option $x = 3, y = -2$ makes a sign mistake when finding $y$.
""", Pair(sol), [Pair(sol[::-1]), Pair((F(3, 5), F(14, 5))), Pair((3, -2))])
assert 2 * F(3, 5) + F(14, 5) == 4 and F(3, 5) + 3 * F(14, 5) == 9

k = next(k for k in range(-50, 50) if (k - 5) * 4 == 8 * 3)
q("hard", r"The points $A(2, -1)$, $B(5, 3)$ and $C(k, 11)$ lie on one straight line. Find $k$.",
  "$11$", ["$6$", "$8$", r"$\frac{47}{3}$"], "C", r"""
$\overrightarrow{AB} = <5 - 2,3 - (-1)> = <3,4>$

$\overrightarrow{BC} = <k - 5,11 - 3> = <k - 5,8>$

The points are on one line, so the vectors are parallel. $8 = 2 \times 4$, so the multiplier is $2$:

$k - 5 = 2 \times 3 = 6$, so $k = 11$

Option $6$ is the value of $k - 5$. Option $8$ adds only one $\overrightarrow{AB}$ to $5$; two are needed to go up by $8$. Option $\frac{47}{3}$ uses the ratio upside down: $k - 5 = 8 \times \frac{4}{3}$.
""", k, [k - 5, 5 + 3, 5 + 8 * F(4, 3)])

F1, F2 = V(5, 2), V(-2, 6)
q("hard", r"Three forces act on an object, and their sum is zero. Two of them are $\mathbf{F}_1 = 5\mathbf{i} + 2\mathbf{j}$ and $\mathbf{F}_2 = -2\mathbf{i} + 6\mathbf{j}$. Find the third force.",
  r"$-3\mathbf{i} - 8\mathbf{j}$", [r"$3\mathbf{i} + 8\mathbf{j}$", r"$-7\mathbf{i} + 4\mathbf{j}$", r"$-7\mathbf{i} - 8\mathbf{j}$"], "D", r"""
Add the two known forces:

$\mathbf{F}_1 + \mathbf{F}_2 = (5 - 2)\mathbf{i} + (2 + 6)\mathbf{j} = 3\mathbf{i} + 8\mathbf{j}$

The sum of all three is zero, so the third force is the **opposite** of this:

$\mathbf{F}_3 = -3\mathbf{i} - 8\mathbf{j}$

Option $3\mathbf{i} + 8\mathbf{j}$ is the sum of the first two forces. Option $-7\mathbf{i} + 4\mathbf{j}$ is $\mathbf{F}_2 - \mathbf{F}_1$. Option $-7\mathbf{i} - 8\mathbf{j}$ loses the minus sign of $-2\mathbf{i}$: it uses $5 + 2$.
""", ij(-1 * (F1 + F2)), [ij(F1 + F2), ij(F2 - F1), ij((-(5 + 2), -(2 + 6)))])

x = next(x for x in range(1, 50) if x * x + (x + 2) ** 2 == 100)
q("hard", r"The vector $<x,x + 2>$ has a magnitude of $10$ units, and $x$ is positive. Find $x$.",
  "$6$", ["$8$", "$4$", r"$4\sqrt{3}$"], "A", r"""
$x^2 + (x + 2)^2 = 10^2$

$x^2 + x^2 + 4x + 4 = 100$

$2x^2 + 4x - 96 = 0$, so $x^2 + 2x - 48 = 0$

$(x - 6)(x + 8) = 0$

$x$ is positive, so $x = 6$.

**Check:** $\sqrt{6^2 + 8^2} = 10$ ✓

Option $8$ is the value of $x + 2$. Option $4$ adds the two numbers: $x + (x + 2) = 10$. Option $4\sqrt{3}$ uses $x^2 + 4$ for $(x + 2)^2$, which loses the middle term.
""", x, [x + 2, F(10 - 2, 2), math.sqrt((100 - 4) / 2)])

AB, AC = V(3, 4), V(10, 5)
q("hard", r"In triangle $ABC$, $\overrightarrow{AB} = <3,4>$ and $\overrightarrow{AC} = <10,5>$. Find the length of $BC$.",
  r"$5\sqrt{2}$", [r"$5\sqrt{10}$", r"$5\sqrt{5} - 5$", r"$5 + 5\sqrt{5}$"], "B", r"""
Go from $B$ to $C$ through $A$:

$\overrightarrow{BC} = \overrightarrow{BA} + \overrightarrow{AC} = -<3,4> + <10,5> = <7,1>$

$BC = \sqrt{7^2 + 1^2} = \sqrt{50} = 5\sqrt{2}$

Option $5\sqrt{10}$ is $|\overrightarrow{AB} + \overrightarrow{AC}|$; subtract the vectors instead. Option $5\sqrt{5} - 5$ is $AC - AB$, and option $5 + 5\sqrt{5}$ is $AB + AC$. Lengths can't be added or subtracted like that unless the points are on one line.
""", abs(AC - AB), [abs(AB + AC), abs(AC) - abs(AB), abs(AB) + abs(AC)])

paper.write(sys.argv[1])
