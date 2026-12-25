r"""SS3 Angles between 0 and 360 degrees questions (New General Mathematics SS3, Chapter 6).

Original questions that follow the chapter: graphs of sine, cosine and tangent, graphs such as a + b sin nx,
and equations solved from them.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-angles-0-to-360.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Trigonometry")
def q(diff, *rest, **kw): paper.q(diff, "Angles from 0° to 360° and trigonometric graphs", *rest, **kw)
def sin(d): return round(math.sin(math.radians(d)), 9) + 0.0
def cos(d): return round(math.cos(math.radians(d)), 9) + 0.0
def tan(d): return math.inf if cos(d) == 0 else round(math.tan(math.radians(d)), 9) + 0.0
RING = range(0, 361)
def solve(f, lo=0, hi=360): return [d for d in range(lo, hi + 1) if abs(f(d)) < 1e-8]
def text(ds): return " or ".join(rf"${d}^\circ$" for d in ds)

# ======================= EASY =======================
q("easy", r"What is the **greatest** value of $3\sin\theta$?",
  "$3$", ["$1$", "$-3$", r"$\frac{1}{3}$"], "A", r"""
The greatest value of $\sin\theta$ is $1$, when $\theta = 90^\circ$.

So the greatest value of $3\sin\theta$ is $3 \times 1 = 3$.

Option $1$ is the greatest value of $\sin\theta$. Option $-3$ is the least value of $3\sin\theta$. Option $\frac{1}{3}$ divides by $3$ instead of multiplying.
""", max(3 * sin(d) for d in RING), [1, -3, F(1, 3)])

q("easy", r"What is the **least** value of $1 + \cos\theta$?",
  "$0$", ["$-1$", "$1$", "$2$"], "B", r"""
The least value of $\cos\theta$ is $-1$, when $\theta = 180^\circ$.

$1 + (-1) = 0$

Option $-1$ is the least value of $\cos\theta$. Option $1$ is the value when $\cos\theta = 0$. Option $2$ is the greatest value.
""", min(1 + cos(d) for d in RING), [-1, 1, 2])

q("easy", r"What is the value of $\cos 180^\circ$?",
  "$-1$", ["$0$", "$1$", r"$-\frac{1}{2}$"], "C", r"""
The graph of $\cos\theta$ starts at $1$ when $\theta = 0^\circ$, crosses the axis at $90^\circ$, and reaches its lowest point, $-1$, at $180^\circ$.

Option $0$ is $\cos 90^\circ$. Option $1$ is $\cos 0^\circ$. Option $-\frac{1}{2}$ is $\cos 120^\circ$.
""", cos(180), [cos(90), cos(0), cos(120)])

q("easy", r"For which of these values of $\theta$ is $\tan\theta$ **not defined**?",
  r"$270^\circ$", [r"$0^\circ$", r"$180^\circ$", r"$360^\circ$"], "D", r"""
$\tan\theta = \dfrac{\sin\theta}{\cos\theta}$, so it is not defined when $\cos\theta = 0$. This happens at $90^\circ$ and $270^\circ$.

Option $0^\circ$, option $180^\circ$ and option $360^\circ$ are all places where $\tan\theta = 0$, because $\sin\theta = 0$ there.
""", next(d for d in (0, 180, 270, 360) if tan(d) == math.inf), [0, 180, 360])

q("easy", r"How many complete waves does the graph of $\sin 4\theta$ have from $\theta = 0^\circ$ to $\theta = 360^\circ$?",
  "$4$", ["$1$", "$2$", "$8$"], "A", r"""
$\sin\theta$ makes $1$ complete wave from $0^\circ$ to $360^\circ$. When $\theta$ goes from $0^\circ$ to $360^\circ$, $4\theta$ goes from $0^\circ$ to $1440^\circ$, which is $4 \times 360^\circ$. So there are $4$ waves.

Option $1$ is for $\sin\theta$. Option $2$ is the number of waves from $0^\circ$ to $180^\circ$. Option $8$ counts high points and low points separately.
""", sum(abs(math.sin(math.radians(4 * d / 2)) - 1) < 1e-9 for d in range(720)), [1, 2, 8])

q("easy", r"Which of these is equal to $\sin 200^\circ$?",
  r"$-\sin 20^\circ$", [r"$\sin 20^\circ$", r"$\cos 20^\circ$", r"$-\cos 20^\circ$"], "B", r"""
$200^\circ$ is in the 3rd quadrant, where sine is negative. The acute angle is $200^\circ - 180^\circ = 20^\circ$:

$\sin 200^\circ = -\sin 20^\circ$

Option $\sin 20^\circ$ has the wrong sign. Option $\cos 20^\circ$ changes sine to cosine and also has the wrong sign. Option $-\cos 20^\circ$ is $\cos 200^\circ$.
""", sin(200), [sin(20), cos(20), cos(200)])

q("easy", r"The graph of $y = \sin\theta$ is drawn from $\theta = 0^\circ$ to $\theta = 360^\circ$. How many points of the graph are on the $\theta$-axis, counting both ends?",
  "$3$", ["$1$", "$2$", "$4$"], "C", r"""
The graph is on the $\theta$-axis where $\sin\theta = 0$. This happens at $0^\circ$, $180^\circ$ and $360^\circ$: $3$ points.

Option $1$ counts only the middle point, $180^\circ$. Option $2$ leaves out one of the ends; it is also the answer for $\cos\theta$. Option $4$ counts one point for each quadrant.
""", len(solve(sin)), [1, len(solve(cos)), 4])

q("easy", r"How is the graph of $y = \cos\theta + 3$ obtained from the graph of $y = \cos\theta$?",
  "Move it up by $3$ units", ["Move it down by $3$ units", "Move it $3$ units to the right", "Make it $3$ times as tall"], "D", r"""
Every value of $\cos\theta$ is increased by $3$, so every point moves **up** by $3$ units. The new graph goes from $2$ up to $4$.

Option "Move it down by $3$ units" gives $\cos\theta - 3$. Option "Move it $3$ units to the right" changes $\theta$, not $y$. Option "Make it $3$ times as tall" gives $3\cos\theta$.
""", "Move it up by $3$ units", ["Move it down by $3$ units", "Move it $3$ units to the right", "Make it $3$ times as tall"], hand=True)

# ======================= MEDIUM =======================
q("medium", r"Given that $\sin 40^\circ = 0.6428$, solve $\sin\theta = -0.6428$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$220^\circ$ or $320^\circ$", [r"$40^\circ$ or $140^\circ$", r"$140^\circ$ or $220^\circ$", r"$40^\circ$ or $320^\circ$"], "A", r"""
The acute angle is $40^\circ$. Sine is negative in the 3rd and 4th quadrants:

- 3rd quadrant: $180^\circ + 40^\circ = 220^\circ$
- 4th quadrant: $360^\circ - 40^\circ = 320^\circ$

Option $40^\circ$ or $140^\circ$ solves $\sin\theta = +0.6428$. Option $140^\circ$ or $220^\circ$ uses the quadrants where **cosine** is negative. Option $40^\circ$ or $320^\circ$ uses the quadrants where cosine is positive.
""", text(solve(lambda d: sin(d) + sin(40))), [text(solve(lambda d: sin(d) - sin(40))), text(solve(lambda d: cos(d) + cos(40))), text(solve(lambda d: cos(d) - cos(40)))])

q("medium", r"Find the **greatest** value of $5 - 2\sin\theta$.",
  "$7$", ["$3$", "$5$", "$10$"], "B", r"""
Because $2\sin\theta$ is **subtracted**, the greatest value comes from the least value of $\sin\theta$, which is $-1$:

$5 - 2(-1) = 5 + 2 = 7$

This happens at $\theta = 270^\circ$.

Option $3$ uses $\sin\theta = 1$, which gives the least value. Option $5$ uses $\sin\theta = 0$. Option $10$ multiplies $5$ by $2$.
""", max(5 - 2 * sin(d) for d in RING), [min(5 - 2 * sin(d) for d in RING), 5, 10])

q("medium", r"Solve $1 + 2\cos\theta = 0$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$120^\circ$ or $240^\circ$", [r"$60^\circ$ or $300^\circ$", r"$210^\circ$ or $330^\circ$", r"$120^\circ$ or $300^\circ$"], "C", r"""
$2\cos\theta = -1$, so $\cos\theta = -\dfrac{1}{2}$

$\cos 60^\circ = \dfrac{1}{2}$, and cosine is negative in the 2nd and 3rd quadrants:

- $180^\circ - 60^\circ = 120^\circ$
- $180^\circ + 60^\circ = 240^\circ$

Option $60^\circ$ or $300^\circ$ solves $\cos\theta = +\frac{1}{2}$. Option $210^\circ$ or $330^\circ$ solves $\sin\theta = -\frac{1}{2}$. Option $120^\circ$ or $300^\circ$ uses the quadrants where **tangent** is negative.
""", text(solve(lambda d: 1 + 2 * cos(d))), [text(solve(lambda d: 1 - 2 * cos(d))), text(solve(lambda d: 1 + 2 * sin(d))), text(solve(lambda d: tan(d) + tan(60)))])

q("medium", r"Find the **smallest** positive value of $\theta$ for which $\sin 2\theta = 1$.",
  r"$45^\circ$", [r"$90^\circ$", r"$180^\circ$", r"$135^\circ$"], "D", r"""
$\sin 90^\circ = 1$, so

$2\theta = 90^\circ$

$\theta = 45^\circ$

Option $90^\circ$ is the value of $2\theta$, not $\theta$. Option $180^\circ$ multiplies $90^\circ$ by $2$ instead of dividing. Option $135^\circ$ comes from $2\theta = 270^\circ$, where the sine is $-1$.
""", solve(lambda d: sin(2 * d) - 1, 1)[0], [90, 90 * 2, solve(lambda d: sin(2 * d) + 1, 1)[0]])

q("medium", r"A table of values is made for $y = 2\sin\theta - 1$. What is $y$ when $\theta = 210^\circ$?",
  "$-2$", ["$0$", "$-3$", r"$-\frac{3}{2}$"], "A", r"""
$\sin 210^\circ = -\sin 30^\circ = -\dfrac{1}{2}$

$y = 2 \times \left(-\dfrac{1}{2}\right) - 1 = -1 - 1 = -2$

Option $0$ uses $\sin 210^\circ = +\frac{1}{2}$. Option $-3$ is the value at $270^\circ$. Option $-\frac{3}{2}$ forgets to multiply by $2$.
""", 2 * sin(210) - 1, [2 * sin(30) - 1, 2 * sin(270) - 1, sin(210) - 1])

q("medium", r"How many values of $\theta$ from $0^\circ$ to $360^\circ$ satisfy $\cos 2\theta = \frac{1}{2}$?",
  "$4$", ["$2$", "$1$", "$8$"], "B", r"""
When $\theta$ goes from $0^\circ$ to $360^\circ$, $2\theta$ goes from $0^\circ$ to $720^\circ$, which is two complete waves.

$2\theta = 60^\circ, 300^\circ, 420^\circ, 660^\circ$

$\theta = 30^\circ, 150^\circ, 210^\circ, 330^\circ$

There are $4$ values.

Option $2$ is the number of values for $\cos\theta = \frac{1}{2}$. Option $1$ counts only the acute angle. Option $8$ doubles $4$ again.
""", len(solve(lambda d: cos(2 * d) - 0.5)), [len(solve(lambda d: cos(d) - 0.5)), 1, 8])

q("medium", r"For which value of $\theta$ from $0^\circ$ to $360^\circ$ does the graph of $\sin\frac{1}{2}\theta$ reach its highest point?",
  r"$180^\circ$", [r"$90^\circ$", r"$45^\circ$", r"$360^\circ$"], "C", r"""
$\sin 90^\circ = 1$ is the greatest value of sine, so

$\dfrac{1}{2}\theta = 90^\circ$

$\theta = 180^\circ$

Option $90^\circ$ is the highest point of $\sin\theta$. Option $45^\circ$ halves $90^\circ$ instead of doubling it; it is for $\sin 2\theta$. Option $360^\circ$ is where the graph comes back to the axis.
""", max(RING, key=lambda d: math.sin(math.radians(d / 2))), [max(RING, key=sin), solve(lambda d: sin(2 * d) - 1)[0], 360])

q("medium", r"Solve $\tan\theta = -\sqrt{3}$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$120^\circ$ or $300^\circ$", [r"$60^\circ$ or $240^\circ$", r"$120^\circ$ or $240^\circ$", r"$150^\circ$ or $330^\circ$"], "D", r"""
$\tan 60^\circ = \sqrt{3}$, and tangent is negative in the 2nd and 4th quadrants:

- $180^\circ - 60^\circ = 120^\circ$
- $360^\circ - 60^\circ = 300^\circ$

Option $60^\circ$ or $240^\circ$ solves $\tan\theta = +\sqrt{3}$. Option $120^\circ$ or $240^\circ$ uses the quadrants where **cosine** is negative. Option $150^\circ$ or $330^\circ$ solves $\tan\theta = -\frac{1}{\sqrt{3}}$.
""", text(solve(lambda d: tan(d) - tan(120))), [text(solve(lambda d: tan(d) - tan(60))), text(solve(lambda d: cos(d) + 0.5)), text(solve(lambda d: tan(d) - tan(150)))])

graphs = {r"$-\cos\theta$": lambda d: -cos(d), r"$\cos\theta$": cos, r"$\sin\theta$": sin, r"$-\sin\theta$": lambda d: -sin(d)}
q("medium", r"A graph starts at $-1$ when $\theta = 0^\circ$, rises to $1$ at $\theta = 180^\circ$, and falls back to $-1$ at $\theta = 360^\circ$. Which function is it?",
  r"$-\cos\theta$", [r"$\cos\theta$", r"$\sin\theta$", r"$-\sin\theta$"], "A", r"""
$\cos\theta$ is $1$, $-1$ and $1$ at $0^\circ$, $180^\circ$ and $360^\circ$. This graph has the opposite signs, so it is $-\cos\theta$, the reflection of $\cos\theta$ in the $\theta$-axis.

Option $\cos\theta$ starts at $1$, not $-1$. Options $\sin\theta$ and $-\sin\theta$ both start at $0$.
""", next(k for k, f in graphs.items() if [f(0), f(180), f(360)] == [-1, 1, -1]), [r"$\cos\theta$", r"$\sin\theta$", r"$-\sin\theta$"])

a = 2; b = 5 - a
q("medium", r"For the graph of $y = a + b\sin\theta$, $y = 2$ when $\theta = 0^\circ$, and $y = 5$ when $\theta = 90^\circ$. Find $y$ when $\theta = 270^\circ$.",
  "$-1$", ["$5$", "$-3$", "$2$"], "B", r"""
- At $0^\circ$: $a + b \times 0 = 2$, so $a = 2$
- At $90^\circ$: $2 + b \times 1 = 5$, so $b = 3$

At $270^\circ$, $\sin\theta = -1$:

$y = 2 + 3 \times (-1) = -1$

Option $5$ is the value at $90^\circ$. Option $-3$ leaves out the $2$. Option $2$ is the value at $0^\circ$ and $180^\circ$.
""", a + b * sin(270), [a + b * sin(90), b * sin(270), a + b * sin(180)])

q("medium", r"Given that $\cos 72^\circ = 0.3090$, find the value of $\theta$ between $180^\circ$ and $270^\circ$ for which $\cos\theta = -0.3090$.",
  r"$252^\circ$", [r"$108^\circ$", r"$288^\circ$", r"$198^\circ$"], "C", r"""
The acute angle is $72^\circ$, and $\theta$ is in the 3rd quadrant:

$\theta = 180^\circ + 72^\circ = 252^\circ$

Option $108^\circ$ also has the cosine $-0.3090$, but it is in the 2nd quadrant. Option $288^\circ$ is $360^\circ - 72^\circ$, where the cosine is **positive**. Option $198^\circ$ adds $90^\circ - 72^\circ = 18^\circ$ instead of $72^\circ$.
""", solve(lambda d: cos(d) + cos(72), 180, 270)[0], [180 - 72, 360 - 72, 180 + 18])

# ======================= HARD =======================
q("hard", r"How many values of $\theta$ from $0^\circ$ to $360^\circ$ satisfy $2\cos^2\theta = \cos\theta$?",
  "$4$", ["$2$", "$3$", "$1$"], "D", r"""
Don't divide by $\cos\theta$, because it may be $0$. Factorise:

$2\cos^2\theta - \cos\theta = 0$

$\cos\theta(2\cos\theta - 1) = 0$

- $\cos\theta = 0$ gives $\theta = 90^\circ, 270^\circ$
- $\cos\theta = \dfrac{1}{2}$ gives $\theta = 60^\circ, 300^\circ$

There are $4$ values.

Option $2$ divides by $\cos\theta$ and loses $90^\circ$ and $270^\circ$. Option $3$ misses one value, such as $300^\circ$. Option $1$ gives only the acute angle.
""", len(solve(lambda d: 2 * cos(d) ** 2 - cos(d))), [len(solve(lambda d: 2 * cos(d) - 1)), 3, 1])

q("hard", r"Solve $3\sin\theta = \sqrt{3}\cos\theta$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$30^\circ$ or $210^\circ$", [r"$60^\circ$ or $240^\circ$", r"$30^\circ$ or $150^\circ$", r"$30^\circ$ or $330^\circ$"], "A", r"""
Divide both sides by $3\cos\theta$:

$\tan\theta = \dfrac{\sqrt{3}}{3} = \dfrac{1}{\sqrt{3}}$

$\tan 30^\circ = \dfrac{1}{\sqrt{3}}$, and tangent is positive in the 1st and 3rd quadrants:

$\theta = 30^\circ$ or $\theta = 180^\circ + 30^\circ = 210^\circ$

Option $60^\circ$ or $240^\circ$ solves $\tan\theta = \sqrt{3}$, which is upside down. Option $30^\circ$ or $150^\circ$ uses the quadrants where **sine** is positive. Option $30^\circ$ or $330^\circ$ uses the quadrants where cosine is positive.
""", text(solve(lambda d: 3 * sin(d) - 3**0.5 * cos(d))), [text(solve(lambda d: tan(d) - tan(60))), text(solve(lambda d: sin(d) - 0.5)), text(solve(lambda d: cos(d) - cos(30)))])

q("hard", r"Solve $1 - \sin 2\theta = 0$ for $0^\circ \le \theta \le 360^\circ$.",
  r"$45^\circ$ or $225^\circ$", [r"$90^\circ$ or $270^\circ$", r"$45^\circ$ or $135^\circ$", r"$135^\circ$ or $315^\circ$"], "B", r"""
$\sin 2\theta = 1$

$2\theta$ goes from $0^\circ$ to $720^\circ$, and the sine is $1$ at $90^\circ$ and at $90^\circ + 360^\circ = 450^\circ$:

$2\theta = 90^\circ$ or $450^\circ$

$\theta = 45^\circ$ or $225^\circ$

Option $90^\circ$ or $270^\circ$ gives $\sin 2\theta = 0$. Option $45^\circ$ or $135^\circ$ is wrong because $\sin 270^\circ = -1$. Option $135^\circ$ or $315^\circ$ solves $\sin 2\theta = -1$.
""", text(solve(lambda d: 1 - sin(2 * d))), [r"$90^\circ$ or $270^\circ$", r"$45^\circ$ or $135^\circ$", text(solve(lambda d: 1 + sin(2 * d)))])

low = min(4 + 3 * cos(2 * d) for d in RING)
q("hard", r"Find the smallest positive value of $\theta$ for which $4 + 3\cos 2\theta$ has its **least** value.",
  r"$90^\circ$", [r"$180^\circ$", r"$45^\circ$", r"$270^\circ$"], "C", r"""
The least value comes when $\cos 2\theta = -1$. The smallest positive angle whose cosine is $-1$ is $180^\circ$:

$2\theta = 180^\circ$

$\theta = 90^\circ$

(The least value is $4 - 3 = 1$.)

Option $180^\circ$ is the value of $2\theta$. Option $45^\circ$ makes $\cos 2\theta = 0$. Option $270^\circ$ also gives the least value, but it is not the smallest angle.
""", next(d for d in RING if d and 4 + 3 * cos(2 * d) == low), [180, solve(lambda d: cos(2 * d))[0], [d for d in RING if 4 + 3 * cos(2 * d) == low][1]])

q("hard", r"If $\tan\theta = -\frac{5}{12}$ and $270^\circ < \theta < 360^\circ$, find the value of $\sin\theta + \cos\theta$.",
  r"$\frac{7}{13}$", [r"$\frac{17}{13}$", r"$-\frac{7}{13}$", r"$-\frac{17}{13}$"], "D", r"""
In a right-angled triangle with shorter sides $5$ and $12$, the hypotenuse is $\sqrt{25 + 144} = 13$.

In the 4th quadrant, sine is negative and cosine is positive:

$\sin\theta = -\dfrac{5}{13}$ and $\cos\theta = \dfrac{12}{13}$

$\sin\theta + \cos\theta = \dfrac{12 - 5}{13} = \dfrac{7}{13}$

Option $\frac{17}{13}$ takes both ratios as positive. Option $-\frac{7}{13}$ is for the 2nd quadrant. Option $-\frac{17}{13}$ takes both as negative.
""", F(-5, 13) + F(12, 13), [F(17, 13), F(-7, 13), F(-17, 13)])
t = 360 - math.degrees(math.atan(5 / 12)); assert abs(sin(t) + cos(t) - 7 / 13) < 1e-8

meet = [d for d in range(1, 361) if abs(math.sin(math.radians(d)) - math.cos(math.radians(d / 2))) < 1e-9]
q("hard", r"The graphs of $y = \sin\theta$ and $y = \cos\frac{1}{2}\theta$ are drawn for $0^\circ \le \theta \le 360^\circ$. Find the smallest value of $\theta$ at which they meet.",
  r"$60^\circ$", [r"$90^\circ$", r"$30^\circ$", r"$45^\circ$"], "A", r"""
$\sin\theta = \cos(90^\circ - \theta)$, so the graphs first meet when

$90^\circ - \theta = \dfrac{1}{2}\theta$

$90^\circ = \dfrac{3}{2}\theta$

$\theta = 60^\circ$

**Check:** $\sin 60^\circ = \dfrac{\sqrt{3}}{2}$ and $\cos 30^\circ = \dfrac{\sqrt{3}}{2}$ ✓

Option $90^\circ$ gives $\sin 90^\circ = 1$ but $\cos 45^\circ = 0.71$. Option $30^\circ$ is the value of $\frac{1}{2}\theta$. Option $45^\circ$ is where $\sin\theta$ meets $\cos\theta$, not $\cos\frac{1}{2}\theta$.
""", meet[0], [90, F(meet[0], 2), solve(lambda d: sin(d) - cos(d))[0]])

q("hard", r"Find the **greatest** value of $\dfrac{8}{3 + \cos\theta}$.",
  "$4$", ["$2$", r"$\frac{8}{3}$", "$8$"], "B", r"""
A fraction is greatest when its denominator is **least**. The least value of $3 + \cos\theta$ is $3 - 1 = 2$:

$\dfrac{8}{2} = 4$

This happens at $\theta = 180^\circ$.

Option $2$ uses the greatest denominator, $3 + 1 = 4$, which gives the least value. Option $\frac{8}{3}$ uses $\cos\theta = 0$. Option $8$ would need a denominator of $1$, but $\cos\theta$ is never $-2$.
""", max(8 / (3 + cos(d)) for d in RING), [min(8 / (3 + cos(d)) for d in RING), F(8, 3), 8])

paper.write(sys.argv[1])
