"""SS1 Trigonometry (2) questions (New General Mathematics SS1, Chapter 17: angles 0 to 360 degrees).

Original questions that follow the chapter: quadrants, positive and negative equivalent angles,
signs of the ratios (ACTS), ratios of obtuse and reflex angles from the related acute angle, the
unit circle, sine and cosine graphs described in words, and simple equations with two solutions.
Special angles are used, or 4-figure values are given in the question, so no tables are needed.
None copy the book's examples or exercises, and none repeat the seed questions.

Checks: see mcq.py. Every equation is solved by testing all angles from 0 to 360 degrees.
Usage: python3 ss1-angles-0-to-360.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Trigonometry")
def q(diff, *rest, **kw): paper.q(diff, "Angles from 0° to 360° and trigonometric graphs", *rest, **kw)
sin = lambda d: math.sin(math.radians(d))
cos = lambda d: math.cos(math.radians(d))
tan = lambda d: math.tan(math.radians(d))
NTH = ["1st quadrant", "2nd quadrant", "3rd quadrant", "4th quadrant"]
quad = lambda d: NTH[int(d % 360 // 90)]

def solve(f, lo=0, hi=360):
    """Whole-degree solutions of f(angle) = 0 with lo < angle < hi."""
    return [d for d in range(lo + 1, hi) if d % 90 and abs(f(d)) < 1e-9]
def pair(sols):
    assert len(sols) == 2, sols
    return rf"${sols[0]}^\circ$ and ${sols[1]}^\circ$"

# ======================= EASY =======================
q("easy", r"An angle of $214^\circ$ is measured anticlockwise from the positive $x$-axis. In which quadrant does it lie?",
  "3rd quadrant", ["2nd quadrant", "4th quadrant", "1st quadrant"], "A", r"""
Each quadrant covers $90^\circ$, going anticlockwise:

- 1st: $0^\circ$ to $90^\circ$
- 2nd: $90^\circ$ to $180^\circ$
- 3rd: $180^\circ$ to $270^\circ$
- 4th: $270^\circ$ to $360^\circ$

$214^\circ$ is between $180^\circ$ and $270^\circ$, so it is in the 3rd quadrant.

Option "2nd quadrant" holds the obtuse angles, up to $180^\circ$. Option "4th quadrant" is where you get to by measuring $34^\circ$ **below** the positive $x$-axis. Option "1st quadrant" holds only acute angles.
""", quad(214), [quad(135), quad(-34), quad(45)])

q("easy", r"Which angle between $0^\circ$ and $360^\circ$ is equivalent to $430^\circ$?",
  r"$70^\circ$", [r"$250^\circ$", r"$340^\circ$", r"$790^\circ$"], "B", r"""
A full turn ($360^\circ$) brings you back to the same position, so subtract $360^\circ$:

$430^\circ - 360^\circ = 70^\circ$

Option $250^\circ$ subtracts $180^\circ$, only half a turn. Option $340^\circ$ subtracts $90^\circ$, a quarter turn. Option $790^\circ$ adds $360^\circ$; it is equivalent, but it is not between $0^\circ$ and $360^\circ$.
""", 430 % 360, [430 - 180, 430 - 90, 430 + 360])

q("easy", r"Express $-110^\circ$ as an angle between $0^\circ$ and $360^\circ$.",
  r"$250^\circ$", [r"$110^\circ$", r"$70^\circ$", r"$470^\circ$"], "C", r"""
A negative angle is measured **clockwise**. Add a full turn to find the equivalent positive angle:

$-110^\circ + 360^\circ = 250^\circ$

Option $110^\circ$ just drops the minus sign, which turns the other way. Option $70^\circ$ adds $180^\circ$ instead of $360^\circ$. Option $470^\circ$ adds $110^\circ$ to $360^\circ$ instead of subtracting it.
""", -110 % 360, [110, -110 + 180, 360 + 110])

pos2 = [n for n, f in (("Sine", sin), ("Cosine", cos), ("Tangent", tan)) if f(130) > 0]
assert pos2 == ["Sine"]
q("easy", r"Which trigonometric ratios are positive for angles in the 2nd quadrant ($90^\circ$ to $180^\circ$)?",
  "Sine only", ["Cosine only", "Tangent only", "Sine, cosine and tangent"], "D", r"""
In the 2nd quadrant a point has a negative $x$ and a positive $y$. Since $\sin\theta = \frac{y}{r}$, $\cos\theta = \frac{x}{r}$ and $\tan\theta = \frac{y}{x}$:

- sine is positive
- cosine and tangent are negative

The word **ACTS**, going clockwise from the 1st quadrant, gives the ratios that are positive: **A**ll, **C**osine, **T**angent, **S**ine.

Option "Cosine only" is the 4th quadrant. Option "Tangent only" is the 3rd quadrant. Option "Sine, cosine and tangent" is the 1st quadrant.
""", pos2[0] + " only", ["Cosine only", "Tangent only", "Sine, cosine and tangent"])

low = min(range(0, 361), key=sin)
q("easy", r"For which value of $\theta$ from $0^\circ$ to $360^\circ$ does the graph of $\sin\theta$ reach its lowest point?",
  r"$270^\circ$", [r"$90^\circ$", r"$180^\circ$", r"$360^\circ$"], "A", r"""
The graph of $\sin\theta$ starts at $0$, rises to $1$ at $90^\circ$, falls back to $0$ at $180^\circ$, and falls to $-1$ at $270^\circ$. Then it returns to $0$ at $360^\circ$.

The lowest value, $-1$, is at $270^\circ$.

Option $90^\circ$ is the **highest** point. Option $180^\circ$ is the lowest point of the **cosine** graph; $\sin 180^\circ = 0$. Option $360^\circ$ is where the sine graph is back at $0$.
""", low, [max(range(0, 361), key=sin), min(range(0, 361), key=cos), 360])

q("easy", r"What is the greatest possible value of $\cos\theta$?",
  "$1$", ["$0$", "$-1$", "$360$"], "B", r"""
On a unit circle, $\cos\theta$ is the $x$-coordinate of a point on the circle. The radius is $1$, so $x$ is never more than $1$ or less than $-1$.

$\cos\theta = 1$ when $\theta = 0^\circ$ or $360^\circ$.

Option $0$ is the value at $90^\circ$ and $270^\circ$. Option $-1$ is the **least** value, at $180^\circ$. Option $360$ is the number of degrees in one full wave, not a value of $\cos\theta$.
""", max(cos(d) for d in range(361)), [round(cos(90), 9), min(cos(d) for d in range(361)), 360])

q("easy", r"Find the value of $\cos 135^\circ$.",
  r"$-\frac{1}{\sqrt{2}}$", [r"$\frac{1}{\sqrt{2}}$", r"$-\frac{1}{2}$", r"$-\frac{\sqrt{3}}{2}$"], "C", r"""
$135^\circ$ is in the 2nd quadrant, where cosine is **negative**.

The related acute angle is $180^\circ - 135^\circ = 45^\circ$.

$\cos 135^\circ = -\cos 45^\circ = -\dfrac{1}{\sqrt{2}}$

Option $\frac{1}{\sqrt{2}}$ has the wrong sign. Option $-\frac{1}{2}$ is $\cos 120^\circ$. Option $-\frac{\sqrt{3}}{2}$ is $\cos 150^\circ$.
""", cos(135), [cos(45), cos(120), cos(150)])

q("easy", r"Find the value of $\sin 150^\circ$.",
  r"$\frac{1}{2}$", [r"$-\frac{1}{2}$", r"$\frac{\sqrt{3}}{2}$", r"$-\frac{\sqrt{3}}{2}$"], "D", r"""
$150^\circ$ is in the 2nd quadrant, where sine is **positive**.

The related acute angle is $180^\circ - 150^\circ = 30^\circ$.

$\sin 150^\circ = \sin 30^\circ = \dfrac{1}{2}$

Option $-\frac{1}{2}$ has the wrong sign. Option $\frac{\sqrt{3}}{2}$ is $\sin 60^\circ$; the acute angle is measured from the $x$-axis, not the $y$-axis. Option $-\frac{\sqrt{3}}{2}$ is $\cos 150^\circ$.
""", sin(150), [-sin(150), sin(60), cos(150)])

# ======================= MEDIUM =======================
q("medium", r"Which of these is equal to $\cos 140^\circ$?",
  r"$-\cos 40^\circ$", [r"$\cos 40^\circ$", r"$\sin 40^\circ$", r"$-\cos 50^\circ$"], "A", r"""
$140^\circ$ is in the 2nd quadrant, so its cosine is negative. The related acute angle is $180^\circ - 140^\circ = 40^\circ$.

$\cos 140^\circ = -\cos 40^\circ$

Option $\cos 40^\circ$ forgets the minus sign. Option $\sin 40^\circ$ is equal to $\sin 140^\circ$, not $\cos 140^\circ$. Option $-\cos 50^\circ$ uses $140^\circ - 90^\circ$; measure the acute angle from the $x$-axis.
""", cos(140), [cos(180 - 140), sin(140), -cos(140 - 90)])

q("medium", r"Find the value of $\tan 225^\circ$.",
  "$1$", ["$-1$", r"$\sqrt{3}$", r"$\frac{1}{\sqrt{3}}$"], "B", r"""
$225^\circ$ is in the 3rd quadrant, where tangent is **positive** (both $x$ and $y$ are negative, so $\frac{y}{x}$ is positive).

The related acute angle is $225^\circ - 180^\circ = 45^\circ$.

$\tan 225^\circ = \tan 45^\circ = 1$

Option $-1$ has the wrong sign; sine and cosine are negative in this quadrant, but tangent is not. Option $\sqrt{3}$ is $\tan 240^\circ$. Option $\frac{1}{\sqrt{3}}$ is $\tan 210^\circ$.
""", tan(225), [-tan(225), tan(240), tan(210)])

q("medium", r"Find the value of $\sin 300^\circ$.",
  r"$-\frac{\sqrt{3}}{2}$", [r"$\frac{\sqrt{3}}{2}$", r"$\frac{1}{2}$", r"$-\frac{1}{2}$"], "C", r"""
$300^\circ$ is in the 4th quadrant, where sine is **negative**.

The related acute angle is $360^\circ - 300^\circ = 60^\circ$.

$\sin 300^\circ = -\sin 60^\circ = -\dfrac{\sqrt{3}}{2}$

Option $\frac{\sqrt{3}}{2}$ has the wrong sign. Option $\frac{1}{2}$ is $\cos 300^\circ$. Option $-\frac{1}{2}$ uses $300^\circ - 270^\circ = 30^\circ$ as the acute angle, which is measured from the $y$-axis.
""", sin(300), [sin(60), cos(300), -sin(300 - 270)])

assert round(sin(35), 4) == 0.5736 and round(cos(35), 4) == 0.8192
q("medium", r"Given that $\sin 35^\circ = 0.5736$ and $\cos 35^\circ = 0.8192$, find $\sin 215^\circ$.",
  "$-0.5736$", ["$0.5736$", "$-0.8192$", "$0.8192$"], "D", r"""
$215^\circ$ is in the 3rd quadrant, where sine is negative. The related acute angle is $215^\circ - 180^\circ = 35^\circ$.

$\sin 215^\circ = -\sin 35^\circ = -0.5736$

Option $0.5736$ has the wrong sign. Option $-0.8192$ is $\cos 215^\circ$. Option $0.8192$ uses $\cos 35^\circ$ and also has the wrong sign.
""", sin(215), [sin(35), cos(215), cos(35)], rounded=True)

q("medium", r"Find the value of $\cos(-60^\circ)$.",
  r"$\frac{1}{2}$", [r"$-\frac{1}{2}$", r"$-\frac{\sqrt{3}}{2}$", r"$\frac{\sqrt{3}}{2}$"], "A", r"""
Change to a positive angle: $-60^\circ + 360^\circ = 300^\circ$.

$300^\circ$ is in the 4th quadrant, where cosine is **positive**. The related acute angle is $360^\circ - 300^\circ = 60^\circ$.

$\cos(-60^\circ) = \cos 60^\circ = \dfrac{1}{2}$

Option $-\frac{1}{2}$ assumes that a negative angle must have a negative cosine. Option $-\frac{\sqrt{3}}{2}$ is $\sin(-60^\circ)$. Option $\frac{\sqrt{3}}{2}$ is $\sin 60^\circ$.
""", cos(-60), [-cos(60), sin(-60), sin(60)])

q("medium", r"Solve $\sin\theta = \frac{1}{2}$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$30^\circ$ and $150^\circ$", [r"$30^\circ$ and $330^\circ$", r"$30^\circ$ and $210^\circ$", r"$210^\circ$ and $330^\circ$"], "B", r"""
$\sin 30^\circ = \frac{1}{2}$, so the related acute angle is $30^\circ$.

Sine is positive in the 1st and 2nd quadrants:

- 1st: $\theta = 30^\circ$
- 2nd: $\theta = 180^\circ - 30^\circ = 150^\circ$

Option "$30^\circ$ and $330^\circ$" uses the 1st and 4th quadrants, where **cosine** is positive. Option "$30^\circ$ and $210^\circ$" uses the 1st and 3rd, where **tangent** is positive. Option "$210^\circ$ and $330^\circ$" solves $\sin\theta = -\frac{1}{2}$.
""", pair(solve(lambda d: sin(d) - .5)), [pair(solve(lambda d: cos(d) - cos(30))), pair(solve(lambda d: tan(d) - tan(30))), pair(solve(lambda d: sin(d) + .5))])

q("medium", r"Solve $\cos\theta = -\frac{\sqrt{3}}{2}$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$150^\circ$ and $210^\circ$", [r"$30^\circ$ and $330^\circ$", r"$120^\circ$ and $240^\circ$", r"$210^\circ$ and $330^\circ$"], "C", r"""
$\cos 30^\circ = \frac{\sqrt{3}}{2}$, so the related acute angle is $30^\circ$.

Cosine is negative in the 2nd and 3rd quadrants:

- 2nd: $\theta = 180^\circ - 30^\circ = 150^\circ$
- 3rd: $\theta = 180^\circ + 30^\circ = 210^\circ$

Option "$30^\circ$ and $330^\circ$" ignores the minus sign. Option "$120^\circ$ and $240^\circ$" uses $60^\circ$ as the acute angle; these solve $\cos\theta = -\frac{1}{2}$. Option "$210^\circ$ and $330^\circ$" uses the quadrants where **sine** is negative.
""", pair(solve(lambda d: cos(d) + cos(30))), [pair(solve(lambda d: cos(d) - cos(30))), pair(solve(lambda d: cos(d) + .5)), pair(solve(lambda d: sin(d) + sin(30)))])

fits = {quad(d) for d in range(1, 360) if d % 90 and sin(d) < 0 and tan(d) > 0}
assert len(fits) == 1
where = lambda s, t: {quad(d) for d in range(1, 360) if d % 90 and (sin(d) > 0) == s and (tan(d) > 0) == t}.pop()
q("medium", r"If $\sin\theta$ is negative and $\tan\theta$ is positive, in which quadrant is $\theta$?",
  "3rd quadrant", ["1st quadrant", "2nd quadrant", "4th quadrant"], "D", r"""
- $\sin\theta$ is negative in the 3rd and 4th quadrants.
- $\tan\theta$ is positive in the 1st and 3rd quadrants.

Only the **3rd quadrant** is in both lists.

In option "1st quadrant", sine and tangent are both positive. In option "2nd quadrant", sine is positive and tangent is negative. In option "4th quadrant", sine and tangent are both negative.
""", fits.pop(), [where(True, True), where(True, False), where(False, False)])

x, y = -3, 4
r = math.isqrt(x * x + y * y)
q("medium", r"P is the point $(-3, 4)$ and O is the origin. The angle between OP and the positive $x$-axis, measured anticlockwise, is $\theta$. Find $\cos\theta$.",
  r"$-\frac{3}{5}$", [r"$\frac{3}{5}$", r"$\frac{4}{5}$", r"$-\frac{4}{3}$"], "A", r"""
$r = OP = \sqrt{(-3)^2 + 4^2} = \sqrt{25} = 5$

$\cos\theta = \dfrac{x}{r} = \dfrac{-3}{5} = -\dfrac{3}{5}$

P is in the 2nd quadrant, where cosine is negative ✓

Option $\frac{3}{5}$ forgets that $x$ is negative. Option $\frac{4}{5}$ is $\sin\theta = \frac{y}{r}$. Option $-\frac{4}{3}$ is $\tan\theta = \frac{y}{x}$.
""", F(x, r), [F(-x, r), F(y, r), F(y, x)])

def crossings(level):
    v = [sin(d + .5) - level for d in range(-1, 361)]
    return sum(a * b < 0 for a, b in zip(v, v[1:]))
q("medium", r"How many values of $\theta$ between $0^\circ$ and $360^\circ$ satisfy $\sin\theta = -0.4$?",
  "$2$", ["$1$", "$0$", "$4$"], "B", r"""
Imagine the line $y = -0.4$ drawn on the graph of $\sin\theta$. The graph is below zero between $180^\circ$ and $360^\circ$. It passes $-0.4$ once on the way down to $-1$, and once on the way back up.

So there are $2$ values, one in the 3rd quadrant and one in the 4th.

Option $1$ is true only for the lowest value, $\sin\theta = -1$, or the highest, $\sin\theta = 1$. Option $0$ would be right for a number below $-1$, such as $-1.4$. Option $4$ is the number of values in **two** full turns, $0^\circ$ to $720^\circ$.
""", crossings(-0.4), [sum(abs(sin(d) + 1) < 1e-12 for d in range(361)), crossings(-1.4), 2 * crossings(-0.4)])

q("medium", r"If $\tan\theta = -1$ and $\theta$ is obtuse, find $\theta$.",
  r"$135^\circ$", [r"$45^\circ$", r"$315^\circ$", r"$225^\circ$"], "C", r"""
$\tan 45^\circ = 1$, so the related acute angle is $45^\circ$.

An obtuse angle is in the 2nd quadrant, where tangent is negative:

$\theta = 180^\circ - 45^\circ = 135^\circ$

Option $45^\circ$ ignores the minus sign, and it is acute. Option $315^\circ$ also has a tangent of $-1$, but it is a **reflex** angle. Option $225^\circ$ adds $45^\circ$ to $180^\circ$; its tangent is $+1$.
""", solve(lambda d: tan(d) + 1, 90, 180)[0], [45, solve(lambda d: tan(d) + 1, 180, 360)[0], 180 + 45])

# ======================= HARD =======================
q("hard", r"Solve $2\sin\theta + \sqrt{3} = 0$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$240^\circ$ and $300^\circ$", [r"$60^\circ$ and $120^\circ$", r"$120^\circ$ and $240^\circ$", r"$210^\circ$ and $330^\circ$"], "D", r"""
$2\sin\theta = -\sqrt{3}$, so $\sin\theta = -\dfrac{\sqrt{3}}{2}$

$\sin 60^\circ = \dfrac{\sqrt{3}}{2}$, so the related acute angle is $60^\circ$. Sine is negative in the 3rd and 4th quadrants:

- 3rd: $\theta = 180^\circ + 60^\circ = 240^\circ$
- 4th: $\theta = 360^\circ - 60^\circ = 300^\circ$

Option "$60^\circ$ and $120^\circ$" loses the minus sign and solves $\sin\theta = \frac{\sqrt{3}}{2}$. Option "$120^\circ$ and $240^\circ$" uses the quadrants where **cosine** is negative. Option "$210^\circ$ and $330^\circ$" uses $30^\circ$ as the acute angle; these solve $\sin\theta = -\frac{1}{2}$.
""", pair(solve(lambda d: 2 * sin(d) + math.sqrt(3))), [pair(solve(lambda d: 2 * sin(d) - math.sqrt(3))), pair(solve(lambda d: cos(d) + cos(60))), pair(solve(lambda d: sin(d) + .5))])

t = 180 + math.degrees(math.asin(5 / 13))
assert quad(t) == "3rd quadrant" and abs(sin(t) + 5 / 13) < 1e-12
q("hard", r"If $\sin\theta = -\frac{5}{13}$ and $180^\circ < \theta < 270^\circ$, find $\tan\theta$.",
  r"$\frac{5}{12}$", [r"$-\frac{5}{12}$", r"$\frac{12}{5}$", r"$-\frac{12}{13}$"], "A", r"""
Take $r = 13$ and $y = -5$. Then

$x^2 = 13^2 - 5^2 = 144$

$\theta$ is in the 3rd quadrant, where $x$ is negative, so $x = -12$.

$\tan\theta = \dfrac{y}{x} = \dfrac{-5}{-12} = \dfrac{5}{12}$

Tangent is positive in the 3rd quadrant ✓

Option $-\frac{5}{12}$ would be right in the 4th quadrant. Option $\frac{12}{5}$ is upside down, $\frac{x}{y}$. Option $-\frac{12}{13}$ is $\cos\theta$.
""", tan(t), [tan(360 - (t - 180)), 1 / tan(t), cos(t)])

ans = solve(lambda d: cos(d) - sin(200), 90, 180)
assert len(ans) == 1
q("hard", r"If $\cos\theta = \sin 200^\circ$ and $90^\circ < \theta < 180^\circ$, find $\theta$.",
  r"$110^\circ$", [r"$160^\circ$", r"$70^\circ$", r"$250^\circ$"], "B", r"""
**Right side:** $200^\circ$ is in the 3rd quadrant, so $\sin 200^\circ = -\sin 20^\circ$.

**Change sine to cosine:** $\sin 20^\circ = \cos(90^\circ - 20^\circ) = \cos 70^\circ$, so $\cos\theta = -\cos 70^\circ$.

**2nd quadrant:** cosine is negative there, and $\theta = 180^\circ - 70^\circ = 110^\circ$.

Option $160^\circ$ skips the change from sine to cosine and uses $180^\circ - 20^\circ$. Option $70^\circ$ is the related acute angle; its cosine is positive. Option $250^\circ$ has the right cosine, but it is not between $90^\circ$ and $180^\circ$.
""", ans[0], [180 - 20, 90 - 20, solve(lambda d: cos(d) - sin(200), 180, 270)[0]])

val = sin(120) * cos(330) + tan(135)
q("hard", r"Without using tables, evaluate $\sin 120^\circ \times \cos 330^\circ + \tan 135^\circ$.",
  r"$-\frac{1}{4}$", [r"$\frac{7}{4}$", r"$-\frac{7}{4}$", r"$\frac{3}{4}$"], "C", r"""
Work out each ratio from its related acute angle:

- $\sin 120^\circ = +\sin 60^\circ = \dfrac{\sqrt{3}}{2}$ (2nd quadrant)
- $\cos 330^\circ = +\cos 30^\circ = \dfrac{\sqrt{3}}{2}$ (4th quadrant)
- $\tan 135^\circ = -\tan 45^\circ = -1$ (2nd quadrant)

$\dfrac{\sqrt{3}}{2} \times \dfrac{\sqrt{3}}{2} + (-1) = \dfrac{3}{4} - 1 = -\dfrac{1}{4}$

Option $\frac{7}{4}$ takes $\tan 135^\circ$ as $+1$. Option $-\frac{7}{4}$ takes $\cos 330^\circ$ as negative. Option $\frac{3}{4}$ is the product only, without $\tan 135^\circ$.
""", val, [sin(120) * cos(330) + 1, -sin(120) * cos(330) + tan(135), sin(120) * cos(330)])

both = [d for d in range(361) if abs(sin(d) + .5) < 1e-9 and abs(cos(d) - math.sqrt(3) / 2) < 1e-9]
q("hard", r"$\theta$ is between $0^\circ$ and $360^\circ$. If $\sin\theta = -\frac{1}{2}$ and $\cos\theta = \frac{\sqrt{3}}{2}$, find $\theta$.",
  r"$330^\circ$", [r"$30^\circ$", r"$150^\circ$", r"$210^\circ$"], "D", r"""
Sine is negative and cosine is positive, so $\theta$ is in the **4th quadrant**.

$\sin 30^\circ = \frac{1}{2}$ and $\cos 30^\circ = \frac{\sqrt{3}}{2}$, so the related acute angle is $30^\circ$.

$\theta = 360^\circ - 30^\circ = 330^\circ$

Option $30^\circ$ has the right cosine, but its sine is $+\frac{1}{2}$. In option $150^\circ$ both signs are wrong: the sine is positive and the cosine is negative. Option $210^\circ$ has the right sine, but its cosine is negative.
""", both[0], [30, 180 - 30, 180 + 30])
assert len(both) == 1

q("hard", r"Solve $4\cos\theta + 3 = 1$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$120^\circ$ and $240^\circ$", [r"$60^\circ$ and $300^\circ$", r"$150^\circ$ and $210^\circ$", r"$210^\circ$ and $330^\circ$"], "A", r"""
$4\cos\theta = 1 - 3 = -2$, so $\cos\theta = -\dfrac{1}{2}$

$\cos 60^\circ = \dfrac{1}{2}$, so the related acute angle is $60^\circ$. Cosine is negative in the 2nd and 3rd quadrants:

- 2nd: $\theta = 180^\circ - 60^\circ = 120^\circ$
- 3rd: $\theta = 180^\circ + 60^\circ = 240^\circ$

**Check:** $4 \times \left(-\frac{1}{2}\right) + 3 = 1$ ✓

Option "$60^\circ$ and $300^\circ$" loses the minus sign. Option "$150^\circ$ and $210^\circ$" uses $30^\circ$ as the acute angle. Option "$210^\circ$ and $330^\circ$" solves $\sin\theta = -\frac{1}{2}$ instead of $\cos\theta = -\frac{1}{2}$.
""", pair(solve(lambda d: 4 * cos(d) + 3 - 1)), [pair(solve(lambda d: 4 * cos(d) - 2)), pair(solve(lambda d: cos(d) + cos(30))), pair(solve(lambda d: sin(d) + .5))])

q("hard", r"The graphs of $\sin\theta$ and $\cos\theta$ are drawn on the same axes for $0^\circ \le \theta \le 360^\circ$. For which values of $\theta$ do the two graphs cross?",
  r"$45^\circ$ and $225^\circ$", [r"$45^\circ$ and $135^\circ$", r"$45^\circ$ and $315^\circ$", r"$135^\circ$ and $315^\circ$"], "B", r"""
The graphs cross where $\sin\theta = \cos\theta$. Divide both sides by $\cos\theta$:

$\dfrac{\sin\theta}{\cos\theta} = \tan\theta = 1$

The related acute angle is $45^\circ$, and tangent is positive in the 1st and 3rd quadrants:

$\theta = 45^\circ$ or $\theta = 180^\circ + 45^\circ = 225^\circ$

**Check:** at $225^\circ$, sine and cosine are both $-\frac{1}{\sqrt{2}}$ ✓

At option "$45^\circ$ and $135^\circ$" the two angles have the same **sine**, but $\cos 135^\circ$ is negative. At option "$45^\circ$ and $315^\circ$" they have the same **cosine**, but $\sin 315^\circ$ is negative. Option "$135^\circ$ and $315^\circ$" solves $\sin\theta = -\cos\theta$.
""", pair(solve(lambda d: sin(d) - cos(d))), [pair(solve(lambda d: sin(d) - sin(45))), pair(solve(lambda d: cos(d) - cos(45))), pair(solve(lambda d: sin(d) + cos(d)))])

paper.write(sys.argv[1])
