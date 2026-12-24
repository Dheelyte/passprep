"""SS1 Trigonometry (1) questions (New General Mathematics SS1, Chapter 11).

Original questions that follow the chapter: tangent, sine and cosine in right-angled triangles,
Pythagoras' theorem (sides, rhombus diagonals, chords, equilateral triangles), complementary
angles (sin x = cos(90 - x)), the special angles 30, 45 and 60 degrees, angles of elevation and
depression, and bearings. The app shows no diagrams, so every triangle is described in words.
Answers use exact surd form or the 4-figure values given in the question, so no tables are needed.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks:
- `truth` is worked out from the question's data with Python's math module, independently of
  the explanation; only the keyed option may equal it;
- `wrong` gives the value each distractor's stated mistake produces; each must match the option
  (to the decimal places shown), so the explanations of wrong answers are checked too.
Usage: python3 ss1-trigonometric-ratios.py <out.csv>
"""
import csv, math, os, re, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from algebra_check import ev

S, T = "Mathematics", "Trigonometry"
RAT, ELEV, BEAR = "Trigonometric ratios", "Angles of elevation and depression", "Bearings"

def sin(d): return math.sin(math.radians(d))
def cos(d): return math.cos(math.radians(d))
def tan(d): return math.tan(math.radians(d))
r3 = math.sqrt(3)

TRIG = re.compile(r"^\$\\(sin|cos|tan) (\d+)\^\\circ\$$")

def num(opt):
    """The number an option shows: its $...$ part, with any degree sign and unit dropped."""
    m = TRIG.match(opt)
    if m:
        return {"sin": sin, "cos": cos, "tan": tan}[m.group(1)](int(m.group(2)))
    math_part = re.match(r"^(\$[^$]+\$)", opt).group(1).replace("^\\circ", "")
    return ev(math_part, {})

def dp(opt):
    m = re.search(r"\d\.(\d+)", opt)
    return len(m.group(1)) if m else None

def near(opt, x):
    """True if the option shows x: exactly (to float precision), or rounded to its decimals."""
    v, places = num(opt), dp(opt)
    if places is not None:
        return round(float(x), places) == float(v)
    return abs(float(v) - float(x)) <= 1e-9 * max(1, abs(float(x)))

Q = []

def q(diff, sub, stem, answer, distractors, letter, expl, truth, wrong):
    assert len(wrong) == len(distractors) == 3
    opts = list(distractors)
    opts.insert("ABCD".index(letter), answer)
    def check():
        ok = [near(o, truth) for o in opts] == [o == answer for o in opts]
        bad = [d for d, w in zip(distractors, wrong) if not near(d, w)]
        if bad:
            print("   distractor does not match its stated mistake:", bad)
        return ok and not bad
    Q.append((diff, sub, stem, opts, letter, expl.strip(), check, answer))

# ======================= EASY =======================
assert 8 ** 2 + 15 ** 2 == 17 ** 2
q("easy", RAT, r"In triangle PQR, $\angle Q = 90^\circ$, PQ = 8 cm, QR = 15 cm and PR = 17 cm. Find $\tan R$.",
  r"$\frac{8}{15}$", [r"$\frac{15}{8}$", r"$\frac{8}{17}$", r"$\frac{15}{17}$"], "A", r"""
$\tan = \dfrac{\text{opposite}}{\text{adjacent}}$

Standing at R:

- the side **opposite** R is PQ $= 8$ cm
- the side **adjacent** to R (not the hypotenuse) is QR $= 15$ cm
- the hypotenuse, opposite the right angle, is PR $= 17$ cm

$\tan R = \dfrac{8}{15}$

Option $\frac{15}{8}$ is adjacent over opposite, which is $\tan P$. Option $\frac{8}{17}$ is $\sin R$ and option $\frac{15}{17}$ is $\cos R$.
""", F(8, 15), [F(15, 8), F(8, 17), F(15, 17)])

q("easy", RAT, "The two shorter sides of a right-angled triangle are 9 cm and 12 cm. How long is the hypotenuse?",
  "$15$ cm", ["$21$ cm", "$225$ cm", r"$3\sqrt{7}$ cm"], "B", r"""
By Pythagoras' theorem, the square on the hypotenuse equals the sum of the squares on the other two sides:

$h^2 = 9^2 + 12^2 = 81 + 144 = 225$

$h = \sqrt{225} = 15$ cm

**Check:** $9 : 12 : 15 = 3 : 4 : 5$, a Pythagorean triple ✓

Option $21$ cm adds the sides instead of their squares. Option $225$ cm forgets the square root. Option $3\sqrt{7}$ cm subtracts the squares: $\sqrt{144 - 81} = \sqrt{63}$.
""", math.hypot(9, 12), [21, 225, math.sqrt(144 - 81)])

q("easy", RAT, r"Without using tables, find the value of $\cos 60^\circ$.",
  r"$\frac{1}{2}$", [r"$\frac{\sqrt{3}}{2}$", r"$\sqrt{3}$", r"$\frac{1}{\sqrt{2}}$"], "C", r"""
Cut an equilateral triangle of side $2$ in half. Each half is a right-angled triangle with angles $30^\circ$, $60^\circ$, $90^\circ$ and sides $1$, $\sqrt{3}$, $2$.

At the $60^\circ$ angle, the adjacent side is $1$ and the hypotenuse is $2$:

$\cos 60^\circ = \dfrac{1}{2}$

Option $\frac{\sqrt{3}}{2}$ is $\sin 60^\circ$. Option $\sqrt{3}$ is $\tan 60^\circ$. Option $\frac{1}{\sqrt{2}}$ is $\cos 45^\circ$.
""", cos(60), [sin(60), tan(60), cos(45)])

q("easy", RAT, r"If $\sin\theta = \cos 25^\circ$ and $\theta$ is an acute angle, find $\theta$.",
  r"$65^\circ$", [r"$25^\circ$", r"$155^\circ$", r"$115^\circ$"], "D", r"""
In a right-angled triangle the two acute angles add up to $90^\circ$, and the sine of one is the cosine of the other:

$\sin\theta = \cos(90^\circ - \theta)$

So $\cos(90^\circ - \theta) = \cos 25^\circ$, which gives $90^\circ - \theta = 25^\circ$ and $\theta = 65^\circ$.

**Check:** $\sin 65^\circ \approx 0.9063$ and $\cos 25^\circ \approx 0.9063$ ✓

Option $25^\circ$ treats sine and cosine as the same thing. Option $155^\circ$ subtracts from $180^\circ$ instead of $90^\circ$. Option $115^\circ$ adds $90^\circ$; neither is acute.
""", math.degrees(math.asin(cos(25))), [25, 180 - 25, 90 + 25])

q("easy", ELEV, "A kite is flying on a straight string 50 m long. The string makes an angle of $30^\\circ$ with the level ground. How high is the kite above the ground?",
  "$25$ m", [r"$25\sqrt{3}$ m", "$100$ m", r"$\frac{50\sqrt{3}}{3}$ m"], "A", r"""
The string is the hypotenuse ($50$ m). The height is the side **opposite** the $30^\circ$ angle, so use sine:

$\sin 30^\circ = \dfrac{h}{50}$

$h = 50 \times \sin 30^\circ = 50 \times \dfrac{1}{2} = 25$ m

Option $25\sqrt{3}$ m uses cosine; that is the distance along the ground. Option $100$ m divides by $\sin 30^\circ$ instead of multiplying. Option $\frac{50\sqrt{3}}{3}$ m uses tangent, which would need the ground distance, not the string.
""", 50 * sin(30), [50 * cos(30), 50 / sin(30), 50 * tan(30)])

q("easy", RAT, "The hypotenuse of a right-angled triangle is 25 cm and one of the other sides is 7 cm. Find the third side.",
  "$24$ cm", ["$18$ cm", r"$\sqrt{674}$ cm", "$32$ cm"], "B", r"""
The hypotenuse is the longest side, so **subtract** the squares:

$x^2 = 25^2 - 7^2 = 625 - 49 = 576$

$x = \sqrt{576} = 24$ cm

**Check:** $7^2 + 24^2 = 49 + 576 = 625 = 25^2$ ✓

Option $18$ cm subtracts the sides, not their squares. Option $\sqrt{674}$ cm adds the squares, as if $25$ cm were not the hypotenuse. Option $32$ cm adds the sides.
""", math.sqrt(25 ** 2 - 7 ** 2), [25 - 7, math.sqrt(25 ** 2 + 7 ** 2), 25 + 7])

q("easy", RAT, r"In triangle ABC, $\angle B = 90^\circ$, AB = 12 cm and AC = 20 cm. Find $\cos A$.",
  r"$\frac{3}{5}$", [r"$\frac{4}{5}$", r"$\frac{4}{3}$", r"$\frac{3}{4}$"], "C", r"""
$\cos = \dfrac{\text{adjacent}}{\text{hypotenuse}}$

AC is opposite the right angle, so it is the hypotenuse. At A, the adjacent side is AB:

$\cos A = \dfrac{12}{20} = \dfrac{3}{5}$

(The third side is BC $= \sqrt{20^2 - 12^2} = 16$ cm.)

Option $\frac{4}{5}$ is $\frac{16}{20} = \sin A$. Option $\frac{4}{3}$ is $\frac{16}{12} = \tan A$. Option $\frac{3}{4}$ is $\frac{12}{16}$, adjacent over opposite.
""", cos(math.degrees(math.acos(12 / 20))), [F(16, 20), F(16, 12), F(12, 16)])

q("easy", RAT, "Which of these is equal to $1$?",
  r"$\tan 45^\circ$", [r"$\sin 45^\circ$", r"$\tan 30^\circ$", r"$\cos 60^\circ$"], "D", r"""
In a right-angled triangle with a $45^\circ$ angle, the other acute angle is also $45^\circ$, so the two shorter sides are **equal**. Tangent is one of them divided by the other:

$\tan 45^\circ = \dfrac{1}{1} = 1$

The others are less than $1$: $\sin 45^\circ = \frac{1}{\sqrt{2}}$, $\tan 30^\circ = \frac{1}{\sqrt{3}}$ and $\cos 60^\circ = \frac{1}{2}$.
""", 1, [1 / math.sqrt(2), 1 / r3, F(1, 2)])

# ======================= MEDIUM =======================
assert round(sin(35), 4) == 0.5736 and round(cos(35), 4) == 0.8192
q("medium", RAT, r"In triangle XYZ, $\angle Y = 90^\circ$, $\angle X = 35^\circ$ and XZ = 20 cm. Find YZ, correct to 2 decimal places. (Use $\sin 35^\circ = 0.5736$ and $\cos 35^\circ = 0.8192$.)",
  "$11.47$ cm", ["$16.38$ cm", "$34.87$ cm", "$24.41$ cm"], "A", r"""
XZ is opposite the right angle, so it is the hypotenuse. YZ is **opposite** the $35^\circ$ angle at X, so use sine:

$\sin 35^\circ = \dfrac{YZ}{20}$

$YZ = 20 \times 0.5736 = 11.472 \approx 11.47$ cm

Option $16.38$ cm uses cosine; that gives XY, the side next to X. Option $34.87$ cm divides by $\sin 35^\circ$ instead of multiplying; it is longer than the hypotenuse, which is impossible. Option $24.41$ cm divides by $\cos 35^\circ$.
""", 20 * 0.5736, [20 * 0.8192, 20 / 0.5736, 20 / 0.8192])

q("medium", RAT, "A ladder 10 m long leans against a vertical wall. Its foot is on level ground, 5 m from the wall. What angle does the ladder make with the ground?",
  r"$60^\circ$", [r"$30^\circ$", r"$26.6^\circ$", r"$63.4^\circ$"], "B", r"""
The ladder is the hypotenuse ($10$ m). The ground distance ($5$ m) is **adjacent** to the angle $\theta$ at the foot, so use cosine:

$\cos\theta = \dfrac{5}{10} = \dfrac{1}{2}$, so $\theta = 60^\circ$

**Check:** the height up the wall is $\sqrt{10^2 - 5^2} = 5\sqrt{3}$ m, and $\tan 60^\circ = \dfrac{5\sqrt{3}}{5} = \sqrt{3}$ ✓

Option $30^\circ$ uses sine; that is the angle between the ladder and the **wall**. Option $26.6^\circ$ uses $\tan\theta = \frac{5}{10}$, treating the ladder as a side next to the right angle. Option $63.4^\circ$ uses $\tan\theta = \frac{10}{5}$.
""", math.degrees(math.acos(5 / 10)), [math.degrees(math.asin(5 / 10)), math.degrees(math.atan(5 / 10)), math.degrees(math.atan(10 / 5))])

q("medium", RAT, r"In triangle ABC, $\angle C = 90^\circ$, $\angle A = 30^\circ$ and BC = 7 cm. Find AB.",
  "$14$ cm", [r"$7\sqrt{3}$ cm", r"$\frac{7}{2}$ cm", r"$\frac{14}{\sqrt{3}}$ cm"], "C", r"""
AB is opposite the right angle, so it is the hypotenuse. BC is **opposite** the $30^\circ$ angle at A:

$\sin 30^\circ = \dfrac{BC}{AB}$, so $\dfrac{1}{2} = \dfrac{7}{AB}$ and $AB = 14$ cm

This fits the $30^\circ$, $60^\circ$, $90^\circ$ triangle, whose sides are in the ratio $1 : \sqrt{3} : 2$: the side opposite $30^\circ$ is half the hypotenuse.

Option $7\sqrt{3}$ cm is AC, the third side. Option $\frac{7}{2}$ cm multiplies by $\sin 30^\circ$ instead of dividing. Option $\frac{14}{\sqrt{3}}$ cm uses cosine, $\frac{7}{\cos 30^\circ}$, which treats BC as the side next to A.
""", 7 / sin(30), [7 * r3, 7 * sin(30), 7 / cos(30)])

q("medium", RAT, "A right-angled triangle has two equal sides, and its hypotenuse is 10 cm long. How long is each of the equal sides?",
  r"$5\sqrt{2}$ cm", ["$5$ cm", r"$10\sqrt{2}$ cm", r"$5\sqrt{3}$ cm"], "D", r"""
The equal sides meet at the right angle, so the other two angles are each $45^\circ$. Its sides are in the ratio $1 : 1 : \sqrt{2}$.

$\cos 45^\circ = \dfrac{x}{10}$, so $x = 10 \times \dfrac{1}{\sqrt{2}} = \dfrac{10}{\sqrt{2}} = \dfrac{10\sqrt{2}}{2} = 5\sqrt{2}$ cm

**Check:** $(5\sqrt{2})^2 + (5\sqrt{2})^2 = 50 + 50 = 100 = 10^2$ ✓

Option $5$ cm halves the hypotenuse. Option $10\sqrt{2}$ cm multiplies by $\sqrt{2}$ instead of dividing. Option $5\sqrt{3}$ cm uses the $30^\circ$, $60^\circ$ ratio $1 : \sqrt{3} : 2$.
""", 10 / math.sqrt(2), [5, 10 * math.sqrt(2), 10 * r3 / 2])

q("medium", RAT, r"If $\tan\theta = \frac{7}{24}$ and $\theta$ is acute, find $\cos\theta$.",
  r"$\frac{24}{25}$", [r"$\frac{7}{25}$", r"$\frac{24}{7}$", r"$\frac{25}{24}$"], "A", r"""
Draw a right-angled triangle with the side opposite $\theta$ equal to $7$ and the adjacent side equal to $24$.

Hypotenuse: $\sqrt{7^2 + 24^2} = \sqrt{49 + 576} = \sqrt{625} = 25$

$\cos\theta = \dfrac{\text{adjacent}}{\text{hypotenuse}} = \dfrac{24}{25}$

Option $\frac{7}{25}$ is $\sin\theta$. Option $\frac{24}{7}$ is adjacent over opposite. Option $\frac{25}{24}$ is upside down; a cosine can never be more than $1$.
""", cos(math.degrees(math.atan(7 / 24))), [F(7, 25), F(24, 7), F(25, 24)])

q("medium", ELEV, "From a point on level ground 24 m from the foot of a flagpole, the angle of elevation of the top of the pole is $60^\\circ$. How tall is the flagpole?",
  r"$24\sqrt{3}$ m", [r"$8\sqrt{3}$ m", "$12$ m", "$48$ m"], "B", r"""
The ground distance ($24$ m) is **adjacent** to the $60^\circ$ angle, and the height is **opposite** it, so use tangent:

$\tan 60^\circ = \dfrac{h}{24}$

$h = 24 \times \sqrt{3} = 24\sqrt{3}$ m (about $41.6$ m)

Option $8\sqrt{3}$ m uses $\tan 30^\circ$, the angle at the top of the pole. Option $12$ m uses $24 \cos 60^\circ$. Option $48$ m is $\frac{24}{\cos 60^\circ}$, the length of the line of sight to the top, not the height.
""", 24 * tan(60), [24 * tan(30), 24 * cos(60), 24 / cos(60)])

q("medium", ELEV, "From the top of a cliff 50 m high, the angle of depression of a boat on the sea is $30^\\circ$. How far is the boat from the foot of the cliff?",
  r"$50\sqrt{3}$ m", [r"$\frac{50\sqrt{3}}{3}$ m", "$100$ m", "$25$ m"], "C", r"""
The angle of depression is measured **down from the horizontal** at the top of the cliff. By alternate angles, it equals the angle of elevation of the cliff top seen from the boat, $30^\circ$.

At the boat, the cliff ($50$ m) is opposite the $30^\circ$ angle and the distance $d$ is adjacent:

$\tan 30^\circ = \dfrac{50}{d}$

$d = \dfrac{50}{\tan 30^\circ} = 50 \times \sqrt{3} = 50\sqrt{3}$ m (about $86.6$ m)

Option $\frac{50\sqrt{3}}{3}$ m multiplies by $\tan 30^\circ$; that puts the $30^\circ$ at the top of the cliff, measured from the vertical. Option $100$ m is $\frac{50}{\sin 30^\circ}$, the line of sight. Option $25$ m is $50 \sin 30^\circ$.
""", 50 / tan(30), [50 * tan(30), 50 / sin(30), 50 * sin(30)])

q("medium", RAT, "The diagonals of a rhombus are 18 cm and 24 cm long. Find the length of a side of the rhombus.",
  "$15$ cm", ["$30$ cm", "$21$ cm", r"$3\sqrt{7}$ cm"], "D", r"""
The diagonals of a rhombus cut each other in half at right angles. So each side is the hypotenuse of a right-angled triangle with sides $9$ cm and $12$ cm (half of each diagonal):

$s^2 = 9^2 + 12^2 = 81 + 144 = 225$

$s = 15$ cm

Option $30$ cm uses the full diagonals: $\sqrt{18^2 + 24^2} = 30$. Option $21$ cm adds $9$ and $12$. Option $3\sqrt{7}$ cm subtracts the squares: $\sqrt{144 - 81}$.
""", math.hypot(9, 12), [math.hypot(18, 24), 9 + 12, math.sqrt(144 - 81)])

q("medium", RAT, "A chord 16 cm long is 6 cm from the centre of a circle. Find the radius of the circle.",
  "$10$ cm", [r"$2\sqrt{73}$ cm", "$8$ cm", r"$2\sqrt{7}$ cm"], "A", r"""
The perpendicular from the centre to a chord cuts the chord in half. This makes a right-angled triangle with:

- half the chord: $8$ cm
- the distance from the centre: $6$ cm
- the radius as the hypotenuse

$r^2 = 8^2 + 6^2 = 64 + 36 = 100$, so $r = 10$ cm

Option $2\sqrt{73}$ cm uses the whole chord: $\sqrt{16^2 + 6^2} = \sqrt{292}$. Option $8$ cm is half the chord. Option $2\sqrt{7}$ cm subtracts the squares: $\sqrt{64 - 36} = \sqrt{28}$.
""", math.hypot(8, 6), [math.hypot(16, 6), 8, math.sqrt(64 - 36)])

q("medium", RAT, "Find the height of an equilateral triangle whose sides are each 10 cm long.",
  r"$5\sqrt{3}$ cm", ["$5$ cm", r"$10\sqrt{3}$ cm", r"$5\sqrt{5}$ cm"], "B", r"""
The height from a vertex cuts the base in half, making a right-angled triangle with hypotenuse $10$ cm and base $5$ cm:

$h^2 = 10^2 - 5^2 = 100 - 25 = 75$

$h = \sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}$ cm

**Check:** $h = 10 \sin 60^\circ = 10 \times \dfrac{\sqrt{3}}{2} = 5\sqrt{3}$ ✓

Option $5$ cm is half the base, not the height. Option $10\sqrt{3}$ cm is $10 \tan 60^\circ$, using the whole side as the base. Option $5\sqrt{5}$ cm adds the squares: $\sqrt{100 + 25}$.
""", math.sqrt(100 - 25), [5, 10 * tan(60), math.sqrt(100 + 25)])

q("medium", BEAR, "The bearing of Q from P is $050^\\circ$. What is the bearing of P from Q?",
  r"$230^\circ$", [r"$130^\circ$", r"$310^\circ$", r"$040^\circ$"], "C", r"""
The return journey points in exactly the **opposite direction**, so add $180^\circ$:

$050^\circ + 180^\circ = 230^\circ$

At Q, the North–South line is parallel to the one at P, so the line QP makes $50^\circ$ with **South** at Q (alternate angles). Measured clockwise from North, that is $180^\circ + 50^\circ$.

Option $130^\circ$ is $180^\circ - 50^\circ$. Option $310^\circ$ is $360^\circ - 50^\circ$. Option $040^\circ$ is $90^\circ - 50^\circ$.
""", (50 + 180) % 360, [180 - 50, 360 - 50, 90 - 50])

# ======================= HARD =======================
h1 = 20 / (1 / tan(30) - 1 / tan(60))
q("hard", ELEV, "P and Q are two points on level ground in a straight line with the foot X of a tower XY, with Q between P and X. The angles of elevation of the top Y from P and from Q are $30^\\circ$ and $60^\\circ$, and PQ = 20 m. How tall is the tower?",
  r"$10\sqrt{3}$ m", ["$20$ m", "$10$ m", r"$20\sqrt{3}$ m"], "D", r"""
Let the height be $h$.

- From Q: $\tan 60^\circ = \dfrac{h}{QX}$, so $QX = \dfrac{h}{\sqrt{3}}$
- From P: $\tan 30^\circ = \dfrac{h}{PX}$, so $PX = h\sqrt{3}$

$PX - QX = PQ = 20$:

$h\sqrt{3} - \dfrac{h}{\sqrt{3}} = 20$

Multiply by $\sqrt{3}$: $3h - h = 20\sqrt{3}$, so $2h = 20\sqrt{3}$ and $h = 10\sqrt{3}$ m (about $17.3$ m)

**Check:** in triangle PQY, $\angle P = 30^\circ$ and $\angle PQY = 120^\circ$, so $\angle PYQ = 30^\circ$. The triangle is isosceles, QY $= 20$ m, and $h = 20 \sin 60^\circ = 10\sqrt{3}$ ✓

Option $20$ m is QY, the line of sight from Q. Option $10$ m is $20 \sin 30^\circ$. Option $20\sqrt{3}$ m is $20 \tan 60^\circ$, treating PQ as the whole distance to the tower.
""", h1, [20, 20 * sin(30), 20 * tan(60)])

q("hard", BEAR, "A town B is 30 km from town A on a bearing of $060^\\circ$. How far east of A is B?",
  r"$15\sqrt{3}$ km", ["$15$ km", r"$20\sqrt{3}$ km", r"$30\sqrt{3}$ km"], "A", r"""
A bearing is measured clockwise from North. Draw North from A; the line AB makes $60^\circ$ with it.

AB ($30$ km) is the hypotenuse. The distance east is **opposite** the $60^\circ$ angle:

$\text{east} = 30 \sin 60^\circ = 30 \times \dfrac{\sqrt{3}}{2} = 15\sqrt{3}$ km (about $26.0$ km)

**Check:** distance north $= 30 \cos 60^\circ = 15$ km, and $15^2 + (15\sqrt{3})^2 = 225 + 675 = 900 = 30^2$ ✓

Option $15$ km uses cosine; that is how far **north** B is. Option $20\sqrt{3}$ km is $\frac{30}{\cos 30^\circ}$. Option $30\sqrt{3}$ km is $30 \tan 60^\circ$, treating $30$ km as the distance north.
""", 30 * sin(60), [30 * cos(60), 30 / cos(30), 30 * tan(60)])

def h3():
    sols = [t / 10 for t in range(1, 400)
            if 0 < 2 * t / 10 + 10 < 90 and 0 < t / 10 + 20 < 90 and abs(sin(2 * t / 10 + 10) - cos(t / 10 + 20)) < 1e-12]
    assert len(sols) == 1
    return sols[0]
q("hard", RAT, r"Given that $\sin(2\theta + 10^\circ) = \cos(\theta + 20^\circ)$ and both angles are acute, find $\theta$.",
  r"$20^\circ$", [r"$10^\circ$", r"$30^\circ$", r"$50^\circ$"], "B", r"""
$\sin A = \cos B$ for acute angles means $A$ and $B$ are **complementary**: $A + B = 90^\circ$.

$(2\theta + 10^\circ) + (\theta + 20^\circ) = 90^\circ$

$3\theta + 30^\circ = 90^\circ$

$3\theta = 60^\circ$, so $\theta = 20^\circ$

**Check:** $\sin 50^\circ = \cos 40^\circ$, since $50^\circ + 40^\circ = 90^\circ$ ✓

Option $10^\circ$ sets the two angles equal: $2\theta + 10 = \theta + 20$. Option $30^\circ$ uses $3\theta = 90^\circ$, leaving out the $10^\circ$ and $20^\circ$. Option $50^\circ$ uses $180^\circ$ instead of $90^\circ$.
""", h3(), [next(t for t in range(90) if 2 * t + 10 == t + 20), F(90, 3), F(180 - 30, 3)])

q("hard", RAT, r"If $3\tan\theta = 4$ and $\theta$ is acute, find the value of $\sin\theta - \cos\theta$.",
  r"$\frac{1}{5}$", [r"$-\frac{1}{5}$", r"$\frac{7}{5}$", "$1$"], "C", r"""
$\tan\theta = \dfrac{4}{3}$: opposite $4$, adjacent $3$, so the hypotenuse is $\sqrt{4^2 + 3^2} = 5$.

$\sin\theta = \dfrac{4}{5}$ and $\cos\theta = \dfrac{3}{5}$

$\sin\theta - \cos\theta = \dfrac{4}{5} - \dfrac{3}{5} = \dfrac{1}{5}$

Option $-\frac{1}{5}$ swaps sine and cosine. Option $\frac{7}{5}$ adds them. Option $1$ subtracts the sides $4 - 3$ without dividing by the hypotenuse.
""", sin(math.degrees(math.atan(4 / 3))) - cos(math.degrees(math.atan(4 / 3))), [F(3, 5) - F(4, 5), F(4, 5) + F(3, 5), 4 - 3])

top = math.sqrt(25 ** 2 - (7 + 8) ** 2)
q("hard", RAT, "A ladder 25 m long leans against a vertical wall, with its top 24 m above the level ground. The foot of the ladder slips 8 m further away from the wall. How far does the top of the ladder slide down the wall?",
  "$4$ m", ["$8$ m", "$20$ m", "$16$ m"], "D", r"""
**Before:** the foot is $\sqrt{25^2 - 24^2} = \sqrt{49} = 7$ m from the wall.

**After:** the foot is $7 + 8 = 15$ m from the wall, so the top is $\sqrt{25^2 - 15^2} = \sqrt{400} = 20$ m up.

The top slides down $24 - 20 = 4$ m.

Option $8$ m assumes the top slides as far as the foot moves; it doesn't. Option $20$ m is the new height, not the change. Option $16$ m is $24 - 8$.
""", 24 - top, [8, top, 24 - 8])

q("hard", RAT, r"In triangle ABD, C is the point on BD such that AC is perpendicular to BD. AC = 6 cm, $\angle ABD = 45^\circ$ and $\angle ADB = 30^\circ$. Find BD.",
  r"$6 + 6\sqrt{3}$ cm", ["$12$ cm", r"$6 + 2\sqrt{3}$ cm", r"$6\sqrt{3}$ cm"], "A", r"""
AC splits the triangle into two right-angled triangles. Find BC and CD separately.

**Triangle ABC** ($45^\circ$ at B): $\tan 45^\circ = \dfrac{6}{BC}$, so $BC = 6$ cm

**Triangle ACD** ($30^\circ$ at D): $\tan 30^\circ = \dfrac{6}{CD}$, so $CD = 6 \times \sqrt{3} = 6\sqrt{3}$ cm

$BD = BC + CD = 6 + 6\sqrt{3}$ cm (about $16.4$ cm)

Option $12$ cm treats both triangles as $45^\circ$ triangles. Option $6 + 2\sqrt{3}$ cm multiplies by $\tan 30^\circ$: $6 \times \frac{1}{\sqrt{3}} = 2\sqrt{3}$. Option $6\sqrt{3}$ cm is CD only.
""", 6 / tan(45) + 6 / tan(30), [6 + 6, 6 + 6 * tan(30), 6 / tan(30)])

d1, d2 = 30 / tan(30), 30 / tan(60)
q("hard", ELEV, "From the top of a building 30 m high, the angle of depression of a car on the level road is $30^\\circ$. The car drives straight towards the building, and the angle of depression becomes $60^\\circ$. How far did the car travel?",
  r"$20\sqrt{3}$ m", [r"$30\sqrt{3}$ m", r"$10\sqrt{3}$ m", r"$40\sqrt{3}$ m"], "B", r"""
The angle of depression from the top equals the angle of elevation from the car (alternate angles). In each position the building ($30$ m) is opposite that angle and the distance is adjacent.

- **First:** $d_1 = \dfrac{30}{\tan 30^\circ} = 30\sqrt{3}$ m
- **Then:** $d_2 = \dfrac{30}{\tan 60^\circ} = \dfrac{30}{\sqrt{3}} = 10\sqrt{3}$ m

Distance travelled $= 30\sqrt{3} - 10\sqrt{3} = 20\sqrt{3}$ m (about $34.6$ m)

Option $30\sqrt{3}$ m is the first distance only. Option $10\sqrt{3}$ m is the second distance only. Option $40\sqrt{3}$ m adds the two distances instead of subtracting.
""", d1 - d2, [d1, d2, d1 + d2])

# ---------- checks + write ----------
fail = 0
for i, (diff, sub, stem, opts, letter, expl, check, key) in enumerate(Q, 1):
    if not check():
        print(f"Q{i} FAILED check: {stem[:70]}"); fail += 1
    if len(set(opts)) != len(opts):
        print(f"Q{i} duplicate options"); fail += 1
    if opts["ABCD".index(letter)] != key:
        print(f"Q{i} keyed option mismatch"); fail += 1
if fail:
    sys.exit(1)

out = sys.argv[1]
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["subject","topic","subtopic","difficulty","question","option_a","option_b","option_c","option_d","option_e","correct","explanation","video_url","video_free"])
    for diff, sub, stem, opts, letter, expl, *_ in Q:
        w.writerow([S, T, sub, diff, stem, *opts, "", letter, expl, "", "no"])

from collections import Counter
print(f"{len(Q)} questions written to {out}")
print("difficulty:", dict(Counter(x[0] for x in Q)))
print("subtopics:", dict(Counter(x[1] for x in Q)))
print("answers:", dict(sorted(Counter(x[4] for x in Q).items())))
for x in Q:
    print(f"  {x[4]} {x[7]:<28} {x[2][:60]}")
