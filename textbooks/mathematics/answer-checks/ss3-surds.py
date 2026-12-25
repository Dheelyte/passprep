r"""SS3 Surds questions (New General Mathematics SS3, Chapter 1).

Original questions that follow the chapter: simplifying, the four operations, brackets,
conjugates, trigonometric ratios of 30, 45 and 60 degrees, and Pythagoras' theorem.
None copy the book's examples or exercises.

Checks: see mcq.py. Every surd is compared as a decimal to 9 figures.
Usage: python3 ss3-surds.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import sqrt as r
from fractions import Fraction as F
from mcq import Paper

paper = Paper("Mathematics", "Number and Numeration")
def q(diff, *rest, **kw): paper.q(diff, "Surds", *rest, **kw)

# ======================= EASY =======================
q("easy", r"Simplify $\sqrt{108}$.",
  r"$6\sqrt{3}$", [r"$36\sqrt{3}$", r"$3\sqrt{6}$", "$54$"], "A", r"""
Find the largest perfect square that divides $108$. It is $36$:

$\sqrt{108} = \sqrt{36 \times 3} = \sqrt{36} \times \sqrt{3} = 6\sqrt{3}$

Option $36\sqrt{3}$ forgets to take the square root of $36$. Option $3\sqrt{6}$ has the $3$ and the $6$ the wrong way round; it is $\sqrt{54}$. Option $54$ takes half of $108$ instead of its square root.
""", r(108), [36 * r(3), 3 * r(6), 108 / 2])

q("easy", r"Express $4\sqrt{3}$ as the square root of a single number.",
  r"$\sqrt{48}$", [r"$\sqrt{12}$", r"$\sqrt{144}$", r"$\sqrt{7}$"], "B", r"""
$4 = \sqrt{16}$, so

$4\sqrt{3} = \sqrt{16} \times \sqrt{3} = \sqrt{48}$

Option $\sqrt{12}$ puts the $4$ under the root without squaring it. Option $\sqrt{144}$ squares the $3$ as well: $(4 \times 3)^2$. Option $\sqrt{7}$ adds the numbers.
""", 4 * r(3), [r(4 * 3), r((4 * 3) ** 2), r(4 + 3)])

opts = [r(12), F(22, 7), r(81), F("0.35")]
assert [abs(x * n - round(x * n)) < 1e-9 for x, n in zip(opts, (1, 7, 1, 100))] == [False, True, True, True]
q("easy", "Which of these numbers is **irrational**?",
  r"$\sqrt{12}$", [r"$\frac{22}{7}$", r"$\sqrt{81}$", "$0.35$"], "C", r"""
An irrational number can't be written as a fraction of two whole numbers.

$\sqrt{12} = 2\sqrt{3}$, and $12$ is not a perfect square, so its decimal goes on without repeating.

Option $\frac{22}{7}$ is already a fraction. It is only an approximation for $\pi$, which is irrational. Option $\sqrt{81}$ is $9$, a whole number. Option $0.35$ is $\frac{35}{100}$.
""", r(12), [F(22, 7), 9, F(35, 100)])

q("easy", r"Simplify $8\sqrt{6} - 3\sqrt{6}$.",
  r"$5\sqrt{6}$", ["$5$", r"$11\sqrt{6}$", r"$5\sqrt{12}$"], "D", r"""
These are **like surds**, because both have $\sqrt{6}$. Subtract the numbers in front:

$8\sqrt{6} - 3\sqrt{6} = (8 - 3)\sqrt{6} = 5\sqrt{6}$

It works like $8x - 3x = 5x$.

Option $5$ loses the surd. Option $11\sqrt{6}$ adds instead of subtracting. Option $5\sqrt{12}$ adds the numbers under the roots, which must stay as they are.
""", 8 * r(6) - 3 * r(6), [8 - 3, 11 * r(6), 5 * r(12)])

q("easy", r"Simplify $\sqrt{6} \times \sqrt{15}$.",
  r"$3\sqrt{10}$", [r"$\sqrt{21}$", r"$9\sqrt{10}$", "$90$"], "A", r"""
$\sqrt{6} \times \sqrt{15} = \sqrt{6 \times 15} = \sqrt{90}$

$\sqrt{90} = \sqrt{9 \times 10} = 3\sqrt{10}$

Option $\sqrt{21}$ adds $6$ and $15$ instead of multiplying. Option $9\sqrt{10}$ forgets to take the square root of $9$. Option $90$ leaves out the square root.
""", r(6) * r(15), [r(21), 9 * r(10), 90])

q("easy", r"Rationalise the denominator of $\dfrac{12}{\sqrt{6}}$.",
  r"$2\sqrt{6}$", [r"$12\sqrt{6}$", r"$\sqrt{2}$", r"$\frac{\sqrt{6}}{2}$"], "B", r"""
Multiply the top and the bottom by $\sqrt{6}$:

$\dfrac{12}{\sqrt{6}} \times \dfrac{\sqrt{6}}{\sqrt{6}} = \dfrac{12\sqrt{6}}{6} = 2\sqrt{6}$

Option $12\sqrt{6}$ multiplies only the top. Option $\sqrt{2}$ divides $12$ by $6$ under one root, but the $12$ is not under a root. Option $\frac{\sqrt{6}}{2}$ divides $6$ by $12$ instead of $12$ by $6$.
""", 12 / r(6), [12 * r(6), r(12 / 6), r(6) * 6 / 12])

q("easy", r"Evaluate $(5\sqrt{2})^2$.",
  "$50$", ["$10$", "$20$", "$100$"], "C", r"""
Square both parts:

$(5\sqrt{2})^2 = 5^2 \times (\sqrt{2})^2 = 25 \times 2 = 50$

Option $10$ squares only the $\sqrt{2}$: $5 \times 2$. Option $20$ doubles the $5$ instead of squaring it: $10 \times 2$. Option $100$ squares the $2$ as well: $25 \times 4$.
""", (5 * r(2)) ** 2, [5 * 2, 2 * 5 * 2, 25 * 4])

cos, tan = (lambda d: math.cos(math.radians(d))), (lambda d: math.tan(math.radians(d)))
q("easy", r"Without using tables, find the value of $\cos 30^\circ \times \tan 60^\circ$.",
  r"$\frac{3}{2}$", [r"$\frac{\sqrt{3}}{2}$", r"$\frac{1}{2}$", r"$\frac{3}{4}$"], "D", r"""
$\cos 30^\circ = \dfrac{\sqrt{3}}{2}$ and $\tan 60^\circ = \sqrt{3}$

$\dfrac{\sqrt{3}}{2} \times \sqrt{3} = \dfrac{3}{2}$

Option $\frac{\sqrt{3}}{2}$ uses $\cos 60^\circ = \frac{1}{2}$ instead of $\cos 30^\circ$. Option $\frac{1}{2}$ uses $\tan 30^\circ = \frac{1}{\sqrt{3}}$. Option $\frac{3}{4}$ squares $\cos 30^\circ$.
""", cos(30) * tan(60), [cos(60) * tan(60), cos(30) * tan(30), cos(30) ** 2])

# ======================= MEDIUM =======================
q("medium", r"Simplify $2\sqrt{45} + \sqrt{80} - \sqrt{125}$.",
  r"$5\sqrt{5}$", [r"$15\sqrt{5}$", r"$2\sqrt{5}$", r"$17\sqrt{5}$"], "A", r"""
Write each surd with $\sqrt{5}$:

- $2\sqrt{45} = 2 \times 3\sqrt{5} = 6\sqrt{5}$
- $\sqrt{80} = \sqrt{16 \times 5} = 4\sqrt{5}$
- $\sqrt{125} = \sqrt{25 \times 5} = 5\sqrt{5}$

$6\sqrt{5} + 4\sqrt{5} - 5\sqrt{5} = 5\sqrt{5}$

Option $15\sqrt{5}$ adds all three. Option $2\sqrt{5}$ forgets the $2$ in front of $\sqrt{45}$: $3 + 4 - 5$. Option $17\sqrt{5}$ uses $9$ instead of $\sqrt{9} = 3$ for the first surd: $18 + 4 - 5$.
""", 2 * r(45) + r(80) - r(125), [2 * r(45) + r(80) + r(125), r(45) + r(80) - r(125), (2 * 9 + 4 - 5) * r(5)])

q("medium", r"Evaluate $(\sqrt{7} + 2)(\sqrt{7} - 2)$.",
  "$3$", ["$11$", r"$3 + 4\sqrt{7}$", "$45$"], "B", r"""
The brackets are **conjugates**, so use the difference of two squares:

$(\sqrt{7})^2 - 2^2 = 7 - 4 = 3$

Option $11$ adds the squares. Option $3 + 4\sqrt{7}$ makes a sign mistake; the middle terms $+2\sqrt{7}$ and $-2\sqrt{7}$ add up to zero. Option $45$ uses $49$ for $(\sqrt{7})^2$.
""", (r(7) + 2) * (r(7) - 2), [7 + 4, 3 + 4 * r(7), 49 - 4])

q("medium", r"Expand and simplify $(3 + \sqrt{2})^2$.",
  r"$11 + 6\sqrt{2}$", ["$11$", r"$11 + 3\sqrt{2}$", r"$13 + 6\sqrt{2}$"], "C", r"""
$(3 + \sqrt{2})(3 + \sqrt{2}) = 9 + 3\sqrt{2} + 3\sqrt{2} + 2$

$= 11 + 6\sqrt{2}$

Option $11$ squares each term and forgets the two middle terms. Option $11 + 3\sqrt{2}$ has only one of the middle terms. Option $13 + 6\sqrt{2}$ uses $4$ for $(\sqrt{2})^2$.
""", (3 + r(2)) ** 2, [9 + 2, 11 + 3 * r(2), 9 + 4 + 6 * r(2)])

q("medium", r"Rationalise the denominator of $\dfrac{8}{\sqrt{5} - 1}$.",
  r"$2\sqrt{5} + 2$", [r"$2\sqrt{5} - 2$", r"$8\sqrt{5} + 8$", r"$\frac{4\sqrt{5} + 4}{3}$"], "D", r"""
Multiply the top and the bottom by the conjugate, $\sqrt{5} + 1$:

$\dfrac{8(\sqrt{5} + 1)}{(\sqrt{5} - 1)(\sqrt{5} + 1)} = \dfrac{8(\sqrt{5} + 1)}{5 - 1} = 2(\sqrt{5} + 1) = 2\sqrt{5} + 2$

Option $2\sqrt{5} - 2$ doesn't change the sign on the top. Option $8\sqrt{5} + 8$ forgets to divide by $4$. Option $\frac{4\sqrt{5} + 4}{3}$ uses $5 + 1 = 6$ for the denominator.
""", 8 / (r(5) - 1), [2 * r(5) - 2, 8 * (r(5) + 1), 8 * (r(5) + 1) / 6])

q("medium", r"Given that $\sqrt{5} = 2.236$, evaluate $\dfrac{30}{\sqrt{5}}$ correct to $2$ decimal places.",
  "$13.42$", ["$67.08$", "$6$", "$150$"], "A", r"""
Rationalise first, so that there is no long division:

$\dfrac{30}{\sqrt{5}} = \dfrac{30\sqrt{5}}{5} = 6\sqrt{5}$

$6 \times 2.236 = 13.416 = 13.42$ to $2$ decimal places

Option $67.08$ is $30\sqrt{5}$, which forgets to divide by $5$. Option $6$ is $30 \div 5$, which loses the surd. Option $150$ multiplies $30$ by $5$.
""", 30 / r(5), [30 * 2.236, 6, 150], rounded=True)

q("medium", r"Simplify $\dfrac{\sqrt{48} \times \sqrt{10}}{\sqrt{15}}$.",
  r"$4\sqrt{2}$", [r"$\sqrt{43}$", r"$16\sqrt{2}$", "$32$"], "B", r"""
Put everything under one root:

$\sqrt{\dfrac{48 \times 10}{15}} = \sqrt{32} = \sqrt{16 \times 2} = 4\sqrt{2}$

Option $\sqrt{43}$ adds and subtracts the numbers, $48 + 10 - 15$, instead of multiplying and dividing. Option $16\sqrt{2}$ forgets to take the square root of $16$. Option $32$ leaves out the square root.
""", r(48) * r(10) / r(15), [r(48 + 10 - 15), 16 * r(2), 32])

q("medium", r"Solve the equation $x\sqrt{3} = \sqrt{75} - \sqrt{12}$.",
  "$3$", [r"$\sqrt{21}$", "$21$", "$7$"], "C", r"""
$\sqrt{75} = 5\sqrt{3}$ and $\sqrt{12} = 2\sqrt{3}$

$x\sqrt{3} = 5\sqrt{3} - 2\sqrt{3} = 3\sqrt{3}$, so $x = 3$

Option $\sqrt{21}$ subtracts under one root, $\sqrt{75 - 12} = \sqrt{63}$, which is not allowed. Option $21$ does the same and also loses the root. Option $7$ adds $5$ and $2$.
""", (r(75) - r(12)) / r(3), [r(63) / r(3), 63 / 3, 5 + 2])

q("medium", r"The area of a square is $75$ cm². Find the **perimeter** of the square, in surd form.",
  r"$20\sqrt{3}$ cm", [r"$5\sqrt{3}$ cm", r"$10\sqrt{3}$ cm", r"$100\sqrt{3}$ cm"], "D", r"""
Side of the square: $\sqrt{75} = \sqrt{25 \times 3} = 5\sqrt{3}$ cm

Perimeter: $4 \times 5\sqrt{3} = 20\sqrt{3}$ cm

Option $5\sqrt{3}$ cm is the length of one side. Option $10\sqrt{3}$ cm adds only two sides. Option $100\sqrt{3}$ cm takes $\sqrt{75}$ as $25\sqrt{3}$; it forgets to take the square root of $25$.
""", r(75) + r(75) + r(75) + r(75), [r(75), 2 * r(75), 4 * 25 * r(3)])

q("medium", "Each side of an equilateral triangle is $10$ cm long. Find the height of the triangle, in surd form.",
  r"$5\sqrt{3}$ cm", ["$5$ cm", r"$10\sqrt{3}$ cm", r"$5\sqrt{5}$ cm"], "A", r"""
The height cuts the base into two parts of $5$ cm, and it makes a right-angled triangle with hypotenuse $10$ cm:

$h^2 = 10^2 - 5^2 = 75$

$h = \sqrt{75} = 5\sqrt{3}$ cm

Option $5$ cm is half of the base. Option $10\sqrt{3}$ cm uses $\tan 60^\circ$ with the whole base instead of half of it. Option $5\sqrt{5}$ cm adds the squares, $\sqrt{125}$.
""", r(75), [5, 10 * tan(60), r(125)])

q("medium", r"Simplify $\dfrac{\sqrt{5} + \sqrt{3}}{\sqrt{5} - \sqrt{3}}$.",
  r"$4 + \sqrt{15}$", ["$4$", r"$8 + 2\sqrt{15}$", r"$4 - \sqrt{15}$"], "B", r"""
Multiply the top and the bottom by the conjugate of the denominator, $\sqrt{5} + \sqrt{3}$:

$\dfrac{(\sqrt{5} + \sqrt{3})^2}{5 - 3} = \dfrac{5 + 2\sqrt{15} + 3}{2} = \dfrac{8 + 2\sqrt{15}}{2} = 4 + \sqrt{15}$

Option $4$ forgets the middle terms when squaring: $\frac{5 + 3}{2}$. Option $8 + 2\sqrt{15}$ forgets to divide by $2$. Option $4 - \sqrt{15}$ is the fraction upside down.
""", (r(5) + r(3)) / (r(5) - r(3)), [4, 8 + 2 * r(15), (r(5) - r(3)) / (r(5) + r(3))])

q("medium", r"Expand and simplify $3\sqrt{2}(\sqrt{8} - \sqrt{3})$.",
  r"$12 - 3\sqrt{6}$", [r"$3\sqrt{10}$", r"$12 - \sqrt{6}$", r"$48 - 3\sqrt{6}$"], "C", r"""
Multiply each term in the bracket:

- $3\sqrt{2} \times \sqrt{8} = 3\sqrt{16} = 3 \times 4 = 12$
- $3\sqrt{2} \times \sqrt{3} = 3\sqrt{6}$

Answer: $12 - 3\sqrt{6}$

Option $3\sqrt{10}$ subtracts under one root, $\sqrt{8 - 3}$, which is not allowed. Option $12 - \sqrt{6}$ multiplies only the first term by $3$. Option $48 - 3\sqrt{6}$ uses $16$ instead of $\sqrt{16}$.
""", 3 * r(2) * (r(8) - r(3)), [3 * r(2) * r(5), 12 - r(6), 48 - 3 * r(6)])

# ======================= HARD =======================
q("hard", r"Simplify $\dfrac{1}{\sqrt{3} - \sqrt{2}} - \dfrac{1}{\sqrt{3} + \sqrt{2}}$.",
  r"$2\sqrt{2}$", [r"$2\sqrt{3}$", "$0$", r"$-2\sqrt{2}$"], "D", r"""
The common denominator is $(\sqrt{3} - \sqrt{2})(\sqrt{3} + \sqrt{2}) = 3 - 2 = 1$:

$\dfrac{(\sqrt{3} + \sqrt{2}) - (\sqrt{3} - \sqrt{2})}{1} = \sqrt{3} + \sqrt{2} - \sqrt{3} + \sqrt{2} = 2\sqrt{2}$

Option $2\sqrt{3}$ adds the two fractions. Option $0$ forgets to change the sign of $-\sqrt{2}$ when the second bracket is opened. Option $-2\sqrt{2}$ subtracts in the wrong order.
""", 1 / (r(3) - r(2)) - 1 / (r(3) + r(2)), [1 / (r(3) - r(2)) + 1 / (r(3) + r(2)), 0, 1 / (r(3) + r(2)) - 1 / (r(3) - r(2))])

q("hard", r"Express $\dfrac{5 + \sqrt{3}}{2 - \sqrt{3}}$ in the form $p + q\sqrt{3}$, where $p$ and $q$ are whole numbers.",
  r"$13 + 7\sqrt{3}$", [r"$7 - 3\sqrt{3}$", r"$\frac{13 + 7\sqrt{3}}{7}$", "$13$"], "A", r"""
Multiply the top and the bottom by $2 + \sqrt{3}$:

- top: $(5 + \sqrt{3})(2 + \sqrt{3}) = 10 + 5\sqrt{3} + 2\sqrt{3} + 3 = 13 + 7\sqrt{3}$
- bottom: $(2 - \sqrt{3})(2 + \sqrt{3}) = 4 - 3 = 1$

Answer: $13 + 7\sqrt{3}$

Option $7 - 3\sqrt{3}$ multiplies the top by $2 - \sqrt{3}$ instead of the conjugate. Option $\frac{13 + 7\sqrt{3}}{7}$ uses $4 + 3$ for the denominator. Option $13$ leaves out the two middle terms of the top.
""", (5 + r(3)) / (2 - r(3)), [(5 + r(3)) * (2 - r(3)), (5 + r(3)) * (2 + r(3)) / 7, 10 + 3])

q("hard", r"Solve the equation $\sqrt{x + 7} = \sqrt{x} + 1$.",
  "$9$", ["$3$", "$6$", "$36$"], "B", r"""
Square both sides:

$x + 7 = x + 2\sqrt{x} + 1$

$6 = 2\sqrt{x}$

$\sqrt{x} = 3$, so $x = 9$

**Check:** $\sqrt{16} = 4$ and $\sqrt{9} + 1 = 4$ ✓

Option $3$ is the value of $\sqrt{x}$. Option $6$ is the value of $2\sqrt{x}$. Option $36$ forgets the $2$ in $2\sqrt{x}$, and so uses $\sqrt{x} = 6$.
""", next(x for x in range(100) if abs(r(x + 7) - r(x) - 1) < 1e-9), [3, 6, 36])

h = 12 / (1 / tan(30) - 1 / tan(45))
q("hard", r"From a point on level ground, the angle of elevation of the top of a mast is $45^\circ$. From a point $12$ m further away in the same direction, it is $30^\circ$. Find the height of the mast, in surd form.",
  r"$(6\sqrt{3} + 6)$ m", [r"$(12\sqrt{3} + 12)$ m", r"$(6\sqrt{3} - 6)$ m", r"$(3\sqrt{3} + 3)$ m"], "C", r"""
Let the height be $h$ m.

- $\tan 45^\circ = 1$, so the first point is $h$ m from the foot of the mast.
- $\tan 30^\circ = \dfrac{1}{\sqrt{3}}$, so the second point is $h\sqrt{3}$ m from it.

$h\sqrt{3} - h = 12$

$h = \dfrac{12}{\sqrt{3} - 1} = \dfrac{12(\sqrt{3} + 1)}{3 - 1} = 6(\sqrt{3} + 1) = 6\sqrt{3} + 6$

Option $(12\sqrt{3} + 12)$ m forgets to divide by $2$. Option $(6\sqrt{3} - 6)$ m doesn't change the sign on the top when rationalising. Option $(3\sqrt{3} + 3)$ m uses $3 + 1 = 4$ for the denominator.
""", h, [12 * (r(3) + 1), 6 * (r(3) - 1), 12 * (r(3) + 1) / 4])

x = 2 + r(3)
q("hard", r"If $x = 2 + \sqrt{3}$, find the value of $x^2 + \dfrac{1}{x^2}$.",
  "$14$", ["$16$", "$4$", r"$14 + 8\sqrt{3}$"], "D", r"""
$\dfrac{1}{x} = \dfrac{2 - \sqrt{3}}{(2 + \sqrt{3})(2 - \sqrt{3})} = \dfrac{2 - \sqrt{3}}{4 - 3} = 2 - \sqrt{3}$

- $x^2 = 4 + 4\sqrt{3} + 3 = 7 + 4\sqrt{3}$
- $\dfrac{1}{x^2} = (2 - \sqrt{3})^2 = 7 - 4\sqrt{3}$

$x^2 + \dfrac{1}{x^2} = 14$

Option $16$ is $\left(x + \frac{1}{x}\right)^2$, which has an extra $2$. Option $4$ is the value of $x + \frac{1}{x}$. Option $14 + 8\sqrt{3}$ takes $\frac{1}{x^2}$ as equal to $x^2$.
""", x**2 + 1 / x**2, [(x + 1 / x) ** 2, x + 1 / x, 2 * x**2])

q("hard", r"A rectangle has an area of $6$ cm² and a width of $(3 - \sqrt{3})$ cm. Find its length.",
  r"$(3 + \sqrt{3})$ cm", [r"$\frac{3 + \sqrt{3}}{2}$ cm", r"$(3 - \sqrt{3})$ cm", r"$(18 + 6\sqrt{3})$ cm"], "A", r"""
Length $= \dfrac{\text{area}}{\text{width}} = \dfrac{6}{3 - \sqrt{3}}$

Multiply the top and the bottom by $3 + \sqrt{3}$:

$\dfrac{6(3 + \sqrt{3})}{9 - 3} = \dfrac{6(3 + \sqrt{3})}{6} = 3 + \sqrt{3}$

Option $\frac{3 + \sqrt{3}}{2}$ cm uses $9 + 3 = 12$ for the denominator. Option $(3 - \sqrt{3})$ cm is the width. Option $(18 + 6\sqrt{3})$ cm forgets to divide by $6$.
""", 6 / (3 - r(3)), [6 * (3 + r(3)) / 12, 3 - r(3), 6 * (3 + r(3))])

q("hard", "A box is $4$ m long, $6$ m wide and $10$ m high inside. Find the length of the longest straight pole that fits into the box.",
  r"$2\sqrt{38}$ m", [r"$2\sqrt{29}$ m", r"$2\sqrt{13}$ m", "$20$ m"], "B", r"""
The longest pole goes from one corner of the floor to the opposite corner of the roof.

- Diagonal of the floor: $d^2 = 4^2 + 6^2 = 52$
- Pole: $p^2 = d^2 + 10^2 = 52 + 100 = 152$

$p = \sqrt{152} = \sqrt{4 \times 38} = 2\sqrt{38}$ m

Option $2\sqrt{29}$ m is the diagonal of the wall that is $4$ m long, $\sqrt{16 + 100}$. Option $2\sqrt{13}$ m is only the diagonal of the floor. Option $20$ m adds the three lengths.
""", r(4**2 + 6**2 + 10**2), [r(16 + 100), r(52), 4 + 6 + 10])

paper.write(sys.argv[1])
