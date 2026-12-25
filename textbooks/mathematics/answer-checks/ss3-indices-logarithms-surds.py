r"""SS3 Indices, logarithms, surds (revision) questions (New General Mathematics SS3, Chapter 14).

Original questions that follow the chapter: mixed exam-style questions on the laws of indices, equations with indices,
standard form, the laws of logarithms and surds.
None copy the book's examples or exercises, and none repeat earlier questions.

Checks: see mcq.py.
Usage: python3 ss3-indices-logarithms-surds.py <out.csv>
"""
import math, os, sys
sys.dont_write_bytecode = True  # keep answer-checks/ free of __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from math import sqrt, log10
from mcq import Paper, Roots, formula, LETTERS as L

paper = Paper("Mathematics", "Number and Numeration")
q = paper.q
IN, LO, SU = "Indices", "Logarithms", "Surds"
def log(b, x): return math.log(x) / math.log(b)
def xis(v): return formula("x", lambda _: F(v))

# ======================= EASY =======================
q("easy", IN, r"Evaluate $3^{-2} \times 3^5$.",
  "$27$", ["$2\\,187$", r"$\frac{1}{27}$", "$729$"], "A", r"""
Add the powers:

$3^{-2 + 5} = 3^3 = 27$

Option $2\,187$ adds $2$ and $5$ and loses the minus sign: $3^7$. Option $\frac{1}{27}$ gets $-3$ for the power. Option $729$ multiplies the two $3$s as well: $9^3$.
""", F(1, 9) * 243, [3**7, F(1, 27), 9**3])

q("easy", IN, r"Evaluate $16^{\frac{3}{4}}$.",
  "$8$", ["$12$", "$64$", "$2$"], "B", r"""
The bottom of the power is the root, and the top is the power:

$16^{\frac{3}{4}} = \left(\sqrt[4]{16}\right)^3 = 2^3 = 8$

Option $12$ multiplies $16$ by $\frac{3}{4}$. Option $64$ uses the square root instead of the fourth root: $4^3$. Option $2$ is only the fourth root.
""", next(n for n in range(1, 100) if n**4 == 16**3), [12, 4**3, 2])

q("easy", SU, r"Simplify $\sqrt{98} + \sqrt{8}$.",
  r"$9\sqrt{2}$", [r"$\sqrt{106}$", r"$5\sqrt{2}$", r"$14\sqrt{2}$"], "C", r"""
$\sqrt{98} = \sqrt{49 \times 2} = 7\sqrt{2}$ and $\sqrt{8} = \sqrt{4 \times 2} = 2\sqrt{2}$

$7\sqrt{2} + 2\sqrt{2} = 9\sqrt{2}$

Option $\sqrt{106}$ adds the numbers under the root signs. Option $5\sqrt{2}$ subtracts. Option $14\sqrt{2}$ multiplies $7$ by $2$.
""", sqrt(98) + sqrt(8), [sqrt(106), 5 * sqrt(2), 14 * sqrt(2)])

q("easy", LO, r"Evaluate $\log_4 2 + \log_4 32$.",
  "$3$", ["$34$", "$64$", "$16$"], "D", r"""
Adding logarithms means multiplying the numbers:

$\log_4 (2 \times 32) = \log_4 64 = 3$, because $4^3 = 64$

Option $34$ adds the numbers. Option $64$ stops at $2 \times 32$. Option $16$ divides $64$ by $4$ instead of finding the power of $4$.
""", round(log(4, 2) + log(4, 32), 9), [2 + 32, 64, F(64, 4)])

a, b = L["a"], L["b"]
q("easy", IN, "Simplify $(3a^2b)^3$.",
  "$27a^6b^3$", ["$9a^6b^3$", "$27a^5b^3$", "$3a^6b^3$"], "A", r"""
Raise **every** part inside the bracket to the power $3$:

$3^3 \times (a^2)^3 \times b^3 = 27a^6b^3$

Option $9a^6b^3$ works out $3 \times 3$ instead of $3^3$. Option $27a^5b^3$ adds the powers $2$ and $3$ instead of multiplying them. Option $3a^6b^3$ doesn't cube the $3$.
""", (3 * a * a * b) * (3 * a * a * b) * (3 * a * a * b), [9 * a**6 * b**3, 27 * a**5 * b**3, 3 * a**6 * b**3])

q("easy", LO, r"If $\log_{10} x = -2$, find $x$.",
  "$0.01$", ["$-20$", "$-100$", "$100$"], "B", r"""
$\log_{10} x = -2$ means $x = 10^{-2}$:

$x = \dfrac{1}{10^2} = \dfrac{1}{100} = 0.01$

Option $-20$ multiplies $10$ by $-2$. Option $-100$ takes $10^{-2}$ as $-10^2$. Option $100$ loses the minus sign.
""", next(F(1, n) for n in range(1, 1000) if abs(log10(1 / n) + 2) < 1e-9), [-20, -100, 100])

q("easy", IN, r"Solve $2^x = \dfrac{1}{8}$.",
  "$x = -3$", ["$x = 3$", r"$x = \frac{1}{3}$", r"$x = \frac{1}{16}$"], "C", r"""
$\dfrac{1}{8} = \dfrac{1}{2^3} = 2^{-3}$

$2^x = 2^{-3}$, so $x = -3$

Option $x = 3$ gives $8$. Option $x = \frac{1}{3}$ gives the cube root of $2$. Option $x = \frac{1}{16}$ divides $\frac{1}{8}$ by $2$.
""", next(xis(x) for x in range(-9, 10) if F(2) ** x == F(1, 8)), [xis(3), xis(F(1, 3)), xis(F(1, 16))])

q("easy", SU, r"Express $\dfrac{10}{\sqrt{5}}$ with a rational denominator.",
  r"$2\sqrt{5}$", ["$2$", r"$\sqrt{2}$", r"$10\sqrt{5}$"], "D", r"""
Multiply the top and the bottom by $\sqrt{5}$:

$\dfrac{10}{\sqrt{5}} \times \dfrac{\sqrt{5}}{\sqrt{5}} = \dfrac{10\sqrt{5}}{5} = 2\sqrt{5}$

Option $2$ divides $10$ by $5$ and ignores the root sign. Option $\sqrt{2}$ puts the $10$ under the root sign as well. Option $10\sqrt{5}$ forgets to divide by $5$.
""", 10 / sqrt(5), [2, sqrt(2), 10 * sqrt(5)])

# ======================= MEDIUM =======================
q("medium", IN, r"Evaluate $6 \times \left(\dfrac{9}{16}\right)^{-\frac{1}{2}}$.",
  "$8$", [r"$\frac{9}{2}$", r"$-\frac{9}{2}$", r"$\frac{32}{3}$"], "A", r"""
The minus sign turns the fraction upside down, and the power $\dfrac{1}{2}$ means the square root:

$\left(\dfrac{9}{16}\right)^{-\frac{1}{2}} = \left(\dfrac{16}{9}\right)^{\frac{1}{2}} = \dfrac{4}{3}$

$6 \times \dfrac{4}{3} = 8$

Option $\frac{9}{2}$ ignores the minus sign: $6 \times \frac{3}{4}$. Option $-\frac{9}{2}$ makes the **answer** negative instead. Option $\frac{32}{3}$ forgets the square root: $6 \times \frac{16}{9}$.
""", next(6 / r for r in (F(n, 12) for n in range(1, 60)) if r * r == F(9, 16)), [F(9, 2), F(-9, 2), 6 * F(16, 9)])

q("medium", IN, "Solve $4^{x+1} = 8^{x-1}$.",
  "$x = 5$", ["$x = 2$", "$x = 3$", "$x = -5$"], "B", r"""
Write both sides as powers of $2$:

$2^{2(x+1)} = 2^{3(x-1)}$

$2x + 2 = 3x - 3$

$x = 5$

**Check:** $4^6 = 4\,096$ and $8^4 = 4\,096$ ✓

Option $x = 2$ doesn't multiply the second term in either bracket: $2x + 1 = 3x - 1$. Option $x = 3$ makes this mistake only on the right: $2x + 2 = 3x - 1$. Option $x = -5$ has a sign mistake at the end.
""", next(xis(x) for x in range(-20, 21) if F(4) ** (x + 1) == F(8) ** (x - 1)), [xis(2), xis(3), xis(-5)])

l2, l3 = F("0.3010"), F("0.4771"); assert abs(l2 + 3 * l3 - 1 - F(log10(5.4))) < F(1, 5000)
q("medium", LO, r"Given that $\log 2 = 0.3010$ and $\log 3 = 0.4771$, find $\log 5.4$.",
  "$0.7323$", ["$1.7323$", "$0.2552$", "$1.3343$"], "C", r"""
$5.4 = \dfrac{54}{10} = \dfrac{2 \times 3^3}{10}$, so

$\log 5.4 = \log 2 + 3\log 3 - \log 10 = 0.3010 + 1.4313 - 1 = 0.7323$

Option $1.7323$ is $\log 54$; it forgets to divide by $10$. Option $0.2552$ is $\log 1.8$; it uses $3^2$ instead of $3^3$. Option $1.3343$ multiplies $\log 2$ by $3$ as well.
""", l2 + l3 + l3 + l3 - 1, [l2 + 3 * l3, l2 + 2 * l3 - 1, 3 * (l2 + l3) - 1])

r3 = sqrt(3)
q("medium", SU, r"Expand and simplify $(2\sqrt{3} - 1)(\sqrt{3} + 4)$.",
  r"$2 + 7\sqrt{3}$", [r"$2 + 9\sqrt{3}$", r"$10 + 7\sqrt{3}$", r"$9\sqrt{3}$"], "D", r"""
$2\sqrt{3} \times \sqrt{3} + 4 \times 2\sqrt{3} - \sqrt{3} - 4$

$= 6 + 8\sqrt{3} - \sqrt{3} - 4$

$= 2 + 7\sqrt{3}$

Option $2 + 9\sqrt{3}$ adds $\sqrt{3}$ instead of subtracting it. Option $10 + 7\sqrt{3}$ adds $4$ instead of subtracting it. Option $9\sqrt{3}$ adds $2$ and $7\sqrt{3}$, which are not like terms.
""", (2 * r3 - 1) * (r3 + 4), [2 + 9 * r3, 10 + 7 * r3, 9 * r3])

x = L["x"]
q("medium", IN, r"Simplify $\dfrac{x^{\frac{3}{2}} \times x^{\frac{1}{2}}}{x^{-1}}$.",
  "$x^3$", ["$x$", r"$x^{\frac{7}{4}}$", "$x^2$"], "A", r"""
Top: $x^{\frac{3}{2} + \frac{1}{2}} = x^2$

Dividing means subtracting the powers: $x^{2 - (-1)} = x^3$

Option $x$ works out $2 - 1$ and loses a minus sign. Option $x^{\frac{7}{4}}$ multiplies the powers on the top: $\frac{3}{4} + 1$. Option $x^2$ ignores the bottom.
""", round((float(x) ** 1.5) * (float(x) ** 0.5) * float(x), 6), [x, float(x) ** 1.75, x * x])

q("medium", IN, r"If $x^{\frac{2}{3}} = 16$ and $x$ is positive, find $x$.",
  "$64$", [r"$\frac{32}{3}$", "$24$", "$4$"], "B", r"""
Raise both sides to the power $\dfrac{3}{2}$:

$x = 16^{\frac{3}{2}} = \left(\sqrt{16}\right)^3 = 4^3 = 64$

**Check:** $64^{\frac{2}{3}} = 4^2 = 16$ ✓

Option $\frac{32}{3}$ multiplies $16$ by $\frac{2}{3}$. Option $24$ multiplies $16$ by $\frac{3}{2}$. Option $4$ is only the square root of $16$.
""", next(n for n in range(1, 500) if n**2 == 16**3), [F(32, 3), 24, 4])

q("medium", LO, r"Solve $\log_2 x + \log_2 (x - 2) = 3$.",
  "$x = 4$", ["$x = 5$", "$x = -2$", "$x = 8$"], "C", r"""
Adding logarithms means multiplying the numbers:

$\log_2 x(x - 2) = 3$, so $x(x - 2) = 2^3 = 8$

$x^2 - 2x - 8 = 0$

$(x - 4)(x + 2) = 0$, so $x = 4$ or $x = -2$

A negative number has no logarithm, so $x = 4$.

Option $x = 5$ adds the numbers instead of multiplying: $x + x - 2 = 8$. Option $x = -2$ is the root that must be rejected. Option $x = 8$ is the value of $x(x - 2)$.
""", next(xis(n) for n in range(3, 100) if abs(log(2, n) + log(2, n - 2) - 3) < 1e-9), [xis(5), xis(-2), xis(8)])

r5 = sqrt(5)
q("medium", SU, r"Express $\dfrac{4}{3 - \sqrt{5}}$ with a rational denominator.",
  r"$3 + \sqrt{5}$", [r"$3 - \sqrt{5}$", r"$12 + 4\sqrt{5}$", r"$\frac{6 + 2\sqrt{5}}{7}$"], "D", r"""
Multiply the top and the bottom by $3 + \sqrt{5}$:

$\dfrac{4(3 + \sqrt{5})}{(3 - \sqrt{5})(3 + \sqrt{5})} = \dfrac{4(3 + \sqrt{5})}{9 - 5} = 3 + \sqrt{5}$

Option $3 - \sqrt{5}$ doesn't change the sign on the top. Option $12 + 4\sqrt{5}$ forgets to divide by $4$. Option $\frac{6 + 2\sqrt{5}}{7}$ works out the bottom as $9 + 5 = 14$.
""", 4 / (3 - r5), [3 - r5, 12 + 4 * r5, 4 * (3 + r5) / 14])

q("medium", IN, r"Without using tables, evaluate $\sqrt{\dfrac{1.28 \times 10^{-3}}{2 \times 10^{1}}}$ in standard form.",
  r"$8 \times 10^{-3}$", [r"$3.2 \times 10^{-5}$", r"$8 \times 10^{-2}$", r"$6.4 \times 10^{-5}$"], "A", r"""
Divide first:

$\dfrac{1.28}{2} \times 10^{-3 - 1} = 0.64 \times 10^{-4}$

The power of $10$ is even, so take the square root of each part:

$\sqrt{0.64} \times \sqrt{10^{-4}} = 0.8 \times 10^{-2} = 8 \times 10^{-3}$

Option $3.2 \times 10^{-5}$ halves the number instead of finding its square root. Option $8 \times 10^{-2}$ writes $0.8$ as $8$ without changing the power. Option $6.4 \times 10^{-5}$ forgets the square root.
""", next(F(n, 10**5) for n in range(1, 10**4) if F(n, 10**5) ** 2 == F("0.00128") / 20), [F("0.000032"), F("0.08"), F("0.000064")])

q("medium", LO, r"Evaluate $2\log 5 + \log 12 - \log 3$. (All the logarithms are to base $10$.)",
  "$2$", ["$100$", "$19$", r"$\log 40$"], "B", r"""
$2\log 5 = \log 5^2 = \log 25$

$\log 25 + \log 12 - \log 3 = \log \dfrac{25 \times 12}{3} = \log 100 = 2$

Option $100$ forgets to take the logarithm. Option $19$ works with the numbers themselves: $10 + 12 - 3$. Option $\log 40$ takes $2\log 5$ as $\log 10$.
""", round(2 * log10(5) + log10(12) - log10(3), 9), [100, 19, log10(40)])

q("medium", SU, r"Simplify $\dfrac{\sqrt{50} \times \sqrt{6}}{\sqrt{3}}$.",
  "$10$", ["$100$", r"$\sqrt{53}$", r"$10\sqrt{3}$"], "C", r"""
Put everything under one root sign:

$\sqrt{\dfrac{50 \times 6}{3}} = \sqrt{100} = 10$

Option $100$ forgets the square root. Option $\sqrt{53}$ adds and subtracts the numbers: $50 + 6 - 3$. Option $10\sqrt{3}$ forgets to divide by $\sqrt{3}$: $\sqrt{300} = 10\sqrt{3}$.
""", round(sqrt(50) * sqrt(6) / sqrt(3), 9), [100, sqrt(53), 10 * sqrt(3)])

# ======================= HARD =======================
q("hard", IN, r"Solve $4^x - 2^{x+1} - 8 = 0$.",
  "$x = 2$", ["$x = 4$", "$x = 1$", "$x = -1$"], "D", r"""
Let $y = 2^x$. Then $4^x = (2^x)^2 = y^2$ and $2^{x+1} = 2 \times 2^x = 2y$:

$y^2 - 2y - 8 = 0$

$(y - 4)(y + 2) = 0$, so $y = 4$ or $y = -2$

$2^x$ can't be negative, so $2^x = 4$ and $x = 2$.

**Check:** $4^2 - 2^3 - 8 = 16 - 8 - 8 = 0$ ✓

Option $x = 4$ stops at the value of $2^x$. Option $x = 1$ factorises wrongly, as $(y + 4)(y - 2)$. Option $x = -1$ tries to use $y = -2$, but $2^{-1} = \frac{1}{2}$.
""", next(xis(n) for n in range(-9, 10) if F(4) ** n - F(2) ** (n + 1) - 8 == 0), [xis(4), xis(1), xis(-1)])

for f, ok in ((lambda a: 2 - 2 * a, 1), (lambda a: 2 - a, 0), (lambda a: 1 - 2 * a, 0), (lambda a: (1 - a) ** 2, 0)):
    assert (abs(f(log10(2)) - log10(25)) < 1e-12) == ok
q("hard", LO, r"If $\log_{10} 2 = a$, express $\log_{10} 25$ in terms of $a$.",
  "$2 - 2a$", ["$2 - a$", "$1 - 2a$", "$(1 - a)^2$"], "A", r"""
$5 = \dfrac{10}{2}$, so $\log_{10} 5 = \log_{10} 10 - \log_{10} 2 = 1 - a$

$\log_{10} 25 = \log_{10} 5^2 = 2(1 - a) = 2 - 2a$

Option $2 - a$ is $\log_{10} 50$. Option $1 - 2a$ is $\log_{10} 2.5$. Option $(1 - a)^2$ squares the logarithm instead of doubling it.
""", 2 * (1 - a), [2 - a, 1 - 2 * a, (1 - a) ** 2])

t = sqrt(5) + 2
q("hard", SU, r"If $x = \sqrt{5} + 2$, find the value of $x - \dfrac{1}{x}$.",
  "$4$", [r"$2\sqrt{5}$", "$18$", "$20$"], "B", r"""
$\dfrac{1}{x} = \dfrac{1}{\sqrt{5} + 2} \times \dfrac{\sqrt{5} - 2}{\sqrt{5} - 2} = \dfrac{\sqrt{5} - 2}{5 - 4} = \sqrt{5} - 2$

$x - \dfrac{1}{x} = \sqrt{5} + 2 - (\sqrt{5} - 2) = 4$

Option $2\sqrt{5}$ is $x + \frac{1}{x}$. Option $18$ is $x^2 + \frac{1}{x^2}$. Option $20$ is $\left(x + \frac{1}{x}\right)^2$.
""", round(t - 1 / t, 9), [2 * sqrt(5), round(t * t + 1 / t**2, 9), 20])

X, Y = L["x"], L["y"]
for k in (2.0, 7.0):  # 2^x = 3^y = 6^z = k
    xx, yy, zz = log(2, k), log(3, k), log(6, k); assert abs(xx * yy / (xx + yy) - zz) < 1e-12
    assert min(abs(xx + yy - zz), abs(xx * yy - zz), abs((xx + yy) / (xx * yy) - zz)) > .01
q("hard", IN, "If $2^x = 3^y = 6^z$, express $z$ in terms of $x$ and $y$.",
  r"$\frac{xy}{x + y}$", ["$x + y$", "$xy$", r"$\frac{x + y}{xy}$"], "C", r"""
Let each of them equal $k$. Then $2 = k^{\frac{1}{x}}$, $3 = k^{\frac{1}{y}}$ and $6 = k^{\frac{1}{z}}$.

$2 \times 3 = 6$, so $k^{\frac{1}{x}} \times k^{\frac{1}{y}} = k^{\frac{1}{z}}$

$\dfrac{1}{z} = \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{x + y}{xy}$

$z = \dfrac{xy}{x + y}$

Option $x + y$ adds the powers although the bases are different. Option $xy$ multiplies the powers. Option $\frac{x + y}{xy}$ is $\frac{1}{z}$, not $z$.
""", 1 / (1 / F(X) + 1 / F(Y)), [X + Y, X * Y, F(X + Y) / (X * Y)])

q("hard", LO, r"Solve $\log_3 (2x + 1) - \log_3 (x - 1) = 1$.",
  "$x = 4$", ["$x = 1$", "$x = -2$", "$x = 2$"], "D", r"""
Subtracting logarithms means dividing the numbers:

$\log_3 \dfrac{2x + 1}{x - 1} = 1$, so $\dfrac{2x + 1}{x - 1} = 3^1 = 3$

$2x + 1 = 3x - 3$

$x = 4$

**Check:** $\log_3 9 - \log_3 3 = 2 - 1 = 1$ ✓

Option $x = 1$ subtracts the numbers instead of dividing: $2x + 1 - (x - 1) = 3$. Option $x = -2$ makes the fraction equal to $1$ instead of $3$. Option $x = 2$ doesn't multiply the $-1$ by $3$: $2x + 1 = 3x - 1$.
""", next(xis(n) for n in range(2, 100) if abs(log(3, 2 * n + 1) - log(3, n - 1) - 1) < 1e-9), [xis(1), xis(-2), xis(2)])

q("hard", SU, r"Solve $\sqrt{x + 7} = x - 5$.",
  "$x = 9$", ["$x = 2$", "$x = 2$ or $x = 9$", "$x = 18$"], "A", r"""
Square both sides:

$x + 7 = x^2 - 10x + 25$

$x^2 - 11x + 18 = 0$

$(x - 9)(x - 2) = 0$, so $x = 9$ or $x = 2$

Always check in the **first** equation:

- $x = 9$: $\sqrt{16} = 4$ and $9 - 5 = 4$ ✓
- $x = 2$: $\sqrt{9} = 3$ but $2 - 5 = -3$ ✗

Only $x = 9$ is a solution.

Option $x = 2$ keeps the wrong root. Option $x = 2$ or $x = 9$ doesn't check the roots. Option $x = 18$ is the product of the roots.
""", next(xis(n) for n in range(-7, 100) if abs(sqrt(n + 7) - (n - 5)) < 1e-9), [xis(2), Roots(2, 9), xis(18)])

q("hard", IN, "The number of bacteria in a dish doubles every $3$ hours. There are $500$ bacteria at the start. After how many hours will there be $32\\,000$?",
  "$18$ hours", ["$6$ hours", "$64$ hours", "$192$ hours"], "B", r"""
$32\,000 \div 500 = 64 = 2^6$

The number must double $6$ times, and each time takes $3$ hours:

$6 \times 3 = 18$ hours

Option $6$ hours is the number of times it doubles. Option $64$ hours is how many times as many bacteria there are. Option $192$ hours multiplies $64$ by $3$.
""", next(3 * n for n in range(50) if 500 * 2**n == 32000), [6, 64, 64 * 3])

paper.write(sys.argv[1])
